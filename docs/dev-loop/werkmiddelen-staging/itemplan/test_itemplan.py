"""Tests voor itemplan (SPEC.md par. 9, T-01..T-52). Geen proces, geen netwerk.
Draaien: python3 -I test_itemplan.py"""
import difflib
import hashlib
import importlib.util
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HIER, "fixtures")
SCRIPT = os.path.join(HIER, "itemplan.py")
GATE = os.path.join(HIER, "..", "gate-runner", "gate-runner.py")
IP = None
_ORIGINEEL = {}


def lees_fix(naam):
    with open(os.path.join(FIX, naam), encoding="utf-8", newline="") as f:
        return f.read()


SJ = lees_fix("sjabloon-S03-004.md")
ITEM237 = lees_fix("proef237-item.md")
TERUG1 = lees_fix("proef237-terug1.md")


def verboden(*a, **k):
    raise AssertionError("T-51: er is een proces gestart")


def setUpModule():
    """T-51: alle manieren om een proces te starten falen in elke test."""
    global IP
    namen = [(subprocess, n) for n in ("Popen", "run", "call", "check_call", "check_output")]
    namen += [(os, n) for n in ("system", "popen", "execl", "execle", "execlp", "execlpe",
                                "execv", "execve", "execvp", "execvpe", "posix_spawn", "posix_spawnp")]
    for mod, n in namen:
        if hasattr(mod, n):
            _ORIGINEEL[(mod, n)] = getattr(mod, n)
            setattr(mod, n, verboden)
    spec = importlib.util.spec_from_file_location("itemplan", SCRIPT)
    IP = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(IP)


def tearDownModule():
    for (mod, n), w in _ORIGINEEL.items():
        setattr(mod, n, w)


def len16(t):
    return len(t.encode("utf-16-le")) // 2


def sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def maak_item(id_, afh=("geen",), par=(), bestanden=("src/a.cs",), hotspots=(), slice_="S1",
              extra="", afgeleid=False):
    r = []
    for a in afh:
        r += ["Afhankelijk van: geen" if a == "geen" else f"Afhankelijk van: {a} – reden", ""]
    for p in par:
        r += [f"Mag parallel met: {p} – reden", ""]
    r += ["```yaml", f'item: "{id_}"', f'slice: "{slice_}"', 'werkpakket: "WP-1"', 'werkpakket_pad: "docs/p.md#wp-1"',
          'stack: "dotnet"', 'ui_impact: "none"', 'developer_variant: "neo"', 'variant_reden: "gewoon"',
          "risico_triggers: []", "skills_required:", '  - "test-driven-development"', "verwachte_bestanden:"]
    r += [f'  - "{b}"' for b in bestanden]
    r += ["hotspots: []" if not hotspots else "hotspots:"] + [f'  - "{h}"' for h in hotspots]
    r += ["gebruikt_door: []", 'database: "geen"', 'contract: "geen"', "controlecommando:", '  - "dotnet test"',
          "lees_eerst: []", "criteria:", '  - id: "AC-1"', '    tekst: "Werkt"',
          f"    afgeleid: {'true' if afgeleid else 'false'}"]
    if extra:
        r += [extra]
    r += ["```", "", "## Doel", "Doel.", "", "## Klassen en methoden", "Geen.", "", "## Taakplan", "1. Test.", "",
          "## Buiten scope", "Niets.", "", "## Open vragen", "", "## Extra DoD", "Geen.", "", "## Subtaken", "geen", "",
          "## Testplan deel A", "| AC-id | niveau | case-type |", "| --- | --- | --- |", "| AC-1 | unit | happy |"]
    r += [f"| voorganger {a} | integratie | happy |" for a in afh if a != "geen"]  # CHG-216: een rij per afhankelijkheid
    return "\n".join(r + [""])


def export_item(id_, afh=("geen",), bestanden=("src/a.cs",), hotspots=()):
    r = []
    for a in afh:
        r += ["Afhankelijk van: geen" if a == "geen" else f"Afhankelijk van: {a} – reden", ""]
    r += ["```yaml", f'item: "{id_}"', "verwachte_bestanden:"] + [f'  - "{b}"' for b in bestanden]
    r += ["hotspots: []" if not hotspots else "hotspots:"] + [f'  - "{h}"' for h in hotspots] + ["```", ""]
    return "\n".join(r)


def taak(key, titel, besch="gewone taak", geb=(), cat="new"):
    return {"key": key, "titel": titel, "statuscategorie": cat, "beschrijving": besch, "geblokkeerd_door": list(geb)}


def buiten(key, titel, epic, cat="done"):
    return {"key": key, "titel": titel, "epic": epic, "statuscategorie": cat}


def wijzig(tekst, oud, nieuw):
    assert oud in tekst, oud
    return tekst.replace(oud, nieuw, 1)


