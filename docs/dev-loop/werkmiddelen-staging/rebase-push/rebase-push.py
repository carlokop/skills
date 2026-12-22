#!/usr/bin/env python3
"""rebase-push (B8, CONCEPT, niet geactiveerd). Zie README.md.

Rebase van de eigen featurebranch op de default branch, ALLEEN lokaal vlak voor de eerste push, en die eerste
push (`git push -u <remote> <branch>`, geen lease, geen refspec; besluit A11). Na de eerste push weigert het
script te rebasen. De oude push met --force-with-lease bestaat nog maar vraagt `--met-lease` (niet voor de pilot).
Nooit naar main/master/de default branch, nooit --force, nooit mergen. Geen netwerk tenzij
`--fetch` of een remote die zelf over het netwerk gaat. CI starten en PR's doet dit script niet.
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = geweigerd of conflict, 2 = invoerfout.
"""
import argparse
import json
import os
import re
import subprocess
import sys

BESCHERMD = {"main", "master"}
# git in een repo van de bouwer: geen core.fsmonitor, geen hooks, geen optionele locks (P2-7)
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never", "-c", "protocol.file.allow=never",
              # geen ondertekening (gpg/ssh-programma's uit de config), geen submodules, geen tags mee (B8b herstel)
              "-c", "commit.gpgSign=false", "-c", "push.gpgSign=false", "-c", "push.recurseSubmodules=no",
              "-c", "submodule.recurse=false", "-c", "push.followTags=false"]
NAAM = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]*")      # branch, remote: nooit beginnend met '-'
REF = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/~^-]*")     # --onto: ook sha en herkomst~1
# Repo-eigen config die code laat draaien of verkeer omleidt: de rebase-push weigert (P2-7)
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy|alternaterefscommand)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|gpg\.ssh\.defaultkeycommand|include\.path|includeif\..*|http\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|pushurl|vcs))$")


