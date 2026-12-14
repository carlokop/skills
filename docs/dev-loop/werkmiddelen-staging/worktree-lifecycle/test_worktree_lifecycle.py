"""Tests voor worktree-lifecycle in een tijdelijke repo onder b7-test/.
Draaien: python3 -I test_worktree_lifecycle.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "worktree-lifecycle.py")
BASIS = "/tmp/claude-1000/s/316619842134/scratchpad/b7-test"
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def schrijf(pad, tekst=""):
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w") as f:
        f.write(tekst)


def run(*a):
    r = subprocess.run([sys.executable, "-I", SCRIPT, *a], env=ENV, capture_output=True, text=True)
    return r.returncode, json.loads(r.stdout)


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.main = os.path.join(self.d, "main")
        os.makedirs(self.main)
        git(self.main, "init", "-q", "-b", "main")
        schrijf(os.path.join(self.main, "a.txt"), "a")
        git(self.main, "add", ".")
        git(self.main, "commit", "-qm", "init")
        self.wt = os.path.join(self.d, "wt")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def negeer_devloop(self):
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".devloop/\n")

    def maak(self, branch="feat/12-login"):
        return run("maak", "--repo", self.main, "--branch", branch, "--pad", self.wt)

    def test_maak_vanaf_default_en_weigert_dubbel(self):
        rc, o = self.maak()
        self.assertEqual(rc, 0)
        self.assertEqual(o["basis"], git(self.main, "rev-parse", "main"))
        self.assertEqual(git(self.wt, "rev-parse", "--abbrev-ref", "HEAD"), "feat/12-login")
        self.assertEqual(self.maak()[0], 1)  # pad bestaat
        self.assertEqual(run("maak", "--repo", self.main, "--branch", "feat/12-login", "--pad", self.wt + "2")[0], 1)
        self.assertEqual(run("maak", "--repo", self.main, "--branch", "main", "--pad", self.wt + "3")[0], 1)
        self.assertEqual(run("maak", "--repo", self.main, "--branch=-x", "--pad", self.wt + "4")[0], 2)

    def test_ignore_voorstel(self):
        rc, o = run("ignore-voorstel", "--repo", self.main)
        self.assertFalse(o["al_genegeerd"])
        self.assertEqual({v["optie"] for v in o["voorstel"]}, {"gitignore", "info-exclude"})
        self.assertFalse((os.path.exists(os.path.join(self.main, ".gitignore"))))  # niets toegepast
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".devloop/\n")
        self.assertTrue(run("ignore-voorstel", "--repo", self.main)[1]["al_genegeerd"])

    def test_opruim_schoon_met_archief_en_genegeerde_devloop(self):
        self.maak()
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".devloop/\n")
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        arch = os.path.join(self.main, ".devloop", "archief")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch, "--branch-verwijderen")
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertTrue(os.path.exists(os.path.join(arch, "feat_12-login", "f", "r.md")))
        self.assertTrue(o["branch_verwijderd"])

    def test_opruim_weigert_dirty(self):
        self.maak()
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt)
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(os.path.join(self.wt, "los.txt")))
        os.remove(os.path.join(self.wt, "los.txt"))
        schrijf(os.path.join(self.wt, "a.txt"), "gewijzigd")
        self.assertEqual(run("opruim", "--repo", self.main, "--pad", self.wt)[0], 1)
        self.assertTrue(os.path.exists(self.wt))

    def test_opruim_weigert_overschrijven_archief(self):
        self.maak()
        arch = os.path.join(self.d, "archief")
        os.makedirs(os.path.join(arch, "feat_12-login"))
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch)
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(self.wt))

    # ---- herstel na Sentinel-review (P2-7, P2-8)

    def test_opruim_zonder_archief_weigert_als_devloop_bestaat(self):
        self.maak()
        self.negeer_devloop()
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt)
        self.assertEqual(rc, 1)
        self.assertIn("--archief", o["reden"])
        self.assertTrue(os.path.exists(os.path.join(self.wt, ".devloop", "f", "r.md")))  # rapport niet gewist
        self.assertEqual(run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", os.path.join(self.d, "arch"))[0], 0)

    def test_default_die_als_git_optie_gelezen_kan_worden_wordt_geweigerd(self):
        for d in ("-x", "--output=/dev/null", "a..b"):
            rc, _ = run("maak", "--repo", self.main, "--branch", "feat/z", "--pad", self.wt, "--default=" + d)
            self.assertEqual(rc, 2, d)
            self.assertFalse(os.path.exists(self.wt))

    # ---- tweede review (P2-F, P2-G)

    def test_devloop_als_symlink_wordt_niet_gekopieerd(self):
        self.maak()
        self.negeer_devloop()
        geheim = os.path.join(self.d, "geheim")
        schrijf(os.path.join(geheim, "id_test"), "PRIVESLEUTEL")
        os.symlink(geheim, os.path.join(self.wt, ".devloop"))
        arch = os.path.join(self.d, "arch")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(arch), "er is toch iets gearchiveerd")
        self.assertTrue(os.path.exists(self.wt))
        os.remove(os.path.join(self.wt, ".devloop"))
        os.symlink("/", os.path.join(self.wt, ".devloop"))  # zou anders over het hele bestandssysteem lopen
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(arch))

    def _filter(self, repo):
        marker = os.path.join(self.d, "filter-gedraaid")
        script = os.path.join(self.d, "f.sh")
        schrijf(script, f"#!/bin/sh\ntouch {marker}\ncat\n")
        os.chmod(script, 0o755)
        schrijf(os.path.join(repo, ".gitattributes"), "a.txt filter=x\n")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "attr")
        git(repo, "config", "filter.x.clean", script)
        schrijf(os.path.join(repo, "a.txt"), "b")  # zelfde grootte, andere inhoud
        os.utime(os.path.join(repo, "a.txt"), (time.time() + 60, time.time() + 60))
        git(repo, "status")  # controle: zonder bescherming draait het filter wel
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        git(repo, "checkout", "--", "a.txt")
        return marker

    def test_filter_in_repo_config_wordt_niet_uitgevoerd(self):
        marker = self._filter(self.main)
        rc, o = self.maak()
        self.assertEqual(rc, 1, o)
        self.assertIn("filter.x.clean", " ".join(o["sleutels"]))
        self.assertFalse(os.path.exists(self.wt))
        git(self.main, "config", "--unset", "filter.x.clean")
        self.assertEqual(self.maak()[0], 0)
        git(self.main, "config", "filter.x.clean", "/bin/true")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt)
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")

    def test_opruim_zonder_devloop_hoeft_geen_archief(self):
        self.maak()
        self.assertEqual(run("opruim", "--repo", self.main, "--pad", self.wt)[0], 0)

    def test_archief_volgt_geen_symlinks(self):
        self.maak()
        self.negeer_devloop()
        geheim = os.path.join(self.d, "geheim.txt")
        schrijf(geheim, "GEHEIM")
        os.makedirs(os.path.join(self.wt, ".devloop", "f"))
        os.symlink(geheim, os.path.join(self.wt, ".devloop", "f", "link.md"))
        os.symlink(self.d, os.path.join(self.wt, ".devloop", "f", "maplink"))
        arch = os.path.join(self.d, "arch")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch)
        self.assertEqual(rc, 0, o)
        kopie = os.path.join(arch, "feat_12-login", "f")
        self.assertTrue(os.path.islink(os.path.join(kopie, "link.md")))
        self.assertTrue(os.path.islink(os.path.join(kopie, "maplink")))
        for d, _, fs in os.walk(arch):  # de inhoud van het doel is nergens als gewoon bestand gekopieerd
            for f in fs:
                self.assertFalse(not os.path.islink(os.path.join(d, f)) and "GEHEIM" in open(os.path.join(d, f)).read())

    def test_geen_archief_na_geweigerde_verwijdering(self):
        self.maak()
        self.negeer_devloop()
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        git(self.main, "worktree", "lock", self.wt)
        arch = os.path.join(self.d, "arch")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--archief", arch)
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(self.wt))
        self.assertFalse(os.path.exists(os.path.join(arch, "feat_12-login")), "archief is blijven staan")

    def test_core_fsmonitor_en_hooks_worden_niet_uitgevoerd(self):
        marker = os.path.join(self.d, "gedraaid")
        script = os.path.join(self.d, "x.sh")
        schrijf(script, f"#!/bin/sh\ntouch {marker}\nprintf ''\n")
        os.chmod(script, 0o755)
        git(self.main, "config", "core.fsmonitor", script)
        git(self.main, "status")  # controle: zonder bescherming draait het wel
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        self.assertEqual(self.maak()[0], 1)  # core.fsmonitor in de repo-config: geweigerd (P2-G)
        git(self.main, "config", "--unset", "core.fsmonitor")
        hook = os.path.join(self.main, ".git", "hooks", "post-checkout")
        schrijf(hook, f"#!/bin/sh\ntouch {marker}\n")
        os.chmod(hook, 0o755)
        self.assertEqual(self.maak()[0], 0)
        self.assertEqual(run("opruim", "--repo", self.main, "--pad", self.wt)[0], 0)
        self.assertFalse(os.path.exists(marker), "fsmonitor of hook is uitgevoerd")

    def test_branch_met_ongemergde_commit_blijft(self):
        self.maak()
        schrijf(os.path.join(self.wt, "n.txt"), "n")
        git(self.wt, "add", "n.txt")
        git(self.wt, "commit", "-qm", "n")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.wt, "--branch-verwijderen")
        self.assertEqual(rc, 0)
        self.assertFalse(o["branch_verwijderd"])
        git(self.main, "rev-parse", "refs/heads/feat/12-login")  # bestaat nog

    def test_installeer_voorstel_voert_niets_uit(self):
        schrijf(os.path.join(self.d, "p", "package.json"), "{}")
        rc, o = run("installeer-voorstel", "--pad", os.path.join(self.d, "p"))
        self.assertEqual(o["voorstel"], [])
        schrijf(os.path.join(self.d, "p", "package-lock.json"), "{}")
        rc, o = run("installeer-voorstel", "--pad", os.path.join(self.d, "p"))
        self.assertEqual(o["voorstel"], ["npm ci --ignore-scripts"])
        self.assertFalse(o["uitgevoerd"])
        self.assertFalse(os.path.exists(os.path.join(self.d, "p", "node_modules")))
        schrijf(os.path.join(self.d, "q", "src", "packages.lock.json"), "{}")
        o = run("installeer-voorstel", "--pad", os.path.join(self.d, "q"))[1]
        self.assertEqual(o["voorstel"], ["dotnet restore --locked-mode"])


if __name__ == "__main__":
    unittest.main(warnings="ignore")
