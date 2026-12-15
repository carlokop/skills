#!/usr/bin/env python3
"""gate-runner (B8). Zie README.md.
Status: In gebruik (CHG-213, 2026-12-15): Sentinel-review en herreview (REVIEW-CHG-213.md), vast pad ~/.config/devloop/bin/gate-runner.py, gebruikt in ACT-31.6 en ACT-32.8 met --worktree = hoofdworktree.

Voert de project-commando's (G-05) uit na validatie tegen een allowlist, zonder shell,
met een kleine omgeving, een time-out en een logbestand per commando.
Alleen standaardbibliotheek. Geen netwerk door dit script (de commando's zelf kunnen dat wel).
LET OP: het project-commando draait projectcode (build-targets, tests) met de rechten van de gebruiker.
Uitvoer: JSON op stdout. Exitcode 0 = groen, 1 = rood, 2 = geweigerd of invoerfout, 3 = infrastructuurfout.
"""
import argparse
import hashlib
import json
import os
import pwd
import re
import shlex
import signal
import subprocess
import sys
import time

TOKEN = re.compile(r"^[A-Za-z0-9_./:=,@+-]+$")
DOTNET_SUB = {"build", "test", "format"}
DOTNET_VLAG = {"-warnaserror", "--no-restore", "--no-build", "--verify-no-changes", "--nologo", "-p:TreatWarningsAsErrors=true"}
DOTNET_VLAG_MET_WAARDE = {"-c", "--configuration", "-v", "--verbosity"}
OMGEVING_BEHOUD = ("PATH", "HOME", "LANG", "LC_ALL", "TERM", "TMPDIR", "DOTNET_ROOT", "DOTNET_CLI_HOME", "NUGET_PACKAGES")
GEEN_TESTS = re.compile(r"No test is available|Total tests: 0\b|Total:\s+0\b|No tests were executed")


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null"]
BASIS_SHA = re.compile(r"[0-9a-fA-F]{7,64}")  # alleen een sha: nooit een waarde die als git-optie gelezen kan worden


class Afwijking(Exception):
    pass


