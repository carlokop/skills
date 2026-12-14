"""Tests voor rebase-push met een lokale bare repo als remote onder b7-test/ (geen netwerk).
Draaien: python3 -I test_rebase_push.py"""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "rebase-push.py")
BASIS = os.path.join(os.environ.get("DEVLOOP_TESTMAP") or tempfile.gettempdir(), "b7-test")
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
# Het script zet protocol.file.allow=never; de lokale bare remote van deze tests heeft daarom een uitdrukkelijke
# toestemming van buiten nodig (GIT_ALLOW_PROTOCOL gaat boven de config). Zonder die toestemming: ENV.
ENV_S = dict(ENV, GIT_ALLOW_PROTOCOL="file")


@contextlib.contextmanager
def proces_env(file_toegestaan=True):
    """os.environ voor in-process tests: eigen config en identiteit; na de test hersteld."""
    oud = dict(os.environ)
    os.environ.update({k: v for k, v in ENV.items() if k.startswith("GIT_")})
    if file_toegestaan:
        os.environ["GIT_ALLOW_PROTOCOL"] = "file"
    else:
        os.environ.pop("GIT_ALLOW_PROTOCOL", None)
    try:
        yield
    finally:
        os.environ.clear()
        os.environ.update(oud)


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def commit(repo, naam, tekst="x"):
    with open(os.path.join(repo, naam), "w") as f:
        f.write(tekst)
    git(repo, "add", naam)
    git(repo, "commit", "-qm", "c " + naam)


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.remote = os.path.join(self.d, "remote.git")
        git(self.d, "init", "-q", "--bare", "-b", "main", self.remote)
        self.repo = os.path.join(self.d, "repo")
        os.makedirs(self.repo)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "remote", "add", "origin", self.remote)
        commit(self.repo, "a.txt")
        git(self.repo, "push", "-q", "origin", "main")
        self.wt = os.path.join(self.d, "wt")
        git(self.repo, "worktree", "add", "-q", "-b", "feat/x", self.wt)
        commit(self.wt, "f1.txt")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def run_(self, cmd, *extra, branch="feat/x"):
        if cmd == "push":
            extra = (*extra, "--met-lease")  # de oude push met lease vraagt een vlag
        r = subprocess.run([sys.executable, "-I", SCRIPT, cmd, "--worktree", self.wt, "--branch", branch, *extra],
                           env=ENV_S, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def remote_head(self, b):
        return git(self.remote, "rev-parse", f"refs/heads/{b}")

    def test_eerste_push_zonder_force(self):
        rc, o = self.run_("push")
        self.assertEqual((rc, o["status"]), (0, "gepusht"))
        self.assertEqual(self.remote_head("feat/x"), git(self.wt, "rev-parse", "HEAD"))
        self.assertNotIn("--force", " ".join(o["commando"]).replace("--force-with-lease", ""))
        self.assertEqual(self.run_("push")[1]["status"], "al-gepusht")  # idempotent

    def test_rebase_en_push_eerste(self):
        commit(self.repo, "m.txt")  # main loopt vooruit, voor de eerste push
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        rc, o = self.run_("rebase-push")
        self.assertEqual((rc, o["status"]), (0, "gepusht"), o)
        self.assertEqual(self.remote_head("feat/x"), git(self.wt, "rev-parse", "HEAD"))
        self.assertEqual(git(self.wt, "merge-base", "HEAD", "origin/main"), git(self.wt, "rev-parse", "origin/main"))

    def test_lease_weigert_als_remote_inmiddels_anders_is(self):
        self.run_("push")
        # iemand anders pusht naar dezelfde branch
        anders = os.path.join(self.d, "anders")
        git(self.d, "clone", "-q", "-b", "feat/x", self.remote, anders)
        commit(anders, "vreemd.txt")
        git(anders, "push", "-q", "origin", "feat/x")
        vreemd = self.remote_head("feat/x")
        commit(self.wt, "f2.txt")
        rc, o = self.run_("push")
        self.assertEqual(rc, 1)
        self.assertEqual(self.remote_head("feat/x"), vreemd)  # niet overschreven

    def test_conflict_breekt_rebase_af(self):
        commit(self.wt, "c.txt", "feature")
        commit(self.repo, "c.txt", "main")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        voor = git(self.wt, "rev-parse", "HEAD")
        rc, o = self.run_("rebase")
        self.assertEqual((rc, o["uitslag"]), (1, "CONFLICT"))
        self.assertIs(o["afgebroken"], True)
        self.assertEqual(git(self.wt, "rev-parse", "HEAD"), voor)
        self.assertEqual(git(self.wt, "status", "--porcelain"), "")
        gd = git(self.wt, "rev-parse", "--absolute-git-dir")
        self.assertFalse(os.path.exists(os.path.join(gd, "rebase-merge")))

    def test_nooit_naar_main_of_default(self):
        for b in ("main", "master"):
            self.assertEqual(self.run_("push", branch=b)[0], 1)
        self.assertEqual(self.run_("push", "--default", "feat/x")[0], 1)
        self.assertEqual(self.remote_head("main"), git(self.repo, "rev-parse", "main"))

    def test_weigert_verkeerde_branch_en_dirty(self):
        self.assertEqual(self.run_("push", branch="feat/y")[0], 1)
        with open(os.path.join(self.wt, "a.txt"), "w") as f:
            f.write("gewijzigd")
        rc, o = self.run_("push")
        self.assertEqual(rc, 1)
        self.assertIn("niet schoon", o["reden"])

    def test_ongeldige_branchnaam(self):
        self.assertEqual(self.run_("push", branch="+feat/x")[0], 2)
        self.assertEqual(self.run_("push", branch="a:b")[0], 2)

    def test_droog_pusht_niet(self):
        rc, o = self.run_("push", "--droog")
        self.assertEqual((rc, o["status"]), (0, "droog"))
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)

    # ---- pre-push-modus (B8b, besluit A11)

    def test_push_eerste_zonder_lease_en_refspec(self):
        rc, o = self.run_("push-eerste")
        self.assertEqual((rc, o["status"]), (0, "gepusht"), o)
        self.assertEqual(self.remote_head("feat/x"), git(self.wt, "rev-parse", "HEAD"))
        c = o["commando"]
        self.assertEqual(c[c.index("push"):], ["push", "--no-verify", "--signed=no", "-u", "--", "origin", "feat/x"])
        self.assertEqual(git(self.wt, "config", "branch.feat/x.remote"), "origin")  # -u zette de upstream

    def test_push_eerste_tweede_keer_geweigerd(self):
        self.assertEqual(self.run_("push-eerste")[0], 0)
        commit(self.wt, "f2.txt")
        rc, o = self.run_("push-eerste")
        self.assertEqual(rc, 1)
        self.assertIn("staat al op de remote", o["reden"])
        self.assertNotEqual(self.remote_head("feat/x"), git(self.wt, "rev-parse", "HEAD"))

    def test_push_eerste_weigert_als_remote_branch_bestaat_zonder_lokale_ref(self):
        anders = os.path.join(self.d, "anders")
        git(self.d, "clone", "-q", self.remote, anders)
        git(anders, "checkout", "-q", "-b", "feat/x")
        commit(anders, "vreemd.txt")
        git(anders, "push", "-q", "origin", "feat/x")
        vreemd = self.remote_head("feat/x")
        rc, o = self.run_("push-eerste")  # wij hebben nooit gefetcht: alleen ls-remote ziet het
        self.assertEqual(rc, 1, o)
        self.assertIn("bestaat al op de remote", o["reden"])
        self.assertEqual(self.remote_head("feat/x"), vreemd)

    def test_push_eerste_faalt_dicht_zonder_bereikbare_remote(self):
        git(self.wt, "remote", "set-url", "origin", os.path.join(self.d, "bestaat-niet.git"))
        rc, o = self.run_("push-eerste")
        self.assertEqual(rc, 1)
        self.assertIn("kan niet vaststellen", o["reden"])

    def test_rebase_na_eerste_push_geweigerd(self):
        self.run_("push-eerste")
        commit(self.repo, "m.txt")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        voor = git(self.wt, "rev-parse", "HEAD")
        for cmd in ("rebase", "rebase-push"):
            rc, o = self.run_(cmd)
            self.assertEqual(rc, 1, o)
            self.assertIn("niet meer rebasen", o["reden"])
        self.assertEqual(git(self.wt, "rev-parse", "HEAD"), voor)
        # ook met alleen een upstream-config (zonder remote-ref)
        git(self.wt, "update-ref", "-d", "refs/remotes/origin/feat/x")
        self.assertEqual(self.run_("rebase")[0], 1)

    def test_rebase_voor_eerste_push_werkt(self):
        commit(self.repo, "m.txt")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        rc, o = self.run_("rebase")
        self.assertEqual((rc, o["status"]), (0, "gerebased"), o)

    def test_push_eerste_droog_en_bestaande_weigeringen(self):
        rc, o = self.run_("push-eerste", "--droog")
        self.assertEqual((rc, o["status"]), (0, "droog"))
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)
        for b in ("main", "master"):
            self.assertEqual(self.run_("push-eerste", branch=b)[0], 1)
        self.assertEqual(self.run_("push-eerste", "--default", "feat/x")[0], 1)
        self.assertEqual(self.run_("push-eerste", branch="feat/y")[0], 1)
        self.assertEqual(self.run_("push-eerste", branch="+feat/x")[0], 2)
        for extra in ("--onto=--output=/dev/null", "--default=-x", "--remote=--upload-pack=x"):
            self.assertEqual(self.run_("push-eerste", extra)[0], 2, extra)
        with open(os.path.join(self.wt, "a.txt"), "w") as f:
            f.write("gewijzigd")
        self.assertIn("niet schoon", self.run_("push-eerste")[1]["reden"])
        git(self.wt, "checkout", "--", "a.txt")
        git(self.wt, "config", "core.sshCommand", "/bin/false")
        rc, o = self.run_("push-eerste")
        self.assertEqual(rc, 1)
        self.assertIn("core.sshcommand", [k.lower() for k in o["sleutels"]])

    def _omleiding(self, sleutel, waarde, scope="local"):
        """Gedivergeerde main op de remote en een config die de push van feat/x naar main stuurt, met force."""
        self.n = getattr(self, "n", 0) + 1
        commit(self.repo, f"m{self.n}.txt")
        git(self.repo, "push", "-q", "origin", "main")
        main = self.remote_head("main")
        if scope == "local":
            git(self.wt, "config", sleutel, waarde)
            env = ENV
        else:
            gc = os.path.join(self.d, "gitconfig")
            git(self.d, "config", "-f", gc, sleutel, waarde)
            env = dict(ENV, GIT_CONFIG_GLOBAL=gc)
        return main, env

    def _run_env(self, env, cmd="push-eerste"):
        r = subprocess.run([sys.executable, "-I", SCRIPT, cmd, "--worktree", self.wt, "--branch", "feat/x"],
                           env=env, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def test_remote_push_en_mirror_config_wordt_geweigerd_in_elke_scope(self):
        for sleutel, waarde in (("remote.origin.push", "+refs/heads/feat/x:refs/heads/main"), ("remote.origin.mirror", "true")):
            for scope in ("local", "global"):
                main, env = self._omleiding(sleutel, waarde, scope)
                # bewijs dat de test iets bewijst: zonder bescherming overschrijft een gewone push main
                if sleutel.endswith("push") and scope == "local":
                    proef = subprocess.run(["git", "push", "-q", "-u", "origin", "feat/x"], cwd=self.wt, env=env,
                                           capture_output=True, text=True)
                    self.assertEqual(proef.returncode, 0, proef.stderr)
                    self.assertNotEqual(self.remote_head("main"), main, "testopzet: de omleiding werkt niet")
                    git(self.remote, "update-ref", "refs/heads/main", main)
                    git(self.remote, "update-ref", "-d", "refs/heads/feat/x")
                    git(self.wt, "branch", "--unset-upstream")
                    git(self.wt, "update-ref", "-d", "refs/remotes/origin/feat/x")
                    git(self.wt, "update-ref", "-d", "refs/remotes/origin/main")
                rc, o = self._run_env(env)
                self.assertEqual(rc, 1, (sleutel, scope, o))
                self.assertIn(sleutel, o["sleutels"])
                self.assertEqual(self.remote_head("main"), main)
                git(self.wt, "config", "--unset-all", sleutel) if scope == "local" else None

    def test_proefpush_weigert_omleiding_ook_als_de_config_controle_faalt(self):
        """Tweede laag: met de config-controle uitgezet blijft de dry-run-controle de omleiding tegenhouden."""
        self.enterContext(proces_env(True))
        import importlib.util
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("rebase_push2", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.risico_config = lambda w: []
        main, _ = self._omleiding("remote.origin.push", "+refs/heads/feat/x:refs/heads/main")

        class A:
            worktree, branch, default, remote, onto, droog = self.wt, "feat/x", "main", "origin", None, False
            vaste_remote = branch_patroon = None
        with self.assertRaises(SystemExit) as e:
            import contextlib
            import io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                m.cmd_push_eerste(A)
        self.assertEqual(e.exception.code, 1)
        self.assertIn("proefpush", buf.getvalue())
        self.assertEqual(self.remote_head("main"), main)
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV_S).returncode, 1)

    def test_rebase_weigert_ook_na_fetch_en_bij_elke_remote(self):
        git(self.wt, "push", "-q", "origin", "feat/x")  # buiten het script; de remote-ref is er nog niet
        git(self.wt, "update-ref", "-d", "refs/remotes/origin/feat/x")
        rc, o = self.run_("rebase", "--fetch")
        self.assertEqual(rc, 1, o)
        self.assertIn("niet meer rebasen", o["reden"])
        git(self.wt, "update-ref", "-d", "refs/remotes/origin/feat/x")
        git(self.wt, "update-ref", "refs/remotes/andere/feat/x", "HEAD")  # een andere remote kent de branch
        self.assertEqual(self.run_("rebase")[0], 1)

    def test_ontbrekend_doel_is_geen_conflict_en_detached_head_wordt_geweigerd(self):
        rc, o = self.run_("rebase", "--onto", "bestaat-niet")
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        git(self.wt, "checkout", "-q", "--detach")
        rc, o = self.run_("push-eerste", branch="HEAD")
        self.assertEqual(rc, 1, o)

    # ---- vastzetten voor de pilot (--vaste-remote, --branch-patroon)

    PATROON = "^task/[0-9]+-[a-z0-9-]+$"

    def _vast(self, cmd, branch="task/1-x", remote="origin", patroon=PATROON):
        extra = ["--vaste-remote", "origin", "--branch-patroon", patroon, "--remote", remote]
        if cmd == "push":
            extra.append("--met-lease")
        r = subprocess.run([sys.executable, "-I", SCRIPT, cmd, "--worktree", self.wt, "--branch=" + branch, *extra],
                           env=ENV_S, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def test_vaste_remote_en_branch_patroon_toegestaan(self):
        git(self.wt, "branch", "-m", "task/1-x")
        rc, o = self._vast("push-eerste")
        self.assertEqual((rc, o["status"]), (0, "gepusht"), o)
        self.assertEqual(self.remote_head("task/1-x"), git(self.wt, "rev-parse", "HEAD"))

    def test_vaste_remote_en_branch_patroon_toegestaan_voor_elke_opdracht(self):
        git(self.wt, "branch", "-m", "task/1-x")
        self.assertEqual(self._vast("rebase")[0], 0)
        self.assertEqual(self._vast("rebase-push")[0], 0)
        rc, o = self._vast("push")  # de lease-push, met vlag: remote al gelijk
        self.assertEqual((rc, o["status"]), (0, "al-gepusht"), o)

    def test_vaste_remote_weigert_andere_remote_voor_elke_opdracht(self):
        git(self.wt, "branch", "-m", "task/1-x")  # de branchnaam past: alleen de remote-controle kan weigeren
        git(self.wt, "remote", "add", "ander", self.remote)
        git(self.wt, "fetch", "-q", "ander")
        r = subprocess.run([sys.executable, "-I", SCRIPT, "rebase", "--worktree", self.wt, "--branch", "task/1-x",
                            "--remote", "ander", "--branch-patroon", self.PATROON], env=ENV_S, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)  # positieve controle: zonder --vaste-remote is "ander" gewoon toegestaan
        for cmd in ("rebase", "push-eerste", "rebase-push", "push"):
            rc, o = self._vast(cmd, remote="ander")
            self.assertEqual(rc, 1, (cmd, o))
            self.assertIn("vaste remote", o["reden"])
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/task/1-x"], cwd=self.remote,
                                        env=ENV).returncode, 1)

    def test_branch_patroon_weigert_namen_voor_elke_opdracht(self):
        namen = ["task/1-x/../main", "Task/1-x", "task/1-X", "task/1-x y", "task/1-x\n", "task/x-1", "feat/x", "task/1-",
                 "task/1-x\nmain", " task/1-x", "xtask/1-x", "main", "-task/1-x"]
        for naam in namen:
            for cmd in ("rebase", "push-eerste", "rebase-push", "push"):
                rc, o = self._vast(cmd, naam)
                self.assertEqual(rc, 1, (cmd, naam, o))
                self.assertIn("vaste patroon", o["reden"], (cmd, naam))
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)

    def test_zonder_vaste_parameters_ongewijzigd_en_ongeldig_patroon(self):
        self.assertEqual(self.run_("push-eerste")[0], 0)  # feat/x past niet op het pilotpatroon, maar er is geen patroon
        r = subprocess.run([sys.executable, "-I", SCRIPT, "rebase", "--worktree", self.wt, "--branch", "feat/x",
                            "--branch-patroon", "("], env=ENV_S, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    # ---- herstel na tweede Sentinel-review (gpg, config fail-closed, submodules, tags)

    def _module(self):
        import importlib.util
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("rebase_push3", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    def _args(self, **kw):
        class A:
            worktree, branch, default, remote, onto, droog, fetch = self.wt, "feat/x", "main", "origin", None, False, False
            vaste_remote = branch_patroon = None
        for k, v in kw.items():
            setattr(A, k, v)
        return A

    def test_ondertekenen_staat_uit_ssh_keycommand_draait_niet(self):
        self.enterContext(proces_env(True))
        marker = os.path.join(self.d, "sign-gedraaid")
        script = os.path.join(self.d, "key.sh")
        with open(script, "w") as f:
            f.write(f"#!/bin/sh\ntouch {marker}\n")
        os.chmod(script, 0o755)
        commit(self.repo, "m.txt")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        for k, v in (("gpg.format", "ssh"), ("gpg.ssh.defaultKeyCommand", script), ("commit.gpgSign", "true")):
            git(self.wt, "config", k, v)
        # controle: zonder bescherming draait het script bij de rebase
        subprocess.run(["git", "rebase", "origin/main"], cwd=self.wt, env=ENV, capture_output=True)
        subprocess.run(["git", "rebase", "--abort"], cwd=self.wt, env=ENV, capture_output=True)
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet: het signeerscript draait niet eens")
        os.remove(marker)
        # de config-weigering vangt de sleutel (defaultKeyCommand) al af
        rc, o = self.run_("rebase")
        self.assertEqual(rc, 1)
        self.assertIn("gpg.ssh.defaultKeyCommand".lower(), [k.lower() for k in o["sleutels"]])
        self.assertFalse(os.path.exists(marker))
        # tweede laag: zonder die weigering voorkomt GIT_VEILIG + --no-gpg-sign het ondertekenen
        m = self._module()
        m.risico_config = lambda w: []
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            with self.assertRaises(SystemExit) as e:
                m.cmd_rebase(self._args())
        self.assertEqual(e.exception.code, 0, buf.getvalue())
        self.assertFalse(os.path.exists(marker), "het signeerscript is uitgevoerd")

    def test_onleesbare_config_wordt_geweigerd(self):
        with open(os.path.join(self.repo, ".git", "config"), "a") as f:
            f.write("[kapot\n")
        for cmd in ("rebase", "push-eerste", "rebase-push"):
            rc, o = self.run_(cmd)
            self.assertEqual(rc, 1, (cmd, o))
            self.assertIn("niet te lezen", o["reden"])

    def test_submodules_worden_geweigerd(self):
        with open(os.path.join(self.wt, ".gitmodules"), "w") as f:
            f.write('[submodule "s"]\n\tpath = s\n\turl = ../s\n')
        git(self.wt, "add", ".gitmodules")
        git(self.wt, "commit", "-qm", "gitmodules")
        for cmd in ("rebase", "push-eerste", "rebase-push"):
            rc, o = self.run_(cmd)
            self.assertEqual(rc, 1, (cmd, o))
            self.assertIn("submodules", o["reden"])
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)

    def test_follow_tags_neemt_geen_tag_mee(self):
        git(self.wt, "tag", "-a", "-m", "v", "v1")
        git(self.wt, "config", "push.followTags", "true")
        # controle: een gewone push neemt de geannoteerde tag mee
        r = subprocess.run(["git", "push", "--dry-run", "--porcelain", "origin", "feat/x"], cwd=self.wt, env=ENV,
                           capture_output=True, text=True)
        self.assertIn("refs/tags/v1", r.stdout, "testopzet klopt niet: followTags werkt niet")
        rc, o = self.run_("push-eerste")
        self.assertEqual(rc, 0, o)
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/tags/v1"], cwd=self.remote,
                                        env=ENV).returncode, 1)  # alleen de branch is gepusht

    # ---- derde review: lokale remote-URL, http.*, alternateRefsCommand, rc-controles

    def test_file_protocol_wordt_geweigerd_en_pre_receive_draait_niet(self):
        marker = os.path.join(self.d, "pre-receive-gedraaid")
        hook = os.path.join(self.remote, "hooks", "pre-receive")
        with open(hook, "w") as f:
            f.write(f"#!/bin/sh\ntouch {marker}\n")
        os.chmod(hook, 0o755)
        for cmd, extra in (("push-eerste", ()), ("rebase-push", ()), ("rebase", ("--fetch",))):
            r = subprocess.run([sys.executable, "-I", SCRIPT, cmd, "--worktree", self.wt, "--branch", "feat/x", *extra],
                               env=ENV, capture_output=True, text=True)  # zonder toestemming voor het file-protocol
            self.assertEqual(r.returncode, 1, (cmd, r.stdout))
        self.assertFalse(os.path.exists(marker), "pre-receive is uitgevoerd")
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)
        # controle: een gewone push draait de hook wel (de test bewijst dus iets)
        git(self.wt, "push", "-q", "origin", "feat/x")
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet: pre-receive draait niet eens")

    def test_http_sleutels_en_alternate_refs_command_worden_geweigerd(self):
        for sleutel in ("http.proxy", "http.https://example.com/.proxy", "http.sslVerify", "http.sslCAInfo",
                        "http.curloptResolve", "core.alternateRefsCommand"):
            git(self.wt, "config", sleutel, "x")
            for cmd in ("rebase", "push-eerste"):
                rc, o = self.run_(cmd)
                self.assertEqual(rc, 1, (sleutel, cmd, o))
                self.assertIn(sleutel.lower(), [k.lower() for k in o["sleutels"]], (sleutel, cmd))
            git(self.wt, "config", "--unset", sleutel)
        self.assertEqual(self.run_("push-eerste")[0], 0)  # zonder die sleutels gewoon toegestaan

    def test_mislukte_git_aanroepen_geven_geweigerd(self):
        self.enterContext(proces_env(True))
        m = self._module()
        echt = m.git
        for kapot in ("for-each-ref", "merge-base", "config"):
            def nep(cwd, *a, _k=kapot):
                if a[0] == _k and not (_k == "config" and a[1] == "--list"):
                    return 128, "", "nepfout"
                return echt(cwd, *a)
            m.git = nep
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                with self.assertRaises(SystemExit) as e:
                    m.cmd_rebase(self._args())
            self.assertEqual(e.exception.code, 1, (kapot, buf.getvalue()))
            self.assertIn("GEWEIGERD", buf.getvalue())

    # ---- vierde ronde: config met -z, kop() in de uitslag

    def _commit_attributes(self, tekst):
        with open(os.path.join(self.wt, ".gitattributes"), "w") as f:
            f.write(tekst)
        git(self.wt, "add", ".gitattributes")
        git(self.wt, "commit", "-qm", "attributes")

    def _marker_script(self, naam="m.sh"):
        marker = os.path.join(self.d, "gedraaid-" + naam)
        script = os.path.join(self.d, naam)
        with open(script, "w") as f:
            f.write(f"#!/bin/sh\ntouch {marker}\n")
        os.chmod(script, 0o755)
        return marker, script

    def test_config_met_is_gelijk_in_subsectie_wordt_geweigerd(self):
        marker, script = self._marker_script()
        self._commit_attributes("a.txt filter=f=g\nc.txt merge=a=b\n")
        git(self.wt, "config", "filter.f=g.clean", script)
        git(self.wt, "config", "merge.a=b.driver", script + " %A")
        # controle zonder het script: de clean-filter draait bij een git add
        with open(os.path.join(self.wt, "a.txt"), "w") as f:
            f.write("gewijzigd")
        git(self.wt, "add", "a.txt")
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet: de filter draait niet eens")
        os.remove(marker)
        git(self.wt, "reset", "-q", "--hard")
        # en de merge-driver draait bij een conflict
        commit(self.wt, "c.txt", "feature")
        commit(self.repo, "c.txt", "main")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        subprocess.run(["git", "rebase", "origin/main"], cwd=self.wt, env=ENV, capture_output=True)
        subprocess.run(["git", "rebase", "--abort"], cwd=self.wt, env=ENV, capture_output=True)
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet: de merge-driver draait niet eens")
        os.remove(marker)
        for cmd in ("rebase", "push-eerste", "rebase-push"):
            rc, o = self.run_(cmd)
            self.assertEqual(rc, 1, (cmd, o))
            sleutels = [k.lower() for k in o["sleutels"]]
            self.assertIn("filter.f=g.clean", sleutels)
            self.assertIn("merge.a=b.driver", sleutels)
        self.assertFalse(os.path.exists(marker), "een filter of merge-driver is uitgevoerd")

    def test_waarde_met_is_gelijk_wordt_geweigerd_als_de_sleutel_op_de_lijst_staat(self):
        git(self.wt, "config", "core.sshCommand", "ssh -o A=b")
        rc, o = self.run_("rebase")
        self.assertEqual(rc, 1)
        self.assertIn("core.sshcommand", [k.lower() for k in o["sleutels"]])
        git(self.wt, "config", "--unset", "core.sshCommand")
        git(self.wt, "config", "user.note", "a=b")  # onschuldige sleutel met '=' in de waarde: gewoon toegestaan
        self.assertEqual(self.run_("rebase")[0], 0)

    def test_kop_faalpad_geeft_geweigerd(self):
        self.enterContext(proces_env(True))
        commit(self.repo, "m.txt")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.wt, "fetch", "-q", "origin")
        m = self._module()
        echt = m.git
        teller = {"n": 0}

        def nep(cwd, *a):
            if a[:2] == ("rev-parse", "HEAD"):
                teller["n"] += 1
                if teller["n"] >= 2:  # de eerste (voor de rebase) slaagt; die in de OK-uitslag faalt
                    return 128, "", "nepfout"
            return echt(cwd, *a)
        m.git = nep
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            with self.assertRaises(SystemExit) as e:
                m.cmd_rebase(self._args())
        self.assertEqual(e.exception.code, 1, buf.getvalue())
        self.assertIn("kan HEAD niet lezen", buf.getvalue())

    def test_push_met_lease_alleen_met_vlag(self):
        r = subprocess.run([sys.executable, "-I", SCRIPT, "push", "--worktree", self.wt, "--branch", "feat/x"],
                           env=ENV_S, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("--met-lease", r.stdout)
        self.assertEqual(subprocess.run(["git", "rev-parse", "--verify", "-q", "refs/heads/feat/x"], cwd=self.remote,
                                        env=ENV).returncode, 1)

    # ---- herstel na Sentinel-review (P2-7, P3)

    def test_echte_default_uit_origin_head_wordt_beschermd(self):
        git(self.repo, "worktree", "add", "-q", "-b", "develop", os.path.join(self.d, "wt2"))
        wt2 = os.path.join(self.d, "wt2")
        git(self.repo, "update-ref", "refs/remotes/origin/develop", "HEAD")
        r = subprocess.run([sys.executable, "-I", SCRIPT, "push", "--worktree", wt2, "--branch", "develop", "--droog", "--met-lease"],
                           env=ENV_S, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)  # zonder origin/HEAD is develop gewoon een featurebranch
        git(self.repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/develop")
        r = subprocess.run([sys.executable, "-I", SCRIPT, "push", "--worktree", wt2, "--branch", "develop", "--droog", "--met-lease"],
                           env=ENV_S, capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("default branch", r.stdout)

    def test_waarden_die_als_git_optie_gelezen_kunnen_worden(self):
        for extra in (("--onto=-x",), ("--onto=--output=/dev/null",), ("--default=-x",), ("--remote=--upload-pack=x",),
                      ("--remote=-x",), ("--onto=a..b",)):
            for cmd in ("rebase", "push"):
                self.assertEqual(self.run_(cmd, *extra)[0], 2, (cmd, extra))
        r = subprocess.run([sys.executable, "-I", SCRIPT, "push", "--worktree", self.wt, "--branch=-x", "--met-lease"], env=ENV_S,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_core_fsmonitor_en_sshcommand_in_repo_config_wordt_geweigerd_en_niet_uitgevoerd(self):
        marker = os.path.join(self.d, "gedraaid")
        script = os.path.join(self.d, "x.sh")
        with open(script, "w") as f:
            f.write(f"#!/bin/sh\ntouch {marker}\nprintf ''\n")
        os.chmod(script, 0o755)
        git(self.wt, "config", "core.fsmonitor", script)
        git(self.wt, "status")  # controle: zonder bescherming draait het script wel
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        for cmd in ("rebase", "push"):
            rc, o = self.run_(cmd)
            self.assertEqual(rc, 1)
            self.assertIn("core.fsmonitor", o["sleutels"])
        self.assertFalse(os.path.exists(marker), "core.fsmonitor is uitgevoerd")
        git(self.wt, "config", "--unset", "core.fsmonitor")
        git(self.wt, "config", "core.sshCommand", "/bin/false")
        self.assertEqual(self.run_("push")[0], 1)
        git(self.wt, "config", "--unset", "core.sshCommand")
        git(self.wt, "config", "credential.helper", "!/bin/false")
        self.assertEqual(self.run_("push")[0], 1)

    def test_hooks_van_de_bouwer_draaien_niet(self):
        marker = os.path.join(self.d, "hook-gedraaid")
        for h in ("pre-push", "pre-rebase", "post-rewrite", "post-checkout"):
            p = os.path.join(self.repo, ".git", "hooks", h)
            with open(p, "w") as f:
                f.write(f"#!/bin/sh\ntouch {marker}\n")
            os.chmod(p, 0o755)
        commit(self.repo, "m.txt")
        git(self.repo, "push", "-q", "origin", "main")  # (de testopzet pusht met een hook van de testrepo: marker negeren)
        if os.path.exists(marker):
            os.remove(marker)
        git(self.wt, "fetch", "-q", "origin")
        rc, o = self.run_("rebase-push")
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(marker), "een git-hook is uitgevoerd")

    # ---- tweede review (P2-G)

    def _ext_remote(self):
        marker = os.path.join(self.d, "ext-gedraaid")
        git(self.wt, "config", "protocol.ext.allow", "always")
        script = os.path.join(self.d, "ext.sh")
        with open(script, "w") as f:
            f.write(f"#!/bin/sh\ntouch {marker}\n")
        os.chmod(script, 0o755)
        git(self.wt, "config", "remote.origin.url", "ext::" + script)
        r = subprocess.run(["git", "push", "--dry-run", "origin", "HEAD"], cwd=self.wt, env=ENV, capture_output=True, text=True)
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet: ext:: draait niet eens zonder bescherming " + r.stderr)
        os.remove(marker)
        return marker

    def test_ext_remote_en_protocol_config_wordt_geweigerd_en_niet_uitgevoerd(self):
        marker = self._ext_remote()
        for cmd in ("push", "rebase"):
            rc, o = self.run_(cmd, "--droog") if cmd == "push" else self.run_(cmd)
            self.assertEqual(rc, 1, o)
            self.assertTrue(any(k.startswith("protocol.") or k.startswith("remote.") for k in o["sleutels"]), o)
        self.assertFalse(os.path.exists(marker), "ext:: is uitgevoerd")

    def test_git_helper_staat_ext_niet_toe(self):
        """Ook zonder de config-controle: de helper zet protocol.ext.allow=never op de opdrachtregel."""
        self.enterContext(proces_env(False))
        import importlib.util
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("rebase_push", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        marker = self._ext_remote()
        m.git(self.wt, "push", "--dry-run", "origin", "HEAD")
        self.assertFalse(os.path.exists(marker), "ext:: is uitgevoerd via de helper")

    def test_script_bevat_geen_merge_of_gewone_force(self):
        tekst = open(SCRIPT, encoding="utf-8").read()
        self.assertNotIn('"merge",', tekst.replace('"merge-base"', ""))
        self.assertNotIn('"--force"', tekst)
        self.assertNotIn('"-f"', tekst)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