class Basis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def pad(self, *d):
        return os.path.join(self.tmp, *d)

    def schrijf(self, rel, tekst):
        p = self.pad(rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(tekst)
        return p

    def run_(self, *argv):
        return IP.run([str(a) for a in argv])

    def concepten(self, items, map_="plan-S1", basis=".concepten"):
        for id_, besch in items.items():
            self.schrijf(f"{basis}/{map_}/{id_}.md", f"# {id_} – naam\n\n{besch}")
        return self.pad(basis, map_)

    def graaf(self, items, *extra):
        self.teller = getattr(self, "teller", 0) + 1
        return self.run_("graaf", "--concepten", self.concepten(items, f"plan-G{self.teller}"), *extra)

    def exportbestand(self, taken, buiten_epic=(), epic="PROJ-1", extra=None):
        d = {"epic": epic, "taken": list(taken), "buiten_epic": list(buiten_epic)}
        d.update(extra or {})
        return self.schrijf(f".devloop/{epic}/graaf.json", json.dumps(d))

    def graaf_export(self, taken, buiten_epic=()):
        return self.run_("graaf", "--export", self.exportbestand(taken, buiten_epic))

    def momentopname(self):
        return sorted(os.path.join(d, n) for d, ds, fs in os.walk(self.tmp) for n in ds + fs)

    def heeft(self, res, lijst, soort, veld=None):
        return any(f["soort"] == soort and (veld is None or f["veld"] == veld) for f in res[lijst])

    def soorten(self, res, lijst="fouten"):
        return {f["soort"] for f in res[lijst]}


class Normalisatie(Basis):
    def test_T01_vingerafdruk_proef(self):
        self.assertEqual(IP.vingerafdruk(TERUG1), "9f910b9fd337fd666828ed791044ac234c2fbc772e69a8fad1459c5ce4f71a2f")

    def test_T02_stabiel_en_cosmetisch(self):
        h = IP.vingerafdruk(TERUG1)
        self.assertEqual(IP.vingerafdruk(TERUG1), h)
        self.assertEqual(IP.vingerafdruk(TERUG1 + "\n"), h)
        self.assertEqual(IP.vingerafdruk(TERUG1.replace("\n", "\r\n")), h)
        r, bin_ = [], False
        for regel in TERUG1.split("\n"):
            if regel.strip().startswith("```"):
                bin_ = not bin_
                r.append(regel)
            else:
                r.append(regel if bin_ else regel + "  ")
        self.assertEqual(IP.vingerafdruk("\n".join(r)), h)
        yaml_spatie = wijzig(TERUG1, 'item: "S3-T2"', 'item: "S3-T2" ')
        self.assertNotEqual(IP.vingerafdruk(yaml_spatie), h)

    def test_T03_een_regel_verschilt(self):
        d = list(difflib.unified_diff(IP.normaliseer(ITEM237).splitlines(), IP.normaliseer(TERUG1).splitlines(), lineterm=""))
        wijz = [x for x in d if x[:1] in "+-" and not x.startswith(("+++", "---"))]
        self.assertEqual(len(wijz), 2)
        self.assertIn("2*3*4", wijz[0])
        self.assertIn("2_3_4", wijz[1])

    def test_T04_yaml_byte_gelijk(self):
        a, b = IP.yaml_blokken(ITEM237), IP.yaml_blokken(TERUG1)
        self.assertTrue(a)
        self.assertEqual(a, b)

    def test_T05_extra_spatie_in_yaml(self):
        concept = f"# S3-T2 – Factuur\n\n{ITEM237}"
        jira = wijzig(ITEM237, 'item: "S3-T2"', 'item: "S3-T2" ')
        self.schrijf(".concepten/p/S3-T2.md", concept)
        exp = self.exportbestand([taak("PROJ-12", "S3-T2 – Factuur", jira)])
        res, _ = self.run_("vergelijk", "--concepten", self.pad(".concepten", "p"), "--export", exp)
        it = res["items"][0]
        self.assertFalse(it["yaml_gelijk"])
        self.assertNotEqual(it["vingerafdruk"], IP.vingerafdruk(ITEM237))

    def test_T06_nadruk(self):
        n = IP.normaliseer
        self.assertEqual(n("a*b*c"), "a*b*c\n")
        self.assertEqual(n("*x*"), "_x_\n")
        self.assertEqual(n("**x**"), "**x**\n")
        self.assertEqual(n("__x__"), "**x**\n")
        self.assertEqual(n("__a_b__"), "__a_b__\n")
        self.assertEqual(n("`*x*`"), "`*x*`\n")

    def test_T07_tabellen_en_lijsten(self):
        n = IP.normaliseer
        self.assertEqual(n("|:---|---:|"), "| :--- | ---: |\n")
        self.assertEqual(n("+ a"), "- a\n")
        self.assertEqual(n("* a"), "- a\n")
        self.assertEqual(n("***"), "***\n")

    def test_T08_entiteiten_niet_gelijk(self):
        self.assertNotEqual(IP.vingerafdruk("a &amp; b"), IP.vingerafdruk("a & b"))

    def test_T09_commentaar_beinvloedt_vingerafdruk_niet(self):
        self.schrijf(".concepten/p/S3-T2.md", f"# S3-T2 – F\n\n{TERUG1}")
        uitkomsten = []
        for extra in (None, {"commentaren": ["Reviewuitkomst: ok"]}):
            t = taak("PROJ-12", "S3-T2 – F", TERUG1)
            if extra:
                t.update(extra)
            exp = self.exportbestand([t])
            res, _ = self.run_("vergelijk", "--concepten", self.pad(".concepten", "p"), "--export", exp)
            uitkomsten.append(res["items"][0]["vingerafdruk"])
        self.assertEqual(uitkomsten[0], uitkomsten[1])
        argv, h = BriefHulp.opzet(self, SJ)
        res, _ = self.run_(*argv)
        res2, _ = self.run_(*BriefHulp.opzet(self, SJ, commentaar="0" * 64, uit="x2.md")[0])
        self.assertEqual(res["vingerafdruk"], h)
        self.assertEqual(res2["vingerafdruk"], h)
        self.assertEqual(res2["uitkomst"], "commentaar_wijkt_af")

    def test_T10_lineair(self):
        t = ("*a __b " * 9400)[:65536]
        start = time.time()
        IP.normaliseer(t)
        IP.normaliseer("|" + "-" * 65000 + "x")
        IP.normaliseer("_" * 60000 + " " + "*" * 5000)
        self.assertLess(time.time() - start, 1.0)


class Sjabloon(Basis):
    def test_T11_sjabloon_geldig_met_extern(self):
        res, code = self.graaf({"S03-004": SJ, "S03-001": maak_item("S03-001", bestanden=("src/Pdf/G.cs",), slice_="S03")})
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("geldig", "GROEN", 0))
        self.assertEqual(res["fouten"], [])
        extern = [w for w in res["waarschuwingen"] if w["soort"] == "extern"]
        self.assertEqual(len(extern), 1)
        self.assertIn("S02-004", extern[0]["detail"])
        self.assertFalse(any("S03-003" in w["detail"] for w in res["waarschuwingen"]))

    def fouten_van(self, desc, id_="S03-004"):
        res, _ = self.graaf({id_: desc})
        return res

    def test_T12_secties(self):
        self.assertEqual(self.fouten_van(SJ)["fouten"], [])
        for kop in ["Doel", "Klassen en methoden", "Taakplan", "Buiten scope", "Open vragen", "Extra DoD", "Subtaken",
                    "Testplan deel A"]:
            with self.subTest(kop=kop, soort="ontbreekt"):
                res = self.fouten_van(wijzig(SJ, f"## {kop}\n", ""))
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", kop), res["fouten"])
            with self.subTest(kop=kop, soort="dubbel"):
                res = self.fouten_van(SJ.rstrip("\n") + f"\n\n## {kop}\n")
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", kop), res["fouten"])

    def test_T13_yaml_vorm(self):
        gevallen = {
            "enkele aanhalingstekens": wijzig(SJ, 'stack: "dotnet"', "stack: 'dotnet'"),
            "getal": wijzig(SJ, 'slice: "S03"', "slice: 3"),
            "commentaar": wijzig(SJ, 'slice: "S03"', '# x\nslice: "S03"'),
            "flowlijst": wijzig(SJ, 'risico_triggers:\n  - "2"', 'risico_triggers: ["a"]'),
            "tab": wijzig(SJ, 'stack: "dotnet"', 'stack:\t"dotnet"'),
            "dubbele sleutel": wijzig(SJ, 'stack: "dotnet"', 'stack: "dotnet"\nstack: "overig"'),
            "onbekende sleutel": wijzig(SJ, 'stack: "dotnet"', 'stack: "dotnet"\nonzin: "x"'),
            "twee blokken": SJ + '\n```yaml\nitem: "S03-004"\n```\n',
            "stuurteken": wijzig(SJ, 'slice: "S03"', 'slice: "a\\nb"'),
        }
        for naam, desc in gevallen.items():
            with self.subTest(naam):
                res = self.fouten_van(desc)
                self.assertTrue(any(f["soort"] == "item_ongeldig" and f["veld"] for f in res["fouten"]), res["fouten"])

    def test_T14_velden(self):
        gevallen = [
            ("voorbeeld", wijzig(SJ, 'developer_variant: "neo"', 'developer_variant: "neo-licht"')),
            ("paginabrief", wijzig(SJ, 'ui_impact: "none"', 'ui_impact: "minor"')),
            ("risico_triggers", wijzig(SJ, 'risico_triggers:\n  - "2"', 'risico_triggers:\n  - "7"')),
            ("risico_triggers", wijzig(SJ, 'risico_triggers:\n  - "2"', 'risico_triggers:\n  - "2"\n  - "2"')),
            ("skills_required", wijzig(SJ, '  - "stack-dotnet"', '  - "code-simplification"')),
            ("controlecommando", wijzig(SJ, '  - "dotnet test"', '  - "dotnet test; rm x"')),
            ("controlecommando", wijzig(SJ, '  - "dotnet test"', '  - "echo $(x)"')),
            ("verwachte_bestanden", wijzig(SJ, '  - "src/Facturen/FactuurVerzender.cs"', '  - "../x.cs"')),
            ("verwachte_bestanden", wijzig(SJ, 'verwachte_bestanden:\n  - "src/Facturen/FactuurVerzender.cs"\n  - "db/migrations/20261220_factuur_mail.sql"', "verwachte_bestanden: []")),
            ("werkpakket_pad", wijzig(SJ, '"docs/architecture/implementation-plans/slice-03.md#wp-32"', '"/etc/x"')),
            ("werkpakket_pad", wijzig(SJ, '"docs/architecture/implementation-plans/slice-03.md#wp-32"', '"a\\\\b"')),
            ("slice", wijzig(SJ, 'slice: "S03"', 'slice: ""')),
            ("stack", wijzig(SJ, 'stack: "dotnet"', 'stack: "java"')),
            ("ui_impact", wijzig(SJ, 'ui_impact: "none"', 'ui_impact: "groot"')),
            ("developer_variant", wijzig(SJ, 'developer_variant: "neo"', 'developer_variant: "neo-x"')),
            ("variant_reden", wijzig(SJ, 'variant_reden: "gewone servicelogica"', 'variant_reden: ""')),
            ("database", wijzig(SJ, 'database: "plan §5, tabel factuur_verzending (nieuw)"\n', "")),
            ("contract", wijzig(SJ, 'contract: "contract.yaml#/paths/~1api~1facturen~1{id}~1verstuur"', 'contract: ""')),
            ("hotspots", wijzig(SJ, "hotspots:\n  - \"db/migrations/2026*_factuur_mail.sql\"\n", "")),
            ("gebruikt_door", wijzig(SJ, '  - "S03-006"', '  - "s03 006"')),
            ("lees_eerst", wijzig(SJ, '  - "docs/architecture/model/klassediagram.md#facturen"', '  - "../x"')),
            ("pakketten", wijzig(SJ, 'database:', 'pakketten:\n  - "zonderversie"\ndatabase:')),
            ("markering", wijzig(SJ, 'database:', 'markering: "iets"\ndatabase:')),
            ("model_boven_grens", wijzig(SJ, 'database:', 'model_boven_grens: "ja"\ndatabase:')),
            ("criteria", wijzig(SJ, 'id: "AC-2"', 'id: "AC-1"')),
            ("criteria", wijzig(SJ, 'id: "AC-2"', 'id: "AC2"')),
            ("criteria", wijzig(SJ, "afgeleid: true", 'afgeleid: "true"')),
            ("criteria", wijzig(SJ, 'tekst: "Bij een ongeldig', 'tekst: ""\n    xx: "x"\n    tekst2: "Bij een ongeldig')),
        ]
        for veld, desc in gevallen:
            with self.subTest(veld=veld, desc=desc[:0]):
                res = self.fouten_van(desc)
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", veld), (veld, res["fouten"]))

    def test_T14_geldige_varianten(self):
        goed = [
            wijzig(SJ, 'ui_impact: "none"', 'ui_impact: "minor"\nmarkering: "na akkoord frontend"'),
            wijzig(SJ, 'ui_impact: "none"', 'ui_impact: "major"\npaginabrief: "p1"\npaginatype: "lijst"'),
            wijzig(SJ, 'developer_variant: "neo"', 'developer_variant: "neo-licht"\nvoorbeeld: "src/x.cs"'),
            wijzig(SJ, 'database:', 'pakketten:\n  - "@scope/pkg@1.2.3"\n  - "Foo@2"\nmodel_boven_grens: true\nopruimen_vanaf: "S04"\ndatabase:'),
            wijzig(SJ, 'risico_triggers:\n  - "2"', "risico_triggers: []"),
        ]
        for i, desc in enumerate(goed):
            with self.subTest(i=i):
                self.assertEqual(self.fouten_van(desc)["fouten"], [])

    def test_T15_testplan(self):
        gevallen = [
            wijzig(SJ, "| AC-2 | integratie | fout, grens |", ""),
            SJ.rstrip("\n") + "\n| AC-9 | unit | happy |\n",
            wijzig(SJ, "| AC-1 | unit | happy |", "| AC-1 | systeem | happy |"),
            wijzig(SJ, "| AC-1 | unit | happy |", "| AC-1 | unit | rand |"),
        ]
        for i, desc in enumerate(gevallen):
            with self.subTest(i=i):
                res = self.fouten_van(desc)
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Testplan deel A"), res["fouten"])

    def test_T16_tekengrens(self):
        basis = SJ.rstrip("\n")
        n0 = len16(basis) + 1

        def desc(doel, staart="\n", emoji=0):
            k = doel - n0 - 2 * emoji
            return basis + "\n" + "😀" * emoji + "x" * k + staart

        def uitkomst(d):
            res, _ = self.graaf({"S03-004": d})
            return res

        res = uitkomst(desc(IP.WAARSCHUWING_TEKENS - 1))
        self.assertEqual(self.soorten(res, "waarschuwingen") - {"extern"}, set())
        self.assertNotIn("te_groot", self.soorten(res))
        res = uitkomst(desc(IP.WAARSCHUWING_TEKENS))
        self.assertIn("tekengrens", self.soorten(res, "waarschuwingen"))
        res = uitkomst(desc(IP.BLOKKADE_TEKENS))
        self.assertIn("tekengrens", self.soorten(res, "waarschuwingen"))
        self.assertNotIn("te_groot", self.soorten(res))
        res = uitkomst(desc(IP.BLOKKADE_TEKENS, staart="\n\n\n"))
        self.assertNotIn("te_groot", self.soorten(res))
        res = uitkomst(desc(IP.BLOKKADE_TEKENS + 1))
        self.assertTrue(self.heeft(res, "fouten", "te_groot"))
        d = desc(IP.BLOKKADE_TEKENS + 1, emoji=100)
        self.assertLess(len(d), len16(d))
        self.assertTrue(self.heeft(uitkomst(d), "fouten", "te_groot"))
        d = desc(IP.BLOKKADE_TEKENS, emoji=100)
        self.assertNotIn("te_groot", self.soorten(uitkomst(d)))
        self.assertEqual(len16(d.rstrip("\n")), IP.BLOKKADE_TEKENS)

    def test_T17_afhankelijk_van(self):
        regel = "Afhankelijk van: S03-001 – de PDF-generator moet bestaan voordat de mail hem kan meesturen.\n"
        sj_zonder = SJ.split("\n", 4)[4]  # zonder de eerste twee Afhankelijk-regels en lege regels
        gevallen = {
            "geen regel": sj_zonder,
            "geen samen met id": "Afhankelijk van: geen\n\n" + SJ,
            "lege reden": "Afhankelijk van: S03-001 – \n\n" + sj_zonder,
            "zichzelf": "Afhankelijk van: S03-004 – ik zelf\n\n" + sj_zonder,
            "twee ids": "Afhankelijk van: S03-001 en S03-002 – reden\n\n" + sj_zonder,
            "streepje": "Afhankelijk van: S03-001 - reden\n\n" + sj_zonder,
            "dubbel": "Afhankelijk van: S03-001 – a\n\nAfhankelijk van: S03-001 – b\n\n" + sj_zonder,
        }
        self.assertTrue(SJ.startswith(regel))
        for naam, desc in gevallen.items():
            with self.subTest(naam):
                res = self.fouten_van(desc)
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Afhankelijk van"), res["fouten"])

    def test_T18_item_id_en_paden(self):
        d = self.concepten({"S1-1": maak_item("S1-1")})
        for naam in ("x.md", "S1_1.md", "S1-1.md.bak", "S1-1.txt"):
            with open(os.path.join(d, naam), "w") as f:
                f.write("rommel zonder titel")
        res, code = self.run_("graaf", "--concepten", d)
        self.assertEqual((res["uitkomst"], code), ("geldig", 0))
        # item "../S1-1": concept, schrijf
        slecht = wijzig(maak_item("S1-1"), 'item: "S1-1"', 'item: "../S1-1"')
        d2 = self.concepten({"S1-1": slecht}, "plan-S2")
        uit = self.pad(".worktrees", "plan-S1", "graaf-uit.md")
        res, code = self.run_("graaf", "--concepten", d2, "--schrijf", uit)
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "item"))
        self.assertEqual(code, 1)
        self.assertFalse(os.path.exists(uit))
        # vergelijk --goedkeuren
        exp = self.exportbestand([taak("PROJ-12", "S1-1 – naam", slecht)])
        voor = self.momentopname()
        res, code = self.run_("vergelijk", "--concepten", d2, "--export", exp, "--goedkeuren")
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig"), res)
        self.assertEqual(code, 1)
        self.assertEqual(self.momentopname(), voor)
        # vergelijk --accepteer en brief
        item = self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", slecht)
        h = IP.vingerafdruk(slecht)
        voor = self.momentopname()
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", h)
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
        self.assertEqual(self.momentopname(), voor)
        res, code = self.run_("brief", "--item", item, "--titel", "S03-004 – x", "--commentaar", h, "--ronde", 1, "--voor", "bouwer",
                              "--uit", self.pad("brief.md"))
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
        self.assertEqual(self.momentopname(), voor)


