#!/usr/bin/env python3
"""state-and-event-log (B8, CONCEPT, niet geactiveerd). Zie README.md.

Beheert <hoofdcheckout>/.devloop/state.json, events.jsonl (append-only) en STATUS.md (max 25 regels).
Alleen standaardbibliotheek; git alleen voor de hervat-controle. Geen netwerk.
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = weigering of escalatie, 2 = invoerfout.
"""
import argparse
import datetime
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

MAX_HERSTELRONDES = 3     # ronde 1 = eerste bouw; 2 t/m 4 = herstelronde 1 t/m 3 (02 par. 3.1)
MAX_HERPLANNINGEN = 3     # 04 par. 7: na 3 herplanningen van dezelfde stap escalatie
MODI = ("stap", "begeleid", "doorlopend")
STATUS_MAX_REGELS = 25
GROEN, GEEL, ROOD = "\U0001F7E2", "\U0001F7E1", "\U0001F534"


def uit(obj, code=0):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def nu():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


# git in een repo van de bouwer: geen core.fsmonitor, geen hooks, geen optionele locks (P2-7)
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
# repo-eigen config die code laat draaien of verkeer omleidt; filter.* draait bij `git status` zelf (P2-G)
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|include\.path|includeif\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|vcs))$")


def risico_config(cwd):
    """Sleutels in de lokale of worktree-config die uitvoerbaar of omleidend zijn, ook remote.*.url met '::' (ext::)."""
    r = subprocess.run([*GIT_VEILIG, "config", "--list", "--show-scope"], cwd=cwd, capture_output=True, text=True)
    gevonden = []
    for regel in r.stdout.splitlines() if r.returncode == 0 else []:
        scope, _, rest = regel.partition("\t")
        sleutel, _, waarde = rest.partition("=")
        if scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.(url|pushurl)", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def schrijf_atomair(p, tekst):
    """Schrijft via een nieuw tijdelijk bestand in dezelfde map (mkstemp: nooit een bestaand pad of symlink) en
    vervangt dan het doel; een symlink op het doel wordt vervangen, niet doorgeschreven (P3-H)."""
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=os.path.basename(p) + ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(tekst)
        os.replace(tmp, p)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def pad(a, naam):
    """Pad onder --dir; weigert een pad dat (ook via een symlink) buiten --dir uitkomt (P3)."""
    p = os.path.join(a.dir, naam)
    wortel = os.path.realpath(a.dir)
    if not (os.path.realpath(p) + os.sep).startswith(wortel + os.sep):
        uit({"uitslag": "FOUT", "reden": f"pad valt buiten --dir: {naam}"}, 2)
    return p


