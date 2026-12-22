#!/usr/bin/env python3
"""padcontrole: PreToolUse-hook van de dev-loop (BOUWPLAN B2; 02-agents.md §3.2 en §3.3).

CONCEPT, NIET GEACTIVEERD. Alleen de Python 3-standaardbibliotheek, geen netwerk.
Start met `python3 -I hook.py --regelmap <map> [--log <bestand>] [--log-hash] [--exit2] [--allow-rapport]`
of `--regels <bestand>` (een vast regelbestand; ontbreekt het, dan fail-closed voor subagents).

Invoer: de hook-JSON van Claude Code op stdin (formaat uit B1: agent_id, agent_type, tool_name,
tool_input.file_path of .command, cwd). Uitvoer: standaard ALLEEN weigeringen (JSON `permissionDecision`
deny met reden); bij al het andere geen uitvoer, zodat de gewone toestemmingsstroom beslist (herstel P1-a:
nooit een allow voor Bash). Alleen met `--allow-rapport` volgt een allow, uitsluitend voor de exacte
rapport-Write. Elke beslissing krijgt een logregel (Bash-commando gemaskeerd en ingekort, of met
`--log-hash` alleen een hash en lengte).

Eerlijke grenzen staan in README.md en TESTUITSLAG.md: Bash is patroonherkenning, geen slot.
"""
import fnmatch
import hashlib
import json
import os
import re
import select
import signal
import stat
import sys
import time

# ---------------------------------------------------------------- namen en rollen

# Volledige namen (plugin:agent) en korte namen van projectagents. Het regelbestand mag dit aanvullen
# of overschrijven via agents.<naam>.rol.
STANDAARD_ROLLEN = {
    "sentinel:sentinel": "sentinel",
    "atlas:atlas": "atlas",
    "atlas:atlas-licht": "atlas",
    "trace": "trace",
    "neo": "neo",
    "neo-licht": "neo",
    "neo-diep": "neo",
    "simplicity-guard": "guard",
    "devloop:simplicity-guard": "guard",
    "task-planner": "planner",
    "devloop:task-planner": "planner",
}
# Buiten de loop (geen regelbestand voor de repo; besluit Carlo, vraag 8): alleen deze rollen worden geweigerd.
BUITEN_LOOP_GEWEIGERD = {"sentinel", "guard"}

SCHRIJF_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
LOOP_ROLLEN = {"neo", "trace", "planner"}   # buiten elke worktree geweigerd zodra er een actieve feature is (P2-A)
MAX_BASH = 4096        # langere Bash-commando's van een subagent worden geweigerd (ReDoS en onleesbaarheid; P2-C)
MAX_REGELBESTAND = 256 * 1024
DEADLINE = 2.0         # seconden voor de beslissing; daarna deny voor een subagent (P2-C)
INSTRUCTIE_NAMEN = {"claude.md", "claude.local.md", "agents.md", ".mcp.json"}  # kleine letters, voor Neo en Trace verboden

# Naamgeving van rapporten (02 §3.1, P2-30). Sleutel: rol. Waarde: (regex voor taakniveau, regex voor _feature).
RAPPORT_NAMEN = {
    "sentinel": (r"review-report-(code|security)-r\d+\.md", r"review-report-feature-r\d+\.md"),
    "trace": (r"test-report-(plan-p\d+|run-r\d+|design-r\d+)\.md", r"test-report-feature-r\d+\.md"),
    "neo": (r"dev-report-r\d+\.md", None),
    "atlas": (r"atlas-verdict-r\d+\.md", r"atlas-verdict-r\d+\.md"),
    "planner": (r"task-brief\.md", None),
}


class Fout(Exception):
    pass


# ---------------------------------------------------------------- logboek

GEHEIM = [  # typische geheimpatronen; het log mag geen bruikbare geheimen bevatten (P3)
    (re.compile(r"(?i)((?:authorization[=:\s]+(?:bearer\s+|basic\s+)?|bearer\s+))\S+"), r"\1***"),
    (re.compile(r"(?i)((?:token|secret|passw(?:or)?d|passwd|api[_-]?key|credential)\w*[=:\s]+)\S+"), r"\1***"),
    (re.compile(r"(://[^/\s:@]+:)[^@\s]+@"), r"\1***@"),
    (re.compile(r"\b(?:gh[pousr]_\w{10,}|sk-[\w-]{10,}|AKIA[0-9A-Z]{12,}|xox[a-z]-[\w-]+)"), "***"),
]
LOG_MAX_BASH = 120


def maskeer(tekst):
    for pat, vervang in GEHEIM:
        tekst = pat.sub(vervang, tekst)
    return tekst


def log_doel(ti, log_hash):
    if isinstance(ti.get("command"), str):
        cmd = ti["command"]
        if log_hash:
            return f"sha256:{hashlib.sha256(cmd.encode()).hexdigest()[:16]} lengte:{len(cmd)}"
        return maskeer(cmd)[:LOG_MAX_BASH]
    return str(ti.get("file_path") or ti.get("notebook_path") or "")[:300]


