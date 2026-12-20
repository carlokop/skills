#!/usr/bin/env python3
"""itemplan (CONCEPT, niet geinstalleerd). Zie README.md en SPEC.md. Bron: ADR-010, CHG-215 v0.9.

Drie opdrachten: graaf (sjabloon en graaf controleren), vergelijk (concept tegen Jira, lokale kopie),
brief (vingerafdruk controleren en taakbrief maken). Alleen standaardbibliotheek.
Het werkmiddel start geen proces, gebruikt geen netwerk en schrijft nooit in Jira of git.
Uitvoer: JSON op stdout. Exitcode 0 = geldig/gelijk/gemaakt, 1 = inhoudelijk negatief, 2 = invoerfout.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import stat
import sys
import tempfile

WAARSCHUWING_TEKENS = 20000
BLOKKADE_TEKENS = 30000
MAX_ITEM = 128 * 1024
MAX_GROOT = 16 * 1024 * 1024
MAX_ITEMS = 500
MAX_INGANGEN = 50
MAX_INGANG_LENGTE = 512
MAX_INGANGEN_GRAAF = 1000

ITEM_ID = re.compile(r"[A-Z][A-Z0-9]*-[A-Z0-9]+")
JIRA_KEY = re.compile(r"[A-Z][A-Z0-9]+-[0-9]+")
TITEL_ID = re.compile(r"(?P<id>[A-Z][A-Z0-9]*-[A-Z0-9]+) – \S")
HEX64 = re.compile(r"[0-9a-fA-F]{64}")
EPIC_ID = re.compile(r"[A-Z][A-Z0-9]*-EPIC")
VOORGANGER = re.compile(r"voorganger ([A-Z][A-Z0-9]*-[A-Z0-9]+)")
SCENARIO = re.compile(r"UC-[0-9]+ §8 S[0-9]+")
DOD_KOLOMMEN = ["ID", "Bron", "Criterium", "Taken", "niveau", "case-type", "scenario"]
MAX_ACS = 2000
REGEL_ID = re.compile(r" (?P<id>[A-Z][A-Z0-9]*-[A-Z0-9]+) – (?P<reden>\S.*)")
CMD = re.compile(r"[A-Za-z0-9_./:=,@+ -]+")
AC_ID = re.compile(r"AC-[0-9]+")
PAKKET = re.compile(r"@?[^@\s]+@[^@\s]+")
FENCE = re.compile(r"(`{3,}|~{3,})")
TABEL_SCHEIDING = re.compile(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?")
BOLD = re.compile(r"(?<![\w_])__(?=\S)([^_\n]+?)(?<=\S)__(?![\w_])")
ITAL = re.compile(r"(?<![\w*])\*(?![\s*])([^*\n]+?)(?<![\s*])\*(?![\w*])")
YAML_STR = re.compile(r'"(?:[^"\\]|\\.)*"')
YAML_SLEUTEL = re.compile(r"([a-z_]+):(?: (.+))?")
YAML_LIJST_MAP = re.compile(r"  - ([a-z_]+): (.+)")
YAML_LIJST_STR = re.compile(r"  - (.+)")
YAML_MAP_VERVOLG = re.compile(r"    ([a-z_]+): (.+)")

# kopie van agents/devloop/skills/task-brief/SKILL.md, "Allowlist for `skills_required`" (T-49 controleert dit)
SKILLS_ALLOWLIST = (
    "test-driven-development", "verification-before-completion", "ponytail:ponytail", "stack-dotnet", "stack-nextjs",
    "testplan-economy", "debugging-and-error-recovery", "incremental-implementation", "git-workflow-and-versioning",
    "frontend-ui-engineering", "browser-testing-with-devtools", "impeccable", "performance-optimization",
    "security-and-hardening", "api-and-interface-design", "source-driven-development")
HOTSPOTS_INGEBOUWD = ("global.json", "nuget.config", "*.csproj", "Directory.Packages.props", "packages.lock.json",
                      "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "**/Migrations/**",
                      "**/migrations/**")
SECTIES = ("Doel", "Klassen en methoden", "Taakplan", "Buiten scope", "Open vragen", "Extra DoD", "Subtaken",
           "Testplan deel A")
STACKS = {"dotnet", "nextjs", "overig"}
UI_IMPACT = {"none", "minor", "major"}
VARIANTEN = {"neo-licht", "neo", "neo-diep"}
CATEGORIEEN = {"new", "indeterminate", "done"}
OPDRACHTEN = ("graaf", "vergelijk", "brief")
BEKENDE_SLEUTELS = {
    "item", "slice", "werkpakket", "werkpakket_pad", "stack", "ui_impact", "developer_variant", "variant_reden",
    "voorbeeld", "risico_triggers", "skills_required", "verwachte_bestanden", "hotspots", "gebruikt_door", "database",
    "contract", "controlecommando", "pakketten", "paginabrief", "paginatype", "opruimen_vanaf", "markering",
    "model_boven_grens", "lees_eerst", "criteria"}
BRIEF_VELDEN = ("werkpakket", "werkpakket_pad", "stack", "ui_impact", "developer_variant", "variant_reden", "voorbeeld",
                "risico_triggers", "skills_required", "verwachte_bestanden", "hotspots", "gebruikt_door", "database",
                "contract", "controlecommando", "pakketten", "paginabrief", "paginatype", "opruimen_vanaf", "markering",
                "lees_eerst")


class Invoerfout(Exception):
    pass


def bev(soort, taken, veld, detail):
    return {"soort": soort, "taken": list(taken), "veld": veld, "detail": detail}


def kort(x):
    x = str(x)
    return x if len(x) <= 80 else x[:77] + "..."


# ---------------------------------------------------------------- bestanden

def lees(pad, grens=MAX_ITEM):
    """Leest een gewoon bestand (geen symlink, geen FIFO), strikt UTF-8, hoogstens `grens` bytes."""
    try:
        fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    except (OSError, ValueError) as e:
        raise Invoerfout(f"kan {kort(pad)} niet lezen: {getattr(e, 'strerror', None) or e}")
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise Invoerfout(f"{kort(pad)} is geen gewoon bestand")
        data = bytearray()
        while len(data) <= grens:
            blok = os.read(fd, min(65536, grens + 1 - len(data)))
            if not blok:
                break
            data += blok
    except OSError as e:
        raise Invoerfout(f"kan {kort(pad)} niet lezen: {e.strerror}")
    finally:
        os.close(fd)
    if len(data) > grens:
        raise Invoerfout(f"{kort(pad)} is groter dan {grens} bytes")
    try:
        return bytes(data).decode("utf-8")
    except UnicodeDecodeError:
        raise Invoerfout(f"{kort(pad)} is geen geldige UTF-8")


def lees_json(pad):
    try:
        d = json.loads(lees(pad, MAX_GROOT))
        json.dumps(d, ensure_ascii=False).encode("utf-8")
    except (ValueError, RecursionError):
        raise Invoerfout(f"{kort(pad)} is geen geldige JSON")
    return d


def schrijf_nieuw(pad, tekst):
    """Alleen een nieuw bestand; een bestaand bestand of een symlink wordt nooit overschreven."""
    try:
        fd = os.open(pad, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
    except (OSError, ValueError) as e:
        raise Invoerfout(f"kan {kort(pad)} niet aanmaken: {getattr(e, 'strerror', None) or e}")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(tekst)
    except (OSError, UnicodeError) as e:
        raise Invoerfout(f"schrijven naar {kort(pad)} mislukt: {e}")


def schrijf_vervang(pad, tekst):
    """Via een tijdelijk bestand in dezelfde map en os.replace; een symlink als doel wordt geweigerd."""
    if os.path.islink(pad):
        raise Invoerfout(f"{kort(pad)} is een symlink")
    tmp = None
    try:
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(pad) or ".", prefix=".itemplan-")
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(tekst)
        os.chmod(tmp, 0o644)
        os.replace(tmp, pad)
        tmp = None
    except (OSError, ValueError, UnicodeError) as e:
        raise Invoerfout(f"schrijven naar {kort(pad)} mislukt: {e}")
    finally:
        if tmp:
            try:
                os.unlink(tmp)
            except OSError:
                pass


def goedgekeurd_map(epicmap, maak):
    g = os.path.join(epicmap, "goedgekeurd")
    if os.path.islink(g):
        raise Invoerfout("goedgekeurd/ is een symlink")
    if os.path.lexists(g):
        if not os.path.isdir(g):
            raise Invoerfout("goedgekeurd is geen map")
    elif maak:
        try:
            os.mkdir(g)
        except OSError as e:
            raise Invoerfout(f"kan goedgekeurd/ niet maken: {e.strerror}")
    return g


def pad_delen(pad):
    return os.path.abspath(pad).split(os.sep)


def item_pad(pad):
    """.devloop/<epic>/<taak>/item.md -> (epicmap, epic, taak)."""
    d = pad_delen(pad)
    if (len(d) < 5 or d[-1] != "item.md" or d[-4] != ".devloop" or not JIRA_KEY.fullmatch(d[-2])
            or not JIRA_KEY.fullmatch(d[-3])):
        raise Invoerfout("--item moet passen op .devloop/<Jira-key>/<Jira-key>/item.md")
    return os.sep.join(d[:-2]), d[-3], d[-2]


def graaf_pad(pad):
    """.devloop/<epic>/graaf.json -> (epicmap, epic)."""
    d = pad_delen(pad)
    if len(d) < 4 or d[-1] != "graaf.json" or d[-3] != ".devloop" or not JIRA_KEY.fullmatch(d[-2]):
        raise Invoerfout("--export moet passen op .devloop/<Jira-key>/graaf.json")
    return os.sep.join(d[:-1]), d[-2]


# ---------------------------------------------------------------- normalisatie

def regels_van(tekst):
    return tekst.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def omheining(regels):
    """Per regel: 0 buiten een blok, 1 openende omheining, 2 binnen, 3 sluitende omheining."""
    st, hek = [], None
    for r in regels:
        s = r.strip()
        if hek:
            if s and set(s) == {hek[0]} and len(s) >= len(hek):
                st.append(3)
                hek = None
            else:
                st.append(2)
        else:
            m = FENCE.match(s)
            if m:
                hek = m.group(1)
                st.append(1)
            else:
                st.append(0)
    return st


def blokken(regels, st):
    """[(open, sluit of None, infostring)]"""
    uit, i = [], 0
    while i < len(regels):
        if st[i] == 1:
            s = regels[i].strip()
            info = s[FENCE.match(s).end():].strip()
            j = i + 1
            while j < len(regels) and st[j] == 2:
                j += 1
            uit.append((i, j if j < len(regels) else None, info))
            i = j
        i += 1
    return uit


def yaml_blokken(tekst):
    """De ruwe regels van elk yaml-blok, met de omheining."""
    regels = regels_van(tekst)
    return [regels[i:(len(regels) if j is None else j + 1)] for i, j, info in blokken(regels, omheining(regels))
            if info == "yaml"]


def tabel_scheiding(s):
    cellen = []
    for c in s.strip("|").split("|"):
        c = c.strip()
        cellen.append((":" if c.startswith(":") else "") + "---" + (":" if c.endswith(":") else ""))
    return "| " + " | ".join(cellen) + " |"


def nadruk(s):
    delen = re.split(r"(`[^`]*`)", s)
    for i in range(0, len(delen), 2):
        delen[i] = ITAL.sub(r"_\1_", BOLD.sub(r"**\1**", delen[i]))
    return "".join(delen)


def normaliseer(tekst):
    regels = regels_van(tekst)
    uit = []
    for r, t in zip(regels, omheining(regels)):
        if t == 2:
            uit.append(r)
            continue
        s = r.strip()
        if t in (1, 3):
            uit.append(s)
            continue
        if not s:
            continue
        if TABEL_SCHEIDING.fullmatch(s):
            s = tabel_scheiding(s)
        elif s.startswith(("* ", "+ ")):
            s = "- " + s[2:]
        uit.append(nadruk(s))
    return "\n".join(uit) + "\n" if uit else ""


def vingerafdruk(tekst):
    return hashlib.sha256(normaliseer(tekst).encode("utf-8")).hexdigest()


def len16(t):
    return len(t.encode("utf-16-le")) // 2


# ---------------------------------------------------------------- yaml (beperkt)

def yaml_scalar(w):
    if w in ("true", "false"):
        return w == "true"
    if YAML_STR.fullmatch(w):
        try:
            v = json.loads(w)
        except ValueError:
            raise ValueError("ongeldige string")
        if any(ord(c) < 32 or 0x7F <= ord(c) <= 0x9F or 0xD800 <= ord(c) <= 0xDFFF for c in v):
            raise ValueError("stuurteken in string")
        return v
    raise ValueError("alleen \"string\", true, false of [] toegestaan")


def parse_yaml(regels):
    """Geeft (dict, [(veld, detail)]). Bij een fout is het dict onvolledig."""
    d, fouten = {}, []
    lijst_sleutel = lijst = soort = huidig_map = None

    def sluit():
        nonlocal lijst_sleutel, lijst, soort, huidig_map
        if lijst_sleutel is not None and not lijst:
            fouten.append((lijst_sleutel, "lijst zonder items (gebruik [])"))
        lijst_sleutel = lijst = soort = huidig_map = None

    def fout(veld, detail):
        fouten.append((veld, detail))

    for r in regels:
        if r.strip(" ") == "":
            continue
        if "\t" in r:
            fout("yaml", "tab is niet toegestaan")
            continue
        m = YAML_SLEUTEL.fullmatch(r)
        if m:
            sluit()
            k, w = m.group(1), m.group(2)
            if k in d:
                fout(k, "dubbele sleutel")
            if w is None:
                lijst_sleutel, lijst = k, []
                d[k] = lijst
            elif w == "[]":
                d[k] = []
            else:
                try:
                    d[k] = yaml_scalar(w)
                except ValueError as e:
                    fout(k, str(e))
            continue
        m = YAML_LIJST_MAP.fullmatch(r)
        if m and lijst_sleutel is not None:
            if soort == "str":
                fout(lijst_sleutel, "lijst met strings en maps door elkaar")
            soort, huidig_map = "map", {}
            lijst.append(huidig_map)
            sleutel, w = m.group(1), m.group(2)
        else:
            m2 = YAML_MAP_VERVOLG.fullmatch(r)
            if m2 and huidig_map is not None:
                sleutel, w = m2.group(1), m2.group(2)
            else:
                m3 = YAML_LIJST_STR.fullmatch(r)
                if m3 and lijst_sleutel is not None:
                    if soort == "map":
                        fout(lijst_sleutel, "lijst met strings en maps door elkaar")
                    soort, huidig_map = "str", None
                    try:
                        lijst.append(yaml_scalar(m3.group(1)))
                    except ValueError as e:
                        fout(lijst_sleutel, str(e))
                else:
                    fout(lijst_sleutel or "yaml", f"regel niet toegestaan: {kort(r)}")
                continue
        if sleutel in huidig_map:
            fout(lijst_sleutel, f"dubbele sleutel {sleutel}")
        try:
            huidig_map[sleutel] = yaml_scalar(w)
        except ValueError as e:
            fout(lijst_sleutel, f"{sleutel}: {e}")
    sluit()
    return d, fouten


def pad_ok(p):
    return isinstance(p, str) and p != "" and not p.startswith(("/", "~")) and "\\" not in p and ".." not in p.split("/")


def ingang_ok(p):
    return pad_ok(p) and len(p) <= MAX_INGANG_LENGTE


def velden(y, modus, verwacht):
    f = []

    def s(k):
        return isinstance(y.get(k), str) and y[k] != ""

    def verplicht(k):
        if k not in y:
            f.append((k, "ontbreekt"))
            return False
        return True

    def tekst(k):
        if verplicht(k) and not s(k):
            f.append((k, "moet een niet-lege string zijn"))

    def opt_tekst(k):
        if k in y and not s(k):
            f.append((k, "moet een niet-lege string zijn"))

    def kies(k, toegestaan):
        if verplicht(k) and not (isinstance(y[k], str) and y[k] in toegestaan):
            f.append((k, f"moet een van {sorted(toegestaan)} zijn"))

    def lijst(k, ok, leeg_ok=True, uniek=False, nodig=True):
        if k not in y:
            if nodig:
                f.append((k, "ontbreekt"))
            return
        v = y[k]
        if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
            f.append((k, "moet een lijst strings zijn"))
            return
        if not leeg_ok and not v:
            f.append((k, "mag niet leeg zijn"))
        for x in v:
            if not ok(x):
                f.append((k, f"ongeldige waarde: {kort(x)}"))
        if uniek and len(set(v)) != len(v):
            f.append((k, "dubbele waarde"))

    # item
    if verplicht("item"):
        if not (isinstance(y["item"], str) and ITEM_ID.fullmatch(y["item"])):
            f.append(("item", "geen geldig item-ID"))
        elif verwacht is not None and y["item"] != verwacht:
            f.append(("item", f"wijkt af van {verwacht}"))
    lijst("verwachte_bestanden", ingang_ok, leeg_ok=False)
    lijst("hotspots", ingang_ok)
    if modus == "export":
        return f
    for k in y:
        if k not in BEKENDE_SLEUTELS:
            f.append((k, "onbekende sleutel"))
    for k in ("slice", "werkpakket", "variant_reden", "database", "contract"):
        tekst(k)
    if verplicht("werkpakket_pad") and not pad_ok(y["werkpakket_pad"]):
        f.append(("werkpakket_pad", "geen geldig pad"))
    kies("stack", STACKS)
    kies("ui_impact", UI_IMPACT)
    kies("developer_variant", VARIANTEN)
    if y.get("developer_variant") == "neo-licht":
        tekst("voorbeeld")
    else:
        opt_tekst("voorbeeld")
    lijst("risico_triggers", lambda x: x in {"1", "2", "3", "4", "5", "6"}, uniek=True)
    lijst("skills_required", lambda x: x in SKILLS_ALLOWLIST)
    lijst("gebruikt_door", lambda x: ITEM_ID.fullmatch(x) is not None)
    lijst("controlecommando", lambda x: CMD.fullmatch(x) is not None, leeg_ok=False)
    lijst("lees_eerst", pad_ok)
    lijst("pakketten", lambda x: PAKKET.fullmatch(x) is not None, nodig=False)
    pagina = y.get("ui_impact") in ("minor", "major") and "markering" not in y
    for k in ("paginabrief", "paginatype"):
        tekst(k) if pagina else opt_tekst(k)
    opt_tekst("opruimen_vanaf")
    if "markering" in y and y["markering"] != "na akkoord frontend":
        f.append(("markering", "alleen \"na akkoord frontend\" is toegestaan"))
    if "model_boven_grens" in y and not isinstance(y["model_boven_grens"], bool):
        f.append(("model_boven_grens", "moet true of false zijn"))
    if verplicht("criteria"):
        c = y["criteria"]
        if not isinstance(c, list) or not c or not all(isinstance(x, dict) for x in c):
            f.append(("criteria", "moet een niet-lege lijst van maps zijn"))
        else:
            ids = []
            for x in c:
                if set(x) != {"id", "tekst", "afgeleid"}:
                    f.append(("criteria", "elk criterium heeft precies id, tekst en afgeleid"))
                    continue
                if not (isinstance(x["id"], str) and AC_ID.fullmatch(x["id"])):
                    f.append(("criteria", f"ongeldig id: {kort(x['id'])}"))
                elif x["id"] in ids:
                    f.append(("criteria", f"dubbel id: {x['id']}"))
                ids.append(x["id"])
                if not (isinstance(x["tekst"], str) and x["tekst"]):
                    f.append(("criteria", "tekst moet een niet-lege string zijn"))
                if not isinstance(x["afgeleid"], bool):
                    f.append(("criteria", "afgeleid moet true of false zijn"))
    return f


def cellen(s):
    s = s.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") else s
    return [c.strip() for c in s.split("|")]


def tabel_rijen(regels, st, kop):
    """De tabelregels onder `## <kop>` (buiten codeblokken), of None zonder die kop."""
    start = next((i for i, (r, t) in enumerate(zip(regels, st)) if t == 0 and r.rstrip() == f"## {kop}"), None)
    if start is None:
        return None
    rijen = []
    for r, t in zip(regels[start + 1:], st[start + 1:]):
        if t == 0 and r.startswith("## "):
            break
        if t == 0 and r.strip().startswith("|"):
            rijen.append(r)
    return rijen


def case_types_ok(tekst):
    return all(x.strip() in ("happy", "grens", "fout") for x in tekst.split(","))


def testplan(regels, st, y, fout, afh, volledig):
    rijen = tabel_rijen(regels, st, "Testplan deel A")
    if rijen is None:
        return
    if not rijen or cellen(rijen[0]) != ["AC-id", "niveau", "case-type"]:
        fout("Testplan deel A", "de tabel moet beginnen met de kolommen AC-id | niveau | case-type")
        return
    crit = y.get("criteria") if y else None
    ids = ({c["id"] for c in crit if isinstance(c, dict) and isinstance(c.get("id"), str)}
           if isinstance(crit, list) else None)
    gedekt, voorgangers = set(), set()
    for r in rijen[1:]:
        if TABEL_SCHEIDING.fullmatch(r.strip()):
            continue
        c = cellen(r)
        if len(c) != 3:
            fout("Testplan deel A", f"rij heeft geen drie kolommen: {kort(r)}")
            continue
        m = VOORGANGER.fullmatch(c[0])
        if m:  # CHG-216: rij voor een afhankelijkheid
            v = m.group(1)
            if v not in afh:
                fout("Testplan deel A", f"voorgangersrij voor {v}, dat niet in 'Afhankelijk van' staat")
            elif v in voorgangers:
                fout("Testplan deel A", f"twee rijen voor voorganger {v}")
            voorgangers.add(v)
            if c[1] == "n.v.t.":
                if not c[2]:
                    fout("Testplan deel A", f"voorganger {v}: 'n.v.t.' zonder reden in de kolom case-type")
            elif c[1] != "integratie" or not case_types_ok(c[2]):
                fout("Testplan deel A", f"voorganger {v}: niveau integratie met een case-type, of n.v.t. met reden: {kort(r)}")
            continue
        gedekt.add(c[0])
        if ids is not None and c[0] not in ids:
            fout("Testplan deel A", f"rij voor onbekende AC: {kort(c[0])}")
        if c[1] not in ("unit", "integratie", "e2e"):
            fout("Testplan deel A", f"ongeldig niveau: {kort(c[1])}")
        if not case_types_ok(c[2]):
            fout("Testplan deel A", f"ongeldig case-type: {kort(c[2])}")
    for i in sorted(ids or ()):
        if i not in gedekt:
            fout("Testplan deel A", f"criterium zonder rij: {i}")
    if volledig:
        for v in sorted(set(afh) - voorgangers):
            fout("Testplan deel A", f"afhankelijkheid zonder rij: voorganger {v}")


def tekengrens(regels, label):
    """§4.5 -> (fouten, waarschuwingen)."""
    n = len16("\n".join(regels).rstrip("\n"))
    if n > BLOKKADE_TEKENS:
        return [bev("te_groot", [label], None, f"{n} tekens; boven {BLOKKADE_TEKENS}. Splitsen volgens G-02.17")], []
    if n >= WAARSCHUWING_TEKENS:
        return [], [bev("tekengrens", [label], None, f"{n} tekens; waarschuwing vanaf {WAARSCHUWING_TEKENS}")]
    return [], []


def analyseer(tekst, label, modus, verwacht=None):
    """modus: concept (volledig, item = bestandsnaam), brief (volledig) of export (beperkt)."""
    regels = regels_van(tekst)
    st = omheining(regels)
    bl = blokken(regels, st)
    yb = [b for b in bl if b[2] == "yaml"]
    res = {"plan": bool(yb), "te_veel": False, "y": None, "afh": [], "geen": False, "par": [], "fouten": [], "waarsch": [], "blok": None}
    if not yb:
        return res

    def F(veld, detail, soort="item_ongeldig"):
        res["fouten"].append(bev(soort, [label], veld, detail))

    f, w = tekengrens(regels, label)
    res["fouten"] += f
    res["waarsch"] += w
    if len(yb) > 1:
        F("yaml", "meer dan een yaml-blok")
    elif yb[0][1] is None:
        F("yaml", "het yaml-blok is niet gesloten")
    else:
        res["blok"] = yb[0]
        y, perr = parse_yaml(regels[yb[0][0] + 1:yb[0][1]])
        for v, dt in perr:
            F(v, dt)
        if not perr:
            res["y"] = y
            for v, dt in velden(y, modus, verwacht):
                F(v, dt)
                if v in ("verwachte_bestanden", "hotspots"):
                    res["te_veel"] = True  # ongeldige ingang: het item doet niet mee in de overlap
            ingangen = len(bestanden_van(y))
            if ingangen > MAX_INGANGEN:
                res["te_veel"] = True
                F("verwachte_bestanden", f"{ingangen} ingangen in verwachte_bestanden en hotspots; hoogstens {MAX_INGANGEN}",
                  "te_veel_ingangen")
    # Afhankelijk van / Mag parallel met (buiten codeblokken)
    afh_regels = geen = 0
    for r, t in zip(regels, st):
        if t != 0:
            continue
        l = r.lstrip()
        for voor, veld, lst in (("Afhankelijk van:", "Afhankelijk van", "afh"), ("Mag parallel met:", "Mag parallel met", "par")):
            if not l.startswith(voor):
                continue
            rest = l[len(voor):].rstrip()
            if lst == "afh":
                afh_regels += 1
            if lst == "afh" and rest == " geen":
                geen += 1
                continue
            m = REGEL_ID.fullmatch(rest)
            if not m:
                F(veld, f"verwacht '{voor} <item-ID> – <reden>': {kort(r.strip())}")
            else:
                res[lst].append(m.group("id"))
    eigen = verwacht if verwacht is not None else (res["y"] or {}).get("item")
    if afh_regels == 0:
        F("Afhankelijk van", "minstens een regel 'Afhankelijk van:' (of 'Afhankelijk van: geen')")
    if geen and (res["afh"] or geen > 1):
        F("Afhankelijk van", "'geen' mag niet samen met een voorganger of dubbel")
    res["geen"] = geen > 0
    for lst, veld in (("afh", "Afhankelijk van"), ("par", "Mag parallel met")):
        if len(set(res[lst])) != len(res[lst]):
            F(veld, "hetzelfde item-ID staat twee keer")
    if eigen in res["afh"]:
        F("Afhankelijk van", "verwijzing naar het item zelf")
    if modus == "export":
        return res
    # secties
    for kop in SECTIES:
        k = sum(1 for r, t in zip(regels, st) if t == 0 and r.rstrip() == f"## {kop}")
        if k != 1:
            F(kop, "ontbreekt" if k == 0 else f"komt {k} keer voor")
    testplan(regels, st, res["y"], F, res["afh"], modus == "concept")
    return res


def dod(regels, st, id_, bekend, F):
    """§4.6: de sectie 'DoD van de feature' -> featurecriteria [{id, bron, taken}]."""
    n = sum(1 for r, t in zip(regels, st) if t == 0 and r.rstrip() == "## DoD van de feature")
    if n != 1:
        F("DoD van de feature", "ontbreekt" if n == 0 else f"komt {n} keer voor")
        return []
    rijen = tabel_rijen(regels, st, "DoD van de feature")
    if not rijen or cellen(rijen[0]) != DOD_KOLOMMEN:
        F("DoD van de feature", "de tabel moet beginnen met de kolommen " + " | ".join(DOD_KOLOMMEN))
        return []
    fid = re.compile(re.escape(id_[:-len("EPIC")]) + r"F[0-9]+")
    crit, gezien = [], set()
    for r in rijen[1:]:
        if TABEL_SCHEIDING.fullmatch(r.strip()):
            continue
        c = cellen(r)
        if len(c) != len(DOD_KOLOMMEN):
            F("DoD van de feature", f"rij heeft geen {len(DOD_KOLOMMEN)} kolommen: {kort(r)}")
            continue
        cid, bron, krit, taken, niveau, types, scen = c
        if not fid.fullmatch(cid):
            F("DoD van de feature", f"ongeldig ID (verwacht {id_[:-len('EPIC')]}F<n>): {kort(cid)}")
        elif cid in gezien:
            F("DoD van de feature", f"dubbel ID: {cid}")
        gezien.add(cid)
        for veld, w in (("Bron", bron), ("Criterium", krit), ("scenario", scen)):
            if not w:
                F("DoD van de feature", f"{cid}: {veld} is leeg")
        tk = [x.strip() for x in taken.split(",")]
        if not all(ITEM_ID.fullmatch(x) for x in tk):
            F("DoD van de feature", f"{cid}: Taken moet een kommalijst van item-ID's zijn: {kort(taken)}")
        elif bekend is not None and not set(tk) <= bekend:
            F("DoD van de feature", f"{cid}: onbekend item-ID in Taken: {sorted(set(tk) - bekend)}")
        if niveau not in ("unit", "integratie", "e2e"):
            F("DoD van de feature", f"{cid}: ongeldig niveau: {kort(niveau)}")
        if not case_types_ok(types):
            F("DoD van de feature", f"{cid}: ongeldig case-type: {kort(types)}")
        crit.append({"id": cid, "bron": bron, "taken": tk})
    return crit


def analyseer_epic(tekst, label, id_, bekend=None):
    """§4.6. -> {plan, fouten, waarsch, criteria}. `bekend`: de item-ID's die in Taken mogen staan (of None)."""
    regels = regels_van(tekst)
    st = omheining(regels)
    yb = [b for b in blokken(regels, st) if b[2] == "yaml"]
    res = {"plan": bool(yb), "fouten": [], "waarsch": [], "criteria": []}
    if not yb:
        return res

    def F(veld, detail):
        res["fouten"].append(bev("item_ongeldig", [label], veld, detail))

    res["fouten"], res["waarsch"] = tekengrens(regels, label)
    if len(yb) > 1:
        F("yaml", "meer dan een yaml-blok")
    elif yb[0][1] is None:
        F("yaml", "het yaml-blok is niet gesloten")
    else:
        y, perr = parse_yaml(regels[yb[0][0] + 1:yb[0][1]])
        for v, dt in perr:
            F(v, dt)
        if not perr:
            for k in y:
                if k not in ("item", "soort"):
                    F(k, "onbekende sleutel")
            if y.get("item") != id_:
                F("item", f"moet {id_} zijn")
            if y.get("soort") != "epic":
                F("soort", 'moet "epic" zijn')
    res["criteria"] = dod(regels, st, id_, bekend, F)
    return res