def lees_state(a):
    try:
        with open(pad(a, a.bestand), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        uit({"uitslag": "FOUT", "reden": f"{a.bestand} bestaat niet; gebruik init"}, 2)


def schrijf_state(a, st):
    schrijf_atomair(pad(a, a.bestand), json.dumps(st, indent=1, ensure_ascii=False) + "\n")  # atomair


def event(a, st, taak, stap, agent, actie, verwijzing="", resultaat="", sha256=""):
    regel = {"ts": nu(), "feature": st["feature"], "taak": taak, "stap": stap, "agent": agent,
             "actie": actie, "verwijzing": verwijzing, "resultaat": resultaat, "sha256": sha256}
    fd = os.open(pad(a, "events.jsonl"), os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o644)  # geen symlink
    with os.fdopen(fd, "ab") as f:  # append-only afspraak; het bestand is zelf wijzigbaar
        f.write((json.dumps(regel, ensure_ascii=False) + "\n").encode())


def taak_van(st, tid):
    for t in st["taken"]:
        if t["id"] == tid:
            return t
    t = {"id": tid, "stap": "nieuw", "ronde": 1, "herplanningen": 0, "variant": "", "laatste_commit": "", "wacht_op": ""}
    st["taken"].append(t)
    return t


def cmd_init(a):
    os.makedirs(a.dir, exist_ok=True)
    if os.path.exists(pad(a, a.bestand)):
        uit({"uitslag": "GEWEIGERD", "reden": f"{a.bestand} bestaat al (niet overschrijven)"}, 1)
    st = {"feature": a.feature, "branch": a.branch, "worktree": a.worktree, "modus": a.modus,
          "basis": a.basis, "laatste_stap": "", "taken": []}
    schrijf_state(a, st)
    event(a, st, "", "init", "hoofdsessie", "feature-start", a.bestand, "OK")
    uit({"uitslag": "OK", "state": pad(a, a.bestand)})


def cmd_zet(a):
    st = lees_state(a)
    t = taak_van(st, a.taak)
    if a.modus:
        st["modus"] = a.modus
    if a.stap:
        t["stap"] = a.stap
    if a.act:
        st["laatste_stap"] = a.act
    for veld in ("variant", "laatste_commit", "wacht_op"):
        w = getattr(a, veld)
        if w is not None:
            t[veld] = w
    schrijf_state(a, st)
    event(a, st, a.taak, a.stap or "", a.agent, "zet", resultaat=a.act or "")
    uit({"uitslag": "OK", "taak": t, "laatste_stap": st["laatste_stap"]})


def cmd_ronde(a):
    """Nieuwe herstelronde (na afwijzing). Meer dan MAX_HERSTELRONDES: escalatie."""
    st = lees_state(a)
    t = taak_van(st, a.taak)
    herstel = t["ronde"] - 1
    if herstel >= MAX_HERSTELRONDES:
        uit({"uitslag": "ESCALATIE", "reden": f"al {herstel} herstelrondes; maximaal {MAX_HERSTELRONDES}; naar de gebruiker (GOV-37)",
             "ronde": t["ronde"]}, 1)
    t["ronde"] += 1
    t["herplanningen"] = 0
    schrijf_state(a, st)
    event(a, st, a.taak, t["stap"], a.agent, "herstelronde", resultaat=f"ronde {t['ronde']}")
    uit({"uitslag": "OK", "ronde": t["ronde"], "herstelronde": t["ronde"] - 1,
         "variant_advies": "neo-diep" if t["ronde"] - 1 == MAX_HERSTELRONDES else ""})


def cmd_herplan(a):
    """Infrastructuurfout: opnieuw inplannen, telt NIET als herstelronde."""
    st = lees_state(a)
    t = taak_van(st, a.taak)
    t["herplanningen"] += 1
    esc = t["herplanningen"] >= MAX_HERPLANNINGEN
    schrijf_state(a, st)
    event(a, st, a.taak, t["stap"], a.agent, "herplanning", a.reden, "ESCALATIE" if esc else "OK")
    uit({"uitslag": "ESCALATIE" if esc else "OK", "herplanningen": t["herplanningen"], "ronde": t["ronde"]}, 1 if esc else 0)


def cmd_event(a):
    st = lees_state(a)
    event(a, st, a.taak, a.stap, a.agent, a.actie, a.verwijzing, a.resultaat, a.sha256)
    uit({"uitslag": "OK"})


def cmd_hervat(a):
    """Alleen lezen: stand, laatste events en wat git zegt. Wijzigt niets."""
    st = lees_state(a)
    laatste = []
    try:
        with open(pad(a, "events.jsonl"), encoding="utf-8") as f:
            for r in f.read().splitlines()[-5:]:
                try:
                    laatste.append(json.loads(r))
                except ValueError:
                    laatste.append({"onleesbaar": r[:80]})
    except FileNotFoundError:
        pass
    wt = st.get("worktree", "")
    git = {}
    risico = risico_config(wt) if wt and os.path.isdir(wt) else []
    if risico:  # git status zou bv. filter.*.clean uitvoeren: niet draaien (P2-G)
        git = {"riskante_config": risico}
    elif wt and os.path.isdir(wt):
        gd = subprocess.run([*GIT_VEILIG, "rev-parse", "--absolute-git-dir"], cwd=wt, capture_output=True, text=True).stdout.strip()
        stat = subprocess.run([*GIT_VEILIG, "status", "--porcelain"], cwd=wt, capture_output=True, text=True).stdout
        git = {"vuil": bool(stat.strip()), "index_lock": os.path.exists(os.path.join(gd, "index.lock")),
               "rebase_bezig": any(os.path.isdir(os.path.join(gd, d)) for d in ("rebase-merge", "rebase-apply"))}
    acties = []
    if git.get("index_lock"):
        acties.append("index.lock opruimen (na controle dat geen git draait)")
    if git.get("rebase_bezig"):
        acties.append("onvoltooide rebase afbreken (git rebase --abort)")
    if git.get("vuil"):
        acties.append("worktree is niet schoon: eerst bekijken")
    if git.get("riskante_config"):
        acties.append("repo-config met uitvoerbare of omleidende sleutels: git is niet gedraaid; eerst bekijken")
    uit({"uitslag": "OK", "laatste_stap": st["laatste_stap"], "taken": st["taken"], "laatste_events": laatste, "git": git,
         "voorgestelde_acties": acties,
         "let_op": "events.jsonl is wijzigbaar door agents en na hervatten geen bewijs (trust-on-first-use)"})


def cmd_trailer(a):
    """Idempotentie: staat de trailer 'Taak: <id>' + 'Stap: <stap>' al in git log?"""
    r = subprocess.run([*GIT_VEILIG, "log", "--all", "--format=%H", "--all-match", f"--grep=^Taak: {re.escape(a.taak)}$",
                        f"--grep=^Stap: {re.escape(a.stap)}$", "-E"], cwd=a.repo, capture_output=True, text=True)
    shas = r.stdout.split()
    uit({"uitslag": "OK", "gevonden": bool(shas), "commits": shas})


def inbox_status(p):
    """De waarde van `status:` in het kopblok van een inbox-item (niet ergens in titel of tekst); None als die ontbreekt."""
    with open(p, encoding="utf-8", errors="replace") as f:
        m = re.match(r"---\n(.*?)\n---\n", f.read(4000), re.S)
    if not m:
        return None
    s = re.search(r"^status:[ \t]*(\S+)[ \t]*$", m.group(1), re.M)
    return s.group(1) if s else None


def cmd_status(a):
    bestanden = sorted(glob.glob(pad(a, "state*.json")))
    inbox = [p for p in glob.glob(pad(a, "inbox/*.md")) if inbox_status(p) == "open"]
    aannames = [p for p in glob.glob(pad(a, "inbox/*.md")) if inbox_status(p) == "aanname"]
    regels = []
    modus = "-"
    for b in bestanden:
        st = json.load(open(b, encoding="utf-8"))
        modus = st.get("modus", modus)
        taken = st["taken"]
        klaar = sum(1 for t in taken if t["stap"] == "klaar")
        esc = any(t["herplanningen"] >= MAX_HERPLANNINGEN or t["ronde"] - 1 > MAX_HERSTELRONDES for t in taken)
        wacht = [t["wacht_op"] for t in taken if t["wacht_op"]]
        kleur = ROOD if esc else (GEEL if wacht or any(t["ronde"] > 1 for t in taken) else GROEN)
        actief = next((t for t in taken if t["stap"] not in ("klaar", "nieuw")), taken[-1] if taken else None)
        stap = f"{actief['stap']} {actief['id']}" if actief else "-"
        rondes = sum(t["ronde"] - 1 for t in taken)
        regels.append(({ROOD: 0, GEEL: 1, GROEN: 2}[kleur], f"{st['feature'][:14]:<14} {kleur}  {klaar}/{len(taken)}  {stap[:22]:<22} {'; '.join(wacht)[:22] or '-':<22} {rondes}"))
    regels = [r for _, r in sorted(regels, key=lambda x: x[0])]  # rood en geel eerst, dan pas afkappen
    kop = f"Wacht op jou: {len(inbox)}   |   Bijgewerkt: {nu()}   |   Modus: {modus}"
    tabel = ["Feature        Status Taken {:<22} {:<22} Rondes".format("Stap", "Wacht op jou")] + regels
    extra = [f"Aannames (open): {len(aannames)}"] if aannames else []
    ruimte = STATUS_MAX_REGELS - 1 - len(extra)
    if len(tabel) > ruimte:
        weg = len(tabel) - (ruimte - 1)
        tabel = tabel[:ruimte - 1] + [f"... en {weg} regels meer niet getoond"]
    tekst = "\n".join([kop] + tabel + extra) + "\n"
    schrijf_atomair(pad(a, "STATUS.md"), tekst)
    uit({"uitslag": "OK", "regels": tekst.count("\n"), "pad": pad(a, "STATUS.md")})


def main():
    p = argparse.ArgumentParser(prog="state-and-event-log")
    p.add_argument("--dir", required=True, help="<hoofdcheckout>/.devloop")
    p.add_argument("--bestand", default="state.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init")
    for n in ("feature", "branch", "worktree", "basis"):
        s.add_argument("--" + n, required=True)
    s.add_argument("--modus", choices=MODI, default="stap")
    s.set_defaults(f=cmd_init)
    s = sub.add_parser("zet")
    s.add_argument("--taak", required=True)
    s.add_argument("--stap", help="stapstatus (niet de taakstatus)")
    s.add_argument("--act", help="ACT-id van de laatste voltooide stap")
    s.add_argument("--modus", choices=MODI)
    for n in ("variant", "laatste-commit", "wacht-op"):
        s.add_argument("--" + n)
    s.add_argument("--agent", default="hoofdsessie")
    s.set_defaults(f=cmd_zet)
    for naam, f in (("ronde", cmd_ronde), ("herplan", cmd_herplan)):
        s = sub.add_parser(naam)
        s.add_argument("--taak", required=True)
        s.add_argument("--agent", default="hoofdsessie")
        if naam == "herplan":
            s.add_argument("--reden", default="")
        s.set_defaults(f=f)
    s = sub.add_parser("event")
    for n in ("taak", "stap", "agent", "actie"):
        s.add_argument("--" + n, required=True)
    for n in ("verwijzing", "resultaat", "sha256"):
        s.add_argument("--" + n, default="")
    s.set_defaults(f=cmd_event)
    sub.add_parser("hervat").set_defaults(f=cmd_hervat)
    s = sub.add_parser("trailer-gevonden")
    s.add_argument("--repo", required=True)
    s.add_argument("--taak", required=True)
    s.add_argument("--stap", required=True)
    s.set_defaults(f=cmd_trailer)
    sub.add_parser("status-md").set_defaults(f=cmd_status)
    a = p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.json", a.bestand):
        uit({"uitslag": "FOUT", "reden": "--bestand moet een kale bestandsnaam .json zijn (geen pad)"}, 2)
    try:
        a.f(a)
    except OSError as e:  # bv. een symlink waar een gewoon bestand hoort
        uit({"uitslag": "FOUT", "reden": f"{type(e).__name__}: {e}"}, 2)


if __name__ == "__main__":
    main()
