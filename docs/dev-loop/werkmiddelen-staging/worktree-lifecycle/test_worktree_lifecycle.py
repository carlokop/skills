"""Tests voor worktree-lifecycle (CHG-214/215/216, WIJZIGINGEN-CHG-214-216-SPEC.md v0.3) in tijdelijke repo's.
Draaien: PYTHONDONTWRITEBYTECODE=1 python3 -I -W error::ResourceWarning test_worktree_lifecycle.py
Elke test zet het script als proces neer via een wrapper die devloop_map() en de test-constanten patcht; nooit de
echte ~/.config of een echte .devloop. Gevallen WL-nn staan in de testnaam (spec par. 7.1); een geval per test (G-12)."""
import fcntl
import json
import os
import shutil
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time
import unittest

sys.dont_write_bytecode = True  # G-12: geen __pycache__ achterlaten
HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "worktree-lifecycle.py")
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", PYTHONDONTWRITEBYTECODE="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
GIT = shutil.which("git")

# argv: 1 script, 2 devloop-map, 3 JSON met te vervangen modulewaarden ("__raise__" = functie die ZeroDivisionError geeft)
WRAPPER = ("import importlib.util, json, sys; sys.dont_write_bytecode = True; "
           "s = importlib.util.spec_from_file_location('wl', sys.argv[1]); m = importlib.util.module_from_spec(s); "
           "s.loader.exec_module(m); d = sys.argv[2]; m.devloop_map = lambda: d; "
           "def_raise = lambda *x, **y: 1 / 0; "
           "[setattr(m, k, def_raise if v == '__raise__' else v) for k, v in json.loads(sys.argv[3]).items()]; "
           "sys.argv = ['worktree-lifecycle'] + sys.argv[4:]; m.main()")
BASIS_POORT = 47000
OMGEVING = {"basis": BASIS_POORT, "stap": 10, "aantal": 14,
            "variabelen": {"WORKTREE_ID": "{id}", "WORKTREE_PORT_BASE": "{basis}", "FV_API_PORT": "{basis+1}"}}


def git(cwd, *a, **kw):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def git_rc(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, capture_output=True, text=True).returncode


def schrijf(pad, tekst="", binair=False):
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "wb" if binair else "w") as f:
        f.write(tekst)


def lees(pad):
    with open(pad) as f:
        return f.read()


def lees_bytes(pad):
    with open(pad, "rb") as f:
        return f.read()


class Basis(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="wtl-")
        self.main = os.path.join(self.d, "main")  # projectnaam voor de allowlist: main
        os.makedirs(self.main)
        git(self.main, "init", "-q", "-b", "main")
        schrijf(os.path.join(self.main, "a.txt"), "a")
        git(self.main, "add", ".")
        git(self.main, "commit", "-qm", "init")
        self.sha0 = git(self.main, "rev-parse", "HEAD")
        git(self.main, "update-ref", "refs/remotes/origin/main", self.sha0)
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(".worktrees/\n.devloop/\nnode_modules/\n")
        self.home = os.path.join(self.d, "home")
        self.map = os.path.join(self.home, ".config", "devloop")
        os.makedirs(self.map)
        self.bin = os.path.join(self.d, "bin")
        os.makedirs(self.bin)
        self.env = dict(ENV, HOME=self.home, PATH=self.bin + os.pathsep + ENV["PATH"])
        self.allowlist(OMGEVING)
        self.dl = os.path.join(self.main, ".devloop")
        self.wt = os.path.join(self.main, ".worktrees", "AB-10-AB-12")
        self.klog = os.path.join(self.d, "nep.log")
        self.lopend = os.path.join(self.dl, "lopend")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    # ---- aanroep
    def proc(self, *a, const=None, env=None):
        return subprocess.run([sys.executable, "-W", "error::ResourceWarning", "-I", "-c", WRAPPER, SCRIPT, self.map,
                               json.dumps(const or {}), *a], env=env or self.env, capture_output=True, text=True)

    def run_(self, *a, const=None, env=None):
        r = self.proc(*a, const=const, env=env)
        self.assertEqual(r.stderr, "", "stderr niet leeg")
        try:
            return r.returncode, json.loads(r.stdout)
        except ValueError:
            self.fail(f"geen JSON op stdout: {r.stdout!r}")

    # ---- opzet
    def allowlist(self, omgeving, naam="allowlist-main.json"):
        d = {"exact": []}
        if omgeving is not None:
            d["omgeving"] = omgeving
        pad = os.path.join(self.map, naam)
        if os.path.lexists(pad):
            os.remove(pad)
        schrijf(pad, json.dumps(d))

    def negeer(self, regel):
        with open(os.path.join(self.main, ".git", "info", "exclude"), "a") as f:
            f.write(regel + "\n")

    def negeer_devloop(self):
        self.negeer(".devloop/")

    def negeer_env(self):
        self.negeer(".env")

    def feature(self, naam="feature/ab-10", commit=True):
        """Featurebranch; met commit (f.txt) of gelijk aan main."""
        if git_rc(self.main, "rev-parse", "--verify", "-q", "refs/heads/" + naam) == 0:
            return naam
        if not commit:
            git(self.main, "branch", naam, "main")
            return naam
        git(self.main, "branch", naam, "main")
        git(self.main, "switch", "-q", naam)
        schrijf(os.path.join(self.main, "f.txt"), "f")
        git(self.main, "add", "f.txt")
        git(self.main, "commit", "-qm", "feature")
        git(self.main, "switch", "-q", "main")
        return naam

    def maak(self, branch="feat/12-login", epic="AB-10", taak="AB-12", van=None, *extra, **kw):
        van = van or self.feature()
        return self.run_("maak-taak", "--repo", self.main, "--epic", epic, "--taak", taak, "--branch", branch,
                         "--van", van, *extra, **kw)

    def register(self):
        return json.load(open(os.path.join(self.dl, "poortblokken.json")))

    def omgeving_pad(self, naam="AB-10-AB-12"):
        return os.path.join(self.dl, "omgeving", naam + ".env")

    def worktrees(self):
        return [r[9:] for r in git(self.main, "worktree", "list", "--porcelain").splitlines() if r.startswith("worktree ")]

    def branch_bestaat(self, b):
        return git_rc(self.main, "rev-parse", "--verify", "-q", "refs/heads/" + b) == 0

    def bezet(self, poort):
        s = socket.socket()
        s.bind(("127.0.0.1", poort))
        s.listen()
        self.addCleanup(s.close)

    def remote_ref(self, naam, ouder=None, datum=None):
        """Commit zonder branch, als refs/remotes/origin/<naam> (geen echte remote nodig)."""
        env = dict(ENV, **({"GIT_COMMITTER_DATE": datum} if datum else {}))
        boom = git(self.main, "rev-parse", "main^{tree}")
        sha = subprocess.run(["git", "commit-tree", boom, "-p", ouder or self.sha0, "-m", naam], cwd=self.main, env=env,
                             check=True, capture_output=True, text=True).stdout.strip()
        git(self.main, "update-ref", "refs/remotes/origin/" + naam, sha)
        return sha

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


def leven_merkteken(d, key, soort, pid=None, pid_start=None, hartslag=None):
    """Schrijft een lopend-merkteken zoals limiet-poort par. 4.6; standaard van dit testproces (levend)."""
    pid = pid or os.getpid()
    if pid_start is None:
        with open(f"/proc/{pid}/stat", "rb") as f:
            t = f.read().decode()
        pid_start = int(t[t.rindex(")") + 1:].split()[19])
    nu = time.time()
    schrijf(os.path.join(d, "lopend", f"{key}-{soort}-{pid}.json"), json.dumps(
        {"versie": 1, "key": key, "soort": soort, "pid": pid, "pid_start": pid_start, "start": nu,
         "hartslag": nu if hartslag is None else hartslag, "verzoek_id": None}))


class FeatureBranch(Basis):
    def fb(self, f="feature/ab-10", basis="main"):
        return self.run_("featurebranch", "--repo", self.main, "--branch", f, "--basis", basis)

    def test_wl01_featurebranch_van_origin_en_niet_van_de_lokale_basis(self):
        schrijf(os.path.join(self.main, "x.txt"), "x")
        git(self.main, "add", "x.txt")
        git(self.main, "commit", "-qm", "lokaal voor")
        lokaal = git(self.main, "rev-parse", "HEAD")
        self.assertNotEqual(lokaal, self.sha0)
        rc, o = self.fb()
        self.assertEqual((rc, o["uitkomst"], o["sha"], o["van"]), (0, "gemaakt", self.sha0, "origin/main"), o)
        self.assertEqual(git(self.main, "rev-parse", "refs/heads/feature/ab-10"), self.sha0)
        self.assertEqual(len(self.worktrees()), 1)
        self.assertEqual(git(self.main, "rev-parse", "HEAD"), lokaal)
        self.assertEqual(git(self.main, "symbolic-ref", "--short", "HEAD"), "main")
        self.assertEqual(git(self.main, "remote"), "")  # geen remote, niets te pushen

    def test_wl02_featurebranch_bestaat_lokaal(self):
        self.fb()
        git(self.main, "branch", "-f", "feature/ab-10", "main")
        sha = git(self.main, "rev-parse", "feature/ab-10")
        rc, o = self.fb()
        self.assertEqual((rc, o["uitkomst"], o["sha"]), (0, "al_aanwezig", sha), o)
        self.assertEqual(git(self.main, "rev-parse", "feature/ab-10"), sha)

    def test_wl03_featurebranch_main_wordt_geweigerd(self):
        self.assertEqual(self.fb("main", "develop")[0], 1)

    def test_wl03_featurebranch_master_wordt_geweigerd(self):
        self.assertEqual(self.fb("master", "develop")[0], 1)

    def test_wl03_featurebranch_gelijk_aan_basis_wordt_geweigerd(self):
        git(self.main, "update-ref", "refs/remotes/origin/develop", self.sha0)
        rc, o = self.fb("develop", "develop")
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertFalse(self.branch_bestaat("develop"))

    def test_wl04_basis_onbekend(self):
        rc, o = self.fb(basis="bestaat-niet")
        self.assertEqual((rc, o["uitkomst"]), (1, "basis_onbekend"), o)

    def test_wl05_alleen_origin_f_bestaat(self):
        git(self.main, "update-ref", "refs/remotes/origin/feature/ab-10", self.sha0)
        rc, o = self.fb()
        self.assertEqual((rc, o["uitkomst"]), (1, "bestaat_op_origin"), o)
        self.assertFalse(self.branch_bestaat("feature/ab-10"))

    def test_extra_featurebranch_weigert_ongeldige_namen_als_invoerfout(self):
        for f in ("-x", "a..b", "x.lock"):
            self.assertEqual(self.run_("featurebranch", "--repo", self.main, "--branch=" + f, "--basis", "main")[0], 2, f)

    def test_extra_repo_moet_de_hoofdworktree_zijn(self):
        wt = self.plain_wt()
        rc, o = self.run_("featurebranch", "--repo", wt, "--branch", "feature/x", "--basis", "main")
        self.assertEqual((rc, o["uitkomst"]), (2, "invoerfout"), o)
        self.assertFalse(self.branch_bestaat("feature/x"))

    def plain_wt(self, naam="AB-10-AB-12", branch="task/x"):
        pad = os.path.join(self.main, ".worktrees", naam)
        git(self.main, "worktree", "add", "-q", "-b", branch, pad, "main")
        return pad


