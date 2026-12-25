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
            self.assertEqual(set(f), {"id", "soort", "bestand", "detail"})
            self.assertTrue(f["detail"])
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

    def test_lang_detail_meldt_wat_ontbreekt(self):
        self.schrijf("CONSTRAINTS.md", "een regel met tekst\n" * 500)
        self.assertIn("regels niet getoond", self.feiten()["check_gewijzigd", "CONSTRAINTS.md"])


class Pakketten(Basis):
    def test_nieuw_na_red(self):
        self.schrijf("package.json", json.dumps({**PKG, "devDependencies": {"zod": "4.1.0"}}, indent=2))
        self.schrijf("src/Api/Api.csproj", CSPROJ.replace("  </ItemGroup>", '    <!-- <PackageReference Include="Nee" /> -->\n    <PackageReference Include="Polly"><Version>8.1.0</Version></PackageReference>\n  </ItemGroup>'))
        self.assertEqual(self.feiten(), {("nieuw_pakket", "package.json"): "zod (devDependencies): 4.1.0", ("nieuw_pakket", "src/Api/Api.csproj"): "polly: 8.1.0"})

    def test_nieuw_voor_red(self):
        self.schrijf("package.json", json.dumps({**PKG, "dependencies": {"next": "16.0.0", "zod": "4.1.0"}}, indent=2))
        self.schrijf("Directory.Packages.props", '<Project><ItemGroup><PackageVersion Include="Polly" Version="8.1.0" /></ItemGroup></Project>\n')
        red = self.commit()
        f = self.feiten(red=red)
        self.assertEqual(set(f), {("nieuw_pakket", "package.json"), ("nieuw_pakket", "Directory.Packages.props")})
        self.assertIn("8.1.0", f["nieuw_pakket", "Directory.Packages.props"])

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
