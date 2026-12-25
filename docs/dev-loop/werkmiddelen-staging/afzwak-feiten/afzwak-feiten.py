#!/usr/bin/env python3
"""afzwak-feiten: verzamelt wat een bouw aan tests, checks en pakketten heeft gewijzigd. Zie README.md.

Alleen lezen, alleen standaardbibliotheek, git via subprocess. Keurt niets goed: de guard van slice-build oordeelt over elk feit.
Vergelijkt commits (red..HEAD; pakketten basis..HEAD), niet de werkboom.
Uitvoer: JSON op stdout. Exitcode 0 = alle feiten verzameld (ook nul), 2 = fout, met {"fout": ...} en zonder feiten.
"""
import argparse
import json
import re
import subprocess
import sys

GIT = ["git", "--no-optional-locks", "--literal-pathspecs", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
       "-c", "protocol.ext.allow=never"]
MAX_DETAIL = 3000   # tekens per feit; wat wegvalt wordt genoemd
NUL = re.compile(r"0+")

TEST = re.compile(r"(^|/)(tests?|__tests__|e2e|specs?)/|\.(test|spec|e2e|cy)\.[^/]+$|Tests?\.(cs|vb|fs)$|[^/]*\.Tests?/|(^|/)test_[^/]*\.py$", re.I)
SNAPSHOT = re.compile(r"\.snap$|(^|/)__snapshots__/|\.verified\.[^/]+$", re.I)
CONTROLE = re.compile(
    r"(^|/)(CONSTRAINTS\.md|\.editorconfig|\.globalconfig|global\.json|\.?eslint[^/]*|tsconfig[^/]*\.json|jsconfig[^/]*\.json"
    r"|\.?(vitest|vite|jest|playwright|cypress|karma|stryker|biome|stylelint|prettier|nyc|c8|lintstaged|lint-staged|gitleaks|commitlint)[^/]*"
    r"|[^/]*\.runsettings|coverlet[^/]*|stylecop[^/]*|Directory\.Build\.(props|targets)|\.gitlab-ci\.yml|azure-pipelines[^/]*)$"
    r"|(^|/)\.(github/(workflows|actions)|husky)/", re.I)
PROJECT = re.compile(r"\.(cs|vb|fs)proj$|(^|/)Directory\.(Packages|Build)\.(props|targets)$", re.I)
PROJECT_CHECK = re.compile(r"NoWarn|WarningsAsErrors|WarnAsError|WarningLevel|Analy[sz]|<Nullable|EnforceCodeStyle|IsTestProject|Threshold|CollectCoverage|\bRemove\s*=", re.I)
# Geen code: hierin zoeken naar skip of een lege catch levert alleen ruis.
GEEN_CODE = re.compile(r"\.(md|mdx|txt|svg|png|jpe?g|gif|webp|avif|ico|pdf|woff2?|ttf|otf|eot|zip|gz|mp4)$|(^|/)(package-lock\.json|npm-shrinkwrap\.json|yarn\.lock|pnpm-lock\.yaml|packages\.lock\.json)$", re.I)
ASSERT = re.compile(r"\b(expect|assert\w*|should|Should\w*|Verify\w*)\b|(?<![.\w])(it|test|describe)\b\s*[.(]|\[\s*(Fact|Theory|InlineData|MemberData|ClassData|Test|TestCase|TestMethod|DataRow)\b", re.I)
PATRONEN = (
    ("skip_of_only", re.compile(
        r"\.\s*(skip|skipIf|runIf|only|todo|fixme|fails|failing)\b|(?<![.\w])(xit|xtest|xdescribe|xcontext|fit|fdescribe|fcontext)\s*[.(]"
        r"|\bSkip(When|Unless|Type)?\s*=|\[\s*(Ignore|Explicit)\b|\bAssert\.(Ignore|Inconclusive|Skip\w*)\s*\(|pytest\.(mark\.(skip|xfail)|skip)")),
    ("onderdrukking", re.compile(
        r"@ts-(ignore|expect-error|nocheck)|eslint-disable|biome-ignore|stylelint-disable|prettier-ignore|(istanbul|c8|v8)\s+ignore|Stryker\s+disable"
        r"|#pragma\s+warning\s+disable|#nullable\s+disable|SuppressMessage|ExcludeFromCodeCoverage|NOSONAR|gitleaks:allow|\bnoqa\b", re.I)),
    ("fout_genegeerd", re.compile(r"\|\|\s*(true\b|:(?=[\s\"']|$)|exit\s+0\b)|continue-on-error|--passWithNoTests|passWithNoTests|--no-verify|allow_failure", re.I)),
)
LEGE_CATCH = re.compile(r"\bcatch\b\s*(\([^)]*\)\s*)?(when\s*\([^)]*\)\s*)?\{(\s|//[^\n]*\n|/\*(?:(?!\*/).)*\*/)*\}|\.catch\(\s*(\(\s*\w*\s*\)|\w+)\s*=>\s*(\{\s*\}|undefined|null)\s*\)", re.S)
PAKKET_SECTIES = ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies", "overrides", "resolutions")
CSPROJ_PAKKET = re.compile(r"<(PackageReference|PackageVersion|GlobalPackageReference|PackageDownload|DotNetCliToolReference)\b([^>]*)>(?:\s*<Version>([^<]*)</Version>)?", re.I)


