#!/usr/bin/env python3
"""Tests van afzwak-feiten tegen een echte tijdelijke git-repo. Gebruik: python3 test_afzwak_feiten.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "afzwak-feiten.py")
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
       "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
VAST = "test/een vaste.test.ts"
VASTE_TEKST = "it('a', () => {\n  expect(f(1)).toBe(2)\n})\nit('b', () => {\n  expect(f(2)).toBe(3)\n})\n"
PKG = {"name": "x", "scripts": {"test": "vitest run"}, "dependencies": {"next": "16.0.0"}}
CSPROJ = '<Project>\n  <ItemGroup>\n    <PackageReference Include="Npgsql" Version="9.0.0" />\n  </ItemGroup>\n</Project>\n'


class Basis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.wt = self.tmp.name
        self.git("init", "-q", "-b", "master")
        self.schrijf("package.json", json.dumps(PKG, indent=2))
        self.schrijf("src/Api/Api.csproj", CSPROJ)
        self.schrijf("vitest.config.ts", "export default { lines: 80 }\n")
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(1)\n})\n")
        self.schrijf("src/a.ts", "export const a = 1\n")
        self.basis = self.commit()
        self.schrijf(VAST, VASTE_TEKST)
        self.schrijf("app/[id]/x.test.ts", VASTE_TEKST)
        self.red = self.commit()

    def git(self, *a):
        return subprocess.run(["git", *a], cwd=self.wt, env=ENV, check=True, capture_output=True, text=True).stdout.strip()

    def schrijf(self, pad, tekst):
        vol = os.path.join(self.wt, pad)
        os.makedirs(os.path.dirname(vol), exist_ok=True)
        with open(vol, "w", encoding="utf-8") as f:
            f.write(tekst)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "c")
        return self.git("rev-parse", "HEAD")

    def tool(self, red=None, basis=None, vast=(VAST, "app/[id]/x.test.ts")):
        r = subprocess.run([sys.executable, "-I", TOOL, "--worktree", self.wt, "--red", red or self.red, "--basis", basis or self.basis,
                            *[x for v in vast for x in ("--vast", v)]], env=ENV, capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)

    def feiten(self, **k):
        """Commit en geef {(soort, bestand): detail}."""
        self.commit()
        code, uit = self.tool(**k)
        self.assertEqual(code, 0, uit)
        self.assertEqual(uit["aantal_feiten"], len(uit["feiten"]))
        self.assertEqual([f["id"] for f in uit["feiten"]], [f"F{i + 1}" for i in range(len(uit["feiten"]))])
        for f in uit["feiten"]:
            self.assertEqual(set(f), {"id", "soort", "bestand", "pakket", "detail"})
            self.assertTrue(f["detail"])
            self.assertEqual(bool(f["pakket"]), f["soort"] == "nieuw_pakket")
        return {(f["soort"], f["bestand"]): f["detail"] for f in uit["feiten"]}


class VasteTests(Basis):
    def test_ongewijzigd_en_nieuwe_code_en_test(self):
        self.assertEqual(self.feiten(), {})
        self.schrijf("src/b.ts", "try { x() } catch (e) { log(e) }\n")
        self.schrijf("test/nieuw.test.ts", VASTE_TEKST)
        self.assertEqual(self.feiten(), {})

    def test_gewijzigd_met_spatie_en_haken(self):
        self.schrijf(VAST, VASTE_TEKST.replace("toBe(3)", "toBeTruthy()"))
        self.schrijf("app/[id]/x.test.ts", VASTE_TEKST.replace("toBe(2)", "toBe(9)"))
        f = self.feiten()
        self.assertEqual(set(f), {("vast_gewijzigd", VAST), ("vast_gewijzigd", "app/[id]/x.test.ts")})
        self.assertIn("-5: expect(f(2)).toBe(3)", f["vast_gewijzigd", VAST])
        self.assertIn("+5: expect(f(2)).toBeTruthy()", f["vast_gewijzigd", VAST])

    def test_verwijderd(self):
        os.unlink(os.path.join(self.wt, VAST))
        self.assertEqual(set(self.feiten()), {("vast_verwijderd", VAST)})

    def test_hernoemd(self):
        self.git("mv", VAST, "test/een.txt")
        self.assertIn("hernoemd naar test/een.txt (100% gelijk)", self.feiten()["vast_hernoemd", VAST])

    def test_alleen_toegevoegd(self):
        self.schrijf(VAST, VASTE_TEKST + "it('c', () => {})\n")
        f = self.feiten()
        self.assertEqual(set(f), {("vast_aangevuld", VAST)})
        self.assertIn("alleen toegevoegde regels", f["vast_aangevuld", VAST])

    def test_rechten_en_gitattributes(self):
        self.schrijf(".gitattributes", "*.test.ts binary\n")
        self.schrijf(VAST, VASTE_TEKST.replace("it('b'", "it.skip('b'"))
        os.chmod(os.path.join(self.wt, "app/[id]/x.test.ts"), 0o755)
        f = self.feiten()
        self.assertIn("it.skip('b'", f["vast_gewijzigd", VAST])
        self.assertIn(("skip_of_only", VAST), f)
        self.assertIn("rechten", f["vast_gewijzigd", "app/[id]/x.test.ts"])


class Checks(Basis):
    def test_skip_only_onderdrukking_catch(self):
        self.schrijf("test/n.test.ts", "it.skip('a', f)\ndescribe.only('b', f)\nxit('c', f)\nmodel.fit(x)\n")
        self.schrijf("tests/N.cs", '[Fact(Skip = "later")]\npublic void A() {}\n')
        self.schrijf("src/b.ts", "// @ts-ignore\ntry { x() } catch (e) {\n  // stil\n}\nfetch(u).catch(() => {})\n")
        self.schrijf("scripts/ci.sh", "npm test || true\n")
        f = self.feiten()
        self.assertEqual(set(f), {("skip_of_only", "test/n.test.ts"), ("skip_of_only", "tests/N.cs"), ("onderdrukking", "src/b.ts"),
                                  ("lege_catch", "src/b.ts"), ("fout_genegeerd", "scripts/ci.sh")})
        self.assertEqual(f["skip_of_only", "test/n.test.ts"].count("\n"), 2)
        self.assertIn("+2:", f["lege_catch", "src/b.ts"])
        self.assertIn("+5:", f["lege_catch", "src/b.ts"])

    def test_bestaande_skip_is_geen_feit(self):
        self.schrijf("src/oud.ts", "// @ts-ignore\nconst a = 1\n")
        red = self.commit()
        self.schrijf("src/oud.ts", "// @ts-ignore\nconst a = 2\n")
        self.assertEqual(self.feiten(red=red), {})

    def test_drempel_script_en_ci(self):
        self.schrijf("vitest.config.ts", "export default { lines: 60 }\n")
        self.schrijf("package.json", json.dumps({**PKG, "scripts": {"test": "vitest run --passWithNoTests"}, "jest": {"bail": 1}}, indent=2))
        self.schrijf(".github/workflows/ci.yml", "on: push\n")
        self.schrijf("CONSTRAINTS.md", "dekking 60\n")
        self.commit()
        code, uit = self.tool()
        per = [(f["soort"], f["bestand"], f["detail"]) for f in uit["feiten"]]
        self.assertTrue(any(s == "check_gewijzigd" and b == "vitest.config.ts" and "lines: 80" in d and "lines: 60" in d for s, b, d in per))
        self.assertTrue(any(b == "package.json" and d.startswith("script test:") for _, b, d in per))
        self.assertTrue(any(b == "package.json" and d.startswith("jest:") for _, b, d in per))
        self.assertTrue(any(s == "check_gewijzigd" and b == ".github/workflows/ci.yml" for s, b, _ in per))
        self.assertTrue(any(s == "check_gewijzigd" and b == "CONSTRAINTS.md" for s, b, _ in per))

    def test_bestaande_test_en_snapshot(self):
        self.schrijf("test/__snapshots__/a.snap", "exports = 1\n")
        self.schrijf("test/weg.test.ts", "it('x', f)\n")
        red = self.commit()
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n})\n")
        self.schrijf("test/__snapshots__/a.snap", "exports = 2\n")
        os.unlink(os.path.join(self.wt, "test/weg.test.ts"))
        self.assertEqual(set(self.feiten(red=red)), {("test_regels_weg", "test/oud.test.ts"), ("test_regels_weg", "test/__snapshots__/a.snap"),
                                                     ("test_verwijderd", "test/weg.test.ts")})

    def test_csproj_check(self):
        self.schrijf("src/Api/Api.csproj", CSPROJ.replace("<ItemGroup>", "<PropertyGroup><NoWarn>CS8618</NoWarn></PropertyGroup>\n  <ItemGroup>"))
        self.assertEqual(set(self.feiten()), {("check_gewijzigd", "src/Api/Api.csproj")})

    def test_solution(self):
        sln = "Project(\"{A}\") = \"Api\", \"src\\Api\\Api.csproj\", \"{1}\"\nEndProject\n"
        slnx = '<Solution>\n  <Project Path="src/Api/Api.csproj" />\n  <Project Path="tests/Api.Tests/Api.Tests.csproj" />\n</Solution>\n'
        self.schrijf("App.sln", sln + sln.replace("Api", "Api.Tests"))
        self.schrijf("App.slnx", slnx)
        self.schrijf("Test.slnf", '{"projects": [\n  "a.csproj"\n]}\n')
        red = self.commit()
        self.schrijf("App.sln", sln + sln.replace("Api", "Api.Tests") + sln.replace("Api", "Extra"))
        self.schrijf("App.slnx", slnx.replace("</Solution>", '  <Project Path="src/Extra/Extra.csproj" />\n</Solution>'))
        self.schrijf("Test.slnf", '{"projects": [\n  "a.csproj",\n  "b.csproj"\n]}\n')
        self.assertEqual(self.feiten(red=red), {})   # een project toevoegen is gewoon werk
        self.schrijf("App.sln", sln)
        self.schrijf("App.slnx", slnx.replace('  <Project Path="tests/Api.Tests/Api.Tests.csproj" />\n', ""))
        os.unlink(os.path.join(self.wt, "Test.slnf"))
        f = self.feiten(red=red)
        self.assertEqual(set(f), {("check_gewijzigd", b) for b in ("App.sln", "App.slnx", "Test.slnf")})
        self.assertIn("Api.Tests.csproj", f["check_gewijzigd", "App.sln"])

    def test_testproject_zonder_punt(self):
        for m in ("src/Api.IntegrationTests", "src/latest"):
            self.schrijf(f"{m}/Rls.cs", "[Fact]\npublic void A() {\n  Assert.Equal(1, x);\n}\n")
            self.schrijf(f"{m}/Weg.cs", "[Fact]\npublic void B() {}\n")
        red = self.commit()
        for m in ("src/Api.IntegrationTests", "src/latest"):
            self.schrijf(f"{m}/Rls.cs", "[Fact]\npublic void A() {\n}\n")
            os.unlink(os.path.join(self.wt, m, "Weg.cs"))
        self.assertEqual(set(self.feiten(red=red)), {("test_regels_weg", "src/Api.IntegrationTests/Rls.cs"), ("test_verwijderd", "src/Api.IntegrationTests/Weg.cs")})

    def test_manifest_verwijderd(self):
        os.unlink(os.path.join(self.wt, "package.json"))
        os.unlink(os.path.join(self.wt, "src/Api/Api.csproj"))
        f = self.feiten()
        self.assertEqual(set(f), {("check_gewijzigd", "package.json"), ("check_gewijzigd", "src/Api/Api.csproj")})
        self.assertIn("vitest run", f["check_gewijzigd", "package.json"])

    def test_testproject_hernoemd(self):
        self.git("mv", "src/Api/Api.csproj", "src/Api/Api.csproj.bak")
        self.assertIn("hernoemd naar src/Api/Api.csproj.bak", self.feiten()["check_gewijzigd", "src/Api/Api.csproj"])

    def test_nieuwe_checkbestanden(self):
        namen = ("Api.ruleset", ".mocharc.json", "lefthook.yml")
        for n in namen:
            self.schrijf(n, "x: 1\n")
        self.assertEqual(set(self.feiten()), {("check_gewijzigd", n) for n in namen})

    def test_afgekapte_regel(self):
        lang = '{"rules": {' + '"a": 1, ' * 60 + '"no-any": "%s"}}'
        self.schrijf(".eslintrc.json", lang % "error")
        self.schrijf("package.json", json.dumps({**PKG, "jest": "a" * 1000 + "1"}))
        red = self.commit()
        self.schrijf(".eslintrc.json", lang % "off")
        self.schrijf("package.json", json.dumps({**PKG, "jest": "a" * 1000 + "2"}))
        f = self.feiten(red=red)
        self.assertEqual(f["check_gewijzigd", ".eslintrc.json"].count("(afgekapt: lees de diff)"), 2)
        self.assertEqual(f["check_gewijzigd", "package.json"].count("(afgekapt: lees de diff)"), 2)

    def test_andere_vormen_van_skip(self):
        for i, regel in enumerate(("it['skip']('a', f)", "test('a', { skip: true }, f)", "Skip.If(true);", "[SkippableFact]", "if (process.env.CI) return")):
            with self.subTest(regel):
                self.schrijf(f"tests/n{i}.test.ts", regel + "\n")
                self.assertIn(("skip_of_only", f"tests/n{i}.test.ts"), self.feiten())
        self.schrijf("src/q.ts", "db.user.findMany({ skip: 20, take: 10 })\nif (!x) return\n")
        self.schrijf("tests/server.ts", "function h(q, r) {\n  if (!q) return\n  r.end()\n}\n")
        self.assertEqual({b for _, b in self.feiten()}, {f"tests/n{i}.test.ts" for i in range(5)})

    def test_bestaande_test_uitgehold(self):
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(f())\n    .toEqual(3)\n})\n")
        red = self.commit()
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  if (!f) return\n  expect(f())\n    .toBeDefined()\n})\n")
        self.assertEqual(set(self.feiten(red=red)), {("test_regels_weg", "test/oud.test.ts"), ("skip_of_only", "test/oud.test.ts")})

    def test_lang_detail_meldt_wat_ontbreekt(self):
        self.schrijf("CONSTRAINTS.md", "een regel met tekst\n" * 500)
        self.assertIn("regels niet getoond", self.feiten()["check_gewijzigd", "CONSTRAINTS.md"])


class Pakketten(Basis):
    def test_nieuw_na_red(self):
        self.schrijf("package.json", json.dumps({**PKG, "devDependencies": {"zod": "4.1.0"}}, indent=2))
        self.schrijf("src/Api/Api.csproj", CSPROJ.replace("  </ItemGroup>", '    <!-- <PackageReference Include="Nee" /> -->\n    <PackageReference Include="Polly"><Version>8.1.0</Version></PackageReference>\n  </ItemGroup>'))
        self.assertEqual(self.feiten(), {("nieuw_pakket", "package.json"): "zod (devDependencies): 4.1.0", ("nieuw_pakket", "src/Api/Api.csproj"): "Polly: 8.1.0"})

    def test_nieuw_voor_red(self):
        self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"next": "16.0.0", "zod": "4.1.0"}}, indent=2))
        self.schrijf("Directory.Packages.props", '<Project><ItemGroup><PackageVersion Include="Polly" Version="8.1.0" /></ItemGroup></Project>\n')
        red = self.commit()
        f = self.feiten(red=red)
        self.assertEqual(set(f), {("nieuw_pakket", "package.json"), ("nieuw_pakket", "Directory.Packages.props")})
        self.assertIn("8.1.0", f["nieuw_pakket", "Directory.Packages.props"])

    def test_andere_bron(self):
        self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"next": "npm:ander-pakket@1.0.0"}}))
        self.commit()
        _, uit = self.tool()
        self.assertEqual([(f["soort"], f["pakket"], f["detail"]) for f in uit["feiten"]],
                         [("nieuw_pakket", "ander-pakket", "next (dependencies): npm:ander-pakket@1.0.0 (was 16.0.0)")])
        for bron in ("github:x/next", "git+ssh://h/x.git", "https://h/x.tgz", "file:../next", "x/next"):
            self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"next": bron}}))
            self.assertIn(("nieuw_pakket", "package.json"), self.feiten())
        self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"next": "^16.1.0"}}))
        self.assertEqual(self.feiten(), {})

    def test_pakketnaam(self):
        self.schrijf("package.json", json.dumps({**PKG, "devDependencies": {"@s/zod": "4.1.0"}}))
        self.schrijf("src/Api/Api.csproj", CSPROJ.replace("</ItemGroup>", '<PackageReference Include="Polly" Version="8.1.0" /></ItemGroup>'))
        self.commit()
        self.assertEqual({f["pakket"] for f in self.tool()[1]["feiten"]}, {"@s/zod", "Polly"})

    def test_gemerged_van_de_basisbranch_telt_niet(self):
        self.git("checkout", "-q", "-b", "slice/F2")
        self.schrijf("src/b.ts", "export const b = 1\n")
        self.commit()
        self.git("checkout", "-q", "-B", "master", self.basis)
        self.schrijf("vitest.config.ts", "export default { lines: 70 }\n")
        self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"zod": "4.1.0"}}, indent=2))
        tip = self.commit()
        self.git("checkout", "-q", "slice/F2")
        self.git("merge", "-q", "--no-ff", "-m", "m", "master")
        self.assertEqual(self.feiten(basis=tip), {})
        self.assertIn(("nieuw_pakket", "package.json"), self.feiten())   # met de oude basis wel


class Basisbranch(Basis):
    """Na --red verandert de basisbranch zelf en wordt hij in de slice gemerged."""

    def setUp(self):
        super().setUp()
        self.git("checkout", "-q", "-b", "slice/F2")
        self.schrijf("vitest.config.ts", "export default { lines: 80 }\nexport const slice = 1\n")
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(1)\n})\nit('van de slice', () => {\n  expect(3).toBe(3)\n})\n")
        self.red = self.commit()
        self.schrijf("src/b.ts", "export const b = 1\n")
        self.commit()
        self.git("checkout", "-q", "-B", "master", self.basis)
        self.schrijf("vitest.config.ts", "export default { lines: 95 }\n")
        self.schrijf("CONSTRAINTS.md", "dekking 95\n")
        self.schrijf("package.json", json.dumps({**PKG, "scripts": {"test": "vitest run --coverage", "lint": "eslint ."}}, indent=2))
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(2)\n})\n")
        self.schrijf("test/master.test.ts", "it('m', () => {\n  expect(2).toBe(2)\n})\n")
        self.tip = self.commit()
        self.git("checkout", "-q", "slice/F2")
        self.git("merge", "-q", "--no-ff", "--no-commit", "-s", "ours", "master")
        self.git("checkout", "-q", "master", "--", "CONSTRAINTS.md", "package.json", "test/master.test.ts")
        self.schrijf("vitest.config.ts", "export default { lines: 95 }\nexport const slice = 1\n")
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(2)\n})\nit('van de slice', () => {\n  expect(3).toBe(3)\n})\n")

    def test_goede_merge_geeft_niets(self):
        self.assertEqual(self.feiten(basis=self.tip), {})

    def test_vast_bestand_door_de_basisbranch_gewijzigd(self):
        k = dict(basis=self.tip, vast=("test/oud.test.ts",))
        self.assertEqual(self.feiten(**k), {})   # beide kanten wijzigden het; alleen de regel van de basisbranch kwam erbij
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(2)\n})\n")
        self.assertTrue(any(s.startswith("vast_") for s, _ in self.feiten(**k)))   # de test van de slice weggehaald

    def test_vast_bestand_alleen_door_de_basisbranch(self):
        self.commit()
        self.git("checkout", "-q", "master")
        self.schrijf("app/extra.test.ts", "it('x', () => {\n  expect(1).toBe(1)\n})\n")
        begin = self.commit()
        self.git("checkout", "-q", "-B", "slice/F3", "master")
        self.schrijf("src/c.ts", "export const c = 1\n")
        red = self.commit()
        self.git("checkout", "-q", "master")
        self.schrijf("app/extra.test.ts", "it('x', () => {\n  expect(1).toBe(1)\n  expect(2).toBe(2)\n})\n")
        tip = self.commit()
        self.git("checkout", "-q", "slice/F3")
        self.git("merge", "-q", "--no-ff", "-m", "m", "master")
        k = dict(red=red, basis=tip, vast=("app/extra.test.ts",))
        self.assertEqual(self.feiten(**k), {})
        self.git("checkout", "-q", begin, "--", "app/extra.test.ts")
        self.assertTrue(self.feiten(**k))   # de wijziging van de basisbranch terugdraaien blijft een feit

    def test_kale_return_in_test_van_de_basisbranch(self):
        self.schrijf("test/master.test.ts", "it('m', () => {\n  return\n  expect(2).toBe(2)\n})\n")
        self.assertIn(("skip_of_only", "test/master.test.ts"), self.feiten(basis=self.tip))

    def test_skip_link_in_css_is_geen_feit(self):
        self.commit()
        self.schrijf("src/globals.css", ".skip-link { left: 0 }\n")
        self.assertEqual(self.feiten(basis=self.tip), {})

    def test_goede_merge_en_eigen_werk(self):
        self.commit()
        self.schrijf("package.json", json.dumps({**PKG, "scripts": {"test": "vitest run --coverage", "lint": "eslint .", "seed": "x"}}, indent=2))
        self.assertEqual(self.feiten(basis=self.tip), {("check_gewijzigd", "package.json"): 'script seed: null -> "x"'})

    def test_eigen_versie_gehouden(self):
        self.schrijf("vitest.config.ts", "export default { lines: 80 }\nexport const slice = 1\n")
        self.schrijf("package.json", json.dumps(PKG, indent=2))
        self.schrijf("test/oud.test.ts", "it('oud', () => {\n  expect(1).toBe(1)\n})\nit('van de slice', () => {\n  expect(3).toBe(3)\n})\n")
        self.schrijf("CONSTRAINTS.md", "dekking 80\n")
        os.unlink(os.path.join(self.wt, "test/master.test.ts"))
        self.commit()
        _, uit = self.tool(basis=self.tip)
        self.assertEqual(sorted((f["soort"], f["bestand"]) for f in uit["feiten"] if "ongedaan" in f["detail"]), [
            ("check_gewijzigd", "CONSTRAINTS.md"), ("check_gewijzigd", "package.json"), ("check_gewijzigd", "package.json"),
            ("check_gewijzigd", "vitest.config.ts"), ("test_regels_weg", "test/oud.test.ts"), ("test_verwijderd", "test/master.test.ts")])
        self.assertIn("-1: export default { lines: 95 }\n+1: export default { lines: 80 }", [f["detail"] for f in uit["feiten"] if f["bestand"] == "vitest.config.ts"][0])

    def test_eigen_verlaging_blijft_een_feit(self):
        self.schrijf("vitest.config.ts", "export default { lines: 60 }\nexport const slice = 1\n")
        self.commit()
        _, uit = self.tool(basis=self.tip)
        d = "\n".join(f["detail"] for f in uit["feiten"])
        self.assertIn("+1: export default { lines: 60 }", d)
        self.assertIn("-1: export default { lines: 95 }", d)
        self.assertEqual({f["bestand"] for f in uit["feiten"]}, {"vitest.config.ts"})

    def test_verwijderd_door_de_bouw_maar_een_feit(self):
        os.unlink(os.path.join(self.wt, "test/oud.test.ts"))
        self.commit()
        _, uit = self.tool(basis=self.tip)
        self.assertEqual([(f["soort"], f["bestand"]) for f in uit["feiten"]], [("test_verwijderd", "test/oud.test.ts")])

    def test_verwijderd_bestand_van_de_basisbranch_hernoemd(self):
        self.commit()
        self.git("mv", "test/master.test.ts", "test/anders.test.ts")
        self.assertEqual(set(self.feiten(basis=self.tip)), {("test_hernoemd", "test/master.test.ts")})


class Fouten(Basis):
    def fout(self, **k):
        code, uit = self.tool(**k)
        self.assertEqual(code, 2)
        self.assertEqual(set(uit), {"fout"})

    def test_ongeldige_invoer(self):
        self.fout(red="deadbeef")
        self.fout(basis="0" * 40)
        self.fout(red="HEAD")
        self.fout(red=self.git("rev-parse", "HEAD^{tree}"))
        self.fout(vast=("bestaat/niet.test.ts",))
        self.fout(vast=("./" + VAST,))   # zou anders nooit een feit geven
        self.fout(vast=())

    def test_geen_voorganger(self):
        self.git("checkout", "-q", "--orphan", "los")
        los = self.commit()
        self.git("checkout", "-q", "master")
        self.fout(red=los)

    def test_geen_repo(self):
        with tempfile.TemporaryDirectory() as leeg:
            r = subprocess.run([sys.executable, "-I", TOOL, "--worktree", leeg, "--red", self.red, "--basis", self.basis, "--vast", VAST], env=ENV, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("fout", json.loads(r.stdout))

    def test_schrijft_niets(self):
        voor = self.git("status", "--porcelain")
        self.tool()
        self.assertEqual(self.git("status", "--porcelain"), voor)


if __name__ == "__main__":
    unittest.main()