class Graaf(Basis):
    def cyclus_concepten(self):
        return {"S1-1": maak_item("S1-1", afh=("S1-3",), bestanden=("a",)),
                "S1-2": maak_item("S1-2", afh=("S1-1",), bestanden=("b",)),
                "S1-3": maak_item("S1-3", afh=("S1-2",), bestanden=("c",))}

    def test_T19_kring(self):
        res, code = self.graaf(self.cyclus_concepten())
        kringen = [f for f in res["fouten"] if f["soort"] == "kring"]
        self.assertEqual([sorted(k["taken"]) for k in kringen], [["S1-1", "S1-2", "S1-3"]])
        self.assertEqual((res["uitslag"], code), ("ROOD", 1))
        taken = [taak("PROJ-11", "S1-1 – a", export_item("S1-1", afh=("S1-3",)), geb=["PROJ-13"]),
                 taak("PROJ-12", "S1-2 – b", export_item("S1-2", afh=("S1-1",), bestanden=("b",)), geb=["PROJ-11"]),
                 taak("PROJ-13", "S1-3 – c", export_item("S1-3", afh=("S1-2",), bestanden=("c",)), geb=["PROJ-12"])]
        res, _ = self.graaf_export(taken)
        kringen = [f for f in res["fouten"] if f["soort"] == "kring"]
        self.assertEqual([sorted(k["taken"]) for k in kringen], [["PROJ-11", "PROJ-12", "PROJ-13"]])

    def test_taken_met_plan_telt_alleen_items_met_plan(self):
        res, _ = self.graaf(self.cyclus_concepten())
        self.assertEqual(res["taken_met_plan"], 3)
        res, _ = self.graaf_export(self.plan2((), [], extra_taken=(taak("PROJ-13", "X – zonder plan"),)))
        self.assertEqual(res["taken_met_plan"], 2)

    def test_T20_export_voorgangers(self):
        res, _ = self.graaf_export([taak("PROJ-12", "X – t", geb=["PROJ-99"])])
        self.assertTrue(self.heeft(res, "fouten", "voorganger_onbekend"))
        res, code = self.graaf_export([taak("PROJ-12", "X – t", geb=["PROJ-5"])],
                                      [buiten("PROJ-5", "S02-003 – pdf", "PROJ-0")])
        self.assertEqual((res["uitkomst"], code), ("geldig", 0))
        self.assertEqual(res["tussen_slices"], [{"taak": "PROJ-12", "voorganger": "PROJ-5", "epic": "PROJ-0"}])
        res, _ = self.graaf_export([taak("PROJ-12", "X – t", geb=["PROJ-5"])],
                                   [buiten("PROJ-5", "S02-003 – pdf", None, cat="new")])
        self.assertTrue(self.heeft(res, "fouten", "voorganger_onbekend"))
        res, code = self.graaf_export([taak("PROJ-12", "X – t", geb=["PROJ-5"])],
                                      [buiten("PROJ-5", "S02-003 – pdf", None, cat="done")])
        self.assertEqual((res["uitkomst"], code), ("geldig", 0))

    def plan2(self, afh_b, geb_b, extra_taken=()):
        return [taak("PROJ-11", "S03-001 – a", export_item("S03-001", bestanden=("a",))),
                taak("PROJ-12", "S03-002 – b", export_item("S03-002", afh=afh_b, bestanden=("b",)), geb=geb_b),
                *extra_taken]

    def test_T21_tekst_koppeling(self):
        res, _ = self.graaf_export(self.plan2(("S03-001",), ["PROJ-11"]))
        self.assertEqual(res["fouten"], [])
        res, _ = self.graaf_export(self.plan2(("S03-001",), []))
        self.assertTrue(self.heeft(res, "fouten", "tekst_koppeling"))
        res, _ = self.graaf_export(self.plan2(("geen",), ["PROJ-11"]))
        self.assertTrue(self.heeft(res, "fouten", "tekst_koppeling"))
        taken = self.plan2(("S03-001",), [])
        taken[0]["geblokkeerd_door"] = ["PROJ-12"]
        res, _ = self.graaf_export(taken)
        tk = [f for f in res["fouten"] if f["soort"] == "tekst_koppeling"]
        self.assertEqual({t for f in tk for t in f["taken"]}, {"PROJ-11", "PROJ-12"})

    def test_T22_niet_dubbel(self):
        res, _ = self.graaf_export(self.plan2(("S09-009",), []))
        self.assertEqual(self.soorten(res), {"voorganger_onbekend"})
        res, _ = self.graaf_export(self.plan2(("geen",), ["PROJ-99"]))
        self.assertEqual(self.soorten(res), {"voorganger_onbekend"})
        taken = [taak("PROJ-12", "S03-002 – b", export_item("S03-002", afh=("S02-003",)), geb=["PROJ-5"])]
        res, _ = self.graaf_export(taken, [buiten("PROJ-5", "S02-003 – pdf", "PROJ-0")])
        self.assertEqual(res["fouten"], [])
        self.assertEqual(len(res["tussen_slices"]), 1)

    def test_T23_taak_zonder_plan(self):
        taken = self.plan2(("geen",), [], [taak("PROJ-13", "Fix voor S03-001", "geen plan", geb=["PROJ-11"])])
        res, code = self.graaf_export(taken)
        self.assertEqual((res["fouten"], code), ([], 0))
        taken[0]["geblokkeerd_door"] = ["PROJ-13"]
        res, _ = self.graaf_export(taken)
        self.assertTrue(self.heeft(res, "fouten", "kring"))

    def test_T24_gedeeld_bestand(self):
        a = {"S1-1": maak_item("S1-1", bestanden=("src/F/A.cs",)), "S1-2": maak_item("S1-2", bestanden=("src/F/A.cs",))}
        res, code = self.graaf(a)
        self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand"))
        self.assertEqual(code, 1)
        a["S1-2"] = maak_item("S1-2", bestanden=("src/F/A.cs",), hotspots=("zzz/*.x",))
        a["S1-1"] = maak_item("S1-1", bestanden=("src/F/*.cs",))
        res, _ = self.graaf(a)
        self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand"))
        derde = {"S1-1": maak_item("S1-1", bestanden=("a.cs",)),
                 "S1-2": maak_item("S1-2", afh=("S1-1",), bestanden=("b.cs",)),
                 "S1-3": maak_item("S1-3", afh=("S1-2",), bestanden=("a.cs",))}
        res, _ = self.graaf(derde)
        self.assertEqual(res["fouten"], [])
        parallel = {"S1-1": maak_item("S1-1", bestanden=("a.cs",)),
                    "S1-2": maak_item("S1-2", par=("S1-1",), bestanden=("a.cs",))}
        res, _ = self.graaf(parallel)
        self.assertEqual(res["fouten"], [])

    def test_T25_serie_hotspot(self):
        a = {"S1-1": maak_item("S1-1", par=("S1-2",), bestanden=("db/migrations/a.sql",)),
             "S1-2": maak_item("S1-2", par=("S1-1",), bestanden=("db/migrations/b.sql",))}
        res, _ = self.graaf(a)
        self.assertEqual(self.soorten(res), {"serie_hotspot"})
        b = {"S1-1": a["S1-1"], "S1-2": maak_item("S1-2", afh=("S1-1",), bestanden=("db/migrations/b.sql",))}
        res, _ = self.graaf(b)
        self.assertEqual(res["fouten"], [])
        c = {"S1-1": maak_item("S1-1", par=("S1-2",), bestanden=("api/contract.yaml",)),
             "S1-2": maak_item("S1-2", par=("S1-1",), bestanden=("api/contract.yaml",))}
        res, _ = self.graaf(c)
        self.assertEqual(res["fouten"], [])
        lijst = self.schrijf("hot.json", json.dumps({"serie": ["api/contract.yaml"]}))
        res, _ = self.graaf(c, "--hotspotlijst", lijst)
        self.assertEqual(self.soorten(res), {"serie_hotspot"})
        leeg = self.schrijf("leeg.json", "{}")
        res, code = self.graaf(c, "--hotspotlijst", leeg)
        self.assertEqual((res["fouten"], code), ([], 0))

    def test_T26_globs(self):
        g = IP.glob_past
        self.assertTrue(g("src/**/*.cs", "src/a.cs"))
        self.assertTrue(g("src/**/*.cs", "src/a/b/c.cs"))
        self.assertFalse(g("src/**/*.cs", "srcx/a.cs"))
        self.assertTrue(g("*.csproj", "a/b/X.csproj"))
        self.assertTrue(g("**/migrations/**", "db/migrations/2026*_x.sql"))
        self.assertTrue(g("**/migrations/**", "db/migrations/2026*_x.sql".replace("*", "")))
        self.assertTrue(g("./src/?.cs", "src/a.cs"))
        self.assertFalse(g("src/*.cs", "src/a/b.cs"))
        self.assertFalse(g("**/Migrations/**", "db/migrations/x.sql"))
        self.assertTrue(g("src/[a].cs", "src/[a].cs"))
        self.assertFalse(g("src/[a].cs", "src/a.cs"))
        t = time.time()
        self.assertFalse(g("*" * 40 + "b", "a" * 5000))
        self.assertLess(time.time() - t, 1.0)

    def test_T27_extern_is_waarschuwing(self):
        res, code = self.graaf({"S1-1": maak_item("S1-1", afh=("S0-9",))})
        self.assertEqual((res["fouten"], code), ([], 0))
        self.assertEqual([w["soort"] for w in res["waarschuwingen"]], ["extern"])

    def test_T28_wacht_op_en_gov18(self):
        taken = [taak("PROJ-11", "S1-1 – a", geb=["PROJ-12", "PROJ-14"]), taak("PROJ-12", "S1-2 – b"),
                 taak("PROJ-13", "S1-3 – c", geb=["PROJ-12", "PROJ-5"]), taak("PROJ-14", "S1-4 – d", cat="done")]
        res, _ = self.graaf_export(taken, [buiten("PROJ-5", "S0-1 – e", "PROJ-0", "done")])
        self.assertEqual(res["wacht_op"], {"PROJ-11": ["PROJ-12"], "PROJ-13": ["PROJ-12"]})
        extra = 'pakketten:\n  - "Foo@1.0"\nmodel_boven_grens: true'
        res, _ = self.graaf({"S1-1": maak_item("S1-1", extra=extra, afgeleid=True),
                             "S1-2": maak_item("S1-2", bestanden=("z",))})
        self.assertEqual(res["gov18"], [{"item": "S1-1", "afgeleid": ["AC-1"], "pakketten": ["Foo@1.0"],
                                         "model_boven_grens": True}])

    def verwacht_graafbestand(self):
        return ("# Graaf S03\n\nGemaakt met `itemplan graaf` uit de itemconcepten. Naslag; de bron is Jira (ADR-010).\n\n"
                "```mermaid\nflowchart TD\n  S02_004[\"S02-004 (andere slice)\"]\n  S03_001[\"S03-001\"]\n"
                "  S03_004[\"S03-004\"]\n  S02_004 --> S03_004\n  S03_001 --> S03_004\n```\n")

    def test_T29_graafbestand(self):
        items = {"S03-004": SJ, "S03-001": maak_item("S03-001", bestanden=("src/Pdf/G.cs",), slice_="S03")}
        d = self.concepten(items, "plan-S03", ".devloop")
        os.makedirs(self.pad(".worktrees", "plan-S03"))
        uit = self.pad(".worktrees", "plan-S03", "graaf-S03.md")
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", uit)
        self.assertEqual((res["graafbestand"], code), ("geschreven", 0))
        with open(uit, encoding="utf-8", newline="") as f:
            self.assertEqual(f.read(), self.verwacht_graafbestand())
        res, code = self.run_("graaf", "--concepten", d, "--controleer", uit)
        self.assertEqual((res["graafbestand"], code), ("gelijk", 0))
        # andere volgorde van bestanden: zelfde uitkomst
        d2 = self.concepten(dict(reversed(list(items.items()))), "plan-S9")
        res, _ = self.run_("graaf", "--concepten", d2, "--controleer", uit)
        self.assertEqual(res["graafbestand"], "gelijk")
        with open(uit, "a") as f:
            f.write("x")
        res, code = self.run_("graaf", "--concepten", d, "--controleer", uit)
        self.assertEqual((res["graafbestand"], code), ("anders", 1))
        self.assertTrue(self.heeft(res, "fouten", "graafbestand_anders"))
        # ongeldig: niets schrijven
        slecht = self.concepten({"S1-1": wijzig(maak_item("S1-1"), "## Doel\n", "")}, "plan-S5")
        uit2 = self.pad(".worktrees", "plan-S03", "nieuw.md")
        res, code = self.run_("graaf", "--concepten", slecht, "--schrijf", uit2)
        self.assertEqual(code, 1)
        self.assertFalse(os.path.exists(uit2))
        # symlink als doel
        doel = self.schrijf("echt.md", "x")
        link = self.pad(".worktrees", "plan-S03", "link.md")
        os.symlink(doel, link)
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", link)
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        with open(doel) as f:
            self.assertEqual(f.read(), "x")

    def test_T30_titel(self):
        def fouten(*taken):
            res, _ = self.graaf_export(list(taken))
            return res
        res = fouten(taak("PROJ-11", "S03-004 – x", export_item("S03-004")))
        self.assertEqual(res["fouten"], [])
        for titel in ("S03-004 - x", "S03-004: x", "zonder id"):
            with self.subTest(titel):
                res = fouten(taak("PROJ-11", titel, export_item("S03-004")))
                self.assertTrue(self.heeft(res, "fouten", "titel"))
        res = fouten(taak("PROJ-11", "S03-005 – x", export_item("S03-004")))
        self.assertTrue(self.heeft(res, "fouten", "titel"))
        res = fouten(taak("PROJ-11", "S03-004 – x", export_item("S03-004")),
                     taak("PROJ-12", "S03-004 – y", export_item("S03-004", bestanden=("b",))))
        self.assertTrue(self.heeft(res, "fouten", "titel"))

    def test_T31_beperkte_toets_export(self):
        res, code = self.graaf_export([taak("PROJ-11", "S03-004 – x", export_item("S03-004"))])
        self.assertEqual((res["fouten"], code), ([], 0))
        zonder = wijzig(export_item("S03-004"), "hotspots: []\n", "")
        res, _ = self.graaf_export([taak("PROJ-11", "S03-004 – x", zonder)])
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "hotspots"))