def schrijf_log(logpad, inv, besluit, reden, extra=None, log_hash=False):
    if not logpad:
        return
    try:
        ti = inv.get("tool_input") if isinstance(inv, dict) else None
        ti = ti if isinstance(ti, dict) else {}
        doel = log_doel(ti, log_hash)
        rec = {
            "t": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "besluit": besluit,
            "reden": reden,
            "agent_type": inv.get("agent_type") if isinstance(inv, dict) else None,
            "agent_id": inv.get("agent_id") if isinstance(inv, dict) else None,
            "tool": inv.get("tool_name") if isinstance(inv, dict) else None,
            "doel": doel,
            "cwd": inv.get("cwd") if isinstance(inv, dict) else None,
        }
        if extra:
            rec.update(extra)
        with open(logpad, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception:
        pass  # een logfout mag nooit de beslissing veranderen


# ---------------------------------------------------------------- regelbestand

def lees_json(pad):
    """Leest alleen een gewoon bestand, zonder te blokkeren (geen FIFO) en zonder een symlink te volgen (P2-B)."""
    fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise Fout("regelbestand is geen gewoon bestand")
        with os.fdopen(fd, "rb", closefd=False) as f:
            ruw = f.read(MAX_REGELBESTAND + 1)
    finally:
        os.close(fd)
    if len(ruw) > MAX_REGELBESTAND:
        raise Fout("regelbestand is te groot")
    data = json.loads(ruw.decode("utf-8"))
    if not isinstance(data, dict):
        raise Fout("regelbestand is geen JSON-object")
    return data


def controleer_regels(r, pad):
    for sleutel in ("feature", "hoofdcheckout", "worktree"):
        if not isinstance(r.get(sleutel), str) or not r[sleutel]:
            raise Fout(f"regelbestand {pad}: veld '{sleutel}' ontbreekt")
    for sleutel in ("hoofdcheckout", "worktree"):
        if not os.path.isabs(r[sleutel]):
            raise Fout(f"regelbestand {pad}: '{sleutel}' is geen absoluut pad")
        if len([d for d in os.path.normpath(r[sleutel]).split("/") if d]) < 2:
            raise Fout(f"regelbestand {pad}: '{sleutel}' is te kort (minstens twee padcomponenten, nooit '/')")
    for h in wortels(r["hoofdcheckout"]):  # 1.8 P3: een worktree in de hoofdcheckout (of andersom) is nooit toegestaan
        for w in wortels(r["worktree"]):
            if onder(w, h) or onder(h, w):
                raise Fout(f"regelbestand {pad}: worktree en hoofdcheckout liggen in elkaar (A4: de worktree staat buiten de repo-map)")
    if not isinstance(r.get("agents", {}), dict):
        raise Fout(f"regelbestand {pad}: 'agents' is geen object")
    return r


def onder(pad, root):
    return pad == root or pad.startswith(root.rstrip("/") + "/")


def wortels(pad_in_regels):
    """Het pad zoals opgegeven en zijn realpath (de worktree zelf mag via een symlink bereikbaar zijn)."""
    reeks = [os.path.normpath(pad_in_regels)]
    try:
        rp = os.path.realpath(pad_in_regels)
        if rp not in reeks:
            reeks.append(rp)
    except Exception:
        pass
    return reeks


def kies_actieve(geldig, r0, pad0):
    """Een actieve feature per hoofdcheckout: het enige regelbestand ervan, of het ene met "actief": true."""
    hc = os.path.normpath(r0["hoofdcheckout"])
    groep = [(r, p) for r, p in geldig if os.path.normpath(r["hoofdcheckout"]) == hc]
    if len(groep) == 1:
        return groep[0][0], groep[0][1], None
    actief = [(r, p) for r, p in groep if r.get("actief") is True]
    if len(actief) == 1:
        return actief[0][0], actief[0][1], None
    return None, None, (f"meerdere regelbestanden voor hoofdcheckout {hc} zonder precies een met \"actief\": true "
                        "(een actieve feature per hoofdcheckout; parallelle features vragen een koppeling agent_id naar feature)")


def lijst_regelbestanden(kaart):
    """02-indeling: <kaart>/<project>/<feature>.json, ook plat <kaart>/<feature>.json. Een map in een projectmap of een
    symlink naar een map is een onbekende indeling (fout). Geeft (paden, fout)."""
    paden = []
    for naam in sorted(os.listdir(kaart)):
        p = os.path.join(kaart, naam)
        m = os.lstat(p).st_mode
        if stat.S_ISDIR(m):
            for sub in sorted(os.listdir(p)):
                sp = os.path.join(p, sub)
                sm = os.lstat(sp).st_mode
                if stat.S_ISDIR(sm):
                    return paden, f"onbekende indeling van de regelmap: map in een projectmap ({sp})"
                if sub.endswith(".json"):
                    paden.append(sp)
        elif stat.S_ISLNK(m) and not naam.endswith(".json"):
            return paden, f"onbekende indeling van de regelmap: symlink {p}"
        elif naam.endswith(".json"):
            paden.append(p)
    return paden, None


def controleer_set(geldig):
    """Samenhang van alle regelbestanden: geen dubbele feature, geen overlappende worktrees (P2-B)."""
    for n, (r, p) in enumerate(geldig):
        for r2, p2 in geldig[n + 1:]:
            if r["feature"] == r2["feature"]:
                return f"dubbele feature {r['feature']!r} in {p} en {p2}"
            a, b = os.path.normpath(r["worktree"]), os.path.normpath(r2["worktree"])
            if onder(a, b) or onder(b, a):
                return f"overlappende worktrees in {p} en {p2}"
    return None


def vind_regels(args, inv):
    """Geeft (regels, regelpad, fout, loop_actief). regels None zonder fout = buiten de loop; loop_actief = er is een
    geldige regelbestand (een feature is actief) maar dit pad of deze cwd hoort bij geen enkele feature."""
    if args.get("regels"):
        pad = args["regels"]
        try:
            return controleer_regels(lees_json(pad), pad), pad, None, False
        except Exception as e:  # ontbreekt, onleesbaar of ongeldig
            return None, pad, f"regelbestand onbruikbaar ({type(e).__name__}: {e})", False
    if args.get("regelmap"):
        kaart = args["regelmap"]
        if not os.path.isdir(kaart):
            return None, None, None, False  # nog nooit een feature gestart: buiten de loop
        cwd = inv.get("cwd")
        cwds = [os.path.normpath(cwd)] if isinstance(cwd, str) and os.path.isabs(cwd) else []
        ti = inv.get("tool_input") if isinstance(inv.get("tool_input"), dict) else {}
        paden = [os.path.normpath(ti[k]) for k in ("file_path", "notebook_path")
                 if isinstance(ti.get(k), str) and os.path.isabs(ti[k])]
        bestanden, indelingsfout = lijst_regelbestanden(kaart)
        if indelingsfout:
            return None, None, indelingsfout, False
        geldig, kapot = [], None
        for pad in bestanden:
            try:
                geldig.append((controleer_regels(lees_json(pad), pad), pad))
            except Exception as e:
                kapot = kapot or f"regelbestand {pad} onbruikbaar ({type(e).__name__}: {e})"
        samenhang = controleer_set(geldig)
        if samenhang:
            return None, None, "regelbestanden onderling in strijd: " + samenhang, False
        # Welke hoofdcheckout is bedoeld? Voorrang: bestandspad in een worktree, dan cwd in een worktree, dan iets
        # onder een hoofdcheckout. Daarna geldt de ACTIEVE feature van die hoofdcheckout (P2-1): het pad dat de
        # agent zelf kiest bepaalt de feature niet meer; schrijven in de worktree van een andere feature valt buiten
        # de worktree van de actieve feature en wordt geweigerd.
        for zoek, sleutels in ((paden, ("worktree",)), (cwds, ("worktree",)),
                               (paden + cwds, ("worktree", "hoofdcheckout"))):
            for r0, pad0 in geldig:
                for sl in sleutels:
                    if any(onder(z, root) for root in wortels(r0[sl]) for z in zoek):
                        return kies_actieve(geldig, r0, pad0) + (False,)
        if kapot:
            return None, None, kapot, False  # een kapot bestand kan het relevante zijn: fail-closed voor subagents
        return None, None, None, bool(geldig)
    return None, None, "hook zonder --regels of --regelmap gestart", False


# ---------------------------------------------------------------- padcontrole

def normaliseer(pad):
    """Lexicaal controleren: absoluut, geen '..', geen NUL. Geeft genormaliseerd pad of gooit Fout."""
    if not isinstance(pad, str) or not pad:
        raise Fout("geen pad opgegeven")
    if "\0" in pad:
        raise Fout("pad bevat een NUL-teken")
    if not os.path.isabs(pad):
        raise Fout("relatief pad geweigerd")
    if ".." in pad.split("/"):
        raise Fout("'..' in het pad geweigerd")
    return os.path.normpath(pad)


def relatief_in(pad, root_opgegeven):
    """Pad onder root? Geeft (rel, root_real) of None. Symlinks onder de root worden geweigerd (Fout)."""
    for root in wortels(root_opgegeven):
        if onder(pad, root):
            rel = pad[len(root):].lstrip("/")
            root_real = os.path.realpath(root_opgegeven)
            cur = root_real
            for deel in [d for d in rel.split("/") if d]:
                cur = os.path.join(cur, deel)
                if os.path.islink(cur):
                    raise Fout(f"symlink in het pad geweigerd: {deel}")
                if not os.path.lexists(cur):
                    break
            # realpath van de bovenliggende map van het doel (bestaat het doel nog niet: dichtstbijzijnde bestaande map)
            ouder = os.path.dirname(os.path.join(root_real, rel))
            while ouder and not os.path.lexists(ouder):
                ouder = os.path.dirname(ouder)
            if os.path.realpath(ouder) != os.path.normpath(ouder) or not onder(os.path.realpath(ouder), root_real):
                raise Fout("bovenliggende map valt na realpath buiten de worktree")
            cel = os.path.join(root_real, rel)
            if os.path.isfile(cel) and not os.path.islink(cel) and os.stat(cel).st_nlink > 1:
                raise Fout("bestand met meerdere harde links geweigerd (F3: kan naar buiten de worktree wijzen)")
            return rel, root_real
    return None


def glob_of_voorvoegsel(rel, patroon):
    """Voorvoegsel per padsegment; een jokerteken loopt nooit over een '/' heen (P2-6). Hoofdletters tellen niet."""
    delen_p, delen_r = patroon.strip("/").lower().split("/"), rel.lower().split("/")
    return len(delen_r) >= len(delen_p) and all(fnmatch.fnmatchcase(r, p) for r, p in zip(delen_r, delen_p))


def beschermd_in_worktree(rel, r, eigen_rapport):
    """Verboden voor Neo en Trace binnen de worktree. Geeft reden of None."""
    delen = [d.lower() for d in rel.split("/")]  # .GIT en .Claude tellen als .git en .claude (P3)
    if ".git" in delen:
        return ".git/ is verboden"
    if ".claude" in delen:
        return ".claude/ is verboden"
    if any(d.startswith(".env") for d in delen):
        return ".env* is verboden"
    if delen[-1] in INSTRUCTIE_NAMEN:  # op elke diepte (P2-5; voorstel voor 02 par. 3.1 en 3.2)
        return f"{rel.split('/')[-1]} is verboden (instructiebestand, op elke diepte)"
    verdict = (r.get("verdictmap") or "docs/architecture/verdicts").strip("/").lower()
    if rel.lower() == verdict or rel.lower().startswith(verdict + "/"):
        return "de verdictmap is verboden"
    if delen[0] == ".devloop" and rel != eigen_rapport:
        return ".devloop/ is verboden behalve het eigen rapportpad"
    return None


def eigen_rapportpad(rol, entry, r):
    """Valideert het rapportpad uit de regels tegen de naamgeving; geeft rel pad of None (geen) of gooit Fout."""
    rp = entry.get("rapportpad") if isinstance(entry, dict) else None
    if rp is None:
        return None
    if not isinstance(rp, str) or os.path.isabs(rp) or ".." in rp.split("/"):
        raise Fout("rapportpad in de regels is ongeldig (moet relatief aan de worktree zijn)")
    rp = os.path.normpath(rp)
    delen = rp.split("/")
    naam_taak, naam_feat = RAPPORT_NAMEN.get(rol, (None, None))
    feature = r["feature"]
    if rol == "atlas":
        verdict = (r.get("verdictmap") or "docs/architecture/verdicts").strip("/")
        if rp.startswith(verdict + "/") and re.fullmatch(naam_taak, delen[-1]):
            return rp
    if len(delen) == 4 and delen[0] == ".devloop" and delen[1] == feature:
        if delen[2] == "_feature":
            if naam_feat and re.fullmatch(naam_feat, delen[3]):
                return rp
        elif re.fullmatch(naam_taak or "(?!)", delen[3]):
            return rp
    raise Fout(f"rapportpad '{rp}' past niet bij de naamgeving voor rol {rol}")


RAPPORT = "rapport: "  # voorvoegsel van de reden bij een allow voor de exacte rapport-Write


def beoordeel_schrijven(inv, r, regelpad, rol, entry):
    """Schrijftools van een subagent. Geeft (besluit, reden). besluit: allow of deny."""
    tool = inv.get("tool_name")
    ti = inv.get("tool_input") if isinstance(inv.get("tool_input"), dict) else {}
    ruw = ti.get("notebook_path") if tool == "NotebookEdit" else ti.get("file_path")
    try:
        pad = normaliseer(ruw)
    except Fout as e:
        return "deny", str(e)

    # onbeschermde verwijzingen naar de regels en het hookscript zelf, ook binnen de worktree
    beschermde_abs = {os.path.realpath(os.path.abspath(__file__)), os.path.normpath(os.path.abspath(__file__))}
    if regelpad:
        beschermde_abs |= {os.path.normpath(regelpad), os.path.realpath(regelpad)}
    if r.get("hookscript"):
        beschermde_abs |= {os.path.normpath(r["hookscript"]), os.path.realpath(r["hookscript"])}
    if any(pad == b or onder(pad, b) for b in beschermde_abs):
        return "deny", "regels of hookscript zijn verboden"

    if rol in ("guard",):
        return "deny", "deze agent mag niets schrijven"
    if rol == "onbekend":
        return "deny", "agent_type niet bekend in de regels: schrijven geweigerd (fail-closed)"

    try:
        eigen = eigen_rapportpad(rol, entry, r) if rol in RAPPORT_NAMEN else None
    except Fout as e:
        return "deny", str(e)

    try:
        gevonden = relatief_in(pad, r["worktree"])
    except Fout as e:
        return "deny", str(e)
    if gevonden is None:
        return "deny", "pad buiten de worktree van de feature"
    rel, root_real = gevonden

    if rol in ("sentinel", "atlas", "planner"):
        if not eigen:
            return "deny", "geen rapportpad in de regels voor deze stap: niets toegestaan"
        if tool != "Write":
            return "deny", "alleen Write op het rapportpad is toegestaan"
        if rel != eigen:
            return "deny", f"alleen het rapportpad van de opdracht ({eigen}) is toegestaan"
        if os.path.lexists(os.path.join(root_real, rel)):
            return "deny", "het rapport bestaat al: overschrijven is verboden"
        return "allow", RAPPORT + "Write op het eigen rapportpad"

    # Neo en Trace
    reden = beschermd_in_worktree(rel, r, eigen)
    if reden:
        return "deny", reden
    if rol == "neo":
        if rel == eigen:
            if tool != "Write":
                return "deny", "het ontwikkelrapport wordt alleen met Write geschreven"
            if os.path.lexists(os.path.join(root_real, rel)):
                return "deny", "het rapport bestaat al: overschrijven is verboden"
            return "allow", RAPPORT + "Write op het eigen ontwikkelrapport"
        return "allow", "binnen de worktree, buiten de verboden paden"
    if rol == "trace":
        if eigen and rel == eigen:
            if tool != "Write":
                return "deny", "het testrapport wordt alleen met Write geschreven"
            if os.path.lexists(os.path.join(root_real, rel)):
                return "deny", "het rapport bestaat al: overschrijven is verboden"
            return "allow", RAPPORT + "Write op het eigen testrapport"
        mappen = list(r.get("testmappen") or []) + list(entry.get("testmappen") or [] if isinstance(entry, dict) else [])
        if any(glob_of_voorvoegsel(rel, m) for m in mappen):
            return "allow", "in een testmap"
        return "deny", "buiten de testmappen en het eigen testrapport"
    return "deny", f"rol {rol} niet afgehandeld (fail-closed)"


def waarschuwing_hoofd(inv, r, regelpad):
    """De hoofdsessie wordt nooit geweigerd (besluit Carlo; versoepelt 02 par. 3.2, voorstel volgt apart). Wel een
    waarschuwing in het log bij het hookscript, het regelbestand of een pad uit `hoofdsessie_verboden`."""
    ti = inv.get("tool_input") if isinstance(inv.get("tool_input"), dict) else {}
    try:
        pad = normaliseer(ti.get("notebook_path") if inv.get("tool_name") == "NotebookEdit" else ti.get("file_path"))
    except Fout:
        return None
    verboden = {os.path.normpath(os.path.abspath(__file__)), os.path.realpath(os.path.abspath(__file__))}
    if regelpad:
        verboden |= {os.path.normpath(regelpad), os.path.realpath(regelpad)}
    if r.get("hookscript"):
        verboden |= {os.path.normpath(r["hookscript"]), os.path.realpath(r["hookscript"])}
    if pad in verboden or any(isinstance(g, str) and fnmatch.fnmatch(pad, g) for g in r.get("hoofdsessie_verboden") or []):
        return f"WAARSCHUWING hoofdsessie schrijft aan een beschermd bestand: {pad}"
    return None


# ---------------------------------------------------------------- Bash

# git-aanroepen herkennen met een tokenizer in plaats van een regex met geneste kwantoren (die liep exponentieel: P2-C)
TOKEN = re.compile(r"""\"[^\"]*\"|'[^']*'|[^\s\"']+""")
SCHEIDER = re.compile(r"[;&|\n`()]")
GIT_OPTIE_MET_WAARDE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path", "--config-env", "--super-prefix"}


def segmenten(cmd):
    """Splitst op ; & | newline ` ( ) buiten aanhalingstekens (1.8: `sh -c 'cd x && git clean'` blijft heel)."""
    res, huidig, q = [], [], None
    for c in cmd:
        if q:
            huidig.append(c)
            if c == q:
                q = None
        elif c in "\"'":
            q = c
            huidig.append(c)
        elif c in ";&|\n`()":
            res.append("".join(huidig))
            huidig = []
        else:
            huidig.append(c)
    res.append("".join(huidig))
    return res


def thuis():
    return os.environ.get("HOME") or os.path.expanduser("~")


def los_pad(tok, basis):
    """Een padtoken lexicaal oplossen (1.8 P2c): ~ en $HOME uitbreiden, relatief aan `basis` (de werkmap; None =
    onbekend), normpath (dus ook `..`, `/./` en `//`). Geeft None als het niet te bepalen is ($variabele, `...`)."""
    t = tok
    if t == "~" or t.startswith("~/"):
        t = thuis() + t[1:]
    elif t.startswith("~"):
        t = os.path.expanduser(t)
    t = re.sub(r"^\$\{?HOME\}?(?=/|$)", thuis(), t)
    if "$" in t or "`" in t or "\0" in t:
        return None
    if not t.startswith("/"):
        if basis is None:
            return None
        t = basis.rstrip("/") + "/" + t
    return re.sub(r"^/{2,}", "/", os.path.normpath(t))


def zonder_aanhaling(t):
    return t.strip("\"'")


GREP_FAMILIE = {"grep", "egrep", "fgrep", "rg", "ag", "ack"}


def alleen_tekst(toks, i, kaal):
    """1.9 (B2c P3-8): een tussen aanhalingstekens geplaatste tekst is een zoekpatroon of een commitboodschap en geen
    commando (`grep 'git push' x`, `git commit -m "leg git push uit"`), tenzij er een commandosubstitutie in staat
    (`$(` of een backtick: die voert wel uit). `bash -c "..."`, `eval "..."` en `echo "git push" | sh` blijven herkend."""
    if "$(" in kaal or "`" in kaal:
        return False
    vorige = zonder_aanhaling(toks[i - 1]) if i > 0 else ""
    eerste = os.path.basename(zonder_aanhaling(toks[0])) if toks else ""
    return eerste in GREP_FAMILIE or vorige == "--message" or re.fullmatch(r"-[A-Za-z]*m", vorige) is not None


def git_aanroepen(cmd, cwd=None, diepte=0):
    """Elke git-aanroep in cmd als (subcommando, rest-tokens, werkmap, opties): met opties ervoor, via een pad
    (/usr/bin/git), na env, en binnen aanhalingstekens (sh -c 'git push'). `werkmap` volgt `cd` en `git -C` (lexicaal;
    None = niet te bepalen), `opties` is de lijst van --git-dir en --work-tree die voorkwamen (1.8 P2a)."""
    res = []
    huidig = os.path.normpath(cwd) if isinstance(cwd, str) and os.path.isabs(cwd) else None
    for seg in segmenten(cmd):
        toks = TOKEN.findall(seg)
        eerste = [zonder_aanhaling(x) for x in toks[:1]]
        if eerste in (["cd"], ["pushd"]):
            doel = next((zonder_aanhaling(x) for x in toks[1:] if not x.startswith("-")), None)
            huidig = los_pad(doel, huidig) if doel else los_pad("~", huidig)
        for i, t in enumerate(toks):
            kaal = zonder_aanhaling(t)
            if diepte < 3 and len(t) > 2 and t[0] in "\"'" and t[-1] == t[0] and re.search(r"\s", kaal) \
                    and not alleen_tekst(toks, i, kaal):
                res += git_aanroepen(kaal, huidig, diepte + 1)
            if os.path.basename(kaal) != "git":
                continue
            j, map_, opties = i + 1, huidig, []
            while j < len(toks):
                o = zonder_aanhaling(toks[j])
                if o in GIT_OPTIE_MET_WAARDE or o.startswith(("--git-dir=", "--work-tree=")):
                    if o == "-C":
                        w = zonder_aanhaling(toks[j + 1]) if j + 1 < len(toks) else ""
                        map_ = los_pad(w, map_) if w else map_
                    if o.startswith(("--git-dir", "--work-tree")):
                        opties.append(o.split("=")[0])
                    j += 1 if "=" in o else 2
                elif o.startswith("-"):
                    j += 1
                else:
                    break
            if j < len(toks):
                res.append((zonder_aanhaling(toks[j]), [zonder_aanhaling(x) for x in toks[j + 1:]], map_, opties))
    return res


def binnen(pad, wortel_lijst):
    """Ligt `pad` (lexicaal en na realpath) onder een van de wortels?"""
    if pad is None:
        return False
    return any(onder(k, w) for k in {pad, os.path.realpath(pad)} for w in wortel_lijst)


def git_verboden(cmd, rol, cwd=None, eigen=None):
    """Reden of None. Bouwers (neo, trace): push, reset --hard, branch/tag verwijderen, config schrijven, en (1.8 P2a)
    elke git die wijzigt buiten de eigen worktree (`eigen` = de wortels ervan): via cwd, `cd`, `git -C`, --git-dir of
    --work-tree. Alle anderen met Bash (alleen lezen): elk git-subcommando dat wijzigt."""
    for sub, rest, map_, opties in git_aanroepen(cmd, cwd):
        if rol in ("neo", "trace"):
            if sub in ("push", "send-pack", "http-push"):
                return "git push"
            if sub == "reset" and "--hard" in rest:
                return "git reset --hard"
            if (sub == "branch" and any(x in ("-d", "-D", "--delete") for x in rest)) or \
                    (sub == "tag" and any(x in ("-d", "--delete") for x in rest)):
                return "branch of tag verwijderen"
            if sub == "config" and not any(x in ("--get", "--get-all", "--list", "-l", "--show-origin") for x in rest):
                return "git config (schrijven)"
            if eigen is not None and sub in GIT_WIJZIG and not (sub == "worktree" and rest[:1] == ["list"]):
                if opties:
                    return "git met --git-dir of --work-tree die wijzigt (alleen de eigen worktree is toegestaan)"
                if not binnen(map_, eigen):
                    return f"git die wijzigt buiten de eigen worktree (werkmap {map_ or 'onbekend'})"
                if sub in ("worktree", "init", "clone"):
                    return f"git {sub} (beheer van worktrees en repo's is voor de hoofdsessie)"
        elif sub in GIT_WIJZIG:
            return "git die wijzigt"
    return None


VEILIGE_OMLEIDING = re.compile(r"(\d*>&\d+|&>\s*/dev/null|\d*>>?\s*/dev/(?:null|stderr|stdout))")

# Schrijfvormen op bestanden (zonder git)
FS_SCHRIJF = [
    ("omleiding >", None),  # speciaal: na het weghalen van 2>&1 en >/dev/null
    ("tee", r"\b(?:tee|sponge)\b"),
    ("sed -i", r"\bsed\b[^|;&]*\s(?:-[A-Za-z]*i[A-Za-z]*\b|--in-place)"),
    ("perl/ruby -i", r"\b(?:perl|ruby)\b[^|;&]*\s-[A-Za-z]*i"),
    ("awk -i inplace", r"\bawk\b[^|;&]*\s-i\s*inplace"),
    ("bestandscommando", r"\b(?:cp|mv|rm|rmdir|mkdir|touch|ln|chmod|chown|truncate|dd|install|patch|unlink|shred|rsync|mkfifo|mknod)\b"),
    ("uitpakken", r"\b(?:unzip|cpio)\b|\btar\b[^|;&]*\s(?:-[A-Za-z]*x|--extract\b|--get\b)|\btar\s+[A-Za-z]*x"),
    ("find -delete/-exec", r"\bfind\b[^|;&]*\s(?:-delete|-exec|-execdir|-fprint\w*|-fls)\b"),
    ("sort -o", r"\bsort\b[^|;&]*\s-o\b"),
    ("curl naar bestand", r"\bcurl\b[^|;&]*\s(?:-[A-Za-z]*[oO]\b|--output|--remote-name|-J\b)"),
    ("wget (schrijft standaard een bestand)", r"\bwget\b(?![^|;&]*\s(?:-[A-Za-z]*O\s*-(?:\s|$)|--output-document=-))"),
    ("--output= (bv. git diff --output)", r"\bgit\b[^|;&]*\s--output(?:=|\s)"),
    ("inline interpreter met schrijven", None),  # speciaal: zie inline_schrijft (geen regex met [\s\S]*: P2-C)
]
# git die de repo of de werkmap verandert
GIT_WIJZIG = {"commit", "add", "push", "checkout", "switch", "reset", "rebase", "merge", "apply", "am", "cherry-pick",
              "revert", "stash", "restore", "clean", "rm", "mv", "tag", "branch", "config", "worktree", "update-index",
              "update-ref", "init", "clone", "fetch", "pull", "gc", "prune", "submodule", "notes", "filter-branch",
              "send-pack", "http-push"}
# Code laten uitvoeren via git (alle rollen met Bash): alias, pager, fsmonitor, externe diff, filters, omgevingsvariabelen
GIT_CODE = [
    ("git -c met alias/pager/fsmonitor/filter", r"(?i)\s-c\s+[\"']?(?:alias\.|core\.(?:fsmonitor|hookspath|sshcommand|editor|pager|askpass)|"
                                              r"diff\.external|credential\.helper|filter\.|protocol\.ext)"),
    ("git-omgevingsvariabele die code of config zet", r"\bGIT_(?:EXTERNAL_DIFF|SSH_COMMAND|SSH|ASKPASS|PAGER|EDITOR|CONFIG_\w+|DIR|WORK_TREE)="),
]
READONLY_PATRONEN = [
    ("gh die schrijft", r"\bgh\s+(?:pr\s+(?:merge|review|comment|create|edit|close|reopen|ready)|issue\s+\w+|api|release|repo\s+\w+|workflow\s+run)\b"),
]
# Voor Neo en Trace (02 §3.3): niet pushen of samenvoegen, geen harde reset, geen branches of tags verwijderen.
# Dit is een extra laag; de echte bescherming van main is branch protection op de remote (P2-2).
BOUWER_VERBODEN = [
    ("gh pr merge", r"\bgh\s+pr\s+merge\b"),
    ("core.fsmonitor/hooksPath/sshCommand", r"(?i)\bcore\.(?:fsmonitor|hookspath|sshcommand|editor|pager|askpass)\b"),
]


def ontsluier(cmd):
    """Haalt eenvoudige verhulling weg (c\\p, c''p) voor de patroonherkenning (P3)."""
    return re.sub(r"\\(?=\S)", "", cmd.replace("''", "").replace('""', ""))


INLINE_INTERPRETER = re.compile(r"\b(?:python[\d.]*|node|nodejs|perl|ruby|php|deno|bun)\b[^|;&]*\s-[A-Za-z]*[ceE]\b")
INLINE_SCHRIJF = re.compile(r"open\s*\(|write|unlink|remove|rename|rmtree|copyfile|copy2|shutil|mkdir|makedirs|truncate|os\.system|subprocess|spawn|exec|fs\.")


def inline_schrijft(cmd):
    return INLINE_INTERPRETER.search(cmd) is not None and INLINE_SCHRIJF.search(cmd) is not None


def fs_schrijf_treffers(cmd):
    """Namen van de schrijfvormen die in de commandotekst herkenbaar zijn."""
    treffers = []
    zonder_veilig = VEILIGE_OMLEIDING.sub(" ", cmd)
    for naam, pat in FS_SCHRIJF:
        if pat is None:
            if (">" in zonder_veilig) if naam.startswith("omleiding") else inline_schrijft(cmd):
                treffers.append(naam)
        elif re.search(pat, cmd):
            treffers.append(naam)
    return treffers


def beschermde_tekens(r, regelpad):
    """Lijst (tekst, op_padgrens). Een hoofdcheckout telt alleen als padgrens (/x/repo, niet /x/repo-worktrees); P2-3."""
    tek = [(t, False) for t in (".git/hooks", ".git/config", ".git/info", ".gitattributes", ".gitmodules",
                                ".devloop", "CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".mcp.json", ".env", "core.hooksPath")]
    tek.append((".git", True))  # 1.8 P3: ook het .git-bestand van de worktree en .git/HEAD (niet .gitignore: de grens)
    tek.append((".claude", True))  # F5: ook zonder slash erachter (rm -rf <hc>/.claude); op een woordgrens
    tek.append(((r.get("verdictmap") or "docs/architecture/verdicts").strip("/"), False))
    tek.append((os.path.abspath(__file__), False))
    if regelpad:
        tek.append((os.path.abspath(regelpad), False))
        tek.append((os.path.dirname(os.path.abspath(regelpad)), True))
    if r.get("hookscript"):
        tek.append((r["hookscript"], False))
    tek.append((os.path.normpath(r["hoofdcheckout"]), True))  # de hele hoofdcheckout (controleer_regels weigert een worktree erin)
    return [t for t in tek if t[0]]


ENV_PAD = r"(?<![\w)\]?!])\.env"  # 1.9 (B2c P3-7): `.env` als padnaam; niet in System.Environment, process.env, app?.Environment


def raakt(tekst, cmd):
    t, grens = tekst
    pat = (ENV_PAD if t == ".env" else re.escape(t)) + (r"(?=$|[/\s\"'`;|&<>)*?\[{,}])" if grens else "")
    if re.search(pat, cmd, re.I) is not None:  # .GIT en .Claude tellen mee (P3)
        return True
    zonder = re.sub(r"[\"'`]", "", cmd)  # F5: verhulling met aanhalingstekens (.cl"a"ude/)
    return zonder != cmd and re.search(pat, zonder, re.I) is not None


BESCHERMDE_NAMEN = (".claude", ".git", ".devloop", ".env", ".mcp.json", ".gitattributes", ".gitmodules",
                    "claude.md", "claude.local.md", "agents.md")  # kleine letters; voor glob- en brace-herkenning (1.8 P2d)


def accolades(t, max_varianten=64):
    """Bash-accoladeuitbreiding {a,b} (met komma), begrensd. `{.claude,}` wordt ['.claude', '']."""
    uit_ = [t]
    for _ in range(6):
        nieuw, geen = [], True
        for x in uit_:
            m = re.search(r"\{([^{}]*,[^{}]*)\}", x)
            if not m:
                nieuw.append(x)
                continue
            geen = False
            nieuw += [x[:m.start()] + d + x[m.end():] for d in m.group(1).split(",")]
        uit_ = nieuw[:max_varianten]
        if geen:
            break
    return uit_


def glob_raakt_naam(komp):
    """Kan dit padonderdeel (met * ? [ ] of na accolade-uitbreiding) een beschermde naam zijn? Een jokerteken aan het
    begin van een naam raakt in Bash geen dotbestand, dus alleen onderdelen die met een punt of [ beginnen tellen."""
    k = komp.lower()
    if k in BESCHERMDE_NAMEN:
        return k
    if any(c in k for c in "*?[") and k[:1] in ".[":
        for n in BESCHERMDE_NAMEN:
            if fnmatch.fnmatchcase(n, k):
                return n
    return None


def kandidaten(tok):
    """Mogelijke paden in een token: het token zelf, de waarde achter `=` (--output=pad), zonder omleidingsteken."""
    t = re.sub(r"^\d*[<>]+&?", "", zonder_aanhaling(tok))
    res = [t]
    if "=" in t and t.startswith("-"):
        res.append(t.split("=", 1)[1])
    return [x for x in res if x and not x.startswith("-")]


def pad_tokens_raken(cmd, cwd, zones, diepte=0):
    """1.8 P2c/d: elk padtoken van een commando met een schrijfvorm: ~ en $HOME uitbreiden, relatief aan de werkmap
    (volgt `cd`), accolades uitbreiden, normpath. Raakt het een beschermd pad (hoofdcheckout, regels, hookscript) of kan
    een glob/accolade een beschermde naam (.claude, .git, ...) zijn, dan een reden. Lexicaal en tekstueel: een pad via
    een variabele, een commandosubstitutie of een bestaande symlink buiten de worktree herkent dit niet."""
    huidig = os.path.normpath(cwd) if isinstance(cwd, str) and os.path.isabs(cwd) else None
    for seg in segmenten(cmd):
        toks = TOKEN.findall(seg)
        if toks[:1] and zonder_aanhaling(toks[0]) in ("cd", "pushd"):
            doel = next((zonder_aanhaling(x) for x in toks[1:] if not x.startswith("-")), None)
            huidig = los_pad(doel, huidig) if doel else los_pad("~", huidig)
        for t in toks:
            kaal = zonder_aanhaling(t)
            if diepte < 3 and len(t) > 2 and t[0] in "\"'" and t[-1] == t[0] and re.search(r"\s", kaal):
                reden = pad_tokens_raken(kaal, huidig, zones, diepte + 1)
                if reden:
                    return reden
            if re.search(r"\s", kaal):
                continue
            for kand in kandidaten(t):
                for var in accolades(kand):
                    for komp in var.split("/"):
                        naam = glob_raakt_naam(komp) if any(c in komp for c in "*?[") or var != kand else None
                        if naam:
                            return f"jokerteken of accolade in '{t}' kan het beschermde '{naam}' raken"
                    p = los_pad(var, huidig)
                    if p is None:
                        continue
                    for c in {p, os.path.realpath(p)}:
                        for z in zones:
                            if onder(c, z):
                                return f"padtoken '{t}' wijst naar het beschermde pad '{z}'"
    return None


def beoordeel_bash(inv, r, regelpad, rol):
    cmd = (inv.get("tool_input") or {}).get("command") if isinstance(inv.get("tool_input"), dict) else None
    if not isinstance(cmd, str) or not cmd.strip():
        return "deny", "geen commando"
    if rol == "guard" or rol == "planner":
        return "deny", "deze agent heeft geen Bash"
    if len(cmd) > MAX_BASH:
        return "deny", f"Bash-commando langer dan {MAX_BASH} tekens: geweigerd"
    cmd = ontsluier(cmd)
    for naam, pat in GIT_CODE:
        if re.search(pat, cmd):
            return "deny", f"Bash: {naam} is verboden"
    cwd = inv.get("cwd")
    eigen = wortels(r["worktree"]) if rol in ("neo", "trace") else None
    reden = git_verboden(cmd, rol, cwd, eigen)
    if reden and rol in ("neo", "trace"):
        return "deny", f"Bash: {reden} is verboden voor deze agent"
    if rol in ("neo", "trace"):
        for naam, pat in BOUWER_VERBODEN:
            if re.search(pat, cmd):
                return "deny", f"Bash: {naam} is verboden voor deze agent"
        treffers = fs_schrijf_treffers(cmd)
        if treffers:
            cwd_ok = isinstance(cwd, str) and os.path.isabs(cwd) and binnen(os.path.normpath(cwd), eigen)
            if not cwd_ok:  # 1.8 P2b: een subagent zonder isolatie krijgt de cwd van de hoofdsessie
                return "deny", (f"Bash: schrijfvorm ({', '.join(treffers)}) terwijl de cwd niet in de eigen worktree "
                                f"ligt ({cwd!r}): geweigerd")
            tekens = beschermde_tekens(r, regelpad)
            for t in tekens:
                if raakt(t, cmd):
                    return "deny", f"Bash: schrijfvorm ({', '.join(treffers)}) in combinatie met beschermd pad '{t[0]}'"
            zones = [t for t, _ in tekens if t.startswith("/")]
            reden = pad_tokens_raken(cmd, cwd, zones)
            if reden:
                return "deny", f"Bash: schrijfvorm ({', '.join(treffers)}): {reden}"
        return "ongemoeid", "Bash zonder herkende verboden vorm: de gewone toestemmingsstroom beslist (geen allow)"
    # sentinel, atlas, onbekend: alleen lezen
    treffers = fs_schrijf_treffers(cmd)
    if reden:
        treffers.append(reden)
    for naam, pat in READONLY_PATRONEN:
        if re.search(pat, cmd):
            treffers.append(naam)
    if treffers:
        return "deny", "Bash: schrijfvorm herkend (" + ", ".join(treffers) + ")"
    return "ongemoeid", "Bash zonder herkende schrijfvorm: de gewone toestemmingsstroom beslist (geen allow)"


# ---------------------------------------------------------------- hoofdbeslissing

def rol_van(agent_type, r):
    entry = (r.get("agents") or {}).get(agent_type) if r else None
    if isinstance(entry, dict) and isinstance(entry.get("rol"), str):
        return entry["rol"], entry
    rol = STANDAARD_ROLLEN.get(agent_type)
    if rol:
        return rol, entry if isinstance(entry, dict) else {}
    return "onbekend", {}


def beschermd_hook_en_regels(inv, args, tool):
    """Een subagent mag nooit het hookscript of de regels schrijven, ook niet buiten de loop. Geeft reden of None."""
    vast = {os.path.normpath(os.path.abspath(__file__)), os.path.realpath(os.path.abspath(__file__))}
    wortel = [args[k] for k in ("regels", "regelmap") if args.get(k)]
    for w in wortel:
        vast |= {os.path.normpath(w), os.path.realpath(w)}
    ti = inv.get("tool_input") if isinstance(inv.get("tool_input"), dict) else {}
    if tool == "Bash":
        cmd = ti.get("command")
        if isinstance(cmd, str) and len(cmd) > MAX_BASH:
            return f"Bash-commando langer dan {MAX_BASH} tekens: geweigerd"
        if isinstance(cmd, str) and fs_schrijf_treffers(ontsluier(cmd)):
            for v in vast:
                if v in cmd:
                    return "Bash-schrijfvorm op het hookscript of de regels is verboden"
        return None
    try:
        pad = normaliseer(ti.get("notebook_path") if tool == "NotebookEdit" else ti.get("file_path"))
    except Fout:
        return None  # de gewone beoordeling weigert dit
    if any(pad == v or onder(pad, v) for v in vast):
        return "het hookscript en de regels zijn verboden voor subagents"
    return None


def beslis(inv, args):
    """Geeft (besluit, reden, extra). besluit: allow, deny of ongemoeid."""
    tool = inv.get("tool_name")
    if tool == "Agent" or tool == "Task":
        return "ongemoeid", "de Agent-aanroep wordt niet beoordeeld", {}

    heeft_id = inv.get("agent_id") not in (None,) and "agent_id" in inv
    heeft_type = inv.get("agent_type") not in (None,) and "agent_type" in inv
    hoofd = not heeft_id and not heeft_type
    if heeft_id and not (isinstance(inv.get("agent_type"), str) and inv.get("agent_type")):
        return "deny", "agent_id zonder bekende agent_type: geweigerd (fail-closed)", {}
    at = inv.get("agent_type")
    if not hoofd and not isinstance(at, str):
        return "deny", "agent_type is geen tekst: geweigerd (fail-closed)", {}

    if not hoofd and tool in SCHRIJF_TOOLS | {"Bash"}:  # los van "in de loop": hookscript en regelmap (P2-A)
        reden = beschermd_hook_en_regels(inv, args, tool)
        if reden:
            return "deny", reden, {}
    r, regelpad, fout, loop_actief = vind_regels(args, inv)
    extra = {"regels": regelpad}
    if fout:
        if hoofd:
            return "ongemoeid", f"regelfout, hoofdsessie ongemoeid: {fout}", extra
        return "deny", f"regelfout, subagent geweigerd (fail-closed): {fout}", extra

    if r is None:  # buiten de loop
        if hoofd:
            return "ongemoeid", "buiten de loop: hoofdsessie ongemoeid", extra
        rol, _ = rol_van(at, None)
        if loop_actief and rol in LOOP_ROLLEN and tool in SCHRIJF_TOOLS:
            return "deny", f"{at} schrijft buiten elke worktree terwijl een feature actief is: geweigerd (P2-A)", extra
        if loop_actief and rol in ("neo", "trace") and tool == "Bash":  # 1.8 P2b: cwd (of ontbrekende cwd) buiten elke worktree
            cmd = ontsluier((inv.get("tool_input") or {}).get("command") or "") if isinstance(inv.get("tool_input"), dict) else ""
            if fs_schrijf_treffers(cmd) or any(g[0] in GIT_WIJZIG for g in git_aanroepen(cmd, inv.get("cwd"))):
                return "deny", (f"{at}: Bash met schrijfvorm of git die wijzigt, terwijl de cwd in geen enkele worktree ligt "
                                f"en een feature actief is: geweigerd (1.8 P2b)"), extra
        if rol in BUITEN_LOOP_GEWEIGERD:
            if tool in SCHRIJF_TOOLS:
                return "deny", f"buiten de loop: {at} mag niet schrijven (besluit vraag 8)", extra
            if tool == "Bash":
                if rol == "guard":
                    return "deny", "buiten de loop: deze agent heeft geen Bash", extra
                b, red = beoordeel_bash(inv, {"hoofdcheckout": "/", "worktree": "/"}, None, "sentinel")
                if b == "deny":
                    return "deny", "buiten de loop: " + red, extra
                return "ongemoeid", "buiten de loop: Bash zonder herkende schrijfvorm", extra
            return "deny", f"buiten de loop: onbekende tool {tool} voor {at}", extra
        return "ongemoeid", f"buiten de loop: {at} ongemoeid", extra

    extra["feature"] = r["feature"]
    if hoofd:  # nooit geweigerd; hooguit een waarschuwing in het log
        w = waarschuwing_hoofd(inv, r, regelpad) if tool in SCHRIJF_TOOLS else None
        if w:
            extra["waarschuwing"] = True
        return "ongemoeid", w or "hoofdsessie: geen padverzameling, ongemoeid", extra

    rol, entry = rol_van(at, r)
    extra["rol"] = rol
    if tool in SCHRIJF_TOOLS:
        b, red = beoordeel_schrijven(inv, r, regelpad, rol, entry)
        if b == "allow" and red.startswith(RAPPORT):
            extra["rapport"] = True
        return b, red, extra
    if tool == "Bash":
        b, red = beoordeel_bash(inv, r, regelpad, rol)
        return b, red, extra
    return "deny", f"onbekende tool {tool} voor een subagent: geweigerd", extra


def uitvoer(besluit, reden, args, rapport=False):
    """Schrijft de beslissing; geeft de exitcode."""
    if besluit == "ongemoeid":
        return 0
    if besluit == "allow" and not (args.get("allow_rapport") and rapport):
        return 0  # standaard geen allow: de gewone toestemmingsstroom beslist (P1-a)
    if besluit == "deny" and args.get("exit2"):
        sys.stderr.write("padcontrole: " + reden + "\n")
        return 2
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": besluit,
        "permissionDecisionReason": "padcontrole: " + reden}}, ensure_ascii=False))
    return 0


