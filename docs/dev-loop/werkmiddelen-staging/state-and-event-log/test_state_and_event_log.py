"""Tests voor state-and-event-log in een tijdelijke map/repo onder b7-test/.
Draaien: python3 -I test_state_and_event_log.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "state-and-event-log.py")
BASIS = "/tmp/claude-1000/s/316619842134/scratchpad/b7-test"
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.repo = os.path.join(self.d, "repo")
        os.makedirs(self.repo)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "commit", "-q", "--allow-empty", "-m", "init")
        self.dir = os.path.join(self.repo, ".devloop")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def run_(self, *a):
        r = subprocess.run([sys.executable, "-I", SCRIPT, "--dir", self.dir, *a], env=ENV, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def init(self):
        return self.run_("init", "--feature", "feat/12-login", "--branch", "feat/12-login",
                         "--worktree", os.path.join(self.d, "wt"), "--basis", "abc")

    def events(self):
        return [json.loads(r) for r in open(os.path.join(self.dir, "events.jsonl")).read().splitlines()]

    def test_init_en_niet_overschrijven(self):
        self.assertEqual(self.init()[0], 0)
        st = json.load(open(os.path.join(self.dir, "state.json")))
        for veld in ("feature", "branch", "worktree", "modus", "laatste_stap", "taken"):
            self.assertIn(veld, st)
        self.assertEqual(self.init()[0], 1)

    def test_zet_stap_en_events(self):
        self.init()
        self.run_("zet", "--taak", "T1", "--stap", "bouw", "--act", "ACT-22.3", "--variant", "neo", "--laatste-commit", "abc")
        rc, o = self.run_("zet", "--taak", "T1", "--stap", "klaar", "--wacht-op", "")
        st = json.load(open(os.path.join(self.dir, "state.json")))
        t = st["taken"][0]
        self.assertEqual((t["id"], t["stap"], t["variant"], t["laatste_commit"], st["laatste_stap"]), ("T1", "klaar", "neo", "abc", "ACT-22.3"))
        ev = self.events()
        self.assertEqual(len(ev), 3)
        for veld in ("ts", "feature", "taak", "stap", "agent", "actie", "verwijzing", "resultaat", "sha256"):
            self.assertIn(veld, ev[-1])

    def test_events_append_only(self):
        self.init()
        for i in range(3):
            self.run_("event", "--taak", "T1", "--stap", "s", "--agent", "sentinel", "--actie", f"a{i}", "--sha256", "f" * 64)
        self.assertEqual([e["actie"] for e in self.events()], ["feature-start", "a0", "a1", "a2"])

    def test_rondes_maximaal_drie_herstelrondes(self):
        self.init()
        self.run_("zet", "--taak", "T1", "--stap", "bouw")
        uitslagen = [self.run_("ronde", "--taak", "T1") for _ in range(4)]
        self.assertEqual([u[0] for u in uitslagen], [0, 0, 0, 1])
        self.assertEqual(uitslagen[2][1]["variant_advies"], "neo-diep")  # ronde 3 herstel = ronde 4
        self.assertEqual(uitslagen[3][1]["uitslag"], "ESCALATIE")

    def test_herplanning_telt_niet_als_ronde_en_escaleert_bij_drie(self):
        self.init()
        self.run_("zet", "--taak", "T1", "--stap", "bouw")
        r = [self.run_("herplan", "--taak", "T1", "--reden", "time-out") for _ in range(3)]
        self.assertEqual([x[0] for x in r], [0, 0, 1])
        self.assertEqual(r[2][1]["ronde"], 1)

    def test_hervat_leest_en_wijzigt_niets(self):
        self.init()
        os.makedirs(os.path.join(self.d, "wt"))
        # worktree = echte repo met lock en rebase-map
        wt = os.path.join(self.d, "wt")
        git(wt, "init", "-q", "-b", "x")
        open(os.path.join(wt, ".git", "index.lock"), "w").close()
        os.makedirs(os.path.join(wt, ".git", "rebase-merge"))
        voor = open(os.path.join(self.dir, "state.json")).read()
        rc, o = self.run_("hervat")
        self.assertTrue(o["git"]["index_lock"] and o["git"]["rebase_bezig"])
        self.assertEqual(len(o["voorgestelde_acties"]), 2)
        self.assertEqual(open(os.path.join(self.dir, "state.json")).read(), voor)
        self.assertTrue(os.path.exists(os.path.join(wt, ".git", "index.lock")))

    def test_trailer_gevonden(self):
        git(self.repo, "commit", "-q", "--allow-empty", "-m", "feat: x\n\nTaak: F1-001\nStap: bouw")
        self.assertTrue(self.run_("trailer-gevonden", "--repo", self.repo, "--taak", "F1-001", "--stap", "bouw")[1]["gevonden"])
        self.assertFalse(self.run_("trailer-gevonden", "--repo", self.repo, "--taak", "F1-001", "--stap", "review")[1]["gevonden"])
        self.assertFalse(self.run_("trailer-gevonden", "--repo", self.repo, "--taak", "F1-00", "--stap", "bouw")[1]["gevonden"])

    def test_status_md_maximaal_25_regels(self):
        for i in range(40):
            bestand = "state.json" if i == 0 else f"state-{i}.json"
            r = subprocess.run([sys.executable, "-I", SCRIPT, "--dir", self.dir, "--bestand", bestand, "init", "--feature", f"feat/{i}",
                                "--branch", f"feat/{i}", "--worktree", "/x", "--basis", "a"], env=ENV, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)
        self.run_("zet", "--taak", "T1", "--stap", "review", "--wacht-op", "besluit planafwijking")
        os.makedirs(os.path.join(self.dir, "inbox"))
        with open(os.path.join(self.dir, "inbox", "INB-001.md"), "w") as f:
            f.write("---\nstatus: open\n---\n")
        rc, o = self.run_("status-md")
        tekst = open(os.path.join(self.dir, "STATUS.md"), encoding="utf-8").read()
        self.assertLessEqual(len(tekst.splitlines()), 25)
        self.assertTrue(tekst.startswith("Wacht op jou: 1 "))
        self.assertIn("regels meer niet getoond", tekst)
        self.assertIn("besluit planafwijking", tekst)

    def test_status_md_klein(self):
        self.init()
        self.run_("zet", "--taak", "T1", "--stap", "klaar")
        self.run_("zet", "--taak", "T2", "--stap", "review")
        self.run_("status-md")
        tekst = open(os.path.join(self.dir, "STATUS.md"), encoding="utf-8").read()
        self.assertIn("1/2", tekst)
        self.assertIn("review T2", tekst)

    # ---- herstel na Sentinel-review (P2-7, P3)

    def test_status_open_alleen_in_het_kopblok(self):
        self.init()
        os.makedirs(os.path.join(self.dir, "inbox"))
        inb = os.path.join(self.dir, "inbox")
        open(os.path.join(inb, "INB-001.md"), "w").write('---\ntitel: "pas op: status: open hier"\nstatus: beantwoord\n---\ntekst status: open\n')
        open(os.path.join(inb, "INB-002.md"), "w").write("---\nstatus: open\n---\n")
        open(os.path.join(inb, "INB-003.md"), "w").write("geen kop, status: open\n")
        open(os.path.join(inb, "INB-004.md"), "w").write("---\nstatus: aanname\n---\n")
        self.run_("status-md")
        tekst = open(os.path.join(self.dir, "STATUS.md"), encoding="utf-8").read()
        self.assertTrue(tekst.startswith("Wacht op jou: 1 "), tekst)
        self.assertIn("Aannames (open): 1", tekst)

    def test_bestand_buiten_dir_wordt_geweigerd(self):
        for naam in ("../x.json", "sub/x.json", "/tmp/x.json", ".json", "x.txt"):
            r = subprocess.run([sys.executable, "-I", SCRIPT, "--dir", self.dir, "--bestand", naam, "init", "--feature", "f",
                                "--branch", "b", "--worktree", "/x", "--basis", "a"], env=ENV, capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, naam)
        self.assertFalse(os.path.exists(os.path.join(self.repo, "x.json")))

    def test_symlink_naar_buiten_dir_wordt_geweigerd(self):
        self.init()
        buiten = os.path.join(self.d, "buiten.md")
        open(buiten, "w").write("origineel")
        os.symlink(buiten, os.path.join(self.dir, "STATUS.md"))
        rc, o = self.run_("status-md")
        self.assertEqual(rc, 2)
        self.assertEqual(open(buiten).read(), "origineel")

    def test_hervat_voert_core_fsmonitor_niet_uit(self):
        self.init()
        wt = os.path.join(self.d, "wt")
        os.makedirs(wt)
        git(wt, "init", "-q", "-b", "x")
        marker = os.path.join(self.d, "gedraaid")
        script = os.path.join(self.d, "x.sh")
        open(script, "w").write(f"#!/bin/sh\ntouch {marker}\nprintf ''\n")
        os.chmod(script, 0o755)
        git(wt, "config", "core.fsmonitor", script)
        git(wt, "status")
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        self.run_("hervat")
        self.assertFalse(os.path.exists(marker))

    # ---- tweede review (P2-G, P3-H)

    def test_hervat_voert_filter_uit_repo_config_niet_uit(self):
        self.init()
        wt = os.path.join(self.d, "wt")
        os.makedirs(wt)
        git(wt, "init", "-q", "-b", "x")
        marker = os.path.join(self.d, "filter-gedraaid")
        script = os.path.join(self.d, "f.sh")
        open(script, "w").write(f"#!/bin/sh\ntouch {marker}\ncat\n")
        os.chmod(script, 0o755)
        open(os.path.join(wt, ".gitattributes"), "w").write("a.txt filter=x\n")
        open(os.path.join(wt, "a.txt"), "w").write("a")
        git(wt, "add", ".")
        git(wt, "commit", "-qm", "c")
        git(wt, "config", "filter.x.clean", script)
        open(os.path.join(wt, "a.txt"), "w").write("b")
        os.utime(os.path.join(wt, "a.txt"), (time.time() + 60, time.time() + 60))
        git(wt, "status")
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        rc, o = self.run_("hervat")
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")
        self.assertIn("filter.x.clean", o["git"]["riskante_config"])

    def test_tmp_en_status_symlinks_schrijven_niet_door(self):
        self.init()
        binnen = os.path.join(self.dir, "slachtoffer.txt")
        buiten = os.path.join(self.d, "buiten.txt")
        for p in (binnen, buiten):
            open(p, "w").write("origineel")
        os.symlink(buiten, os.path.join(self.dir, "state.json.tmp"))
        os.symlink(binnen, os.path.join(self.dir, "STATUS.md"))
        self.assertEqual(self.run_("zet", "--taak", "T1", "--stap", "bouw")[0], 0)
        self.assertEqual(self.run_("status-md")[0], 0)
        self.assertEqual(open(buiten).read(), "origineel")
        self.assertEqual(open(binnen).read(), "origineel")
        self.assertFalse(os.path.islink(os.path.join(self.dir, "STATUS.md")))
        self.assertFalse(os.path.islink(os.path.join(self.dir, "state.json")))

    def test_events_symlink_binnen_dir_wordt_geweigerd(self):
        self.init()
        binnen = os.path.join(self.dir, "slachtoffer.txt")
        open(binnen, "w").write("origineel")
        os.remove(os.path.join(self.dir, "events.jsonl"))
        os.symlink(binnen, os.path.join(self.dir, "events.jsonl"))
        rc, o = self.run_("event", "--taak", "T", "--stap", "s", "--agent", "a", "--actie", "x")
        self.assertNotEqual(rc, 0)
        self.assertEqual(open(binnen).read(), "origineel")

    def test_zonder_init_is_invoerfout(self):
        self.assertEqual(self.run_("zet", "--taak", "T1")[0], 2)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
