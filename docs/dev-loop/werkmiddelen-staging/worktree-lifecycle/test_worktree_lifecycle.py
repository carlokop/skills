"""Tests voor worktree-lifecycle in een tijdelijke repo (tempfile.mkdtemp, achteraf opgeruimd).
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
        self.d = tempfile.mkdtemp(prefix="wtl-")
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

    # ---- CHG-208: .worktrees/<epic>, --van, --env-van

    def negeer_worktrees(self):
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".worktrees/\n")

    def feature(self, naam="feature/epic-1"):
        """Featurebranch met een eigen commit, los van main."""
        git(self.main, "branch", naam, "main")
        git(self.main, "switch", "-q", naam)
        schrijf(os.path.join(self.main, "f.txt"), "f")
        git(self.main, "add", "f.txt")
        git(self.main, "commit", "-qm", "feature")
        git(self.main, "switch", "-q", "main")
        return naam

    def maak_epic(self, epic="E-1", *extra, branch="task/1001-eerste"):
        return run("maak", "--repo", self.main, "--branch", branch, "--epic=" + epic, *extra)

    def test_maak_met_epic_gebruikt_worktrees_map_in_de_repo(self):
        self.negeer_worktrees()
        rc, o = self.maak_epic("E-1")
        self.assertEqual(rc, 0, o)
        verwacht = os.path.join(self.main, ".worktrees", "E-1")
        self.assertEqual(o["worktree"], verwacht)
        self.assertEqual(git(verwacht, "rev-parse", "--abbrev-ref", "HEAD"), "task/1001-eerste")
        self.assertEqual(git(self.main, "status", "--porcelain"), "")  # .worktrees/ is genegeerd

    def test_maak_met_epic_weigert_zonder_ignore_regel_en_schrijft_gitignore_niet(self):
        rc, o = self.maak_epic("E-1")
        self.assertEqual(rc, 1, o)
        self.assertIn(".worktrees", o["reden"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))
        self.assertFalse(os.path.exists(os.path.join(self.main, ".gitignore")))
        with open(os.path.join(self.main, ".gitignore"), "w") as f:  # via .gitignore genegeerd is ook goed
            f.write(".worktrees/\n")
        self.assertEqual(self.maak_epic("E-1")[0], 0)

    def test_maak_weigert_ongeldige_epicnamen(self):
        self.negeer_worktrees()
        for epic in ("a/b", "..", ".", "../x", "a b", "", "-x", "a..b", "e;rm", "e\\x", "é"):
            rc, o = self.maak_epic(epic)
            self.assertEqual(rc, 2, repr(epic))
            self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees")), repr(epic))

    def test_maak_vraagt_epic_of_pad_maar_niet_beide(self):
        self.negeer_worktrees()
        self.assertEqual(run("maak", "--repo", self.main, "--branch", "task/1")[0], 2)
        rc, o = run("maak", "--repo", self.main, "--branch", "task/1", "--epic", "E-1", "--pad", self.wt)
        self.assertEqual(rc, 2, o)
        self.assertFalse(os.path.exists(self.wt))

    def test_pad_blijft_een_expliciete_keuze(self):
        rc, o = run("maak", "--repo", self.main, "--branch", "task/1", "--pad", self.wt)
        self.assertEqual(rc, 0, o)  # buiten .worktrees: geen ignore-regel nodig
        self.assertEqual(o["worktree"], self.wt)

    def test_maak_met_van_vertrekt_van_de_featurebranch(self):
        self.negeer_worktrees()
        feat = self.feature()
        rc, o = self.maak_epic("E-1", "--van", feat)
        self.assertEqual(rc, 0, o)
        wt = o["worktree"]
        self.assertEqual(o["basis"], git(self.main, "rev-parse", feat))
        self.assertEqual(git(wt, "rev-parse", "HEAD"), git(self.main, "rev-parse", feat))
        self.assertTrue(os.path.exists(os.path.join(wt, "f.txt")))
        self.assertEqual(o["van"], feat)
        self.assertEqual(git(wt, "rev-parse", "--abbrev-ref", "HEAD"), "task/1001-eerste")  # niet op de featurebranch

    def test_maak_zonder_van_vertrekt_van_de_default_branch(self):
        self.negeer_worktrees()
        self.feature()
        rc, o = self.maak_epic("E-1")
        self.assertEqual(rc, 0, o)
        self.assertEqual(o["basis"], git(self.main, "rev-parse", "main"))
        self.assertFalse(os.path.exists(os.path.join(o["worktree"], "f.txt")))

    def test_maak_weigert_van_die_niet_bestaat(self):
        self.negeer_worktrees()
        rc, o = self.maak_epic("E-1", "--van", "feature/bestaat-niet")
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))
        self.assertEqual(git(self.main, "branch", "--list", "task/1001-eerste"), "")

    def test_maak_weigert_van_gelijk_aan_main_master_of_default(self):
        self.negeer_worktrees()
        git(self.main, "branch", "master", "main")
        git(self.main, "branch", "ontwikkel", "main")
        for van, extra in (("main", []), ("master", []), ("ontwikkel", ["--default", "ontwikkel"])):
            rc, o = self.maak_epic("E-1", "--van", van, *extra)
            self.assertEqual(rc, 1, (van, o))
            self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")), van)

    def test_maak_weigert_van_die_als_git_optie_gelezen_kan_worden(self):
        self.negeer_worktrees()
        for van in ("-x", "--output=/dev/null", "a..b"):
            rc, _ = self.maak_epic("E-1", "--van=" + van)
            self.assertEqual(rc, 2, van)
            self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))

    def test_uitvoer_heeft_nog_te_doen_poorten_en_testdatabase(self):
        self.negeer_worktrees()
        o = self.maak_epic("E-1")[1]
        self.assertEqual(o["nog_te_doen"], ["poorten", "testdatabase"])

    def test_ignore_voorstel_noemt_ook_worktrees(self):
        rc, o = run("ignore-voorstel", "--repo", self.main)
        self.assertFalse(o["worktrees_genegeerd"])
        for v in o["voorstel"]:
            self.assertIn(".worktrees/", v["regels"])
            self.assertIn(".devloop/", v["regels"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".gitignore")))  # niets toegepast
        self.assertFalse(o["toegepast"])
        self.negeer_worktrees()
        o = run("ignore-voorstel", "--repo", self.main)[1]
        self.assertTrue(o["worktrees_genegeerd"])
        self.assertFalse(o["al_genegeerd"])  # .devloop/ nog niet
        for v in o["voorstel"]:
            self.assertEqual(v["regels"], [".devloop/"])  # alleen wat nog ontbreekt

    # ---- --env-van

    def env_bron(self, naam=".env", tekst="GEHEIM=hunter2\n"):
        pad = os.path.join(self.main, naam)
        schrijf(pad, tekst)
        return pad

    def negeer_env(self):
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".env\n")

    def test_env_van_kopieert_binnen_de_repo_zonder_inhoud_te_loggen(self):
        self.negeer_worktrees()
        self.negeer_env()
        bron = self.env_bron()
        r = subprocess.run([sys.executable, "-I", SCRIPT, "maak", "--repo", self.main, "--branch", "task/1",
                            "--epic", "E-1", "--env-van", bron], env=ENV, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        o = json.loads(r.stdout)
        doel = os.path.join(o["worktree"], ".env")
        with open(doel) as f:
            self.assertEqual(f.read(), "GEHEIM=hunter2\n")
        self.assertEqual(o["env"], {"bron": bron, "doel": doel, "gekopieerd": True})
        self.assertNotIn("hunter2", r.stdout)
        self.assertNotIn("hunter2", r.stderr)
        self.assertEqual(os.stat(doel).st_mode & 0o077, 0)  # alleen de eigenaar

    def test_env_van_zonder_optie_kopieert_niets(self):
        self.negeer_worktrees()
        self.env_bron()
        o = self.maak_epic("E-1")[1]
        self.assertFalse(os.path.exists(os.path.join(o["worktree"], ".env")))
        self.assertNotIn("env", o)

    def test_env_van_weigert_bron_buiten_de_repo(self):
        self.negeer_worktrees()
        self.negeer_env()
        buiten = os.path.join(self.d, "buiten.env")
        schrijf(buiten, "X=1")
        rc, o = self.maak_epic("E-1", "--env-van", buiten)
        self.assertEqual(rc, 1, o)
        self.assertIn("niet binnen de hoofdrepo", o["reden"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))
        rc, o = self.maak_epic("E-1", "--env-van", os.path.join(self.main, "..", "buiten.env"))
        self.assertEqual(rc, 1, o)  # '..' telt mee
        self.assertIn("niet binnen de hoofdrepo", o["reden"])

    def test_env_van_weigert_bron_in_een_symlinkmap_naar_buiten(self):
        self.negeer_worktrees()
        self.negeer_env()
        schrijf(os.path.join(self.d, "elders", ".env"), "X=1")
        os.symlink(os.path.join(self.d, "elders"), os.path.join(self.main, "schakel"))
        rc, o = self.maak_epic("E-1", "--env-van", os.path.join(self.main, "schakel", ".env"))
        self.assertEqual(rc, 1, o)
        self.assertIn("niet binnen de hoofdrepo", o["reden"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))

    def test_env_van_weigert_symlink_ook_naar_een_bestand_binnen_de_repo(self):
        self.negeer_worktrees()
        self.negeer_env()
        echt = self.env_bron(".env.echt")
        link = os.path.join(self.main, ".env")
        os.symlink(echt, link)
        rc, o = self.maak_epic("E-1", "--env-van", link)
        self.assertEqual(rc, 1, o)
        self.assertIn("symlink", o["reden"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))

    def test_env_van_weigert_bron_die_geen_bestand_is_of_ontbreekt(self):
        self.negeer_worktrees()
        self.negeer_env()
        for bron in (os.path.join(self.main, "ontbreekt.env"), self.main):
            rc, o = self.maak_epic("E-1", "--env-van", bron)
            self.assertEqual(rc, 1, (bron, o))
            self.assertIn("geen bestaand bestand" if bron != self.main else "niet binnen", o["reden"])
            self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))

    def test_env_van_overschrijft_nooit_een_bestaand_doel(self):
        self.negeer_worktrees()
        self.negeer_env()
        schrijf(os.path.join(self.main, ".env"), "VAN_GIT=1\n")  # .env staat in git: komt mee in de worktree
        git(self.main, "add", "-f", ".env")
        git(self.main, "commit", "-qm", "env")
        bron = self.env_bron(".env.lokaal", "LOKAAL=2\n")
        rc, o = self.maak_epic("E-1", "--env-van", bron)
        self.assertEqual(rc, 1, o)
        self.assertIn("bestaat al", o["reden"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))  # niets half gemaakt
        self.assertEqual(open(os.path.join(self.main, ".env")).read(), "VAN_GIT=1\n")

    # ---- opruim in .worktrees/

    def test_opruim_haalt_een_worktree_in_worktrees_echt_weg(self):
        self.negeer_worktrees()
        rc, o = self.maak_epic("E-1")
        wt = o["worktree"]
        self.assertTrue(os.path.isdir(wt))
        rc, o = run("opruim", "--repo", self.main, "--pad", wt, "--branch-verwijderen")
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(wt))
        self.assertTrue(o["worktree_verwijderd"])
        self.assertTrue(o["branch_verwijderd"])
        self.assertNotIn(wt, git(self.main, "worktree", "list", "--porcelain"))

    def test_opruim_in_worktrees_weigert_dirty_en_archiveert_devloop(self):
        self.negeer_worktrees()
        self.negeer_devloop()
        wt = self.maak_epic("E-1")[1]["worktree"]
        schrijf(os.path.join(wt, "los.txt"), "x")
        self.assertEqual(run("opruim", "--repo", self.main, "--pad", wt)[0], 1)
        self.assertTrue(os.path.exists(wt))
        os.remove(os.path.join(wt, "los.txt"))
        schrijf(os.path.join(wt, ".devloop", "r.md"), "rapport")
        arch = os.path.join(self.d, "arch")
        rc, o = run("opruim", "--repo", self.main, "--pad", wt, "--archief", arch)
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(wt))
        self.assertTrue(os.path.exists(os.path.join(arch, "task_1001-eerste", "r.md")))


    def test_env_kopie_gebruikt_o_excl_ook_als_het_doel_na_de_voorcontrole_verschijnt(self):
        import importlib.util
        import contextlib
        import io
        self.negeer_worktrees()
        self.negeer_env()
        bron = self.env_bron(".env.lokaal", "LOKAAL=2\n")
        spec = importlib.util.spec_from_file_location("wtl", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        echte_git = m.git

        # het doelpad is <repo>/.worktrees/E-1; cwd van de git-aanroep is de repo
        def git_race(cwd, *a):
            r = echte_git(cwd, *a)
            if a[:2] == ("worktree", "add"):
                with open(os.path.join(a[-2], ".env"), "w") as f:
                    f.write("ANDER=1\n")
            return r
        m.git = git_race
        sys.argv = ["x"]
        args = m.argparse.Namespace(repo=self.main, branch="task/1", epic="E-1", pad=None, default=None, van=None,
                                    env_van=bron)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as c:
            m.cmd_maak(args)
        o = json.loads(buf.getvalue())
        self.assertEqual(c.exception.code, 0, o)
        self.assertFalse(o["env"]["gekopieerd"])
        self.assertEqual(open(os.path.join(o["worktree"], ".env")).read(), "ANDER=1\n")  # niet overschreven

    # ---- .env genegeerd (maak) en opruim met .env

    def test_env_van_weigert_als_env_niet_genegeerd_wordt_en_ruimt_op(self):
        self.negeer_worktrees()  # .env wordt NIET genegeerd
        bron = self.env_bron()
        rc, o = self.maak_epic("E-1", "--env-van", bron)
        self.assertEqual(rc, 1, o)
        self.assertEqual(o["reden"], "env_niet_genegeerd")
        self.assertEqual(o["uitkomst"], "env_niet_genegeerd")
        self.assertNotIn("hunter2", json.dumps(o))
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "E-1")))  # worktree weer weg
        self.assertNotIn("E-1", git(self.main, "worktree", "list", "--porcelain"))
        self.assertEqual(git(self.main, "branch", "--list", "task/1001-eerste"), "")  # branch ook weg
        self.negeer_env()
        self.assertEqual(self.maak_epic("E-1", "--env-van", bron)[0], 0)  # daarna wel

    def maak_met_env(self):
        self.negeer_worktrees()
        self.negeer_env()
        rc, o = self.maak_epic("E-1", "--env-van", self.env_bron())
        self.assertEqual(rc, 0, o)
        return o["worktree"]

    def test_opruim_verwijdert_genegeerde_env_in_de_wortel(self):
        wt = self.maak_met_env()
        r = subprocess.run([sys.executable, "-I", SCRIPT, "opruim", "--repo", self.main, "--pad", wt],
                           env=ENV, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        o = json.loads(r.stdout)
        self.assertTrue(o["env_verwijderd"])
        self.assertNotIn("hunter2", r.stdout)
        self.assertFalse(os.path.exists(wt))
        self.assertEqual(open(os.path.join(self.main, ".env")).read(), "GEHEIM=hunter2\n")  # bron blijft

    def test_opruim_zonder_env_meldt_env_niet_verwijderd(self):
        self.negeer_worktrees()
        wt = self.maak_epic("E-1")[1]["worktree"]
        rc, o = run("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(rc, 0, o)
        self.assertFalse(o["env_verwijderd"])

    def test_opruim_blijft_weigeren_bij_env_in_submap_of_ander_genegeerd_bestand(self):
        wt = self.maak_met_env()
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write("*.log\nsub/.env\n")
        schrijf(os.path.join(wt, "sub", ".env"), "x")
        rc, o = run("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(rc, 1, o)
        self.assertIn("!! sub/.env", o["vuil"])
        self.assertTrue(os.path.exists(os.path.join(wt, ".env")))  # niets verwijderd bij een weigering vooraf
        os.remove(os.path.join(wt, "sub", ".env"))
        schrijf(os.path.join(wt, "x.log"), "x")
        rc, o = run("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(rc, 1, o)
        self.assertEqual(o["vuil"], ["!! x.log"])
        self.assertTrue(os.path.exists(os.path.join(wt, ".env")))

    def test_opruim_weigert_env_die_niet_genegeerd_is(self):
        self.negeer_worktrees()
        wt = self.maak_epic("E-1")[1]["worktree"]
        schrijf(os.path.join(wt, ".env"), "LOS=1")  # untracked en niet genegeerd: vuil
        rc, o = run("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.exists(os.path.join(wt, ".env")))

    def test_opruim_laat_env_staan_als_git_weigert(self):
        wt = self.maak_met_env()
        git(self.main, "worktree", "lock", wt)
        rc, o = run("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.isdir(wt))
        self.assertTrue(os.path.exists(os.path.join(wt, ".env")))  # niets handmatig gewist
        self.assertFalse(o["env_verwijderd"])

    # ---- review: opruim alleen voor een gekoppelde worktree van --repo; push/mirror-config

    def test_opruim_weigert_de_hoofdrepo_en_laat_env_staan(self):
        self.negeer_env()
        schrijf(os.path.join(self.main, ".env"), "ECHT=1\n")
        rc, o = run("opruim", "--repo", self.main, "--pad", self.main)
        self.assertEqual(rc, 1, o)
        self.assertIn("gekoppelde worktree", o["reden"])
        self.assertEqual(open(os.path.join(self.main, ".env")).read(), "ECHT=1\n")
        self.assertTrue(os.path.isdir(os.path.join(self.main, ".git")))

    def test_opruim_weigert_een_pad_in_een_andere_repo_en_laat_alles_staan(self):
        self.negeer_env()
        schrijf(os.path.join(self.main, ".env"), "ECHT=1\n")
        ander = os.path.join(self.d, "ander")
        os.makedirs(ander)
        git(ander, "init", "-q", "-b", "main")
        schrijf(os.path.join(ander, "b.txt"), "b")
        git(ander, "add", ".")
        git(ander, "commit", "-qm", "i")
        with open(os.path.join(ander, ".git", "info", "exclude"), "a") as f:
            f.write(".env\n.devloop/\n")
        schrijf(os.path.join(ander, ".env"), "ANDER=1\n")
        schrijf(os.path.join(ander, ".devloop", "r.md"), "rapport")
        arch = os.path.join(self.d, "arch")
        rc, o = run("opruim", "--repo", self.main, "--pad", ander, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertIn("gekoppelde worktree", o["reden"])
        self.assertEqual(open(os.path.join(ander, ".env")).read(), "ANDER=1\n")
        self.assertEqual(open(os.path.join(self.main, ".env")).read(), "ECHT=1\n")
        self.assertFalse(os.path.exists(arch))  # ook niet gearchiveerd
        self.assertTrue(os.path.exists(os.path.join(ander, ".devloop", "r.md")))

    def test_opruim_weigert_een_submap_van_een_worktree(self):
        self.maak()
        schrijf(os.path.join(self.wt, "sub", "x.txt"), "x")
        rc, o = run("opruim", "--repo", self.main, "--pad", os.path.join(self.wt, "sub"))
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.exists(self.wt))

    def test_remote_push_en_mirror_config_wordt_geweigerd(self):
        for sleutel in ("remote.origin.push", "remote.origin.mirror"):
            git(self.main, "config", sleutel, "refs/heads/*:refs/heads/*" if sleutel.endswith("push") else "true")
            rc, o = self.maak()
            self.assertEqual(rc, 1, (sleutel, o))
            self.assertIn(sleutel, o["sleutels"])
            self.assertFalse(os.path.exists(self.wt))
            git(self.main, "config", "--unset", sleutel)
        self.assertEqual(self.maak()[0], 0)

if __name__ == "__main__":
    unittest.main(warnings="ignore")