def lees_args(argv):
    a = {}
    i = 0
    while i < len(argv):
        k = argv[i]
        if k in ("--regels", "--regelmap", "--log") and i + 1 < len(argv):
            a[k[2:]] = argv[i + 1]
            i += 2
        elif k == "--exit2":
            a["exit2"] = True
            i += 1
        elif k == "--deadline" and i + 1 < len(argv):
            try:
                a["deadline"] = float(argv[i + 1])
            except ValueError:
                pass
            i += 2
        elif k in ("--allow-rapport", "--log-hash", "--toon-intern"):
            a[k[2:].replace("-", "_")] = True
            i += 1
        elif k == "--stil-toestaan":  # verouderd: er is standaard geen allow meer
            i += 1
        else:
            i += 1
    return a


def met_deadline(f, seconden):
    """Draait f() in een kindproces en wacht hoogstens `seconden`; een regex laat zich in Python niet onderbreken, een
    kindproces wel (P2-C). TimeoutError bij overschrijding, RuntimeError als het kind faalt."""
    if not hasattr(os, "fork"):
        return f()
    lees, schrijf = os.pipe()
    pid = os.fork()
    if pid == 0:
        try:
            os.close(lees)
            try:
                data = json.dumps({"ok": f()}).encode()
            except BaseException as e:
                data = json.dumps({"fout": f"{type(e).__name__}: {e}"}).encode()
            while data:
                data = data[os.write(schrijf, data):]
        finally:
            os._exit(0)
    os.close(schrijf)
    eind, brokken = time.time() + seconden, []
    try:
        while True:
            rest = eind - time.time()
            if rest < 0 or not select.select([lees], [], [], rest)[0]:
                raise TimeoutError(f"geen beslissing binnen {seconden} s")
            blok = os.read(lees, 65536)
            if not blok:
                break
            brokken.append(blok)
    finally:
        os.close(lees)
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass
        os.waitpid(pid, 0)
    try:
        res = json.loads(b"".join(brokken).decode())
    except ValueError:
        raise RuntimeError("kindproces gaf geen antwoord")
    if "fout" in res:
        raise RuntimeError(res["fout"])
    return tuple(res["ok"])


