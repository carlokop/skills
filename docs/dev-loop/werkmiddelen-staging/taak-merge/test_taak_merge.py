"""Tests voor taak-merge in tijdelijke repo's (echte git, geen netwerk; remote = lokale bare repo).
Draaien: python3 -I test_taak_merge.py"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "taak-merge.py")
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def schrijf(pad, tekst):
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w") as f:
        f.write(tekst)


def run(*a):
    r = subprocess.run([sys.executable, "-I", SCRIPT, *a], env=ENV, capture_output=True, text=True)
    return r.returncode, json.loads(r.stdout)


def laad_module():
    spec = importlib.util.spec_from_file_location("taak_merge", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="taak-merge-test-")
        self.r = os.path.join(self.d, "repo")
        os.makedirs(self.r)
        git(self.r, "init", "-q", "-b", "main")
        schrijf(os.path.join(self.r, "a.txt"), "a\n")
        git(self.r, "add", ".")
        git(self.r, "commit", "-qm", "init")
        # featurebranch en taakbranch met een eigen bestand; hoofdworktree staat op main
        git(self.r, "branch", "feature/x")
        git(self.r, "branch", "task/1-a")
        self.maak_commit("task/1-a", "taak.txt", "taak\n")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def maak_commit(self, branch, bestand, tekst):
        """Commit op een branch zonder de hoofdworktree te verplaatsen (via tijdelijke worktree)."""
        wt = os.path.join(self.d, "tmp-" + branch.replace("/", "_"))
        git(self.r, "worktree", "add", "-q", wt, branch)
        schrijf(os.path.join(wt, bestand), tekst)
        git(wt, "add", ".")
        git(wt, "commit", "-qm", f"{bestand} op {branch}")
        git(self.r, "worktree", "remove", "--force", wt)

    def merge(self, *extra, taak="task/1-a", feature="feature/x"):
        return run("merge", "--repo", self.r, "--taak", taak, "--feature", feature, *extra)

    # --- gewone merge ---
    def test_gewone_merge_geeft_twee_ouders_en_juiste_tree(self):
        self.maak_commit("feature/x", "feat.txt", "feat\n")
        oud = git(self.r, "rev-parse", "feature/x")
        taak = git(self.r, "rev-parse", "task/1-a")
        rc, u = self.merge()
        self.assertEqual(rc, 0, u)
        self.assertEqual(u["uitkomst"], "gemerged")
        self.assertEqual(u["feature_oud"], oud)
        self.assertEqual(u["taak_sha"], taak)
        self.assertEqual(u["push"], "niet_gevraagd")
        nieuw = git(self.r, "rev-parse", "feature/x")
        self.assertEqual(u["feature_nieuw"], nieuw)
        self.assertEqual(git(self.r, "rev-list", "--parents", "-n1", nieuw).split()[1:], [oud, taak])
        self.assertEqual(git(self.r, "show", "feature/x:taak.txt"), "taak")
        self.assertEqual(git(self.r, "show", "feature/x:feat.txt"), "feat")
        self.assertEqual(git(self.r, "log", "-1", "--format=%s", "feature/x"), "Merge task/1-a into feature/x")

    def test_eigen_bericht(self):
        rc, u = self.merge("--bericht", "taak 1 klaar")
        self.assertEqual(rc, 0, u)
        self.assertEqual(git(self.r, "log", "-1", "--format=%s", "feature/x"), "taak 1 klaar")

    def test_fast_forward_mogelijk_geeft_toch_merge_commit(self):
        # feature/x staat nog op init: een fast-forward zou kunnen
        oud = git(self.r, "rev-parse", "feature/x")
        taak = git(self.r, "rev-parse", "task/1-a")
        rc, u = self.merge()
        self.assertEqual(rc, 0, u)
        nieuw = git(self.r, "rev-parse", "feature/x")
        self.assertNotEqual(nieuw, taak)
        self.assertEqual(git(self.r, "rev-list", "--parents", "-n1", nieuw).split()[1:], [oud, taak])

    def test_hoofdworktree_en_index_blijven_ongemoeid(self):
        self.merge()
        self.assertEqual(git(self.r, "status", "--porcelain"), "")
        self.assertEqual(git(self.r, "rev-parse", "--abbrev-ref", "HEAD"), "main")

    # --- conflict ---
    def test_conflict_verandert_niets(self):
        self.maak_commit("feature/x", "a.txt", "feature\n")
        self.maak_commit("task/1-a", "a.txt", "taak\n")
        oud = git(self.r, "rev-parse", "feature/x")
        rc, u = self.merge()
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "conflict")
        self.assertEqual(u["conflictbestanden"], ["a.txt"])
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), oud)

    # --- weigeringen ---
    def test_featurebranch_uitgecheckt_in_hoofdworktree(self):
        git(self.r, "checkout", "-q", "feature/x")
        oud = git(self.r, "rev-parse", "feature/x")
        rc, u = self.merge()
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "uitgecheckt")
        self.assertEqual(os.path.realpath(u["pad"]), os.path.realpath(self.r))
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), oud)

    def test_featurebranch_uitgecheckt_in_extra_worktree(self):
        wt = os.path.join(self.d, "extra")
        git(self.r, "worktree", "add", "-q", wt, "feature/x")
        rc, u = self.merge()
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "uitgecheckt")
        self.assertEqual(os.path.realpath(u["pad"]), os.path.realpath(wt))

    def test_taakbranch_uitgecheckt_mag_wel(self):
        git(self.r, "checkout", "-q", "task/1-a")
        rc, u = self.merge()
        self.assertEqual(rc, 0, u)

    def test_al_gemerged(self):
        self.merge()
        na_eerste = git(self.r, "rev-parse", "feature/x")
        rc, u = self.merge()
        self.assertEqual(rc, 0)
        self.assertEqual(u["uitkomst"], "al_gemerged")
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), na_eerste)

    def test_onbekende_taakbranch(self):
        rc, u = self.merge(taak="task/9-bestaat-niet")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "onbekende_branch")

    def test_onbekende_featurebranch(self):
        rc, u = self.merge(feature="feature/bestaat-niet")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "onbekende_branch")

    def test_feature_gelijk_aan_main_geweigerd(self):
        for naam in ("main", "master"):
            git(self.r, "branch", "-f", naam, "main") if naam != "main" else None
        oud = git(self.r, "rev-parse", "main")
        git(self.r, "checkout", "-q", "-b", "elders")  # main niet uitgecheckt: de weigering is dus niet 'uitgecheckt'
        for naam in ("main", "master"):
            rc, u = self.merge(feature=naam)
            self.assertEqual(rc, 1, naam)
            self.assertEqual(u["uitkomst"], "geweigerd", naam)
        self.assertEqual(git(self.r, "rev-parse", "main"), oud)

    def test_feature_gelijk_aan_default_van_origin_geweigerd(self):
        git(self.r, "branch", "trunk")
        git(self.r, "update-ref", "refs/remotes/origin/trunk", "trunk")
        git(self.r, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
        rc, u = self.merge(feature="trunk")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "geweigerd")

    def test_ongeldige_branchnaam_is_invoerfout(self):
        rc, u = run("merge", "--repo", self.r, "--taak", "task/1-a", "--feature=--oops")
        self.assertEqual(rc, 2)
        rc, u = run("merge", "--repo", self.r)  # ontbrekende argumenten
        self.assertEqual(rc, 2)
        rc, u = self.merge(taak="a..b")
        self.assertEqual(rc, 2)

    def test_git_te_oud(self):
        m = laad_module()
        self.assertFalse(m.versie_ok((2, 37, 9)))
        self.assertTrue(m.versie_ok((2, 38, 0)))
        self.assertTrue(m.versie_ok((3, 0, 0)))
        self.assertEqual(m.parse_versie("git version 2.53.0"), (2, 53, 0))
        self.assertEqual(m.parse_versie("git version 2.39.5 (Apple Git-154)"), (2, 39, 5))

    # --- push ---
    def maak_remote(self):
        bare = os.path.join(self.d, "remote.git")
        git(self.d, "init", "-q", "--bare", bare)
        git(self.r, "remote", "add", "origin", bare)
        git(self.r, "push", "-q", "origin", "feature/x")
        return bare

    def test_push_naar_bare_remote(self):
        bare = self.maak_remote()
        rc, u = self.merge("--push")
        self.assertEqual(rc, 0, u)
        self.assertEqual(u["push"], "ok")
        self.assertEqual(git(bare, "rev-parse", "feature/x"), u["feature_nieuw"])

    def test_push_met_andere_remote_naam(self):
        bare = self.maak_remote()
        git(self.r, "remote", "rename", "origin", "upstream")
        rc, u = self.merge("--push", "--remote", "upstream")
        self.assertEqual(rc, 0, u)
        self.assertEqual(git(bare, "rev-parse", "feature/x"), u["feature_nieuw"])

    def test_push_mislukt_laat_lokale_ref_staan(self):
        git(self.r, "remote", "add", "origin", os.path.join(self.d, "bestaat-niet.git"))
        rc, u = self.merge("--push")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "gemerged")
        self.assertEqual(u["push"], "mislukt")
        self.assertTrue(u["push_fout"])
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), u["feature_nieuw"])

    def test_push_wordt_nooit_geforceerd(self):
        # remote heeft een eigen commit op feature/x: een gewone push moet falen, geen force
        bare = self.maak_remote()
        kl = os.path.join(self.d, "kloon")
        git(self.d, "clone", "-q", bare, kl)
        git(kl, "checkout", "-q", "feature/x")
        schrijf(os.path.join(kl, "remote.txt"), "r\n")
        git(kl, "add", ".")
        git(kl, "commit", "-qm", "remote")
        git(kl, "push", "-q", "origin", "feature/x")
        remote_kop = git(bare, "rev-parse", "feature/x")
        rc, u = self.merge("--push")
        self.assertEqual(rc, 1)
        self.assertEqual(u["push"], "mislukt")
        self.assertEqual(git(bare, "rev-parse", "feature/x"), remote_kop)

    # --- race ---
    def test_race_update_ref_met_oude_waarde_als_controle(self):
        m = laad_module()
        echt = m.git
        verplaatst = {}

        def spoor(cwd, *args):
            if args and args[0] == "update-ref" and not verplaatst:
                # iemand anders zet de featurebranch net voor de update-ref door
                self.maak_commit("feature/x", "race.txt", "race\n")
                verplaatst["sha"] = git(self.r, "rev-parse", "feature/x")
            return echt(cwd, *args)
        m.git = spoor
        with self.assertRaises(SystemExit) as cm:
            args = m.parser().parse_args(["merge", "--repo", self.r, "--taak", "task/1-a", "--feature", "feature/x"])
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                m.cmd_merge(args)
        self.assertEqual(cm.exception.code, 1)
        self.assertEqual(json.loads(buf.getvalue())["uitkomst"], "race")
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), verplaatst["sha"])

    # --- riskante config ---
    def test_riskante_config_wordt_geweigerd(self):
        git(self.r, "config", "filter.x.clean", "echo hoi")
        oud = git(self.r, "rev-parse", "feature/x")
        rc, u = self.merge()
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitslag"], "GEWEIGERD")
        self.assertIn("filter.x.clean", u["sleutels"])
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), oud)

    def test_riskante_remote_url_ext_wordt_geweigerd(self):
        git(self.r, "config", "remote.origin.url", "ext::sh -c touch% /tmp/x")
        rc, u = self.merge("--push")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitslag"], "GEWEIGERD")

    # --- review-herstel ---
    def test_remote_push_config_naar_main_wordt_geweigerd(self):
        bare = self.maak_remote()
        git(self.r, "push", "-q", "origin", "main")
        main_remote = git(bare, "rev-parse", "main")
        git(self.r, "config", "remote.origin.push", "refs/heads/feature/x:refs/heads/main")
        rc, u = self.merge("--push")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitslag"], "GEWEIGERD")
        self.assertIn("remote.origin.push", u["sleutels"])
        self.assertEqual(git(bare, "rev-parse", "main"), main_remote)

    def test_remote_mirror_config_wordt_geweigerd(self):
        git(self.r, "config", "remote.origin.mirror", "true")
        rc, u = self.merge("--push")
        self.assertEqual(rc, 1)
        self.assertIn("remote.origin.mirror", u["sleutels"])

    def test_push_gebruikt_expliciete_refspec(self):
        m = laad_module()
        echt = m.git
        gezien = []

        def spoor(cwd, *args):
            if args and args[0] == "push":
                gezien.append(args)
            return echt(cwd, *args)
        m.git = spoor
        self.maak_remote()
        import io, contextlib
        buf = io.StringIO()
        with self.assertRaises(SystemExit) as cm, contextlib.redirect_stdout(buf):
            m.cmd_merge(m.parser().parse_args(["merge", "--repo", self.r, "--taak", "task/1-a", "--feature", "feature/x", "--push"]))
        self.assertEqual(cm.exception.code, 0)
        self.assertEqual(gezien, [("push", "origin", "refs/heads/feature/x:refs/heads/feature/x")])

    def test_worktree_list_faalt_weigert(self):
        m = laad_module()
        echt = m.git

        def kapot(cwd, *args):
            if args[:2] == ("worktree", "list"):
                return 128, "", "fatal: kapot"
            return echt(cwd, *args)
        m.git = kapot
        oud = git(self.r, "rev-parse", "feature/x")
        import io, contextlib
        buf = io.StringIO()
        with self.assertRaises(SystemExit) as cm, contextlib.redirect_stdout(buf):
            m.cmd_merge(m.parser().parse_args(["merge", "--repo", self.r, "--taak", "task/1-a", "--feature", "feature/x"]))
        self.assertEqual(cm.exception.code, 1)
        self.assertEqual(json.loads(buf.getvalue())["uitkomst"], "worktree_onbekend")
        self.assertEqual(git(self.r, "rev-parse", "feature/x"), oud)

    def test_default_van_gekozen_remote_is_beschermd(self):
        git(self.r, "branch", "trunk")
        git(self.r, "update-ref", "refs/remotes/upstream/trunk", "trunk")
        git(self.r, "symbolic-ref", "refs/remotes/upstream/HEAD", "refs/remotes/upstream/trunk")
        rc, u = self.merge("--remote", "upstream", feature="trunk")
        self.assertEqual(rc, 1)
        self.assertEqual(u["uitkomst"], "geweigerd")
        # zonder --remote upstream is trunk niet beschermd
        rc, u = self.merge(feature="trunk")
        self.assertEqual(rc, 0, u)


if __name__ == "__main__":
    unittest.main(verbosity=2)
