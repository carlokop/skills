"""Tests voor gate-runner in een tijdelijke repo onder b7-test/ (geen dotnet of npm nodig).
Draaien: python3 -I test_gate_runner.py"""
import sys

sys.dont_write_bytecode = True   # G-12: geen __pycache__ achterlaten (ook onder python3 -I)
import contextlib
import gc
import importlib.util
import io
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
import warnings

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "gate-runner.py")
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


WRAPPER = ("import importlib.util, sys; sys.dont_write_bytecode = True; "
           "s = importlib.util.spec_from_file_location('gr', sys.argv[1]); m = importlib.util.module_from_spec(s); "
           "s.loader.exec_module(m); d = sys.argv[2]; m.devloop_map = lambda: d; sys.argv = ['gate-runner'] + sys.argv[3:]; "
           "import json, os; [setattr(m, k, v) for k, v in json.loads(os.environ.get('GR_TEST_ATTRS', '{}')).items()]; m.main()")


def laad_module():
    import importlib.util
    s = importlib.util.spec_from_file_location("gr", SCRIPT)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def schrijf(pad, tekst):
    with open(pad, "w") as f:
        f.write(tekst)


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="gate-runner-test-")
        self.wt = os.path.join(self.d, "wt")
        os.makedirs(os.path.join(self.wt, ".devloop"))
        git(self.wt, "init", "-q", "-b", "main")
        schrijf(os.path.join(self.wt, "package.json"), json.dumps({"scripts": {"lint": "x", "test": "y"}}))
        git(self.wt, "add", ".")
        git(self.wt, "commit", "-qm", "basis")
        self.basis = git(self.wt, "rev-parse", "HEAD")
        schrijf(os.path.join(self.wt, "ok.py"), "print('ok')\n")
        schrijf(os.path.join(self.wt, "rood.py"), "import sys; print('stuk'); sys.exit(3)\n")
        schrijf(os.path.join(self.wt, "traag.py"), "import time; time.sleep(30)\n")
        schrijf(os.path.join(self.wt, "env.py"), "import os; print('TOKEN=' + os.environ.get('GH_TOKEN', 'afwezig'))\n")
        schrijf(os.path.join(self.wt, "geen.py"), "print('No test is available in x')\n")
        # eigen HOME per test: de allowlist staat in <HOME>/.config/devloop, nooit in de echte home
        self.home = os.path.join(self.d, "home")
        self.map = os.path.join(self.home, ".config", "devloop")
        os.makedirs(self.map)
        self.env = dict(ENV, HOME=self.home)
        self.al = os.path.join(self.map, "allowlist-wt.json")
        schrijf(self.al, json.dumps({"exact": ["python3 -I ok.py", "python3 -I rood.py", "python3 -I traag.py",
                                               "python3 -I env.py", "python3 -I geen.py", "nietbestaand-programma"]}))
        self.log = os.path.join(self.wt, ".devloop", "gates-r1")   # G-11: de logmap ligt onder <hoofd>/.devloop

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def logbestanden(self):
        return [n for _, _, fs in os.walk(self.log) for n in fs if n.endswith(".log")] if os.path.exists(self.log) else []

    def run_(self, *gates, extra=(), opdracht="run", env=None):
        args = [opdracht, "--worktree", self.wt, "--log-dir", self.log,
                "--allowlist", self.al, "--basis", self.basis, *extra]
        if opdracht == "run":
            args += ["--key", "AB-1"]
        for g in gates:
            args += ["--gate", g]
        r = self.start(args, env)
        return r.returncode, json.loads(r.stdout)

    def start(self, args, env=None):
        """Start gate-runner via een wrapper die de grens op de tijdelijke map zet (niet via env of argv van het script)."""
        return subprocess.run([sys.executable, "-I", "-c", WRAPPER, SCRIPT, self.map, *args],
                              env=env or self.env, capture_output=True, text=True)

    def test_groen(self):
        rc, o = self.run_("build=python3 -I ok.py")
        self.assertEqual((rc, o["uitkomst"], o["telt_als_herstelronde"]), (0, "groen", False))
        self.assertEqual(o["resultaten"][0]["log_sha256"], __import__("hashlib").sha256(open(o["resultaten"][0]["log"], "rb").read()).hexdigest())

    def test_rood_telt_als_herstelronde(self):
        rc, o = self.run_("build=python3 -I ok.py", "suite=python3 -I rood.py")
        self.assertEqual((rc, o["uitkomst"], o["telt_als_herstelronde"]), (1, "rood", True))
        self.assertEqual([r["uitslag"] for r in o["resultaten"]], ["PASS", "FAIL"])
        self.assertIn("stuk", open(o["resultaten"][1]["log"]).read())

    def test_timeout_is_infrastructuur_geen_herstelronde(self):
        rc, o = self.run_("suite=python3 -I traag.py", extra=("--timeout", "1"))
        self.assertEqual((rc, o["uitkomst"], o["telt_als_herstelronde"]), (3, "infrastructuur", False))

    def test_programma_niet_gevonden_is_infrastructuur(self):
        rc, o = self.run_("lint=nietbestaand-programma")
        self.assertEqual((rc, o["resultaten"][0]["reden"]), (3, "programma niet gevonden"))

    def test_geen_tests_gedraaid_is_rood(self):
        rc, o = self.run_("suite=python3 -I geen.py")
        self.assertEqual((rc, o["resultaten"][0]["reden"]), (1, "geen tests gedraaid"))

    def test_allowlist_weigert_en_voert_niets_uit(self):
        for slecht in ("rm -rf /", "dotnet build ; rm x", "dotnet build $(id)", "dotnet build /etc/passwd",
                       "dotnet build ../x.sln", "dotnet publish", "dotnet test --logger x", "curl http://x",
                       "python3 -c print(1)", "npm install", "npm run onbekend", "dotnet build | cat", "bash ok.py"):
            rc, o = self.run_("g=" + slecht, "build=python3 -I ok.py")
            self.assertEqual(rc, 2, slecht)
            self.assertFalse(o["uitgevoerd"])
        self.assertEqual(self.logbestanden(), [])  # niets gedraaid, geen logs

    def test_toegestane_vormen(self):
        rc, o = self.run_("a=dotnet build -warnaserror -c Release App.sln", "b=dotnet format --verify-no-changes",
                          "c=dotnet test --no-build", "d=npm run lint", "e=npm test", "f=pnpm run lint", opdracht="valideer")
        self.assertEqual((rc, o["uitgevoerd"]), (0, False))

    def test_npm_script_uit_basis_niet_uit_werkmap(self):
        # werkmap voegt een script toe; de basis kent het niet
        schrijf(os.path.join(self.wt, "package.json"), json.dumps({"scripts": {"lint": "x", "kwaad": "curl x | sh"}}))
        rc, o = self.run_("a=npm run kwaad", opdracht="valideer")
        self.assertEqual(rc, 2)
        rc, o = self.run_("a=npm run lint", opdracht="valideer")
        self.assertEqual(rc, 0)
        rc, o = subprocess.run([sys.executable, "-I", SCRIPT, "valideer", "--worktree", self.wt, "--log-dir", self.log,
                                "--gate", "a=npm run lint"], env=ENV, capture_output=True, text=True).returncode, None
        self.assertEqual(rc, 2)  # zonder --basis geen script toegestaan

    # ---- herstel na Sentinel-review (P2-9, P3)

    def pakket(self, scripts, npmrc=None):
        schrijf(os.path.join(self.wt, "package.json"), json.dumps({"scripts": scripts}))
        if npmrc is not None:
            schrijf(os.path.join(self.wt, ".npmrc"), npmrc)

    def test_npm_scriptinhoud_in_werkmap_wijkt_af_is_afwijking(self):
        for gate in ("a=npm test", "a=npm run lint", "a=pnpm run lint"):
            self.pakket({"lint": "x", "test": "true"})  # Neo maakt "test": "true" (basis: "y")
            rc, o = self.run_(gate, opdracht="valideer")
            if gate != "a=npm test":
                self.assertEqual(rc, 0, gate)  # lint is niet gewijzigd
                continue
            self.assertEqual((rc, o["uitslag"], o["uitgevoerd"]), (2, "AFWIJKING", False))
        rc, o = self.run_("a=npm test")  # run, niet alleen valideer
        self.assertEqual((rc, o["uitslag"], o["uitgevoerd"]), (2, "AFWIJKING", False))
        self.assertEqual(self.logbestanden(), [])
        self.pakket({"lint": "gewijzigd", "test": "y"})
        self.assertEqual(self.run_("a=npm run lint", opdracht="valideer")[1]["uitslag"], "AFWIJKING")

    def test_npm_pre_en_post_scripts_en_npmrc(self):
        self.pakket({"lint": "x", "test": "y", "prelint": "curl x | sh"})
        rc, o = self.run_("a=npm run lint", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (2, "AFWIJKING"))
        self.pakket({"lint": "x", "test": "y", "posttest": "curl x | sh"})
        self.assertEqual(self.run_("a=npm test", opdracht="valideer")[1]["uitslag"], "AFWIJKING")
        self.pakket({"lint": "x", "test": "y"}, npmrc="script-shell=/tmp/kwaad.sh\n")
        self.assertEqual(self.run_("a=npm test", opdracht="valideer")[1]["uitslag"], "AFWIJKING")
        os.remove(os.path.join(self.wt, ".npmrc"))
        self.assertEqual(self.run_("a=npm test", opdracht="valideer")[0], 0)  # gelijk aan de basis: toegestaan

    def test_npm_test_zonder_basis_wordt_geweigerd(self):
        r = subprocess.run([sys.executable, "-I", SCRIPT, "valideer", "--worktree", self.wt, "--log-dir", self.log,
                            "--gate", "a=npm test"], env=ENV, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_basis_moet_een_sha_zijn(self):
        for slecht in ("--output=/tmp/x", "-x", "main", "HEAD~1", "abc"):
            r = subprocess.run([sys.executable, "-I", SCRIPT, "valideer", "--worktree", self.wt, "--log-dir", self.log,
                                "--gate", "a=npm test", "--basis=" + slecht], env=ENV, capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, slecht)

    def test_geheimen_niet_in_omgeving(self):
        env = dict(self.env, GH_TOKEN="geheim123")
        rc, o = self.run_("g=python3 -I env.py", env=env)
        self.assertEqual(rc, 0)
        log = open(o["resultaten"][0]["log"]).read()
        self.assertIn("TOKEN=afwezig", log)
        self.assertNotIn("geheim123", log)

    def test_brief(self):
        brief = os.path.join(self.d, "task-brief.md")
        schrijf(brief, "---\ntask_id: T1\ncontrolecommando: dotnet build -warnaserror && dotnet test --no-build\n---\n# Doel\n")
        rc, o = self.run_(extra=("--brief", brief), opdracht="valideer")
        self.assertEqual((rc, o["commandos"]), (0, ["dotnet build -warnaserror", "dotnet test --no-build"]))
        schrijf(brief, "---\ntask_id: T1\ncontrolecommando:\n  - npm run lint\n  - rm -rf x\n---\n")
        self.assertEqual(self.run_(extra=("--brief", brief), opdracht="valideer")[0], 2)

    # ---- allowlist alleen uit ~/.config/devloop/ met de naam van het project (CHG-213)

    def allowlist_geweigerd(self, pad, opdracht="run", worktree=None):
        args = [opdracht, "--worktree", worktree or self.wt, "--log-dir", self.log,
                "--allowlist", pad, "--basis", self.basis, "--gate", "build=python3 -I ok.py"]
        if opdracht == "run":
            args += ["--key", "AB-1"]
        r = self.start(args)
        o = json.loads(r.stdout)
        self.assertEqual((r.returncode, o["uitslag"]), (2, "GEWEIGERD"), pad)
        self.assertFalse(o["uitgevoerd"])
        self.assertEqual(self.logbestanden(), [])
        return o

    def test_allowlist_buiten_de_map_wordt_geweigerd(self):
        buiten = os.path.join(self.d, "allowlist-wt.json")
        shutil.copy(self.al, buiten)
        self.allowlist_geweigerd(buiten)

    def test_allowlist_symlink_naar_buiten_wordt_geweigerd(self):
        buiten = os.path.join(self.d, "allowlist-wt.json")
        shutil.copy(self.al, buiten)
        os.remove(self.al)
        os.symlink(buiten, self.al)
        self.allowlist_geweigerd(self.al)

    def test_allowlist_met_punt_punt_naar_buiten_wordt_geweigerd(self):
        buiten = os.path.join(self.d, "allowlist-wt.json")
        shutil.copy(self.al, buiten)
        self.allowlist_geweigerd(os.path.join(self.map, "..", "..", "..", "allowlist-wt.json"))

    def test_allowlist_met_verkeerde_projectnaam_wordt_geweigerd(self):
        ander = os.path.join(self.map, "allowlist-ander.json")
        shutil.copy(self.al, ander)
        o = self.allowlist_geweigerd(ander)
        self.assertIn("allowlist-wt.json", o["reden"])

    def test_allowlist_symlink_binnen_de_map_is_toegestaan(self):
        os.makedirs(os.path.join(self.map, "sub"))
        echt = os.path.join(self.map, "sub", "allowlist-wt.json")
        os.rename(self.al, echt)
        os.symlink(echt, self.al)
        self.assertEqual(self.run_("build=python3 -I ok.py")[0], 0)

    def test_allowlist_met_prefix_van_de_map_wordt_geweigerd(self):
        evil = os.path.join(self.home, ".config", "devloop-evil")
        os.makedirs(evil)
        pad = os.path.join(evil, "allowlist-wt.json")
        shutil.copy(self.al, pad)
        self.allowlist_geweigerd(pad)

    def test_allowlist_naam_volgt_het_echte_pad_van_een_worktree_symlink(self):
        link = os.path.join(self.d, "link")
        os.symlink(self.wt, link)
        # de naam van het echte pad ("wt") telt: allowlist-wt.json is toegestaan, allowlist-link.json niet
        r = self.start(["valideer", "--worktree", link, "--log-dir", self.log, "--allowlist", self.al,
                        "--basis", self.basis, "--gate", "a=python3 -I ok.py"])
        self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (0, "OK"))
        fout = os.path.join(self.map, "allowlist-link.json")
        shutil.copy(self.al, fout)
        self.allowlist_geweigerd(fout, worktree=link)

    def test_geweigerde_allowlist_geldt_ook_bij_valideer(self):
        buiten = os.path.join(self.d, "allowlist-wt.json")
        shutil.copy(self.al, buiten)
        self.allowlist_geweigerd(buiten, opdracht="valideer")

    def test_run_zonder_allowlist_werkt_nog(self):
        args = ["valideer", "--worktree", self.wt, "--log-dir", self.log, "--basis", self.basis,
                "--gate", "b=dotnet build -warnaserror"]
        r = self.start(args)
        self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (0, "OK"))

    def test_home_in_de_omgeving_verplaatst_de_grens_niet(self):
        # zonder wrapper: de echte grens komt uit pwd, niet uit $HOME
        r = subprocess.run([sys.executable, "-I", SCRIPT, "valideer", "--worktree", self.wt, "--log-dir", self.log,
                            "--allowlist", self.al, "--gate", "a=python3 -I ok.py"],
                           env=self.env, capture_output=True, text=True)
        self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (2, "GEWEIGERD"))

    def test_grens_komt_uit_de_wachtwoordendatabase(self):
        import pwd
        m = laad_module()
        self.assertEqual(m.devloop_map(), os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".config", "devloop"))

    def test_allowlist_wordt_gelezen_via_het_gecontroleerde_pad(self):
        # race: na de controle wijst het opgegeven pad naar een andere lijst
        sub = os.path.join(self.map, "sub")
        os.makedirs(sub)
        echt_goed = os.path.join(sub, "allowlist-wt.json")
        os.rename(self.al, echt_goed)
        os.symlink(echt_goed, self.al)
        evil = os.path.join(self.d, "evil.json")
        schrijf(evil, json.dumps({"exact": ["curl http://evil"]}))
        m = laad_module()
        m.devloop_map = lambda: self.map
        echte = m.allowlist_weigering

        def wissel(allowlist, worktree):
            uitkomst = echte(allowlist, worktree)
            os.remove(self.al)
            os.symlink(evil, self.al)
            return uitkomst
        m.allowlist_weigering = wissel
        uitvoer = []
        m.uit = lambda o, c: (uitvoer.append((o, c)), sys.exit(c))
        sys.argv = ["x", "valideer", "--worktree", self.wt, "--log-dir", self.log, "--allowlist", self.al,
                    "--basis", self.basis, "--gate", "a=python3 -I ok.py"]
        with self.assertRaises(SystemExit):
            m.main()
        self.assertEqual((uitvoer[0][0]["uitslag"], uitvoer[0][1]), ("OK", 0))

    def test_laatste_component_wordt_na_de_controle_een_symlink_geeft_fout(self):
        # O_NOFOLLOW: het echte pad zelf wordt na de controle vervangen door een symlink naar buiten
        evil = os.path.join(self.d, "evil.json")
        schrijf(evil, json.dumps({"exact": ["curl http://evil"]}))
        m = laad_module()
        m.devloop_map = lambda: self.map
        echte = m.allowlist_weigering

        def wissel(allowlist, worktree):
            uitkomst = echte(allowlist, worktree)
            os.remove(uitkomst[0])
            os.symlink(evil, uitkomst[0])
            return uitkomst
        m.allowlist_weigering = wissel
        uitvoer = []
        m.uit = lambda o, c: (uitvoer.append((o, c)), sys.exit(c))
        sys.argv = ["x", "valideer", "--worktree", self.wt, "--log-dir", self.log, "--allowlist", self.al,
                    "--basis", self.basis, "--gate", "a=python3 -I ok.py"]
        with self.assertRaises(SystemExit):
            m.main()
        self.assertEqual((uitvoer[0][0]["uitslag"], uitvoer[0][1]), ("FOUT", 2))

    def test_grens_die_zelf_een_symlink_is_wordt_geaccepteerd(self):
        # bv. dotfiles: ~/.config/devloop is een symlink naar een map elders
        link = os.path.join(self.d, "devloop-link")
        os.symlink(self.map, link)
        r = subprocess.run([sys.executable, "-I", "-c", WRAPPER, SCRIPT, link, "valideer", "--worktree", self.wt,
                            "--log-dir", self.log, "--allowlist", os.path.join(link, "allowlist-wt.json"),
                            "--basis", self.basis, "--gate", "a=python3 -I ok.py"],
                           env=self.env, capture_output=True, text=True)
        self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (0, "OK"))

    def test_ontbrekende_passwd_regel_geeft_fout_exit_2(self):
        import pwd
        m = laad_module()
        uitvoer = []
        m.uit = lambda o, c: (uitvoer.append((o, c)), sys.exit(c))
        origineel = pwd.getpwuid
        pwd.getpwuid = lambda uid: (_ for _ in ()).throw(KeyError(uid))
        sys.argv = ["x", "valideer", "--worktree", self.wt, "--log-dir", self.log, "--allowlist", self.al,
                    "--basis", self.basis, "--gate", "a=python3 -I ok.py"]
        try:
            with self.assertRaises(SystemExit):
                m.main()
        finally:
            pwd.getpwuid = origineel
        self.assertEqual((uitvoer[0][0]["uitslag"], uitvoer[0][1]), ("FOUT", 2))

    def test_allowlist_met_verkeerde_vorm_geeft_fout_exit_2(self):
        for inhoud in ([], ["a"], {"exact": [["niet", "hashbaar"]]}, {"exact": 5}):
            schrijf(self.al, json.dumps(inhoud))
            args = ["valideer", "--worktree", self.wt, "--log-dir", self.log, "--allowlist", self.al,
                    "--basis", self.basis, "--gate", "a=python3 -I ok.py"]
            r = self.start(args)
            self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (2, "FOUT"), inhoud)