class Fout(Exception):
    pass


def git(wt, *args, ok=(0,)):
    try:
        r = subprocess.run([*GIT, *args], cwd=wt, capture_output=True, stdin=subprocess.DEVNULL, timeout=120)
    except (OSError, subprocess.SubprocessError) as e:
        raise Fout(f"git {args[0]}: {type(e).__name__}")
    if r.returncode not in ok:
        raise Fout(f"git {args[0]} (exit {r.returncode}): {r.stderr.decode('utf-8', 'replace').strip()[:300]}")
    return r


def commit(wt, naam, sha):
    if not re.fullmatch(r"[0-9a-f]{7,64}", sha):
        raise Fout(f"--{naam} is geen sha")
    uit = git(wt, "rev-parse", "--verify", "--quiet", "--end-of-options", sha + "^{commit}", ok=(0, 1, 128))
    if uit.returncode:
        raise Fout(f"--{naam} {sha} is geen commit in deze repo")
    vol = uit.stdout.decode().strip()
    if git(wt, "merge-base", "--is-ancestor", vol, "HEAD", ok=(0, 1)).returncode:
        raise Fout(f"--{naam} {sha} is geen voorganger van HEAD")
    return vol


def tekst(b):
    return b.decode("utf-8", "replace")


def wijzigingen(wt, van, naar="HEAD"):
    """[(status, oud pad, nieuw pad, oude blob, nieuwe blob, gelijkenis)] van `van` naar `naar`, met hernoemingen."""
    delen = git(wt, "diff-tree", "-r", "-z", "--raw", "--no-abbrev", "-M", "-l0", "--no-ext-diff", van, naar).stdout.split(b"\0")
    uit, i = [], 0
    while i < len(delen) and delen[i]:
        oud_mode, nieuw_mode, oud_sha, nieuw_sha, status = tekst(delen[i]).lstrip(":").split(" ")
        oud_sha, nieuw_sha = ("0" if mode == "160000" else sha for mode, sha in ((oud_mode, oud_sha), (nieuw_mode, nieuw_sha)))   # submodule: geen inhoud
        oud = nieuw = delen[i + 1].decode("utf-8", "surrogateescape")
        i += 2
        if status[0] in "RC":
            nieuw = delen[i].decode("utf-8", "surrogateescape")
            i += 1
        uit.append((status[0], oud, nieuw, oud_sha, nieuw_sha, status[1:]))
    return uit


def blob(wt, sha):
    if NUL.fullmatch(sha):
        return ""
    return tekst(git(wt, "cat-file", "blob", sha).stdout)


def regels(wt, oud, nieuw):
    """(weg, bij): [(regelnummer, tekst)]. Vergelijkt blobs, zodat .gitattributes een wijziging niet als binair kan verbergen."""
    if NUL.fullmatch(oud) or NUL.fullmatch(nieuw):
        def alle(sha):
            return list(enumerate(blob(wt, sha).split("\n"), 1)) if not NUL.fullmatch(sha) else []
        return alle(oud), alle(nieuw)
    weg, bij, a, b, bezig = [], [], 0, 0, False
    for r in tekst(git(wt, "diff", "-a", "-U0", "--no-color", "--no-ext-diff", "--no-textconv", oud, nieuw).stdout).split("\n"):
        m = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@", r)
        if m:
            a, b, bezig = int(m[1]), int(m[2]), True
        elif bezig and r.startswith("-"):
            weg.append((a, r[1:]))
            a += 1
        elif bezig and r.startswith("+"):
            bij.append((b, r[1:]))
            b += 1
    return weg, bij


