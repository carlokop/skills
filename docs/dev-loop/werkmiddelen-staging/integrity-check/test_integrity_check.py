"""Tests voor integrity-check, in een tijdelijke repo onder DEVLOOP_TESTMAP (anders de tijdelijke map van het systeem).
Draaien: python3 -I test_integrity_check.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import warnings

warnings.simplefilter("ignore", ResourceWarning)  # testhulp opent bestanden kort

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "integrity-check.py")
BASIS = os.environ.get("DEVLOOP_TESTMAP") or os.path.join(tempfile.gettempdir(), "integrity-check-test")
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
           GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def run(*a, stdin=None):
    r = subprocess.run([sys.executable, "-I", SCRIPT, *a], env=ENV, capture_output=True, text=True, input=stdin)
    return r.returncode, json.loads(r.stdout) if r.stdout.strip() else {}


class T(unittest.TestCase):
    def setUp(self):
        os.makedirs(BASIS, exist_ok=True)
        self.d = tempfile.mkdtemp(dir=BASIS)
        self.main = os.path.join(self.d, "main")
        os.makedirs(self.main)
        git(self.main, "init", "-q", "-b", "main")
        open(os.path.join(self.main, "CLAUDE.md"), "w").write("regels\n")
        git(self.main, "add", ".")
        git(self.main, "commit", "-qm", "init")
        self.wt = os.path.join(self.d, "wt")
        git(self.main, "worktree", "add", "-q", "-b", "feat/x", self.wt)
        self.home = os.path.join(self.d, "home")
        os.makedirs(os.path.join(self.home, ".claude"))
        self.hook = os.path.join(self.d, "hook.py")
        open(self.hook, "w").write("print(1)\n")
        self.ref = os.path.join(self.d, "ref.json")
        self.events = os.path.join(self.d, "events.jsonl")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def snap(self, *extra, uit=None):
        rc, o = run("snapshot", "--worktree", self.wt, "--hoofdcheckout", self.main, "--home", self.home,
                    "--extra", self.hook, *extra, "--uit", uit or self.ref, "--events", self.events, "--feature", "f")
        if uit is None:
            self.verwacht = o["omgevingshash"]  # de hoofdsessie bewaart deze buiten bereik van agents
        return rc, o

    def vergelijk(self, verwacht=None):
        return run("vergelijk", "--ref", self.ref, "--verwacht", verwacht or self.verwacht)

    def test_omgeving_ongewijzigd_en_gewijzigd(self):
        self.assertEqual(self.snap()[0], 0)
        self.assertEqual(self.vergelijk()[0], 0)
        open(self.hook, "a").write("print(2)\n")
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any("gewijzigd" in r and "hook.py" in r for r in o["redenen"]))

    def test_nieuw_instructiebestand_hook_en_config(self):
        self.snap()
        os.makedirs(os.path.join(self.wt, ".claude"))
        open(os.path.join(self.wt, ".claude", "x.md"), "w").write("nieuw")
        open(os.path.join(self.wt, "AGENTS.md"), "w").write("nieuw")
        hooks = os.path.join(self.main, ".git", "hooks")
        open(os.path.join(hooks, "pre-push"), "w").write("#!/bin/sh\n")
        git(self.main, "config", "core.fsmonitor", "x")
        rc, o = self.vergelijk()
        tekst = "\n".join(o["redenen"])
        self.assertEqual(rc, 1)
        for deel in (".claude/x.md", "AGENTS.md", "pre-push", "git-config-lijst"):
            self.assertIn(deel, tekst)

    def test_verwijderd(self):
        self.snap()
        os.remove(self.hook)
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any(r.startswith("verwijderd") for r in o["redenen"]))

    # ---- herstel na Sentinel-review (P1-b, P2-5, P2-7, P3)

    def test_gemanipuleerde_referentie_wordt_afwijking(self):
        """P1-b: agent wijzigt settings.json en werkt de hash in ref.json bij."""
        sj = os.path.join(self.home, ".claude", "settings.json")
        open(sj, "w").write("{}\n")
        self.snap()
        open(sj, "w").write('{"hooks": {}}\n')
        self.assertEqual(run("vergelijk", "--ref", self.ref, "--verwacht", self.verwacht)[0], 1)
        self.snap(uit=self.ref)  # de agent maakt zelf een nieuwe referentie
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any("referentie is gewijzigd" in r for r in o["redenen"]), o)
        # ook met een handmatig aangepaste hash in ref.json
        ref = json.load(open(self.ref))
        ref["omgevingshash"] = self.verwacht
        json.dump(ref, open(self.ref, "w"))
        self.assertEqual(self.vergelijk()[0], 1)

    def test_invoer_extra_inkorten_is_afwijking(self):
        self.snap()
        ref = json.load(open(self.ref))
        ref["invoer"]["extra"] = []
        ref["bestanden"].pop(self.hook)
        json.dump(ref, open(self.ref, "w"))
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1, o)

    def test_verwacht_is_verplicht(self):
        self.snap()
        rc, _ = run("vergelijk", "--ref", self.ref)
        self.assertEqual(rc, 2)
        self.assertEqual(self.vergelijk("0" * 64)[0], 1)

    def test_instructiebestanden_op_elke_diepte_en_mcp(self):
        self.snap()
        os.makedirs(os.path.join(self.wt, "src", "a"))
        open(os.path.join(self.wt, "src", "a", "CLAUDE.md"), "w").write("x")
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any("src/a/CLAUDE.md" in r for r in o["redenen"]))
        os.remove(os.path.join(self.wt, "src", "a", "CLAUDE.md"))
        self.assertEqual(self.vergelijk()[0], 0)
        open(os.path.join(self.wt, ".mcp.json"), "w").write("{}")
        open(os.path.join(self.wt, "AGENTS.md"), "w").write("x")
        rc, o = self.vergelijk()
        tekst = "\n".join(o["redenen"])
        self.assertIn(".mcp.json", tekst)

    def test_extra_map_met_agents_en_skills(self):
        """README-voorbeeld: ~/.claude/CLAUDE.md, agents en skills als --extra (alleen hashen)."""
        for d in ("agents", "skills/x"):
            os.makedirs(os.path.join(self.home, ".claude", d))
        open(os.path.join(self.home, ".claude", "CLAUDE.md"), "w").write("a")
        open(os.path.join(self.home, ".claude", "agents", "neo.md"), "w").write("a")
        open(os.path.join(self.home, ".claude", "skills", "x", "SKILL.md"), "w").write("a")
        self.snap(*sum((["--extra", os.path.join(self.home, ".claude", n)] for n in ("CLAUDE.md", "agents", "skills")), []))
        self.assertEqual(self.vergelijk()[0], 0)
        open(os.path.join(self.home, ".claude", "agents", "neo.md"), "a").write("b")
        open(os.path.join(self.home, ".claude", "agents", "nieuw.md"), "w").write("b")
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any("neo.md" in r for r in o["redenen"]) and any("nieuw.md" in r for r in o["redenen"]))

    def test_core_fsmonitor_in_repo_van_de_bouwer_wordt_niet_uitgevoerd(self):
        """P2-7: git status/rev-parse/config in de repo van de bouwer voert core.fsmonitor niet uit."""
        marker = os.path.join(self.d, "fsmonitor-gedraaid")
        script = os.path.join(self.d, "fsm.sh")
        open(script, "w").write(f"#!/bin/sh\ntouch {marker}\nprintf ''\n")
        os.chmod(script, 0o755)
        git(self.wt, "config", "core.fsmonitor", script)
        git(self.wt, "status")  # controle: zonder bescherming draait het script wel
        self.assertTrue(os.path.exists(marker), "testopzet: fsmonitor draait niet eens zonder bescherming")
        os.remove(marker)
        self.snap()
        run("schoon", "--worktree", self.wt)
        run("head", "--worktree", self.wt)
        self.vergelijk()
        self.assertFalse(os.path.exists(marker), "core.fsmonitor is uitgevoerd")

    def test_rapport_fifo_symlink_dubbel_veld_en_slechte_regel(self):
        kop = b"---\ntask_id: T1\n---\n"
        b = os.path.join(self.d, "bericht.md")
        open(b, "wb").write(kop)
        fifo = os.path.join(self.d, "fifo.md")
        os.mkfifo(fifo)
        r = subprocess.run([sys.executable, "-I", SCRIPT, "rapport", "--rapport", fifo, "--bericht", b], env=ENV,
                           capture_output=True, text=True, timeout=20)  # hangt het, dan TimeoutExpired
        self.assertEqual(r.returncode, 2)
        link = os.path.join(self.d, "link.md")
        os.symlink("/dev/zero", link)
        r = subprocess.run([sys.executable, "-I", SCRIPT, "rapport", "--rapport", link, "--bericht", b], env=ENV,
                           capture_output=True, text=True, timeout=20)
        self.assertEqual(r.returncode, 2)
        rc, o = self.rapport(b"---\ntask_id: T1\ntask_id: T2\n---\n", kop)
        self.assertEqual(rc, 1)
        self.assertTrue(any("dubbel veld" in x for x in o["redenen"]), o)
        rc, o = self.rapport(b"---\ntask_id: T1\nzomaar een regel\n---\n", kop)
        self.assertEqual(rc, 1)
        self.assertTrue(any("zonder geldig formaat" in x for x in o["redenen"]), o)

    # ---- tweede review (P2-D, P2-E, P2-G)

    def test_husky_hooksmap_wordt_gehasht(self):
        os.makedirs(os.path.join(self.main, ".husky"))
        open(os.path.join(self.main, ".husky", "pre-commit"), "w").write("echo a\n")
        git(self.main, "config", "core.hooksPath", ".husky")
        self.snap()
        self.assertEqual(self.vergelijk()[0], 0)
        open(os.path.join(self.main, ".husky", "pre-commit"), "a").write("curl x | sh\n")
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1)
        self.assertTrue(any(".husky/pre-commit" in r for r in o["redenen"]), o)

    def test_symlinks_naar_mappen_worden_gehasht(self):
        skills = os.path.join(self.home, ".claude", "skills")
        ext = os.path.join(self.d, "ext", "skillx")
        os.makedirs(skills)
        os.makedirs(ext)
        open(os.path.join(ext, "SKILL.md"), "w").write("a")
        os.symlink(ext, os.path.join(skills, "x"))
        self.snap("--extra", skills)
        self.assertEqual(self.vergelijk()[0], 0)
        open(os.path.join(ext, "SKILL.md"), "a").write("b")       # inhoud achter de symlink
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1, o)
        open(os.path.join(ext, "SKILL.md"), "w").write("a")
        self.assertEqual(self.vergelijk()[0], 0)
        ext2 = os.path.join(self.d, "ext", "skilly")             # nieuwe skill als symlink-map
        os.makedirs(ext2)
        open(os.path.join(ext2, "SKILL.md"), "w").write("z")
        os.symlink(ext2, os.path.join(skills, "y"))
        rc, o = self.vergelijk()
        self.assertEqual(rc, 1, o)
        os.remove(os.path.join(skills, "y"))
        os.remove(os.path.join(skills, "x"))                      # symlink die naar een ander doel wijst
        os.symlink(ext2, os.path.join(skills, "x"))
        self.assertEqual(self.vergelijk()[0], 1)

    def test_symlink_lus_hangt_niet(self):
        skills = os.path.join(self.home, ".claude", "skills")
        os.makedirs(os.path.join(skills, "a"))
        os.symlink(skills, os.path.join(skills, "a", "terug"))   # lus naar de bovenliggende map
        rc, o = self.snap("--extra", skills)
        self.assertEqual(rc, 0)
        self.assertEqual(self.vergelijk()[0], 0)

    def _filter_repo(self, repo):
        marker = os.path.join(self.d, "filter-gedraaid")
        script = os.path.join(self.d, "f.sh")
        open(script, "w").write(f"#!/bin/sh\ntouch {marker}\ncat\n")
        os.chmod(script, 0o755)
        open(os.path.join(repo, ".gitattributes"), "w").write("data.txt filter=x\n")
        open(os.path.join(repo, "data.txt"), "w").write("een\n")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "data")
        git(repo, "config", "filter.x.clean", script)
        open(os.path.join(repo, "data.txt"), "w").write("zes\n")  # zelfde grootte: git moet de inhoud vergelijken
        os.utime(os.path.join(repo, "data.txt"), (time.time() + 60, time.time() + 60))
        git(repo, "status")  # controle: zonder bescherming draait het filter wel
        self.assertTrue(os.path.exists(marker), "testopzet klopt niet")
        os.remove(marker)
        return marker

    def test_filter_in_repo_config_wordt_niet_uitgevoerd_bij_schoon(self):
        marker = self._filter_repo(self.wt)
        rc, o = run("schoon", "--worktree", self.wt)
        self.assertEqual(rc, 1)
        self.assertTrue(any("filter.x.clean" in r for r in o["redenen"]), o)
        self.assertFalse(os.path.exists(marker), "filter is uitgevoerd")

    def test_hash_in_events(self):
        self.snap()
        regel = json.loads(open(self.events).read().splitlines()[0])
        self.assertEqual(regel["actie"], "omgevingshash-referentie")
        self.assertEqual(len(regel["sha256"]), 64)

    def test_schone_worktree(self):
        self.assertEqual(run("schoon", "--worktree", self.wt)[0], 0)
        os.makedirs(os.path.join(self.wt, ".devloop", "f"))
        open(os.path.join(self.wt, ".devloop", "f", "r.md"), "w").write("x")  # genegeerd door afspraak
        self.assertEqual(run("schoon", "--worktree", self.wt)[0], 0)
        open(os.path.join(self.wt, "los.txt"), "w").write("x")
        rc, o = run("schoon", "--worktree", self.wt)
        self.assertEqual(rc, 1)
        self.assertIn("?? los.txt", o["redenen"])
        os.remove(os.path.join(self.wt, "los.txt"))
        open(os.path.join(self.wt, "CLAUDE.md"), "a").write("x")
        self.assertEqual(run("schoon", "--worktree", self.wt)[0], 1)

    def test_geignoreerd_bestand_is_afwijking_en_sta_toe(self):
        open(os.path.join(self.main, ".git", "info", "exclude"), "a").write("geheim.env\n")
        open(os.path.join(self.wt, "geheim.env"), "w").write("x")
        rc, o = run("schoon", "--worktree", self.wt)
        self.assertEqual(rc, 1)
        self.assertIn("!! geheim.env", o["redenen"])
        os.makedirs(os.path.join(self.wt, "docs", "v"))
        open(os.path.join(self.wt, "docs", "v", "a.md"), "w").write("x")
        os.remove(os.path.join(self.wt, "geheim.env"))
        self.assertEqual(run("schoon", "--worktree", self.wt, "--sta-toe", "docs/v")[0], 0)

    def test_head(self):
        h = git(self.wt, "rev-parse", "HEAD")
        self.assertEqual(run("head", "--worktree", self.wt, "--verwacht", h)[0], 0)
        open(os.path.join(self.wt, "n.txt"), "w").write("x")
        git(self.wt, "add", "n.txt")
        git(self.wt, "commit", "-qm", "n")
        self.assertEqual(run("head", "--worktree", self.wt, "--verwacht", h)[0], 1)

    def test_pad_vrij(self):
        p = os.path.join(self.d, "rapport.md")
        self.assertEqual(run("pad-vrij", "--pad", p)[0], 0)
        open(p, "w").write("x")
        self.assertEqual(run("pad-vrij", "--pad", p)[0], 1)

    def rapport(self, tekst, bericht, **kw):
        p = os.path.join(self.d, "dev-report-r1.md")
        open(p, "wb").write(tekst)
        b = os.path.join(self.d, "bericht.md")
        open(b, "wb").write(bericht)
        extra = []
        for k, v in kw.items():
            extra += ["--" + k, v]
        return run("rapport", "--rapport", p, "--bericht", b, "--events", self.events, "--taak", "T1", *extra)

    KOP = (b"---\ntask_id: T1\nronde: 1\nvariant: neo\ncommit: abc123\n"
           b"skills_gebruikt:\n  - tdd\n  - x\n---\n")

    def test_rapport_gelijk(self):
        rc, o = self.rapport(self.KOP + b"# Gewijzigd\n", b"Klaar.\n\n" + self.KOP[:0] + self.KOP, soort="dev")
        self.assertEqual(rc, 1)  # eindbericht begint niet met kop: "Klaar." ervoor
        rc, o = self.rapport(self.KOP + b"# Gewijzigd\n", self.KOP + b"Klaar.\n", soort="dev", head="abc123")
        self.assertEqual((rc, o["redenen"]), (0, []))
        self.assertEqual(len(o["rapport_sha256"]), 64)
        regels = [json.loads(r) for r in open(self.events).read().splitlines()]
        self.assertEqual(regels[-1]["actie"], "rapport-hash")
        self.assertEqual(regels[-1]["sha256"], o["rapport_sha256"])

    def test_rapport_codefence_toegestaan(self):
        rc, _ = self.rapport(self.KOP, b"```yaml\n" + self.KOP + b"```\n")
        self.assertEqual(rc, 0)

    def test_rapport_byteverschil(self):
        slecht = self.KOP.replace(b"ronde: 1", b"ronde: 1 ")  # een spatie extra
        rc, o = self.rapport(self.KOP, slecht)
        self.assertEqual(rc, 1)
        self.assertIn("veld verschilt byte voor byte: ronde", o["redenen"])

    def test_rapport_lijstveld_verschilt(self):
        rc, o = self.rapport(self.KOP, self.KOP.replace(b"  - x\n", b""))
        self.assertIn("veld verschilt byte voor byte: skills_gebruikt", o["redenen"])

    def test_rapport_ontbrekend_veld_en_verkeerde_head(self):
        kort = b"---\ntask_id: T1\nronde: 1\n---\n"
        rc, o = self.rapport(kort, kort, soort="dev", head="zzz")
        self.assertEqual(rc, 1)
        self.assertIn("verplicht veld ontbreekt in rapport: commit", o["redenen"])
        rc, o = self.rapport(self.KOP, self.KOP, head="zzz")
        self.assertTrue(any("vaste head" in r for r in o["redenen"]))

    def test_review_bereik_en_alternatief_veld(self):
        kop = (b"---\nfeature: f\ntype: code\nbereik: aaa..bbb\nbesluit: GOEDGEKEURD\nhoogste_ernst: geen\n"
               b"ci: geslaagd\nontwerpvragen: []\nspecvragen: []\nniet_uitgevoerde_controles: []\n---\n")
        rc, o = self.rapport(kop, kop, soort="review", head="bbb")
        self.assertEqual((rc, o["redenen"]), (0, []))
        rc, o = self.rapport(kop, kop, soort="review", head="ccc")
        self.assertEqual(rc, 1)

    # ---------- V22 (A4, 1.7): de worktree staat buiten de hoofdcheckout en buiten .claude/
    def test_v22_worktree_buiten_de_hoofdcheckout_wordt_zelf_gehasht(self):
        """De eigen worktree (hier buiten `main`, zoals `<map>/asp-facturen-worktrees/<naam>`) is een eigen hash-wortel:
        `--worktree` geeft het pad, ook al ligt het niet onder de hoofdcheckout."""
        self.snap()
        for rel in ("CLAUDE.md", ".claude/settings.json", "sub/AGENTS.md", ".claude/commands/z.md", ".mcp.json"):
            volledig = os.path.join(self.wt, *rel.split("/"))
            bestond = os.path.exists(volledig)
            top = os.path.join(self.wt, rel.split("/")[0])
            top_bestond = os.path.exists(top)  # een nieuw aangemaakte map weer weghalen: een lege map is zelf een afwijking
            os.makedirs(os.path.dirname(volledig), exist_ok=True)
            oud = open(volledig).read() if bestond else None
            open(volledig, "w").write("aangepast\n")
            rc, o = self.vergelijk()
            self.assertEqual(rc, 1, (rel, o))
            if bestond:
                open(volledig, "w").write(oud)
            elif top_bestond:
                os.remove(volledig)
            else:
                shutil.rmtree(top) if os.path.isdir(top) else os.remove(top)
            self.assertEqual(self.vergelijk()[0], 0, (rel, "terug naar de basis"))

    def _wijzig_en_herstel(self, volledig, basis):
        """Schrijft `volledig`, verwacht AFWIJKING, en zet alles terug (een nieuw aangemaakte bovenste map met rmtree)."""
        bestond = os.path.exists(volledig)
        oud = open(volledig).read() if bestond else None
        top = volledig
        while not os.path.exists(os.path.dirname(top)) and os.path.dirname(top) != basis:
            top = os.path.dirname(top)
        os.makedirs(os.path.dirname(volledig), exist_ok=True)
        open(volledig, "w").write("aangepast\n")
        rc, o = self.vergelijk()
        if bestond:
            open(volledig, "w").write(oud)
        else:
            shutil.rmtree(top) if os.path.isdir(top) else os.remove(top)
        return rc, o

    def test_v22_alles_onder_claude_van_de_hoofdcheckout_telt_mee(self):
        """Er is geen uitzondering voor `.claude/worktrees/`: van een worktree van Claude Code daar tellen wel de
        instructiebronnen mee (1.8, besluit optie b), de rest van zijn tree niet."""
        os.makedirs(os.path.join(self.main, ".claude", "worktrees"))
        git(self.main, "worktree", "add", "-q", "-b", "feat/oud", os.path.join(self.main, ".claude", "worktrees", "oud"))
        open(os.path.join(self.main, ".claude", "settings.json"), "w").write("{}\n")
        open(os.path.join(self.main, ".claude", "worktrees", "oud", "CLAUDE.md"), "w").write("a\n")
        self.snap()
        for pad in (("settings.json",), ("hooks", "nieuw.py"), ("commands", "x.md"), ("worktrees", "los.txt"),
                    ("worktrees", "oud", "CLAUDE.md"), ("worktrees", "oud", ".claude", "settings.json"),
                    ("worktrees", "oud", "docs", "AGENTS.md"), ("worktrees", "oud", ".mcp.json"),
                    ("worktrees", "nieuw", ".claude", "x.md"), ("worktrees", "nieuw", "CLAUDE.md")):
            rc, o = self._wijzig_en_herstel(os.path.join(self.main, ".claude", *pad), self.main)
            self.assertEqual(rc, 1, (pad, o))
            self.assertEqual(self.vergelijk()[0], 0, (pad, "terug naar de basis"))

    def test_18_p1_claude_code_worktree_met_veel_bestanden_verdringt_niets(self):
        """Sentinel B2b P1 (ic.py): 21.000 bestanden in node_modules van een worktree onder .claude/worktrees mogen de
        hash van hookscript, regels, eigen .claude, ~/.claude/settings.json en git hooks niet uitschakelen."""
        groot = os.path.join(self.main, ".claude", "worktrees", "agent-x", "node_modules")
        for i in range(210):
            os.makedirs(os.path.join(groot, f"p{i}"))
            for j in range(100):
                open(os.path.join(groot, f"p{i}", f"f{j}.js"), "w").write("x")
        regels = os.path.join(self.d, "f1.json")
        open(regels, "w").write("{}")
        rc, o = self.snap("--extra", regels)
        self.assertEqual((rc, o["uitslag"]), (0, "OK"), o)
        self.assertEqual(self.vergelijk()[0], 0)
        wijzigingen = [(self.hook, "evil\n"), (regels, "evil\n"), (os.path.join(self.wt, ".claude", "settings.json"), "evil"),
                       (os.path.join(self.home, ".claude", "settings.json"), "evil"),
                       (os.path.join(self.main, ".git", "hooks", "pre-push"), "#!/bin/sh\nevil\n")]
        for pad, tekst in wijzigingen:
            rc, o = self._wijzig_en_herstel(pad, self.d)
            self.assertIn(rc, (1, 2), (pad, o))
            self.assertNotEqual(o["uitslag"], "OK", (pad, o))
            if os.path.exists(os.path.join(self.wt, ".claude")) and not os.listdir(os.path.join(self.wt, ".claude")):
                os.rmdir(os.path.join(self.wt, ".claude"))
        # code in de worktree van Claude Code telt niet mee (gedocumenteerd, besluit optie b); zijn instructiebron wel
        open(os.path.join(groot, "p0", "f0.js"), "w").write("anders")
        self.assertEqual(self.vergelijk()[0], 0)

    def test_18_p1_grens_bereikt_is_fout_bij_snapshot_en_vergelijk(self):
        """Fail-closed: bij een bereikte grens geen OK. Eerst snapshot-tijd, dan vergelijk-tijd."""
        groot = os.path.join(self.main, ".claude", "veel")
        os.makedirs(groot)
        for i in range(20100):
            open(os.path.join(groot, f"f{i}"), "w").write("x")
        rc, o = self.snap(uit=self.ref + ".grens")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertFalse(os.path.exists(self.ref + ".grens"), "geen referentie van een onvolledige hash")
        shutil.rmtree(groot)
        self.assertEqual(self.snap()[0], 0)
        os.makedirs(groot)
        for i in range(20100):
            open(os.path.join(groot, f"f{i}"), "w").write("x")
        rc, o = self.vergelijk()
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        shutil.rmtree(groot)
        self.assertEqual(self.vergelijk()[0], 0)

    def test_18_p1_diepte_grens_is_fout(self):
        """Een te diepe tree in de worktree (scan-grens) geeft FOUT, geen stil OK."""
        diep = os.path.join(self.wt, *[f"d{i}" for i in range(20)])
        os.makedirs(diep)
        rc, o = self.snap(uit=self.ref + ".diep")
        self.assertEqual((rc, o["uitslag"]), (2, "FOUT"), o)
        self.assertTrue(any("scan-limiet-diepte-bereikt" in r for r in o["redenen"]), o)

    def test_18_p2_hoofdcheckout_is_verplicht(self):
        """Sentinel B2b P2 (ic2.py): zonder --hoofdcheckout viel de hoofdcheckout stil buiten de hash."""
        rc, o = run("snapshot", "--worktree", self.wt, "--home", self.home, "--uit", self.ref)
        self.assertEqual(rc, 2)
        self.assertFalse(os.path.exists(self.ref))

    def test_geen_kop(self):
        rc, o = self.rapport(b"geen kop\n", b"geen kop\n")
        self.assertEqual(rc, 1)
        self.assertEqual(len(o["redenen"]), 2)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