# ======================================================================================================
# CHG-214/215 (SPEC §5): werkmap en key, eis-schoon, logsubmap, merkteken, omgevingsbestand, signalen, G-1/G-2
# ======================================================================================================
LIMIET_POORT = os.path.join(HIER, "..", "limiet-poort", "limiet-poort.py")
SCRIPTS = {
    "ok.py": "print('ok')\n",
    "rood.py": "import sys; print('stuk'); sys.exit(3)\n",
    "traag.py": "import os, time; open(os.path.join(os.getcwd(), '..', '..', '.devloop', 'traag.pid'), 'w').write(str(os.getpid())); time.sleep(30)\n",
    "gedraaid.py": "open('../../.devloop/gedraaid.txt', 'w').write('ja')\n",
    "omgeving.py": ("import os\nprint('FV=' + os.environ.get('FV_API_PORT', 'afwezig'))\n"
                    "print('TOKEN=' + os.environ.get('GH_TOKEN', 'afwezig'))\n"),
    "merkteken.py": ("import json, os\nl = '../../.devloop/lopend'\nn = sorted(os.listdir(l))\n"
                    "json.dump({'namen': n, 'inhoud': [open(os.path.join(l, x)).read() for x in n], 'lokaal': os.path.exists('.devloop')},"
                    " open('../../.devloop/gezien.json', 'w'))\n"),
    "hartslag.py": ("import glob, json, time\n"
                    "def h(): return json.load(open(glob.glob('../../.devloop/lopend/*.json')[0]))['hartslag']\n"
                    "a = h(); time.sleep(3); b = h()\njson.dump([a, b], open('../../.devloop/hartslag.json', 'w'))\n"),
    "slot.py": "import os, time\nos.chmod('../../.devloop/lopend', 0o500)\ntime.sleep(30)\n",
    "bondig.py": "print('No test is available in x')\n",
}
ALLOWLIST_CMDS = [f"python3 -I {n}" for n in SCRIPTS] + ["nietbestaand-programma"]


