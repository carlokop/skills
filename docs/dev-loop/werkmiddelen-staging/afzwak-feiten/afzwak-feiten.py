#!/usr/bin/env python3
"""afzwak-feiten: verzamelt wat een bouw aan tests, checks en pakketten heeft gewijzigd. Zie README.md.

Alleen lezen, alleen standaardbibliotheek, git via subprocess. Keurt niets goed: de guard van slice-build oordeelt over elk feit.
Vergelijkt commits (red..HEAD; pakketten basis..HEAD; wat de basisbranch na de splitsing wijzigde ook met de basis), niet de werkboom.
Uitvoer: JSON op stdout. Exitcode 0 = alle feiten verzameld (ook nul), 2 = fout, met {"fout": ...} en zonder feiten.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter

GIT = ["git", "--no-optional-locks", "--literal-pathspecs", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
       "-c", "protocol.ext.allow=never"]
MAX_DETAIL = 3000   # tekens per feit; wat wegvalt wordt genoemd
NUL = re.compile(r"0+")

TEST = re.compile(r"(^|/)(tests?|__tests__|e2e|specs?)/|\.(test|spec|e2e|cy)\.[^/]+$|Tests?\.(cs|vb|fs)$|[._-]tests?/|(?-i:Tests?/)|(^|/)test_[^/]*\.py$", re.I)
SNAPSHOT = re.compile(r"\.snap$|(^|/)__snapshots__/|\.verified\.[^/]+$", re.I)
CONTROLE = re.compile(
    r"(^|/)(CONSTRAINTS\.md|\.editorconfig|\.globalconfig|global\.json|\.?eslint[^/]*|tsconfig[^/]*\.json|jsconfig[^/]*\.json"
    r"|\.?(vitest|vite|jest|playwright|cypress|karma|stryker|biome|stylelint|prettier|nyc|c8|lintstaged|lint-staged|gitleaks|commitlint|mocharc|lefthook)[^/]*"
    r"|[^/]*\.(runsettings|ruleset)|coverlet[^/]*|stylecop[^/]*|Directory\.Build\.(props|targets)|\.gitlab-ci\.yml|azure-pipelines[^/]*)$"
    r"|(^|/)\.(github/(workflows|actions)|husky)/", re.I)
SOLUTION = re.compile(r"\.sln[xf]?$", re.I)
PROJECT = re.compile(r"\.(cs|vb|fs)proj$|(^|/)Directory\.(Packages|Build)\.(props|targets)$", re.I)
PROJECT_CHECK = re.compile(r"NoWarn|WarningsAsErrors|WarnAsError|WarningLevel|Analy[sz]|<Nullable|EnforceCodeStyle|IsTestProject|Threshold|CollectCoverage|\bRemove\s*=", re.I)
# Geen code: hierin zoeken naar skip of een lege catch levert alleen ruis.
GEEN_CODE = re.compile(r"\.(md|mdx|txt|svg|png|jpe?g|gif|webp|avif|ico|pdf|woff2?|ttf|otf|eot|zip|gz|mp4)$|(^|/)(package-lock\.json|npm-shrinkwrap\.json|yarn\.lock|pnpm-lock\.yaml|packages\.lock\.json)$", re.I)
PATRONEN = (
    ("skip_of_only", re.compile(
        r"\.\s*(skip|skipIf|runIf|only|todo|fixme|fails|failing)\b|\[\s*[\"'`](skip|only|todo|fixme)[\"'`]\s*\]|\b(skip|only|todo)\s*:\s*(true\b|[\"'`])|(?<![.\w])(xit|xtest|xdescribe|xcontext|fit|fdescribe|fcontext)\s*[.(]"
        r"|\bSkip(When|Unless|Type)?\s*=|\bSkip\.(If|IfNot|When|Unless)\s*\(|\bSkippable(Fact|Theory)\b|\[\s*(Ignore|Explicit)\b|\bAssert\.(Ignore|Inconclusive|Skip\w*)\s*\(|pytest\.(mark\.(skip|xfail)|skip)")),
    ("onderdrukking", re.compile(
        r"@ts-(ignore|expect-error|nocheck)|eslint-disable|biome-ignore|stylelint-disable|prettier-ignore|(istanbul|c8|v8)\s+ignore|Stryker\s+disable"
        r"|#pragma\s+warning\s+disable|#nullable\s+disable|SuppressMessage|ExcludeFromCodeCoverage|NOSONAR|gitleaks:allow|\bnoqa\b", re.I)),
    ("fout_genegeerd", re.compile(r"\|\|\s*(true\b|:(?=[\s\"']|$)|exit\s+0\b)|continue-on-error|--passWithNoTests|passWithNoTests|--no-verify|allow_failure", re.I)),
)
# Alleen in tests: stoppen op een omgevingsvariabele, en in een bestaande test elke kale return.
RETURN_OMGEVING = re.compile(r"(process\.env|import\.meta\.env|Environment\.|os\.environ).*\breturn\b")
RETURN_KAAL = re.compile(r"(^|[){};:])\s*return\s*;?\s*\}?\s*$")
LEGE_CATCH = re.compile(r"\bcatch\b\s*(\([^)]*\)\s*)?(when\s*\([^)]*\)\s*)?\{(\s|//[^\n]*\n|/\*(?:(?!\*/).)*\*/)*\}|\.catch\(\s*(\(\s*\w*\s*\)|\w+)\s*=>\s*(\{\s*\}|undefined|null)\s*\)", re.S)
PAKKET_SECTIES = ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies", "overrides", "resolutions")
ANDERE_BRON = re.compile(r"npm:|git|https?:|file:|link:|[\w.-]+/", re.I)   # laatste: kort voor een GitHub-repo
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


def kort(t, n=300):
    return t if len(t) <= n else t[:n] + " (afgekapt: lees de diff)"


def toon(weg, bij):
    lijst = [f"{teken}{n}: {kort(t.strip())}" for teken, deel in (("-", weg), ("+", bij)) for n, t in deel if t.strip()]
    uit, lengte = [], 0
    for i, r in enumerate(lijst):
        lengte += len(r) + 1
        if lengte > MAX_DETAIL:
            uit.append(f"(nog {len(lijst) - i} regels niet getoond: lees de diff)")
            break
        uit.append(r)
    return "\n".join(uit)


def tel(wt, sha):
    return Counter(t.strip() for t in blob(wt, sha).split("\n"))


def houd(lijst, test):
    return [(n, t) for n, t in lijst if test(t.strip())]


def pakketten(pad, inhoud):
    """{sleutel: (pakketnaam, vermelding, versie)} uit package.json of een .NET-projectbestand."""
    uit = {}
    if pad.endswith("package.json"):
        try:
            data = json.loads(inhoud or "{}")
        except ValueError:
            return None
        for s in PAKKET_SECTIES:
            if isinstance(data, dict) and isinstance(data.get(s), dict):
                for n, v in data[s].items():
                    alias = re.match(r"npm:(@?[^@]+)", str(v))   # wat er echt geinstalleerd wordt
                    uit[f"{n} ({s})"] = (alias[1] if alias else n, f"{n} ({s})", str(v))
        return uit
    for m in CSPROJ_PAKKET.finditer(re.sub(r"<!--.*?-->", "", inhoud, flags=re.S)):
        attr = {k.lower(): w for k, _, w in re.findall(r"(\w+)\s*=\s*([\"'])(.*?)\2", m[2], re.S)}
        naam = attr.get("include") or attr.get("update")
        if naam:
            uit[naam.lower()] = (naam, naam, attr.get("version") or attr.get("versionoverride") or m[3] or "zonder versie")
    return uit


def instellingen(inhoud):
    """{naam: waarde} van alles in package.json behalve de pakketten, met elk script apart; None = onleesbaar."""
    try:
        data = json.loads(inhoud or "{}")
    except ValueError:
        return None
    uit = {k: v for k, v in data.items() if k not in (*PAKKET_SECTIES, "name", "version", "description")} if isinstance(data, dict) else {}
    if isinstance(uit.get("scripts"), dict):
        uit.update({f"script {k}": v for k, v in uit.pop("scripts").items()})
    return uit


def is_pakketbestand(pad):
    return pad.rsplit("/", 1)[-1] == "package.json" or bool(PROJECT.search(pad))


def paden(wt, sha):
    return set(git(wt, "ls-tree", "-r", "-z", "--name-only", "--full-tree", sha).stdout.decode("utf-8", "surrogateescape").split("\0"))


def verzamel(wt, red, basis, vast):
    feiten = []

    def feit(soort, bestand, detail, pakket=""):
        feiten.append({"id": f"F{len(feiten) + 1}", "soort": soort, "bestand": bestand, "pakket": pakket, "detail": detail})

    onbekend = vast - paden(wt, red)   # zou anders stil nul feiten geven
    if onbekend:
        raise Fout(f"vast bestand bestaat niet op --red: {sorted(onbekend)}")

    def beoordeel(status, oud, nieuw, a, b, gelijk, weg, bij, door_basis, kop=""):
        """Feiten over een bestand van blob a naar b. door_basis(k, x, y): deze waarde in package.json telt niet mee."""
        is_vast = oud in vast
        is_test = bool(TEST.search(oud)) and not (GEEN_CODE.search(oud) or CONTROLE.search(oud) or is_pakketbestand(oud))
        if is_vast:
            if status == "D":
                feit("vast_verwijderd", oud, kop + "vast testbestand verwijderd")
            elif status == "R":
                feit("vast_hernoemd", oud, kop + f"hernoemd naar {nieuw} ({int(gelijk)}% gelijk)\n{toon(weg, bij)}".strip())
            elif weg or not bij:
                feit("vast_gewijzigd", oud, kop + (toon(weg, bij) or f"bestandstype, rechten of lege regels gewijzigd (status {status})"))
            else:
                feit("vast_aangevuld", oud, kop + "alleen toegevoegde regels\n" + toon(weg, bij))
        elif is_test and status == "D":
            feit("test_verwijderd", oud, kop + "testbestand verwijderd")
        elif is_test and status == "R":
            feit("test_hernoemd", oud, kop + f"hernoemd naar {nieuw}\n{toon(weg, bij)}".strip())
        elif (is_test or SNAPSHOT.search(oud)) and any(t.strip() for _, t in weg):
            feit("test_regels_weg", oud, kop + toon(weg, bij))
        if CONTROLE.search(oud) or CONTROLE.search(nieuw) or status in "DR" and (is_pakketbestand(oud) or SOLUTION.search(oud)):
            wat = {"A": "nieuw bestand\n", "D": "bestand verwijderd\n", "R": f"hernoemd naar {nieuw}\n"}.get(status, "")
            feit("check_gewijzigd", oud, kop + ((wat + toon(weg, bij)).strip() or f"status {status}"))
        elif SOLUTION.search(oud):   # alleen wat eruit gaat: een project toevoegen zet geen test uit
            blijft = {t.strip().rstrip(",") for _, t in bij}
            eruit = [(n, t) for n, t in weg if re.search(r"\w", t) and t.strip().rstrip(",") not in blijft]
            if eruit:
                feit("check_gewijzigd", oud, kop + toon(eruit, bij))
        elif PROJECT.search(nieuw):
            w, t = ([x for x in lijst if PROJECT_CHECK.search(x[1])] for lijst in (weg, bij))
            if w or t:
                feit("check_gewijzigd", oud, kop + toon(w, t))
        elif nieuw.rsplit("/", 1)[-1] == "package.json":
            voor, na = instellingen(blob(wt, a)), instellingen(blob(wt, b))
            if voor is None or na is None:
                feit("check_gewijzigd", oud, kop + "package.json is geen leesbare JSON")
            else:
                for k in sorted(voor.keys() | na.keys()):
                    x, y = voor.get(k), na.get(k)
                    if x != y and not door_basis(k, y):
                        feit("check_gewijzigd", oud, kop + f"{k}: {kort(json.dumps(x, ensure_ascii=False), 1000)} -> {kort(json.dumps(y, ensure_ascii=False), 1000)}")
        if status != "D" and not GEEN_CODE.search(nieuw):
            for soort, patroon in PATRONEN:
                if soort == "skip_of_only" and nieuw.endswith((".css", ".scss")):   # .skip-link
                    continue
                raak = [(n, t) for n, t in bij if patroon.search(t) or soort == "skip_of_only" and TEST.search(nieuw)
                        and (RETURN_OMGEVING.search(t) or (status != "A" or nieuw in van_basis) and RETURN_KAAL.search(t))]
                if raak:
                    feit(soort, nieuw, kop + toon([], raak))
            # Een lege catch kan over meer regels staan: zoek in het hele bestand en houd wat een toegevoegde regel raakt.
            inhoud, nieuwe = blob(wt, b), {n for n, _ in bij}
            raak = []
            for m in LEGE_CATCH.finditer(inhoud):
                n = inhoud.count("\n", 0, m.start()) + 1
                if nieuwe & set(range(n, n + m[0].count("\n") + 1)):
                    raak.append((n, " ".join(m[0].split())))
            if raak:
                feit("lege_catch", nieuw, kop + toon([], raak))

    sinds_basis = wijzigingen(wt, basis)
    splitsing = tekst(git(wt, "merge-base", red, basis).stdout).strip()
    eigen = {p for w in sinds_basis + wijzigingen(wt, splitsing, red) for p in (w[1], w[2])}
    # Wat de basisbranch na de splitsing wijzigde: pad -> (blob op de splitsing, blob op de basis). Leeg zolang er niet gemerged is.
    van_basis = {p: (w[3], w[4]) for w in wijzigingen(wt, splitsing, basis) for p in (w[1], w[2])}

    def basis_delta(pad):
        """(regel -> hoeveel de basisbranch er toevoegde of weghaalde, instellingen op de splitsing, instellingen op de basis)"""
        s, t = van_basis[pad]
        delta = tel(wt, t)
        delta.subtract(tel(wt, s))
        if pad.rsplit("/", 1)[-1] != "package.json":
            return delta, {}, {}
        return delta, instellingen(blob(wt, s)) or {}, instellingen(blob(wt, t)) or {}

    for status, oud, nieuw, a, b, gelijk in wijzigingen(wt, red):
        # Op --red en nu gelijk aan de basisbranch van dat moment: de wijziging komt uit een merge van de basisbranch, niet uit de bouw.
        if oud not in eigen and nieuw not in eigen:
            continue
        weg, bij = regels(wt, a, b)
        door_basis = lambda k, y: False
        pad = next((p for p in (nieuw, oud) if p in van_basis), None)
        if pad and oud not in vast and status != "D" and a != b:   # beide kanten wijzigden dit bestand: houd alleen de eigen regels
            delta, s, t = basis_delta(pad)
            voor, na = tel(wt, a), tel(wt, b)
            weg = houd(weg, lambda t: delta[t] >= 0 or voor[t] - na[t] > -delta[t])
            bij = houd(bij, lambda t: delta[t] <= 0 or na[t] - voor[t] > delta[t])
            if not weg and not bij and status != "R":
                continue
            door_basis = lambda k, y, s=s, t=t: s.get(k) != t.get(k) and y == t.get(k)
        beoordeel(status, oud, nieuw, a, b, gelijk, weg, bij, door_basis)

    # Wat de basisbranch bracht en bij de merge of daarna weer verdween: red..HEAD laat dat niet zien.
    op_splitsing = paden(wt, splitsing) if van_basis else set()
    for status, oud, nieuw, a, b, gelijk in sinds_basis:
        pad = next((p for p in (oud, nieuw) if p in van_basis), None)
        if not pad:
            continue
        weg, bij = regels(wt, a, b)
        if status in "DR" and oud in op_splitsing:   # door de slice zelf verwijderd of hernoemd: hierboven al beoordeeld
            if status == "D":
                continue
            status = "M"
        delta, s, t = basis_delta(pad)
        if status not in "DR":
            voor, na = tel(wt, a), tel(wt, b)
            weg = houd(weg, lambda t: re.search(r"\w", t) and delta[t] > 0 and voor[t] > na[t])
            bij = houd(bij, lambda t: re.search(r"\w", t) and delta[t] < 0 and na[t] > voor[t])
            if not weg and not bij:
                continue
        beoordeel(status, oud, nieuw, a, b, gelijk, weg, bij, lambda k, y, s=s, t=t: s.get(k) == t.get(k),
                  "wijziging van de basisbranch ongedaan gemaakt (- basis, + HEAD)\n")

    for status, oud, nieuw, a, b, _ in sinds_basis:   # ook van voor --red: de installatie vooraf hoort bij de spec te passen
        if status == "D" or not is_pakketbestand(nieuw):
            continue
        voor, na = pakketten(oud, blob(wt, a)) or {}, pakketten(nieuw, blob(wt, b))
        if na is None:
            feit("pakket_onleesbaar", nieuw, "manifest is geen leesbare JSON")
            continue
        for k in sorted(na):
            naam, vermelding, versie = na[k]
            if k not in voor:
                feit("nieuw_pakket", nieuw, f"{vermelding}: {versie}", naam)
            elif versie != voor[k][2] and nieuw.endswith("package.json") and ANDERE_BRON.match(versie):
                feit("nieuw_pakket", nieuw, f"{vermelding}: {versie} (was {voor[k][2]})", naam)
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
