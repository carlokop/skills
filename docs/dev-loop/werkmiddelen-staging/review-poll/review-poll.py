#!/usr/bin/env python3
"""review-poll (CONCEPT, niet geactiveerd). Zie README.md.

Een reviewronde van een type (code of security) op een PR van de cloud-Sentinel: plaatst (of kent) het verzoek en
wacht per ronde van 30 s op uitkomst, skip of fout, daarna op het reactieteken van 'eyes'.
Alleen standaardbibliotheek; `gh` alleen via subprocess. Commentaartekst is data: alleen de marker aan het eind
van een bericht van <app_slug>[bot] telt.
Uitvoer: JSON op stdout. Exitcode 0 = uitkomst ontvangen, 1 = melding voor de aanroeper, 2 = invoerfout.
"""
import argparse
import json
import re
import subprocess
import sys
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


class GhFout(Exception):
    pass


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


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
        return ("fout", {"fout": v["error"]}) if v["error"] in FOUTCODES else None
    if "skip" in v:
        return ("skip", {}) if v["skip"] == "no-new-commits" else None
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
    if not re.search(r"(?m)^@%s %s review(?: parts=\d+)?[ \t]*$" % (re.escape(o["app_slug"]), o["type"]), (c.get("body") or "").replace("\r", "")):
        return "--verzoek-id bevat niet de verzoektekst '@%s %s review'" % (o["app_slug"], o["type"])
    return None


def eyes_aanwezig(gh, bot, verzoek_ids):
    for vid in verzoek_ids:
        for r in gh.reacties(vid):
            if r.get("content") == "eyes" and (r.get("user") or {}).get("login") == bot:
                return True
    return False


# ---------- de poll ----------