class MaakPlan(Basis):
    def plan(self, s="S3", p=None, prefix="plan-", basis="main", **kw):
        return self.run_("maak-plan", "--repo", self.main, "--slice", s, "--branch", p or "plan-" + s, "--basis", basis,
                         "--plan-prefix", prefix, **kw)

    def test_wl06_maak_plan_zonder_open_planbranches(self):
        rc, o = self.plan()
        pad = os.path.join(self.main, ".worktrees", "plan-S3")
        self.assertEqual((rc, o["uitkomst"], o["worktree"]), (0, "gemaakt", pad), o)
        self.assertEqual(git(pad, "symbolic-ref", "--short", "HEAD"), "plan-S3")
        self.assertEqual(git(pad, "rev-parse", "HEAD"), self.sha0)
        self.assertEqual(o["start"], {"ref": "origin/main", "sha": self.sha0})
        self.assertFalse(os.path.lexists(os.path.join(pad, ".env")))
        self.assertFalse(os.path.exists(os.path.join(self.dl, "omgeving")))
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))

    def test_wl07_start_is_de_nieuwste_open_planbranch(self):
        self.remote_ref("plan-S1", datum="2026-01-01T00:00:00")
        git(self.main, "update-ref", "refs/remotes/origin/main",
            self.remote_ref("tmp", ouder=git(self.main, "rev-parse", "refs/remotes/origin/plan-S1")))
        self.remote_ref("plan-S2", datum="2026-02-01T00:00:00")
        s2b = self.remote_ref("plan-S2b", datum="2026-03-01T00:00:00")
        rc, o = self.plan()
        self.assertEqual(rc, 0, o)
        self.assertEqual(o["start"]["sha"], s2b)
        self.assertEqual(o["open_planbranches"], ["plan-S2", "plan-S2b"])

    def test_extra_gelijke_committerdatum_hoogste_naam_wint(self):
        self.remote_ref("plan-S2", datum="2026-02-01T00:00:00")
        s2b = self.remote_ref("plan-S2b", datum="2026-02-01T00:00:00")
        self.assertEqual(self.plan()[1]["start"]["sha"], s2b)

    def test_wl08_origin_planbranch_bestaat_lokaal_niet(self):
        sha = self.remote_ref("plan-S3")
        rc, o = self.plan()
        self.assertEqual(rc, 0, o)
        self.assertEqual(git(self.main, "rev-parse", "refs/heads/plan-S3"), sha)
        self.assertEqual(git(o["worktree"], "rev-parse", "HEAD"), sha)

    def test_wl09_lokale_planbranch_wijkt_af_van_origin(self):
        origin = self.remote_ref("plan-S3")
        git(self.main, "branch", "plan-S3", "main")
        rc, o = self.plan()
        self.assertEqual((rc, o["uitkomst"]), (1, "lokaal_wijkt_af"), o)
        self.assertIn(origin, json.dumps(o))
        self.assertIn(self.sha0, json.dumps(o))
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "plan-S3")))

    def test_wl10_er_is_al_een_andere_planwerkmap(self):
        self.assertEqual(self.plan("S2")[0], 0)
        rc, o = self.plan("S3")
        self.assertEqual((rc, o["uitkomst"], o["pad"]), (1, "andere_planwerkmap", os.path.join(self.main, ".worktrees", "plan-S2")), o)

    def test_wl11_maak_plan_twee_keer(self):
        self.plan()
        rc, o = self.plan()
        self.assertEqual((rc, o["uitkomst"]), (0, "al_aanwezig"), o)

    def test_extra_maak_plan_zelfde_pad_andere_branch(self):
        self.plan()
        git(self.main, "branch", "plan-S3b", "main")
        rc, o = self.plan("S3", p="plan-S3b")
        self.assertEqual((rc, o["uitkomst"]), (1, "andere_branch"), o)

    def test_extra_branch_moet_met_de_prefix_beginnen(self):
        rc, o = self.plan("S3", p="andere-S3")
        self.assertEqual(rc, 2, o)
        self.assertFalse(self.branch_bestaat("andere-S3"))

    def test_extra_slice_met_pad_trucs_is_invoerfout(self):
        for s in ("a/b", "..", "-x", "a..b", ""):
            self.assertEqual(self.plan(s, p="plan-x")[0], 2, repr(s))

    def test_extra_lokale_planbranch_zonder_origin_wordt_niet_hergebruikt(self):
        git(self.main, "branch", "plan-S3", "main")
        rc, o = self.plan()
        self.assertEqual((rc, o["uitkomst"]), (1, "bestaat_lokaal"), o)

    def test_extra_maak_plan_weigert_zonder_ignore_regel_voor_worktrees(self):
        os.remove(os.path.join(self.main, ".git", "info", "exclude"))
        rc, o = self.plan()
        self.assertEqual((rc, o["uitkomst"]), (1, "worktrees_niet_genegeerd"), o)

    def test_wl60_riskante_config_bij_maak_plan(self):
        marker = self._filter(self.main)
        rc, o = self.plan()
        self.assertEqual(rc, 1, o)
        self.assertEqual(o["uitslag"], "GEWEIGERD")
        self.assertIn("filter.x.clean", " ".join(o["sleutels"]))
        self.assertFalse(os.path.exists(marker))


