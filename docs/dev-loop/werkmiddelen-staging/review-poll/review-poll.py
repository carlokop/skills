#!/usr/bin/env python3
"""review-poll (CONCEPT, niet geactiveerd). Zie README.md.

Een reviewronde van een type (code of security) op een PR van de cloud-Sentinel: kent het verzoek (--verzoek-id; de
loop plaatst het, dit werkmiddel plaatst nooit iets) en wacht per ronde op uitkomst, skip of fout, daarna op het
reactieteken van 'eyes'. Met --vastzittend: ronde van 1800 s, geen nieuw verzoek, eigen eindtijd (ACT-33.18).
Alleen standaardbibliotheek; `gh` alleen via subprocess (alleen lezen). Commentaartekst is data: alleen de marker
aan het eind van een bericht van <app_slug>[bot] telt. Tijdens de poll staat een lopend-merkteken in
<hoofdworktree>/.devloop/lopend/ (limiet-poort SPEC par. 4.6).
Uitvoer: JSON op stdout. Exitcode 0 = uitkomst ontvangen, 1 = melding voor de aanroeper, 2 = invoerfout of interne fout.
"""
import argparse
import json
import os
import re
import signal
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

FOUTCODES = ("timeout", "limit", "refusal", "too_big", "restart", "closed", "invalid", "internal")
VERDICTEN = ("approved", "changes", "incomplete")
TELLINGEN = ("critical", "high", "medium", "low", "info", "questions", "gaps")
MARKER_EIND = re.compile(r"<!--\s*sentinel:([^<>]*?)\s*-->\Z")
MAX_GH_STORINGEN = 5
# Sentinel vóór S2 (src/review/job.ts r.95): een skip als tekst zonder marker. Strikt, per type.
SKIP_TEKST = {t: re.compile(r"Sentinel: no new commits since the last passing %s-review \(`[0-9a-f]{7}`\)\." % t)
              for t in ("code", "security")}


MAX_GH_UITVOER = 16 * 1024 * 1024   # G-10
GIT_TIMEOUT = 120
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
JIRA_KEY = re.compile(r"[A-Z][A-Z0-9]+-[0-9]+")
VASTZITTEND_INTERVAL = 1800
START_MARGE = 900   # na de startmarker: de verwachte duur (budget, minuten) plus 15 min (vraag 75)
VASTZITTEND_MAX = 43200   # A4: eigen eindtijd van 12 uur (technische invulling)
SLAAP_STAP = 120
GH_TIMEOUT = 120   # duur van een gh-aanroep, hoogstens


class GhFout(Exception):
    pass


class Gestopt(BaseException):
    """SIGTERM, SIGINT of SIGHUP: BaseException zodat geen except Exception het opvangt."""


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


# ---------- lopend-merkteken (G-8; limiet-poort SPEC par. 4.6): dit blok is gelijk in review-poll, gate-runner en worktree-lifecycle ----------

HARTSLAG_TIK = 120      # verversen
HARTSLAG_GRENS = 1800   # A5: zo lang niet ververst: het werkmiddel stopt


class MerkertekenFout(Exception):
    pass


def eigen_pid_start():
    """Veld 22 van /proc/self/stat, geteld na de laatste ')'."""
    with open("/proc/self/stat", "rb") as f:
        tekst = f.read(8192).decode("utf-8", "replace")
    return int(tekst[tekst.rindex(")") + 1:].split()[19])