def toon(weg, bij):
    lijst = [f"-{n}: {t.strip()[:300]}" for n, t in weg if t.strip()] + [f"+{n}: {t.strip()[:300]}" for n, t in bij if t.strip()]
    uit, lengte = [], 0
    for i, r in enumerate(lijst):
        lengte += len(r) + 1
        if lengte > MAX_DETAIL:
            uit.append(f"(nog {len(lijst) - i} regels niet getoond: lees de diff)")
            break
        uit.append(r)
    return "\n".join(uit)


def pakketten(pad, inhoud):
    """{naam: versie} uit package.json of een .NET-projectbestand."""
    if pad.endswith("package.json"):
        try:
            data = json.loads(inhoud or "{}")
        except ValueError:
            return None
        return {f"{n} ({s})": str(v) for s in PAKKET_SECTIES if isinstance(data, dict) and isinstance(data.get(s), dict) for n, v in data[s].items()}
    uit = {}
    for m in CSPROJ_PAKKET.finditer(re.sub(r"<!--.*?-->", "", inhoud, flags=re.S)):
        attr = {k.lower(): w for k, _, w in re.findall(r"(\w+)\s*=\s*([\"'])(.*?)\2", m[2], re.S)}
        naam = attr.get("include") or attr.get("update")
        if naam:
            uit[naam.lower()] = attr.get("version") or attr.get("versionoverride") or m[3] or "zonder versie"
    return uit


def is_pakketbestand(pad):
    return pad.rsplit("/", 1)[-1] == "package.json" or bool(PROJECT.search(pad))