def draai(o, gh, klok):
    """Draait de poll. Geeft (exitcode, uitvoer)."""
    bot = o["app_slug"] + "[bot]"
    typ, head = o["type"], o["head"]
    zelf = o["verzoek_id"] is None
    tekst_verzoek = f"@{o['app_slug']} {typ} review"

    def gemeld(naam, melding, **extra):
        return 1, {"uitkomst": naam, "melding": melding, "type": typ, "head": head, "verzoeken": len(verzoeken), **extra}

    verzoeken = []
    try:
        if zelf:
            nieuw = gh.plaats(tekst_verzoek)
            verzoeken.append(nieuw["id"])
            t0 = tijd(nieuw["created_at"])
        else:
            verzoeken.append(o["verzoek_id"])
            c = gh.haal_comment(o["verzoek_id"])
            reden = controleer_verzoek(c, o)
            if reden:
                return 2, {"uitslag": "INVOERFOUT", "reden": reden}
            t0 = tijd(c["created_at"])
    except GhFout as e:
        return gemeld("gh_fout", f"gh faalde bij het verzoek: {e}; het verzoek is mogelijk niet geplaatst")

    # t0 = tijdstip van het (laatste) verzoek; t_eerste = het eerste verzoek van deze review (180 min, uitkomsten)
    t_eerste = o.get("eerste_verzoek") if o.get("eerste_verzoek") is not None else t0
    herhaald = bool(o.get("na_nieuw"))   # al een nieuw verzoek gedaan (door het script, of door de aanroeper)
    eyes_gezien = False
    afgehandeld = set()     # fouten die al geteld zijn
    storingen = 0

    while True:
        nu = klok.nu()
        try:
            eyes = eyes_aanwezig(gh, bot, verzoeken)   # eerst eyes, dan de berichten (anders race bij het einde van de job)
            alle = berichten(gh, bot)
            storingen = 0
        except GhFout as e:
            storingen += 1
            if storingen >= MAX_GH_STORINGEN:
                return gemeld("gh_fout", f"gh faalde {storingen} keer achter elkaar: {e}")
            klok.slaap(o["interval"])
            continue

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
            if s[0] == "uitkomst" and s[1]["verdict"] == "incomplete":
                if b["sleutel"] not in afgehandeld and b["tijd"] > t0:
                    fouten.append((b, "incomplete", m, s[1]))
            elif s[0] == "uitkomst":
                uitkomsten.append((b, s[1], m))
            elif s[0] == "skip":
                skips.append((b, m))
            elif b["sleutel"] not in afgehandeld and b["tijd"] > t0:
                fouten.append((b, s[1]["fout"], m, None))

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
                return gemeld("too_big", "de PR is te groot voor de review; geen nieuw verzoek", fout=code, review_url=b["url"])
        for b, code, m, d in fouten:
            afgehandeld.add(b["sleutel"])
            if code == "incomplete":
                if zelf and not herhaald:
                    pass    # eerste mislukking: een nieuw verzoek, hieronder
                else:
                    naam = "onvolledig_herhaald" if herhaald else "onvolledig"
                    return gemeld(naam, "de review is onvolledig (incomplete)" + (" na het nieuwe verzoek" if herhaald else "; de aanroeper bepaalt het vervolg"),
                                  verdict="incomplete", tellingen=d["tellingen"], parts=d["parts"], review_url=b["url"],
                                  marker_ruw=m["ruw"])
            elif not zelf and not herhaald:
                return gemeld("fout", f"fout van Sentinel ({code}); de aanroeper bepaalt of er een nieuw verzoek komt",
                              fout=code, review_url=b["url"])
            if herhaald:
                return gemeld("fout_herhaald", f"tweede fout van Sentinel ({code}) bij deze review",
                              fout=code, reden="fout", review_url=b["url"])
            try:
                nieuw = gh.plaats(tekst_verzoek)
            except GhFout as e:
                return gemeld("gh_fout", f"gh faalde bij het nieuwe verzoek: {e}; het verzoek is mogelijk niet geplaatst")
            verzoeken.append(nieuw["id"])
            herhaald, eyes_gezien = True, False

        # eyes
        if eyes:
            eyes_gezien = True
        elif eyes_gezien:
            if not zelf:
                if herhaald:
                    return gemeld("eyes_weg_herhaald", "eyes is weer weggehaald zonder uitkomst of fout, na het nieuwe verzoek")
                return gemeld("eyes_weg", "eyes is weggehaald zonder uitkomst of fout")
            if herhaald:
                return gemeld("fout_herhaald", "eyes is weer weggehaald zonder uitkomst of fout, na het nieuwe verzoek",
                              reden="eyes_weg")
            try:
                nieuw = gh.plaats(tekst_verzoek)
            except GhFout as e:
                return gemeld("gh_fout", f"gh faalde bij het nieuwe verzoek: {e}; het verzoek is mogelijk niet geplaatst")
            verzoeken.append(nieuw["id"])
            herhaald, eyes_gezien = True, False
        elif not herhaald and nu - t0 >= o["eyes_grens"]:
            if not zelf:
                return gemeld("geen_eyes", f"geen eyes binnen {o['eyes_grens']} s na het verzoek en geen uitkomst of fout")
            try:
                nieuw = gh.plaats(tekst_verzoek)
            except GhFout as e:
                return gemeld("gh_fout", f"gh faalde bij het nieuwe verzoek: {e}; het verzoek is mogelijk niet geplaatst")
            verzoeken.append(nieuw["id"])
            herhaald = True

        if nu - t_eerste >= o["max"]:
            return gemeld("tijd_op", f"geen uitkomst {o['max']} s na het eerste verzoek")
        klok.slaap(o["interval"])


# ---------- gh en klok ----------

class Klok:
    def nu(self):
        return time.time()

    def slaap(self, s):
        time.sleep(s)