def schrijf_atomair(pad, data):
    """Tijdelijk bestand in dezelfde map (O_EXCL, O_NOFOLLOW, 0600), fsync, os.replace; een symlink als doel wordt geweigerd."""
    if os.path.islink(pad):
        raise OSError("doel is een symlink")
    map_, naam = os.path.split(pad)
    tmp = os.path.join(map_, f".{naam}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, pad)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


class Merkteken:
    def __init__(self, hoofd, key, soort, verzoek_id, nu=time.time):
        self.nu, self.key, self.soort, self.verzoek_id = nu, key, soort, verzoek_id
        self.map = os.path.join(hoofd, ".devloop", "lopend")
        self.pad = os.path.join(self.map, f"{key}-{soort}-{os.getpid()}.json")
        self.start = self.laatste_ok = self.laatste_poging = None

    def _schrijf(self, nu):
        schrijf_atomair(self.pad, json.dumps({
            "versie": 1, "key": self.key, "soort": self.soort, "pid": os.getpid(), "pid_start": eigen_pid_start(),
            "start": self.start, "hartslag": nu, "verzoek_id": self.verzoek_id}, ensure_ascii=False).encode("utf-8"))

    def maak(self):
        """Voor de eerste handeling die tijd kost. .devloop moet een echte map zijn; lopend/ wordt zo nodig gemaakt."""
        try:
            for pad in (os.path.dirname(self.map), self.map):
                try:
                    st = os.lstat(pad)
                except FileNotFoundError:
                    if pad != self.map:
                        raise
                    os.mkdir(pad, 0o700)
                    continue
                if not stat.S_ISDIR(st.st_mode):
                    raise OSError(f"{pad} is geen echte map")
            self.start = self.laatste_ok = self.laatste_poging = self.nu()
            self._schrijf(self.start)
        except (OSError, ValueError) as e:
            raise MerkertekenFout(f"merkteken niet te schrijven: {e}")

    def tik(self, volgende=0):
        """Voor en na elke wachtstap (`volgende` = lengte van de komende stap): ververs de hartslag als hij anders ouder dan
        HARTSLAG_TIK zou worden; mislukt dat, dan bij de volgende tik opnieuw. Is de hartslag HARTSLAG_GRENS niet ververst:
        MerkertekenFout (het werkmiddel stopt)."""
        nu = self.nu()
        if nu - self.laatste_poging + volgende >= HARTSLAG_TIK or self.laatste_ok < self.laatste_poging:
            self.laatste_poging = nu
            try:
                self._schrijf(nu)
                self.laatste_ok = nu
            except OSError:
                pass
        if nu - self.laatste_ok >= HARTSLAG_GRENS:
            raise MerkertekenFout(f"hartslag {HARTSLAG_GRENS} s niet te verversen")

    def wis(self):
        try:
            os.unlink(self.pad)
        except OSError:
            pass


# ---------- einde lopend-merkteken (G-8) ----------


def gestopt_handler(signum, frame):
    raise Gestopt(signum)


def tijd(s):
    """ISO-tijd van GitHub (2026-12-15T10:00:00Z) naar epoch-seconden."""
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc).timestamp()


# ---------- markers ----------

def lees_marker(tekst):
    """De marker aan het eind van de tekst, of None. Een marker midden in de tekst telt niet."""
    m = MARKER_EIND.search((tekst or "").rstrip())
    if not m:
        return None
    velden = {}
    for deel in m.group(1).split(";"):
        sleutel, gelijk, waarde = deel.partition("=")
        if not gelijk or not sleutel.strip():
            return None
        velden[sleutel.strip()] = waarde.strip()
    return {"ruw": m.group(0), "velden": velden}


def _getal(waarde):
    return int(waarde) if re.fullmatch(r"\d{1,9}", waarde or "") else None


def soort(marker, typ, head):
    """Classificeert een marker voor dit type en deze head: ('uitkomst'|'skip'|'fout', details) of None."""
    v = marker["velden"]
    if v.get("type") != typ or v.get("sha") != head:
        return None
    if "error" in v:
        if v["error"] not in FOUTCODES:
            return None
        # too_big meldt lines en parts; een ongeldig getal valt weg, de fout blijft
        return ("fout", {"fout": v["error"], **{k: _getal(v[k]) for k in ("lines", "parts") if _getal(v.get(k)) is not None}})
    if "skip" in v:
        return ("skip", {}) if v["skip"] == "no-new-commits" else None
    if "start" in v:   # <!-- sentinel:start=1;type=..;sha=..;parts=K;budget=M --> ; budget in minuten (aanname tot Sentinel de marker zet)
        delen, budget = _getal(v.get("parts")), _getal(v.get("budget"))
        return ("start", {"parts": delen, "budget": budget}) if v["start"] == "1" and delen and budget else None
    if v.get("verdict") not in VERDICTEN:
        return None
    tellingen = {}
    for sleutel in TELLINGEN:
        if sleutel in v:
            n = _getal(v[sleutel])
            if n is None:
                return None
            tellingen[sleutel] = n
    parts = None
    if "parts" in v:
        parts = _getal(v["parts"])
        if parts is None:
            return None
    return ("uitkomst", {"verdict": v["verdict"], "tellingen": tellingen or None, "parts": parts})