# ---------------------------------------------------------------- globs

def seg_past(p, s):
    pi = si = mark = 0
    ster = -1
    while si < len(s):
        if pi < len(p) and p[pi] == "*":
            ster, mark = pi, si
            pi += 1
        elif pi < len(p) and (p[pi] == "?" or p[pi] == s[si]):
            pi += 1
            si += 1
        elif ster != -1:
            pi = ster + 1
            mark += 1
            si = mark
        else:
            return False
    while pi < len(p) and p[pi] == "*":
        pi += 1
    return pi == len(p)


def glob_past(patroon, pad):
    """SPEC par. 7: * en ? binnen een segment, ** als heel segment, geen [...]."""
    p = patroon[2:] if patroon.startswith("./") else patroon
    x = pad[2:] if pad.startswith("./") else pad
    ps, xs = p.split("/"), x.split("/")
    if "/" not in p:
        xs = xs[-1:]
    pi = xi = mark = 0
    ster = -1
    while xi < len(xs):
        if pi < len(ps) and ps[pi] == "**":
            ster, mark = pi, xi
            pi += 1
        elif pi < len(ps) and seg_past(ps[pi], xs[xi]):
            pi += 1
            xi += 1
        elif ster != -1:
            pi = ster + 1
            mark += 1
            xi = mark
        else:
            return False
    while pi < len(ps) and ps[pi] == "**":
        pi += 1
    return pi == len(ps)