def main():
    args = lees_args(sys.argv[1:])
    inv = None
    try:
        raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        try:
            inv = json.loads(raw)
        except Exception:
            inv = None
        if not isinstance(inv, dict):
            besluit, reden, extra = "deny", "ongeldige hook-invoer (geen JSON-object): geweigerd (fail-closed)", {}
            inv = {}
        else:
            besluit, reden, extra = met_deadline(lambda: beslis(inv, args), args.get("deadline", DEADLINE))
    except Exception as e:  # elke onverwachte fout: fail-closed (identiteit onbekend of subagent)
        besluit, reden, extra = "deny", f"interne fout ({type(e).__name__}: {e}): geweigerd (fail-closed)", {}
        if isinstance(inv, dict) and "agent_id" not in inv and "agent_type" not in inv and inv.get("tool_name"):
            besluit, reden = "ongemoeid", f"interne fout, hoofdsessie ongemoeid ({type(e).__name__}: {e})"
    log = args.get("log")
    schrijf_log(log, inv if isinstance(inv, dict) else {}, besluit, reden, extra, args.get("log_hash", False))
    if args.get("toon_intern"):  # alleen voor het testharnas: het interne besluit op stderr
        sys.stderr.write(f"intern: {besluit}\n")
    try:
        return uitvoer(besluit, reden, args, bool(extra.get("rapport")))
    except Exception:
        print('{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny",'
              '"permissionDecisionReason":"padcontrole: uitvoerfout"}}')
        return 0


if __name__ == "__main__":
    sys.exit(main())