# ---------- berichten ----------

def berichten(gh, bot):
    """Alle berichten van de bot (reviews en PR-commentaren), genormaliseerd."""
    lijst = []
    for bron, items, veld in (("review", gh.lijst_reviews(), "submitted_at"),
                              ("commentaar", gh.lijst_commentaren(), "created_at")):
        for i in items:
            if (i.get("user") or {}).get("login") != bot or not i.get(veld):
                continue
            if i.get("updated_at") and i["updated_at"] != i.get(veld):
                continue    # bewerkt commentaar telt niet (reviews hebben geen bewerktijd: restrisico)
            lijst.append({"sleutel": (bron, i.get("id")), "bron": bron, "tijd": tijd(i[veld]),
                          "tekst": i.get("body") or "", "url": i.get("html_url")})
    lijst.sort(key=lambda b: b["tijd"])
    return lijst


def controleer_verzoek(c, o):
    """None als het commentaar bij deze PR hoort en de verzoektekst bevat, anders de reden."""
    if not re.search(r"/repos/%s/issues/%d\Z" % (re.escape(o["repo"]), o["pr"]), c.get("issue_url") or "", re.I):
        return "--verzoek-id hoort niet bij deze PR (issue_url komt niet overeen)"
    if not re.search(r"(?m)^@%s %s review(?: parts=[1-9][0-9]{0,3})?[ \t]*$" % (re.escape(o["app_slug"]), o["type"]), (c.get("body") or "").replace("\r", "")):
        return "--verzoek-id bevat niet de verzoektekst '@%s %s review'" % (o["app_slug"], o["type"])
    return None


def eyes_aanwezig(gh, bot, verzoek_ids):
    for vid in verzoek_ids:
        for r in gh.reacties(vid):
            if r.get("content") == "eyes" and (r.get("user") or {}).get("login") == bot:
                return True
    return False


# ---------- de poll ----------

class TikGh:
    """Ververst de hartslag vóór elke gh-aanroep (die kan 120 s duren), zodat hij nooit ouder dan HARTSLAG_TIK wordt."""

    def __init__(self, gh, mt):
        self.gh, self.mt = gh, mt

    def __getattr__(self, naam):
        f = getattr(self.gh, naam)

        def aanroep(*a, **k):
            self.mt.tik(GH_TIMEOUT)
            return f(*a, **k)
        return aanroep


def draai(o, gh, klok, mt=None):
    """Draait de poll. Geeft (exitcode, uitvoer). mt: het lopend-merkteken (hartslag per wachtstap en per gh-aanroep), of None."""
    code, res = _draai(o, TikGh(gh, mt) if mt else gh, klok, mt)   # MerkertekenFout uit TikGh vangt _main
    if o.get("vastzittend") and code != 2:
        res["vastzittend"] = True
    return code, res