# ---------------------------------------------------------------- graaf

def sterke_componenten(succ):
    nodes = sorted(set(succ) | {w for v in succ.values() for w in v}, key=str)
    index, low, op, stack, uit, n = {}, {}, set(), [], [], 0
    for v0 in nodes:
        if v0 in index:
            continue
        index[v0] = low[v0] = n
        n += 1
        stack.append(v0)
        op.add(v0)
        werk = [(v0, iter(sorted(succ.get(v0, ()), key=str)))]
        while werk:
            v, it = werk[-1]
            verder = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = n
                    n += 1
                    stack.append(w)
                    op.add(w)
                    werk.append((w, iter(sorted(succ.get(w, ()), key=str))))
                    verder = True
                    break
                if w in op:
                    low[v] = min(low[v], index[w])
            if verder:
                continue
            werk.pop()
            if werk:
                low[werk[-1][0]] = min(low[werk[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop()
                    op.discard(w)
                    comp.append(w)
                    if w == v:
                        break
                uit.append(comp)
    return uit


def letterlijk_voor(e):
    """Letterlijke segmenten vooraan een ingang; leeg bij een patroon zonder '/' (toetst op bestandsnaam)."""
    e = e[2:] if e.startswith("./") else e
    if "/" not in e:
        return ()
    uit = []
    for seg in e.split("/"):
        if "*" in seg or "?" in seg:
            break
        uit.append(seg)
    return tuple(uit)


def graaf_controles(entries, par, edges, serie):
    """entries: knoop -> bestanden (alleen planitems); par: knoop -> set knopen; edges: {(voor, na)}."""
    fouten = []
    succ = {}
    for a, b in edges:
        if a != b:
            succ.setdefault(a, set()).add(b)
    for comp in sterke_componenten(succ):
        if len(comp) > 1:
            fouten.append(bev("kring", sorted(comp, key=str), None, "kring in de afhankelijkheden: " + " -> ".join(sorted(comp, key=str))))
    cache = {}

    def bereikbaar(a):
        if a not in cache:
            gezien, todo = set(), [a]
            while todo:
                for w in succ.get(todo.pop(), ()):
                    if w not in gezien:
                        gezien.add(w)
                        todo.append(w)
            cache[a] = gezien
        return cache[a]

    def pad(a, b):
        return b in bereikbaar(a) or a in bereikbaar(b)

    knopen = sorted(entries, key=str)
    volgorde = {k: i for i, k in enumerate(knopen)}
    # kandidaten per paar items: alleen ingangen met een verenigbaar letterlijk voorvoegsel worden vergeleken
    index = {}
    for k in knopen:
        for e in set(entries[k]):
            index.setdefault(letterlijk_voor(e), []).append((k, e))
    ov = {}
    for voor, lijst in index.items():
        for n in range(len(voor) + 1):
            for k2, e2 in index.get(voor[:n], ()):
                for k1, e1 in lijst:
                    if k1 == k2:
                        continue
                    sleutel = (k1, k2) if volgorde[k1] < volgorde[k2] else (k2, k1)
                    if sleutel not in ov and (e1 == e2 or glob_past(e1, e2) or glob_past(e2, e1)):
                        ov[sleutel] = (e1, e2) if sleutel[0] == k1 else (e2, e1)
    per_serie = {}
    for k in knopen:
        for g in serie:
            if any(glob_past(g, e) for e in entries[k]):
                per_serie.setdefault(g, []).append(k)
    gedeeld = {}
    for g, ks in per_serie.items():
        for i, x in enumerate(ks):
            for y in ks[i + 1:]:
                gedeeld.setdefault((x, y), set()).add(g)
    for a, b in sorted(set(ov) | set(gedeeld), key=lambda p: (volgorde[p[0]], volgorde[p[1]])):
        if pad(a, b):
            continue
        if (a, b) in ov and b not in par.get(a, ()) and a not in par.get(b, ()):
            fouten.append(bev("gedeeld_bestand", [a, b], "verwachte_bestanden",
                              f"overlap zonder volgorde of 'Mag parallel met': {kort(ov[(a, b)][0])} en {kort(ov[(a, b)][1])}"))
        if (a, b) in gedeeld:
            fouten.append(bev("serie_hotspot", [a, b], "hotspots",
                              f"beide raken serie-bestand {', '.join(sorted(gedeeld[(a, b)]))} zonder volgorde"))
    return fouten


def lees_hotspotlijst(pad):
    if pad is None:
        return HOTSPOTS_INGEBOUWD
    d = lees_json(pad)
    if not isinstance(d, dict):
        raise Invoerfout("--hotspotlijst moet een JSON-object zijn")
    extra = d.get("serie", [])
    if not isinstance(extra, list) or not all(isinstance(x, str) and x for x in extra):
        raise Invoerfout("--hotspotlijst: 'serie' moet een lijst strings zijn")
    return HOTSPOTS_INGEBOUWD + tuple(extra)


def lees_concepten(map_):
    if os.path.islink(map_) or not os.path.isdir(map_):
        raise Invoerfout("--concepten is geen map")
    try:
        namen = sorted(n for n in os.listdir(map_) if n.endswith(".md") and ITEM_ID.fullmatch(n[:-3]))
    except OSError as e:
        raise Invoerfout(f"kan de map niet lezen: {e.strerror}")
    if len(namen) > MAX_ITEMS:
        raise Invoerfout(f"meer dan {MAX_ITEMS} itemconcepten")
    return {n[:-3]: lees(os.path.join(map_, n)) for n in namen}


def splits_concept(tekst):
    r = regels_van(tekst)
    if len(r) < 2 or not r[0].startswith("# ") or r[1] != "":
        return None
    return r[0][2:], "\n".join(r[2:])


def plan_doel(pad, slice_, concepten):
    """O1/H-2: alleen een *.md onder <root>/.worktrees/plan-<slice>/ (echte paden), met <root> de map boven
    .devloop van --concepten; geen symlink."""
    if not pad.endswith(".md") or os.path.islink(pad):
        raise Invoerfout("--schrijf moet een *.md-bestand zijn, geen symlink")
    c = os.path.realpath(concepten)
    if os.path.basename(os.path.dirname(c)) != ".devloop":
        raise Invoerfout("--concepten moet in een map .devloop liggen om --schrijf te gebruiken")
    toegestaan = os.path.join(os.path.dirname(os.path.dirname(c)), ".worktrees", f"plan-{slice_}")
    map_ = os.path.realpath(os.path.dirname(os.path.abspath(pad)))
    if not os.path.isdir(map_) or os.path.commonpath([map_, toegestaan]) != toegestaan:
        raise Invoerfout(f"--schrijf moet onder {toegestaan}/ liggen")
    return os.path.join(map_, os.path.basename(pad))


def graafbestand(slice_, knopen, edges, concepten):
    nid = lambda x: re.sub(r"[^A-Za-z0-9]", "_", x)
    r = [f"# Graaf {slice_}", "", "Gemaakt met `itemplan graaf` uit de itemconcepten. Naslag; de bron is Jira (ADR-010).",
         "", "```mermaid", "flowchart TD"]
    for k in sorted(knopen):
        r.append(f'  {nid(k)}["{k if k in concepten else k + " (andere slice)"}"]')
    r += [f"  {nid(a)} --> {nid(b)}" for a, b in sorted(edges)]
    return "\n".join(r + ["```"]) + "\n"


def uitslag(ok):
    return ("GROEN", 0) if ok else ("ROOD", 1)


def bestanden_van(y):
    if not y:
        return []
    return [x for k in ("verwachte_bestanden", "hotspots") for x in (y.get(k) if isinstance(y.get(k), list) else [])
            if isinstance(x, str)]


def eis_totaal_ingangen(n):
    if n > MAX_INGANGEN_GRAAF:
        raise Invoerfout(f"meer dan {MAX_INGANGEN_GRAAF} ingangen (verwachte_bestanden plus hotspots) in een graaf")


def lees_acs(pad):
    """§6.1 AC-dekking: {"acs": [{"id", "tekst" (optioneel, telt niet mee)}]}."""
    d = lees_json(pad)
    acs = d.get("acs") if isinstance(d, dict) else None
    if not isinstance(acs, list) or len(acs) > MAX_ACS:
        raise Invoerfout(f"--acs: verwacht {{\"acs\": [...]}} met hoogstens {MAX_ACS} AC's")
    ids = set()
    for x in acs:
        if (not isinstance(x, dict) or not isinstance(x.get("id"), str) or not x["id"]
                or not isinstance(x.get("tekst", ""), str) or x["id"] in ids):
            raise Invoerfout("--acs: elke AC heeft een uniek, niet-leeg id (en eventueel een tekst als string)")
        ids.add(x["id"])
    return acs


def ac_dekking(acs, info, crit, epic):
    """Een AC is gedekt als zijn id gelijk is aan het id van een criterium van een planitem of aan de Bron van een featurecriterium."""
    gedekt = {c["id"] for an in info.values() for c in ((an["y"] or {}).get("criteria") or [])
              if isinstance(c, dict) and isinstance(c.get("id"), str)} | {c["bron"] for c in crit}
    fouten = [bev("ac_niet_gedekt", [], "criteria", f"AC {kort(x['id'])} staat bij geen taak en bij geen featurecriterium")
              for x in acs if x["id"] not in gedekt]
    ids = {x["id"] for x in acs}
    fouten += [bev("item_ongeldig", [epic], "DoD van de feature", f"Bron {kort(c['bron'])} van {c['id']} is geen AC uit --acs en geen scenario")
               for c in crit if c["bron"] and c["bron"] not in ids and not SCENARIO.fullmatch(c["bron"])]
    return fouten


def graaf_concepten(a):
    items = lees_concepten(a.concepten)
    epics = {i: items.pop(i) for i in sorted(items) if i.endswith("-EPIC")}
    if not items:
        raise Invoerfout("geen itemconcepten gevonden")
    acs = lees_acs(a.acs) if a.acs else None
    serie = lees_hotspotlijst(a.hotspotlijst)
    fouten, warn, info, slices = [], [], {}, {}
    for id_, tekst in items.items():
        sp = splits_concept(tekst)
        if sp is None:
            fouten.append(bev("item_ongeldig", [id_], "titel", "regel 1 moet '# <titel>' zijn en regel 2 leeg"))
            continue
        m = TITEL_ID.match(sp[0])
        if not m or m.group("id") != id_:
            fouten.append(bev("titel", [id_], "titel", f"de titel moet beginnen met '{id_} – '"))
        an = analyseer(sp[1], id_, "concept", id_)
        if not an["plan"]:
            fouten.append(bev("item_ongeldig", [id_], "yaml", "geen yaml-blok"))
        fouten += an["fouten"]
        warn += an["waarsch"]
        info[id_] = an
        if an["y"] and isinstance(an["y"].get("slice"), str):
            slices[id_] = an["y"]["slice"]
    if len(set(slices.values())) > 1:
        fouten.append(bev("item_ongeldig", sorted(slices), "slice", "alle concepten moeten hetzelfde slice hebben"))
    epic_out, epic_crit = None, []
    for id_, tekst in epics.items():  # §4.6: het epic-item is geen planitem
        sp = splits_concept(tekst)
        if sp is None:
            fouten.append(bev("item_ongeldig", [id_], "titel", "regel 1 moet '# <titel>' zijn en regel 2 leeg"))
            continue
        m = TITEL_ID.match(sp[0])
        if not m or m.group("id") != id_:
            fouten.append(bev("titel", [id_], "titel", f"de titel moet beginnen met '{id_} – '"))
        if len(set(slices.values())) == 1 and id_ != next(iter(slices.values())) + "-EPIC":
            fouten.append(bev("item_ongeldig", [id_], "slice", f"het epic-item moet {next(iter(slices.values()))}-EPIC heten (slice van de items)"))
        an = analyseer_epic(sp[1], id_, id_, set(items))
        if not an["plan"]:
            fouten.append(bev("item_ongeldig", [id_], "yaml", "geen yaml-blok"))
        fouten += an["fouten"]
        warn += an["waarsch"]
        if an["plan"]:
            epic_crit = an["criteria"]
            epic_out = {"item": id_, "criteria": [c["id"] for c in epic_crit]}
    if acs is not None:
        fouten += ac_dekking(acs, info, epic_crit, epic_out["item"] if epic_out else None)
    edges, par, entries = set(), {}, {}
    for id_, an in info.items():
        for p in an["afh"]:
            if EPIC_ID.fullmatch(p):
                fouten.append(bev("item_ongeldig", [id_], "Afhankelijk van", f"het epic-item {p} mag geen voorganger zijn"))
            if p != id_:
                edges.add((p, id_))
                if p not in items:
                    warn.append(bev("extern", [id_], "Afhankelijk van", f"voorganger {p} staat buiten de concepten"))
        if an["plan"]:
            if not an["te_veel"]:
                entries[id_] = bestanden_van(an["y"])
            par[id_] = {p for p in an["par"] if p in items}
    eis_totaal_ingangen(sum(len(bestanden_van(an["y"])) for an in info.values()))
    fouten += graaf_controles(entries, par, edges, serie)
    gov = []
    for id_ in sorted(info):
        y = info[id_]["y"] or {}
        crit = y.get("criteria") if isinstance(y.get("criteria"), list) else []
        afg = [c["id"] for c in crit if isinstance(c, dict) and c.get("afgeleid") is True and isinstance(c.get("id"), str)]
        pk = [p for p in y.get("pakketten", []) if isinstance(p, str)] if isinstance(y.get("pakketten"), list) else []
        if afg or pk or y.get("model_boven_grens") is True:
            gov.append({"item": id_, "afgeleid": afg, "pakketten": pk, "model_boven_grens": y.get("model_boven_grens") is True})
    status = None
    if a.controleer:
        oud = lees(a.controleer, MAX_GROOT)
    if not fouten and (a.schrijf or a.controleer):
        knopen = set(items) | {p for p, _ in edges}
        nieuw = graafbestand(next(iter(set(slices.values())), ""), knopen, edges, items)
        if a.schrijf:
            schrijf_vervang(plan_doel(a.schrijf, next(iter(set(slices.values())), ""), a.concepten), nieuw)
            status = "geschreven"
        elif oud == nieuw:
            status = "gelijk"
        else:
            status = "anders"
            fouten.append(bev("graafbestand_anders", [], None, f"{kort(a.controleer)} is niet byte-gelijk aan het nieuwe graafbestand"))
    ok = not fouten
    u, code = uitslag(ok)
    return {"opdracht": "graaf", "bron": "concepten", "uitkomst": "geldig" if ok else "ongeldig", "uitslag": u,
            "fouten": sorteer(fouten), "waarschuwingen": sorteer(warn), "tussen_slices": [], "wacht_op": {},
            "gov18": gov, "graafbestand": status, "taken_met_plan": sum(1 for an in info.values() if an["plan"]),
            "epic_item": epic_out}, code


def sorteer(lst):
    return sorted(lst, key=lambda f: (f["soort"], [str(t) for t in f["taken"]], str(f["veld"]), f["detail"]))


def valideer_graaf(d, epic):
    def eis(ok, wat):
        if not ok:
            raise Invoerfout(f"graaf.json: {wat}")

    eis(isinstance(d, dict), "geen object")
    eis(d.get("epic") == epic, "veld epic ontbreekt of wijkt af van de mapnaam")
    eis(isinstance(d.get("taken"), list), "taken ontbreekt of is geen lijst")
    eis(isinstance(d.get("buiten_epic"), list), "buiten_epic ontbreekt of is geen lijst")
    eis(len(d["taken"]) + len(d["buiten_epic"]) <= MAX_ITEMS, f"meer dan {MAX_ITEMS} taken")
    gezien = set()
    for t in d["taken"] + d["buiten_epic"]:
        eis(isinstance(t, dict), "elke taak moet een object zijn")
        for k in ("key", "titel"):
            eis(isinstance(t.get(k), str), f"{k} ontbreekt of is geen string")
        eis(t.get("statuscategorie") in CATEGORIEEN, "statuscategorie ontbreekt of is ongeldig")
        eis(t["key"] not in gezien, f"dubbele key {kort(t['key'])}")
        gezien.add(t["key"])
    for t in d["taken"]:
        eis(isinstance(t.get("beschrijving"), str), "beschrijving ontbreekt of is geen string")
        g = t.get("geblokkeerd_door")
        eis(isinstance(g, list) and all(isinstance(x, str) for x in g), "geblokkeerd_door ontbreekt of is geen lijst strings")
    for t in d["buiten_epic"]:
        eis("epic" in t and (t["epic"] is None or isinstance(t["epic"], str)), "epic ontbreekt of is ongeldig")
    return d["taken"], {t["key"]: t for t in d["buiten_epic"]}


def epic_item_uit(d, epic):
    """§3.2: het optionele veld epic_item van graaf.json."""
    e = d.get("epic_item")
    if e is None:
        return None
    if not (isinstance(e, dict) and e.get("key") == epic and isinstance(e.get("titel"), str)
            and isinstance(e.get("beschrijving"), str)):
        raise Invoerfout("graaf.json: epic_item moet {key (gelijk aan epic), titel, beschrijving} zijn")
    return e


def graaf_export(a):
    epicmap, epic = graaf_pad(a.export)
    d = lees_json(a.export)
    taken, buiten = valideer_graaf(d, epic)
    ei = epic_item_uit(d, epic)
    serie = lees_hotspotlijst(a.hotspotlijst)
    alle = {t["key"]: t for t in taken}
    alle.update(buiten)
    item_van = {}
    for t in taken + list(buiten.values()):
        m = TITEL_ID.match(t["titel"])
        item_van[t["key"]] = m.group("id") if m else None
    sleutel_van = {}
    for t in list(buiten.values()) + taken:
        if item_van[t["key"]]:
            sleutel_van[item_van[t["key"]]] = t["key"]
    fouten, warn, edges, entries, par, totaal = [], [], set(), {}, {}, 0
    met_plan = 0   # CHG-218: PRC-30 X12 telt taken met plan
    dubbel = {}
    for t in taken:
        if item_van[t["key"]]:
            dubbel.setdefault(item_van[t["key"]], []).append(t["key"])
    for id_, keys in sorted(dubbel.items()):
        if len(keys) > 1:
            fouten.append(bev("titel", sorted(keys), "titel", f"item-ID {id_} staat in meer dan een titel"))
    for t in taken:
        key = t["key"]
        an = analyseer(t["beschrijving"], key, "export")
        links = [k for k in t["geblokkeerd_door"]]
        for k in links:
            if k not in alle:
                fouten.append(bev("voorganger_onbekend", [key], "geblokkeerd_door", f"koppeling naar onbekende key {kort(k)}"))
                continue
            edges.add((k, key))
            if k in buiten and buiten[k]["epic"] is None and buiten[k]["statuscategorie"] != "done":
                fouten.append(bev("voorganger_onbekend", [key], "geblokkeerd_door",
                                  f"{k} staat buiten elk epic en is niet afgerond"))
        if not an["plan"]:
            continue
        met_plan += 1
        fouten += an["fouten"]
        warn += an["waarsch"]
        id_ = item_van[key]
        if not id_:
            fouten.append(bev("titel", [key], "titel", "de titel van een planitem begint niet met '<item-ID> – '"))
        elif an["y"] and isinstance(an["y"].get("item"), str) and an["y"]["item"] != id_:
            fouten.append(bev("titel", [key], "titel", f"item-ID in de titel ({id_}) wijkt af van item ({kort(an['y']['item'])})"))
        tekst = set()
        for p in an["afh"]:
            if p not in sleutel_van:
                fouten.append(bev("voorganger_onbekend", [key], "Afhankelijk van", f"item-ID {p} staat in geen enkele titel"))
            elif p != id_:
                tekst.add(sleutel_van[p])
        edges |= {(k, key) for k in tekst}
        koppel = {k for k in links if k in alle}
        # ADR-010 besluit 5: een extra koppeling naar een taak zonder item-ID (hersteltaak) is geen bevinding
        extra = {k for k in koppel - tekst if item_van[k]}
        if tekst - koppel or extra:
            fouten.append(bev("tekst_koppeling", [key], "Afhankelijk van",
                              f"in de tekst maar niet gekoppeld: {sorted(tekst - koppel)}; gekoppeld maar niet in de tekst: {sorted(extra)}"))
        if not an["te_veel"]:
            entries[key] = bestanden_van(an["y"])
        totaal += len(bestanden_van(an["y"]))
        par[key] = {sleutel_van[p] for p in an["par"] if p in sleutel_van}
    eis_totaal_ingangen(totaal)
    epic_out = None
    if ei and item_id_uit(ei["beschrijving"])[0] != "geen_plan":  # zonder yaml-blok: epic van vóór CHG-216
        m = TITEL_ID.match(ei["titel"])
        if not m or not EPIC_ID.fullmatch(m.group("id")):
            fouten.append(bev("titel", [epic], "titel", "de titel van het epic-item moet beginnen met '<slice>-EPIC – '"))
        else:
            an = analyseer_epic(ei["beschrijving"], epic, m.group("id"), {item_van[t["key"]] for t in taken if item_van[t["key"]]})
            fouten += an["fouten"]
            warn += an["waarsch"]
            epic_out = {"item": m.group("id"), "criteria": [c["id"] for c in an["criteria"]]}
    fouten += graaf_controles(entries, par, edges, serie)
    tussen = sorted(({"taak": s, "voorganger": v, "epic": buiten[v]["epic"]} for v, s in edges if v in buiten and s in alle and s not in buiten),
                    key=lambda x: (x["taak"], x["voorganger"]))
    wacht, taak_keys = {}, {t["key"] for t in taken}
    for v, s in sorted(edges):
        if s in taak_keys and alle[v]["statuscategorie"] != "done":
            wacht.setdefault(s, []).append(v)
    ok = not fouten
    u, code = uitslag(ok)
    return {"opdracht": "graaf", "bron": "export", "uitkomst": "geldig" if ok else "ongeldig", "uitslag": u,
            "fouten": sorteer(fouten), "waarschuwingen": sorteer(warn), "tussen_slices": tussen, "wacht_op": wacht,
            "gov18": [], "graafbestand": None, "taken_met_plan": met_plan, "epic_item": epic_out}, code


def cmd_graaf(a):
    if bool(a.concepten) == bool(a.export):
        raise Invoerfout("geef precies een van --concepten en --export")
    if a.schrijf and a.controleer:
        raise Invoerfout("--schrijf en --controleer sluiten elkaar uit")
    if (a.schrijf or a.controleer or a.acs) and a.export:
        raise Invoerfout("--schrijf, --controleer en --acs horen bij --concepten")
    return graaf_concepten(a) if a.concepten else graaf_export(a)


# ---------------------------------------------------------------- vergelijk

def item_id_uit(tekst):
    """('geen_plan'|'item_ongeldig'|'ok', item-ID of None)"""
    regels = regels_van(tekst)
    yb = [b for b in blokken(regels, omheining(regels)) if b[2] == "yaml"]
    if not yb:
        return "geen_plan", None
    if len(yb) > 1 or yb[0][1] is None:
        return "item_ongeldig", None
    y, perr = parse_yaml(regels[yb[0][0] + 1:yb[0][1]])
    if perr or not isinstance(y.get("item"), str) or not ITEM_ID.fullmatch(y["item"]):
        return "item_ongeldig", None
    return "ok", y["item"]


def vergelijk_a(a):
    epicmap, epic = graaf_pad(a.export)
    d = lees_json(a.export)
    taken, _ = valideer_graaf(d, epic)
    ei = epic_item_uit(d, epic)
    concepten = lees_concepten(a.concepten)
    gmap = goedgekeurd_map(epicmap, False) if a.goedkeuren else None
    gekozen = None
    if a.items is not None:
        gekozen = a.items.split(",")
        if not all(ITEM_ID.fullmatch(x) for x in gekozen):
            raise Invoerfout("--items bevat een ongeldig item-ID")
    fouten, taak_van = [], {}
    for t in taken:
        m = TITEL_ID.match(t["titel"])
        if m:
            taak_van.setdefault(m.group("id"), []).append(t)
    if ei and TITEL_ID.match(ei["titel"]):  # het epic-item volgt de regels van een item
        taak_van.setdefault(TITEL_ID.match(ei["titel"]).group("id"), []).append(ei)
    for id_, ts in sorted(taak_van.items()):
        if len(ts) > 1:
            fouten.append(bev("titel", sorted(t["key"] for t in ts), "titel", f"item-ID {id_} staat in meer dan een titel"))
    taak_van = {i: ts[0] for i, ts in taak_van.items()}
    gemeenschappelijk = sorted(set(concepten) & set(taak_van))
    if gekozen is not None and not set(gekozen) <= set(gemeenschappelijk):
        raise Invoerfout("--items noemt een item dat niet in concept en Jira staat")
    res_items, norm_jira = [], {}
    for id_ in gemeenschappelijk:
        sp = splits_concept(concepten[id_])
        if sp is None:
            raise Invoerfout(f"concept {id_} heeft geen titelregel")
        t = taak_van[id_]
        nc, nj = normaliseer(sp[1]), normaliseer(t["beschrijving"])
        titel_gelijk = sp[0].strip() == t["titel"].strip()
        yaml_gelijk = yaml_blokken(sp[1]) == yaml_blokken(t["beschrijving"])
        norm_jira[id_] = nj
        res_items.append({"item": id_, "key": t["key"], "titel_gelijk": titel_gelijk, "yaml_gelijk": yaml_gelijk,
                          "gelijk": nc == nj and titel_gelijk and yaml_gelijk,
                          "verschil": list(difflib.unified_diff(nc.splitlines(), nj.splitlines(), "concept", "jira", lineterm="", n=1)),
                          "vingerafdruk": hashlib.sha256(nj.encode("utf-8")).hexdigest(), "opgeslagen": False})
    niet_in_concept = sorted(set(taak_van) - set(concepten))
    ontbreekt = sorted(set(concepten) - set(taak_van))
    alles = all(i["gelijk"] for i in res_items) and not niet_in_concept and not ontbreekt and not fouten
    if a.goedkeuren:
        doel = gekozen if gekozen is not None else gemeenschappelijk
        voorwaarde = alles
        if voorwaarde:
            for id_ in gemeenschappelijk:
                kopie = os.path.join(gmap, id_ + ".md")
                if id_ not in doel and os.path.lexists(kopie):
                    oud = lees(kopie)
                    if oud != norm_jira[id_]:
                        verschil = "\n".join(difflib.unified_diff(oud.splitlines(), norm_jira[id_].splitlines(), "goedgekeurd", "jira", lineterm="", n=1))
                        fouten.append(bev("goedgekeurd_anders", [id_], None, "de lokale kopie wijkt af van Jira; verschil:\n" + verschil))
            for id_ in doel:
                status, jira_id = item_id_uit(taak_van[id_]["beschrijving"])
                if status == "item_ongeldig" or (status == "ok" and jira_id != id_):
                    fouten.append(bev("item_ongeldig", [id_], "item", "het item-ID in het yaml-blok ontbreekt of wijkt af van de titel"))
            for id_ in doel:
                if os.path.islink(os.path.join(gmap, id_ + ".md")):
                    raise Invoerfout(f"goedgekeurd/{id_}.md is een symlink")
            if not fouten:
                goedgekeurd_map(epicmap, True)
                for i in res_items:
                    if i["item"] in doel:
                        schrijf_vervang(os.path.join(gmap, i["item"] + ".md"), norm_jira[i["item"]])
                        i["opgeslagen"] = True
    ok = alles and not fouten
    u, code = uitslag(ok)
    return {"opdracht": "vergelijk", "uitkomst": "gelijk" if ok else "afwijking", "uitslag": u, "items": res_items,
            "niet_in_concept": niet_in_concept, "ontbreekt_in_jira": ontbreekt, "fouten": sorteer(fouten)}, code


def vergelijk_b(a):
    epicmap, epic, taak = item_pad(a.accepteer)
    tekst = lees(a.accepteer)
    h = vingerafdruk(tekst)
    status, id_ = item_id_uit(tekst)

    def klaar(uitkomst, item, ok):
        u, code = uitslag(ok)
        return {"opdracht": "vergelijk", "uitkomst": uitkomst, "uitslag": u, "item": item, "vingerafdruk": h}, code

    if status != "ok":
        return klaar(status, None, False)
    if h != a.vingerafdruk.lower():
        return klaar("afwijking", id_, False)
    goedgekeurd_map(epicmap, False)
    schrijf_vervang(os.path.join(goedgekeurd_map(epicmap, True), id_ + ".md"), normaliseer(tekst))
    return klaar("opgeslagen", id_, True)


def epic_kopie(gdir):
    try:
        return any(n.endswith(".md") and EPIC_ID.fullmatch(n[:-3]) for n in os.listdir(gdir))
    except OSError:
        return False


def vergelijk_c(a):
    """PRC-34 X8: is de DoD van de feature (de beschrijving van het epic) geldig en goedgekeurd?"""
    epicmap, epic, taak = item_pad(a.controleer)
    if epic != taak:
        raise Invoerfout("--controleer moet passen op .devloop/<epic>/<epic>/item.md")
    tekst = lees(a.controleer)
    gdir = goedgekeurd_map(epicmap, False)
    c = a.commentaar.lower()
    status, id_ = item_id_uit(tekst)
    out = {"opdracht": "vergelijk", "item": None, "vingerafdruk": None, "fouten": []}

    def klaar(uitkomst, ok, **extra):
        out.update(uitkomst=uitkomst, uitslag="GROEN" if ok else "ROOD", **extra)
        return out, 0 if ok else 1

    if status == "geen_plan":  # ASM-272: een epic van vóór CHG-216 heeft geen vingerafdruk-commentaar en geen kopie
        oud = c == "geen" and not epic_kopie(gdir)
        return klaar("oud_epic" if oud else "afwijking", oud)
    if status == "item_ongeldig" or not EPIC_ID.fullmatch(id_):
        out["fouten"] = [bev("item_ongeldig", [taak], "item", "het item-ID ontbreekt of is niet <slice>-EPIC")]
        return klaar("item_ongeldig", False)
    h = vingerafdruk(tekst)
    out.update(item=id_, vingerafdruk=h)
    lokaal = os.path.join(gdir, id_ + ".md")
    kopie = lees(lokaal) if os.path.lexists(lokaal) else None
    l = hashlib.sha256(kopie.encode("utf-8")).hexdigest() if kopie is not None else None
    if c == "geen":
        return klaar("vingerafdruk_ontbreekt", False)
    if l is None:
        return klaar("lokaal_ontbreekt", False)
    if c != l:
        return klaar("commentaar_wijkt_af", False)
    if h != l:
        verschil = list(difflib.unified_diff(kopie.splitlines(), normaliseer(tekst).splitlines(), "goedgekeurd", "jira", lineterm="", n=1))
        return klaar("vingerafdruk_klopt_niet", False, verschil=verschil, vingerafdruk_huidig=h)
    out["fouten"] = analyseer_epic(tekst, taak, id_)["fouten"]
    return klaar("item_ongeldig", False) if out["fouten"] else klaar("gelijk", True)


def cmd_vergelijk(a):
    if a.controleer:
        if a.concepten or a.export or a.goedkeuren or a.items is not None or a.accepteer or a.vingerafdruk is not None:
            raise Invoerfout("vorm (A), (B) en (C) van vergelijk door elkaar")
        if not a.commentaar or not (HEX64.fullmatch(a.commentaar) or a.commentaar == "geen"):
            raise Invoerfout("--commentaar moet 64 hex-tekens zijn, of 'geen'")
        return vergelijk_c(a)
    if a.commentaar is not None:
        raise Invoerfout("--commentaar hoort bij --controleer")
    if a.accepteer:
        if a.concepten or a.export or a.goedkeuren or a.items is not None:
            raise Invoerfout("vorm (A) en (B) van vergelijk door elkaar")
        if not a.vingerafdruk or not HEX64.fullmatch(a.vingerafdruk):
            raise Invoerfout("--vingerafdruk moet 64 hex-tekens zijn")
        return vergelijk_b(a)
    if a.vingerafdruk is not None:
        raise Invoerfout("--vingerafdruk hoort bij --accepteer")
    if not (a.concepten and a.export):
        raise Invoerfout("geef --concepten en --export, of --accepteer")
    if a.items is not None and not a.goedkeuren:
        raise Invoerfout("--items hoort bij --goedkeuren")
    return vergelijk_a(a)


# ---------------------------------------------------------------- brief

def js(x):
    return json.dumps(x, ensure_ascii=False)


def kopblok(y, taak, epic, ronde, h):
    r = ["---", f"task_id: {js(taak)}", f"item: {js(y['item'])}", f"feature: {js(epic)}", f"ronde: {ronde}"]
    for k in BRIEF_VELDEN:
        if k not in y:
            continue
        if isinstance(y[k], list):
            r += [f"{k}: []"] if not y[k] else [f"{k}:"] + [f"  - {js(x)}" for x in y[k]]
        else:
            r.append(f"{k}: {js(y[k])}")
    r += [f"goedkeuring_gebruiker: {js('GOV-18 of tekst geaccepteerd; vingerafdruk ' + h)}", f"vingerafdruk: {js(h)}", "---"]
    return "\n".join(r) + "\n"


def beschrijving_voor(tekst, voor):
    regels = regels_van(tekst)
    st = omheining(regels)
    i, j, _ = next(b for b in blokken(regels, st) if b[2] == "yaml")
    weg = set(range(i, j + 1))
    if j + 1 < len(regels) and regels[j + 1] == "":
        weg.add(j + 1)
    if voor == "bouwer":
        k = next((n for n, (r, t) in enumerate(zip(regels, st)) if t == 0 and r.rstrip() == "## Testplan deel A"), None)
        while k is not None and k < len(regels):
            weg.add(k)
            k += 1
            if k < len(regels) and st[k] == 0 and regels[k].startswith("## "):
                break
    rest = [r for n, r in enumerate(regels) if n not in weg]
    while rest and rest[0].strip() == "":
        rest.pop(0)
    while rest and rest[-1].strip() == "":
        rest.pop()
    return "\n".join(rest)


def cmd_brief(a):
    if not HEX64.fullmatch(a.commentaar) and a.commentaar != "geen":
        raise Invoerfout("--commentaar moet 64 hex-tekens zijn, of 'geen'")
    if a.ronde < 1:
        raise Invoerfout("--ronde moet minstens 1 zijn")
    if (a.variant is None) != (a.variant_reden is None):
        raise Invoerfout("--variant en --variant-reden komen samen")
    if a.variant is not None and (a.variant not in VARIANTEN or not a.variant_reden.strip()
                                  or any(ord(c) < 32 or ord(c) == 127 for c in a.variant_reden)):
        raise Invoerfout("--variant moet neo-licht, neo of neo-diep zijn en --variant-reden een regel tekst")
    if (a.ronde >= 2) != (a.bevindingen is not None):
        raise Invoerfout("--bevindingen is verplicht vanaf ronde 2 en verboden bij ronde 1")
    epicmap, epic, taak = item_pad(a.item)
    if os.path.lexists(a.uit):
        raise Invoerfout("--uit bestaat al")
    tekst = lees(a.item)
    carry = lees(a.carry_over).rstrip("\n") if a.carry_over else "geen"
    bevindingen = lees(a.bevindingen).rstrip("\n") if a.bevindingen else None
    c = a.commentaar.lower()
    gdir = goedgekeurd_map(epicmap, False)
    out = {"opdracht": "brief", "taak": taak, "item": None, "vingerafdruk": None, "uit": None, "fouten": []}

    def negatief(uitkomst, **extra):
        out.update(uitkomst=uitkomst, uitslag="ROOD", **extra)
        return out, 1

    status, id_ = item_id_uit(tekst)
    if status == "geen_plan":
        m = TITEL_ID.match(a.titel)
        kopie = m is not None and os.path.lexists(os.path.join(gdir, m.group("id") + ".md"))
        return negatief("afwijking" if (c != "geen" or kopie) else "geen_plan")
    if status == "item_ongeldig":
        an = analyseer(tekst, taak, "brief")
        out["fouten"] = an["fouten"] or [bev("item_ongeldig", [taak], "item", "item-ID ontbreekt of is ongeldig")]
        return negatief("item_ongeldig")
    m = TITEL_ID.match(a.titel)
    if not m or m.group("id") != id_:
        out["fouten"] = [bev("item_ongeldig", [taak], "titel", f"het item-ID in --titel moet gelijk zijn aan item ({id_})")]
        return negatief("item_ongeldig")
    h = vingerafdruk(tekst)
    out.update(item=id_, vingerafdruk=h)
    lokaal = os.path.join(gdir, id_ + ".md")
    l = hashlib.sha256(lees(lokaal).encode("utf-8")).hexdigest() if os.path.lexists(lokaal) else None
    if c == "geen":
        return negatief("vingerafdruk_ontbreekt")
    if l is None:
        return negatief("lokaal_ontbreekt")
    if c != l:
        return negatief("commentaar_wijkt_af")
    if h != l:
        verschil = list(difflib.unified_diff(lees(lokaal).splitlines(), normaliseer(tekst).splitlines(), "goedgekeurd", "jira", lineterm="", n=1))
        return negatief("vingerafdruk_klopt_niet", verschil=verschil, vingerafdruk_huidig=h)
    an = analyseer(tekst, taak, "brief")
    if an["fouten"]:
        out["fouten"] = an["fouten"]
        return negatief("item_ongeldig")
    y = dict(an["y"])
    if a.variant is not None:
        y["developer_variant"], y["variant_reden"] = a.variant, a.variant_reden
    criteria = "".join(f"- {c_['id']}{' (afgeleid)' if c_['afgeleid'] else ''}: {c_['tekst']}\n" for c_ in y["criteria"])
    tekst_uit = (kopblok(y, taak, epic, a.ronde, h) + "\n## Criteria\n" + criteria + "\n" + beschrijving_voor(tekst, a.voor)
                 + "\n\n## Carry-over\n\n" + carry + "\n\n")
    if bevindingen is not None:
        tekst_uit += "## Bevindingen vorige ronde\n\n" + bevindingen + "\n\n"
    schrijf_nieuw(a.uit, tekst_uit + "## Ontdekt werk\n")
    out.update(uitkomst="gemaakt", uitslag="GROEN", uit=a.uit)
    return out, 0


# ---------------------------------------------------------------- aanroep

class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Invoerfout(message)


def bouw():
    p = Parser(prog="itemplan", allow_abbrev=False, add_help=False)
    sp = p.add_subparsers(dest="opdracht")
    g = sp.add_parser("graaf", allow_abbrev=False, add_help=False)
    g.add_argument("--concepten")
    g.add_argument("--export")
    g.add_argument("--hotspotlijst")
    g.add_argument("--schrijf")
    g.add_argument("--controleer")
    g.add_argument("--acs")
    v = sp.add_parser("vergelijk", allow_abbrev=False, add_help=False)
    v.add_argument("--concepten")
    v.add_argument("--export")
    v.add_argument("--goedkeuren", action="store_true")
    v.add_argument("--items")
    v.add_argument("--accepteer")
    v.add_argument("--vingerafdruk")
    v.add_argument("--controleer")
    v.add_argument("--commentaar")
    b = sp.add_parser("brief", allow_abbrev=False, add_help=False)
    b.add_argument("--item", required=True)
    b.add_argument("--titel", required=True)
    b.add_argument("--commentaar", required=True)
    b.add_argument("--ronde", type=int, required=True)
    b.add_argument("--voor", choices=("bouwer", "trace"), required=True)
    b.add_argument("--uit", required=True)
    b.add_argument("--variant")
    b.add_argument("--variant-reden")
    b.add_argument("--carry-over")
    b.add_argument("--bevindingen")
    return p


def run(argv):
    naam = argv[0] if argv and argv[0] in OPDRACHTEN else None
    try:
        a = bouw().parse_args(argv)
        if a.opdracht is None:
            raise Invoerfout("geef een opdracht: graaf, vergelijk of brief")
        return {"graaf": cmd_graaf, "vergelijk": cmd_vergelijk, "brief": cmd_brief}[a.opdracht](a)
    except Invoerfout as e:
        return {"opdracht": naam, "uitkomst": "invoerfout", "uitslag": "FOUT", "reden": str(e)}, 2
    except Exception as e:  # vangnet: altijd JSON, alleen het type van de fout
        return {"opdracht": naam, "uitkomst": "invoerfout", "uitslag": "FOUT", "reden": type(e).__name__}, 2


def main(argv=None):
    res, code = run(sys.argv[1:] if argv is None else argv)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(code)


if __name__ == "__main__":
    main()