class Vergelijk(Basis):
    TITEL = "S3-T2 – Factuur versturen per e-mail"

    def opzet(self, concept_tekst, jira_tekst, titel=None, extra_taken=(), extra_concepten=None):
        items = {"S3-T2": concept_tekst}
        items.update(extra_concepten or {})
        d = self.pad(".concepten", "plan-S3")
        for id_, t in items.items():
            self.schrijf(f".concepten/plan-S3/{id_}.md", f"# {Vergelijk.TITEL}\n\n{t}" if id_ == "S3-T2" else f"# {id_} – naam\n\n{t}")
        exp = self.exportbestand([taak("PROJ-12", titel or Vergelijk.TITEL, jira_tekst), *extra_taken])
        return d, exp

    def test_T32_proef_afwijking(self):
        d, exp = self.opzet(ITEM237, TERUG1)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp)
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("afwijking", "ROOD", 1))
        it = res["items"][0]
        self.assertTrue(it["yaml_gelijk"] and it["titel_gelijk"])
        self.assertFalse(it["gelijk"])
        self.assertEqual(it["verschil"], [
            "--- concept", "+++ jira", "@@ -33,2 +33,2 @@",
            " > Opmerking: regels die beginnen met `>` blijven een citaat.",
            "-Pad met underscores: snake_case_naam en **dubbel** en 2*3*4 en <tag> & &amp;.",
            "+Pad met underscores: snake_case_naam en **dubbel** en 2_3_4 en <tag> & &."])

    def test_T33_gelijk_en_goedkeuren(self):
        d, exp = self.opzet(TERUG1, TERUG1)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp)
        self.assertEqual((res["uitkomst"], code), ("gelijk", 0))
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual(code, 0)
        kopie = self.pad(".devloop", "PROJ-1", "goedgekeurd", "S3-T2.md")
        with open(kopie, "rb") as f:
            self.assertEqual(hashlib.sha256(f.read()).hexdigest(), res["items"][0]["vingerafdruk"])
        self.assertTrue(res["items"][0]["opgeslagen"])

    def test_T34_een_ongelijk_niets_schrijven(self):
        d, exp = self.opzet(TERUG1, TERUG1, extra_taken=[taak("PROJ-13", "S3-T9 – alleen jira", "x")],
                            extra_concepten={"S3-T3": "# alleen concept"})
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual((res["uitkomst"], code), ("afwijking", 1))
        self.assertEqual(res["niet_in_concept"], ["S3-T9"])
        self.assertEqual(res["ontbreekt_in_jira"], ["S3-T3"])
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))

    def test_T35_items_en_goedgekeurd_anders(self):
        d, exp = self.opzet(TERUG1, TERUG1, extra_taken=[taak("PROJ-13", "S3-T3 – naam", "jira tekst")],
                            extra_concepten={"S3-T3": "jira tekst"})
        self.schrijf(".devloop/PROJ-1/goedgekeurd/S3-T3.md", "iets anders\n")
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "S3-T2")
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "goedgekeurd_anders"))
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd", "S3-T2.md")))
        # gelijke kopie van het andere item: wel schrijven, alleen voor S3-T2
        self.schrijf(".devloop/PROJ-1/goedgekeurd/S3-T3.md", IP.normaliseer("jira tekst"))
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "S3-T2")
        self.assertEqual(code, 0, res)
        self.assertTrue(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd", "S3-T2.md")))

    def test_T36_titel_gelijk(self):
        d, exp = self.opzet(TERUG1, TERUG1, titel="S3-T2 – Een andere naam")
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp)
        self.assertFalse(res["items"][0]["titel_gelijk"])
        self.assertEqual(code, 1)

    def item_pad(self, tekst):
        return self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", tekst)

    def test_T37_accepteren(self):
        item = self.item_pad(SJ)
        h = IP.vingerafdruk(SJ)
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", "0" * 64)
        self.assertEqual((res["uitkomst"], code, res["vingerafdruk"]), ("afwijking", 1, h))
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", h)
        self.assertEqual((res["uitkomst"], code, res["item"]), ("opgeslagen", 0, "S03-004"))
        res, code = self.run_("brief", "--item", item, "--titel", "S03-004 – x", "--commentaar", h, "--ronde", 1, "--voor", "bouwer",
                              "--uit", self.pad("brief.md"))
        self.assertEqual((res["uitkomst"], code), ("gemaakt", 0), res)

    def test_T38_padveiligheid(self):
        d, exp = self.opzet(TERUG1, TERUG1)
        goed = self.pad(".devloop", "PROJ-1", "goedgekeurd")
        os.makedirs(self.pad("elders"))
        os.makedirs(os.path.dirname(goed), exist_ok=True)
        os.symlink(self.pad("elders"), goed)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        self.assertEqual(os.listdir(self.pad("elders")), [])
        os.remove(goed)
        os.mkdir(goed)
        os.symlink(self.schrijf("doel.md", "x"), os.path.join(goed, "S3-T2.md"))
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual(code, 2)
        with open(self.pad("doel.md")) as f:
            self.assertEqual(f.read(), "x")
        # graaf.json in map die niet gelijk is aan epic
        fout = self.schrijf(".devloop/PROJ-2/graaf.json", json.dumps({"epic": "PROJ-1", "taken": [], "buiten_epic": []}))
        res, code = self.run_("graaf", "--export", fout)
        self.assertEqual(code, 2)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", fout)
        self.assertEqual(code, 2)
        # accepteer: pad dat niet past, en symlink goedgekeurd
        res, code = self.run_("vergelijk", "--accepteer", self.schrijf("los/item.md", SJ), "--vingerafdruk", "0" * 64)
        self.assertEqual(code, 2)
        item = self.item_pad(SJ)
        os.remove(os.path.join(goed, "S3-T2.md"))
        os.rmdir(goed)
        os.symlink(self.pad("elders"), goed)
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", IP.vingerafdruk(SJ))
        self.assertEqual(code, 2)
        self.assertEqual(os.listdir(self.pad("elders")), [])


class BriefHulp:
    @staticmethod
    def opzet(tc, tekst, commentaar=None, ronde=1, voor="bouwer", uit="brief.md", lokaal=True, extra=(), titel="S03-004 – x"):
        """Maakt item.md en (optioneel) de lokale kopie; geeft (argv, h)."""
        item = tc.schrijf(".devloop/PROJ-1/PROJ-12/item.md", tekst)
        h = IP.vingerafdruk(tekst)
        if lokaal is True:
            tc.schrijf(".devloop/PROJ-1/goedgekeurd/S03-004.md", IP.normaliseer(tekst))
        elif lokaal:
            tc.schrijf(".devloop/PROJ-1/goedgekeurd/S03-004.md", lokaal)
        argv = ["brief", "--item", item, "--titel", titel, "--commentaar", commentaar or h, "--ronde", str(ronde), "--voor", voor,
                "--uit", tc.pad(uit), *extra]
        return argv, h


class Brief(Basis):
    KOP = '''---
task_id: "PROJ-12"
item: "S03-004"
feature: "PROJ-1"
ronde: 1
werkpakket: "WP-3.2"
werkpakket_pad: "docs/architecture/implementation-plans/slice-03.md#wp-32"
stack: "dotnet"
ui_impact: "none"
developer_variant: "neo"
variant_reden: "gewone servicelogica"
risico_triggers:
  - "2"
skills_required:
  - "test-driven-development"
  - "verification-before-completion"
  - "ponytail:ponytail"
  - "stack-dotnet"
verwachte_bestanden:
  - "src/Facturen/FactuurVerzender.cs"
  - "db/migrations/20261220_factuur_mail.sql"
hotspots:
  - "db/migrations/2026*_factuur_mail.sql"
gebruikt_door:
  - "S03-006"
database: "plan §5, tabel factuur_verzending (nieuw)"
contract: "contract.yaml#/paths/~1api~1facturen~1{id}~1verstuur"
controlecommando:
  - "dotnet build -warnaserror"
  - "dotnet test"
lees_eerst:
  - "docs/architecture/model/klassediagram.md#facturen"
goedkeuring_gebruiker: "GOV-18 of tekst geaccepteerd; vingerafdruk <h>"
vingerafdruk: "<h>"
---
'''

    def lees(self, rel="brief.md"):
        with open(self.pad(rel), encoding="utf-8", newline="") as f:
            return f.read()

    def maak(self, **kw):
        argv, h = BriefHulp.opzet(self, SJ, **kw)
        res, code = self.run_(*argv)
        return res, code, h

    def test_T39_gemaakt_kopblok_en_gate_runner(self):
        res, code, h = self.maak()
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("gemaakt", "GROEN", 0), res)
        self.assertEqual((res["item"], res["taak"], res["vingerafdruk"]), ("S03-004", "PROJ-12", h))
        tekst = self.lees()
        kop = self.KOP.replace("<h>", h)
        self.assertTrue(tekst.startswith(kop))
        spec = importlib.util.spec_from_file_location("gr", GATE)
        gr = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gr)
        self.assertEqual(gr.commando_uit_brief(self.pad("brief.md")), ["dotnet build -warnaserror", "dotnet test"])

    def beschrijving_b(self, trace=False):
        regels = SJ.split("\n")
        i = regels.index("```yaml")
        j = regels.index("```", i + 1)
        rest = regels[:i] + regels[j + 1:]
        if rest[i:i + 1] == [""]:
            del rest[i]
        if not trace:
            k = rest.index("## Testplan deel A")
            rest = rest[:k]
        return "\n".join(rest).strip("\n")

    def test_T40_bouwer_zonder_testplan_trace_met(self):
        r1, c1, h = self.maak(voor="bouwer", uit="b.md")
        r2, c2, _ = self.maak(voor="trace", uit="t.md")
        self.assertEqual((c1, c2), (0, 0))
        b, t = self.lees("b.md"), self.lees("t.md")
        self.assertNotIn("## Testplan deel A", b)
        self.assertNotIn("| AC-1 | unit | happy |", b)
        self.assertIn("## Testplan deel A", t)
        self.assertIn("| AC-1 | unit | happy |", t)
        sectie = ("## Testplan deel A\n| AC-id | niveau | case-type |\n| --- | --- | --- |\n"
                  "| AC-1 | unit | happy |\n| AC-2 | integratie | fout, grens |\n"
                  "| voorganger S03-001 | integratie | happy |\n"
                  "| voorganger S02-004 | n.v.t. | alleen gedeeld bestand, geen gebruik van de code |\n\n")
        self.assertIn(sectie, t)
        self.assertEqual(t.replace(sectie, "", 1), b)

    def test_T41_byte_exact(self):
        res, code, h = self.maak()
        kop = self.KOP.replace("<h>", h)
        verwacht = (kop + "\n## Criteria\n- AC-1: Een verstuurde factuur krijgt status 'verzonden' en een tijdstempel\n"
                    "- AC-2 (afgeleid): Bij een ongeldig e-mailadres volgt 422 met code `FACTUUR_ADRES`\n\n"
                    + self.beschrijving_b() + "\n\n## Carry-over\n\ngeen\n\n## Ontdekt werk\n")
        self.assertEqual(self.lees(), verwacht)

    def test_T41_ronde2_met_bevindingen_en_carry_over(self):
        self.schrijf("co.md", "carry\nover\n\n")
        self.schrijf("bev.md", "P1: fix\n")
        argv, h = BriefHulp.opzet(self, SJ, ronde=2, extra=["--carry-over", self.pad("co.md"), "--bevindingen", self.pad("bev.md")])
        res, code = self.run_(*argv)
        self.assertEqual(code, 0, res)
        self.assertTrue(self.lees().endswith("\n\n## Carry-over\n\ncarry\nover\n\n## Bevindingen vorige ronde\n\nP1: fix\n\n## Ontdekt werk\n"))
        self.assertIn("ronde: 2\n", self.lees())

    def test_T42_xp23_negatieve_uitkomsten(self):
        wijz = wijzig(SJ, "Een factuur per e-mail versturen.", "Een factuur per post versturen.")
        gevallen = {
            "vingerafdruk_ontbreekt": dict(commentaar="geen"),
            "lokaal_ontbreekt": dict(lokaal=False),
            "commentaar_wijkt_af": dict(commentaar="0" * 64),
            "vingerafdruk_klopt_niet": dict(lokaal=IP.normaliseer(wijz), commentaar=IP.vingerafdruk(wijz)),
        }
        for naam, kw in gevallen.items():
            with self.subTest(naam):
                tc_uit = f"{naam}.md"
                res, code, h = self.maak(uit=tc_uit, **kw)
                self.assertEqual((res["uitkomst"], res["uitslag"], code), (naam, "ROOD", 1), res)
                self.assertFalse(os.path.exists(self.pad(tc_uit)))
                shutil.rmtree(self.pad(".devloop"), True)
                if naam == "vingerafdruk_klopt_niet":
                    self.assertTrue(any("per post" in r and r.startswith("-") for r in res["verschil"]))
                    self.assertTrue(any("per e-mail" in r and r.startswith("+") for r in res["verschil"]))
                    self.assertEqual(res["vingerafdruk_huidig"], h)
                else:
                    self.assertNotIn("verschil", res)
                    self.assertNotIn("vingerafdruk_huidig", res)

    def test_T43_huidige_tekst_accepteren(self):
        wijz = wijzig(SJ, "Een factuur per e-mail versturen.", "Een factuur per post versturen.")
        argv, h = BriefHulp.opzet(self, wijz, lokaal=IP.normaliseer(SJ), commentaar=IP.vingerafdruk(SJ))
        res, code = self.run_(*argv)
        self.assertEqual(res["uitkomst"], "vingerafdruk_klopt_niet")
        huidig = res["vingerafdruk_huidig"]
        item = self.pad(".devloop", "PROJ-1", "PROJ-12", "item.md")
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", huidig)
        self.assertEqual((res["uitkomst"], code), ("opgeslagen", 0))
        argv[argv.index("--commentaar") + 1] = huidig
        res, code = self.run_(*argv)
        self.assertEqual((res["uitkomst"], code), ("gemaakt", 0), res)

    def test_T44_geen_plan(self):
        argv, h = BriefHulp.opzet(self, "Gewone taak zonder plan.\n", commentaar="geen", titel="Gewone taak")
        res, code = self.run_(*argv)
        self.assertEqual((res["uitkomst"], code), ("geen_plan", 1))
        self.assertFalse(os.path.exists(self.pad("brief.md")))
        res, code = self.run_("vergelijk", "--accepteer", self.pad(".devloop/PROJ-1/PROJ-12/item.md"), "--vingerafdruk", h)
        self.assertEqual((res["uitkomst"], code), ("geen_plan", 1))

    def test_T45_rondes_en_variant(self):
        argv, _ = BriefHulp.opzet(self, SJ, ronde=2)
        res, code = self.run_(*argv)
        self.assertEqual(code, 2)
        self.schrijf("bev.md", "x")
        argv, _ = BriefHulp.opzet(self, SJ, ronde=1, extra=["--bevindingen", self.pad("bev.md")])
        self.assertEqual(self.run_(*argv)[1], 2)
        argv, _ = BriefHulp.opzet(self, SJ, ronde=0)
        self.assertEqual(self.run_(*argv)[1], 2)
        argv, _ = BriefHulp.opzet(self, SJ, extra=["--variant", "neo-diep"])
        self.assertEqual(self.run_(*argv)[1], 2)
        argv, _ = BriefHulp.opzet(self, SJ, extra=["--variant-reden", "x"])
        self.assertEqual(self.run_(*argv)[1], 2)
        argv, _ = BriefHulp.opzet(self, SJ, ronde=3, extra=["--variant", "neo-diep", "--variant-reden", "derde ronde Neo-diep",
                                                            "--bevindingen", self.pad("bev.md")])
        res, code = self.run_(*argv)
        self.assertEqual(code, 0, res)
        tekst = self.lees()
        self.assertIn('developer_variant: "neo-diep"\nvariant_reden: "derde ronde Neo-diep"\n', tekst)
        self.assertNotIn('"neo"\n', tekst.split("risico_triggers")[0])

    def test_T46_uit_en_item_symlink(self):
        argv, _ = BriefHulp.opzet(self, SJ)
        self.schrijf("brief.md", "oud")
        self.assertEqual(self.run_(*argv)[1], 2)
        self.assertEqual(self.lees(), "oud")
        os.remove(self.pad("brief.md"))
        doel = self.schrijf("doel.md", "oud")
        os.symlink(doel, self.pad("brief.md"))
        self.assertEqual(self.run_(*argv)[1], 2)
        self.assertEqual(self.lees("doel.md"), "oud")
        os.remove(self.pad("brief.md"))
        os.symlink(self.pad("bestaat-niet.md"), self.pad("brief.md"))
        self.assertEqual(self.run_(*argv)[1], 2)
        os.remove(self.pad("brief.md"))
        echt = self.pad(".devloop", "PROJ-1", "PROJ-12", "echt.md")
        os.rename(self.pad(".devloop", "PROJ-1", "PROJ-12", "item.md"), echt)
        os.symlink(echt, self.pad(".devloop", "PROJ-1", "PROJ-12", "item.md"))
        res, code = self.run_(*argv)
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        self.assertFalse(os.path.exists(self.pad("brief.md")))

    def test_T47_lastige_tekens_in_variant_reden(self):
        reden = 'met " en \\ en --- erin'
        tekst = wijzig(SJ, 'variant_reden: "gewone servicelogica"', "variant_reden: " + json.dumps(reden))
        argv, h = BriefHulp.opzet(self, tekst)
        res, code = self.run_(*argv)
        self.assertEqual(code, 0, res)
        b = self.lees()
        self.assertIn("variant_reden: " + json.dumps(reden, ensure_ascii=False) + "\n", b)
        spec = importlib.util.spec_from_file_location("gr", GATE)
        gr = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gr)
        self.assertEqual(gr.commando_uit_brief(self.pad("brief.md")), ["dotnet build -warnaserror", "dotnet test"])

    def test_T48_pad_van_item(self):
        for rel in ("los/item.md", ".devloop/PROJ-1/item.md", ".devloop/proj-1/PROJ-12/item.md",
                    ".devloop/PROJ-1/PROJ-12/ander.md", "x/PROJ-1/PROJ-12/item.md", ".devloop/PROJ-1/12/item.md"):
            with self.subTest(rel):
                p = self.schrijf(rel, SJ)
                res, code = self.run_("brief", "--item", p, "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer",
                                      "--uit", self.pad("b.md"))
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))

    def test_item_volledig_getoetst(self):
        slecht = wijzig(SJ, "## Doel\n", "")
        argv, _ = BriefHulp.opzet(self, slecht)
        res, code = self.run_(*argv)
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Doel"))
        self.assertFalse(os.path.exists(self.pad("brief.md")))


