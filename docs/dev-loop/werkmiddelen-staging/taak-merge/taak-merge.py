#!/usr/bin/env python3
"""taak-merge (CONCEPT, niet geactiveerd). Zie README.md. Bron: ADR-008 punt 4.3, ACT-33.10.

Merget een taakbranch zonder checkout in de featurebranch (merge-commit met twee ouders).
Alleen standaardbibliotheek; git alleen via subprocess. Netwerk alleen bij --push (gewone push, nooit force).
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = geweigerd of gestopt, 2 = invoerfout.
"""
import argparse
import json
import re
import subprocess
import sys

MIN_GIT = (2, 38)
NAAM = r"[A-Za-z0-9][A-Za-z0-9._/-]*"


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


# git in een repo van de bouwer: geen core.fsmonitor, geen hooks, geen optionele locks
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
# repo-eigen config die code laat draaien of verkeer omleidt (zelfde controle als worktree-lifecycle)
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


def parse_versie(tekst):
    m = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", tekst)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)) if m else (0, 0, 0)


def versie_ok(v):
    return tuple(v[:2]) >= MIN_GIT


def geldige_naam(n):
    return bool(re.fullmatch(NAAM, n)) and ".." not in n and not n.endswith(("/", ".lock", "."))


def bestaat(repo, branch):
    return git(repo, "rev-parse", "--verify", "-q", "refs/heads/" + branch + "^{commit}")[0] == 0


def beschermde_branches(repo, remote):
    """main, master en de default branch van de gekozen remote (<remote>/HEAD)."""
    namen = {"main", "master"}
    rc, o, _ = git(repo, "symbolic-ref", "--short", f"refs/remotes/{remote}/HEAD")
    if rc == 0 and "/" in o:
        namen.add(o.split("/", 1)[1])
    return namen


def uitgecheckt_pad(repo, branch):
    """Pad van de worktree waarin de branch staat (hoofdworktree inbegrepen), anders None.
    Geeft False terug als git worktree list faalt (fail-closed)."""
    rc, o, _ = git(repo, "worktree", "list", "--porcelain")
    if rc != 0:
        return False
    pad = None
    for regel in o.splitlines():
        if regel.startswith("worktree "):
            pad = regel[len("worktree "):]
        elif regel == "branch refs/heads/" + branch:
            return pad
    return None


