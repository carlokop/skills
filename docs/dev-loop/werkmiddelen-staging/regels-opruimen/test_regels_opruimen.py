"""Tests voor regels-opruimen, in een tijdelijke map (DEVLOOP_TESTMAP, anders de tijdelijke map van het systeem).
Draaien: python3 -I test_regels_opruimen.py"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "regels-opruimen.py")
BASIS = os.environ.get("DEVLOOP_TESTMAP") or os.path.join(tempfile.gettempdir(), "regels-opruimen-test")


def lees(pad, modus="rb"):
    with open(pad, modus) as f:
        return f.read()


def regels(feature, worktree):
    return {"versie": 1, "feature": feature, "hoofdcheckout": "/x/repo", "worktree": worktree,
            "verdictmap": "docs/architecture/verdicts", "testmappen": ["tests"], "actief": True,
            "hoofdsessie_verboden": [], "agents": {"neo": {"rol": "neo"}}}


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.rm = os.path.join(self.d, "regels")
        self.pm = os.path.join(self.rm, "proj")
        os.makedirs(self.pm)
        self.weg = os.path.join(self.d, "wt-bestaat-niet")
        self.leeft = os.path.join(self.d, "wt-leeft")
        os.makedirs(self.leeft)

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def maak(self, feature, worktree=None, tekst=None, project="proj"):
        pad = os.path.join(self.rm, project, feature + ".json")
        os.makedirs(os.path.dirname(pad), exist_ok=True)
        with open(pad, "w") as f:
            f.write(tekst if tekst is not None else json.dumps(regels(feature, worktree or self.weg)))
        return pad

    def run_(self, *a, project="proj", regelmap=None):
        r = subprocess.run([sys.executable, "-I", SCRIPT, "--regelmap", regelmap or self.rm, "--project", project, *a],
                           capture_output=True, text=True)
        try:
            return r.returncode, json.loads(r.stdout)
        except ValueError:
            return r.returncode, {"stderr": r.stderr}

    def momentopname(self):
        out = {}
        for w, _, fs in os.walk(self.d):
            for f in fs:
                p = os.path.join(w, f)
                out[p] = None if os.path.islink(p) else lees(p)
        return out

    # dry-run en lopend
    def test_dry_run_verandert_niets(self):
        self.maak("f1")
        voor = self.momentopname()
        c, o = self.run_("--feature", "f1", "--reden", "afgerond")
        self.assertEqual(c, 0)
        self.assertEqual(o["resultaat"], "DRY-RUN")
        self.assertEqual(voor, self.momentopname())
        self.assertFalse(os.path.exists(os.path.join(self.rm, "archief")))

    def test_lopende_feature_niet_geraakt(self):
        pad = self.maak("f1", worktree=self.leeft)
        voor = self.momentopname()
        for extra in ([], ["--toepassen"]):
            c, o = self.run_("--feature", "f1", "--reden", "afgerond", *extra)
            self.assertEqual(c, 1)
            self.assertIn("worktree bestaat nog", o["reden"])
        self.assertTrue(os.path.exists(pad))
        self.assertEqual(voor, self.momentopname())

    def test_zonder_expliciete_feature_en_reden_niets(self):
        pad = self.maak("f1")
        c, _ = self.run_("--toepassen")
        self.assertEqual(c, 2)
        c, _ = self.run_("--feature", "f1", "--toepassen")
        self.assertEqual(c, 2)
        c, _ = self.run_("--feature", "f1", "--reden", "gewoon", "--toepassen")
        self.assertEqual(c, 2)
        self.assertTrue(os.path.exists(pad))

    def test_andere_features_blijven_staan(self):
        a = self.maak("f1")
        b = self.maak("f2", worktree=self.leeft)
        c, _ = self.run_("--feature", "f1", "--reden", "verlaten", "--toepassen")
        self.assertEqual(c, 0)
        self.assertFalse(os.path.exists(a))
        self.assertTrue(os.path.exists(b))

    # padveiligheid
    def test_symlink_naar_buiten_geweigerd(self):
        buiten = os.path.join(self.d, "buiten.json")
        with open(buiten, "w") as f:
            json.dump(regels("f1", self.weg), f)
        os.symlink(buiten, os.path.join(self.pm, "f1.json"))
        c, o = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(buiten))
        self.assertTrue(os.path.islink(os.path.join(self.pm, "f1.json")))

    def test_symlink_als_projectmap_geweigerd(self):
        echt = os.path.join(self.d, "elders")
        os.makedirs(echt)
        with open(os.path.join(echt, "f1.json"), "w") as f:
            json.dump(regels("f1", self.weg), f)
        os.symlink(echt, os.path.join(self.rm, "link"))
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen", project="link")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(os.path.join(echt, "f1.json")))

    def test_symlink_als_archiefmap_geweigerd(self):
        pad = self.maak("f1")
        elders = os.path.join(self.d, "elders")
        os.makedirs(elders)
        os.symlink(elders, os.path.join(self.rm, "archief"))
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(pad))
        self.assertEqual(os.listdir(elders), [])

    def test_hardlink_geweigerd(self):
        pad = self.maak("f1")
        os.link(pad, os.path.join(self.d, "tweede"))
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(pad))

    def test_pad_omleiding_met_punten_geweigerd(self):
        self.maak("f1")
        for naam in ("../proj/f1", "..", "a/../f1", "/etc/passwd", "f1/", "f1.json"):
            c, _ = self.run_("--feature", naam, "--reden", "afgerond", "--toepassen")
            self.assertEqual(c, 1, naam)
        for proj in ("..", "../regels/proj", "proj/.."):
            c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen", project=proj)
            self.assertEqual(c, 1, proj)
        self.assertTrue(os.path.exists(os.path.join(self.pm, "f1.json")))

    def test_bestand_buiten_regelmap_blijft(self):
        buiten = os.path.join(self.d, "f9.json")
        with open(buiten, "w") as f:
            json.dump(regels("f9", self.weg), f)
        c, _ = self.run_("--feature", "../f9", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(buiten))

    # naam en schema
    def test_verkeerd_schema_geweigerd(self):
        gevallen = {
            "kapot": "{niet json",
            "lijst": "[1]",
            "versie": json.dumps(dict(regels("versie", self.weg), versie=2)),
            "andere": json.dumps(regels("iets-anders", self.weg)),
            "geenwt": json.dumps({k: v for k, v in regels("geenwt", self.weg).items() if k != "worktree"}),
            "geenagents": json.dumps({k: v for k, v in regels("geenagents", self.weg).items() if k != "agents"}),
            "wtgetal": json.dumps(dict(regels("wtgetal", self.weg), worktree=5)),
        }
        for feature, tekst in gevallen.items():
            pad = self.maak(feature, tekst=tekst)
            c, _ = self.run_("--feature", feature, "--reden", "afgerond", "--toepassen")
            self.assertEqual(c, 1, feature)
            self.assertTrue(os.path.exists(pad), feature)
        self.assertFalse(os.path.exists(os.path.join(self.rm, "archief")))

    def test_verkeerde_naam_andere_extensie_geweigerd(self):
        pad = os.path.join(self.pm, "f1.txt")
        with open(pad, "w") as f:
            json.dump(regels("f1.txt", self.weg), f)
        c, _ = self.run_("--feature", "f1.txt", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(pad))

    def test_ontbrekend_regelbestand(self):
        c, _ = self.run_("--feature", "bestaatniet", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 1)

    # archiveren en herstellen
    def test_archiveren_werkt_en_herstellen_lukt(self):
        pad = self.maak("f1")
        orig = lees(pad)
        c, o = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen")
        self.assertEqual(c, 0)
        self.assertEqual(o["resultaat"], "OPGERUIMD")
        self.assertFalse(os.path.exists(pad))
        kopie = o["archiefkopie"]
        self.assertTrue(os.path.dirname(kopie) == os.path.join(os.path.realpath(self.rm), "archief"))
        self.assertEqual(lees(kopie), orig)
        self.assertEqual(o["sha256"], hashlib.sha256(orig).hexdigest())
        shutil.copyfile(kopie, pad)  # handmatig herstel
        self.assertEqual(lees(pad), orig)
        # en het hersteld bestand is weer een geldig regelbestand voor een nieuwe dry-run
        c, o = self.run_("--feature", "f1", "--reden", "afgerond")
        self.assertEqual(c, 0)

    def test_archief_is_veilig_voor_de_padhook(self):
        self.maak("f1")
        c, o = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen")
        arch = os.path.join(self.rm, "archief")
        for n in os.listdir(arch):
            self.assertFalse(n.endswith(".json"), n)  # de hook leest .json als regelbestand
            self.assertFalse(os.path.isdir(os.path.join(arch, n)), n)  # geen map in een projectmap

    def test_logregel_events_conventie(self):
        self.maak("f1")
        c, o = self.run_("--feature", "f1", "--reden", "verlaten", "--toepassen")
        regels_ = lees(os.path.join(self.rm, "archief", "events.jsonl"), "r").splitlines()
        self.assertEqual(len(regels_), 1)
        e = json.loads(regels_[0])
        for k in ("ts", "feature", "taak", "stap", "agent", "actie", "verwijzing", "resultaat", "sha256"):
            self.assertIn(k, e)
        self.assertEqual(e["feature"], "f1")
        self.assertIn("verlaten", e["actie"])
        self.assertEqual(e["sha256"], o["sha256"])

    def test_eigen_events_pad(self):
        self.maak("f1")
        ev = os.path.join(self.d, "events.jsonl")
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen", "--events", ev)
        self.assertEqual(c, 0)
        self.assertEqual(len(lees(ev, "r").splitlines()), 1)

    def test_events_verkeerde_naam_geweigerd(self):
        pad = self.maak("f1")
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen", "--events", os.path.join(self.d, "x.txt"))
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(pad))

    def test_events_symlink_geweigerd_origineel_blijft(self):
        pad = self.maak("f1")
        doel = os.path.join(self.d, "doel.txt")
        open(doel, "w").close()
        os.symlink(doel, os.path.join(self.d, "events.jsonl"))
        c, _ = self.run_("--feature", "f1", "--reden", "afgerond", "--toepassen", "--events", os.path.join(self.d, "events.jsonl"))
        self.assertEqual(c, 1)
        self.assertTrue(os.path.exists(pad))
        self.assertEqual(lees(doel, "r"), "")

    # lijst
    def test_lijst_is_alleen_lezen_en_markeert_lopend(self):
        self.maak("f1")
        self.maak("f2", worktree=self.leeft)
        self.maak("f3", tekst="{kapot")
        voor = self.momentopname()
        c, o = self.run_("--lijst")
        self.assertEqual(c, 0)
        per = {i["bestand"]: i for i in o["regelbestanden"]}
        self.assertTrue(per["f1.json"]["aanraakbaar"])
        self.assertFalse(per["f2.json"]["aanraakbaar"])
        self.assertFalse(per["f3.json"]["geldig"])
        self.assertEqual(voor, self.momentopname())


if __name__ == "__main__":
    unittest.main(verbosity=1)