class Algemeen(Basis):
    def test_T49_allowlist_gelijk(self):
        p = os.path.join(HIER, "..", "..", "..", "..", "agents", "devloop", "skills", "task-brief", "SKILL.md")
        if not os.path.exists(p):
            self.skipTest("task-brief/SKILL.md ontbreekt: alleen in deze repo")
        with open(p, encoding="utf-8") as f:
            tekst = f.read()
        sectie = tekst.split("## Allowlist for `skills_required`", 1)[1].split("\n## ", 1)[0]
        regel = [r for r in sectie.split("\n") if r.startswith("`test-driven-development`")][0]
        namen = set(re.findall(r"`([^`]+)`", regel.split("\n")[0]))
        self.assertEqual(namen, set(IP.SKILLS_ALLOWLIST))

    def test_T50_invoergrenzen(self):
        def fout(res_code):
            res, code = res_code
            self.assertEqual((res["uitkomst"], res["uitslag"], code), ("invoerfout", "FOUT", 2), res)
            self.assertIn("reden", res)
        signal.alarm(10)
        try:
            os.makedirs(self.pad(".devloop", "PROJ-1", "PROJ-12"))
            fifo = self.pad(".devloop", "PROJ-1", "PROJ-12", "item.md")
            os.mkfifo(fifo)
            fout(self.run_("brief", "--item", fifo, "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer", "--uit", self.pad("b.md")))
            fout(self.run_("vergelijk", "--accepteer", fifo, "--vingerafdruk", "0" * 64))
            os.mkdir(self.pad(".concepten"))
            os.mkfifo(self.pad(".concepten", "S1-1.md"))
            fout(self.run_("graaf", "--concepten", self.pad(".concepten")))
        finally:
            signal.alarm(0)
        os.remove(fifo)
        groot = self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", "x" * (128 * 1024 + 1))
        fout(self.run_("brief", "--item", groot, "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer", "--uit", self.pad("b.md")))
        self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", "x" * (128 * 1024))
        res, code = self.run_("brief", "--item", groot, "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer", "--uit", self.pad("b.md"))
        self.assertEqual(code, 1)
        os.remove(groot)
        slecht = self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", "")
        with open(slecht, "wb") as f:
            f.write(b"\xff\xfe ongeldig")
        fout(self.run_("vergelijk", "--accepteer", slecht, "--vingerafdruk", "0" * 64))
        g = self.pad(".devloop", "PROJ-1", "graaf.json")
        with open(g, "wb") as f:
            f.write(b" " * (16 * 1024 * 1024 + 1))
        fout(self.run_("graaf", "--export", g))
        self.schrijf(".devloop/PROJ-1/graaf.json", json.dumps({"epic": "PROJ-1"}))
        fout(self.run_("graaf", "--export", g))
        self.schrijf(".devloop/PROJ-1/graaf.json", json.dumps({"epic": "PROJ-1", "taken": "x", "buiten_epic": []}))
        fout(self.run_("graaf", "--export", g))
        self.schrijf(".devloop/PROJ-1/graaf.json", "[" * 100000)
        fout(self.run_("graaf", "--export", g))

    def test_T50_ongeldige_argumenten(self):
        d = self.concepten({"S1-1": maak_item("S1-1")})
        exp = self.exportbestand([])
        fout = [
            ["graaf"], ["graaf", "--concepten", d, "--export", exp],
            ["graaf", "--concepten", d, "--schrijf", self.pad("a"), "--controleer", self.pad("a")],
            ["graaf", "--export", exp, "--schrijf", self.pad("a")],
            ["graaf", "--export", exp, "--controleer", self.pad("a")],
            ["vergelijk", "--concepten", d, "--export", exp, "--items", "S1-1"],
            ["vergelijk", "--concepten", d, "--accepteer", "x", "--vingerafdruk", "0" * 64],
            ["vergelijk", "--accepteer", "x", "--vingerafdruk", "zz"],
            ["vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "../x"],
            ["brief", "--item", "x", "--titel", "S03-004 – x", "--commentaar", "abc", "--ronde", "1", "--voor", "bouwer", "--uit", "y"],
            ["brief", "--item", "x", "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", "1", "--voor", "iemand", "--uit", "y"],
            ["onbekend"], [],
        ]
        for argv in fout:
            with self.subTest(argv=argv):
                res, code = IP.run(argv)
                self.assertEqual((res["uitkomst"], res["uitslag"], code), ("invoerfout", "FOUT", 2), res)

    def test_T51_geen_proces(self):
        with open(SCRIPT, encoding="utf-8") as f:
            bron = f.read()
        for verboden_woord in ("subprocess", "os.system", "os.popen", "shell=True"):
            self.assertNotIn(verboden_woord, bron)
        self.assertIs(subprocess.run, verboden)
        self.assertIs(os.system, verboden)

    def test_T52_exitcodes(self):
        def kontroleer(argv, uitslag, code):
            res, c = IP.run([str(a) for a in argv])
            self.assertEqual((res["uitslag"], c), (uitslag, code), res)
            self.assertIn("opdracht", res)
            self.assertIn("uitkomst", res)
            self.assertEqual(res["opdracht"], argv[0])

        d_goed = self.concepten({"S1-1": maak_item("S1-1")})
        d_fout = self.concepten({"S1-1": wijzig(maak_item("S1-1"), "## Doel\n", "")}, "plan-S2")
        kontroleer(["graaf", "--concepten", d_goed], "GROEN", 0)
        kontroleer(["graaf", "--concepten", d_fout], "ROOD", 1)
        kontroleer(["graaf", "--concepten", self.pad("bestaat-niet")], "FOUT", 2)
        d, exp = Vergelijk.opzet(self, TERUG1, TERUG1)
        kontroleer(["vergelijk", "--concepten", d, "--export", exp], "GROEN", 0)
        kontroleer(["vergelijk", "--concepten", d, "--export", self.pad("x", "graaf.json")], "FOUT", 2)
        d, exp = Vergelijk.opzet(self, ITEM237, TERUG1)
        kontroleer(["vergelijk", "--concepten", d, "--export", exp], "ROOD", 1)
        argv, h = BriefHulp.opzet(self, SJ)
        kontroleer(argv, "GROEN", 0)
        kontroleer(argv[:-1] + [self.pad("b3.md")], "GROEN", 0)
        kontroleer(["brief", "--item", argv[2], "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer",
                    "--uit", self.pad("b4.md")], "ROOD", 1)
        kontroleer(["brief", "--item", self.pad("x"), "--titel", "S03-004 – x", "--commentaar", "geen", "--ronde", 1, "--voor", "bouwer",
                    "--uit", self.pad("b5.md")], "FOUT", 2)

    def test_main_schrijft_json_en_exit(self):
        import contextlib
        import io
        buf = io.StringIO()
        d = self.concepten({"S1-1": maak_item("S1-1")})
        with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as cm:
            IP.main(["graaf", "--concepten", d])
        self.assertEqual(cm.exception.code, 0)
        self.assertEqual(json.loads(buf.getvalue())["uitslag"], "GROEN")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as cm:
            IP.main(["graaf"])
        self.assertEqual(cm.exception.code, 2)
        self.assertEqual(json.loads(buf.getvalue())["uitkomst"], "invoerfout")


class Herstel(Basis):
    """Herstel na review (REVIEW-ITEMPLAN.md; SPEC T-53..T-57) en mutatiedekking (P3-3)."""

    def test_P21_lijstwaarde_in_keuzeveld_geen_crash(self):
        for veld, oud in (("stack", 'stack: "dotnet"'), ("ui_impact", 'ui_impact: "none"'),
                          ("developer_variant", 'developer_variant: "neo"')):
            for nieuw in (f"{veld}: []", f'{veld}:\n  - "a"', f'{veld}:\n  - id: "a"\n    tekst: "b"'):
                with self.subTest(veld=veld, nieuw=nieuw):
                    desc = wijzig(SJ, oud, nieuw)
                    res, code = self.graaf({"S03-004": desc})
                    self.assertEqual(code, 1)
                    self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", veld))
                    argv, _ = BriefHulp.opzet(self, wijzig(desc, 'item: "S03-004"\n', ""))
                    res, code = self.run_(*argv)
                    self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))

    def test_T53_altijd_json(self):
        import contextlib
        import io
        for argv in (["-h"], ["--help"], ["graaf", "-h"], ["vergelijk", "--help"], ["brief", "-h"], ["graaf", "--onbekend"], []):
            with self.subTest(argv=argv):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as cm:
                    IP.main(argv)
                self.assertEqual(cm.exception.code, 2)
                res = json.loads(buf.getvalue())
                self.assertEqual((res["uitkomst"], res["uitslag"]), ("invoerfout", "FOUT"))
        oud = IP.cmd_graaf
        IP.cmd_graaf = lambda a: (_ for _ in ()).throw(ValueError("geheim detail"))
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as cm:
                IP.main(["graaf", "--concepten", self.pad("x")])
        finally:
            IP.cmd_graaf = oud
        self.assertEqual(cm.exception.code, 2)
        res = json.loads(buf.getvalue())
        self.assertEqual((res["uitkomst"], res["uitslag"], res["reden"], res["opdracht"]), ("invoerfout", "FOUT", "ValueError", "graaf"))
        self.assertNotIn("Traceback", buf.getvalue())

    def test_T54_schrijf_alleen_in_plan_werkmap(self):
        d = self.concepten({"S03-001": maak_item("S03-001", slice_="S03")}, "plan-S03", ".devloop")
        geheim = self.schrijf("buiten/geheim.txt", "geheim")
        txt = self.schrijf(".worktrees/plan-S03/x.txt", "x")
        andere = self.schrijf(".worktrees/plan-S04/graaf.md", "oud")
        for doel in (geheim, txt, andere, self.pad("graaf.md"), self.pad(".worktrees", "plan-S03", "bestaat-niet", "g.md")):
            with self.subTest(doel=doel):
                res, code = self.run_("graaf", "--concepten", d, "--schrijf", doel)
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        for pad_, tekst in ((geheim, "geheim"), (txt, "x"), (andere, "oud")):
            with open(pad_) as f:
                self.assertEqual(f.read(), tekst)
        ander = self.schrijf("anderproject/.worktrees/plan-S03/README.md", "van een ander project")
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", ander)  # H-2
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        with open(ander) as f:
            self.assertEqual(f.read(), "van een ander project")
        buiten_devloop = self.concepten({"S03-001": maak_item("S03-001", slice_="S03")}, "plan-S03")
        res, code = self.run_("graaf", "--concepten", buiten_devloop, "--schrijf", self.pad(".worktrees", "plan-S03", "g.md"))
        self.assertEqual(code, 2)  # concepten niet onder .devloop
        os.makedirs(self.pad(".worktrees", "plan-S03", "docs"))
        doel = self.pad(".worktrees", "plan-S03", "docs", "graaf-S03.md")
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", doel)
        self.assertEqual((res["graafbestand"], code), ("geschreven", 0))
        self.assertEqual(os.listdir(os.path.dirname(doel)), ["graaf-S03.md"])
        os.makedirs(self.pad("elders"))
        os.symlink(self.pad("elders"), self.pad(".worktrees", "plan-S03", "uit"))
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", self.pad(".worktrees", "plan-S03", "uit", "g.md"))
        self.assertEqual(code, 2)
        self.assertEqual(os.listdir(self.pad("elders")), [])
        link = self.pad(".worktrees", "plan-S03", "link.md")
        os.symlink(geheim, link)
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", link)
        self.assertEqual(code, 2)
        with open(geheim) as f:
            self.assertEqual(f.read(), "geheim")

    def kapot(self, soort):
        return SJ.replace("```yaml", "```yml") if soort == "yml" else "```text\n" + SJ

    def test_T55_brief_geen_plan_fail_closed(self):
        for soort in ("yml", "los"):
            tekst = self.kapot(soort)
            with self.subTest(soort=soort, geval="sha"):
                argv, h = BriefHulp.opzet(self, tekst, lokaal=False)
                res, code = self.run_(*argv)
                self.assertEqual((res["uitkomst"], code), ("afwijking", 1))
                self.assertFalse(os.path.exists(self.pad("brief.md")))
            with self.subTest(soort=soort, geval="geen + kopie"):
                argv, h = BriefHulp.opzet(self, tekst, commentaar="geen", lokaal=False)
                self.schrijf(".devloop/PROJ-1/goedgekeurd/S03-004.md", "x\n")
                res, code = self.run_(*argv)
                self.assertEqual((res["uitkomst"], code), ("afwijking", 1))
            with self.subTest(soort=soort, geval="geen, geen kopie, titel zonder id"):
                os.remove(self.pad(".devloop", "PROJ-1", "goedgekeurd", "S03-004.md"))
                argv, h = BriefHulp.opzet(self, tekst, commentaar="geen", lokaal=False, titel="zonder id")
                res, code = self.run_(*argv)
                self.assertEqual((res["uitkomst"], code), ("geen_plan", 1))
            with self.subTest(soort=soort, geval="geen, geen kopie, titel met id"):
                argv, h = BriefHulp.opzet(self, tekst, commentaar="geen", lokaal=False)
                res, code = self.run_(*argv)
                self.assertEqual((res["uitkomst"], code), ("geen_plan", 1))
            with self.subTest(soort=soort, geval="pad-titel"):
                argv, h = BriefHulp.opzet(self, tekst, commentaar="geen", lokaal=False, titel="../S1-1 – x")
                voor = self.momentopname()
                res, code = self.run_(*argv)
                self.assertIn(res["uitkomst"], ("geen_plan", "afwijking"))
                self.assertEqual(self.momentopname(), voor)
            shutil.rmtree(self.pad(".devloop"))

    def test_T56_witruimte_en_vroege_item_ongeldig(self):
        h = IP.vingerafdruk(TERUG1)
        regels = TERUG1.split("\n")
        i = next(n for n, r in enumerate(regels) if r.startswith("### Taakplan"))
        for voorvoegsel in ("\t", " "):
            alt = list(regels)
            alt[i] = voorvoegsel + alt[i]
            self.assertEqual(IP.vingerafdruk("\n".join(alt)), h)
        j = regels.index('item: "S3-T2"')
        alt = list(regels)
        alt[j] = "\t" + alt[j]
        self.assertNotEqual(IP.vingerafdruk("\n".join(alt)), h)
        slecht = wijzig(SJ, 'stack: "dotnet"', "stack: 'dotnet'")
        argv, _ = BriefHulp.opzet(self, slecht, commentaar="geen", lokaal=False)
        res, code = self.run_(*argv)
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))

    def test_T57_grens_500_items(self):
        n = IP.MAX_ITEMS
        self.assertEqual(n, 500)
        d = self.concepten({f"S1-{i}": "x" for i in range(n + 1)}, "plan-groot")
        res, code = self.run_("graaf", "--concepten", d)
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        exp = self.exportbestand([taak(f"PROJ-{i + 10}", f"S1-{i} – t") for i in range(n + 1)])
        self.assertEqual(self.run_("graaf", "--export", exp)[1], 2)
        ok_d = self.concepten({"S1-1": "x"}, "plan-klein")
        self.assertEqual(self.run_("vergelijk", "--concepten", d, "--export", self.exportbestand([taak("PROJ-10", "S1-1 – t")], epic="PROJ-2"))[1], 2)
        self.assertEqual(self.run_("vergelijk", "--concepten", ok_d, "--export", exp)[1], 2)
        half = [taak(f"PROJ-{i + 10}", f"S1-{i} – t") for i in range(300)]
        extra = [buiten(f"PROJ-{i + 5000}", f"S9-{i} – b", "PROJ-0") for i in range(201)]
        self.assertEqual(self.run_("graaf", "--export", self.exportbestand(half, extra))[1], 2)

    def test_P32_snel_bij_300_items_en_50_items_met_20_globs(self):
        taken = []
        for i in range(300):
            taken.append(taak(f"PROJ-{i + 10}", f"S1-{i} – t",
                              export_item(f"S1-{i}", afh=((f"S1-{i - 1}",) if i else ("geen",)),
                                          bestanden=[f"src/m{i}/f{j}/*.cs" for j in range(3)]),
                              geb=([f"PROJ-{i + 9}"] if i else [])))
        start = time.time()
        res, code = self.run_("graaf", "--export", self.exportbestand(taken))
        self.assertLess(time.time() - start, 2.0)
        self.assertEqual((res["fouten"], code), ([], 0))
        self.assertEqual(len(res["wacht_op"]), 299)
        taken = [taak(f"PROJ-{i + 10}", f"S1-{i} – t", export_item(f"S1-{i}", bestanden=[f"src/m{i}/f{j}/*.cs" for j in range(20)]))
                 for i in range(50)]
        start = time.time()
        res, code = self.run_("graaf", "--export", self.exportbestand(taken))
        self.assertLess(time.time() - start, 2.0)
        self.assertEqual(code, 0)

    def test_P22_items_is_alles_of_niets(self):  # T-35 aanvulling
        d, exp = Vergelijk.opzet(self, TERUG1, TERUG1, extra_taken=[taak("PROJ-13", "S3-T3 – naam", "jira tekst")],
                                 extra_concepten={"S3-T3": "andere tekst"})
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "S3-T2")
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("afwijking", "ROOD", 1))
        self.assertFalse(any(i["opgeslagen"] for i in res["items"]))
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))

    def test_P33_items_genoemd_item_ongelijk_schrijft_niet(self):
        d, exp = Vergelijk.opzet(self, ITEM237, TERUG1)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "S3-T2")
        self.assertEqual(code, 1)
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))

    def test_P33_items_onbekend_item_is_invoerfout(self):
        d, exp = Vergelijk.opzet(self, TERUG1, TERUG1)
        self.assertEqual(self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren", "--items", "S3-T9")[1], 2)

    def test_P33_goedkeuren_yaml_item_moet_item_id_zijn(self):
        andere = wijzig(TERUG1, 'item: "S3-T2"', 'item: "S3-T9"')
        d, exp = Vergelijk.opzet(self, andere, andere)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig"))
        self.assertFalse(os.path.exists(self.pad(".devloop", "PROJ-1", "goedgekeurd")))

    def test_P33_yaml_gelijk_telt_mee_in_gelijk(self):
        jira = wijzig(TERUG1, "```yaml\n", "```yaml \n")
        d, exp = Vergelijk.opzet(self, TERUG1, jira)
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp)
        it = res["items"][0]
        self.assertEqual((it["yaml_gelijk"], it["gelijk"], code), (False, False, 1))

    def test_P33_omheining_normalisatie(self):
        self.assertEqual(IP.normaliseer("```\nx\n  ```  \n"), "```\nx\n```\n")
        self.assertEqual(IP.normaliseer("````\n*x*\n```\n*y*\n````\n*z*"), "````\n*x*\n```\n*y*\n````\n_z_\n")

    def test_P33_vingerafdruk_hoofdletters(self):
        item = self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", SJ)
        res, code = self.run_("vergelijk", "--accepteer", item, "--vingerafdruk", IP.vingerafdruk(SJ).upper())
        self.assertEqual((res["uitkomst"], code), ("opgeslagen", 0))

    def test_P33_twee_keer_afhankelijk_geen(self):
        res, _ = self.graaf({"S1-1": "Afhankelijk van: geen\n\n" + maak_item("S1-1")})
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Afhankelijk van"))

    def test_P33_pad_in_beide_richtingen(self):
        for a, b in (("S1-1", "S1-2"), ("S1-2", "S1-1")):
            with self.subTest(voor=a):
                res, _ = self.graaf({a: maak_item(a, bestanden=("x.cs",)), b: maak_item(b, afh=(a,), bestanden=("x.cs",))})
                self.assertEqual(res["fouten"], [])


