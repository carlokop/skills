#!/usr/bin/env python3
"""worktree-lifecycle (B8, CONCEPT, niet geactiveerd). Zie README.md.

Alleen standaardbibliotheek; git alleen via subprocess; geen netwerk.
Installeren gebeurt NOOIT door dit script: `installeer-voorstel` geeft alleen commando's terug.
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = geweigerd, 2 = invoerfout.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


# git in een repo van de bouwer: geen core.fsmonitor, geen hooks (ook geen post-checkout), geen optionele locks (P2-7)
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
# repo-eigen config die code laat draaien of verkeer omleidt; filter.* draait bij `git status` en bij een checkout (P2-G)
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|include\.path|includeif\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|vcs|push|mirror))$")


def git(cwd, *args):
    r = subprocess.run([*GIT_VEILIG, *args], cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def risico_config(cwd):
    """Sleutels in de lokale of worktree-config die uitvoerbaar of omleidend zijn, ook remote.*.url met '::' (ext::)."""
    rc, o, _ = git(cwd, "config", "--list", "--show-scope")
    gevonden = []
    for regel in o.splitlines() if rc == 0 else []:
        scope, _, rest = regel.partition("\t")
        sleutel, _, waarde = rest.partition("=")
        if scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.(url|pushurl)", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def weiger_bij_risico(cwd):
    risico = risico_config(cwd)
    if risico:
        uit({"uitslag": "GEWEIGERD", "reden": "de config van de repo bevat instellingen die code laten draaien of verkeer omleiden",
             "sleutels": risico}, 1)


def default_branch(repo, opgegeven):
    if opgegeven:
        return opgegeven
    rc, o, _ = git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if rc == 0 and o:
        return o.split("/", 1)[1]
    for naam in ("main", "master"):
        if git(repo, "rev-parse", "--verify", "-q", "refs/heads/" + naam)[0] == 0:
            return naam
    uit({"uitslag": "GEWEIGERD", "reden": "default branch niet te bepalen; geef --default"}, 2)


def vuil(worktree):
    """Alles in git status --porcelain --ignored -uall behalve .devloop/ en een genegeerde .env in de wortel."""
    rc, o, _ = git(worktree, "status", "--porcelain", "--ignored", "-uall")
    regels = [r for r in o.splitlines() if r]
    return [r for r in regels if not (r[3:].strip('"') == ".devloop" or r[3:].strip('"').startswith(".devloop/")
                                      or r == "!! .env")]


REF_NAAM = r"[A-Za-z0-9][A-Za-z0-9._/-]*"
EPIC_NAAM = r"[A-Za-z0-9][A-Za-z0-9._-]*"
WORKTREES = ".worktrees"


def kopieer_env(repo, bron):
    """Controles vooraf (geen worktree aanmaken bij een afwijzing); geeft het opgeloste bronpad terug."""
    b = os.path.abspath(bron)
    if os.path.islink(b):
        uit({"uitslag": "GEWEIGERD", "reden": f"--env-van is een symlink: {b}"}, 1)
    wortel = os.path.realpath(repo)
    echt = os.path.realpath(b)  # ook een symlinkmap of '..' die naar buiten wijst
    if not (echt + os.sep).startswith(wortel + os.sep) or echt == wortel:
        uit({"uitslag": "GEWEIGERD", "reden": f"--env-van ligt niet binnen de hoofdrepo: {b}"}, 1)
    if not os.path.isfile(echt):
        uit({"uitslag": "GEWEIGERD", "reden": f"--env-van is geen bestaand bestand: {b}"}, 1)
    return b, echt


def cmd_maak(a):
    weiger_bij_risico(a.repo)
    if not re.fullmatch(REF_NAAM, a.branch) or a.branch.endswith("/"):
        uit({"uitslag": "GEWEIGERD", "reden": "ongeldige branchnaam"}, 2)
    if a.default is not None and (not re.fullmatch(REF_NAAM, a.default) or ".." in a.default):
        uit({"uitslag": "GEWEIGERD", "reden": "ongeldige default branch (geen '-' vooraan, geen '..')"}, 2)  # niet als git-optie lezen (P3)
    if a.van is not None and (not re.fullmatch(REF_NAAM, a.van) or ".." in a.van or a.van.endswith("/")):
        uit({"uitslag": "GEWEIGERD", "reden": "ongeldige --van (geen '-' vooraan, geen '..')"}, 2)
    if (a.epic is None) == (a.pad is None):
        uit({"uitslag": "GEWEIGERD", "reden": "geef precies een van --epic of --pad"}, 2)
    if a.epic is not None:
        if not re.fullmatch(EPIC_NAAM, a.epic) or ".." in a.epic:
            uit({"uitslag": "GEWEIGERD", "reden": "ongeldige epicnaam (alleen A-Z a-z 0-9 . _ -, niet beginnen met . of -, geen '..')"}, 2)
        pad = os.path.join(os.path.abspath(a.repo), WORKTREES, a.epic)
    else:
        pad = os.path.abspath(a.pad)
    basis = default_branch(a.repo, a.default)
    if a.branch == basis:
        uit({"uitslag": "GEWEIGERD", "reden": "de featurebranch is de default branch"}, 1)
    if a.epic is not None and git(a.repo, "check-ignore", "-q", WORKTREES + "/x")[0] != 0:
        uit({"uitslag": "GEWEIGERD", "reden": ".worktrees/ wordt niet genegeerd; voer ignore-voorstel uit en kies een regel "
             "(dit script schrijft .gitignore nooit zelf)"}, 1)
    start = basis
    if a.van is not None:
        if a.van in ("main", "master", basis):
            uit({"uitslag": "GEWEIGERD", "reden": f"--van mag niet main, master of de default branch zijn: {a.van}"}, 1)
        if git(a.repo, "rev-parse", "--verify", "-q", "refs/heads/" + a.van)[0] != 0:
            uit({"uitslag": "GEWEIGERD", "reden": f"--van bestaat niet als lokale branch: {a.van}"}, 1)
        start = a.van
    env = None
    if a.env_van is not None:
        env = kopieer_env(a.repo, a.env_van)
        if git(a.repo, "cat-file", "-e", f"refs/heads/{start}:.env")[0] == 0:
            uit({"uitslag": "GEWEIGERD", "reden": ".env bestaat al in de worktree (staat in git op het startpunt): niet overschrijven"}, 1)
    if os.path.exists(pad):
        uit({"uitslag": "GEWEIGERD", "reden": f"pad bestaat al: {pad}"}, 1)
    if git(a.repo, "rev-parse", "--verify", "-q", "refs/heads/" + a.branch)[0] == 0:
        uit({"uitslag": "GEWEIGERD", "reden": f"branch bestaat al: {a.branch}"}, 1)
    rc, sha, err = git(a.repo, "rev-parse", "refs/heads/" + start)
    if rc != 0:
        uit({"uitslag": "GEWEIGERD", "reden": f"startpunt {start} bestaat niet lokaal"}, 1)
    rc, _, err = git(a.repo, "worktree", "add", "-b", a.branch, pad, start)
    if rc != 0:
        uit({"uitslag": "MISLUKT", "reden": err}, 1)
    if env is not None and git(pad, "check-ignore", "-q", ".env")[0] != 0:
        # nog niets gekopieerd; de net gemaakte, schone worktree en branch weer weghalen
        git(a.repo, "worktree", "remove", pad)
        git(a.repo, "branch", "-D", a.branch)
        uit({"uitslag": "GEWEIGERD", "uitkomst": "env_niet_genegeerd", "reden": "env_niet_genegeerd",
             "uitleg": ".env wordt in de worktree niet genegeerd: niet gekopieerd; worktree en branch zijn weer verwijderd "
             "(voer ignore-voorstel uit en kies een regel voor .env)"}, 1)
    uit_obj = {"uitslag": "OK", "worktree": pad, "branch": a.branch, "default": basis, "van": a.van,
               "basis": sha, "volgende": "voer ignore-voorstel uit; leg basis vast in Jira",
               "nog_te_doen": ["poorten", "testdatabase"]}
    if env is not None:
        doel = os.path.join(pad, ".env")
        try:  # O_EXCL: nooit over een bestaand bestand heen; inhoud wordt niet gelezen naar de uitvoer
            fd = os.open(doel, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            with os.fdopen(fd, "wb") as uitf, open(env[1], "rb") as inf:
                shutil.copyfileobj(inf, uitf)
            uit_obj["env"] = {"bron": env[0], "doel": doel, "gekopieerd": True}
        except OSError as e:
            uit_obj["env"] = {"bron": env[0], "doel": doel, "gekopieerd": False, "reden": e.strerror}
    uit(uit_obj, 0)


def cmd_ignore(a):
    # check-ignore met een voorbeeldpad: dekt .gitignore, info/exclude en globale regels
    devloop = git(a.repo, "check-ignore", "-q", ".devloop/x")[0] == 0
    worktrees = git(a.repo, "check-ignore", "-q", WORKTREES + "/x")[0] == 0
    if devloop and worktrees:
        uit({"uitslag": "OK", "al_genegeerd": True, "worktrees_genegeerd": True, "voorstel": []}, 0)
    regels = ([] if devloop else [".devloop/"]) + ([] if worktrees else [WORKTREES + "/"])
    gitdir = git(a.repo, "rev-parse", "--git-common-dir")[1]
    uit({"uitslag": "OK", "al_genegeerd": devloop, "worktrees_genegeerd": worktrees, "voorstel": [
        {"optie": "gitignore", "bestand": ".gitignore", "regels": regels,
         "let_op": "dit is een commit in de klantrepo (keuze voor Carlo of de aanroeper)"},
        {"optie": "info-exclude", "bestand": os.path.join(os.path.abspath(a.repo), gitdir, "info", "exclude"),
         "regels": regels, "let_op": "zonder commit; geldt voor alle worktrees van deze repo (aanname, getest in deze test)"}],
        "toegepast": False}, 0)


def gekoppelde_worktree(repo, wt):
    """True als wt een gekoppelde worktree van repo is: wel in `git worktree list --porcelain`, niet de eerste (hoofd)."""
    rc, o, _ = git(repo, "worktree", "list", "--porcelain")
    if rc != 0:
        return False
    paden = [os.path.realpath(r[len("worktree "):]) for r in o.splitlines() if r.startswith("worktree ")]
    return os.path.realpath(wt) in paden[1:]


def cmd_opruim(a):
    wt = os.path.abspath(a.pad)
    if not os.path.isdir(wt):
        uit({"uitslag": "GEWEIGERD", "reden": "worktree bestaat niet"}, 1)
    if not gekoppelde_worktree(a.repo, wt):
        uit({"uitslag": "GEWEIGERD", "reden": f"--pad is geen gekoppelde worktree van --repo (de hoofdworktree of een andere map telt niet): {wt}"}, 1)
    weiger_bij_risico(wt)
    v = vuil(wt)
    if v:
        uit({"uitslag": "GEWEIGERD", "reden": "worktree is niet schoon; nooit dirty opruimen", "vuil": v}, 1)
    rc, branch, _ = git(wt, "rev-parse", "--abbrev-ref", "HEAD")
    archief = None
    bron = os.path.join(wt, ".devloop")
    if os.path.islink(bron) or (os.path.lexists(bron) and not (os.path.realpath(bron) + "/").startswith(os.path.realpath(wt) + "/")):
        uit({"uitslag": "GEWEIGERD", "reden": ".devloop is een symlink of valt buiten de worktree: niet gearchiveerd (P2-F)"}, 1)
    if os.path.lexists(bron) and not a.archief:  # git worktree remove wist .devloop/ (rapporten) mee (P2-8)
        uit({"uitslag": "GEWEIGERD", "reden": ".devloop/ bestaat: geef --archief, anders gaan de rapporten verloren"}, 1)
    if a.archief:
        archief = os.path.join(os.path.abspath(a.archief), re.sub(r"[^A-Za-z0-9._-]", "_", branch))
        if os.path.exists(archief):
            uit({"uitslag": "GEWEIGERD", "reden": f"archief bestaat al (niet overschrijven): {archief}"}, 1)
        if not os.path.isdir(bron):
            archief = None
    if archief:
        shutil.copytree(bron, archief, symlinks=True)  # symlinks blijven symlinks: nooit de inhoud van het doel kopieren
    # een genegeerde .env in de wortel (vuil() liet hem toe) wordt door git worktree remove zelf mee verwijderd
    env_aanwezig = os.path.lexists(os.path.join(wt, ".env")) and git(wt, "check-ignore", "-q", ".env")[0] == 0
    env_verwijderd = False
    rc, _, err = git(a.repo, "worktree", "remove", wt)  # zonder --force
    if rc != 0:
        if archief:
            shutil.rmtree(archief, ignore_errors=True)  # geen archief laten staan bij een geweigerde verwijdering
        uit({"uitslag": "GEWEIGERD", "reden": "git weigert te verwijderen: " + err, "archief": None, "env_verwijderd": env_verwijderd}, 1)
    env_verwijderd = env_aanwezig
    verwijderd = False
    if a.branch_verwijderen:
        rc, _, err = git(a.repo, "branch", "-d", branch)  # -d: alleen als gemerged
        if rc != 0:
            uit({"uitslag": "OK", "worktree_verwijderd": True, "branch_verwijderd": False, "reden_branch": err,
                 "archief": archief, "env_verwijderd": env_verwijderd}, 0)
        verwijderd = True
    uit({"uitslag": "OK", "worktree_verwijderd": True, "branch_verwijderd": verwijderd, "archief": archief,
         "env_verwijderd": env_verwijderd}, 0)


def cmd_installeer(a):
    wt = a.pad
    heeft = lambda n: os.path.exists(os.path.join(wt, n))
    voorstel, notitie = [], []
    if heeft("package-lock.json"):
        voorstel.append("npm ci --ignore-scripts")
    elif heeft("pnpm-lock.yaml"):
        voorstel.append("pnpm install --frozen-lockfile --ignore-scripts")
    elif heeft("yarn.lock"):
        voorstel.append("yarn install --frozen-lockfile --ignore-scripts")
    elif heeft("package.json"):
        notitie.append("package.json zonder lockfile: geen voorstel (geen vastgezet pakketoverzicht)")
    if heeft("packages.lock.json") or any(f.endswith("packages.lock.json") for _, _, fs in os.walk(wt) for f in fs):
        voorstel.append("dotnet restore --locked-mode")
        notitie.append("dotnet restore kent geen --ignore-scripts: MSBuild-targets van het project kunnen code draaien")
    elif any(f.endswith(".csproj") for _, _, fs in os.walk(wt) for f in fs):
        notitie.append(".csproj zonder packages.lock.json: geen voorstel (niet vastgezet)")
    uit({"uitslag": "OK", "uitgevoerd": False, "voorstel": voorstel, "notities": notitie,
         "let_op": "dit script voert niets uit; de hoofdsessie vraagt toestemming volgens keuze C5"}, 0)


def main():
    p = argparse.ArgumentParser(prog="worktree-lifecycle")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("maak")
    s.add_argument("--repo", required=True)
    s.add_argument("--branch", required=True)
    s.add_argument("--epic", help="epicnaam; pad wordt <repo>/.worktrees/<epic> (.worktrees/ moet genegeerd zijn)")
    s.add_argument("--pad", help="expliciet pad (alternatief voor --epic)")
    s.add_argument("--default")
    s.add_argument("--van", help="featurebranch waarvan de nieuwe taakbranch vertrekt (default: de default branch)")
    s.add_argument("--env-van", help=".env binnen de hoofdrepo (geen symlink) die naar de worktree wordt gekopieerd")
    s.set_defaults(f=cmd_maak)
    s = sub.add_parser("ignore-voorstel")
    s.add_argument("--repo", required=True)
    s.set_defaults(f=cmd_ignore)
    s = sub.add_parser("opruim")
    s.add_argument("--repo", required=True)
    s.add_argument("--pad", required=True)
    s.add_argument("--archief", help="map waar .devloop/ van de worktree naartoe wordt gekopieerd")
    s.add_argument("--branch-verwijderen", action="store_true", help="git branch -d (alleen als gemerged)")
    s.set_defaults(f=cmd_opruim)
    s = sub.add_parser("installeer-voorstel")
    s.add_argument("--pad", required=True)
    s.set_defaults(f=cmd_installeer)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