class MaakTaak(Basis):
    def test_wl12_maak_taak_nieuw(self):
        feat = self.feature()
        rc, o = self.maak(van=feat)
        self.assertEqual((rc, o["uitkomst"], o["branch_status"]), (0, "gemaakt", "nieuw"), o)
        self.assertEqual(o["worktree"], self.wt)
        self.assertEqual(git(self.wt, "symbolic-ref", "--short", "HEAD"), "feat/12-login")
        self.assertEqual(git(self.wt, "rev-parse", "HEAD"), git(self.main, "rev-parse", feat))
        self.assertEqual(o["start_sha"], git(self.main, "rev-parse", feat))
        self.assertEqual((o["poortblok"]["index"], o["poortblok"]["basis"], o["id"]), (0, BASIS_POORT, "ab_10_ab_12"))
        self.assertEqual(o["omgeving"], self.omgeving_pad())
        regels = lees(self.omgeving_pad()).splitlines()
        self.assertEqual(regels, ['WORKTREE_ID="ab_10_ab_12"', 'WORKTREE_PORT_BASE="47000"', 'FV_API_PORT="47001"'])
        self.assertEqual(stat.S_IMODE(os.stat(self.omgeving_pad()).st_mode), 0o600)
        self.assertEqual(o["variabelen"]["FV_API_PORT"], "47001")
        self.assertEqual(self.register()["blokken"]["0"]["naam"], "AB-10-AB-12")
        self.assertEqual(self.register()["blokken"]["0"]["soort"], "taak")
        self.assertEqual(self.register()["blokken"]["0"]["key"], "AB-12")
        self.assertEqual(git(self.wt, "status", "--porcelain", "-uall", "--ignored"), "")
        self.assertEqual(sorted(os.listdir(self.wt)), [".git", "a.txt", "f.txt"])

    def test_wl13_tweede_taak_krijgt_blok_1(self):
        self.maak()
        rc, o = self.maak("task/2", taak="AB-13")
        self.assertEqual((rc, o["poortblok"]["index"], o["poortblok"]["basis"]), (0, 1, BASIS_POORT + 10), o)

    def test_wl14_bezette_poort_slaat_een_blok_over(self):
        self.maak()
        self.maak("task/2", taak="AB-13")
        self.bezet(BASIS_POORT + 21)  # {basis+1} van blok 2
        rc, o = self.maak("task/3", taak="AB-14")
        self.assertEqual((rc, o["poortblok"]["index"], o["overgeslagen"]), (0, 3, [2]), o)

    def test_wl15_maak_taak_opnieuw_met_dezelfde_gegevens(self):
        self.maak()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"], o["poortblok"]["index"]), (0, "al_aanwezig", 0), o)
        self.assertEqual(len(self.register()["blokken"]), 1)

    def test_wl16_al_aanwezig_herstelt_het_omgevingsbestand(self):
        self.maak()
        voor = lees(self.omgeving_pad())
        os.remove(self.omgeving_pad())
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (0, "al_aanwezig"), o)
        self.assertEqual(lees(self.omgeving_pad()), voor)

    def test_extra_al_aanwezig_herstelt_de_registerregel(self):
        self.maak()
        os.remove(os.path.join(self.dl, "poortblokken.json"))
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"], o["poortblok"]["index"]), (0, "al_aanwezig", 0), o)
        self.assertEqual(self.register()["blokken"]["0"]["naam"], "AB-10-AB-12")

    def test_wl17_pad_is_een_worktree_op_een_andere_branch(self):
        git(self.main, "worktree", "add", "-q", "-b", "andere", self.wt, "main")
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (1, "andere_branch"), o)
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))

    def test_extra_pad_bestaat_maar_is_geen_worktree(self):
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (1, "pad_bestaat"), o)

    def test_wl18_bestaande_branch_wordt_hergebruikt(self):
        feat = self.feature()
        git(self.main, "branch", "feat/12-login", "main")
        rc, o = self.maak(van=feat)
        self.assertEqual((rc, o["branch_status"]), (0, "bestaand"), o)
        self.assertEqual(o["start_sha"], git(self.main, "rev-parse", "feat/12-login"))
        self.assertNotEqual(o["start_sha"], git(self.main, "rev-parse", feat))
        self.assertEqual(git(self.wt, "symbolic-ref", "--short", "HEAD"), "feat/12-login")

    def test_wl19_branch_staat_elders_uitgecheckt(self):
        self.feature()
        elders = os.path.join(self.d, "elders")
        git(self.main, "worktree", "add", "-q", "-b", "feat/12-login", elders, "main")
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"], o["pad"]), (1, "uitgecheckt_elders", elders), o)
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))

    def test_wl20_alle_blokken_bezet(self):
        for i in range(14):
            self.bezet(BASIS_POORT + 10 * i)
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (1, "geen_vrij_poortblok"), o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    # ---- omgevingsinstelling (par. 2.4)
    def omg(self, **wijzig):
        o = json.loads(json.dumps(OMGEVING))
        o.update(wijzig)
        self.allowlist(o)

    def ongeldig(self, **kw):
        self.feature()
        rc, o = self.maak(**kw)
        self.assertEqual((rc, o["uitkomst"]), (1, "omgeving_ongeldig"), o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    def test_wl21_verboden_variabele_ld_preload(self):
        self.omg(variabelen={"LD_PRELOAD": "{id}"})
        self.ongeldig()

    def test_wl22_verboden_variabele_in_andere_hoofdletters(self):
        self.omg(variabelen={"Ld_Preload": "{id}"})
        self.ongeldig()

    def test_wl23_hoofd_en_kleine_letters_en_plaatshouders(self):
        self.omg(variabelen={"ConnectionStrings__Default": "Host=localhost;Port={basis+3};Database=fv_{id}"})
        rc, o = self.maak()
        self.assertEqual(rc, 0, o)
        self.assertEqual(o["variabelen"], {"ConnectionStrings__Default": "Host=localhost;Port=47003;Database=fv_ab_10_ab_12"})
        self.assertEqual(lees(self.omgeving_pad()), 'ConnectionStrings__Default="Host=localhost;Port=47003;Database=fv_ab_10_ab_12"\n')

    def test_wl24_waarde_met_commandosubstitutie(self):
        self.omg(variabelen={"X": "$(id)"})
        self.ongeldig()

    def test_wl25_plaatshouder_buiten_de_stap(self):
        self.omg(variabelen={"X": "{basis+10}"})
        self.ongeldig()

    def test_wl26_reeks_voorbij_poort_65535(self):
        self.omg(basis=65000, stap=10, aantal=100)
        self.ongeldig()

    def test_wl27_omgeving_ontbreekt(self):
        self.allowlist(None)
        self.ongeldig()

    def test_wl28_aantal_te_klein(self):
        self.omg(aantal=13)
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (1, "te_weinig_poortblokken"), o)
        self.assertFalse(os.path.exists(self.wt))

    def test_wl29_allowlist_is_een_symlink_naar_buiten_devloop_map(self):
        buiten = os.path.join(self.d, "buiten.json")
        schrijf(buiten, json.dumps({"exact": [], "omgeving": OMGEVING}))
        os.remove(os.path.join(self.map, "allowlist-main.json"))
        os.symlink(buiten, os.path.join(self.map, "allowlist-main.json"))
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    def test_wl30_allowlist_heet_naar_een_ander_project(self):
        self.allowlist(OMGEVING, "allowlist-ander.json")
        os.remove(os.path.join(self.map, "allowlist-main.json"))
        os.symlink(os.path.join(self.map, "allowlist-ander.json"), os.path.join(self.map, "allowlist-main.json"))
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertFalse(os.path.exists(self.wt))

    def test_extra_allowlist_ontbreekt(self):
        os.remove(os.path.join(self.map, "allowlist-main.json"))
        self.ongeldig()

    def test_extra_aantal_nul_is_ongeldig(self):
        self.omg(aantal=0)
        self.ongeldig()

    def test_extra_waarde_boven_200_tekens_na_invullen(self):
        self.omg(variabelen={"X": "a" * 195 + "{id}"})
        self.ongeldig()

    def test_extra_meer_dan_50_variabelen(self):
        self.omg(variabelen={f"V{i}": "{id}" for i in range(51)})
        self.ongeldig()

    def test_extra_verboden_voorvoegsel_git_en_options(self):
        for naam in ("GIT_DIR", "NODE_OPTIONS", "path", "Dotnet_Root"):
            self.omg(variabelen={naam: "{id}"})
            self.ongeldig()

    def test_extra_naam_met_streepje_is_ongeldig(self):
        self.omg(variabelen={"A-B": "{id}"})
        self.ongeldig()

    # ---- register en omgevingsmap
    def register_stuk(self, tekst, binair=False):
        pad = os.path.join(self.dl, "poortblokken.json")
        schrijf(pad, tekst, binair)
        return pad

    def stuk(self):
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))
        self.assertFalse(os.path.exists(self.omgeving_pad()))

    def test_wl55_register_is_geen_json(self):
        pad = self.register_stuk("{niet json")
        self.stuk()
        self.assertEqual(lees(pad), "{niet json")

    def test_wl55_register_heeft_versie_2(self):
        pad = self.register_stuk(json.dumps({"versie": 2, "blokken": {}}))
        self.stuk()
        self.assertEqual(json.loads(lees(pad))["versie"], 2)

    def test_wl55_register_groter_dan_64_kb(self):
        tekst = json.dumps({"versie": 1, "blokken": {}, "ruimte": "x" * 70000})
        pad = self.register_stuk(tekst)
        self.stuk()
        self.assertEqual(lees(pad), tekst)

    def test_wl55_register_is_een_symlink(self):
        echt = os.path.join(self.d, "echt.json")
        schrijf(echt, json.dumps({"versie": 1, "blokken": {}}))
        os.makedirs(self.dl, exist_ok=True)
        os.symlink(echt, os.path.join(self.dl, "poortblokken.json"))
        self.stuk()
        self.assertEqual(json.loads(lees(echt)), {"versie": 1, "blokken": {}})

    def test_extra_register_met_dubbele_naam_is_ongeldig(self):
        blok = {"naam": "X-1-X-2", "key": "X-2", "soort": "taak", "sinds": 1.0}
        self.register_stuk(json.dumps({"versie": 1, "blokken": {"0": blok, "1": blok}}))
        self.stuk()

    def test_wl56_een_ander_proces_houdt_de_registerlock_vast(self):
        os.makedirs(self.dl, exist_ok=True)
        fd = os.open(os.path.join(self.dl, "poortblokken.lock"), os.O_RDWR | os.O_CREAT, 0o600)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        self.feature()
        t = time.time()
        rc, o = self.maak(const={"REGISTER_WACHT_S": 1})
        self.assertEqual((rc, o["uitkomst"]), (2, "register_bezet"), o)
        self.assertLess(time.time() - t, 4)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))

    def test_wl57_omgevingsmap_is_een_symlink(self):
        buiten = os.path.join(self.d, "buiten")
        os.makedirs(buiten)
        os.makedirs(self.dl)
        os.symlink(buiten, os.path.join(self.dl, "omgeving"))
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertEqual(os.listdir(buiten), [])
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    def test_wl58_devloop_zelf_is_een_symlink(self):
        buiten = os.path.join(self.d, "buiten")
        os.makedirs(buiten)
        os.symlink(buiten, self.dl)
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertEqual(os.listdir(buiten), [])
        self.assertFalse(os.path.exists(self.wt))

    def test_extra_omgevingsbestand_als_symlink_draait_de_worktree_terug(self):
        self.feature()
        os.makedirs(os.path.join(self.dl, "omgeving"))
        doel = os.path.join(self.d, "doel.env")
        schrijf(doel, "X=1\n")
        os.symlink(doel, self.omgeving_pad())
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertEqual(lees(doel), "X=1\n")
        self.assertFalse(os.path.exists(self.wt))
        self.assertNotIn(self.wt, self.worktrees())
        self.assertFalse(self.branch_bestaat("feat/12-login"))
        self.assertEqual(self.register()["blokken"], {})  # blok weer vrij

    def test_p3_5_allowlist_met_goede_naam_maar_symlink_naar_buiten(self):
        buiten = os.path.join(self.d, "buiten", "allowlist-main.json")
        schrijf(buiten, json.dumps({"exact": [], "omgeving": OMGEVING}))
        os.remove(os.path.join(self.map, "allowlist-main.json"))
        os.symlink(buiten, os.path.join(self.map, "allowlist-main.json"))
        self.feature()
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"]), (1, "allowlist_geweigerd"), o)
        self.assertFalse(os.path.exists(self.wt))

    def test_p2_2_al_aanwezig_herschrijft_het_omgevingsbestand_bij_een_nieuw_blok(self):
        self.maak()
        blok = self.register()["blokken"]["0"]
        schrijf(os.path.join(self.dl, "poortblokken.json"), json.dumps({"versie": 1, "blokken": {"0": dict(blok, naam="X-1-X-2")}}))
        rc, o = self.maak()
        self.assertEqual((rc, o["uitkomst"], o["poortblok"]["basis"]), (0, "al_aanwezig", BASIS_POORT + 10), o)
        self.assertEqual(lees(self.omgeving_pad()).splitlines(),
                         ['WORKTREE_ID="ab_10_ab_12"', 'WORKTREE_PORT_BASE="47010"', 'FV_API_PORT="47011"'])

    def test_p2_2_al_aanwezig_laat_een_kloppend_omgevingsbestand_ongemoeid(self):
        self.maak()
        st = os.stat(self.omgeving_pad()).st_mtime_ns
        self.maak()
        self.assertEqual(os.stat(self.omgeving_pad()).st_mtime_ns, st)

    def test_wl59_riskante_config_bij_maak_taak(self):
        self.feature()
        marker = self._filter(self.main)
        rc, o = self.maak()
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertIn("filter.x.clean", " ".join(o["sleutels"]))
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")
        self.assertFalse(os.path.exists(self.wt))

    def test_wl62_git_time_out(self):
        schrijf(os.path.join(self.bin, "git"), f'#!/bin/sh\nfor a in "$@"; do [ "$a" = for-each-ref ] && exec sleep 30; done\nexec {GIT} "$@"\n')
        os.chmod(os.path.join(self.bin, "git"), 0o755)
        t = time.time()
        rc, o = self.run_("maak-plan", "--repo", self.main, "--slice", "S3", "--branch", "plan-S3", "--basis", "main",
                          "--plan-prefix", "plan-", const={"GIT_TIMEOUT_S": 1})
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (2, "FOUT", "git_timeout"), o)
        self.assertLess(time.time() - t, 20)

    def test_wl53_ongeldige_epic_en_taak(self):
        self.feature()
        self.assertEqual(self.maak(epic="ab-1")[0], 2)
        self.assertEqual(self.maak(taak="AB-1/../x")[0], 2)
        self.assertFalse(os.path.exists(os.path.join(self.main, ".worktrees", "ab-1-AB-12")))

    def test_extra_repo_is_niet_de_hoofdworktree(self):
        self.feature()
        pad = self.wt
        git(self.main, "worktree", "add", "-q", "-b", "andere", pad, "main")
        rc, o = self.run_("maak-taak", "--repo", pad, "--epic", "AB-10", "--taak", "AB-13", "--branch", "t/2", "--van", "feature/ab-10")
        self.assertEqual((rc, o["uitkomst"]), (2, "invoerfout"), o)

    def test_extra_worktrees_is_een_symlink(self):
        shutil.rmtree(os.path.join(self.main, ".worktrees"), ignore_errors=True)
        buiten = os.path.join(self.d, "buiten")
        os.makedirs(buiten)
        os.symlink(buiten, os.path.join(self.main, ".worktrees"))
        self.feature()
        rc, o = self.maak()
        self.assertEqual(rc, 1, o)
        self.assertEqual(os.listdir(buiten), [])

    # ---- gemigreerd van `maak` (par. 7): --van, branch- en defaultnamen
    def test_maak_taak_weigert_dubbele_branch_en_default_en_optiebranch(self):
        self.feature()
        self.assertEqual(self.maak()[0], 0)
        self.assertEqual(self.maak(taak="AB-13")[0], 1)  # branch bestaat al en staat uitgecheckt
        self.assertEqual(self.maak("main", taak="AB-14")[0], 1)
        self.assertEqual(self.run_("maak-taak", "--repo", self.main, "--epic", "AB-10", "--taak", "AB-15", "--branch=-x",
                                   "--van", "feature/ab-10")[0], 2)

    def test_default_die_als_git_optie_gelezen_kan_worden_wordt_geweigerd(self):
        self.feature()
        for d in ("-x", "--output=/dev/null", "a..b"):
            rc, _ = self.maak("feat/z", "AB-10", "AB-12", None, "--default=" + d)
            self.assertEqual(rc, 2, d)
            self.assertFalse(os.path.exists(self.wt))

    def test_maak_taak_van_weigert_onbestaande_branch(self):
        rc, o = self.maak(van="feature/bestaat-niet")
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    def test_maak_taak_van_gelijk_aan_main_master_of_default(self):
        git(self.main, "branch", "master", "main")
        git(self.main, "branch", "ontwikkel", "main")
        for van, extra in (("main", []), ("master", []), ("ontwikkel", ["--default", "ontwikkel"])):
            rc, o = self.maak("feat/12-login", "AB-10", "AB-12", van, *extra)
            self.assertEqual(rc, 1, (van, o))
            self.assertFalse(os.path.exists(self.wt), van)

    def test_maak_taak_van_die_als_git_optie_gelezen_kan_worden(self):
        for van in ("-x", "--output=/dev/null", "a..b"):
            rc, _ = self.run_("maak-taak", "--repo", self.main, "--epic", "AB-10", "--taak", "AB-12", "--branch", "feat/z", "--van=" + van)
            self.assertEqual(rc, 2, van)
            self.assertFalse(os.path.exists(self.wt))

    def test_maak_taak_branch_gelijk_aan_van_wordt_geweigerd(self):
        feat = self.feature()
        self.assertEqual(self.maak(feat)[0], 1)

    def test_maak_taak_weigert_zonder_ignore_regel_en_schrijft_gitignore_niet(self):
        self.feature()
        os.remove(os.path.join(self.main, ".git", "info", "exclude"))
        rc, o = self.maak()
        self.assertEqual(rc, 1, o)
        self.assertIn(".worktrees", o["reden"])
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(os.path.exists(os.path.join(self.main, ".gitignore")))
        schrijf(os.path.join(self.main, ".gitignore"), ".worktrees/\n.devloop/\n")  # via .gitignore genegeerd is ook goed
        self.assertEqual(self.maak()[0], 0)

    # ---- gemigreerd: --env-van
    def env_bron(self, naam=".env", tekst="GEHEIM=hunter2\n"):
        pad = os.path.join(self.main, naam)
        schrijf(pad, tekst)
        return pad

    def test_env_van_kopieert_binnen_de_repo_zonder_inhoud_te_loggen(self):
        self.negeer_env()
        bron = self.env_bron()
        self.feature()
        r = self.proc("maak-taak", "--repo", self.main, "--epic", "AB-10", "--taak", "AB-12", "--branch", "task/1",
                      "--van", "feature/ab-10", "--env-van", bron)
        self.assertEqual(r.returncode, 0, r.stdout)
        o = json.loads(r.stdout)
        doel = os.path.join(self.wt, ".env")
        self.assertEqual(lees(doel), "GEHEIM=hunter2\n")
        self.assertEqual(o["env"], {"bron": bron, "doel": doel, "gekopieerd": True})
        self.assertNotIn("hunter2", r.stdout)
        self.assertNotIn("hunter2", r.stderr)
        self.assertEqual(os.stat(doel).st_mode & 0o077, 0)  # alleen de eigenaar

    def test_env_van_zonder_optie_kopieert_niets(self):
        self.env_bron()
        o = self.maak()[1]
        self.assertFalse(os.path.exists(os.path.join(self.wt, ".env")))
        self.assertNotIn("env", o)

    def afgewezen(self, bron, tekst):
        self.negeer_env()
        self.feature()
        rc, o = self.maak("feat/12-login", "AB-10", "AB-12", None, "--env-van", bron)
        self.assertEqual(rc, 1, o)
        self.assertIn(tekst, o["reden"])
        self.assertFalse(os.path.exists(self.wt))
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))
        return o

    def test_env_van_weigert_bron_buiten_de_repo(self):
        buiten = os.path.join(self.d, "buiten.env")
        schrijf(buiten, "X=1")
        self.afgewezen(buiten, "niet binnen de hoofdrepo")
        self.afgewezen(os.path.join(self.main, "..", "buiten.env"), "niet binnen de hoofdrepo")  # '..' telt mee

    def test_env_van_weigert_bron_in_een_symlinkmap_naar_buiten(self):
        schrijf(os.path.join(self.d, "elders", ".env"), "X=1")
        os.symlink(os.path.join(self.d, "elders"), os.path.join(self.main, "schakel"))
        self.afgewezen(os.path.join(self.main, "schakel", ".env"), "niet binnen de hoofdrepo")

    def test_env_van_weigert_symlink_ook_naar_een_bestand_binnen_de_repo(self):
        echt = self.env_bron(".env.echt")
        link = os.path.join(self.main, ".env")
        os.symlink(echt, link)
        self.afgewezen(link, "symlink")

    def test_env_van_weigert_bron_die_geen_bestand_is_of_ontbreekt(self):
        self.afgewezen(os.path.join(self.main, "ontbreekt.env"), "geen bestaand bestand")
        self.afgewezen(self.main, "niet binnen")

    def test_env_van_overschrijft_nooit_een_bestaand_doel(self):
        self.negeer_env()
        schrijf(os.path.join(self.main, ".env"), "VAN_GIT=1\n")  # .env staat in git: komt mee in de worktree
        git(self.main, "add", "-f", ".env")
        git(self.main, "commit", "-qm", "env")
        bron = self.env_bron(".env.lokaal", "LOKAAL=2\n")
        git(self.main, "update-ref", "refs/remotes/origin/main", git(self.main, "rev-parse", "main"))
        self.feature()
        git(self.main, "branch", "-f", "feature/ab-10", "main")
        rc, o = self.maak("feat/12-login", "AB-10", "AB-12", "feature/ab-10", "--env-van", bron)
        self.assertEqual(rc, 1, o)
        self.assertIn("bestaat al", o["reden"])
        self.assertFalse(os.path.exists(self.wt))  # niets half gemaakt
        self.assertEqual(lees(os.path.join(self.main, ".env")), "VAN_GIT=1\n")

    def test_env_van_weigert_als_env_niet_genegeerd_wordt_en_ruimt_op(self):
        bron = self.env_bron()  # .env wordt NIET genegeerd
        self.feature()
        rc, o = self.maak("feat/12-login", "AB-10", "AB-12", None, "--env-van", bron)
        self.assertEqual(rc, 1, o)
        self.assertEqual((o["reden"], o["uitkomst"]), ("env_niet_genegeerd", "env_niet_genegeerd"))
        self.assertNotIn("hunter2", json.dumps(o))
        self.assertFalse(os.path.exists(self.wt))  # worktree weer weg
        self.assertNotIn(self.wt, self.worktrees())
        self.assertFalse(self.branch_bestaat("feat/12-login"))  # branch ook weg
        self.assertEqual(self.register()["blokken"], {})  # blok weer vrij
        self.assertFalse(os.path.exists(self.omgeving_pad()))
        self.negeer_env()
        self.assertEqual(self.maak("feat/12-login", "AB-10", "AB-12", None, "--env-van", bron)[0], 0)  # daarna wel

    def test_env_kopie_gebruikt_o_excl_ook_als_het_doel_na_de_voorcontrole_verschijnt(self):
        import importlib.util
        self.negeer_env()
        bron = self.env_bron(".env.lokaal", "LOKAAL=2\n")
        self.feature()
        spec = importlib.util.spec_from_file_location("wtl", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.devloop_map = lambda: self.map
        echte_git = m.git

        def git_race(cwd, *a, **kw):
            r = echte_git(cwd, *a, **kw)
            if a[:2] == ("worktree", "add"):
                with open(os.path.join(self.wt, ".env"), "w") as f:
                    f.write("ANDER=1\n")
            return r
        m.git = git_race
        o, code = m.run(["maak-taak", "--repo", self.main, "--epic", "AB-10", "--taak", "AB-12", "--branch", "task/1",
                         "--van", "feature/ab-10", "--env-van", bron])
        self.assertEqual(code, 0, o)
        self.assertFalse(o["env"]["gekopieerd"])
        self.assertEqual(lees(os.path.join(self.wt, ".env")), "ANDER=1\n")  # niet overschreven


class Integratie(Basis):
    def nieuw_commit(self, naam="n.txt"):
        schrijf(os.path.join(self.main, naam), naam)
        git(self.main, "add", naam)
        git(self.main, "commit", "-qm", naam)
        return git(self.main, "rev-parse", "HEAD")

    def integ(self, sha=None, epic="AB-10", **kw):
        return self.run_("maak-integratie", "--repo", self.main, "--epic", epic, "--sha", sha or self.sha0, **kw)

    @property
    def iwt(self):
        return os.path.join(self.main, ".worktrees", "AB-10-integratie")

    def test_wl63_maak_integratie(self):
        rc, o = self.integ()
        self.assertEqual((rc, o["uitkomst"], o["worktree"]), (0, "gemaakt", self.iwt), o)
        self.assertEqual(git(self.iwt, "rev-parse", "HEAD"), self.sha0)
        self.assertNotEqual(git_rc(self.iwt, "symbolic-ref", "-q", "HEAD"), 0)  # losgekoppeld
        blok = self.register()["blokken"][str(o["poortblok"]["index"])]
        self.assertEqual((blok["soort"], blok["key"], blok["naam"]), ("integratie", "AB-10", "AB-10-integratie"))
        self.assertEqual(o["id"], "ab_10_integratie")

    def test_wl64_maak_integratie_opnieuw_op_dezelfde_sha(self):
        self.integ()
        rc, o = self.integ()
        self.assertEqual((rc, o["uitkomst"]), (0, "al_aanwezig"), o)

    def test_wl65_maak_integratie_opnieuw_op_andere_sha(self):
        self.integ()
        rc, o = self.integ(self.nieuw_commit())
        self.assertEqual((rc, o["uitkomst"]), (1, "andere_sha"), o)

    def test_extra_maak_integratie_weigert_onbekende_commit_en_korte_sha(self):
        self.assertEqual(self.integ("a" * 40)[0], 1)
        self.assertEqual(self.integ(self.sha0[:10])[0], 2)
        self.assertFalse(os.path.exists(self.iwt))

    def test_wl66_verzet_laat_genegeerde_bestanden_staan(self):
        self.integ()
        s2 = self.nieuw_commit()
        schrijf(os.path.join(self.iwt, "node_modules", "x", "i.js"), "1")
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", s2)
        self.assertEqual((rc, o["uitkomst"], o["oud"], o["nieuw"]), (0, "verzet", self.sha0, s2), o)
        self.assertEqual(git(self.iwt, "rev-parse", "HEAD"), s2)
        self.assertTrue(os.path.exists(os.path.join(self.iwt, "node_modules", "x", "i.js")))

    def test_wl67_verzet_naar_de_huidige_sha(self):
        self.integ()
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", self.sha0)
        self.assertEqual((rc, o["uitkomst"]), (0, "al_aanwezig"), o)

    def test_wl68_verzet_met_vuile_worktree(self):
        self.integ()
        s2 = self.nieuw_commit()
        schrijf(os.path.join(self.iwt, "los.txt"), "x")
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", s2)
        self.assertEqual((rc, o["uitkomst"]), (1, "vuil"), o)
        self.assertEqual(o["vuil"], ["?? los.txt"])
        self.assertEqual(git(self.iwt, "rev-parse", "HEAD"), self.sha0)

    def test_o1_verzet_weigert_bij_levend_merkteken_met_dezelfde_epic_key(self):
        self.integ()
        s2 = self.nieuw_commit()
        leven_merkteken(self.dl, "AB-10", "gates")
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", s2)
        self.assertEqual((rc, o["uitkomst"]), (1, "loopt_nog"), o)
        self.assertEqual(git(self.iwt, "rev-parse", "HEAD"), self.sha0)

    def test_o1_verzet_gaat_door_bij_merkteken_van_een_andere_key(self):
        self.integ()
        s2 = self.nieuw_commit()
        leven_merkteken(self.dl, "AB-12", "gates")
        self.assertEqual(self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", s2)[0], 0)

    def test_extra_verzet_zonder_integratieworktree(self):
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", self.sha0)
        self.assertEqual((rc, o["uitkomst"]), (1, "geen_integratieworktree"), o)

    def test_extra_verzet_weigert_een_worktree_op_een_branch(self):
        git(self.main, "worktree", "add", "-q", "-b", "x", self.iwt, "main")
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", self.sha0)
        self.assertEqual((rc, o["uitkomst"]), (1, "geen_integratieworktree"), o)

    def test_wl61_riskante_config_bij_verzet(self):
        self.integ()
        marker = self._filter(self.main)
        s2 = git(self.main, "rev-parse", "HEAD")
        rc, o = self.run_("verzet", "--repo", self.main, "--epic", "AB-10", "--sha", s2)
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertIn("filter.x.clean", " ".join(o["sleutels"]))
        self.assertFalse(os.path.exists(marker))
        self.assertEqual(git(self.iwt, "rev-parse", "HEAD"), self.sha0)


class Feature(Basis):
    fwt = property(lambda self: os.path.join(self.main, ".worktrees", "AB-10-feature"))

    def mf(self, f="feature/ab-10"):
        return self.run_("maak-feature", "--repo", self.main, "--epic", "AB-10", "--branch", f)

    def test_wl69_maak_feature(self):
        self.feature()
        rc, o = self.mf()
        self.assertEqual((rc, o["uitkomst"], o["worktree"]), (0, "gemaakt", self.fwt), o)
        self.assertEqual(git(self.fwt, "symbolic-ref", "--short", "HEAD"), "feature/ab-10")
        blok = self.register()["blokken"]["0"]
        self.assertEqual((blok["soort"], blok["key"]), ("feature", "AB-10"))
        self.assertTrue(os.path.exists(self.omgeving_pad("AB-10-feature")))

    def test_wl70_feature_staat_uitgecheckt_in_de_hoofdworktree(self):
        self.feature()
        git(self.main, "switch", "-q", "feature/ab-10")
        rc, o = self.mf()
        self.assertEqual((rc, o["uitkomst"]), (1, "uitgecheckt_elders"), o)
        self.assertFalse(os.path.exists(self.fwt))

    def test_wl71_maak_feature_twee_keer(self):
        self.feature()
        self.mf()
        rc, o = self.mf()
        self.assertEqual((rc, o["uitkomst"]), (0, "al_aanwezig"), o)

    def test_extra_maak_feature_weigert_main(self):
        self.assertEqual(self.mf("main")[0], 1)

    def test_extra_maak_feature_onbestaande_branch(self):
        rc, o = self.mf("feature/bestaat-niet")
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(self.fwt))


class Installeer(Basis):
    def setUp(self):
        super().setUp()
        self.wt = self.plain()
        os.makedirs(self.dl)  # .devloop bestaat in een echte opzet al (het merkteken maakt hem niet aan)
        self.L = os.path.join(self.dl, "AB-10", "AB-12", "installatie")

    def plain(self, naam="AB-10-AB-12", branch="task/x"):
        pad = os.path.join(self.main, ".worktrees", naam)
        git(self.main, "worktree", "add", "-q", "-b", branch, pad, "main")
        return os.path.realpath(pad)

    def nep(self, naam, body="exit 0"):
        pad = os.path.join(self.bin, naam)
        schrijf(pad, f"""#!/bin/sh
printf '%s|%s|%s|%s|%s|%s|%s\\n' "{naam}" "$(pwd)" "$*" "${{CI-}}" "${{GH_TOKEN-afwezig}}" "$HOME" \\
  "$(ls {self.lopend} 2>/dev/null | grep -c installatie)" >> {self.klog}
{body}
""")
        os.chmod(pad, 0o755)

    def aanroepen(self):
        if not os.path.exists(self.klog):
            return []
        return [r.split("|") for r in lees(self.klog).splitlines()]

    def inst(self, *extra, key="AB-12", pad=None, const=None, env=None, L=None):
        return self.run_("installeer", "--repo", self.main, "--pad", pad or self.wt, "--key", key, "--log-dir", L or self.L,
                         *extra, const=const, env=env)

    def brief(self, kop, naam="brief.md"):
        pad = os.path.join(self.dl, "AB-10", "AB-12", naam)
        schrijf(pad, "---\n" + kop + "\n---\n\nTekst\n")
        return pad

    def merktekens(self):
        return os.listdir(self.lopend) if os.path.isdir(self.lopend) else []

    def test_wl31_npm_ci_per_lockfile_zonder_node_modules(self):
        self.nep("npm")
        for p in ("package-lock.json", "app/package-lock.json", "node_modules/x/package-lock.json"):
            schrijf(os.path.join(self.wt, p), "{}")
        rc, o = self.inst()
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)
        a = self.aanroepen()
        self.assertEqual([(r[1], r[2]) for r in a],
                         [(self.wt, "ci --ignore-scripts"), (os.path.join(self.wt, "app"), "ci --ignore-scripts")])
        self.assertEqual([r[6] for r in a], ["1", "1"])  # merkteken bestond tijdens de run
        self.assertEqual(self.merktekens(), [])
        self.assertEqual(o["logmap"], os.path.join(self.L, "1"))
        self.assertEqual(len(os.listdir(o["logmap"])), 2)

    def test_wl32_pnpm_en_yarn(self):
        self.nep("pnpm")
        self.nep("yarn")
        schrijf(os.path.join(self.wt, "web", "pnpm-lock.yaml"), "x")
        schrijf(os.path.join(self.wt, "site", "yarn.lock"), "x")
        rc, o = self.inst()
        self.assertEqual(rc, 0, o)
        self.assertEqual(sorted((r[0], r[1].replace(self.wt, ""), r[2]) for r in self.aanroepen()),
                         [("pnpm", "/web", "install --frozen-lockfile --ignore-scripts"),
                          ("yarn", "/site", "install --frozen-lockfile --ignore-scripts")])

    def test_wl33_dotnet_restore_met_en_zonder_locked_mode(self):
        self.nep("dotnet")
        schrijf(os.path.join(self.wt, "api", "A", "A.csproj"), "<Project/>")
        schrijf(os.path.join(self.wt, "api", "A", "packages.lock.json"), "{}")
        schrijf(os.path.join(self.wt, "api", "B", "B.csproj"), "<Project/>")
        rc, o = self.inst()
        self.assertEqual(rc, 0, o)
        self.assertEqual([(r[1], r[2]) for r in self.aanroepen()],
                         [(self.wt, "restore api/A/A.csproj --locked-mode"), (self.wt, "restore api/B/B.csproj")])

    def npm_app(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "app", "package.json"), '{"dependencies": {}}\n')
        schrijf(os.path.join(self.wt, "app", "package-lock.json"), '{"lock": 1}\n')

    def test_wl34_pakket_na_stap_1_met_npm(self):
        self.npm_app()
        br = self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8")
        rc, o = self.inst("--brief", br, "--pakket-doel", "app")
        self.assertEqual(rc, 0, o)
        self.assertEqual([(r[1], r[2]) for r in self.aanroepen()],
                         [(os.path.join(self.wt, "app"), "ci --ignore-scripts"),
                          (os.path.join(self.wt, "app"), "install --save-exact --ignore-scripts zod@3.23.8")])

    def test_wl35_pakket_met_dotnet_add(self):
        self.nep("dotnet")
        schrijf(os.path.join(self.wt, "api", "A", "A.csproj"), "<Project/>")
        br = self.brief('stack: dotnet\npakketten:\n  - "Serilog@4.0.0"')
        rc, o = self.inst("--brief", br, "--pakket-doel", "api/A/A.csproj")
        self.assertEqual(rc, 0, o)
        self.assertEqual([r[2] for r in self.aanroepen()],
                         ["restore api/A/A.csproj", "add api/A/A.csproj package Serilog --version 4.0.0"])

    def geen_commando(self, rc, o, uitslag="FOUT"):
        self.assertEqual((rc, o["uitslag"]), (2, uitslag), o)
        self.assertEqual(self.aanroepen(), [])
        self.assertEqual(self.merktekens(), [])

    def test_wl36_pakketten_zonder_pakket_doel(self):
        self.npm_app()
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8"))
        self.geen_commando(rc, o)

    def test_wl37_pakket_doel_zonder_lockfile(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "app", "package.json"), "{}")
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8"), "--pakket-doel", "app")
        self.geen_commando(rc, o)
        self.assertEqual(o["uitkomst"], "doel_zonder_lockfile")
        self.assertIn("geen vastgezet pakketoverzicht in de map van het doel", o["reden"])

    def pakket_ongeldig(self, regel):
        self.npm_app()
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten:\n" + regel), "--pakket-doel", "app")
        self.geen_commando(rc, o)

    def test_wl38_pakket_met_bereik(self):
        self.pakket_ongeldig("  - zod@^3")

    def test_wl39_pakket_latest(self):
        self.pakket_ongeldig("  - zod@latest")

    def test_wl40_pakket_dat_als_optie_leest(self):
        self.pakket_ongeldig("  - --foo@1.0.0")

    def test_wl41_inline_lijst_met_inhoud(self):
        self.npm_app()
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten: [zod@3.23.8]"), "--pakket-doel", "app")
        self.geen_commando(rc, o)

    def test_s1_brief_zonder_pakkettenveld_geldt_als_lege_lijst(self):
        self.npm_app()
        rc, o = self.inst("--brief", self.brief("stack: nextjs"))
        self.assertEqual((rc, len(self.aanroepen())), (0, 1), o)  # alleen stap 1

    def test_extra_lege_lijst_doet_alleen_stap_1(self):
        self.npm_app()
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten: []"))
        self.assertEqual((rc, len(self.aanroepen())), (0, 1), o)

    def test_extra_nuget_pakket_in_npm_stack_wordt_geweigerd(self):
        self.pakket_ongeldig("  - Zod@3.23.8")  # hoofdletter mag niet bij npm

    def test_wl42_terugdraaien_bij_mislukt_pakket(self):
        self.nep("npm", 'if [ "$1" = install ]; then echo gewijzigd > package.json; echo gewijzigd > package-lock.json; exit 1; fi')
        schrijf(os.path.join(self.wt, "app", "package.json"), '{"a": 1}\n')
        schrijf(os.path.join(self.wt, "app", "package-lock.json"), '{"lock": 1}\n')
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8"), "--pakket-doel", "app")
        self.assertEqual((rc, o["uitslag"]), (1, "MISLUKT"), o)
        self.assertEqual(lees_bytes(os.path.join(self.wt, "app", "package.json")), b'{"a": 1}\n')
        self.assertEqual(lees_bytes(os.path.join(self.wt, "app", "package-lock.json")), b'{"lock": 1}\n')

    def test_wl43_terugdraaien_verwijdert_een_lockfile_die_er_eerst_niet_was(self):
        self.nep("dotnet", 'if [ "$1" = add ]; then echo gewijzigd > api/A/A.csproj; echo nieuw > api/A/packages.lock.json; exit 1; fi')
        schrijf(os.path.join(self.wt, "api", "A", "A.csproj"), "<Project/>\n")
        rc, o = self.inst("--brief", self.brief("stack: dotnet\npakketten:\n  - Serilog@4.0.0"), "--pakket-doel", "api/A/A.csproj")
        self.assertEqual((rc, o["uitslag"]), (1, "MISLUKT"), o)
        self.assertEqual(lees_bytes(os.path.join(self.wt, "api", "A", "A.csproj")), b"<Project/>\n")
        self.assertFalse(os.path.exists(os.path.join(self.wt, "api", "A", "packages.lock.json")))

    def test_wl44_brief_buiten_devloop(self):
        self.npm_app()
        br = os.path.join(self.d, "brief.md")
        schrijf(br, "---\nstack: nextjs\npakketten: []\n---\n")
        rc, o = self.inst("--brief", br)
        self.geen_commando(rc, o)

    def test_wl45_brief_is_een_symlink(self):
        self.npm_app()
        echt = self.brief("stack: nextjs\npakketten: []", "echt.md")
        link = os.path.join(self.dl, "AB-10", "AB-12", "link.md")
        os.symlink(echt, link)
        rc, o = self.inst("--brief", link)
        self.geen_commando(rc, o)

    def test_wl46_brief_groter_dan_256_kb(self):
        self.npm_app()
        br = self.brief("stack: nextjs\npakketten: []\nruimte: " + "x" * 262200)
        rc, o = self.inst("--brief", br)
        self.geen_commando(rc, o)

    def test_wl47_commando_faalt_de_rest_wordt_overgeslagen(self):
        self.nep("npm", "exit 1")
        self.nep("dotnet")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        schrijf(os.path.join(self.wt, "api", "A.csproj"), "<Project/>")
        rc, o = self.inst()
        self.assertEqual((rc, o["uitslag"]), (1, "MISLUKT"), o)
        self.assertEqual([r[0] for r in self.aanroepen()], ["npm"])
        self.assertEqual(o["overgeslagen"], ["dotnet restore api/A.csproj"])
        self.assertEqual([r["uitslag"] for r in o["resultaten"]], ["FAIL"])
        self.assertEqual(self.merktekens(), [])

    def pidlees(self, pidfile):
        for _ in range(100):
            if os.path.exists(pidfile) and lees(pidfile).strip():
                return int(lees(pidfile))
            time.sleep(0.1)
        self.fail("kindproces gestart?")

    def dood(self, pid):
        for _ in range(60):
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return True
            time.sleep(0.1)
        return False

    def test_wl48_time_out_doodt_de_procesgroep(self):
        pidfile = os.path.join(self.d, "pid")
        self.nep("npm", f"sleep 30 &\necho $! > {pidfile}\nwait")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        t = time.time()
        rc, o = self.inst("--timeout", "2")
        self.assertEqual((rc, o["uitslag"]), (3, "INFRASTRUCTUUR"), o)
        self.assertLess(time.time() - t, 15)
        self.assertTrue(self.dood(int(lees(pidfile))))
        self.assertEqual(self.merktekens(), [])

    def ongeldig_pad(self, pad):
        self.nep("npm")
        rc, o = self.inst(pad=pad)
        self.geen_commando(rc, o)

    def test_wl49_pad_is_de_hoofdworktree(self):
        self.ongeldig_pad(self.main)

    def test_wl49_pad_buiten_worktrees(self):
        buiten = os.path.join(self.d, "buiten")
        git(self.main, "worktree", "add", "-q", "-b", "b2", buiten, "main")
        self.ongeldig_pad(buiten)

    def test_wl49_pad_is_een_plan_werkmap(self):
        self.ongeldig_pad(self.plain("plan-S3", "plan-S3"))

    def test_extra_pad_is_geen_geregistreerde_worktree(self):
        os.makedirs(os.path.join(self.main, ".worktrees", "AB-10-AB-99"))
        self.ongeldig_pad(os.path.join(self.main, ".worktrees", "AB-10-AB-99"))

    def test_extra_pad_is_een_submap_van_een_worktree(self):
        os.makedirs(os.path.join(self.wt, "sub"))
        self.ongeldig_pad(os.path.join(self.wt, "sub"))

    def test_wl50_key_past_niet_bij_de_taakworktree(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        rc, o = self.inst(key="AB-10")
        self.geen_commando(rc, o)
        self.assertEqual(o["uitkomst"], "key_past_niet")

    def test_extra_key_van_de_epic_past_bij_de_integratieworktree(self):
        self.nep("npm")
        iw = self.plain("AB-10-integratie", "i")
        schrijf(os.path.join(iw, "package-lock.json"), "{}")
        self.assertEqual(self.inst(key="AB-10", pad=iw)[0], 0)
        self.assertEqual(self.inst(key="AB-12", pad=iw, L=os.path.join(self.dl, "x"))[0], 2)

    def test_extra_ongeldige_key_en_logmap_buiten_devloop(self):
        self.nep("npm")
        self.assertEqual(self.inst(key="ab-12")[0], 2)
        self.assertEqual(self.inst(L=os.path.join(self.d, "logs"))[0], 2)
        self.assertEqual(self.aanroepen(), [])

    def test_extra_brief_via_een_symlinkmap_binnen_devloop(self):
        self.npm_app()
        echt = os.path.join(self.dl, "echt")
        schrijf(os.path.join(echt, "brief.md"), "---\nstack: nextjs\npakketten: []\n---\n")
        os.makedirs(os.path.join(self.dl, "AB-10"))
        os.symlink(echt, os.path.join(self.dl, "AB-10", "AB-12"))
        rc, o = self.inst("--brief", os.path.join(self.dl, "AB-10", "AB-12", "brief.md"), L=os.path.join(self.dl, "logs"))
        self.geen_commando(rc, o)

    def test_extra_logmap_met_symlinktussenmap(self):
        self.nep("npm")
        buiten = os.path.join(self.d, "buiten")
        os.makedirs(buiten)
        os.makedirs(os.path.join(self.dl, "AB-10"))
        os.symlink(buiten, os.path.join(self.dl, "AB-10", "AB-12"))
        rc, o = self.inst()
        self.assertEqual(rc, 2, o)
        self.assertEqual(os.listdir(buiten), [])

    def test_wl51_sigterm_tijdens_installeer(self):
        pidfile = os.path.join(self.d, "pid")
        self.nep("npm", f"sleep 60 &\necho $! > {pidfile}\nwait")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        p = subprocess.Popen([sys.executable, "-W", "error::ResourceWarning", "-I", "-c", WRAPPER, SCRIPT, self.map, "{}",
                              "installeer", "--repo", self.main, "--pad", self.wt, "--key", "AB-12", "--log-dir", self.L],
                             env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        pid = self.pidlees(pidfile)
        self.assertEqual(len(self.merktekens()), 1)
        p.send_signal(signal.SIGTERM)
        uit, fout = p.communicate(timeout=20)
        o = json.loads(uit)
        self.assertEqual((p.returncode, o["uitslag"], fout), (3, "INFRASTRUCTUUR", ""), o)
        self.assertTrue(self.dood(pid))
        self.assertEqual(self.merktekens(), [])

    def test_extra_sigterm_tijdens_een_pakket_draait_de_bestanden_terug(self):
        pidfile = os.path.join(self.d, "pid")
        self.nep("npm", f'if [ "$1" = install ]; then echo gewijzigd > package.json; echo $$ > {pidfile}; sleep 60 & wait; fi')
        schrijf(os.path.join(self.wt, "app", "package.json"), '{"a": 1}\n')
        schrijf(os.path.join(self.wt, "app", "package-lock.json"), '{"lock": 1}\n')
        br = self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8")
        p = subprocess.Popen([sys.executable, "-W", "error::ResourceWarning", "-I", "-c", WRAPPER, SCRIPT, self.map, "{}", "installeer",
                              "--repo", self.main, "--pad", self.wt, "--key", "AB-12", "--log-dir", self.L, "--brief", br,
                              "--pakket-doel", "app"], env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.pidlees(pidfile)
        p.send_signal(signal.SIGTERM)
        uit, fout = p.communicate(timeout=20)
        self.assertEqual((p.returncode, json.loads(uit)["uitkomst"], fout), (3, "gestopt", ""))
        self.assertEqual(lees_bytes(os.path.join(self.wt, "app", "package.json")), b'{"a": 1}\n')

    def test_wl52_kleine_omgeving_voor_het_kindproces(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        rc, o = self.inst(env=dict(self.env, GH_TOKEN="geheim"))
        self.assertEqual(rc, 0, o)
        r = self.aanroepen()[0]
        self.assertEqual((r[3], r[4], r[5]), ("1", "afwezig", self.home))

    def test_wl54_tweede_run_schrijft_in_een_nieuwe_submap(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        o1 = self.inst()[1]
        voor = {f: lees_bytes(os.path.join(o1["logmap"], f)) for f in os.listdir(o1["logmap"])}
        o2 = self.inst()[1]
        self.assertEqual((o1["logmap"], o2["logmap"]), (os.path.join(self.L, "1"), os.path.join(self.L, "2")))
        self.assertEqual({f: lees_bytes(os.path.join(o1["logmap"], f)) for f in os.listdir(o1["logmap"])}, voor)

    def test_wl83_pakket_doel_buiten_de_worktree(self):
        self.npm_app()
        br = self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8")
        for doel in ("../x", self.wt, "app/../../x"):
            rc, o = self.inst("--brief", br, "--pakket-doel", doel)
            self.geen_commando(rc, o)

    def test_wl84_meer_dan_20_csproj(self):
        self.nep("dotnet")
        for i in range(21):
            schrijf(os.path.join(self.wt, f"p{i}", f"P{i}.csproj"), "<Project/>")
        rc, o = self.inst()
        self.geen_commando(rc, o)

    def test_extra_meer_dan_20_lockfiles(self):
        self.nep("npm")
        for i in range(21):
            schrijf(os.path.join(self.wt, f"p{i}", "package-lock.json"), "{}")
        rc, o = self.inst()
        self.geen_commando(rc, o)

    def test_extra_te_veel_ingangen_in_de_worktree(self):
        self.nep("npm")
        for i in range(8):
            schrijf(os.path.join(self.wt, f"f{i}.txt"), "x")
        rc, o = self.inst(const={"MAX_INGANGEN": 5})
        self.geen_commando(rc, o)
        self.assertEqual(o["uitkomst"], "te_veel_ingangen")

    def test_extra_logmap_met_99_runs_is_vol(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        for i in range(1, 100):
            os.makedirs(os.path.join(self.L, str(i)))
        rc, o = self.inst()
        self.assertEqual((rc, o["uitkomst"], self.aanroepen()), (2, "logmap_vol", []), o)
        self.assertEqual(self.merktekens(), [])

    def test_p2_1_hartslag_wordt_ververst_bij_korte_commandos(self):
        self.nep("npm", f'printf "%s %s\\n" "$(date +%s.%N)" "$(cat {self.lopend}/*installatie*.json)" >> {self.d}/leeftijd\nsleep 1')
        for i in range(5):
            schrijf(os.path.join(self.wt, f"d{i}", "package-lock.json"), "{}")
        rc, o = self.inst(const={"HARTSLAG_TIK": 3, "WACHT_STAP": 1})
        self.assertEqual(rc, 0, o)
        regels = [r.split(" ", 1) for r in lees(os.path.join(self.d, "leeftijd")).splitlines()]
        leeftijden = [float(t) - json.loads(m)["hartslag"] for t, m in regels]
        self.assertEqual(len(leeftijden), 5)
        self.assertLess(max(leeftijden), 3.0, leeftijden)

    def test_p3_2_signaalhandlers_worden_teruggezet(self):
        import importlib.util
        from unittest import mock
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        spec = importlib.util.spec_from_file_location("wtl2", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.devloop_map = lambda: self.map
        sigs = (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)
        voor = {s: signal.getsignal(s) for s in sigs}
        with mock.patch.dict(os.environ, {"PATH": self.env["PATH"], "HOME": self.home}):
            o, code = m.run(["installeer", "--repo", self.main, "--pad", self.wt, "--key", "AB-12", "--log-dir", self.L])
        self.assertEqual(code, 0, o)
        self.assertEqual({s: signal.getsignal(s) for s in sigs}, voor)

    def test_n3_signalen_staan_op_sig_ign_tijdens_het_wissen(self):
        import importlib.util
        from unittest import mock
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        spec = importlib.util.spec_from_file_location("wtl3", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.devloop_map = lambda: self.map
        gezien = []
        echte_wis = m.Merkteken.wis

        def wis(zelf):
            gezien.append([signal.getsignal(sg) for sg in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)])
            echte_wis(zelf)
        m.Merkteken.wis = wis
        with mock.patch.dict(os.environ, {"PATH": self.env["PATH"], "HOME": self.home}):
            o, code = m.run(["installeer", "--repo", self.main, "--pad", self.wt, "--key", "AB-12", "--log-dir", self.L])
        self.assertEqual(code, 0, o)
        self.assertEqual(gezien, [[signal.SIG_IGN] * 3])

    def test_p3_5_pakket_doel_via_symlinkmap_naar_buiten(self):
        self.nep("npm")
        buiten = os.path.join(self.d, "buiten")
        schrijf(os.path.join(buiten, "package.json"), "{}")
        schrijf(os.path.join(buiten, "package-lock.json"), "{}")
        os.symlink(buiten, os.path.join(self.wt, "app"))
        rc, o = self.inst("--brief", self.brief("stack: nextjs\npakketten:\n  - zod@3.23.8"), "--pakket-doel", "app")
        self.geen_commando(rc, o)
        self.assertEqual(lees(os.path.join(buiten, "package.json")), "{}")

    def test_p3_7_logmap_mag_geen_beheermap_van_devloop_zijn(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        for L in (self.dl, os.path.join(self.dl, "lopend"), os.path.join(self.dl, "omgeving"),
                  os.path.join(self.dl, "lopend", "x"), os.path.join(self.dl, "omgeving", "x")):
            rc, o = self.inst(L=L)
            self.geen_commando(rc, o)
        self.assertFalse(os.path.exists(os.path.join(self.dl, "lopend", "1")))

    def test_p3_8_tweede_lockfile_in_een_map_wordt_gemeld(self):
        self.nep("npm")
        self.nep("yarn")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        schrijf(os.path.join(self.wt, "yarn.lock"), "x")
        rc, o = self.inst()
        self.assertEqual((rc, [r[0] for r in self.aanroepen()]), (0, ["npm"]), o)
        self.assertTrue(any("yarn.lock" in n and "overgeslagen" in n for n in o["notities"]), o["notities"])

    def test_wl85_hartslag_wordt_ververst(self):
        self.nep("npm", f"cat {self.lopend}/*installatie*.json > {self.d}/m1\nsleep 3\ncat {self.lopend}/*installatie*.json > {self.d}/m2")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        rc, o = self.inst(const={"HARTSLAG_TIK": 1, "WACHT_STAP": 1})
        self.assertEqual(rc, 0, o)
        m1, m2 = json.load(open(os.path.join(self.d, "m1"))), json.load(open(os.path.join(self.d, "m2")))
        self.assertGreater(m2["hartslag"], m1["hartslag"] + 0.5)
        self.assertEqual((m1["versie"], m1["key"], m1["soort"], m1["verzoek_id"]), (1, "AB-12", "installatie", None))
        self.assertEqual(set(m1), {"versie", "key", "soort", "pid", "pid_start", "start", "hartslag", "verzoek_id"})

    def test_wl86_hartslag_niet_te_schrijven_stopt_het_werk(self):
        pidfile = os.path.join(self.d, "pid")
        # blokkeert het tijdelijke bestand van de hartslag: O_EXCL faalt, het merkteken zelf blijft verwijderbaar
        self.nep("npm", f"sleep 30 &\necho $! > {pidfile}\n: > {self.lopend}/.AB-12-installatie-$PPID.json.$PPID.tmp\nwait")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        t = time.time()
        rc, o = self.inst(const={"HARTSLAG_TIK": 1, "HARTSLAG_GRENS": 2, "WACHT_STAP": 1})
        self.assertEqual((rc, o["uitslag"]), (3, "INFRASTRUCTUUR"), o)
        self.assertLess(time.time() - t, 15)
        self.assertTrue(self.dood(int(lees(pidfile))))
        self.assertEqual([m for m in self.merktekens() if not m.endswith(".tmp")], [])

    def test_extra_merkteken_niet_te_schrijven_bij_de_start(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        schrijf(self.lopend, "ik ben een bestand")  # lopend/ is geen map
        rc, o = self.inst()
        self.assertEqual((rc, o["uitslag"], self.aanroepen()), (3, "INFRASTRUCTUUR", []), o)

    def test_extra_merkteken_zonder_devloop_voert_niets_uit(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        os.rmdir(self.dl)
        rc, o = self.inst()
        self.assertEqual((rc, o["uitkomst"], self.aanroepen()), (3, "merkteken_fout", []), o)
        self.assertFalse(os.path.exists(self.dl))

    def test_extra_lockfile_in_de_wortel_zonder_manager_op_path_is_infrastructuur(self):
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        os.makedirs(os.path.join(self.d, "padgit"))
        os.symlink(GIT, os.path.join(self.d, "padgit", "git"))  # git wel, npm niet
        rc, o = self.inst(env=dict(self.env, PATH=os.path.join(self.d, "padgit")))
        self.assertEqual((rc, o["uitslag"]), (3, "INFRASTRUCTUUR"), o)
        self.assertEqual(self.merktekens(), [])

    def test_extra_package_json_zonder_lockfile_geeft_niets_te_doen_met_notitie(self):
        schrijf(os.path.join(self.wt, "package.json"), "{}")
        rc, o = self.inst()
        self.assertEqual((rc, o["uitslag"], o["niets_te_doen"]), (0, "GROEN", True), o)
        self.assertTrue(any("lockfile" in n for n in o["notities"]))

    def test_extra_installeer_wijzigt_register_en_refs_niet(self):
        self.nep("npm")
        schrijf(os.path.join(self.wt, "package-lock.json"), "{}")
        refs = git(self.main, "for-each-ref")
        self.inst()
        self.assertEqual(git(self.main, "for-each-ref"), refs)
        self.assertFalse(os.path.exists(os.path.join(self.dl, "poortblokken.json")))


class Opruim(Basis):
    def opr(self, pad=None, *extra, **kw):
        return self.run_("opruim", "--repo", self.main, "--pad", pad or self.wt, *extra, **kw)

    def maak_met_env(self):
        self.negeer_env()
        rc, o = self.maak("feat/12-login", "AB-10", "AB-12", None, "--env-van", self.env_bron())
        self.assertEqual(rc, 0, o)
        return self.wt

    def env_bron(self, naam=".env", tekst="GEHEIM=hunter2\n"):
        pad = os.path.join(self.main, naam)
        schrijf(pad, tekst)
        return pad

    def test_wl72_opruim_met_genegeerde_bestanden_en_branch(self):
        self.negeer_env()
        self.feature(commit=False)  # branch gelijk aan main: gemerged, dus branch -d slaagt
        self.assertEqual(self.maak(van="feature/ab-10")[0], 0)
        schrijf(os.path.join(self.wt, "node_modules", "x", "i.js"), "1")
        schrijf(os.path.join(self.wt, ".env"), "X=1")
        rc, o = self.opr(None, "--branch-verwijderen")
        self.assertEqual((rc, o["uitkomst"], o["worktree_verwijderd"], o["branch_verwijderd"]), (0, "opgeruimd", True, True), o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertEqual(self.register()["blokken"], {})
        self.assertFalse(os.path.exists(self.omgeving_pad()))
        self.assertFalse(self.branch_bestaat("feat/12-login"))

    def test_wl73_opruim_met_niet_genegeerd_bestand(self):
        self.maak()
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        reg = lees_bytes(os.path.join(self.dl, "poortblokken.json"))
        rc, o = self.opr()
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertEqual(o["vuil"], ["?? los.txt"])
        self.assertEqual(lees_bytes(os.path.join(self.dl, "poortblokken.json")), reg)
        self.assertTrue(os.path.exists(self.omgeving_pad()))
        self.assertTrue(os.path.exists(os.path.join(self.wt, "los.txt")))

    def test_wl74_opruim_tweede_keer(self):
        self.maak()
        self.opr()
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (0, "al_opgeruimd"), o)

    def test_wl75_register_en_omgevingsbestand_van_een_verdwenen_worktree(self):
        schrijf(os.path.join(self.dl, "poortblokken.json"), json.dumps({"versie": 1, "blokken": {
            "4": {"naam": "AB-10-AB-99", "key": "AB-99", "soort": "taak", "sinds": 1.0},
            "5": {"naam": "AB-10-AB-98", "key": "AB-98", "soort": "taak", "sinds": 1.0}}}))
        schrijf(self.omgeving_pad("AB-10-AB-99"), 'X="1"\n')
        schrijf(self.omgeving_pad("AB-10-AB-98"), 'X="1"\n')
        rc, o = self.opr(os.path.join(self.main, ".worktrees", "AB-10-AB-99"))
        self.assertEqual((rc, o["uitkomst"]), (0, "al_opgeruimd"), o)
        self.assertEqual(list(self.register()["blokken"]), ["5"])
        self.assertFalse(os.path.exists(self.omgeving_pad("AB-10-AB-99")))
        self.assertTrue(os.path.exists(self.omgeving_pad("AB-10-AB-98")))

    def test_extra_pad_buiten_worktrees_dat_niet_bestaat_wordt_geweigerd(self):
        rc, o = self.opr(os.path.join(self.d, "nergens"))
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)

    def plan(self):
        rc, o = self.run_("maak-plan", "--repo", self.main, "--slice", "S3", "--branch", "plan-S3", "--basis", "main",
                          "--plan-prefix", "plan-")
        self.assertEqual(rc, 0, o)
        return o["worktree"]

    def test_s2_geregistreerde_worktree_zonder_map_wordt_opgeruimd(self):
        self.feature(commit=False)
        self.maak(van="feature/ab-10")
        git(self.main, "worktree", "add", "-q", "-b", "andere", os.path.join(self.main, ".worktrees", "AB-10-AB-99"), "main")
        shutil.rmtree(self.wt)
        shutil.rmtree(os.path.join(self.main, ".worktrees", "AB-10-AB-99"))
        rc, o = self.opr(None, "--branch-verwijderen")
        self.assertEqual((rc, o["uitkomst"], o["blok_vrij"], o["omgevingsbestand_verwijderd"]), (0, "ontbrak_opgeruimd", True, True), o)
        self.assertNotIn(self.wt, self.worktrees())
        self.assertIn(os.path.join(self.main, ".worktrees", "AB-10-AB-99"), self.worktrees())  # andere ingang blijft
        self.assertFalse(self.branch_bestaat("feat/12-login"))
        self.assertEqual(self.opr()[1]["uitkomst"], "al_opgeruimd")

    def test_s2_vergrendelde_ingang_zonder_map_wordt_niet_opgeruimd(self):
        self.maak()
        git(self.main, "worktree", "lock", self.wt)
        shutil.rmtree(self.wt)
        rc, o = self.opr()
        self.assertEqual(rc, 1, o)
        self.assertIn(self.wt, self.worktrees())
        self.assertTrue(os.path.exists(self.omgeving_pad()))

    def test_o1_opruim_weigert_bij_levend_merkteken_met_dezelfde_key(self):
        self.maak()
        leven_merkteken(self.dl, "AB-12", "gates")
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (1, "loopt_nog"), o)
        self.assertTrue(os.path.isdir(self.wt))
        self.assertTrue(os.path.exists(self.omgeving_pad()))

    def test_wl90_opruim_weigert_bij_levend_merkteken_van_een_andere_soort(self):
        self.maak()
        leven_merkteken(self.dl, "AB-12", "review-poll")  # elke soort telt (spec 2.10)
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"], o["merktekens"]), (1, "loopt_nog", [f"AB-12-review-poll-{os.getpid()}.json"]), o)

    def test_wl92_opruim_weigert_bij_onleesbaar_merkteken_van_die_key(self):
        self.maak()
        schrijf(os.path.join(self.dl, "lopend", "AB-12-gates-4242.json"), "{")
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (1, "loopt_nog"), o)
        self.assertTrue(os.path.isdir(self.wt))

    def test_wl92_opruim_weigert_bij_ongeldig_merkteken_van_die_key(self):
        self.maak()
        schrijf(os.path.join(self.dl, "lopend", "AB-12-gates-4242.json"), json.dumps({"versie": 1, "key": "AB-12"}))
        self.assertEqual(self.opr()[1]["uitkomst"], "loopt_nog")

    def test_o1_opruim_gaat_door_bij_dood_oud_of_ander_merkteken(self):
        self.maak()
        leven_merkteken(self.dl, "AB-12", "gates", pid_start=1)  # pid_start klopt niet
        leven_merkteken(self.dl, "AB-12", "installatie", hartslag=time.time() - 3000)  # hartslag te oud
        leven_merkteken(self.dl, "AB-99", "gates")  # andere key
        leven_merkteken(self.dl, "AB-12", "gates", pid=2 ** 22 + 5, pid_start=7)  # pid bestaat niet meer (WL-91)
        schrijf(os.path.join(self.dl, "lopend", "rommel.json"), "{")  # naam past niet op de namenregel
        schrijf(os.path.join(self.dl, "lopend", "AB-99-gates-1.json"), "{")  # onleesbaar, maar een andere key
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (0, "opgeruimd"), o)

    def tweede_ingang_zonder_map(self):
        self.maak()
        git(self.main, "worktree", "add", "-q", "-b", "andere", os.path.join(self.main, ".worktrees", "AB-10-AB-11"), "main")
        shutil.rmtree(os.path.join(self.main, ".worktrees", "AB-10-AB-11"))
        shutil.rmtree(self.wt)

    def test_n3_alleen_de_doelingang_verdwijnt_ook_als_een_andere_eerder_sorteert(self):
        self.tweede_ingang_zonder_map()
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (0, "ontbrak_opgeruimd"), o)
        self.assertNotIn(self.wt, self.worktrees())
        self.assertIn(os.path.join(self.main, ".worktrees", "AB-10-AB-11"), self.worktrees())

    def test_n2_relatief_gitdir_pad_in_de_ingang(self):
        self.tweede_ingang_zonder_map()
        wdir = os.path.join(self.main, ".git", "worktrees")
        for n in os.listdir(wdir):
            f = os.path.join(wdir, n, "gitdir")
            abs_ = lees(f).strip()
            schrijf(f, os.path.relpath(abs_, os.path.join(wdir, n)) + "\n")  # worktree.useRelativePaths
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (0, "ontbrak_opgeruimd"), o)
        self.assertNotIn(self.wt, self.worktrees())
        self.assertEqual(len(self.worktrees()), 2)

    def test_n5_ontbrekende_map_controleert_eerst_loopt_nog(self):
        self.maak()
        shutil.rmtree(self.wt)
        leven_merkteken(self.dl, "AB-12", "gates")
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (1, "loopt_nog"), o)
        self.assertIn(self.wt, self.worktrees())
        self.assertTrue(os.path.exists(self.omgeving_pad()))

    def test_n5_niet_geregistreerde_ontbrekende_map_controleert_eerst_loopt_nog(self):
        leven_merkteken(self.dl, "AB-99", "gates")
        schrijf(self.omgeving_pad("AB-10-AB-99"), 'X="1"\n')
        rc, o = self.opr(os.path.join(self.main, ".worktrees", "AB-10-AB-99"))
        self.assertEqual((rc, o["uitkomst"]), (1, "loopt_nog"), o)
        self.assertTrue(os.path.exists(self.omgeving_pad("AB-10-AB-99")))

    def test_n3_meer_dan_200_bestanden_in_lopend(self):
        self.maak()
        for i in range(201):
            schrijf(os.path.join(self.dl, "lopend", f"x{i}.json"), "{}")
        rc, o = self.opr()
        self.assertEqual((rc, o["uitkomst"]), (2, "te_veel_merktekens"), o)
        self.assertTrue(os.path.isdir(self.wt))

    def test_wl76_plan_werkmap_en_concept_worden_verwijderd(self):
        wt = self.plan()
        buiten = os.path.join(self.d, "buiten.txt")
        schrijf(buiten, "blijft")
        schrijf(os.path.join(self.dl, "plan-S3", "concept.md"), "c")
        os.symlink(buiten, os.path.join(self.dl, "plan-S3", "link"))
        rc, o = self.opr(wt)
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(wt))
        self.assertFalse(os.path.lexists(os.path.join(self.dl, "plan-S3")))
        self.assertEqual(lees(buiten), "blijft")
        self.assertTrue(self.branch_bestaat("plan-S3"))

    def test_wl77_plan_concept_is_een_symlink(self):
        wt = self.plan()
        buiten = os.path.join(self.d, "buiten")
        schrijf(os.path.join(buiten, "x.md"), "x")
        os.makedirs(self.dl, exist_ok=True)
        os.symlink(buiten, os.path.join(self.dl, "plan-S3"))
        rc, o = self.opr(wt)
        self.assertEqual((rc, o["uitslag"]), (1, "GEWEIGERD"), o)
        self.assertTrue(os.path.isdir(wt))
        self.assertTrue(os.path.exists(os.path.join(buiten, "x.md")))

    def test_wl87_branch_verwijderen_op_een_featureworktree(self):
        self.feature()
        self.run_("maak-feature", "--repo", self.main, "--epic", "AB-10", "--branch", "feature/ab-10")
        fwt = os.path.join(self.main, ".worktrees", "AB-10-feature")
        rc, o = self.opr(fwt, "--branch-verwijderen")
        self.assertEqual((rc, o["uitkomst"]), (2, "invoerfout"), o)
        self.assertTrue(os.path.isdir(fwt))
        self.assertTrue(self.branch_bestaat("feature/ab-10"))

    def test_wl88_branch_verwijderen_op_een_plan_werkmap(self):
        wt = self.plan()
        rc, o = self.opr(wt, "--branch-verwijderen")
        self.assertEqual((rc, o["uitkomst"]), (2, "invoerfout"), o)
        self.assertTrue(os.path.isdir(wt))
        self.assertTrue(self.branch_bestaat("plan-S3"))

    def test_extra_opruim_laat_de_branch_van_een_losgekoppelde_worktree_met_rust(self):
        self.run_("maak-integratie", "--repo", self.main, "--epic", "AB-10", "--sha", self.sha0)
        rc, o = self.opr(os.path.join(self.main, ".worktrees", "AB-10-integratie"), "--branch-verwijderen")
        self.assertEqual((rc, o["branch_verwijderd"]), (0, False), o)

    def test_extra_omgevingsmap_als_symlink_weigert_opruim_voor_er_iets_weg_is(self):
        self.maak()
        buiten = os.path.join(self.d, "buiten")
        os.makedirs(buiten)
        schrijf(os.path.join(buiten, "AB-10-AB-12.env"), "X")
        shutil.rmtree(os.path.join(self.dl, "omgeving"))
        os.symlink(buiten, os.path.join(self.dl, "omgeving"))
        rc, o = self.opr()
        self.assertEqual(rc, 2, o)
        self.assertTrue(os.path.isdir(self.wt))
        self.assertEqual(os.listdir(buiten), ["AB-10-AB-12.env"])

    # ---- gemigreerd van de oude opruim-tests (opzet via maak-taak)
    def test_opruim_haalt_een_worktree_in_worktrees_echt_weg(self):
        self.feature(commit=False)
        self.maak(van="feature/ab-10")
        rc, o = self.opr(None, "--branch-verwijderen")
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertTrue(o["worktree_verwijderd"])
        self.assertTrue(o["branch_verwijderd"])
        self.assertNotIn(self.wt, git(self.main, "worktree", "list", "--porcelain"))

    def test_opruim_schoon_met_archief_en_genegeerde_devloop(self):
        self.maak()
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        arch = os.path.join(self.main, ".devloop", "archief")
        rc, o = self.opr(None, "--archief", arch, "--branch-verwijderen")
        self.assertEqual(rc, 0, o)
        self.assertFalse(os.path.exists(self.wt))
        self.assertTrue(os.path.exists(os.path.join(arch, "feat_12-login", "f", "r.md")))

    def test_opruim_weigert_dirty(self):
        self.maak()
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        rc, o = self.opr()
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(os.path.join(self.wt, "los.txt")))
        os.remove(os.path.join(self.wt, "los.txt"))
        schrijf(os.path.join(self.wt, "a.txt"), "gewijzigd")
        self.assertEqual(self.opr()[0], 1)
        self.assertTrue(os.path.exists(self.wt))

    def test_opruim_weigert_overschrijven_archief(self):
        self.maak()
        arch = os.path.join(self.d, "archief")
        os.makedirs(os.path.join(arch, "feat_12-login"))
        schrijf(os.path.join(self.wt, ".devloop", "r.md"), "r")
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(self.wt))

    def test_opruim_zonder_archief_weigert_als_devloop_bestaat(self):
        self.maak()
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        rc, o = self.opr()
        self.assertEqual(rc, 1)
        self.assertIn("--archief", o["reden"])
        self.assertTrue(os.path.exists(os.path.join(self.wt, ".devloop", "f", "r.md")))  # rapport niet gewist
        self.assertEqual(self.opr(None, "--archief", os.path.join(self.d, "arch"))[0], 0)

    def test_devloop_als_symlink_wordt_niet_gekopieerd(self):
        self.maak()
        geheim = os.path.join(self.d, "geheim")
        schrijf(os.path.join(geheim, "id_test"), "PRIVESLEUTEL")
        os.symlink(geheim, os.path.join(self.wt, ".devloop"))
        arch = os.path.join(self.d, "arch")
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(arch), "er is toch iets gearchiveerd")
        self.assertTrue(os.path.exists(self.wt))
        os.remove(os.path.join(self.wt, ".devloop"))
        os.symlink("/", os.path.join(self.wt, ".devloop"))  # zou anders over het hele bestandssysteem lopen
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(arch))

    def test_filter_in_repo_config_wordt_niet_uitgevoerd_bij_opruim(self):
        self.maak()
        marker = self._filter(self.main)
        git(self.main, "config", "filter.x.clean", "/bin/true")
        rc, o = self.opr()
        self.assertEqual(rc, 1, o)
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")

    def test_opruim_zonder_devloop_hoeft_geen_archief(self):
        self.maak()
        self.assertEqual(self.opr()[0], 0)

    def test_archief_volgt_geen_symlinks(self):
        self.maak()
        geheim = os.path.join(self.d, "geheim.txt")
        schrijf(geheim, "GEHEIM")
        os.makedirs(os.path.join(self.wt, ".devloop", "f"))
        os.symlink(geheim, os.path.join(self.wt, ".devloop", "f", "link.md"))
        os.symlink(self.d, os.path.join(self.wt, ".devloop", "f", "maplink"))
        arch = os.path.join(self.d, "arch")
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 0, o)
        kopie = os.path.join(arch, "feat_12-login", "f")
        self.assertTrue(os.path.islink(os.path.join(kopie, "link.md")))
        self.assertTrue(os.path.islink(os.path.join(kopie, "maplink")))
        for d, _, fs in os.walk(arch):  # de inhoud van het doel is nergens als gewoon bestand gekopieerd
            for f in fs:
                self.assertFalse(not os.path.islink(os.path.join(d, f)) and "GEHEIM" in lees(os.path.join(d, f)))

    def test_geen_archief_na_geweigerde_verwijdering(self):
        self.maak()
        schrijf(os.path.join(self.wt, ".devloop", "f", "r.md"), "rapport")
        git(self.main, "worktree", "lock", self.wt)
        arch = os.path.join(self.d, "arch")
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 1)
        self.assertTrue(os.path.exists(self.wt))
        self.assertFalse(os.path.exists(os.path.join(arch, "feat_12-login")), "archief is blijven staan")
        self.assertTrue(os.path.exists(self.omgeving_pad()))  # register en omgevingsbestand pas na de verwijdering

    def test_core_fsmonitor_en_hooks_worden_niet_uitgevoerd(self):
        self.feature()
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
        self.assertEqual(self.opr()[0], 0)
        self.assertFalse(os.path.exists(marker), "fsmonitor of hook is uitgevoerd")

    def test_branch_met_ongemergde_commit_blijft(self):
        self.maak()
        schrijf(os.path.join(self.wt, "n.txt"), "n")
        git(self.wt, "add", "n.txt")
        git(self.wt, "commit", "-qm", "n")
        rc, o = self.opr(None, "--branch-verwijderen")
        self.assertEqual(rc, 0)
        self.assertFalse(o["branch_verwijderd"])
        git(self.main, "rev-parse", "refs/heads/feat/12-login")  # bestaat nog

    def test_opruim_in_worktrees_weigert_dirty_en_archiveert_devloop(self):
        self.maak()
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        self.assertEqual(self.opr()[0], 1)
        os.remove(os.path.join(self.wt, "los.txt"))
        schrijf(os.path.join(self.wt, ".devloop", "r.md"), "rapport")
        arch = os.path.join(self.d, "arch")
        rc, o = self.opr(None, "--archief", arch)
        self.assertEqual(rc, 0, o)
        self.assertTrue(os.path.exists(os.path.join(arch, "feat_12-login", "r.md")))

    def test_opruim_verwijdert_genegeerde_env_in_de_wortel(self):
        wt = self.maak_met_env()
        r = self.proc("opruim", "--repo", self.main, "--pad", wt)
        self.assertEqual(r.returncode, 0, r.stdout)
        o = json.loads(r.stdout)
        self.assertTrue(o["env_verwijderd"])
        self.assertNotIn("hunter2", r.stdout)
        self.assertFalse(os.path.exists(wt))
        self.assertEqual(lees(os.path.join(self.main, ".env")), "GEHEIM=hunter2\n")  # bron blijft

    def test_opruim_zonder_env_meldt_env_niet_verwijderd(self):
        self.maak()
        rc, o = self.opr()
        self.assertEqual(rc, 0, o)
        self.assertFalse(o["env_verwijderd"])

    def test_opruim_staat_genegeerde_bestanden_overal_toe_maar_niet_ongenegeerde(self):
        # par. 2.10 (WL-72): genegeerde bestanden tellen niet; dit vervangt de oude regel dat alleen .env in de wortel mocht
        wt = self.maak_met_env()
        self.negeer("*.log")
        self.negeer("sub/.env")
        schrijf(os.path.join(wt, "sub", ".env"), "x")
        schrijf(os.path.join(wt, "x.log"), "x")
        schrijf(os.path.join(wt, "los.txt"), "x")
        rc, o = self.opr()
        self.assertEqual((rc, o["vuil"]), (1, ["?? los.txt"]), o)
        os.remove(os.path.join(wt, "los.txt"))
        self.assertEqual(self.opr()[0], 0)

    def test_opruim_weigert_env_die_niet_genegeerd_is(self):
        self.maak()
        schrijf(os.path.join(self.wt, ".env"), "LOS=1")  # untracked en niet genegeerd: vuil
        rc, o = self.opr()
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.exists(os.path.join(self.wt, ".env")))

    def test_opruim_laat_env_staan_als_git_weigert(self):
        wt = self.maak_met_env()
        git(self.main, "worktree", "lock", wt)
        rc, o = self.opr()
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.isdir(wt))
        self.assertTrue(os.path.exists(os.path.join(wt, ".env")))  # niets handmatig gewist
        self.assertFalse(o["env_verwijderd"])

    def test_opruim_weigert_de_hoofdrepo_en_laat_env_staan(self):
        self.negeer_env()
        schrijf(os.path.join(self.main, ".env"), "ECHT=1\n")
        rc, o = self.opr(self.main)
        self.assertEqual(rc, 1, o)
        self.assertIn("gekoppelde worktree", o["reden"])
        self.assertEqual(lees(os.path.join(self.main, ".env")), "ECHT=1\n")
        self.assertTrue(os.path.isdir(os.path.join(self.main, ".git")))

    def test_opruim_weigert_een_pad_in_een_andere_repo_en_laat_alles_staan(self):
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
        rc, o = self.opr(ander, "--archief", arch)
        self.assertEqual(rc, 1, o)
        self.assertIn("gekoppelde worktree", o["reden"])
        self.assertEqual(lees(os.path.join(ander, ".env")), "ANDER=1\n")
        self.assertFalse(os.path.exists(arch))
        self.assertTrue(os.path.exists(os.path.join(ander, ".devloop", "r.md")))

    def test_opruim_weigert_een_submap_van_een_worktree(self):
        self.maak()
        schrijf(os.path.join(self.wt, "sub", "x.txt"), "x")
        rc, o = self.opr(os.path.join(self.wt, "sub"))
        self.assertEqual(rc, 1, o)
        self.assertTrue(os.path.exists(self.wt))

    def test_remote_push_en_mirror_config_wordt_geweigerd(self):
        self.feature()
        for sleutel in ("remote.origin.push", "remote.origin.mirror"):
            git(self.main, "config", sleutel, "refs/heads/*:refs/heads/*" if sleutel.endswith("push") else "true")
            rc, o = self.maak()
            self.assertEqual(rc, 1, (sleutel, o))
            self.assertIn(sleutel, o["sleutels"])
            self.assertFalse(os.path.exists(self.wt))
            git(self.main, "config", "--unset", sleutel)
        self.assertEqual(self.maak()[0], 0)

    def test_ignore_voorstel(self):
        os.remove(os.path.join(self.main, ".git", "info", "exclude"))
        rc, o = self.run_("ignore-voorstel", "--repo", self.main)
        self.assertFalse(o["al_genegeerd"])
        self.assertEqual({v["optie"] for v in o["voorstel"]}, {"gitignore", "info-exclude"})
        for v in o["voorstel"]:
            self.assertEqual(v["regels"], [".devloop/", ".worktrees/"])
        self.assertFalse(os.path.exists(os.path.join(self.main, ".gitignore")))  # niets toegepast
        self.assertFalse(o["toegepast"])
        self.negeer(".worktrees/")
        o = self.run_("ignore-voorstel", "--repo", self.main)[1]
        self.assertTrue(o["worktrees_genegeerd"])
        self.assertFalse(o["al_genegeerd"])  # .devloop/ nog niet
        for v in o["voorstel"]:
            self.assertEqual(v["regels"], [".devloop/"])  # alleen wat nog ontbreekt
        self.negeer_devloop()
        self.assertTrue(self.run_("ignore-voorstel", "--repo", self.main)[1]["al_genegeerd"])