class Herreview(Basis):
    """Restpunten uit de herreview (ronde 2): H-1, H-2 (in T-54), H-4 en het testgat."""

    def test_T58_grens_ingangen_per_item_geen_overlap(self):
        self.assertEqual(IP.MAX_INGANGEN, 50)
        ok = maak_item("S1-1", bestanden=[f"a{j}.cs" for j in range(50)])
        res, _ = self.graaf({"S1-1": ok})
        self.assertNotIn("te_veel_ingangen", self.soorten(res))
        te_veel = maak_item("S1-1", bestanden=[f"a{j}.cs" for j in range(30)], hotspots=[f"h{j}/*.sql" for j in range(21)])
        res, code = self.graaf({"S1-1": te_veel})
        self.assertTrue(self.heeft(res, "fouten", "te_veel_ingangen"))
        self.assertEqual(code, 1)
        gelijk = [f"x/{j}.cs" for j in range(51)]
        res, _ = self.graaf({"S1-1": maak_item("S1-1", bestanden=gelijk), "S1-2": maak_item("S1-2", bestanden=gelijk)})
        self.assertFalse(self.heeft(res, "fouten", "gedeeld_bestand"))
        self.assertFalse(self.heeft(res, "fouten", "serie_hotspot"))

    def test_T58_totaalgrens_ingangen(self):
        self.assertEqual(IP.MAX_INGANGEN_GRAAF, 1000)

        def export(n_items, per_item, extra=0):
            taken = [taak(f"PROJ-{i + 10}", f"S1-{i} – t", export_item(f"S1-{i}", bestanden=[f"*{i}_{j}.cs" for j in range(per_item)]))
                     for i in range(n_items)]
            if extra:
                taken[0] = taak("PROJ-10", "S1-0 – t", export_item("S1-0", bestanden=[f"*0_{j}.cs" for j in range(per_item)] + ["*extra.cs"]))
            return self.exportbestand(taken)

        start = time.time()
        res, code = self.run_("graaf", "--export", export(20, 50))
        self.assertLess(time.time() - start, 5.0)
        self.assertIn(code, (0, 1))  # patronen als *1_1.cs overlappen echt met *11_1.cs
        res, code = self.run_("graaf", "--export", export(20, 50, extra=1))  # item 0 heeft 51, totaal 1001
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("invoerfout", "FOUT", 2))
        self.assertIn("reden", res)
        items = {f"S1-{i}": maak_item(f"S1-{i}", bestanden=[f"*{i}_{j}.cs" for j in range(50)]) for i in range(20)}
        start = time.time()
        res, code = self.graaf(items)
        self.assertLess(time.time() - start, 5.0)
        self.assertIn(code, (0, 1))
        items["S1-0"] = maak_item("S1-0", bestanden=[f"*0_{j}.cs" for j in range(51)])
        res, code = self.graaf(items)
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        res, code = self.graaf({"S1-1": maak_item("S1-1", bestanden=[f"*1_{j}.cs" for j in range(51)])})
        self.assertTrue(self.heeft(res, "fouten", "te_veel_ingangen", "verwachte_bestanden"))

    def test_T59_schrijf_binnen_root_van_concepten(self):
        d = self.concepten({"S03-001": maak_item("S03-001", slice_="S03")}, "plan-S03", "p/.devloop")
        ander = self.schrijf("anderproject/.worktrees/plan-S03/README.md", "ander")
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", ander)
        self.assertEqual(code, 2)
        with open(ander) as f:
            self.assertEqual(f.read(), "ander")
        os.makedirs(self.pad("p", ".worktrees", "plan-S03", "docs"))
        doel = self.pad("p", ".worktrees", "plan-S03", "docs", "graaf-S03.md")
        res, code = self.run_("graaf", "--concepten", d, "--schrijf", doel)
        self.assertEqual((res["graafbestand"], code), ("geschreven", 0))
        buiten = self.concepten({"S03-001": maak_item("S03-001", slice_="S03")}, "plan-S03", "q")
        self.assertEqual(self.run_("graaf", "--concepten", buiten, "--schrijf", doel.replace("graaf-S03", "twee"))[1], 2)

    def test_H6_lengte_van_een_ingang(self):
        self.assertEqual(IP.MAX_INGANG_LENGTE, 512)
        for veld in ("verwachte_bestanden", "hotspots"):
            lang, kort_ = "a" * 510 + ".cs", "a" * 509 + ".cs"
            self.assertEqual((len(lang), len(kort_)), (513, 512))

            def item(id_, ingang):
                return (maak_item(id_, bestanden=("x.cs",), hotspots=(ingang,)) if veld == "hotspots"
                        else maak_item(id_, bestanden=(ingang,)))
            start = time.time()
            res, code = self.graaf({"S1-1": item("S1-1", lang), "S1-2": item("S1-2", lang)})
            self.assertLess(time.time() - start, 2.0)
            self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", veld), (veld, res["fouten"]))
            self.assertFalse(self.heeft(res, "fouten", "gedeeld_bestand"))
            res, code = self.graaf({"S1-1": item("S1-1", kort_), "S1-2": item("S1-2", kort_)})
            self.assertFalse(self.heeft(res, "fouten", "item_ongeldig"), res["fouten"])
            self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand") or veld == "hotspots")

    def test_H6_te_veel_ingangen_doet_niet_mee_in_overlap_exportmodus(self):
        gelijk = [f"x/{j}.cs" for j in range(51)]
        res, code = self.graaf_export([taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=gelijk)),
                                       taak("PROJ-12", "S1-2 – b", export_item("S1-2", bestanden=gelijk))])
        self.assertTrue(self.heeft(res, "fouten", "te_veel_ingangen"))
        self.assertFalse(self.heeft(res, "fouten", "gedeeld_bestand"))
        self.assertFalse(self.heeft(res, "fouten", "serie_hotspot"))
        ok = ["x/a.cs"]
        res, code = self.graaf_export([taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=ok)),
                                       taak("PROJ-12", "S1-2 – b", export_item("S1-2", bestanden=ok))])
        self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand"))

    def test_T60_brief_titel_moet_bij_item_passen(self):
        for titel in ("S03-005 – x", "x", "zonder id", "../S03-004 – x"):
            with self.subTest(titel=titel):
                argv, _ = BriefHulp.opzet(self, SJ, titel=titel, uit=f"b{abs(hash(titel))}.md")
                res, code = self.run_(*argv)
                self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "titel"))
                self.assertFalse(os.path.exists(argv[-1]))
        argv, _ = BriefHulp.opzet(self, SJ, uit="goed.md")
        self.assertEqual(self.run_(*argv)[1], 0)

    def test_testgat_bestandsnaampatroon_tegen_pad_in_ander_item(self):
        res, _ = self.graaf({"S1-1": maak_item("S1-1", bestanden=("Program.cs",)),
                             "S1-2": maak_item("S1-2", bestanden=("src/a/Program.cs",))})
        self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand"))
        res, _ = self.graaf({"S1-1": maak_item("S1-1", bestanden=("*.csproj",)),
                             "S1-2": maak_item("S1-2", bestanden=("src/a/X.csproj",))})
        self.assertTrue(self.heeft(res, "fouten", "gedeeld_bestand"))