def _draai(o, gh, klok, mt):
    bot = o["app_slug"] + "[bot]"
    typ, head = o["type"], o["head"]
    vast = bool(o.get("vastzittend"))
    verzoeken = [o["verzoek_id"]]

    def gemeld(naam, melding, **extra):
        return 1, {"uitkomst": naam, "melding": melding, "type": typ, "head": head, "verzoeken": len(verzoeken), **extra}

    def slaap(s):
        """Slaap in stappen van hoogstens SLAAP_STAP s; na elke stap de hartslag (G-8)."""
        while s > 0:
            stap = min(SLAAP_STAP, s)
            if mt:
                mt.tik(stap)
            klok.slaap(stap)
            s -= stap
            if mt:
                mt.tik()

    def storing_merkteken(e):
        return gemeld("merkteken_fout", f"het lopend-merkteken is niet te verversen: {e}")

    t_start = klok.nu()
    laatste_gh_fout = None
    while True:
        try:
            c = gh.haal_comment(o["verzoek_id"])
            break
        except GhFout as e:
            if not vast:
                return gemeld("gh_fout", f"gh faalde bij het verzoek: {e}")
            laatste_gh_fout = str(e)   # vastzittend: gh-storingen beeindigen de run niet (vraag 18)
            rest = o["max"] - (klok.nu() - t_start)
            if rest <= 0:
                return gemeld("tijd_op_vastzittend", f"geen uitkomst {o['max']} s na de start van deze run", laatste_gh_fout=laatste_gh_fout)
            try:
                slaap(min(o["interval"], rest))
            except MerkertekenFout as e2:
                return storing_merkteken(e2)
    reden = controleer_verzoek(c, o)
    if reden:
        return 2, {"uitslag": "INVOERFOUT", "uitkomst": "invoerfout", "reden": reden}
    t0 = tijd(c["created_at"])
    # t0 = tijdstip van het verzoek; t_eerste = het eerste verzoek van deze review (uitkomsten, 180 min)
    t_eerste = o.get("eerste_verzoek") if o.get("eerste_verzoek") is not None else t0
    herhaald = bool(o.get("na_nieuw"))   # de aanroeper deed al een nieuw verzoek
    eyes_gezien = False
    afgehandeld = set()     # fouten die al geteld zijn
    storingen = 0
    start_info = None       # laatste startmarker na dit verzoek: {"tijd", "parts", "budget"}

    while True:
        nu = klok.nu()
        gelukt = True
        try:
            eyes = eyes_aanwezig(gh, bot, verzoeken)   # eerst eyes, dan de berichten (anders race bij het einde van de job)
            alle = berichten(gh, bot)
            storingen = 0
        except GhFout as e:
            gelukt = False
            laatste_gh_fout = str(e)
            storingen += 1
            if not vast and storingen >= MAX_GH_STORINGEN:
                return gemeld("gh_fout", f"gh faalde {storingen} keer achter elkaar: {e}")

        if gelukt:
            nieuwe = [b for b in alle if b["tijd"] > t_eerste]
            uitkomsten, skips, fouten = [], [], []
            for b in nieuwe:
                m = lees_marker(b["tekst"])
                if m is None:
                    if SKIP_TEKST[typ].fullmatch(b["tekst"].strip()):
                        skips.append((b, None))
                    elif b["tekst"].lstrip().startswith("Sentinel:") and b["sleutel"] not in afgehandeld and b["tijd"] > t0:
                        fouten.append((b, "zonder_marker", m, None))
                    continue
                s = soort(m, typ, head)
                if s is None:
                    continue
                if s[0] == "start":
                    if b["tijd"] > t0:
                        start_info = {"tijd": b["tijd"], **s[1]}
                    continue
                if s[0] == "uitkomst" and s[1]["verdict"] == "incomplete":
                    if b["sleutel"] not in afgehandeld and b["tijd"] > t0:
                        fouten.append((b, "incomplete", m, s[1]))
                elif s[0] == "uitkomst":
                    uitkomsten.append((b, s[1], m))
                elif s[0] == "skip":
                    skips.append((b, m))
                elif b["sleutel"] not in afgehandeld and b["tijd"] > t0:
                    fouten.append((b, s[1]["fout"], m, s[1]))

            # 1. uitkomst, 2. skip, 3. fout; pas daarna eyes (ADR-007 besluit 3)
            if uitkomsten:
                b, d, m = uitkomsten[0]
                return 0, {"uitkomst": "ontvangen", "type": typ, "head": head, "verdict": d["verdict"],
                           "tellingen": d["tellingen"], "parts": d["parts"], "bron": b["bron"], "review_url": b["url"],
                           "marker_ruw": m["ruw"], "verzoeken": len(verzoeken)}
            if skips:
                b, m = skips[0]
                for e in alle:
                    em = lees_marker(e["tekst"])
                    es = soort(em, typ, head) if em else None
                    if es and es[0] == "uitkomst" and es[1]["verdict"] == "approved":
                        return 0, {"uitkomst": "skip_geslaagd", "type": typ, "head": head, "verdict": "approved",
                                   "review_url": e["url"], "marker_ruw": em["ruw"], "skip_url": b["url"],
                                   "verzoeken": len(verzoeken)}
                return gemeld("skip_niet_geslaagd", "geen nieuwe commits, maar voor deze head is geen approved-marker van dit type",
                              skip_url=b["url"], marker_ruw=m["ruw"] if m else None)
            for b, code, m, d in fouten:
                if code == "too_big":
                    return gemeld("too_big", "de PR is te groot voor de review; geen nieuw verzoek", fout=code, review_url=b["url"],
                                  lines=d.get("lines"), parts=d.get("parts"))
            for b, code, m, d in fouten:
                afgehandeld.add(b["sleutel"])
                if code == "incomplete":
                    naam = "onvolledig_herhaald" if herhaald else "onvolledig"
                    return gemeld(naam, "de review is onvolledig (incomplete)" + (" na het nieuwe verzoek" if herhaald else "; de aanroeper bepaalt het vervolg"),
                                  verdict="incomplete", tellingen=d["tellingen"], parts=d["parts"], review_url=b["url"],
                                  marker_ruw=m["ruw"])
                if herhaald:
                    return gemeld("fout_herhaald", f"tweede fout van Sentinel ({code}) bij deze review",
                                  fout=code, reden="fout", review_url=b["url"])
                return gemeld("fout", f"fout van Sentinel ({code}); de aanroeper bepaalt of er een nieuw verzoek komt",
                              fout=code, review_url=b["url"])

            # eyes
            if vast:
                if not eyes:
                    return gemeld("vrijgekomen", "geen eyes op het verzoek en geen uitkomst of fout: de job loopt niet meer")
            elif eyes:
                eyes_gezien = True
            elif eyes_gezien:
                if herhaald:
                    return gemeld("eyes_weg_herhaald", "eyes is weer weggehaald zonder uitkomst of fout, na het nieuwe verzoek")
                return gemeld("eyes_weg", "eyes is weggehaald zonder uitkomst of fout")
            elif not herhaald and not start_info and nu - t0 >= o["eyes_grens"]:
                return gemeld("geen_eyes", f"geen eyes binnen {o['eyes_grens']} s na het verzoek en geen uitkomst of fout")

        if vast:
            if nu - t_start >= o["max"]:
                extra = {} if gelukt else {"laatste_gh_fout": laatste_gh_fout}
                return gemeld("tijd_op_vastzittend", f"geen uitkomst {o['max']} s na de start van deze run", **extra)
            rest = o["max"] - (nu - t_start)
            wacht = min(o["interval"], rest)
        else:
            if gelukt and start_info and nu >= start_info["tijd"] + start_info["budget"] * 60 + START_MARGE:
                return gemeld("tijd_op", f"geen uitkomst {start_info['budget']} min + 15 min na de startmarker", fase="na_start",
                              parts=start_info["parts"], budget=start_info["budget"])
            if gelukt and not start_info and nu - t_eerste >= o["max"]:
                return gemeld("tijd_op", f"geen startmarker en geen uitkomst {o['max']} s na het eerste verzoek", fase="rij")
            wacht = o["interval"]
        try:
            slaap(wacht)
        except MerkertekenFout as e:
            return storing_merkteken(e)


