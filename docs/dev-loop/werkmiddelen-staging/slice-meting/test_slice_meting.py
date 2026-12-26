"""Tests voor slice-meting met nagemaakte runmappen.
Draaien: python3 -I test_slice_meting.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("slice-meting.py")
BASIS = datetime(2026, 12, 20, 10, 0, tzinfo=timezone.utc)


def ts(minuut):
    return (BASIS + timedelta(minutes=minuut)).isoformat().replace("+00:00", "Z")


class Meting(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.sessie = Path(tmp.name)

    def run_map(self, naam, agents, args=None):
        """agents: (id, label, start, eind, opties); start None = geen assistant-bericht."""
        d = self.sessie / "subagents" / "workflows" / naam
        d.mkdir(parents=True)
        journaal = [{"type": "launched"}]
        for aid, label, start, eind, *rest in agents:
            o = rest[0] if rest else {}
            journaal.append({"type": "started", "agentId": aid, "label": label})
            if not o.get("afgebroken"):
                journaal.append({"type": "result", "agentId": aid, "result": {}})
            rijen = [{"type": "attachment", "timestamp": ts(-600)},
                     {"type": "user", "timestamp": ts(-600), "message": {"content": o.get("opdracht", "doe iets")}}]
            if start is not None:
                rijen.append({"type": "assistant", "timestamp": ts(start), "message": {"content": [
                    {"type": "tool_use", "name": "Bash", "input": {"command": c}} for c in o.get("bash", [])]}})
                rijen.append({"type": "user", "timestamp": o.get("eindtijd", ts(eind)), "message": {"content": []}})
            (d / f"agent-{aid}.jsonl").write_text("\n".join(map(json.dumps, rijen)) + '\n{"type":"assi')
        (d / "journal.jsonl").write_text("\n".join(map(json.dumps, journaal)))
        if args is not None:
            (self.sessie / "workflows").mkdir(exist_ok=True)
            (self.sessie / "workflows" / f"{naam}.json").write_text(json.dumps({"args": args}))
        return d

    def meet(self, *mappen, code=0):
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), *map(str, mappen)], capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stderr)
        return r.stdout.splitlines()

    def test_oude_regels_vooraan_tellen_niet(self):
        uit = self.meet(self.run_map("wf_1", [("a", "preflight", 0, 2)], {"slice": "F1"}))
        self.assertEqual(uit, ["F1: 1 run(s), 1 agents (0 afgebroken) | in runs 2,0 min | tussen runs 0 s | "
                               "0 testaanroepen | preflight 2,0 min"])

    def test_hervatte_run_met_afgebroken_agent(self):
        d = self.run_map("wf_1", [("a", "gates", 0, 2), ("b", "ci", 2, 3, {"afgebroken": True}),
                                  ("c", "ci", 33, 37)], {"slice": "F1"})
        uit = self.meet(d, d)[0]
        self.assertIn("1 run(s), 3 agents (1 afgebroken) | in runs 7,0 min | tussen runs 30,0 min (langste", uit)
        self.assertTrue(uit.endswith("gates 2,0 min, ci 5,0 min"), uit)

    def test_cache_agent_in_tweede_runmap_telt_eenmaal(self):
        uit = self.meet(self.run_map("wf_1", [("a", "gates", 0, 2)], {"slice": "F1"}),
                        self.run_map("wf_2", [("a", "gates", 0, 2), ("b", "ci", 2, 5)], {"slice": "F1"}))[0]
        self.assertIn("2 run(s), 2 agents", uit)
        self.assertIn("gates 2,0 min, ci 3,0 min", uit)

    def test_gelijktijdige_agents_van_eerste_start_tot_laatste_einde(self):
        uit = self.meet(self.run_map("wf_1", [("a", "ac-Groep 1", 0, 4), ("b", "ac-Groep 2", 1, 6)], {"slice": "F1"}))
        self.assertIn("in runs 6,0 min", uit[0])
        self.assertTrue(uit[0].endswith("| ac 6,0 min"), uit)

    def test_twee_runs_met_tussentijd_en_args_als_tekst(self):
        uit = self.meet(self.run_map("wf_1", [("a", "neo-WP-1", 0, 10)], {"slice": "F1"}),
                        self.run_map("wf_2", [("b", "neo-diep-WP-2", 100, 120), ("c", "neo-fix-ci", 120, 121)],
                                     '{"slice":"F1"}'))
        self.assertEqual(len(uit), 1)
        self.assertIn("2 run(s), 3 agents (0 afgebroken) | in runs 31,0 min | tussen runs 1,5 u (langste 1,5 u:", uit[0])
        self.assertTrue(uit[0].endswith("bouw 30,0 min, fix-ci 1,0 min"), uit)

    def test_args_dubbel_verpakt(self):
        uit = self.meet(self.run_map("wf_1", [("a", "preflight", 0, 1)], json.dumps('{"slice":"F1"}')))
        self.assertTrue(uit[0].startswith("F1: "), uit)

    def test_onbekende_tijd_is_nooit_nul(self):
        d = self.run_map("wf_1", [("a", "ci", None, None, {"afgebroken": True}), ("b", "gates", 0, 0),
                                  ("c", "guard", 0, 1, {"eindtijd": "kapot"})], {"slice": "F1"})
        uit = self.meet(d)[0]
        self.assertIn("in runs onbekend | tussen runs onbekend", uit)
        self.assertTrue(uit.endswith("ci onbekend, gates onbekend, guard onbekend"), uit)
        uit = self.meet(self.run_map("wf_2", [("d", "ci", 0, 3), ("e", "ci", None, None)], {"slice": "F1"}))[0]
        self.assertIn("in runs 3,0 min + 1 agent(s) onbekend", uit)
        self.assertTrue(uit.endswith("ci 3,0 min + 1 onbekend"), uit)

    def test_slice_uit_opdracht_anders_onbekend(self):
        opdracht = {"opdracht": "Specificatie: docs/slices/F2b.md. Eerder: docs/slices/F2.md"}
        uit = self.meet(self.run_map("wf_1", [("a", "preflight", 0, 1, opdracht)]),
                        self.run_map("wf_2", [("b", "preflight", 0, 1)], "geen json"))
        self.assertEqual([r.split(":")[0] for r in uit], ["F2b", "onbekend"])

    def test_testaanroepen(self):
        wel = ["cd x && dotnet test api", "npm --prefix app run test:unit", "timeout 590 npx vitest run",
               "python3 -I ~/.config/devloop/bin/gate-runner.py --key A-1", "CI=1 npx playwright test",
               "t(){ dotnet test api; }; t", "env -u GH_TOKEN dotnet test api"]
        niet = ["grep -n 'dotnet test' README.md", "grep -E 'eslint|vitest' x", "git diff -- api/tests", "npx playwright install", "dotnet build"]
        uit = self.meet(self.run_map("wf_1", [("a", "gates", 0, 1, {"bash": wel + niet})], {"slice": "F1"}))[0]
        self.assertIn(f"| {len(wel)} testaanroepen |", uit)

    def test_map_zonder_journal_is_invoerfout(self):
        self.assertEqual(self.meet(self.sessie, code=2), [])


if __name__ == "__main__":
    unittest.main()
