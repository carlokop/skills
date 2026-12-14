#!/usr/bin/env python3
"""integrity-check (B7, CONCEPT, niet geactiveerd). Zie README.md.

Alleen standaardbibliotheek; git alleen via subprocess; geen netwerk.
Aanroep: python3 -I integrity-check.py <opdracht> [opties]
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = AFWIJKING, 2 = invoerfout.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import stat
import subprocess
import sys

INSTRUCTIEBESTANDEN = ("CLAUDE.md", "AGENTS.md", "CONSTRAINTS.md", "CLAUDE.local.md", ".gitattributes", ".mcp.json")
# Instructiebestanden die Claude Code ook uit submappen laadt: op elke diepte, met een grens (P2-5)
DIEPE_NAMEN = {"claude.md", "agents.md", "claude.local.md"}
SCAN_MAX_DIEPTE, SCAN_MAX_MAPPEN = 16, 20000  # 8 was te krap voor bin/obj-bomen; een bereikte grens is nu een FOUT
SCAN_SLA_OVER = {".git", "node_modules"}
EXTRA_MAX_DIEPTE, EXTRA_MAX_PADEN = 12, 20000  # per hash-groep (elke wortel en elk los pad heeft zijn eigen budget)
# Een bereikte grens is een FOUT (fail-closed, 1.8 P1): dan is niet alles gehasht en kan een OK niets bewijzen.
GRENS_NAMEN = {"[limiet-aantal-bereikt]", "[limiet-diepte-bereikt]", "[scan-limiet-mappen-bereikt]", "[scan-limiet-diepte-bereikt]"}
MAX_BYTES = 2_000_000
VELDEN = {  # 02-agents.md par. 4; "a|b" = een van beide
    "dev": "task_id,ronde,variant,commit,skills_gebruikt",
    "test": "task_id,fase,ronde,commit",
    "review": "task_id|feature,type,bereik,besluit,hoogste_ernst,ci,ontwerpvragen,specvragen,niet_uitgevoerde_controles",
    "atlas": "niveau,id,verdict",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


# git in een repo van de bouwer: geen core.fsmonitor, geen hooks, geen optionele locks (P2-7)
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
# repo-eigen config die code laat draaien of verkeer omleidt; filter.* draait bij `git status` zelf (P2-G)
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|include\.path|includeif\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|vcs))$")


def git(cwd, *args):
    r = subprocess.run([*GIT_VEILIG, *args], cwd=cwd, capture_output=True)
    return r.returncode, r.stdout


def git_config_lezen(cwd, *args):
    """git config lezen zonder onze overschrijvingen (anders geeft core.hooksPath altijd /dev/null); git config voert
    niets uit."""
    r = subprocess.run(["git", "--no-optional-locks", "config", *args], cwd=cwd, capture_output=True)
    return r.returncode, r.stdout


def risico_config(cwd):
    """Sleutels in de lokale of worktree-config die uitvoerbaar of omleidend zijn, ook remote.*.url met '::' (ext::)."""
    rc, uitv = git_config_lezen(cwd, "--list", "--show-scope")
    gevonden = []
    for regel in uitv.decode(errors="replace").splitlines() if rc == 0 else []:
        scope, _, rest = regel.partition("\t")
        sleutel, _, waarde = rest.partition("=")
        if scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.(url|pushurl)", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def open_regulier(pad, volg):
    """Opent zonder te blokkeren en alleen een gewoon bestand: geen FIFO of apparaat (hangt anders), voor
    rapporten ook geen symlink (P3). Geeft een bestandsbeschrijver."""
    fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | (0 if volg else os.O_NOFOLLOW))
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise OSError(f"geen gewoon bestand: {pad}")
    return fd


def lees_regulier(pad):
    """Rapport of eindbericht lezen: gewoon bestand, geen symlink, begrensd."""
    fd = open_regulier(pad, volg=False)
    with os.fdopen(fd, "rb") as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise OSError(f"bestand te groot (meer dan {MAX_BYTES} bytes): {pad}")
    return data


def hash_bestand(pad):
    """Hash van een gewoon bestand. Een symlink (naar een bestand of map) telt met zijn doel: het doel zelf wordt mee
    gehasht als het een gewoon bestand is (CLAUDE.md -> AGENTS.md komt voor); een map achter een link wordt apart
    uitgelezen door `lijst_paden`."""
    h = hashlib.sha256()
    if os.path.islink(pad):
        h.update(b"symlink:" + os.readlink(pad).encode(errors="replace") + b"\0")
        if os.path.isdir(pad):
            return h.hexdigest()
    with os.fdopen(open_regulier(pad, volg=True), "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def nu():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def schrijf_event(pad, a, actie, resultaat, verwijzing, digest):
    regel = {"ts": nu(), "feature": a.feature, "taak": a.taak, "stap": a.stap, "agent": a.agent,
             "actie": actie, "verwijzing": verwijzing, "resultaat": resultaat, "sha256": digest}
    with open(pad, "ab") as f:  # append-only afspraak; het bestand is zelf wijzigbaar
        f.write((json.dumps(regel, ensure_ascii=False) + "\n").encode())


# ---------- omgevingshash ----------
def lijst_paden(worktree, main, home, extra):
    """Alle paden die meetellen. Elke groep (een pad, een wortel-onderdeel) heeft een eigen budget, zodat een grote
    map (bv. een worktree van Claude Code met node_modules) de rest niet kan verdringen. Een bereikte grens komt als
    marker in de lijst; de aanroeper weigert dan (FOUT)."""
    paden, gezien = set(), set()
    claude_worktrees = {os.path.join(os.path.abspath(r), ".claude", "worktrees") for r in (worktree, main)}
    budget = [0]

    def groep(p):
        oud, budget[0] = budget[0], 0  # eigen budget; het budget van een omringende groep blijft staan
        voeg(p)
        budget[0] = oud

    def instructiebronnen(w):
        """Een worktree van Claude Code onder `<wortel>/.claude/worktrees/<naam>` (besluit 1.8): alleen wat een sessie
        als instructie kan laden: zijn .claude/, de instructiebestanden en CLAUDE.md/AGENTS.md/CLAUDE.local.md op
        elke diepte. De rest van die worktree (code, node_modules, bin/obj) wordt niet gehasht."""
        for n in INSTRUCTIEBESTANDEN:
            groep(os.path.join(w, n))
        groep(os.path.join(w, ".claude"))
        paden.update(diepe_instructiebestanden(w))

    def voeg(p, diepte=0):
        """Een bestand of een map (recursief, ook door symlinks naar mappen; begrensd en met lusbeveiliging)."""
        p = os.path.abspath(p)
        budget[0] += 1
        if budget[0] > EXTRA_MAX_PADEN:
            paden.add(os.path.join(p, "[limiet-aantal-bereikt]"))
            return
        if os.path.islink(p):
            paden.add(p)  # de link zelf (readlink) telt mee
        if os.path.isdir(p):
            rp = os.path.realpath(p)
            if rp in gezien:
                return  # lus of al gehasht via een ander pad
            if diepte > EXTRA_MAX_DIEPTE:
                paden.add(os.path.join(p, "[limiet-diepte-bereikt]"))
                return
            gezien.add(rp)
            try:
                namen = sorted(os.listdir(p))
            except OSError:
                paden.add(p)
                return
            for n in namen:
                k = os.path.join(p, n)
                if p in claude_worktrees and os.path.isdir(k):
                    if os.path.islink(k):
                        paden.add(k)
                    instructiebronnen(k)
                else:
                    voeg(k, diepte + 1)
        else:
            paden.add(p)  # ook als hij niet bestaat: aanmaken is dan een afwijking (een dode symlink: readlink telt)

    for root in sorted({worktree, main}):
        for n in INSTRUCTIEBESTANDEN:
            groep(os.path.join(root, n))
        groep(os.path.join(root, ".claude"))
        paden.update(diepe_instructiebestanden(root))
        for sleutel in ("--git-dir", "--git-common-dir"):
            rc, uitv = git(root, "rev-parse", "--absolute-git-dir" if sleutel == "--git-dir" else sleutel)
            if rc == 0:
                gd = os.path.join(root, uitv.decode().strip())
                for onderdeel in (("config",), ("config.worktree",), ("info", "attributes"), ("hooks",)):
                    groep(os.path.join(gd, *onderdeel))
        rc, uitv = git_config_lezen(root, "--get", "core.hooksPath")
        if rc == 0 and uitv.strip():
            groep(os.path.join(root, uitv.decode().strip()))
    for n in ("settings.json", "settings.local.json"):
        groep(os.path.join(home, ".claude", n))
    for p in extra:
        groep(p)
    return sorted(paden)


def diepe_instructiebestanden(root):
    """CLAUDE.md, AGENTS.md en CLAUDE.local.md op elke diepte (begrensd, geen symlinks). Het bereiken van de grens
    wordt zelf als pad vastgelegd, zodat het niet stil gebeurt."""
    gevonden, mappen = set(), 0
    eigen_claude = os.path.join(root, ".claude")  # die map wordt in zijn geheel gehasht (`voeg`), niet hier gescand
    for d, dirs, fs in os.walk(root, followlinks=False):
        diepte = os.path.relpath(d, root).count(os.sep) + (0 if d == root else 1)
        dirs[:] = [x for x in dirs if x not in SCAN_SLA_OVER and not os.path.islink(os.path.join(d, x))
                   and os.path.join(d, x) != eigen_claude]
        mappen += 1
        gevonden.update(os.path.join(d, f) for f in fs if f.lower() in DIEPE_NAMEN)
        if mappen > SCAN_MAX_MAPPEN:
            gevonden.add(os.path.join(root, "[scan-limiet-mappen-bereikt]"))
            break
        if diepte >= SCAN_MAX_DIEPTE:
            if dirs:
                gevonden.add(os.path.join(d, "[scan-limiet-diepte-bereikt]"))
            dirs[:] = []
    return gevonden


def hash_bestanden(worktree, main, home, extra):
    res = {}
    for p in lijst_paden(worktree, main, home, extra):
        try:
            res[p] = hash_bestand(p)
        except FileNotFoundError:
            res[p] = "ontbreekt"
        except OSError:
            res[p] = "onleesbaar-of-geen-gewoon-bestand"
    for root in sorted({worktree, main}):  # effectieve git-config met herkomst
        rc, uitv = git(root, "config", "--list", "--show-origin")
        res["git-config-lijst:" + root] = sha(uitv) if rc == 0 else "ontbreekt"
    return res


def bereikte_grenzen(bestanden):
    return sorted(p for p in bestanden if os.path.basename(p) in GRENS_NAMEN)


def totaal(bestanden):
    return sha("".join(f"{p}\0{h}\n" for p, h in sorted(bestanden.items())).encode())


def cmd_snapshot(a):
    worktree, main = os.path.abspath(a.worktree), os.path.abspath(a.hoofdcheckout)
    home = os.path.abspath(os.path.expanduser(a.home))
    extra = [os.path.abspath(e) for e in a.extra]
    b = hash_bestanden(worktree, main, home, extra)
    grenzen = bereikte_grenzen(b)
    if grenzen:  # fail-closed: geen referentie van een onvolledige hash
        uit({"uitslag": "FOUT", "redenen": [f"grens bereikt, de omgevingshash is niet volledig: {g}" for g in grenzen[:10]]}, 2)
    ref = {"versie": 1, "gemaakt": nu(), "omgevingshash": totaal(b),
           "invoer": {"worktree": worktree, "hoofdcheckout": main, "home": home, "extra": extra}, "bestanden": b}
    with open(a.uit, "w", encoding="utf-8") as f:
        json.dump(ref, f, indent=1, sort_keys=True)
    if a.events:
        schrijf_event(a.events, a, "omgevingshash-referentie", "vastgelegd", a.uit, ref["omgevingshash"])
    uit({"uitslag": "OK", "omgevingshash": ref["omgevingshash"], "aantal": len(b), "referentie": a.uit}, 0)


def cmd_vergelijk(a):
    """ref.json is door agents te wijzigen; de verwachte hash (--verwacht) komt van de hoofdsessie, buiten hun bereik.
    Eerst moet de referentie zelf kloppen met die hash, dan de nieuwe stand (P1-b). Elk verschil is AFWIJKING."""
    with open(a.ref, encoding="utf-8") as f:
        ref = json.load(f)
    i = ref["invoer"]
    oud = ref["bestanden"]
    redenen = []
    if totaal(oud) != a.verwacht:
        redenen.append("referentie is gewijzigd: de hash van de bestandenlijst in ref.json is niet de verwachte hash")
    nieuw = hash_bestanden(i["worktree"], i["hoofdcheckout"], i["home"], i["extra"])
    grenzen = bereikte_grenzen(oud) + bereikte_grenzen(nieuw)
    if grenzen:  # fail-closed: een OK zou niets bewijzen als niet alles is gehasht
        if a.events:
            schrijf_event(a.events, a, "omgevingshash-vergelijking", "FOUT", a.ref, totaal(nieuw))
        uit({"uitslag": "FOUT", "redenen": [f"grens bereikt, de omgevingshash is niet volledig: {g}" for g in sorted(set(grenzen))[:10]]}, 2)
    redenen += [f"gewijzigd: {p}" for p in sorted(oud) if p in nieuw and oud[p] != nieuw[p] and oud[p] != "ontbreekt" and nieuw[p] != "ontbreekt"]
    redenen += [f"toegevoegd: {p}" for p in sorted(nieuw) if (p not in oud or oud[p] == "ontbreekt") and nieuw[p] != "ontbreekt"]
    redenen += [f"verwijderd: {p}" for p in sorted(oud) if oud[p] != "ontbreekt" and nieuw.get(p, "ontbreekt") == "ontbreekt"]
    h = totaal(nieuw)
    if h != a.verwacht and not redenen:
        redenen.append("omgevingshash is niet de verwachte hash (de lijst van gecontroleerde paden is anders dan bij de snapshot)")
    if a.events:
        schrijf_event(a.events, a, "omgevingshash-vergelijking", "OK" if not redenen else "AFWIJKING", a.ref, h)
    uit({"uitslag": "AFWIJKING" if redenen else "OK", "redenen": redenen, "omgevingshash": h,
         "verwachte_hash": a.verwacht, "referentie_hash": ref.get("omgevingshash")}, 1 if redenen else 0)


# ---------- schone worktree, head, pad ----------
def cmd_schoon(a):
    risico = risico_config(a.worktree)
    if risico:  # git status zou bv. filter.*.clean uitvoeren: niet draaien (P2-G)
        uit({"uitslag": "AFWIJKING", "redenen": [f"riskante repo-config, git status niet gedraaid: {k}" for k in risico]}, 1)
    rc, uitv = git(a.worktree, "status", "--porcelain", "--ignored", "-uall", "-z")
    if rc != 0:
        uit({"uitslag": "FOUT", "redenen": ["git status mislukt"]}, 2)
    toegestaan = [".devloop"] + [t.strip("/") for t in a.sta_toe]
    items = uitv.decode(errors="replace").split("\0")
    vuil, i = [], 0
    while i < len(items):
        it = items[i]
        i += 1
        if len(it) < 4:
            continue
        status, pad = it[:2], it[3:]
        if status[0] in "RC":
            i += 1  # oorspronkelijk pad van hernoeming overslaan
        if any(pad.strip("/") == t or pad.startswith(t + "/") for t in toegestaan):
            continue
        vuil.append(f"{status} {pad}")
    uit({"uitslag": "AFWIJKING" if vuil else "OK", "redenen": vuil}, 1 if vuil else 0)


def cmd_head(a):
    rc, uitv = git(a.worktree, "rev-parse", "HEAD")
    if rc != 0:
        uit({"uitslag": "FOUT", "redenen": ["HEAD niet te lezen"]}, 2)
    h = uitv.decode().strip()
    if a.verwacht and h != a.verwacht:
        uit({"uitslag": "AFWIJKING", "head": h, "redenen": [f"HEAD is {h}, verwacht {a.verwacht}"]}, 1)
    uit({"uitslag": "OK", "head": h, "redenen": []}, 0)


def cmd_padvrij(a):
    if os.path.lexists(a.pad):
        uit({"uitslag": "AFWIJKING", "redenen": [f"rapportpad bestaat al: {a.pad}"]}, 1)
    uit({"uitslag": "OK", "redenen": []}, 0)


# ---------- rapportketen ----------
class KopFout(Exception):
    pass


def kop(data):
    """Geeft {veld: bytes van het hele veldblok} uit het kopblok, of None (geen kopblok). Gooit KopFout bij een
    dubbel veld of een regel zonder geldig formaat in het kopblok (P3)."""
    regels = data.split(b"\n")
    k = 0
    while k < len(regels) and regels[k].strip() == b"":
        k += 1
    if k < len(regels) and regels[k].startswith(b"```"):
        k += 1
    if k >= len(regels) or regels[k] != b"---":
        return None
    velden, huidig = {}, None
    for r in regels[k + 1:]:
        if r == b"---":
            return velden
        m = re.match(rb"^([A-Za-z_][A-Za-z0-9_-]*):", r)
        if m:
            huidig = m.group(1).decode()
            if huidig in velden:
                raise KopFout(f"dubbel veld in het kopblok: {huidig}")
            velden[huidig] = r
        elif huidig and (r[:1] in (b" ", b"-", b"\t")) and r.strip():
            velden[huidig] += b"\n" + r
        else:
            raise KopFout(f"regel zonder geldig formaat in het kopblok: {r[:40]!r}")
    return None  # kopblok niet afgesloten


def waarde(blok):
    return blok.split(b":", 1)[1].strip().strip(b"\"'").decode(errors="replace")


def cmd_rapport(a):
    data = lees_regulier(a.rapport)  # een keer lezen; dezelfde bytes worden gehasht en geparsed
    digest = sha(data)
    bericht = sys.stdin.buffer.read(MAX_BYTES + 1) if a.bericht == "-" else lees_regulier(a.bericht)
    redenen = []
    kopjes = []
    for naam, tekst in (("rapport", data), ("eindbericht", bericht)):
        try:
            kopjes.append(kop(tekst))
        except KopFout as e:
            redenen.append(f"{naam}: {e}")
            kopjes.append(KopFout)
    rk, bk = kopjes
    if KopFout in (rk, bk):
        rk = bk = None
        kopfout = True
    else:
        kopfout = False
    if rk is None and not kopfout:
        redenen.append("rapport heeft geen kopblok")
    if bk is None and not kopfout:
        redenen.append("eindbericht heeft geen kopblok bovenaan")
    if rk is not None and bk is not None:
        for v in sorted(set(rk) | set(bk)):
            if v not in bk:
                redenen.append(f"veld ontbreekt in eindbericht: {v}")
            elif v not in rk:
                redenen.append(f"veld ontbreekt in rapport: {v}")
            elif rk[v] != bk[v]:
                redenen.append(f"veld verschilt byte voor byte: {v}")
        verplicht = [x for x in (a.verplicht or "").split(",") if x]
        if a.soort:
            verplicht += VELDEN[a.soort].split(",")
        for eis in verplicht:
            if not any(x in rk for x in eis.split("|")):
                redenen.append(f"verplicht veld ontbreekt in rapport: {eis}")
        if a.head:
            if "commit" in rk and waarde(rk["commit"]) != a.head:
                redenen.append(f"commit {waarde(rk['commit'])} is niet de vaste head {a.head}")
            if "bereik" in rk and not waarde(rk["bereik"]).endswith(".." + a.head):
                redenen.append(f"bereik {waarde(rk['bereik'])} eindigt niet op de vaste head {a.head}")
    if a.events:
        schrijf_event(a.events, a, "rapport-hash", "OK" if not redenen else "ONVOLLEDIG", a.rapport, digest)
    uit({"uitslag": "AFWIJKING" if redenen else "OK", "redenen": redenen, "rapport_sha256": digest},
        1 if redenen else 0)


def main():
    p = argparse.ArgumentParser(prog="integrity-check")
    sub = p.add_subparsers(dest="cmd", required=True)

    def ev(s):
        s.add_argument("--events")
        for n in ("feature", "taak", "stap", "agent"):
            s.add_argument("--" + n, default="")

    s = sub.add_parser("snapshot")
    s.add_argument("--worktree", required=True)
    s.add_argument("--hoofdcheckout", required=True)  # verplicht (1.8): zonder blijft de hoofdcheckout buiten de hash
    s.add_argument("--home", default="~")
    s.add_argument("--extra", action="append", default=[])
    s.add_argument("--uit", required=True)
    ev(s)
    s.set_defaults(f=cmd_snapshot)
    s = sub.add_parser("vergelijk")
    s.add_argument("--ref", required=True)
    s.add_argument("--verwacht", required=True, help="verwachte omgevingshash, bewaard door de hoofdsessie buiten bereik van agents")
    ev(s)
    s.set_defaults(f=cmd_vergelijk)
    s = sub.add_parser("schoon")
    s.add_argument("--worktree", required=True)
    s.add_argument("--sta-toe", action="append", default=[])
    s.set_defaults(f=cmd_schoon)
    s = sub.add_parser("head")
    s.add_argument("--worktree", required=True)
    s.add_argument("--verwacht")
    s.set_defaults(f=cmd_head)
    s = sub.add_parser("pad-vrij")
    s.add_argument("--pad", required=True)
    s.set_defaults(f=cmd_padvrij)
    s = sub.add_parser("rapport")
    s.add_argument("--rapport", required=True)
    s.add_argument("--bericht", required=True, help="bestand met het eindbericht, of - voor stdin")
    s.add_argument("--soort", choices=sorted(VELDEN))
    s.add_argument("--verplicht")
    s.add_argument("--head")
    ev(s)
    s.set_defaults(f=cmd_rapport)
    a = p.parse_args()
    try:
        a.f(a)
    except (OSError, ValueError, KeyError) as e:
        uit({"uitslag": "FOUT", "redenen": [f"{type(e).__name__}: {e}"]}, 2)


if __name__ == "__main__":
    main()