# Omleiding van een push naar een andere ref (ook force): in elke scope, ook global en system
PUSH_OMLEIDING = re.compile(r"(?i)^remote\..*\.(push|mirror)$")


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def git(cwd, *args):
    r = subprocess.run([*GIT_VEILIG, *args], cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def risico_config(worktree):
    """Sleutels in de lokale of worktree-config die uitvoerbare of omleidende instellingen zijn."""
    rc, o, err = git(worktree, "config", "--list", "--show-scope", "-z")
    if rc != 0:  # fail-closed: een config die we niet kunnen lezen kunnen we niet beoordelen
        uit({"uitslag": "GEWEIGERD", "reden": "de git-config is niet te lezen: " + err}, 1)
    gevonden = []
    # -z: "<scope>\0<sleutel>\n<waarde>\0" per instelling; een '=' in een subsectienaam verschuift niets meer
    delen = o.split("\0")
    for scope, item in zip(delen[0::2], delen[1::2]):
        sleutel, _, waarde = item.partition("\n")
        if PUSH_OMLEIDING.match(sleutel):
            gevonden.append(sleutel)
        elif scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.url", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def controle(a):
    """Gedeelde voorwaarden: geldige eigen featurebranch, niet beschermd, HEAD staat erop."""
    b = a.branch
    # Vastgezette pilot (optioneel, fail-closed): alleen deze remote en alleen branchnamen die VOLLEDIG op het patroon passen
    if a.vaste_remote is not None and a.remote != a.vaste_remote:
        uit({"uitslag": "GEWEIGERD", "reden": f"remote {a.remote!r} is niet de vaste remote {a.vaste_remote!r}"}, 1)
    if a.branch_patroon is not None and not re.fullmatch(a.branch_patroon, b):
        uit({"uitslag": "GEWEIGERD", "reden": f"branchnaam {b!r} past niet volledig op het vaste patroon {a.branch_patroon!r}"}, 1)
    for naam, w, pat in (("branch", b, NAAM), ("default", a.default, NAAM), ("remote", a.remote, NAAM),
                         ("onto", a.onto or "x", REF)):
        if not pat.fullmatch(w) or w.endswith("/") or ".." in w:
            uit({"uitslag": "FOUT", "reden": f"ongeldige waarde voor {naam} (geen '-' vooraan, geen '..')"}, 2)
    risico = risico_config(a.worktree)
    if risico:
        uit({"uitslag": "GEWEIGERD", "reden": "de config van de repo bevat instellingen die code laten draaien of verkeer omleiden",
             "sleutels": risico}, 1)
    # de echte default branch uit <remote>/HEAD (naast main, master en --default)
    rc, kop, _ = git(a.worktree, "symbolic-ref", "--short", f"refs/remotes/{a.remote}/HEAD")
    echte = kop.split("/", 1)[1] if rc == 0 and "/" in kop else None
    if b in BESCHERMD or b == a.default or b == echte:
        uit({"uitslag": "GEWEIGERD", "reden": f"{b} is main, master of de default branch"}, 1)
    rc, huidig, _ = git(a.worktree, "symbolic-ref", "--short", "HEAD")
    if rc != 0 or huidig != b:
        uit({"uitslag": "GEWEIGERD", "reden": f"worktree staat op {huidig!r}, niet op {b}"}, 1)
    if os.path.lexists(os.path.join(a.worktree, ".gitmodules")):
        uit({"uitslag": "GEWEIGERD", "reden": "de worktree heeft submodules (.gitmodules): niet ondersteund"}, 1)
    rc, o, err = git(a.worktree, "status", "--porcelain", "--ignore-submodules=all")
    if rc != 0:
        uit({"uitslag": "GEWEIGERD", "reden": "git status mislukt: " + err}, 1)
    if o.strip():
        uit({"uitslag": "GEWEIGERD", "reden": "worktree is niet schoon", "vuil": o.splitlines()}, 1)


def doel_ref(a):
    if a.onto:
        return a.onto
    rc, _, _ = git(a.worktree, "rev-parse", "--verify", "-q", f"refs/remotes/{a.remote}/{a.default}")
    return f"{a.remote}/{a.default}" if rc == 0 else a.default


def kop(a):
    """HEAD als sha; fail-closed als dat niet lukt."""
    rc, h, err = git(a.worktree, "rev-parse", "HEAD")
    if rc != 0:
        uit({"uitslag": "GEWEIGERD", "reden": "kan HEAD niet lezen: " + err}, 1)
    return h


def op_remote(a):
    """Lokaal bekend dat de branch al op de remote staat (remote-ref of upstream-config)? Geeft een reden of None."""
    rc, refs, err = git(a.worktree, "for-each-ref", "--format=%(refname)", "refs/remotes/")
    if rc != 0:
        uit({"uitslag": "GEWEIGERD", "reden": "kan de remote-refs niet lezen: " + err}, 1)
    for ref in refs.splitlines():
        if ref[len("refs/remotes/"):].partition("/")[2] == a.branch:  # elke remote, niet alleen --remote
            return f"{ref} bestaat"
    rc, _, err = git(a.worktree, "config", "--get", f"branch.{a.branch}.merge")
    if rc not in (0, 1):  # 1 = sleutel bestaat niet
        uit({"uitslag": "GEWEIGERD", "reden": "kan de upstream-config niet lezen: " + err}, 1)
    if rc == 0:
        return f"branch.{a.branch} heeft een upstream"
    return None


def weiger_na_eerste_push(a):
    reden = op_remote(a)
    if reden:
        uit({"uitslag": "GEWEIGERD", "reden": f"de branch staat al op de remote ({reden}): niet meer rebasen, "
             "gebruik gewone commits (besluit A11)"}, 1)


def cmd_rebase(a):
    controle(a)
    weiger_na_eerste_push(a)
    if a.fetch:
        rc, _, err = git(a.worktree, "fetch", "--", a.remote)  # alleen op uitdrukkelijk verzoek
        if rc != 0:
            uit({"uitslag": "MISLUKT", "reden": "fetch mislukt: " + err}, 1)
        weiger_na_eerste_push(a)  # de fetch kan de remote-ref van de branch hebben binnengehaald
    doel = doel_ref(a)
    if git(a.worktree, "rev-parse", "--verify", "-q", doel + "^{commit}")[0] != 0:
        uit({"uitslag": "GEWEIGERD", "reden": f"doel-ref {doel} bestaat niet (geef --default of --onto, of haal "
             "eerst op met --fetch)"}, 1)
    voor = kop(a)
    rc, _, err = git(a.worktree, "merge-base", "--is-ancestor", doel, "HEAD")
    if rc not in (0, 1):  # 1 = geen voorouder
        uit({"uitslag": "GEWEIGERD", "reden": "merge-base mislukt: " + err}, 1)
    if rc == 0:
        uit({"uitslag": "OK", "status": "al-bijgewerkt", "doel": doel, "head": voor}, 0)
    rc, _, err = git(a.worktree, "rebase", "--no-verify", "--no-gpg-sign", doel)
    if rc != 0:
        afgebroken = git(a.worktree, "rebase", "--abort")[0] == 0
        uit({"uitslag": "CONFLICT", "reden": err.splitlines()[-1] if err else "rebase mislukt",
             "doel": doel, "head": kop(a), "afgebroken": afgebroken}, 1)
    uit({"uitslag": "OK", "status": "gerebased", "doel": doel, "head_voor": voor,
         "head": kop(a)}, 0)


def cmd_push_eerste(a):
    """Eerste push: `git push -u <remote> <branch>`, zonder lease en zonder refspec, alleen als de branch op de
    remote nog niet bestaat. Fail-closed: kan dat niet worden vastgesteld, dan geen push."""
    controle(a)
    weiger_na_eerste_push(a)
    rc, o, err = git(a.worktree, "ls-remote", "--heads", "--exit-code", "--", a.remote, f"refs/heads/{a.branch}")
    if rc == 0:
        uit({"uitslag": "GEWEIGERD", "reden": "de branch bestaat al op de remote: gebruik gewone commits, geen tweede "
             "push-eerste", "remote": o}, 1)
    if rc != 2:  # 2 = verbinding gelukt, geen overeenkomende ref; al het andere is onzeker
        uit({"uitslag": "GEWEIGERD", "reden": "kan niet vaststellen of de branch op de remote bestaat: " + err}, 1)
    # Proef: de push moet precies een nieuwe branch zijn, refs/heads/B:refs/heads/B, zonder '+' (config kan omleiden)
    rc, o, err = git(a.worktree, "push", "--dry-run", "--porcelain", "--no-verify", "--signed=no", "-u", "--", a.remote, a.branch)
    regels = [r for r in o.splitlines() if "\t" in r]
    if rc != 0 or len(regels) != 1 or regels[0].split("\t")[:2] != ["*", f"refs/heads/{a.branch}:refs/heads/{a.branch}"]:
        uit({"uitslag": "GEWEIGERD", "reden": "de proefpush (dry-run) is niet precies een nieuwe branch "
             f"refs/heads/{a.branch}:refs/heads/{a.branch}", "proef": regels or err}, 1)
    head = kop(a)
    cmd = ["push", "--dry-run"] if a.droog else ["push"]
    cmd += ["--no-verify", "--signed=no", "-u", "--", a.remote, a.branch]
    rc2, _, err = git(a.worktree, *cmd)
    if rc2 != 0:
        uit({"uitslag": "GEWEIGERD", "reden": "push mislukt: " + err, "commando": ["git", *cmd]}, 1)
    uit({"uitslag": "OK", "status": "droog" if a.droog else "gepusht", "head": head, "commando": ["git", *cmd]}, 0)


def cmd_push(a):
    """Push met lease: alleen met --met-lease. Niet voor de pilot (na de eerste push wordt niet meer gerebased)."""
    if not a.met_lease:
        uit({"uitslag": "GEWEIGERD", "reden": "push met --force-with-lease en refspec is niet voor de pilot: gebruik "
             "push-eerste (eerste push) of gewone commits; uitdrukkelijk toch: --met-lease"}, 1)
    controle(a)
    head = kop(a)
    rc, bekend, _ = git(a.worktree, "rev-parse", "--verify", "-q", f"refs/remotes/{a.remote}/{a.branch}")
    if rc == 0 and bekend == head:
        uit({"uitslag": "OK", "status": "al-gepusht", "head": head}, 0)
    # Altijd een expliciete refspec zonder '+' en een lease op de bekende stand; nooit --force.
    cmd = ["push", "--dry-run"] if a.droog else ["push"]
    cmd += ["--no-verify", "--signed=no",
            f"--force-with-lease=refs/heads/{a.branch}:{bekend}" if rc == 0 else "--force-with-lease=refs/heads/%s:" % a.branch,
            "--", a.remote, f"refs/heads/{a.branch}:refs/heads/{a.branch}"]
    rc2, _, err = git(a.worktree, *cmd)
    if rc2 != 0:
        uit({"uitslag": "GEWEIGERD", "reden": "push mislukt (lease of remote): " + err, "commando": ["git", *cmd]}, 1)
    uit({"uitslag": "OK", "status": "droog" if a.droog else "gepusht", "head": head, "commando": ["git", *cmd]}, 0)


def cmd_beide(a):
    # Eerst rebase (laat zelf uit), daarna push; hier ketenen we de twee door de uitvoer af te vangen.
    import io
    import contextlib
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            cmd_rebase(a)
    except SystemExit as e:
        if e.code != 0:
            sys.stdout.write(buf.getvalue())
            sys.exit(e.code)
    cmd_push_eerste(a)


def main():
    p = argparse.ArgumentParser(prog="rebase-push")
    sub = p.add_subparsers(dest="cmd", required=True)
    for naam, f in (("rebase", cmd_rebase), ("push-eerste", cmd_push_eerste), ("push", cmd_push),
                  ("rebase-push", cmd_beide)):
        s = sub.add_parser(naam)
        s.add_argument("--worktree", required=True)
        s.add_argument("--branch", required=True)
        s.add_argument("--default", default="main")
        s.add_argument("--remote", default="origin")
        s.add_argument("--onto", help="ref om op te rebasen (standaard <remote>/<default>, anders <default>)")
        s.add_argument("--fetch", action="store_true", help="eerst git fetch <remote> (netwerk)")
        s.add_argument("--vaste-remote", help="zet de remote vast: elke andere remote wordt geweigerd (pilot: origin)")
        s.add_argument("--branch-patroon", help="regex; de branchnaam moet er volledig op passen (fullmatch), anders "
                       "geweigerd (pilot: ^task/[0-9]+-[a-z0-9-]+$)")
        s.add_argument("--droog", action="store_true", help="push --dry-run")
        if naam == "push":
            s.add_argument("--met-lease", action="store_true", help="oude push met --force-with-lease (niet in de pilot)")
        s.set_defaults(f=f)
    a = p.parse_args()
    if a.branch_patroon is not None:
        try:
            re.compile(a.branch_patroon)
        except re.error as e:
            uit({"uitslag": "FOUT", "reden": f"ongeldig --branch-patroon: {e}"}, 2)
    a.f(a)


if __name__ == "__main__":
    main()