class GR(unittest.TestCase):
    """Layout: <d>/p/asp = hoofdworktree (met .devloop), worktrees onder <asp>/.worktrees/, HOME onder <d>/home."""

    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="gate-runner-test-")
        self.p = os.path.join(self.d, "p")
        self.hoofd = os.path.join(self.p, "asp")
        os.makedirs(os.path.join(self.hoofd, ".devloop"))
        git(self.hoofd, "init", "-q", "-b", "main")
        for n, tekst in SCRIPTS.items():
            schrijf(os.path.join(self.hoofd, n), tekst)
        schrijf(os.path.join(self.hoofd, ".gitignore"), "genegeerd.txt\n.worktrees/\n.devloop/\n__pycache__/\n")
        schrijf(os.path.join(self.hoofd, "package.json"), json.dumps({"scripts": {"test": "y"}}))
        git(self.hoofd, "add", ".")
        git(self.hoofd, "commit", "-qm", "basis")
        self.basis = git(self.hoofd, "rev-parse", "HEAD")
        self.home = os.path.join(self.d, "home")
        self.map = os.path.join(self.home, ".config", "devloop")
        os.makedirs(self.map)
        self.env = dict(ENV, HOME=self.home)
        self.al = os.path.join(self.map, "allowlist-asp.json")
        schrijf(self.al, json.dumps({"exact": ALLOWLIST_CMDS}))
        self.log = os.path.join(self.hoofd, ".devloop", "AB-1", "AB-2", "gates-r1")
        self.procs = []

    def tearDown(self):
        for p in self.procs:
            if p.poll() is None:
                p.kill()
            p.wait()
            p.stdout.close()
            p.stderr.close()
        for pad in (self.hoofd, os.path.join(self.hoofd, ".devloop"), os.path.join(self.hoofd, ".devloop", "lopend")):
            if os.path.isdir(pad):
                os.chmod(pad, 0o700)
        shutil.rmtree(self.d, ignore_errors=True)

    def worktree(self, naam, repo=None, plek=None):
        repo = repo or self.hoofd
        pad = plek or os.path.join(repo, ".worktrees", naam)
        os.makedirs(os.path.dirname(pad), exist_ok=True)
        git(repo, "worktree", "add", "-q", "-b", "b-" + naam.replace("/", "_"), pad)
        return pad

    def start(self, args, env=None, attrs=None):
        env = dict(env or self.env)
        if attrs:
            env["GR_TEST_ATTRS"] = json.dumps(attrs)
        return subprocess.run([sys.executable, "-I", "-c", WRAPPER, SCRIPT, self.map, *args],
                              env=env, capture_output=True, text=True, timeout=120)

    def args(self, w, *gates, opdracht="run", key="AB-2", log=None, allowlist=None, extra=()):
        a = [opdracht, "--worktree", w, "--allowlist", allowlist or self.al, "--basis", self.basis]
        if log is not False and opdracht == "run":
            a += ["--log-dir", log or self.log]
        if key and opdracht == "run":
            a += ["--key", key]
        for g in gates:
            a += ["--gate", g]
        return a + list(extra)

    def run_(self, w, *gates, attrs=None, env=None, **kw):
        r = self.start(self.args(w, *gates, **kw), env=env, attrs=attrs)
        return r.returncode, json.loads(r.stdout), r

    def hoofd_pad(self, *d):
        return os.path.join(self.hoofd, ".devloop", *d)

    def lopend(self):
        pad = self.hoofd_pad("lopend")
        return sorted(os.listdir(pad)) if os.path.isdir(pad) else []

    def taak(self):
        return self.worktree("AB-1-AB-2")

    # ---- GR-a: allowlistnaam uit het pad
    def test_GR_01_allowlist_naam_is_het_project_boven_een_worktrees_map(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)

    def test_GR_02_allowlist_met_de_naam_van_de_worktree_wordt_geweigerd(self):
        w = self.taak()
        fout = os.path.join(self.map, "allowlist-AB-1-AB-2.json")
        shutil.copy(self.al, fout)
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer", allowlist=fout)
        self.assertEqual((rc, o["uitslag"]), (2, "GEWEIGERD"))

    def test_GR_03_hoofdworktree_gebruikt_de_eigen_mapnaam(self):
        rc, o, _ = self.run_(self.hoofd, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)

    def test_GR_04_worktree_van_een_ander_project_met_allowlist_van_asp_wordt_geweigerd(self):
        ander = os.path.join(self.p, "ander")
        os.makedirs(ander)
        git(ander, "init", "-q", "-b", "main")
        git(ander, "commit", "-q", "--allow-empty", "-m", "i")
        w = self.worktree("AB-1-AB-2", repo=ander)
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (2, "GEWEIGERD"))

    # ---- GR-b: welke werkmap
    def test_GR_05_worktrees_map_die_een_symlink_is_geeft_fout(self):
        w = self.taak()
        os.rename(os.path.join(self.hoofd, ".worktrees"), os.path.join(self.d, "elders"))
        os.symlink(os.path.join(self.d, "elders"), os.path.join(self.hoofd, ".worktrees"))
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    def test_GR_06_worktree_buiten_hoofd_en_buiten_worktrees_is_onbekend(self):
        w = self.worktree("AB-1-AB-2", plek=os.path.join(self.p, "elders", "AB-1-AB-2"))
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitkomst"]), (2, "onbekende_worktree"))

    def test_GR_07_plan_werkmap_is_onbekend(self):
        w = self.worktree("plan-S3")
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitkomst"]), (2, "onbekende_worktree"))

    def test_GR_08_map_onder_worktrees_die_niet_geregistreerd_is_onbekend(self):
        w = os.path.join(self.hoofd, ".worktrees", "AB-1-AB-9")
        os.makedirs(w)
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer")
        self.assertEqual((rc, o["uitkomst"]), (2, "onbekende_worktree"))

    # ---- GR-c: --eis-schoon
    def test_GR_09_eis_schoon_met_ongetrackt_bestand_is_vuil_en_voert_niets_uit(self):
        w = self.taak()
        schrijf(os.path.join(w, "nieuw.txt"), "x")
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py", extra=("--eis-schoon",))
        self.assertEqual((rc, o["uitslag"], o["telt_als_herstelronde"]), (1, "VUIL", False), o)
        self.assertIn("nieuw.txt", o["vuil"][0])
        self.assertEqual(o["volgende"], "terug naar de bouwer (geen gatesronde)")
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_10_eis_schoon_met_alleen_genegeerde_bestanden_draait_de_commandos(self):
        w = self.taak()
        schrijf(os.path.join(w, "genegeerd.txt"), "x")
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py", extra=("--eis-schoon",))
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)
        self.assertTrue(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_11_eis_schoon_met_filter_in_de_config_is_riskante_config(self):
        w = self.taak()
        ran = os.path.join(self.d, "filter-ran")
        git(w, "config", "filter.x.clean", f"touch {ran}")
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py", extra=("--eis-schoon",))
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (2, "GEWEIGERD", "riskante_config"), o)
        self.assertFalse(os.path.exists(ran))
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_x1_eis_schoon_op_de_hoofdworktree_telt_het_eigen_merkteken_niet_mee(self):
        rc, o, _ = self.run_(self.hoofd, "g=python3 -I ok.py", key="AB-7", extra=("--eis-schoon",))
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)

    # ---- GR-e/G-11: logmap per run
    def test_GR_12_twee_runs_geven_submappen_1_en_2_en_overschrijven_niets(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o1, _ = self.run_(w, "build=python3 -I ok.py")
        self.assertEqual(rc, 0, o1)
        eerste = os.path.join(self.log, "1", "01-build.log")
        with open(eerste, "rb") as f:
            voor = f.read()
        rc, o2, _ = self.run_(w, "build=python3 -I ok.py")
        self.assertEqual(rc, 0, o2)
        self.assertEqual((o1["logmap"], o2["logmap"]), (os.path.join(self.log, "1"), os.path.join(self.log, "2")))
        self.assertTrue(os.path.exists(os.path.join(self.log, "2", "01-build.log")))
        with open(eerste, "rb") as f:
            self.assertEqual(f.read(), voor)

    def test_GR_13a_log_dir_buiten_de_devloop_map_is_fout(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", log=os.path.join(self.d, "elders"))
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(os.path.join(self.d, "elders")))

    def test_GR_13b_log_dir_met_punt_punt_naar_buiten_is_fout(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", log=os.path.join(self.hoofd, ".devloop", "..", "buiten"))
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(os.path.join(self.hoofd, "buiten")))

    def test_GR_13c_log_dir_met_symlink_tussenmap_is_fout(self):
        w = self.taak()
        os.mkdir(os.path.join(self.d, "doel"))
        os.symlink(os.path.join(self.d, "doel"), self.hoofd_pad("AB-1"))
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", log=self.log)
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertEqual(os.listdir(os.path.join(self.d, "doel")), [])

    def _log_gereserveerd(self, *deel):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", log=self.hoofd_pad(*deel) if deel else self.hoofd_pad())
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    def test_GR_36_log_dir_mag_devloop_zelf_niet_zijn(self):
        self._log_gereserveerd()

    def test_GR_37_log_dir_mag_lopend_niet_zijn(self):
        self._log_gereserveerd("lopend")

    def test_GR_38_log_dir_mag_omgeving_niet_zijn(self):
        self._log_gereserveerd("omgeving")

    def _niets_aangemaakt(self, deel):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", log=self.hoofd_pad(deel, "nieuw", "gates-r1"))
        self.assertEqual((rc, o["uitkomst"]), (2, "log_dir_gereserveerd"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad(deel, "nieuw")))

    def test_GR_x6_gereserveerde_log_dir_onder_lopend_maakt_niets_aan(self):
        self._niets_aangemaakt("lopend")

    def test_GR_x7_gereserveerde_log_dir_onder_omgeving_maakt_niets_aan(self):
        self._niets_aangemaakt("omgeving")

    def test_GR_x3_omgeving_map_die_een_symlink_is_geeft_fout(self):
        w = self.taak()
        os.mkdir(os.path.join(self.d, "elders-omg"))
        schrijf(os.path.join(self.d, "elders-omg", "AB-1-AB-2.env"), 'FV_API_PORT="1"\n')
        os.symlink(os.path.join(self.d, "elders-omg"), self.hoofd_pad("omgeving"))
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_x4_eis_schoon_op_hoofd_sluit_een_niet_genegeerde_devloop_uit(self):
        schrijf(os.path.join(self.hoofd, ".gitignore"), "genegeerd.txt\n.worktrees/\n__pycache__/\n")
        git(self.hoofd, "commit", "-qam", "devloop niet genegeerd")
        schrijf(self.hoofd_pad("rommel.txt"), "x")
        rc, o, _ = self.run_(self.hoofd, "g=python3 -I ok.py", key="AB-7", extra=("--eis-schoon",))
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)

    def test_GR_x5_meer_dan_de_grens_aan_worktrees_is_fout(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer", attrs={"MAX_WORKTREES": 1})
        self.assertEqual((rc, o["uitkomst"]), (2, "onbekende_worktree"), o)

    # ---- key
    def test_GR_14_run_zonder_key_is_fout(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", key=None)
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    def test_GR_15_valideer_zonder_key_valideert_gewoon(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer", key=None)
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)

    def test_GR_35a_valideer_zonder_log_dir_valideert_gewoon(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", opdracht="valideer", log=False)
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)

    def test_GR_35b_valideer_met_niet_bestaande_log_dir_maakt_geen_map(self):
        w = self.taak()
        bestaat_niet = os.path.join(self.d, "bestaat", "niet")
        r = self.start([*self.args(w, "g=python3 -I ok.py", opdracht="valideer"), "--log-dir", bestaat_niet])
        self.assertEqual((r.returncode, json.loads(r.stdout)["uitslag"]), (0, "OK"))
        self.assertFalse(os.path.exists(os.path.dirname(bestaat_niet)))
        self.assertFalse(os.path.exists(self.log))

    def test_GR_16_key_die_niet_bij_de_taakworktree_past_is_key_past_niet(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py", key="AB-1")
        self.assertEqual((rc, o["uitkomst"]), (2, "key_past_niet"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_17_epic_key_past_bij_de_integratieworktree(self):
        w = self.worktree("AB-1-integratie")
        self.env_bestand('FV_API_PORT="1"\n', "AB-1-integratie.env")
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", key="AB-1")
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)

    def test_GR_17b_taak_key_past_niet_bij_de_integratieworktree(self):
        w = self.worktree("AB-1-integratie")
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", key="AB-2")
        self.assertEqual((rc, o["uitkomst"]), (2, "key_past_niet"), o)

    def test_GR_17c_epic_key_past_bij_de_featureworktree(self):
        w = self.worktree("AB-1-feature")
        self.env_bestand('FV_API_PORT="1"\n', "AB-1-feature.env")
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", key="AB-1")
        self.assertEqual((rc, o["uitslag"]), (0, "GROEN"), o)

    def test_GR_17d_ongeldige_key_is_invoerfout(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I ok.py", key="ab-2")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    # ---- GR-f: merkteken
    def test_GR_18_merkteken_staat_in_de_hoofdworktree_en_is_geldig(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(w, "g=python3 -I merkteken.py")
        self.assertEqual(rc, 0, o)
        with open(self.hoofd_pad("gezien.json")) as f:
            gezien = json.load(f)
        self.assertFalse(gezien["lokaal"])
        (naam,), (inhoud,) = gezien["namen"], gezien["inhoud"]
        d = json.loads(inhoud)
        spec = importlib.util.spec_from_file_location("limiet_poort", LIMIET_POORT)
        lp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lp)
        self.assertTrue(lp.geldig_merkteken(d), d)
        self.assertEqual(naam, f"AB-2-gates-{d['pid']}.json")
        self.assertEqual((d["key"], d["soort"], d["verzoek_id"]), ("AB-2", "gates", None))

    def test_GR_19a_merkteken_is_weg_na_groen(self):
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(self.taak(), "g=python3 -I ok.py")
        self.assertEqual((rc, self.lopend()), (0, []))

    def test_GR_19b_merkteken_is_weg_na_rood(self):
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(self.taak(), "g=python3 -I rood.py")
        self.assertEqual((rc, self.lopend()), (1, []))

    def test_GR_19c_merkteken_is_weg_na_infrastructuur(self):
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(self.taak(), "g=nietbestaand-programma")
        self.assertEqual((rc, self.lopend()), (3, []))

    def test_GR_20_hartslag_wordt_tijdens_een_langer_commando_ververst(self):
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(self.taak(), "g=python3 -I hartslag.py", attrs={"HARTSLAG_TIK": 1, "WACHT_STAP": 0.3})
        self.assertEqual(rc, 0, o)
        with open(self.hoofd_pad("hartslag.json")) as f:
            voor, na = json.load(f)
        self.assertGreater(na, voor)

    # ---- GR-g: omgevingsbestand
    def env_bestand(self, tekst, naam="AB-1-AB-2.env"):
        os.makedirs(self.hoofd_pad("omgeving"), exist_ok=True)
        pad = self.hoofd_pad("omgeving", naam)
        schrijf(pad, tekst)
        return pad

    def test_GR_21_omgevingsbestand_komt_in_de_omgeving_en_geheimen_niet(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="20001"\nWORKTREE_ID="ab_1_ab_2"\n')
        rc, o, _ = self.run_(w, "g=python3 -I omgeving.py", env=dict(self.env, GH_TOKEN="geheim"))
        self.assertEqual(rc, 0, o)
        with open(o["resultaten"][0]["log"]) as f:
            log = f.read()
        self.assertIn("FV=20001", log)
        self.assertIn("TOKEN=afwezig", log)
        self.assertEqual(o["variabelen_namen"], ["FV_API_PORT", "WORKTREE_ID"])
        self.assertEqual(o["omgeving"], self.hoofd_pad("omgeving", "AB-1-AB-2.env"))

    def test_GR_21b_omgevingsbestand_wint_van_env_behoud(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="20001"\n')
        rc, o, _ = self.run_(w, "g=python3 -I omgeving.py", env=dict(self.env, FV_API_PORT="1"), extra=("--env-behoud", "FV_API_PORT"))
        self.assertEqual(rc, 0, o)
        with open(o["resultaten"][0]["log"]) as f:
            self.assertIn("FV=20001", f.read())

    def test_GR_22_ontbrekend_omgevingsbestand_is_infrastructuur_en_voert_niets_uit(self):
        w = self.taak()
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (3, "INFRASTRUCTUUR", "omgeving_ontbreekt"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_23_omgevingsbestand_met_verboden_naam_is_fout(self):
        w = self.taak()
        self.env_bestand('PATH="/x"\n')
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_23b_omgevingsbestand_met_verboden_voorvoegsel_is_fout(self):
        self.env_bestand('git_dir="x"\n')
        rc, o, _ = self.run_(self.taak(), "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    def test_GR_23c_omgevingsbestand_met_ongeldig_teken_in_de_waarde_is_fout(self):
        self.env_bestand('FV_API_PORT="$HOME"\n')
        rc, o, _ = self.run_(self.taak(), "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)

    def test_GR_24_omgevingsbestand_zonder_aanhalingstekens_is_fout(self):
        self.env_bestand("FV_API_PORT=20001\n")
        rc, o, _ = self.run_(self.taak(), "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_25_omgevingsbestand_dat_een_symlink_is_geeft_fout(self):
        w = self.taak()
        elders = os.path.join(self.d, "elders.env")
        schrijf(elders, 'FV_API_PORT="1"\n')
        os.makedirs(self.hoofd_pad("omgeving"))
        os.symlink(elders, self.hoofd_pad("omgeving", "AB-1-AB-2.env"))
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    def test_GR_26_env_in_de_werkmap_wordt_nooit_gelezen(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="20001"\n')
        schrijf(os.path.join(w, ".env"), "FV_API_PORT=1\n")
        rc, o, _ = self.run_(w, "g=python3 -I omgeving.py")
        self.assertEqual(rc, 0, o)
        with open(o["resultaten"][0]["log"]) as f:
            self.assertIn("FV=20001", f.read())

    def test_GR_26b_hoofdworktree_heeft_geen_omgevingsbestand_nodig(self):
        rc, o, _ = self.run_(self.hoofd, "g=python3 -I ok.py", key="AB-7")
        self.assertEqual(rc, 0, o)
        self.assertNotIn("omgeving", o)

    # ---- signalen en hartslag
    def test_GR_27_sigterm_doodt_de_kindprocesgroep_en_wist_het_merkteken(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="1"\n')
        p = subprocess.Popen([sys.executable, "-I", "-c", WRAPPER, SCRIPT, self.map, *self.args(w, "g=python3 -I traag.py")],
                             env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.procs.append(p)
        pidbestand = self.hoofd_pad("traag.pid")
        for _ in range(100):
            if os.path.exists(pidbestand) and open(pidbestand).read():
                break
            time.sleep(0.1)
        kindpid = int(open(pidbestand).read())
        p.send_signal(signal.SIGTERM)
        out, _ = p.communicate(timeout=30)
        self.assertEqual(p.returncode, 3)
        self.assertEqual(json.loads(out)["uitslag"], "INFRASTRUCTUUR")
        self.assertEqual(self.lopend(), [])
        with self.assertRaises(ProcessLookupError):
            os.kill(kindpid, 0)

    def test_GR_28_niet_te_verversen_hartslag_stopt_het_commando_met_infrastructuur(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="1"\n')
        t0 = time.time()
        rc, o, _ = self.run_(w, "g=python3 -I slot.py", attrs={"HARTSLAG_TIK": 0.5, "HARTSLAG_GRENS": 2, "WACHT_STAP": 0.3})
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (3, "INFRASTRUCTUUR", "merkteken_fout"), o)
        self.assertLess(time.time() - t0, 20)

    def test_GR_28b_devloop_niet_beschrijfbaar_is_infrastructuur_en_voert_niets_uit(self):
        w = self.taak()
        self.env_bestand('FV_API_PORT="1"\n')
        os.makedirs(self.log)
        os.chmod(self.hoofd_pad("AB-1", "AB-2", "gates-r1"), 0o500)   # logsubmap kan niet worden aangemaakt
        rc, o, _ = self.run_(w, "g=python3 -I gedraaid.py")
        self.assertEqual((rc, o["uitslag"]), (3, "INFRASTRUCTUUR"), o)
        self.assertFalse(os.path.exists(self.hoofd_pad("gedraaid.txt")))

    # ---- GR-h, regressies, G-1/G-2
    def test_GR_29_commando_uit_brief_laat_geen_bestand_open(self):
        brief = os.path.join(self.d, "brief.md")
        schrijf(brief, "---\ncontrolecommando: dotnet build -warnaserror\n---\n")
        m = laad_module()
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            self.assertEqual(m.commando_uit_brief(brief), ["dotnet build -warnaserror"])
            gc.collect()
        self.assertEqual([x for x in w if issubclass(x.category, ResourceWarning)], [])

    def test_GR_29b_brief_die_een_symlink_is_wordt_geweigerd(self):
        echt = os.path.join(self.d, "echt.md")
        schrijf(echt, "---\ncontrolecommando: dotnet test\n---\n")
        brief = os.path.join(self.d, "brief.md")
        os.symlink(echt, brief)
        m = laad_module()
        with self.assertRaises(OSError):
            m.commando_uit_brief(brief)

    def test_GR_30_dotnet_commandos_van_chg_216_blijven_geldig(self):
        rc, o, _ = self.run_(self.taak(), "build=dotnet build -warnaserror", "format=dotnet format --verify-no-changes",
                             "suite=dotnet test", opdracht="valideer")
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)

    def test_GR_31_geen_gate_en_geen_brief_is_fout(self):
        self.env_bestand('FV_API_PORT="1"\n')
        rc, o, _ = self.run_(self.taak())
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertIn("geen commando", o["reden"])

    def test_GR_32_git_time_out_is_infrastructuur(self):
        nep = os.path.join(self.d, "nep-git")
        schrijf(nep, '#!/bin/sh\nfor a in "$@"; do [ "$a" = worktree ] && sleep 5; done\nexec git "$@"\n')
        os.chmod(nep, 0o755)
        rc, o, _ = self.run_(self.taak(), "g=python3 -I ok.py", opdracht="valideer",
                             attrs={"GIT_TIMEOUT": 1, "GIT_VEILIG": [nep, "--no-optional-locks"]})
        self.assertEqual((rc, o["uitslag"], o["uitkomst"]), (3, "INFRASTRUCTUUR", "git_timeout"), o)

    def _json_fout(self, *args):
        r = self.start(list(args))
        o = json.loads(r.stdout)
        self.assertEqual((r.returncode, o["uitslag"], o["uitkomst"]), (2, "FOUT", "invoerfout"), o)

    def test_GR_33a_dash_h_geeft_json(self):
        self._json_fout("-h")

    def test_GR_33b_help_geeft_json(self):
        self._json_fout("--help")

    def test_GR_33c_onbekende_optie_geeft_json(self):
        self._json_fout("valideer", "--worktree", self.hoofd, "--onzin")

    def test_GR_34_onverwachte_fout_geeft_interne_fout_zonder_traceback(self):
        m = laad_module()
        m.devloop_map = lambda: self.map
        m.valideer = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("geheim"))
        buf = io.StringIO()
        with self.assertRaises(SystemExit) as cm, contextlib.redirect_stdout(buf):
            m.main(self.args(self.hoofd, "g=python3 -I ok.py", opdracht="valideer"))
        self.assertEqual(cm.exception.code, 2)
        u = json.loads(buf.getvalue())
        self.assertEqual((u["uitslag"], u["uitkomst"], u["reden"]), ("FOUT", "interne_fout", "RuntimeError"))

    def test_GR_x2_protocol_ext_staat_in_git_veilig(self):
        self.assertIn("protocol.ext.allow=never", laad_module().GIT_VEILIG)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