def cmd_merge(a):
    rc, o, _ = git(a.repo, "--version")
    if rc != 0 or not versie_ok(parse_versie(o)):
        uit({"uitslag": "GEWEIGERD", "uitkomst": "git_te_oud", "reden": f"git {MIN_GIT[0]}.{MIN_GIT[1]} of nieuwer nodig (merge-tree --write-tree)",
             "gevonden": o}, 1)
    for naam, waarde in (("--taak", a.taak), ("--feature", a.feature), ("--remote", a.remote)):
        if not geldige_naam(waarde):
            uit({"uitslag": "GEWEIGERD", "reden": f"ongeldige naam bij {naam}: {waarde}"}, 2)
    if git(a.repo, "rev-parse", "--git-dir")[0] != 0:
        uit({"uitslag": "GEWEIGERD", "reden": f"geen git-repo: {a.repo}"}, 2)
    weiger_bij_risico(a.repo)
    for naam in (a.taak, a.feature):
        if not bestaat(a.repo, naam):
            uit({"uitslag": "GEWEIGERD", "uitkomst": "onbekende_branch", "reden": f"branch bestaat niet lokaal: {naam}"}, 1)
    if a.feature == a.taak:
        uit({"uitslag": "GEWEIGERD", "uitkomst": "geweigerd", "reden": "taakbranch en featurebranch zijn dezelfde branch"}, 1)
    if a.feature in beschermde_branches(a.repo, a.remote):
        uit({"uitslag": "GEWEIGERD", "uitkomst": "geweigerd", "reden": f"{a.feature} is main, master of de default branch; alleen Carlo merget daarheen"}, 1)
    pad = uitgecheckt_pad(a.repo, a.feature)
    if pad is False:
        uit({"uitslag": "GEWEIGERD", "uitkomst": "worktree_onbekend",
             "reden": "git worktree list faalt; niet te bepalen of de featurebranch uitgecheckt staat (escaleer)"}, 1)
    if pad:
        uit({"uitslag": "GEWEIGERD", "uitkomst": "uitgecheckt", "pad": pad,
             "reden": "featurebranch staat uitgecheckt; update-ref zou index en werkmap laten staan (escaleer, GOV-37)"}, 1)
    oud = git(a.repo, "rev-parse", "refs/heads/" + a.feature)[1]
    taak_sha = git(a.repo, "rev-parse", "refs/heads/" + a.taak)[1]
    if git(a.repo, "merge-base", "--is-ancestor", taak_sha, oud)[0] == 0:
        uit({"uitslag": "OK", "uitkomst": "al_gemerged", "feature": a.feature, "taak": a.taak,
             "feature_oud": oud, "taak_sha": taak_sha, "reden": "taakbranch zit al in de featurebranch; niets veranderd"}, 0)

    r = subprocess.run([*GIT_VEILIG, "merge-tree", "--write-tree", "-z", "--name-only", oud, taak_sha],
                       cwd=a.repo, capture_output=True, text=True)
    delen = r.stdout.split("\0")
    if r.returncode == 1:
        bestanden = []
        for d in delen[1:]:
            if d == "":
                break
            bestanden.append(d)
        uit({"uitslag": "GESTOPT", "uitkomst": "conflict", "conflictbestanden": bestanden, "feature_oud": oud, "taak_sha": taak_sha,
             "reden": "de merge heeft een conflict; niets veranderd, Neo lost het op (ACT-33.10)"}, 1)
    if r.returncode != 0:
        uit({"uitslag": "MISLUKT", "reden": "git merge-tree mislukt", "fout": r.stderr.strip()}, 1)
    tree = delen[0].strip()
    bericht = a.bericht or f"Merge {a.taak} into {a.feature}"
    rc, nieuw, err = git(a.repo, "commit-tree", tree, "-p", oud, "-p", taak_sha, "-m", bericht)
    if rc != 0:
        uit({"uitslag": "MISLUKT", "reden": "git commit-tree mislukt (geen committer-identiteit?)", "fout": err}, 1)
    # oude waarde als controle: faalt als de branch intussen is verplaatst
    rc, _, err = git(a.repo, "update-ref", "refs/heads/" + a.feature, nieuw, oud)
    if rc != 0:
        uit({"uitslag": "GESTOPT", "uitkomst": "race", "feature_oud": oud, "fout": err,
             "reden": "de featurebranch is verplaatst tijdens de merge; niets veranderd, probeer opnieuw"}, 1)

    resultaat = {"uitslag": "OK", "uitkomst": "gemerged", "feature": a.feature, "taak": a.taak,
                 "feature_oud": oud, "feature_nieuw": nieuw, "taak_sha": taak_sha, "push": "niet_gevraagd"}
    code = 0
    if a.push:
        # gewone push, nooit --force, expliciete refspec zonder '+' (negeert remote.<r>.push), nooit main/master (hierboven al geweigerd)
        rc, _, err = git(a.repo, "push", a.remote, f"refs/heads/{a.feature}:refs/heads/{a.feature}")
        if rc == 0:
            resultaat["push"] = "ok"
        else:
            resultaat.update({"push": "mislukt", "push_fout": err or "onbekende fout",
                              "let_op": "de lokale featurebranch is wel bijgewerkt"})
            code = 1
    uit(resultaat, code)


class JsonParser(argparse.ArgumentParser):
    def error(self, message):
        uit({"uitslag": "GEWEIGERD", "reden": f"invoerfout: {message}"}, 2)


def parser():
    p = JsonParser(prog="taak-merge", description=__doc__)
    sub = p.add_subparsers(dest="opdracht", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--repo", required=True)
    m.add_argument("--taak", required=True)
    m.add_argument("--feature", required=True)
    m.add_argument("--bericht")
    m.add_argument("--push", action="store_true")
    m.add_argument("--remote", default="origin")
    m.set_defaults(f=cmd_merge)
    return p


if __name__ == "__main__":
    a = parser().parse_args()
    a.f(a)