def snapshot(pad):
    r = {}
    for d, ds, fs in os.walk(pad):
        for n in ds + fs:
            p = os.path.join(d, n)
            st = os.lstat(p)
            r[p] = (st.st_mtime_ns, st.st_size, lees_bytes(p) if stat.S_ISREG(st.st_mode) else None)
    return r


class Controleer(Basis):
    def opbouw(self):
        self.maak()
        self.run_("maak-integratie", "--repo", self.main, "--epic", "AB-10", "--sha", self.sha0)
        self.run_("maak-feature", "--repo", self.main, "--epic", "AB-10", "--branch", "feature/ab-10")
        self.run_("maak-plan", "--repo", self.main, "--slice", "S3", "--branch", "plan-S3", "--basis", "main", "--plan-prefix", "plan-")
        os.makedirs(os.path.join(self.dl, "lopend"), exist_ok=True)

    def per_naam(self, o):
        return {w["naam"]: w for w in o["worktrees"]}

    def test_wl78_controleer_alle_soorten_en_schrijft_niets(self):
        self.opbouw()
        schrijf(os.path.join(self.wt, "los.txt"), "x")
        voor = snapshot(self.dl)
        rc, o = self.run_("controleer", "--repo", self.main, "--basis", "main")
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)
        w = self.per_naam(o)
        self.assertEqual({n: x["soort"] for n, x in w.items()},
                         {"main": "hoofd", "AB-10-AB-12": "taak", "AB-10-integratie": "integratie", "AB-10-feature": "feature",
                          "plan-S3": "plan"})
        t = w["AB-10-AB-12"]
        self.assertEqual((t["epic"], t["taak"], t["branch"], t["losgekoppeld"], t["vuil"], t["ontbreekt"]),
                         ("AB-10", "AB-12", "feat/12-login", False, ["?? los.txt"], False))
        self.assertEqual(w["AB-10-integratie"]["branch"], None)
        self.assertTrue(w["AB-10-integratie"]["losgekoppeld"])
        self.assertTrue(w["main"]["op_basis"])
        self.assertTrue(w["plan-S3"]["overgeslagen"])
        self.assertNotIn("vuil", w["plan-S3"])
        self.assertEqual(snapshot(self.dl), voor)

    def test_extra_controleer_hoofd_niet_op_basis(self):
        git(self.main, "branch", "ander", "main")
        o = self.run_("controleer", "--repo", self.main, "--basis", "ander")[1]
        self.assertFalse(self.per_naam(o)["main"]["op_basis"])

    def test_wl79_riskante_config_geen_status_wel_risico(self):
        self.maak()
        marker = self._filter(self.main)
        rc, o = self.run_("controleer", "--repo", self.main)
        self.assertEqual(rc, 0, o)
        t = self.per_naam(o)["AB-10-AB-12"]
        self.assertIn("filter.x.clean", t["risico"])
        self.assertNotIn("vuil", t)
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")

    def test_wl80_geregistreerde_worktree_met_verdwenen_map(self):
        self.maak()
        shutil.rmtree(self.wt)
        rc, o = self.run_("controleer", "--repo", self.main)
        self.assertEqual(rc, 0, o)
        self.assertTrue(self.per_naam(o)["AB-10-AB-12"]["ontbreekt"])

    def test_extra_controleer_weigert_een_repo_die_geen_git_is(self):
        rc, o = self.run_("controleer", "--repo", self.d)
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)