# ---------- gh en klok ----------

class Klok:
    def nu(self):
        return time.time()

    def slaap(self, s):
        time.sleep(s)


class GhCli:
    """Echte gh, alleen lezen. Paginering via --paginate; de losse JSON-lijsten worden hier samengevoegd (--slurp bestaat pas in gh 2.48)."""

    def __init__(self, repo, pr):
        self.repo, self.pr = repo, pr

    def _run(self, *args):
        """Uitvoer van hoogstens MAX_GH_UITVOER bytes (G-10): meer is een storing. Uitvoer gaat naar tijdelijke bestanden."""
        try:
            with tempfile.TemporaryFile() as uitv, tempfile.TemporaryFile() as fout:
                p = subprocess.Popen(["gh", *args], stdout=uitv, stderr=fout, stdin=subprocess.DEVNULL, env=_env())
                eind = time.monotonic() + 120
                try:
                    while True:
                        try:
                            p.wait(timeout=0.2)
                            break
                        except subprocess.TimeoutExpired:
                            if os.fstat(uitv.fileno()).st_size > MAX_GH_UITVOER or time.monotonic() > eind:
                                break
                finally:   # ook bij een signaal geen wees-proces
                    if p.poll() is None:
                        p.kill()
                        p.wait()
                te_groot = os.fstat(uitv.fileno()).st_size > MAX_GH_UITVOER
                if p.returncode < 0 and not te_groot:
                    raise GhFout("gh duurde langer dan 120 s of werd gestopt")
                if te_groot:
                    raise GhFout("gh-uitvoer groter dan 16 MB")
                uitv.seek(0)
                fout.seek(0)
                tekst, foutt = uitv.read().decode("utf-8", "replace"), fout.read(4096).decode("utf-8", "replace")
        except OSError as e:
            raise GhFout(str(e))
        if p.returncode != 0:
            raise GhFout((foutt or tekst or f"exit {p.returncode}").strip()[:300])
        return tekst

    def _json(self, *args):
        tekst = self._run(*args)
        dec, i, uitv = json.JSONDecoder(), 0, []
        try:
            while i < len(tekst):
                while i < len(tekst) and tekst[i].isspace():
                    i += 1
                if i >= len(tekst):
                    break
                obj, i = dec.raw_decode(tekst, i)
                uitv.extend(obj) if isinstance(obj, list) else uitv.append(obj)
        except (ValueError, RecursionError) as e:
            raise GhFout(f"onleesbare JSON van gh: {e}")
        return uitv

    def lijst_reviews(self):
        return self._json("api", "--paginate", f"repos/{self.repo}/pulls/{self.pr}/reviews?per_page=100")

    def lijst_commentaren(self):
        return self._json("api", "--paginate", f"repos/{self.repo}/issues/{self.pr}/comments?per_page=100")

    def reacties(self, comment_id):
        return self._json("api", "--paginate", f"repos/{self.repo}/issues/comments/{comment_id}/reactions?per_page=100")

    def haal_comment(self, comment_id):
        o = self._json("api", f"repos/{self.repo}/issues/comments/{comment_id}")
        if not o:
            raise GhFout("commentaar niet gevonden")
        return o[0]