def git_show(worktree, basis, pad):
    r = subprocess.run([*GIT_VEILIG, "show", f"{basis}:{pad}"], cwd=worktree, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def basis_scripts(worktree, basis):
    """package.json-scripts uit de BASIS (git show), niet uit de werkmap."""
    if not basis:
        return None
    data = git_show(worktree, basis, "package.json")
    try:
        return dict(json.loads(data).get("scripts", {})) if data is not None else None
    except (ValueError, AttributeError):
        return None


def controleer_npm(worktree, basis, scripts, naam):
    """P2-9: de inhoud van het script, `pre<naam>`/`post<naam>` en .npmrc in de werkmap moet gelijk zijn aan de basis.
    Gooit Afwijking; een script dat de bouwer in de werkmap veranderde is nooit groen."""
    if naam not in scripts:
        raise ValueError(f"script {naam!r} staat niet in package.json van de basis")
    try:
        with open(os.path.join(worktree, "package.json"), encoding="utf-8") as f:
            werk = dict(json.load(f).get("scripts", {}))
    except (OSError, ValueError, AttributeError) as e:
        raise Afwijking(f"package.json in de werkmap is niet te lezen: {e}")
    for n in (naam, "pre" + naam, "post" + naam):
        if werk.get(n) != scripts.get(n):
            raise Afwijking(f"script {n!r} in de werkmap wijkt af van de basis")
    basis_rc = git_show(worktree, basis, ".npmrc")
    try:
        with open(os.path.join(worktree, ".npmrc"), "rb") as f:
            werk_rc = f.read()
    except OSError:
        werk_rc = None
    if werk_rc != basis_rc:
        raise Afwijking(".npmrc in de werkmap wijkt af van de basis")


def valideer(cmd, scripts, exact, worktree=None, basis=None):
    """Geeft (argv, None) of (None, reden). Een reden die met AFWIJKING begint: de werkmap wijkt af van de basis."""
    if cmd in exact:
        return shlex.split(cmd), None
    try:
        t = shlex.split(cmd)
    except ValueError as e:
        return None, f"niet te lezen: {e}"
    if not t:
        return None, "leeg commando"
    for x in t:
        if not TOKEN.match(x):
            return None, f"teken of woord niet toegestaan: {x!r}"
        if x.startswith("/") or ".." in x.split("/") or x.startswith("~"):
            return None, f"pad buiten de worktree niet toegestaan: {x}"
    if t[0] == "dotnet":
        if len(t) < 2 or t[1] not in DOTNET_SUB:
            return None, "dotnet alleen met build, test of format"
        i = 2
        while i < len(t):
            x = t[i]
            if x in DOTNET_VLAG:
                i += 1
            elif x in DOTNET_VLAG_MET_WAARDE and i + 1 < len(t) and re.fullmatch(r"[A-Za-z]+", t[i + 1]):
                i += 2
            elif not x.startswith("-") and re.search(r"\.(sln|slnx|csproj)$", x):
                i += 1
            else:
                return None, f"dotnet-argument niet op de allowlist: {x}"
        return t, None
    if t[0] in ("npm", "pnpm"):
        if t == [t[0], "test"]:
            naam = "test"
        elif len(t) == 3 and t[1] == "run":
            naam = t[2]
        else:
            return None, f"{t[0]} alleen met 'test' of 'run <script>'"
        if scripts is None:
            return None, "script niet te controleren: geef --basis met package.json in de basis"
        try:
            controleer_npm(worktree, basis, scripts, naam)
        except Afwijking as e:
            return None, f"AFWIJKING: {e}"
        except ValueError as e:
            return None, str(e)
        return t, None
    return None, f"programma niet op de allowlist: {t[0]}"


def commando_uit_brief(pad):
    tekst = open(pad, encoding="utf-8").read().split("\n")
    if not tekst or tekst[0].strip() != "---":
        raise ValueError("brief heeft geen kopblok")
    cmds, actief = [], False
    for r in tekst[1:]:
        if r.strip() == "---":
            break
        if r.startswith("controlecommando:"):
            w = r.split(":", 1)[1].strip().strip("\"'")
            actief = not w
            cmds += [c.strip() for c in w.split("&&") if c.strip()]
        elif actief and r.strip().startswith("- "):
            cmds.append(r.strip()[2:].strip().strip("\"'"))
        elif r[:1] not in (" ", "-"):
            actief = False
    if not cmds:
        raise ValueError("controlecommando ontbreekt in de brief")
    return cmds


def schone_omgeving(behoud, home):
    env = {k: v for k, v in os.environ.items() if k in OMGEVING_BEHOUD or k in behoud}
    env.update({"CI": "1", "DOTNET_NOLOGO": "1", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"})
    if home:
        env["HOME"] = home
    return env


def draai(argv, cwd, log, timeout, env):
    start = time.time()
    with open(log, "xb") as f:
        try:
            p = subprocess.Popen(argv, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, start_new_session=True)
        except FileNotFoundError:
            return "infra", None, "programma niet gevonden", 0.0
        try:
            rc = p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            p.wait()
            return "infra", None, f"time-out na {timeout} s", time.time() - start
    if rc < 0 or rc == 137:
        return "infra", rc, "proces gedood door signaal (crash of geheugen)", time.time() - start
    return ("pass" if rc == 0 else "fail"), rc, "", time.time() - start


# Grens voor --allowlist: de echte home uit de wachtwoordendatabase, nooit uit $HOME of een optie.
def devloop_map():
    return os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".config", "devloop")


def allowlist_weigering(allowlist, worktree):
    """(echt pad, reden). Reden is None als het echte pad (symlinks opgelost) onder devloop_map() ligt
    en allowlist-<basename van het echte pad van --worktree>.json heet. Lees daarna alleen het echte pad."""
    echt = os.path.realpath(allowlist)
    try:
        map_ = os.path.realpath(devloop_map())
    except KeyError as e:
        uit({"uitslag": "FOUT", "reden": f"geen passwd-regel voor deze gebruiker: {e}"}, 2)
    if os.path.commonpath([echt, map_]) != map_:
        return echt, f"allowlist ligt niet onder {map_}"
    verwacht = f"allowlist-{os.path.basename(os.path.realpath(worktree))}.json"
    if os.path.basename(echt) != verwacht:
        return echt, f"allowlist moet {verwacht} heten (naam van het project)"
    return echt, None


def lees_allowlist(echt):
    with os.fdopen(os.open(echt, os.O_RDONLY | os.O_NOFOLLOW)) as f:
        return set(json.load(f)["exact"])


def main():
    p = argparse.ArgumentParser(prog="gate-runner")
    p.add_argument("opdracht", choices=("run", "valideer"))
    p.add_argument("--worktree", required=True)
    p.add_argument("--log-dir", required=True)
    p.add_argument("--gate", action="append", default=[], help="label=commando")
    p.add_argument("--brief", help="task-brief.md met controlecommando")
    p.add_argument("--basis", help="sha van de basis; package.json-scripts worden daaruit gelezen")
    p.add_argument("--allowlist", help="JSON {\"exact\": [commando, ...]}; alleen onder ~/.config/devloop/ (allowlist-<project>.json)")
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--home", help="andere HOME voor het project-commando (bv. lege map)")
    p.add_argument("--env-behoud", action="append", default=[])
    a = p.parse_args()

    gates = []
    for g in a.gate:
        label, _, c = g.partition("=")
        gates.append((label, c))
    echt = None
    if a.allowlist:
        echt, reden = allowlist_weigering(a.allowlist, a.worktree)
        if reden:
            uit({"uitslag": "GEWEIGERD", "reden": reden, "uitgevoerd": False}, 2)
    try:
        if a.brief:
            gates += [(f"controle{i + 1}", c) for i, c in enumerate(commando_uit_brief(a.brief))]
        exact = lees_allowlist(echt) if echt else set()
    except (OSError, ValueError, KeyError, TypeError) as e:
        uit({"uitslag": "FOUT", "reden": str(e)}, 2)
    if not gates:
        uit({"uitslag": "FOUT", "reden": "geen commando's opgegeven"}, 2)
    if a.basis is not None and not BASIS_SHA.fullmatch(a.basis):
        uit({"uitslag": "FOUT", "reden": "--basis moet een commit-sha (7 tot 64 hexadecimale tekens) zijn"}, 2)
    scripts = basis_scripts(a.worktree, a.basis)
    plan, geweigerd = [], []
    for label, c in gates:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", label):
            geweigerd.append({"gate": label, "commando": c, "reden": "ongeldig label"})
            continue
        argv, reden = valideer(c, scripts, exact, a.worktree, a.basis)
        (plan.append((label, c, argv)) if argv else geweigerd.append({"gate": label, "commando": c, "reden": reden}))
    if geweigerd:
        afw = any(g["reden"].startswith("AFWIJKING") for g in geweigerd)
        uit({"uitslag": "AFWIJKING" if afw else "GEWEIGERD", "geweigerd": geweigerd, "uitgevoerd": False}, 2)
    if a.opdracht == "valideer":
        uit({"uitslag": "OK", "uitgevoerd": False, "commandos": [c for _, c, _ in plan]}, 0)

    os.makedirs(a.log_dir, exist_ok=True)
    env = schone_omgeving(a.env_behoud, a.home)
    res = []
    for n, (label, c, argv) in enumerate(plan, 1):
        log = os.path.join(a.log_dir, f"{n:02d}-{label}.log")
        try:
            staat, rc, reden, sec = draai(argv, a.worktree, log, a.timeout, env)
        except FileExistsError:
            uit({"uitslag": "GEWEIGERD", "reden": f"logbestand bestaat al (niet overschrijven): {log}"}, 2)
        if staat == "pass" and (label == "suite" or argv[1:2] == ["test"]) and GEEN_TESTS.search(open(log, errors="replace").read()):
            staat, reden = "fail", "geen tests gedraaid"
        data = open(log, "rb").read() if os.path.exists(log) else b""
        res.append({"gate": label, "commando": c, "uitslag": {"pass": "PASS", "fail": "FAIL", "infra": "INFRA"}[staat],
                    "exitcode": rc, "reden": reden, "seconden": round(sec, 2), "log": log,
                    "log_sha256": hashlib.sha256(data).hexdigest()})
    if any(r["uitslag"] == "FAIL" for r in res):
        totaal, code, volgende, herstel = "rood", 1, "terug naar de bouwer", True
    elif any(r["uitslag"] == "INFRA" for r in res):
        totaal, code, volgende, herstel = "infrastructuur", 3, "herplannen (geen herstelronde)", False
    else:
        totaal, code, volgende, herstel = "groen", 0, "toetsing (G-06)", False
    uit({"uitslag": totaal.upper(), "gate": "G-05", "uitkomst": totaal, "volgende": volgende,
         "telt_als_herstelronde": herstel, "resultaten": res}, code)


if __name__ == "__main__":
    main()