class Blok(unittest.TestCase):
    def test_wl101_merkteken_blok_is_gelijk_in_de_drie_werkmiddelen(self):
        def blok(naam):
            pad = os.path.join(HIER, "..", naam, naam + ".py")
            if not os.path.exists(pad):
                self.skipTest(pad + " ontbreekt")
            t = lees(pad)
            a = t.index("# ---------- lopend-merkteken (G-8")
            e = t.index("# ---------- einde lopend-merkteken (G-8) ----------")
            self.assertLess(a, e)
            return t[a:e].strip()
        eigen = blok("worktree-lifecycle")
        self.assertIn("class Merkteken:", eigen)
        self.assertEqual(eigen, blok("gate-runner"))
        self.assertEqual(eigen, blok("review-poll"))


class Aanroep(Basis):
    def json_exit2(self, *a):
        rc, o = self.run_(*a)
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (2, "GEWEIGERD", "invoerfout"), o)

    def test_wl81_h(self):
        self.json_exit2("-h")

    def test_wl81_help(self):
        self.json_exit2("--help")

    def test_wl81_geen_opdracht(self):
        self.json_exit2()

    def test_wl81_onbekende_optie(self):
        self.json_exit2("controleer", "--repo", self.main, "--onbekend")

    def test_wl81_help_bij_een_opdracht(self):
        self.json_exit2("opruim", "-h")

    def test_wl81_vervallen_opdrachten_bestaan_niet_meer(self):
        self.json_exit2("maak", "--repo", self.main, "--branch", "x", "--epic", "AB-1")
        self.json_exit2("installeer-voorstel", "--pad", self.main)

    def test_wl82_onverwachte_fout_geeft_alleen_het_type(self):
        r = self.proc("controleer", "--repo", self.main, const={"cmd_controleer": "__raise__"})
        o = json.loads(r.stdout)
        self.assertEqual((r.returncode, o["uitslag"], o["uitkomst"], o["reden"]), (2, "FOUT", "interne_fout", "ZeroDivisionError"), o)
        self.assertNotIn("Traceback", r.stdout + r.stderr)


class EisSha(unittest.TestCase):
    def test_sha1_en_sha256_geldig_rest_niet(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("wtl_sha", SCRIPT)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for n in ("a" * 40, "b" * 64):
            m.eis_sha(n)
        for n in ("a" * 39, "a" * 41, "a" * 63, "A" * 40, None):
            with self.subTest(n=n), self.assertRaises(m.Invoerfout):
                m.eis_sha(n)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