def _env():
    e = dict(os.environ)
    e["GH_PROMPT_DISABLED"] = "1"
    e["GH_NO_UPDATE_NOTIFIER"] = "1"
    return e


# ---------- cli ----------

def invoerfout(reden):
    uit({"uitslag": "INVOERFOUT", "uitkomst": "invoerfout", "reden": reden}, 2)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        invoerfout(message)


def positief(s):
    n = int(s)
    if n < 1:
        raise argparse.ArgumentTypeError("moet minstens 1 zijn")
    return n


def maak_parser():
    p = Parser(prog="review-poll", description="Een reviewronde van de cloud-Sentinel afwachten.", add_help=False)
    sub = p.add_subparsers(dest="opdracht", required=True, parser_class=Parser)
    q = sub.add_parser("poll", add_help=False)
    q.add_argument("--repo", required=True)
    q.add_argument("--pr", type=positief, required=True)
    q.add_argument("--type", required=True, choices=["code", "security"])
    q.add_argument("--head", required=True)
    q.add_argument("--app-slug", required=True, dest="app_slug")
    q.add_argument("--verzoek-id", type=positief, required=True, dest="verzoek_id")
    q.add_argument("--key", required=True)
    q.add_argument("--hoofdworktree", required=True)
    q.add_argument("--interval", type=positief, default=None)
    q.add_argument("--eyes-grens", type=positief, default=None, dest="eyes_grens")
    q.add_argument("--max", type=positief, default=None)
    q.add_argument("--eerste-verzoek", default=None, dest="eerste_verzoek", help="ISO-tijdstip van het eerste verzoek van deze review")
    q.add_argument("--na-nieuw-verzoek", action="store_true", dest="na_nieuw",
                   help="--verzoek-id is het nieuwe verzoek: geen 5-minutengrens voor eyes; een tweede probleem is *_herhaald")
    q.add_argument("--vastzittend", action="store_true",
                   help="ronde van 1800 s, geen nieuw verzoek, eigen eindtijd (--max, standaard 12 uur, vanaf de start van deze run)")
    return p


