"""Tests voor decision-inbox in een tijdelijke map onder b7-test/.
Draaien: python3 -I test_decision_inbox.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "decision-inbox.py")
BASIS = "/tmp/claude-1000/s/316619842134/scratchpad/b7-test"


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.dir = os.path.join(self.d, ".devloop")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def run_(self, *a):
        r = subprocess.run([sys.executable, "-I", SCRIPT, "--dir", self.dir, *a], capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def nieuw(self, *extra, type="PR klaar"):
        return self.run_("nieuw", "--type", type, "--titel", "Feature 12 klaar", "--context", "CI groen",
                         "--aanbeveling", "mergen", "--optie", "A: mergen, omkeerbaar via revert",
                         "--optie", "B: wijzigen, kost een ronde", *extra)

    def test_nieuw_item_schema_en_bestand(self):
        rc, o = self.nieuw("--taak", "T1", "--standaard", "niets doen")
        self.assertEqual((rc, o["id"]), (0, "INB-001"))
        tekst = open(o["bestand"], encoding="utf-8").read()
        for deel in ('type: "PR klaar"', "status: open", "urgentie: geel", "Aanbevolen keuze: mergen",
                     "Opties en gevolgen:", "- A: mergen", "Standaardantwoord als je niet reageert: niets doen"):
            self.assertIn(deel, tekst)
        self.assertEqual(self.nieuw()[1]["id"], "INB-002")

    def test_regels_geweigerd(self):
        self.assertEqual(self.run_("nieuw", "--type", "PR klaar", "--titel", "x", "--context", "c", "--aanbeveling", " ",
                                   "--optie", "A", "--optie", "B")[0], 1)       # geen aanbeveling
        self.assertEqual(self.run_("nieuw", "--type", "PR klaar", "--titel", "x", "--context", "c",
                                   "--aanbeveling", "ja", "--optie", "A")[0], 1)  # een optie
        self.assertEqual(self.nieuw("--standaard", "ja", "--risicovol")[0], 1)
        self.assertEqual(self.nieuw("--standaard", "ja", type="modelkeuze")[0], 1)
        self.assertEqual(self.nieuw(type="onbekend")[0], 2)
        self.assertEqual(self.nieuw(type="vragenpakket")[0], 1)
        self.assertFalse(os.path.isdir(os.path.join(self.dir, "inbox")) and os.listdir(os.path.join(self.dir, "inbox")))

    def test_een_open_backlog_verzoek_tegelijk(self):
        self.assertEqual(self.nieuw(type="backlog bijna leeg")[0], 0)
        self.assertEqual(self.nieuw(type="backlog bijna leeg")[0], 1)
        self.run_("beantwoord", "--id", "INB-001", "--antwoord", "nieuw plan")
        self.assertEqual(self.nieuw(type="backlog bijna leeg")[0], 0)

    def test_rood_en_blokkerend_onderbreekt(self):
        o = self.nieuw("--urgentie", "rood", "--blokkerend", type="escalatie")[1]
        self.assertTrue(o["onderbreekt_actief"])
        self.assertFalse(self.nieuw("--urgentie", "rood", type="escalatie")[1]["onderbreekt_actief"])
        self.assertFalse(self.nieuw("--blokkerend")[1]["onderbreekt_actief"])

    def vragen(self, lijst):
        p = os.path.join(self.d, "v.json")
        json.dump(lijst, open(p, "w"))
        return self.run_("pakket", "--plan", "slice-2", "--vragen", p)

    def test_vragenpakket(self):
        v = {"vraag": "Het gaat om de keuze van het logformaat.", "waarom": "bouwer wacht", "standaard": "JSON", "blokkerend": True}
        rc, o = self.vragen([v])
        self.assertEqual((rc, o["vragen"]), (0, 1))
        self.assertIn("Standaardantwoord: JSON", open(o["bestand"], encoding="utf-8").read())
        self.assertEqual(self.vragen([v] * 7)[0], 1)                                  # budget 6
        self.assertEqual(self.vragen([dict(v, vraag="Welk formaat?")])[0], 1)         # zonder "Het gaat om"
        self.assertEqual(self.vragen([dict(v, risicovol=True)])[0], 1)                # standaard bij risicovol
        self.assertEqual(self.vragen([dict(v, product=True)])[0], 1)                  # standaard bij productkeuze
        zonder = {"vraag": "Het gaat om het kleurenschema.", "waarom": "UI", "product": True, "risicovol": True, "blokkerend": True}
        rc, o = self.vragen([zonder])
        self.assertEqual(rc, 0)
        self.assertIn("geen (de afhankelijke taak blijft wachten)", open(o["bestand"], encoding="utf-8").read())
        self.assertEqual(self.run_("lijst", "--status", "open")[1]["items"][-1]["urgentie"], "rood")

    def test_lijst_en_beantwoord(self):
        self.nieuw()
        self.nieuw(type="release-go")
        self.assertEqual(self.run_("lijst", "--status", "open")[1]["aantal"], 2)
        rc, o = self.run_("beantwoord", "--id", "INB-001", "--antwoord", "A")
        self.assertEqual(rc, 0)
        self.assertEqual(self.run_("lijst", "--status", "open")[1]["aantal"], 1)
        self.assertEqual(self.run_("beantwoord", "--id", "INB-001", "--antwoord", "B")[0], 1)  # niet overschrijven
        self.assertEqual(self.run_("beantwoord", "--id", "INB-999", "--antwoord", "B")[0], 2)
        bestand = self.run_("lijst", "--status", "beantwoord")[1]["items"][0]["bestand"]
        self.assertIn("Antwoord (", open(bestand, encoding="utf-8").read())

    def test_titel_met_speciale_tekens(self):
        rc, o = self.run_("nieuw", "--type", "escalatie", "--titel", "../../etc: kwaad \"x\"", "--context", "c",
                          "--aanbeveling", "stop", "--optie", "A: a", "--optie", "B: b")
        self.assertEqual(rc, 0)
        self.assertTrue(os.path.realpath(o["bestand"]).startswith(os.path.realpath(self.dir)))
        self.assertEqual(self.run_("lijst")[1]["aantal"], 1)

    # ---- herstel na Sentinel-review (P3)

    def test_beantwoord_wijzigt_alleen_de_statusregel_in_het_kopblok(self):
        rc, o = self.run_("nieuw", "--type", "escalatie", "--titel", "pas op status: open in titel", "--context", "c",
                          "--aanbeveling", "stop", "--optie", "A: a", "--optie", "B: b")
        self.assertEqual(self.run_("beantwoord", "--id", o["id"], "--antwoord", "ok")[0], 0)
        na = open(o["bestand"], encoding="utf-8").read()
        kop = na.split("\n---\n")[0]
        self.assertIn("\nstatus: beantwoord", kop)
        self.assertIn("pas op status: open in titel", kop)
        self.assertEqual(self.run_("lijst", "--status", "beantwoord")[1]["aantal"], 1)

    def test_item_zonder_kop_crasht_niet(self):
        os.makedirs(os.path.join(self.dir, "inbox"))
        open(os.path.join(self.dir, "inbox", "INB-005-kapot.md"), "w").write("geen kop, status: open\n")
        open(os.path.join(self.dir, "inbox", "INB-zonder-nummer.md"), "w").write("")
        rc, o = self.run_("lijst")
        self.assertEqual((rc, o["aantal"]), (0, 2))
        self.assertEqual(self.run_("lijst", "--status", "open")[1]["aantal"], 0)
        self.assertEqual(self.nieuw()[1]["id"], "INB-006")  # nummering gaat door na het hoogste nummer
        self.assertEqual(self.nieuw(type="backlog bijna leeg")[0], 0)
        self.assertEqual(self.run_("beantwoord", "--id", "INB-005", "--antwoord", "x")[0], 1)

    # ---- tweede review (P3-H)

    def test_beantwoord_volgt_geen_symlink(self):
        os.makedirs(os.path.join(self.dir, "inbox"))
        doel = os.path.join(self.d, "doel.md")
        open(doel, "w").write("---\nstatus: open\n---\nbelangrijk\n")
        os.symlink(doel, os.path.join(self.dir, "inbox", "INB-900-x.md"))
        rc, o = self.run_("beantwoord", "--id", "INB-900", "--antwoord", "hack")
        self.assertEqual(rc, 1, o)
        self.assertEqual(open(doel).read(), "---\nstatus: open\n---\nbelangrijk\n")
        self.assertEqual(self.run_("lijst", "--status", "open")[1]["aantal"], 0)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