def verzamel(wt, red, basis, vast):
    feiten = []

    def feit(soort, bestand, detail):
        feiten.append({"id": f"F{len(feiten) + 1}", "soort": soort, "bestand": bestand, "detail": detail})

    bekend = git(wt, "ls-tree", "-r", "-z", "--name-only", "--full-tree", red).stdout.decode("utf-8", "surrogateescape").split("\0")
    onbekend = vast - set(bekend)   # zou anders stil nul feiten geven
    if onbekend:
        raise Fout(f"vast bestand bestaat niet op --red: {sorted(onbekend)}")

    sinds_basis = wijzigingen(wt, basis)
    splitsing = tekst(git(wt, "merge-base", red, basis).stdout).strip()
    eigen = {p for w in sinds_basis + wijzigingen(wt, splitsing, red) for p in (w[1], w[2])}
    for status, oud, nieuw, a, b, gelijk in wijzigingen(wt, red):
        is_vast = oud in vast
        # Op --red en nu gelijk aan de basisbranch van dat moment: de wijziging komt uit een merge van de basisbranch, niet uit de bouw.
        if not is_vast and oud not in eigen and nieuw not in eigen:
            continue
        weg, bij = regels(wt, a, b)
        if is_vast:
            if status == "D":
                feit("vast_verwijderd", oud, "vast testbestand verwijderd")
            elif status == "R":
                feit("vast_hernoemd", oud, f"hernoemd naar {nieuw} ({int(gelijk)}% gelijk)\n{toon(weg, bij)}".strip())
            elif weg or not bij:
                feit("vast_gewijzigd", oud, toon(weg, bij) or f"bestandstype of rechten gewijzigd (status {status})")
            else:
                feit("vast_aangevuld", oud, "alleen toegevoegde regels\n" + toon(weg, bij))
        elif TEST.search(oud) and not GEEN_CODE.search(oud) and status in "DR":
            feit("test_verwijderd" if status == "D" else "test_hernoemd", oud, "testbestand verwijderd" if status == "D" else f"hernoemd naar {nieuw}\n{toon(weg, bij)}".strip())
        elif weg and (SNAPSHOT.search(oud) or TEST.search(oud) and any(ASSERT.search(t) for _, t in weg)):
            feit("test_regels_weg", oud, toon(weg, bij))
        if CONTROLE.search(oud) or CONTROLE.search(nieuw):
            kop = {"A": "nieuw bestand\n", "D": "bestand verwijderd\n", "R": f"hernoemd naar {nieuw}\n"}.get(status, "")
            feit("check_gewijzigd", oud, (kop + toon(weg, bij)).strip() or f"status {status}")
        elif PROJECT.search(nieuw):
            w, t = ([x for x in lijst if PROJECT_CHECK.search(x[1])] for lijst in (weg, bij))
            if w or t:
                feit("check_gewijzigd", oud, toon(w, t))
        elif nieuw.rsplit("/", 1)[-1] == "package.json" and status != "D":
            try:
                voor, na = (json.loads(blob(wt, s) or "{}") for s in (a, b))
                voor, na = (x if isinstance(x, dict) else {} for x in (voor, na))
            except ValueError:
                feit("check_gewijzigd", oud, "package.json is geen leesbare JSON")
            else:
                for k in sorted((voor.keys() | na.keys()) - set(PAKKET_SECTIES) - {"name", "version", "description"}):
                    x, y = voor.get(k), na.get(k)
                    if k == "scripts" and isinstance(x or {}, dict) and isinstance(y or {}, dict):
                        for s in sorted((x or {}).keys() | (y or {}).keys()):
                            if (x or {}).get(s) != (y or {}).get(s):
                                feit("check_gewijzigd", oud, f"script {s}: {json.dumps((x or {}).get(s))} -> {json.dumps((y or {}).get(s))}")
                    elif x != y:
                        feit("check_gewijzigd", oud, f"{k}: {json.dumps(x, ensure_ascii=False)[:1000]} -> {json.dumps(y, ensure_ascii=False)[:1000]}")
        if status != "D" and not GEEN_CODE.search(nieuw):
            for soort, patroon in PATRONEN:
                raak = [(n, t) for n, t in bij if patroon.search(t)]
                if raak:
                    feit(soort, nieuw, toon([], raak))
            # Een lege catch kan over meer regels staan: zoek in het hele bestand en houd wat een toegevoegde regel raakt.
            inhoud, nieuwe = blob(wt, b), {n for n, _ in bij}
            raak = []
            for m in LEGE_CATCH.finditer(inhoud):
                n = inhoud.count("\n", 0, m.start()) + 1
                if nieuwe & set(range(n, n + m[0].count("\n") + 1)):
                    raak.append((n, " ".join(m[0].split())))
            if raak:
                feit("lege_catch", nieuw, toon([], raak))

    for status, oud, nieuw, a, b, _ in sinds_basis:   # ook van voor --red: de installatie vooraf hoort bij de spec te passen
        if status == "D" or not is_pakketbestand(nieuw):
            continue
        voor, na = pakketten(oud, blob(wt, a)), pakketten(nieuw, blob(wt, b))
        if na is None:
            feit("pakket_onleesbaar", nieuw, "manifest is geen leesbare JSON")
            continue
        for naam in sorted(na.keys() - (voor or {}).keys()):
            feit("nieuw_pakket", nieuw, f"{naam}: {na[naam]}")
    return feiten


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Fout(message)


def main():
    try:
        p = Parser(prog="afzwak-feiten", add_help=False, allow_abbrev=False)
        p.add_argument("--worktree", required=True)
        p.add_argument("--red", required=True)
        p.add_argument("--basis", required=True)
        p.add_argument("--vast", action="append", required=True)
        a = p.parse_args()
        red, basis = commit(a.worktree, "red", a.red), commit(a.worktree, "basis", a.basis)
        feiten = verzamel(a.worktree, red, basis, set(a.vast))
        head = tekst(git(a.worktree, "rev-parse", "HEAD").stdout).strip()
        uit, code = {"aantal_feiten": len(feiten), "red": red, "basis": basis, "head": head, "feiten": feiten}, 0
    except Fout as e:
        uit, code = {"fout": str(e)}, 2
    except Exception as e:   # nooit een half resultaat
        uit, code = {"fout": f"interne fout: {type(e).__name__}"}, 2
    # Een bestandsnaam die geen utf-8 is mag de uitvoer niet breken.
    print(json.dumps(uit, ensure_ascii=False, indent=1).encode("utf-8", "backslashreplace").decode("utf-8"))
    sys.exit(code)


if __name__ == "__main__":
    main()