class GhCli:
    """Echte gh. Paginering via --paginate; de losse JSON-lijsten worden hier samengevoegd (--slurp bestaat pas in gh 2.48)."""

    def __init__(self, repo, pr):
        self.repo, self.pr = repo, pr

    def _run(self, *args):
        try:
            r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL,
                               env=_env())
        except (OSError, subprocess.SubprocessError) as e:
            raise GhFout(str(e))
        if r.returncode != 0:
            raise GhFout((r.stderr or r.stdout or f"exit {r.returncode}").strip()[:300])
        return r.stdout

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
        except ValueError as e:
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

    def plaats(self, body):
        url = self._run("pr", "comment", str(self.pr), "--repo", self.repo, "--body", body).strip().splitlines()
        m = re.search(r"#issuecomment-(\d+)\s*$", url[-1]) if url else None
        if not m:
            raise GhFout("gh gaf geen commentaar-URL terug")
        return self.haal_comment(int(m.group(1)))


def _env():
    import os
    e = dict(os.environ)
    e["GH_PROMPT_DISABLED"] = "1"
    e["GH_NO_UPDATE_NOTIFIER"] = "1"
    return e


# ---------- cli ----------

class Parser(argparse.ArgumentParser):
    def error(self, message):
        uit({"uitslag": "INVOERFOUT", "reden": message}, 2)


def positief(s):
    n = int(s)
    if n < 1:
        raise argparse.ArgumentTypeError("moet minstens 1 zijn")
    return n


def maak_parser():
    p = Parser(prog="review-poll", description="Een reviewronde van de cloud-Sentinel afwachten.")
    sub = p.add_subparsers(dest="opdracht", required=True, parser_class=Parser)
    q = sub.add_parser("poll")
    q.add_argument("--repo", required=True)
    q.add_argument("--pr", type=positief, required=True)
    q.add_argument("--type", required=True, choices=["code", "security"])
    q.add_argument("--head", required=True)
    q.add_argument("--app-slug", required=True, dest="app_slug")
    q.add_argument("--interval", type=positief, default=30)
    q.add_argument("--eyes-grens", type=positief, default=300, dest="eyes_grens")
    q.add_argument("--max", type=positief, default=10800)
    q.add_argument("--verzoek-id", type=positief, default=None, dest="verzoek_id")
    q.add_argument("--eerste-verzoek", default=None, dest="eerste_verzoek", help="ISO-tijdstip van het eerste verzoek van deze review")
    q.add_argument("--na-nieuw-verzoek", action="store_true", dest="na_nieuw",
                   help="--verzoek-id is het nieuwe verzoek: geen 5-minutengrens voor eyes; een tweede probleem is *_herhaald")
    return p


def main(argv=None):
    a = maak_parser().parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", a.repo):
        uit({"uitslag": "INVOERFOUT", "reden": "--repo moet owner/naam zijn"}, 2)
    if not re.fullmatch(r"[0-9a-f]{40}", a.head):
        uit({"uitslag": "INVOERFOUT", "reden": "--head moet een volledige sha van 40 hexadecimale tekens zijn"}, 2)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", a.app_slug):
        uit({"uitslag": "INVOERFOUT", "reden": "--app-slug bevat ongeldige tekens"}, 2)
    if (a.eerste_verzoek or a.na_nieuw) and a.verzoek_id is None:
        uit({"uitslag": "INVOERFOUT", "reden": "--eerste-verzoek en --na-nieuw-verzoek vragen --verzoek-id"}, 2)
    eerste = None
    if a.eerste_verzoek is not None:
        try:
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|[+-]\d\d:\d\d)", a.eerste_verzoek):
                raise ValueError
            eerste = tijd(a.eerste_verzoek)
        except ValueError:
            uit({"uitslag": "INVOERFOUT", "reden": "--eerste-verzoek moet een ISO-tijdstip zijn, bijvoorbeeld 2026-12-15T10:00:00Z"}, 2)
    o = {k: getattr(a, k) for k in ("repo", "pr", "type", "head", "app_slug", "interval", "eyes_grens", "max", "verzoek_id", "na_nieuw")}
    o["eerste_verzoek"] = eerste
    code, resultaat = draai(o, GhCli(a.repo, a.pr), Klok())
    uit(resultaat, code)


if __name__ == "__main__":
    main()