# ---------------------------------------------------------------- CHG-216 (werkmiddel-eisen, SPEC par. 3.2, 4.4, 4.6, 6)

DOD_KOP = ["| ID | Bron | Criterium | Taken | niveau | case-type | scenario |", "| --- | --- | --- | --- | --- | --- | --- |"]
DOD_RIJ = "| S1-F1 | AC-5 | Een factuur komt aan | S1-1, S1-2 | e2e | happy | stuur en ontvang |"


def maak_epic(item="S1-EPIC", soort="epic", rijen=(DOD_RIJ,), kop=DOD_KOP, sectie=True, extra_yaml=(), yaml=True):
    r = ["Het doel van de slice.", ""]
    if yaml:
        r += ["```yaml", f'item: "{item}"', f'soort: "{soort}"', *extra_yaml, "```", ""]
    if sectie:
        r += ["## DoD van de feature", *kop, *rijen, ""]
    return "\n".join(r)


class Chg216(Basis):
    def plan(self, epic_tekst="geen", epic_titel="S1-EPIC – doel van de slice", extra=None, naam="plan-S1",
             epic_naam="S1-EPIC", basis=".concepten"):
        items = {"S1-1": maak_item("S1-1", bestanden=("a",)), "S1-2": maak_item("S1-2", afh=("S1-1",), bestanden=("b",))}
        items.update(extra or {})
        d = self.concepten(items, naam, basis)
        if epic_tekst != "geen":
            self.schrijf(f"{basis}/{naam}/{epic_naam}.md", f"# {epic_titel}\n\n{epic_tekst}")
        return d

    def epic_graaf(self, epic_tekst, *extra, **kw):
        return self.run_("graaf", "--concepten", self.plan(epic_tekst, **kw), *extra)


    # ---- T-62, T-63
    def test_T62_epic_item_is_geen_planitem(self):
        res, code = self.epic_graaf(maak_epic())
        self.assertEqual((res["uitkomst"], code), ("geldig", 0), res["fouten"])
        self.assertEqual(res["taken_met_plan"], 2)
        self.assertEqual(res["epic_item"], {"item": "S1-EPIC", "criteria": ["S1-F1"]})
        schrijf = self.pad(".worktrees", "plan-S1", "graaf.md")
        os.makedirs(os.path.dirname(schrijf))
        res, code = self.epic_graaf(maak_epic(), "--schrijf", schrijf, basis=".devloop", naam="plan-S1")
        self.assertEqual(code, 0, res)
        with open(schrijf, encoding="utf-8") as f:
            self.assertNotIn("EPIC", f.read())

    def test_T62_zonder_epic_item_ongewijzigd(self):
        res, code = self.epic_graaf("geen")
        self.assertEqual((res["uitkomst"], code), ("geldig", 0))
        self.assertIsNone(res["epic_item"])

    def test_T63_epic_item_fouten(self):
        gevallen = {
            "geen yaml": (maak_epic(yaml=False), "yaml"),
            "soort": (maak_epic(soort="taak"), "soort"),
            "item": (maak_epic(item="S1-EPIK"), "item"),
            "onbekende sleutel": (maak_epic(extra_yaml=['slice: "S1"']), "slice"),
            "sectie ontbreekt": (maak_epic(sectie=False), "DoD van de feature"),
            "sectie dubbel": (maak_epic() + "\n## DoD van de feature\n", "DoD van de feature"),
            "kolomkop": (maak_epic(kop=["| ID | Bron |", "| --- | --- |"], rijen=()), "DoD van de feature"),
            "ID": (maak_epic(rijen=[DOD_RIJ.replace("S1-F1", "S1-X1")]), "DoD van de feature"),
            "dubbel ID": (maak_epic(rijen=[DOD_RIJ, DOD_RIJ]), "DoD van de feature"),
            "lege bron": (maak_epic(rijen=[DOD_RIJ.replace("AC-5", "")]), "DoD van de feature"),
            "onbekende taak": (maak_epic(rijen=[DOD_RIJ.replace("S1-2", "S1-9")]), "DoD van de feature"),
            "geen taken": (maak_epic(rijen=[DOD_RIJ.replace("S1-1, S1-2", "")]), "DoD van de feature"),
            "niveau": (maak_epic(rijen=[DOD_RIJ.replace("e2e", "systeem")]), "DoD van de feature"),
            "case-type": (maak_epic(rijen=[DOD_RIJ.replace("happy", "rand")]), "DoD van de feature"),
            "scenario": (maak_epic(rijen=[DOD_RIJ.replace("stuur en ontvang", "")]), "DoD van de feature"),
        }
        for naam, (tekst, veld) in gevallen.items():
            with self.subTest(naam):
                res, code = self.epic_graaf(tekst, naam="plan-" + naam.replace(" ", "_"))
                self.assertEqual(code, 1, res)
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", veld), res["fouten"])

    def test_T63_epic_titel_slice_grootte_en_lege_tabel(self):
        res, _ = self.epic_graaf(maak_epic(), epic_titel="S1-EPIC - doel", naam="plan-a")
        self.assertTrue(self.heeft(res, "fouten", "titel"))
        res, _ = self.epic_graaf(maak_epic(item="S2-EPIC", rijen=[DOD_RIJ.replace("S1-F1", "S2-F1")]), naam="plan-b",
                                 epic_titel="S2-EPIC – doel", epic_naam="S2-EPIC")
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "slice"))
        res, _ = self.epic_graaf(maak_epic() + "x" * (IP.BLOKKADE_TEKENS + 1), naam="plan-c")
        self.assertTrue(self.heeft(res, "fouten", "te_groot"))
        res, code = self.epic_graaf(maak_epic(rijen=()), naam="plan-d")
        self.assertEqual(code, 0, res["fouten"])
        self.assertEqual(res["epic_item"]["criteria"], [])

    # ---- T-64
    def test_T64_vergelijk_epic_item(self):
        epic = maak_epic()
        d = self.plan(epic, naam="plan-S1")
        taken = [taak("PROJ-11", "S1-1 – naam", maak_item("S1-1", bestanden=("a",))),
                 taak("PROJ-12", "S1-2 – naam", maak_item("S1-2", afh=("S1-1",), bestanden=("b",)))]
        exp = self.exportbestand(taken, extra={"epic_item": {"key": "PROJ-1", "titel": "S1-EPIC – doel van de slice", "beschrijving": epic}})
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp, "--goedkeuren")
        self.assertEqual((res["uitkomst"], code), ("gelijk", 0), res)
        kopie = self.pad(".devloop", "PROJ-1", "goedgekeurd", "S1-EPIC.md")
        with open(kopie, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual([i["vingerafdruk"] for i in res["items"] if i["item"] == "S1-EPIC"], [h])
        # afwijking
        exp = self.exportbestand(taken, extra={"epic_item": {"key": "PROJ-1", "titel": "S1-EPIC – doel van de slice",
                                                             "beschrijving": epic.replace("Het doel", "Een ander doel")}})
        res, code = self.run_("vergelijk", "--concepten", d, "--export", exp)
        self.assertEqual((res["uitkomst"], code), ("afwijking", 1))
        # concept zonder epic_item in Jira
        exp = self.exportbestand(taken)
        res, _ = self.run_("vergelijk", "--concepten", d, "--export", exp)
        self.assertEqual(res["ontbreekt_in_jira"], ["S1-EPIC"])

    def test_T63_epic_is_geen_voorganger(self):
        res, code = self.run_("graaf", "--concepten", self.plan(
            maak_epic(), extra={"S1-3": maak_item("S1-3", afh=("S1-EPIC",), bestanden=("c",))}))
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Afhankelijk van"), res["fouten"])

    # ---- T-65
    def epic_export(self, beschrijving, key="PROJ-1", titel="S1-EPIC – doel", **extra):
        taken = [taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=("a",))),
                 taak("PROJ-12", "S1-2 – b", export_item("S1-2", afh=("S1-1",), bestanden=("b",)), geb=["PROJ-11"])]
        ei = {"key": key, "titel": titel, "beschrijving": beschrijving}
        ei.update(extra)
        return self.run_("graaf", "--export", self.exportbestand(taken, extra={"epic_item": ei}))

    def test_T65_export_epic_item(self):
        res, code = self.epic_export(maak_epic())
        self.assertEqual((res["uitkomst"], code), ("geldig", 0), res["fouten"])
        self.assertEqual((res["taken_met_plan"], res["epic_item"]), (2, {"item": "S1-EPIC", "criteria": ["S1-F1"]}))
        res, code = self.epic_export(maak_epic(soort="taak"))
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "soort"))
        res, code = self.epic_export(maak_epic(rijen=[DOD_RIJ.replace("S1-2", "S1-9")]))
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "DoD van de feature"))
        buiten_taak = [buiten("PROJ-5", "S0-001 – elders", "PROJ-0")]
        taken = [taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=("a",)))]
        exp = self.exportbestand(taken, buiten_taak, extra={"epic_item": {"key": "PROJ-1", "titel": "S1-EPIC – x", "beschrijving":
                                 maak_epic(rijen=[DOD_RIJ.replace("S1-1, S1-2", "S0-001")])}})
        res, _ = self.run_("graaf", "--export", exp)  # Taken: alleen taken van het epic, niet buiten_epic
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "DoD van de feature"))
        res, _ = self.epic_export(maak_epic(), titel="doel zonder id")
        self.assertTrue(self.heeft(res, "fouten", "titel"))

    def test_T65_oud_epic_zonder_yaml_telt_niet_mee(self):
        res, code = self.epic_export("Alleen het doel van de slice.")
        self.assertEqual((res["uitkomst"], code), ("geldig", 0))
        self.assertIsNone(res["epic_item"])

    def test_T65_epic_item_vorm(self):
        for naam, ei in {"key": {"key": "PROJ-2", "titel": "S1-EPIC – x", "beschrijving": ""},
                         "geen object": "tekst", "geen titel": {"key": "PROJ-1", "beschrijving": ""},
                         "geen beschrijving": {"key": "PROJ-1", "titel": "S1-EPIC – x"}}.items():
            with self.subTest(naam):
                exp = self.exportbestand([], extra={"epic_item": ei})
                res, code = self.run_("graaf", "--export", exp)
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))

    # ---- T-66
    def controleer(self, tekst, commentaar, kopie="gelijk", pad=".devloop/PROJ-1/PROJ-1/item.md"):
        p = self.schrijf(pad, tekst)
        if kopie == "gelijk":
            self.schrijf(".devloop/PROJ-1/goedgekeurd/S1-EPIC.md", IP.normaliseer(tekst))
        elif kopie is not None:
            self.schrijf(".devloop/PROJ-1/goedgekeurd/S1-EPIC.md", kopie)
        else:
            shutil.rmtree(self.pad(".devloop/PROJ-1/goedgekeurd"), True)
        if commentaar == "sha":
            commentaar = IP.vingerafdruk(tekst)
        return self.run_("vergelijk", "--controleer", p, "--commentaar", commentaar)

    def test_T66_controleer_gelijk(self):
        t = maak_epic()
        p = self.schrijf(".devloop/PROJ-1/PROJ-1/item.md", t)
        self.schrijf(".devloop/PROJ-1/goedgekeurd/S1-EPIC.md", IP.normaliseer(t))
        voor = self.momentopname()
        res, code = self.run_("vergelijk", "--controleer", p, "--commentaar", IP.vingerafdruk(t))
        self.assertEqual((res["uitkomst"], res["uitslag"], code), ("gelijk", "GROEN", 0), res)
        self.assertEqual(res["item"], "S1-EPIC")
        self.assertEqual(self.momentopname(), voor)

    def test_T66_oud_epic(self):
        res, code = self.controleer("Alleen het doel.", "geen", kopie=None)
        self.assertEqual((res["uitkomst"], code), ("oud_epic", 0))

    def test_T66_oud_epic_met_commentaar_of_kopie_is_afwijking(self):
        res, code = self.controleer("Alleen het doel.", "a" * 64, kopie=None)
        self.assertEqual((res["uitkomst"], code), ("afwijking", 1))
        res, code = self.controleer("Alleen het doel.", "geen", kopie="x\n")
        self.assertEqual((res["uitkomst"], code), ("afwijking", 1))

    def test_T66_controleer_negatief(self):
        t = maak_epic()
        res, code = self.controleer(t, "geen")
        self.assertEqual((res["uitkomst"], code), ("vingerafdruk_ontbreekt", 1))
        res, code = self.controleer(t, "sha", kopie=None)
        self.assertEqual((res["uitkomst"], code), ("lokaal_ontbreekt", 1))
        res, code = self.controleer(t, "b" * 64)
        self.assertEqual((res["uitkomst"], code), ("commentaar_wijkt_af", 1))
        nieuw = t.replace("Het doel", "Een ander doel")
        res, code = self.controleer(nieuw, sha(IP.normaliseer(t)), kopie=IP.normaliseer(t))
        self.assertEqual((res["uitkomst"], code), ("vingerafdruk_klopt_niet", 1))
        self.assertEqual(res["vingerafdruk_huidig"], IP.vingerafdruk(nieuw))
        self.assertTrue(any("Een ander doel" in x for x in res["verschil"]))

    def test_T66_yaml_zonder_commentaar_en_kopie_is_geen_oud_epic(self):
        res, code = self.controleer(maak_epic(), "geen", kopie=None)
        self.assertEqual((res["uitkomst"], code), ("vingerafdruk_ontbreekt", 1))

    def test_T66_controleer_ongeldig(self):
        res, code = self.controleer(maak_epic(rijen=[DOD_RIJ.replace("e2e", "systeem")]), "sha")
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "DoD van de feature"))
        res, code = self.controleer(maak_epic(item="S1-001"), "geen", kopie=None)
        self.assertEqual((res["uitkomst"], code), ("item_ongeldig", 1))
        # Taken wordt hier niet tegen items gecontroleerd
        res, code = self.controleer(maak_epic(rijen=[DOD_RIJ.replace("S1-2", "S1-9")]), "sha")
        self.assertEqual((res["uitkomst"], code), ("gelijk", 0))

    def test_T66_controleer_invoerfouten(self):
        t = maak_epic()
        for naam, kw in {"pad": dict(pad=".devloop/PROJ-1/PROJ-2/item.md"), "commentaar": dict()}.items():
            with self.subTest(naam):
                com = "xyz" if naam == "commentaar" else "sha"
                res, code = self.controleer(t, com, **kw)
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        p = self.pad(".devloop/PROJ-1/PROJ-1/item.md")
        for argv in (("--controleer", p), ("--commentaar", "geen"), ("--controleer", p, "--commentaar", "geen", "--accepteer", p),
                     ("--controleer", p, "--commentaar", "geen", "--concepten", self.tmp)):
            with self.subTest(argv):
                res, code = self.run_("vergelijk", *argv)
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))

    def test_T66_controleer_symlinks(self):
        t = maak_epic()
        p = self.schrijf(".devloop/PROJ-1/PROJ-1/item.md", t)
        os.makedirs(self.pad("elders"))
        os.symlink(self.pad("elders"), self.pad(".devloop/PROJ-1/goedgekeurd"))
        res, code = self.run_("vergelijk", "--controleer", p, "--commentaar", "geen")
        self.assertEqual(code, 2)
        os.unlink(self.pad(".devloop/PROJ-1/goedgekeurd"))
        os.unlink(p)
        os.symlink(self.pad("elders"), p)
        res, code = self.run_("vergelijk", "--controleer", p, "--commentaar", "geen")
        self.assertEqual(code, 2)

    # ---- T-67
    def acs(self, acs, naam="acs.json"):
        return self.schrijf(naam, json.dumps({"acs": acs}))

    def test_T67_acs_dekking(self):
        # S1-1 heeft criterium AC-1 (maak_item); AC-5 is Bron van S1-F1; de tekst telt niet mee
        gedekt = self.acs([{"id": "AC-1"}, {"id": "AC-5", "tekst": "anders geformuleerd"}])
        res, code = self.epic_graaf(maak_epic(), "--acs", gedekt)
        self.assertEqual((res["uitkomst"], code), ("geldig", 0), res["fouten"])
        open_ = self.acs([{"id": "AC-1"}, {"id": "UC-1-AC-9", "tekst": "Werkt"}], "b.json")
        res, code = self.epic_graaf(maak_epic(), "--acs", open_, naam="plan-b")
        self.assertEqual(code, 1)
        fouten = [f for f in res["fouten"] if f["soort"] == "ac_niet_gedekt"]
        self.assertEqual(len(fouten), 1)
        self.assertEqual(fouten[0]["veld"], "criteria")
        self.assertIn("UC-1-AC-9", fouten[0]["detail"])

    def test_T67_acs_zonder_epic_item(self):
        res, code = self.epic_graaf("geen", "--acs", self.acs([{"id": "AC-1"}, {"id": "B"}]))
        self.assertTrue(self.heeft(res, "fouten", "ac_niet_gedekt"))

    def test_T67_bron_moet_bestaan(self):
        acs = self.acs([{"id": "AC-1"}])
        res, _ = self.epic_graaf(maak_epic(), "--acs", acs)  # Bron AC-5 staat niet in het bestand
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "DoD van de feature"))
        scenario = maak_epic(rijen=[DOD_RIJ.replace("AC-5", "UC-01 §8 S2")])
        res, code = self.epic_graaf(scenario, "--acs", acs, naam="plan-b")
        self.assertEqual(code, 0, res["fouten"])

    def test_T67_acs_invoerfouten(self):
        d = self.plan("geen")
        slecht = {"geen json": "{", "geen acs": json.dumps({}), "dubbel": json.dumps({"acs": [{"id": "a", "tekst": "x"}] * 2}),
                  "leeg id": json.dumps({"acs": [{"id": "", "tekst": "x"}]}), "tekst geen string": json.dumps({"acs": [{"id": "a", "tekst": 5}]}),
                  "te veel": json.dumps({"acs": [{"id": str(i), "tekst": "x"} for i in range(2001)]})}
        for naam, inhoud in slecht.items():
            with self.subTest(naam):
                p = self.schrijf(f"{naam}.json", inhoud)
                res, code = self.run_("graaf", "--concepten", d, "--acs", p)
                self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))
        p = self.acs([])
        exp = self.exportbestand([])
        res, code = self.run_("graaf", "--export", exp, "--acs", p)
        self.assertEqual((res["uitkomst"], code), ("invoerfout", 2))

    # ---- T-68
    def deel_a(self, afh, rijen, par=(), modus="graaf"):
        item = maak_item("S1-2", afh=afh, par=par, bestanden=("b",))
        item = item.split("| AC-1 | unit | happy |")[0] + "| AC-1 | unit | happy |\n" + "\n".join(rijen) + "\n"
        return item

    def graaf_deel_a(self, afh, rijen, par=()):
        res, code = self.graaf({"S1-1": maak_item("S1-1", bestanden=("a",)), "S1-2": self.deel_a(afh, rijen, par),
                                "S1-3": maak_item("S1-3", bestanden=("c",))})
        return res, code

    def test_T68_voorgangersrijen_geldig(self):
        res, code = self.graaf_deel_a(("S1-1", "S1-3"), ["| voorganger S1-1 | integratie | happy, fout |",
                                                         "| voorganger S1-3 | n.v.t. | alleen de volgorde van PRC-36 |"])
        self.assertEqual((res["uitkomst"], code), ("geldig", 0), res["fouten"])

    def test_T68_voorgangersrijen_fouten(self):
        gevallen = {
            "ontbrekend": (("S1-1", "S1-3"), ["| voorganger S1-1 | integratie | happy |"], ()),
            "geen rijen": (("S1-1",), [], ()),
            "dubbel": (("S1-1",), ["| voorganger S1-1 | integratie | happy |"] * 2, ()),
            "niet in Afhankelijk van": (("S1-1",), ["| voorganger S1-1 | integratie | happy |", "| voorganger S1-3 | integratie | happy |"], ()),
            "alleen parallel": (("S1-1",), ["| voorganger S1-1 | integratie | happy |", "| voorganger S1-3 | integratie | happy |"], ("S1-3",)),
            "unit": (("S1-1",), ["| voorganger S1-1 | unit | happy |"], ()),
            "e2e": (("S1-1",), ["| voorganger S1-1 | e2e | happy |"], ()),
            "n.v.t. zonder reden": (("S1-1",), ["| voorganger S1-1 | n.v.t. |  |"], ()),
            "geen voorganger": (("geen",), ["| voorganger S1-1 | integratie | happy |"], ()),
            "case-type": (("S1-1",), ["| voorganger S1-1 | integratie | rand |"], ()),
        }
        for naam, (afh, rijen, par) in gevallen.items():
            with self.subTest(naam):
                res, code = self.graaf_deel_a(afh, rijen, par)
                self.assertEqual(code, 1, res)
                self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Testplan deel A"), res["fouten"])

    def test_T68_mag_parallel_met_geen_rij_nodig(self):
        res, code = self.graaf_deel_a(("S1-1",), ["| voorganger S1-1 | integratie | happy |"], par=("S1-3",))
        self.assertEqual(code, 0, res["fouten"])

    def test_T68_brief_toetst_alleen_wat_er_staat(self):
        def brief(item_tekst):
            p = self.schrijf(".devloop/PROJ-1/PROJ-12/item.md", item_tekst)
            self.schrijf(".devloop/PROJ-1/goedgekeurd/S1-2.md", IP.normaliseer(item_tekst))
            return self.run_("brief", "--item", p, "--titel", "S1-2 – x", "--commentaar", IP.vingerafdruk(item_tekst),
                             "--ronde", 1, "--voor", "trace", "--uit", self.pad("uit.md"))
        res, code = brief(self.deel_a(("S1-1",), []))
        self.assertEqual((res["uitkomst"], code), ("gemaakt", 0), res["fouten"])
        os.unlink(self.pad("uit.md"))
        res, code = brief(self.deel_a(("S1-1",), ["| voorganger S1-1 | integratie | happy |"] * 2))
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "item_ongeldig", "Testplan deel A"))

    # ---- T-69
    def test_T69_extra_koppeling_naar_taak_zonder_item_id(self):
        taken = [taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=("a",))),
                 taak("PROJ-12", "S1-2 – b", export_item("S1-2", afh=("S1-1",), bestanden=("b",)), geb=["PROJ-11", "PROJ-20"]),
                 taak("PROJ-20", "Herstel feature 1", "geen plan", cat="indeterminate")]
        res, code = self.graaf_export(taken)
        self.assertEqual((res["uitkomst"], code), ("geldig", 0), res["fouten"])
        self.assertEqual(res["wacht_op"]["PROJ-12"], ["PROJ-11", "PROJ-20"])
        # kring via de hersteltaak
        taken[2] = taak("PROJ-20", "Herstel feature 1", "geen plan", geb=["PROJ-12"])
        res, code = self.graaf_export(taken)
        self.assertEqual(code, 1)
        self.assertTrue(self.heeft(res, "fouten", "kring"))
        self.assertFalse(self.heeft(res, "fouten", "tekst_koppeling"))

    def test_T69_extra_koppeling_naar_planitem_en_ontbrekende_blijven_bevinding(self):
        taken = [taak("PROJ-11", "S1-1 – a", export_item("S1-1", bestanden=("a",))),
                 taak("PROJ-12", "S1-2 – b", export_item("S1-2", bestanden=("b",)), geb=["PROJ-11"]),
                 ]
        res, _ = self.graaf_export(taken)
        self.assertTrue(self.heeft(res, "fouten", "tekst_koppeling"))  # extra koppeling naar planitem
        taken[1] = taak("PROJ-12", "S1-2 – b", export_item("S1-2", afh=("S1-1",), bestanden=("b",)), geb=["PROJ-20"])
        taken.append(taak("PROJ-20", "Herstel feature 1", "geen plan"))
        res, _ = self.graaf_export(taken)
        self.assertTrue(self.heeft(res, "fouten", "tekst_koppeling"))  # S1-1 ontbreekt als koppeling


if __name__ == "__main__":
    unittest.main(verbosity=1)