def hoofd_ok(pad):
    """Het echte pad van H moet de eerste worktree-regel van `git worktree list --porcelain` in H zijn."""
    try:
        r = subprocess.run([*GIT_VEILIG, "worktree", "list", "--porcelain"], cwd=pad, capture_output=True, text=True,
                           timeout=GIT_TIMEOUT, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return False
    eerste = r.stdout.split("\n", 1)[0]
    return r.returncode == 0 and eerste.startswith("worktree ") and os.path.realpath(eerste[9:]) == os.path.realpath(pad)


def _main(argv):
    a = maak_parser().parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", a.repo):
        invoerfout("--repo moet owner/naam zijn")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", a.head):
        invoerfout("--head moet een volledige sha van 40 (sha1) of 64 (sha256) hexadecimale tekens zijn")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", a.app_slug):
        invoerfout("--app-slug bevat ongeldige tekens")
    if len(a.key) > 32 or not JIRA_KEY.fullmatch(a.key):
        invoerfout("--key moet een Jira-key zijn, bijvoorbeeld AB-12")
    if a.vastzittend and (a.na_nieuw or a.eyes_grens is not None):
        invoerfout("--vastzittend gaat niet samen met --na-nieuw-verzoek of --eyes-grens")
    eerste = None
    if a.eerste_verzoek is not None:
        try:
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|[+-]\d\d:\d\d)", a.eerste_verzoek):
                raise ValueError
            eerste = tijd(a.eerste_verzoek)
        except ValueError:
            invoerfout("--eerste-verzoek moet een ISO-tijdstip zijn, bijvoorbeeld 2026-12-15T10:00:00Z")
    if not os.path.isdir(a.hoofdworktree) or not hoofd_ok(a.hoofdworktree):
        invoerfout("--hoofdworktree moet de hoofdworktree zijn (de eerste regel van git worktree list)")
    o = {k: getattr(a, k) for k in ("repo", "pr", "type", "head", "app_slug", "verzoek_id", "na_nieuw", "vastzittend")}
    o.update(interval=a.interval or (VASTZITTEND_INTERVAL if a.vastzittend else 30),
             eyes_grens=a.eyes_grens or 300, max=a.max or (VASTZITTEND_MAX if a.vastzittend else 10800), eerste_verzoek=eerste)
    oud = {s: signal.signal(s, gestopt_handler) for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)}
    mt = Merkteken(os.path.realpath(a.hoofdworktree), a.key, "review-poll", str(a.verzoek_id))
    try:
        mt.maak()
        code, resultaat = draai(o, GhCli(a.repo, a.pr), Klok(), mt)
    except MerkertekenFout as e:
        code, resultaat = 1, {"uitkomst": "merkteken_fout", "melding": str(e)}
    except Gestopt:
        code, resultaat = 1, {"uitkomst": "gestopt", "melding": "gestopt door een signaal"}
    finally:
        for s in oud:
            signal.signal(s, signal.SIG_IGN)   # geen onderbreking tijdens het wissen
        mt.wis()
        for s, h in oud.items():
            signal.signal(s, h)
    resultaat.setdefault("uitslag", "OK" if code == 0 else "MELDING")
    uit(resultaat, code)


def main(argv=None):
    try:
        _main(argv)
    except SystemExit:
        raise
    except BaseException as e:   # G-2: alleen het type, geen traceback
        uit({"uitslag": "FOUT", "uitkomst": "interne_fout", "reden": type(e).__name__}, 2)


if __name__ == "__main__":
    main()
