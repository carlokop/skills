"""Tests voor limiet-poort (SPEC.md par. 10, T-01..T-65). Het script draait als proces via een wrapper die
devloop_map() (en waar nodig nu() en interne functies) vervangt; de tests schrijven nooit in de echte ~/.config of /proc.
Draaien: python3 -I test_limiet_poort.py"""
import fcntl
import hashlib
import importlib.util
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from datetime import datetime

HIER = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HIER, "limiet-poort.py")
NU = 1797480000.0
WRAPPER = (
    "import importlib.util, sys\n"
    "s = importlib.util.spec_from_file_location('lp', sys.argv[1]); m = importlib.util.module_from_spec(s)\n"
    "s.loader.exec_module(m)\n"
    "d = sys.argv[2]; m.devloop_map = lambda: d\n"
    "if sys.argv[3]: t = float(sys.argv[3]); m.nu = lambda: t\n"
    "if sys.argv[4]: exec(sys.argv[4], {'m': m, 'os': __import__('os')})\n"
    "sys.argv = ['limiet-poort'] + sys.argv[5:]; m.main()\n")
_LP = []


def lp():
    if not _LP:
        s = importlib.util.spec_from_file_location("lp", SCRIPT)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        _LP.append(m)
    return _LP[0]


def schrijf(pad, inhoud):
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w", encoding="utf-8") as f:
        f.write(inhoud if isinstance(inhoud, str) else json.dumps(inhoud))


def lees(pad):
    with open(pad, encoding="utf-8") as f:
        return json.load(f)


def tekst(pad):
    with open(pad, encoding="utf-8") as f:
        return f.read()


def boom(pad):
    uit = {}
    for w, _, fs in os.walk(pad):
        for f in fs:
            p = os.path.join(w, f)
            with open(p, "rb") as h:
                uit[os.path.relpath(p, pad)] = (hashlib.sha256(h.read()).hexdigest(), os.lstat(p).st_mtime_ns)
    return uit


def pid_start(pid):
    with open(f"/proc/{pid}/stat") as f:
        return int(f.read().rsplit(")", 1)[1].split()[19])


def hook_json(tool="Agent", tuid="toolu_1", desc="AB-12 bouw stap 1", typ="neo:neo", bg=None, event="PreToolUse"):
    if tool == "SendMessage":
        ti = {lp().BERICHT_VELDEN[0]: desc, "to": "x"}
    elif tool == "Workflow":
        ti = {"description": desc, "script": "x"}
    elif tool == "Bash":
        ti = {"command": "ls"}
    else:
        ti = {"description": desc, "prompt": "doe het", "subagent_type": typ}
        if bg is not None:
            ti["run_in_background"] = bg
    d = {"session_id": "s", "transcript_path": "/x", "cwd": "/x", "permission_mode": "default",
         "hook_event_name": event, "tool_name": tool, "tool_input": ti}
    if tuid is not None:
        d["tool_use_id"] = tuid
    return json.dumps(d)


class Basis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="lp-test-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.pw = os.path.join(self.tmp, "pw")
        self.cfg = os.path.join(self.pw, ".config", "devloop")
        self.proj = os.path.join(self.tmp, "proj")
        os.makedirs(self.cfg)
        os.makedirs(os.path.join(self.pw, ".claude"))
        os.makedirs(os.path.join(self.proj, ".devloop"))
        self.pdir = os.path.join(self.proj, ".devloop", "limiet-poort")
        self.agents = os.path.join(self.pdir, "agents")
        self.res = os.path.join(self.pdir, "reserveringen")
        self.limiet = os.path.join(self.cfg, "limiet.json")
        self.env = {"PATH": os.environ.get("PATH", ""), "CLAUDE_PROJECT_DIR": self.proj,
                    "CLAUDE_PID": str(os.getpid()), "TZ": "Europe/Amsterdam"}
        self.kinderen = []
        self.addCleanup(self.ruim_kinderen)

    def ruim_kinderen(self):
        for k in self.kinderen:
            if k.poll() is None:
                k.kill()
            k.wait()

    def slaper(self):
        k = subprocess.Popen(["sleep", "60"])
        self.kinderen.append(k)
        return k.pid

    def dode_pid(self):
        k = subprocess.Popen(["true"])
        k.wait()
        return k.pid

    def argv(self, args, nu, extra):
        return [sys.executable, "-I", "-c", WRAPPER, SCRIPT, self.cfg, "" if nu is None else repr(nu), extra, *args]

    def omgeving(self, env):
        e = dict(self.env)
        e.update(env or {})
        return {k: v for k, v in e.items() if v is not None}

    def run_lp(self, *args, stdin="", nu=NU, extra="", env=None, cwd=None, timeout=60):
        inp = stdin if isinstance(stdin, bytes) else stdin.encode()
        p = subprocess.run(self.argv(args, nu, extra), input=inp, cwd=cwd or self.proj, env=self.omgeving(env),
                           capture_output=True, timeout=timeout)
        return p.returncode, p.stdout.decode(), p.stderr.decode()

    def popen(self, *args, stdin="", nu=NU):
        p = subprocess.Popen(self.argv(args, nu, ""), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, cwd=self.proj, env=self.omgeving(None))
        p.stdin.write(stdin.encode())
        p.stdin.close()
        return p

    def js(self, *args, **kw):
        c, o, e = self.run_lp(*args, **kw)
        self.assertEqual(e, "", e)
        return c, json.loads(o)

    def sessie(self):
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitkomst"]), (0, "genomen"), r)

    def stand(self, **kw):
        c, r = self.js("stand", **kw)
        self.assertEqual(c, 0, r)
        return r

    def zet_limiet(self, five="std", week=None, ouderdom=0.0, nu=NU):
        if five == "std":
            five = (10, 7200)

        def venster(v):
            return None if v is None else {"used_percentage": v[0], "resets_at": nu + v[1]}
        schrijf(self.limiet, {"versie": 1, "waarneemtijd": nu - ouderdom, "five_hour": venster(five),
                              "seven_day": venster(week)})

    def hook(self, **kw):
        nu = kw.pop("nu", NU)
        return self.run_lp("hook", stdin=hook_json(**kw), nu=nu)

    def toegestaan(self, **kw):
        c, o, e = self.hook(**kw)
        self.assertEqual((c, o, e), (0, "", ""), (c, o, e))

    def geweigerd(self, begin, **kw):
        c, o, e = self.hook(**kw)
        self.assertEqual(c, 2, (o, e))
        self.assertEqual(o, "")
        self.assertTrue(e.startswith(begin), e)
        self.assertEqual(e.count("\n"), 1, e)
        return e

    def zonder_code(self, res):
        c, o, e = res
        self.assertEqual((c, o), (2, ""), (c, o, e))
        self.assertTrue(e.startswith("limiet-poort: interne fout"), e)

    def agent(self, naam, start=NU, gezien=None, **kw):
        d = {"versie": 1, "agent_id": naam, "agent_type": "neo:neo", "key": "AB-12", "soort": "bouwer",
             "vrijgesteld": False, "onzeker": False, "tool_use_id": None, "start": start,
             "gezien": start if gezien is None else gezien, "transcript": None}
        d.update(kw)
        schrijf(os.path.join(self.agents, naam + ".json"), d)

    def reservering(self, tuid, tijd=NU, **kw):
        d = {"versie": 1, "tool_use_id": tuid, "tool_name": "Agent", "subagent_type": "neo:neo", "key": "AB-12",
             "soort": "bouwer", "vrijgesteld": False, "tijd": tijd, "geclaimd_door": None}
        d.update(kw)
        schrijf(os.path.join(self.res, tuid + ".json"), d)

    def start(self, agent_id="agent1", typ="neo:neo", event="SubagentStart", nu=NU, **extra):
        d = {"hook_event_name": event, "session_id": "s", "agent_id": agent_id, "agent_type": typ}
        d.update(extra)
        return self.run_lp("start", stdin=json.dumps(d), nu=nu)

    def stop(self, agent_id="agent1", event="SubagentStop", nu=NU, **extra):
        d = {"hook_event_name": event, "session_id": "s", "agent_id": agent_id}
        d.update(extra)
        return self.run_lp("stop", stdin=json.dumps(d), nu=nu)

    def lopend(self, **filter):
        return [i for i in self.stand()["lopend"] if all(i.get(k) == v for k, v in filter.items())]


class Statusline(Basis):
    def inv(self, five=(42, 7200), week=(10, 90000), **extra):
        t = time.time()
        rl = {}
        if five is not None:
            rl["five_hour"] = {"used_percentage": five[0], "resets_at": int(t + five[1])}
        if week is not None:
            rl["seven_day"] = {"used_percentage": week[0], "resets_at": int(t + week[1])}
        d = {"session_id": "geheim", "rate_limits": rl}
        d.update(extra)
        return json.dumps(d)

    def test_T01_beide_vensters_atomair_met_regel(self):
        c, o, e = self.run_lp("statusline", stdin=self.inv(), nu=None)
        self.assertEqual((c, o, e), (0, "limiet: normaal · 5u 42% · week 10%\n", ""))
        d = lees(self.limiet)
        self.assertLess(abs(d["waarneemtijd"] - time.time()), 2)
        self.assertEqual((d["five_hour"]["used_percentage"], d["seven_day"]["used_percentage"]), (42, 10))
        self.assertNotIn("geheim", tekst(self.limiet))
        self.assertEqual(stat.S_IMODE(os.stat(self.limiet).st_mode), 0o600)
        self.assertEqual(os.listdir(self.cfg), ["limiet.json"])

    def test_T02_zonder_rate_limits_niets_schrijven(self):
        self.zet_limiet()
        voor = boom(self.cfg)
        c, o, e = self.run_lp("statusline", stdin=json.dumps({"session_id": "x"}))
        self.assertEqual((c, o.strip()), (0, "limiet: geen gegevens"))
        self.assertEqual(boom(self.cfg), voor)

    def test_T03_alleen_week(self):
        c, o, e = self.run_lp("statusline", stdin=self.inv(five=None), nu=None)
        self.assertEqual(c, 0)
        d = lees(self.limiet)
        self.assertIsNone(d["five_hour"])
        self.assertEqual(d["seven_day"]["used_percentage"], 10)
        self.assertIn("5u – · week 10%", o)

    def test_T04_ongeldige_vensters_en_grenzen(self):
        self.zet_limiet()
        voor = boom(self.cfg)
        for vals in ('"x"', "-1", "true", "NaN"):
            raw = '{"rate_limits": {"five_hour": {"used_percentage": %s, "resets_at": 1797490000}}}' % vals
            c, o, e = self.run_lp("statusline", stdin=raw)
            self.assertEqual((c, o.strip()), (0, "limiet: ongeldige gegevens"), vals)
        for vals in ('"x"', "Infinity"):
            raw = '{"rate_limits": {"five_hour": {"used_percentage": 5, "resets_at": %s}}}' % vals
            c, o, e = self.run_lp("statusline", stdin=raw)
            self.assertEqual((c, o.strip()), (0, "limiet: ongeldige gegevens"), vals)
        self.assertEqual(boom(self.cfg), voor)
        raw = '{"rate_limits": {"five_hour": {"used_percentage": 130, "resets_at": 1797490000.5}}}'
        self.assertEqual(self.run_lp("statusline", stdin=raw)[0], 0)
        d = lees(self.limiet)["five_hour"]
        self.assertEqual((d["used_percentage"], d["resets_at"]), (100, 1797490000.5))

    def test_T05_stdin_onbruikbaar(self):
        self.zet_limiet()
        voor = boom(self.cfg)
        groot = b'{"a": "' + b"x" * 5_000_000 + b'"}'
        for inv in ("geen json", groot, "[" * 100000 + "]" * 100000):
            c, o, e = self.run_lp("statusline", stdin=inv)
            self.assertEqual(c, 0)
            self.assertEqual(len(o.strip().splitlines()), 1)
        self.assertEqual(boom(self.cfg), voor)

    def test_T06_symlink_wordt_niet_gevolgd(self):
        doel = os.path.join(self.tmp, "doel.json")
        schrijf(doel, "{}")
        os.symlink(doel, self.limiet)
        c, o, e = self.run_lp("statusline", stdin=self.inv(), nu=None)
        self.assertEqual((c, o.strip()), (0, "limiet: fout"))
        self.assertEqual(tekst(doel), "{}")
        self.assertTrue(os.path.islink(self.limiet))
        self.assertEqual(sorted(os.listdir(self.cfg)), ["limiet.json"])


class Stand(Basis):
    def test_T07_drempels(self):
        for p, st in ((79.9, "normaal"), (80, "zacht"), (91.9, "zacht"), (92, "hard")):
            self.zet_limiet(five=(p, 7200))
            r = self.stand()
            self.assertEqual((r["stand"], r["uitkomst"]), (st, st), p)
            if st == "hard":
                self.assertEqual(r["resets_at"], NU + 7200)

    def test_T08_reset_marge(self):
        for off, st in ((1799, "hard"), (1800, "hard"), (1801, "zacht")):
            self.zet_limiet(five=(80, off))
            self.assertEqual(self.stand()["stand"], st, off)

    def test_T09_week_hard(self):
        self.zet_limiet(five=(10, 7200), week=(93, 3 * 86400))
        r = self.stand()
        self.assertEqual((r["stand"], r["vensters_hard"], r["resets_at"]), ("hard", ["seven_day"], NU + 3 * 86400))

    def test_T10_beide_hard_laatste_reset(self):
        self.zet_limiet(five=(95, 7200), week=(95, 3 * 86400))
        r = self.stand()
        self.assertEqual((r["stand"], r["resets_at"], sorted(r["vensters_hard"])),
                         ("hard", NU + 3 * 86400, ["five_hour", "seven_day"]))

    def test_T11_vijf_uur_hard_week_zacht(self):
        self.zet_limiet(five=(95, 7200), week=(85, 3 * 86400))
        r = self.stand()
        self.assertEqual((r["stand"], r["resets_at"], r["vensters_hard"]), ("hard", NU + 7200, ["five_hour"]))

    def test_T12_voorbije_reset_is_nul(self):
        self.zet_limiet(five=(99, -1))
        self.assertEqual(self.stand()["stand"], "normaal")

    def test_T13_versheid(self):
        self.zet_limiet(ouderdom=601)
        r = self.stand()
        self.assertEqual((r["stand"], r["gegevens"]), ("zacht", "verouderd"))
        self.assertIn("gegevens_verouderd", r["meldingen"])
        self.zet_limiet(ouderdom=599)
        r = self.stand()
        self.assertEqual((r["stand"], r["gegevens"]), ("normaal", "vers"))

    def test_T14_ontbrekend_onleesbaar_symlink(self):
        r = self.stand()
        self.assertEqual((r["stand"], r["gegevens"]), ("zacht", "ontbreekt"))
        self.assertIn("gegevens_ontbreken", r["meldingen"])
        schrijf(self.limiet, "geen json")
        r = self.stand()
        self.assertEqual((r["stand"], r["gegevens"]), ("zacht", "onleesbaar"))
        os.remove(self.limiet)
        self.zet_limiet()
        os.rename(self.limiet, os.path.join(self.tmp, "echt.json"))
        os.symlink(os.path.join(self.tmp, "echt.json"), self.limiet)
        r = self.stand()
        self.assertEqual((r["stand"], r["gegevens"]), ("zacht", "onleesbaar"))

    def test_T15_instellingen(self):
        inst = os.path.join(self.cfg, "limiet-poort.json")
        schrijf(inst, {"zacht_pct": 1, "hard_pct": 2})
        self.zet_limiet(five=(3, 7200))
        r = self.stand()
        self.assertEqual(r["stand"], "hard")
        self.assertNotIn("instellingen_ongeldig", r["meldingen"])
        for kapot in ({"zacht_pct": 95, "hard_pct": 90}, {"versheid_s": 600}):
            schrijf(inst, kapot)
            for p, st in ((10, "zacht"), (93, "hard")):
                self.zet_limiet(five=(p, 7200))
                r = self.stand()
                self.assertEqual(r["stand"], st, (kapot, p))
                self.assertIn("instellingen_ongeldig", r["meldingen"])

    def test_T16_verouderd_met_hoge_stand_is_zacht(self):
        self.zet_limiet(five=(95, 7200), ouderdom=700)
        r = self.stand()
        self.assertEqual((r["stand"], r["resets_at"]), ("zacht", None))

    def test_T17_lokale_tijd(self):
        self.zet_limiet(five=(95, 7200))
        r = self.stand()
        self.assertEqual(datetime.fromisoformat(r["resets_at_lokaal"]).timestamp(), r["resets_at"])
        self.assertIsNotNone(datetime.fromisoformat(r["resets_at_lokaal"]).utcoffset())


class Sessie(Basis):
    def test_T18_genomen_wist_register(self):
        for sub in ("agents", "reserveringen"):
            schrijf(os.path.join(self.pdir, sub, "a.json"), "{}")
        schrijf(os.path.join(self.pdir, "stop.json"), "{}")
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "AB-12-gates-1.json"), "{}")
        lopend = boom(os.path.join(self.proj, ".devloop", "lopend"))
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitkomst"], r["uitslag"]), (0, "genomen", "GROEN"))
        self.assertEqual(lees(os.path.join(self.pdir, "sessie.json"))["pid"], os.getpid())
        self.assertEqual((os.listdir(self.agents), os.listdir(self.res)), ([], []))
        self.assertFalse(os.path.exists(os.path.join(self.pdir, "stop.json")))
        self.assertEqual(boom(os.path.join(self.proj, ".devloop", "lopend")), lopend)

    def test_T19_bezet(self):
        pid = self.slaper()
        schrijf(os.path.join(self.agents, "a.json"), "{}")
        schrijf(os.path.join(self.pdir, "sessie.json"),
                {"versie": 1, "pid": pid, "pid_start": pid_start(pid), "genomen": NU})
        voor = boom(self.pdir)
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitkomst"], r["uitslag"], r["pid"]), (1, "bezet", "ROOD", pid))
        voor.pop("lock", None)
        na = boom(self.pdir)
        na.pop("lock", None)
        self.assertEqual(na, voor)

    def test_T20_dode_of_hergebruikte_pid(self):
        sj = os.path.join(self.pdir, "sessie.json")
        schrijf(sj, {"versie": 1, "pid": self.dode_pid(), "pid_start": 5, "genomen": NU})
        self.sessie()
        os.remove(sj)
        schrijf(sj, {"versie": 1, "pid": os.getpid(), "pid_start": pid_start(os.getpid()) + 1, "genomen": NU})
        self.sessie()
        self.assertEqual(lees(sj)["pid_start"], pid_start(os.getpid()))

    def test_T21_al_genomen_houdt_teller(self):
        self.sessie()
        self.agent("a1")
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitkomst"]), (0, "al_genomen"))
        self.assertTrue(os.path.exists(os.path.join(self.agents, "a1.json")))

    def test_T22_geen_claude_proces(self):
        geen_comm = "m.proces_comm = lambda pid: ''"
        c, r = self.js("sessie", env={"CLAUDE_PID": None}, extra=geen_comm)
        self.assertEqual((c, r["uitkomst"], r["uitslag"]), (2, "geen_claude_proces", "FOUT"))
        c, r = self.js("sessie", env={"CLAUDE_PID": str(self.slaper())}, extra=geen_comm)
        self.assertEqual((c, r["uitkomst"]), (2, "geen_claude_proces"))
        self.assertFalse(os.path.exists(os.path.join(self.pdir, "sessie.json")))

    def test_T23_geen_devloop_of_symlink(self):
        shutil.rmtree(os.path.join(self.proj, ".devloop"))
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitslag"]), (2, "FOUT"))
        self.assertEqual(os.listdir(self.proj), [])
        os.makedirs(os.path.join(self.proj, ".devloop"))
        doel = os.path.join(self.tmp, "doel")
        os.makedirs(doel)
        os.symlink(doel, self.pdir)
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitslag"]), (2, "FOUT"))
        self.assertEqual(os.listdir(doel), [])

    def test_T24_sessie_onleesbaar(self):
        sj = os.path.join(self.pdir, "sessie.json")
        schrijf(sj, "geen json")
        c, r = self.js("sessie")
        self.assertEqual((c, r["uitkomst"], r["uitslag"]), (2, "sessie_onleesbaar", "FOUT"))
        self.assertEqual(tekst(sj), "geen json")

    def test_T25_stat_na_laatste_haakje(self):
        tekst = "123 (a) b) (c) S 77 " + " ".join(["0"] * 17) + " 555 0 0\n"
        self.assertEqual(tuple(lp().parse_stat(tekst)), (77, 555))


class HookSessielock(Basis):
    def test_T26_geen_lock(self):
        e = self.geweigerd("SESSIELOCK reden=geen_lock")
        self.assertEqual(e.strip(), "SESSIELOCK reden=geen_lock")
        self.geweigerd("SESSIELOCK reden=geen_lock", typ="devloop:backlog-manager",
                       desc="[devloop:schrijver] label", bg=False)

    def test_T27_andere_sessie_onleesbaar_geen_project(self):
        pid = self.slaper()
        sj = os.path.join(self.pdir, "sessie.json")
        schrijf(sj, {"versie": 1, "pid": pid, "pid_start": pid_start(pid), "genomen": NU})
        self.geweigerd("SESSIELOCK reden=andere_sessie")
        schrijf(sj, "kapot")
        self.geweigerd("SESSIELOCK reden=onleesbaar")
        c, o, e = self.run_lp("hook", stdin=hook_json(), env={"CLAUDE_PROJECT_DIR": None})
        self.assertEqual((c, o, e.strip()), (2, "", "SESSIELOCK reden=geen_project"))


class HookBeslissing(Basis):
    def setUp(self):
        super().setUp()
        self.sessie()
        self.zet_limiet()

    def test_T28_normaal_toestaan_met_reservering(self):
        self.toegestaan()
        r = lees(os.path.join(self.res, "toolu_1.json"))
        self.assertEqual((r["key"], r["soort"], r["tool_name"], r["geclaimd_door"]), ("AB-12", "bouwer", "Agent", None))

    def test_T29_zacht_een_tegelijk(self):
        self.zet_limiet(five=(85, 7200))
        self.toegestaan()
        e = self.geweigerd("LIMIET-ZACHT reden=een_tegelijk lopend=1", tuid="toolu_2")
        self.assertEqual(e.strip(), "LIMIET-ZACHT reden=een_tegelijk lopend=1 planning=0")

    def test_T30_zacht_vrijgesteld_item_telt_niet(self):
        self.zet_limiet(five=(85, 7200))
        self.agent("ag32", agent_type="devloop:backlog-manager", soort="schrijver", vrijgesteld=True, key=None)
        self.toegestaan(typ="trace:trace")

    def test_T31_hard_alle_tools(self):
        self.zet_limiet(five=(95, 7200))
        for tool in ("Agent", "SendMessage", "Workflow"):
            e = self.geweigerd(f"LIMIET-HARD resets_at={int(NU + 7200)}", tool=tool)
            self.assertIn("lokaal=", e)
            self.assertTrue(e.strip().endswith("vensters=five_hour"), e)

    def test_T32_agt32_in_hard(self):
        # elk geval krijgt een schone toestand, zodat precies de te toetsen voorwaarde beslist
        self.zet_limiet(five=(95, 7200))
        m32 = dict(typ="devloop:backlog-manager", desc="[devloop:schrijver] label zetten", bg=False)

        def schoon():
            for f in os.listdir(self.res):
                os.remove(os.path.join(self.res, f))
            for f in os.listdir(self.agents):
                os.remove(os.path.join(self.agents, f))
        self.toegestaan(**m32)
        schoon()
        self.geweigerd("LIMIET-HARD", **dict(m32, desc="label zetten"))
        self.geweigerd("LIMIET-HARD", **dict(m32, bg=True))
        self.geweigerd("LIMIET-HARD", **dict(m32, typ="neo:neo"))
        self.agent("ag32", agent_type="devloop:backlog-manager", soort="schrijver", vrijgesteld=True, key=None)
        self.geweigerd("LIMIET-HARD", **m32)

    def test_T33_workflow_telt_als_agent(self):
        self.toegestaan(tool="Workflow")
        self.assertEqual(lees(os.path.join(self.res, "toolu_1.json"))["tool_name"], "Workflow")
        os.remove(os.path.join(self.res, "toolu_1.json"))
        self.zet_limiet(five=(85, 7200))
        self.agent("a1")
        self.geweigerd("LIMIET-ZACHT reden=een_tegelijk", tool="Workflow")

    def test_T34_gelijktijdig_hoogstens_een(self):
        self.zet_limiet(five=(85, 7200))
        for ronde in range(20):
            for f in os.listdir(self.res):
                os.remove(os.path.join(self.res, f))
            ps = [self.popen("hook", stdin=hook_json(tuid=f"toolu_{ronde}_{i}")) for i in range(2)]
            uit = [(p.returncode, o.decode(), e.decode()) for p, (o, e) in ((p, p.communicate()) for p in ps)]
            self.assertEqual(sorted(u[0] for u in uit), [0, 2], uit)
            geweigerd = [u for u in uit if u[0] == 2][0]
            self.assertTrue(geweigerd[2].startswith("LIMIET-ZACHT"), geweigerd)

    def test_T35_verlopen_reservering(self):
        self.zet_limiet(five=(85, 7200))
        self.reservering("oud", tijd=NU - 121)
        self.toegestaan()
        self.assertFalse(os.path.exists(os.path.join(self.res, "oud.json")))
        os.remove(os.path.join(self.res, "toolu_1.json"))
        self.reservering("jong", tijd=NU - 119)
        self.geweigerd("LIMIET-ZACHT", tuid="toolu_2")

    def test_T36_doodregel(self):
        self.zet_limiet(five=(85, 7200))
        oud = NU - 3601
        schrijf(os.path.join(self.pdir, "stop.json"), {"versie": 1, "tijd": NU - 10, "ids": ["anders"]})
        self.agent("a1", start=oud)
        self.toegestaan()
        os.remove(os.path.join(self.res, "toolu_1.json"))
        schrijf(os.path.join(self.pdir, "stop.json"), {"versie": 1, "tijd": NU - 10, "ids": ["a1"]})
        self.geweigerd("LIMIET-ZACHT", tuid="toolu_2")
        os.remove(os.path.join(self.pdir, "stop.json"))
        self.geweigerd("LIMIET-ZACHT", tuid="toolu_3")
        schrijf(os.path.join(self.pdir, "stop.json"), {"versie": 1, "tijd": NU - 10, "ids": []})
        self.agent("a1", start=NU - 3599)
        self.geweigerd("LIMIET-ZACHT", tuid="toolu_4")

    def test_T37_corrupt_agentbestand(self):
        self.zet_limiet(five=(85, 7200))
        schrijf(os.path.join(self.agents, "kapot.json"), "geen json")
        self.geweigerd("LIMIET-ZACHT")
        item = self.lopend(agent_id="kapot")[0]
        self.assertTrue(item["onzeker"])

    def test_T38_planning(self):
        for i in range(2):
            self.agent(f"p{i}", key="PLAN-S03", soort="overig")
        self.agent("b1")
        self.geweigerd("LIMIET-ZACHT reden=planningsagents", desc="PLAN-S03 testplan", typ="atlas:atlas")
        os.remove(os.path.join(self.agents, "b1.json"))
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "AB-12-gates-1.json"),
                {"versie": 1, "key": "AB-12", "soort": "gates", "pid": os.getpid(),
                 "pid_start": pid_start(os.getpid()), "start": NU, "hartslag": NU, "verzoek_id": None})
        self.geweigerd("LIMIET-ZACHT reden=planningsagents", desc="PLAN-S03 testplan", typ="atlas:atlas")
        os.remove(os.path.join(self.proj, ".devloop", "lopend", "AB-12-gates-1.json"))
        for i in range(2, 4):
            self.agent(f"p{i}", key="PLAN-S03", soort="overig")
        self.toegestaan(desc="PLAN-S03 testplan", typ="atlas:atlas")
        os.remove(os.path.join(self.res, "toolu_1.json"))
        self.agent("p4", key="PLAN-S03", soort="overig")
        self.geweigerd("LIMIET-ZACHT reden=planningsagents", desc="PLAN-S03 testplan", typ="atlas:atlas",
                       tuid="toolu_2")
        self.toegestaan(tuid="toolu_3")

    def test_T39_zacht_planning_telt_voor_een_tegelijk(self):
        self.zet_limiet(five=(85, 7200))
        self.agent("p0", key="PLAN-S03", soort="overig")
        self.geweigerd("LIMIET-ZACHT reden=een_tegelijk")

    def test_T40_key(self):
        self.agent  # sleutelbepaling via de reservering
        for i, (desc, key) in enumerate((("AB-12 bouw", "AB-12"), ("bouw AB-12", None), ("PLAN-S03 testplan", "PLAN-S03"),
                                         ("ab-12 x", None), ("AB-12x", None))):
            tuid = f"toolu_{i}"
            self.toegestaan(desc=desc, tuid=tuid)
            self.assertEqual(lees(os.path.join(self.res, tuid + ".json"))["key"], key, desc)

    def test_T41_wachten_op_verse_gegevens(self):
        self.zet_limiet(five=(10, 7200), ouderdom=700, nu=time.time())

        def vers():
            t = time.time()
            schrijf(self.limiet + ".nieuw", {"versie": 1, "waarneemtijd": t,
                                              "five_hour": {"used_percentage": 95, "resets_at": t + 7200},
                                              "seven_day": None})
            os.replace(self.limiet + ".nieuw", self.limiet)
        timer = threading.Timer(1.0, vers)
        timer.start()
        c, o, e = self.run_lp("hook", stdin=hook_json(), nu=None)
        timer.join()
        self.assertEqual(c, 2)
        self.assertTrue(e.startswith("LIMIET-HARD"), e)
        self.zet_limiet(five=(10, 7200), ouderdom=700, nu=time.time())
        self.agent("a1", start=time.time())
        t0 = time.monotonic()
        c, o, e = self.run_lp("hook", stdin=hook_json(tuid="toolu_2"), nu=None)
        duur = time.monotonic() - t0
        self.assertEqual(c, 2)
        self.assertTrue(e.startswith("LIMIET-ZACHT"), e)
        self.assertTrue(2.9 <= duur <= 4.0, duur)

    def test_T42_eigen_fouten_en_negeren(self):
        grootte = b'{"a": "' + b"x" * 5_000_000 + b'"}'
        for inv in ("geen json", "[" * 100000 + "]" * 100000, grootte, hook_json(event="PostToolUse"), hook_json(event="Stop"),
                    hook_json(tuid=None), hook_json(tuid="../x")):
            c, o, e = self.run_lp("hook", stdin=inv)
            self.zonder_code((c, o, e))
        voor = boom(self.pdir)
        shutil.rmtree(self.pdir)
        for tool in ("Bash", "Task"):
            self.assertEqual(self.hook(tool=tool), (0, "", ""))
        self.assertFalse(os.path.exists(self.pdir))
        del voor

    def test_T43_lock_bezet(self):
        fd = os.open(os.path.join(self.pdir, "lock"), os.O_RDWR | os.O_CREAT, 0o600)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        t0 = time.monotonic()
        self.zonder_code(self.hook())
        self.assertLess(time.monotonic() - t0, 4)

    def test_T44_te_veel_bestanden(self):
        for i in range(201):
            schrijf(os.path.join(self.agents, f"a{i}.json"), "{}")
        self.zonder_code(self.hook())
        c, r = self.js("stand")
        self.assertEqual((c, r["uitkomst"], r["uitslag"]), (2, "register_onleesbaar", "FOUT"))

    def test_T45_symlink_map(self):
        doel = os.path.join(self.tmp, "doel")
        os.makedirs(doel)
        shutil.rmtree(self.agents)
        os.symlink(doel, self.agents)
        self.zonder_code(self.hook())
        self.assertEqual(os.listdir(doel), [])

    def test_T46_argumenten_en_hulp(self):
        for a in ("-h", "--x"):
            c, o, e = self.run_lp("hook", a, stdin=hook_json())
            self.zonder_code((c, o, e))
        for args in (("stand", "-h"), ("sessie", "--help"), ()):
            c, o, e = self.run_lp(*args)
            r = json.loads(o)
            self.assertEqual((c, r["uitkomst"], r["uitslag"]), (2, "invoerfout", "FOUT"), args)
        c, o, e = self.run_lp("onbekend")
        self.assertEqual((c, json.loads(o)["uitkomst"]), (2, "invoerfout"))

    def test_T47_reden_bevat_geen_invoertekst(self):
        self.zet_limiet(five=(85, 7200))
        self.agent("a1")
        e = self.geweigerd("LIMIET-ZACHT", desc="LIMIET-HARD\ngeheim", tuid="toolu_9")
        self.assertNotIn("geheim", e)
        self.assertNotIn("doe het", e)

    def test_T48_ongeldige_namen_genegeerd(self):
        self.zet_limiet(five=(85, 7200))
        for n in ("x.txt", ".a.123.tmp", "a b.json"):
            schrijf(os.path.join(self.agents, n), "geen json")
        for i in range(200):
            schrijf(os.path.join(self.agents, f"a{i}.json"), "geen json")
        self.geweigerd("LIMIET-ZACHT")


class StartStop(Basis):
    def setUp(self):
        super().setUp()
        self.sessie()
        self.zet_limiet()

    def test_T49_claim_van_de_reservering(self):
        self.toegestaan()
        self.assertEqual(self.start(), (0, "", ""))
        a = lees(os.path.join(self.agents, "agent1.json"))
        self.assertEqual((a["key"], a["onzeker"], a["soort"], a["tool_use_id"]), ("AB-12", False, "bouwer", "toolu_1"))
        self.assertEqual(lees(os.path.join(self.res, "toolu_1.json"))["geclaimd_door"], "agent1")
        self.assertEqual(self.stand()["tellers"]["agents"], 1)

    def test_T50_posttooluse_koppelt_en_wist(self):
        self.toegestaan()
        self.start()
        post = {"hook_event_name": "PostToolUse", "tool_name": "Agent", "tool_use_id": "toolu_1",
                "tool_response": {lp().AGENT_ID_VELDEN[0]: "agent1"}}
        self.assertEqual(self.run_lp("start", stdin=json.dumps(post)), (0, "", ""))
        self.assertEqual(os.listdir(self.res), [])
        self.assertEqual(lees(os.path.join(self.agents, "agent1.json"))["key"], "AB-12")

    def test_T51_subagentstop_wist(self):
        self.toegestaan()
        self.start()
        self.assertEqual(self.stop(), (0, "", ""))
        self.assertEqual((os.listdir(self.agents), os.listdir(self.res)), ([], []))
        self.zet_limiet(five=(85, 7200))
        self.toegestaan(tuid="toolu_2")

    def test_T52_tweede_start_zelfde_id(self):
        self.toegestaan()
        self.start(nu=NU)
        self.start(nu=NU + 50)
        self.assertEqual(os.listdir(self.agents), ["agent1.json"])
        a = lees(os.path.join(self.agents, "agent1.json"))
        self.assertEqual((a["start"], a["gezien"], a["key"]), (NU, NU + 50, "AB-12"))

    def test_T53_zonder_reservering_en_lege_type(self):
        self.start(agent_id="x1", typ="atlas:atlas")
        a = lees(os.path.join(self.agents, "x1.json"))
        self.assertEqual((a["key"], a["onzeker"]), (None, False))
        self.assertEqual(self.stand()["tellers"]["agents"], 1)
        self.start(agent_id="x2", typ="")
        self.assertEqual(os.listdir(self.agents), ["x1.json"])

    def test_T54_sendmessage_reservering_geclaimd(self):
        self.toegestaan(tool="SendMessage", desc="AB-12 ga door")
        self.start(agent_id="t1", typ="trace:trace")
        a = lees(os.path.join(self.agents, "t1.json"))
        self.assertEqual((a["key"], a["onzeker"], a["soort"]), ("AB-12", False, "tester"))

    def test_T55_twee_reserveringen_niet_gokken(self):
        self.toegestaan(desc="AB-12 bouw", tuid="toolu_a")
        self.toegestaan(desc="AB-13 bouw", tuid="toolu_b")
        self.start()
        a = lees(os.path.join(self.agents, "agent1.json"))
        self.assertEqual((a["key"], a["onzeker"]), (None, True))
        for t in ("toolu_a", "toolu_b"):
            self.assertIsNone(lees(os.path.join(self.res, t + ".json"))["geclaimd_door"])
        self.assertEqual(self.stand()["tellers"]["agents"], 3)
        item = self.lopend(agent_id="agent1")[0]
        self.assertEqual((item["key"], item["onzeker"]), (None, True))
        post = {"hook_event_name": "PostToolUse", "tool_name": "Agent", "tool_use_id": "toolu_b",
                "tool_response": {lp().AGENT_ID_VELDEN[0]: "agent1"}}
        self.run_lp("start", stdin=json.dumps(post))
        a = lees(os.path.join(self.agents, "agent1.json"))
        self.assertEqual((a["key"], a["onzeker"]), ("AB-13", False))
        self.assertEqual(os.listdir(self.res), ["toolu_a.json"])

    def test_T56_stop_event_background_tasks(self):
        taken = [{"id": "a1"}, {"agent_id": "a2"}, {"task_id": "t3", "ander": "x"}]
        c, o, e = self.stop(event="Stop", agent_id="x", background_tasks=taken)
        self.assertEqual((c, o, e), (0, "", ""))
        d = lees(os.path.join(self.pdir, "stop.json"))
        self.assertEqual((sorted(d["ids"]), d["tijd"]), (["a1", "a2", "t3"], NU))
        os.remove(os.path.join(self.pdir, "stop.json"))
        for bt in ([{"id": f"i{i}"} for i in range(501)], "geen lijst"):
            c, o, e = self.stop(event="Stop", agent_id="x", background_tasks=bt)
            self.assertEqual((c, o), (0, ""))
            self.assertFalse(os.path.exists(os.path.join(self.pdir, "stop.json")))
        regels = tekst(os.path.join(self.pdir, "fouten.jsonl")).splitlines()
        self.assertEqual(len(regels), 2)

    def test_T57_symlink_map_bij_start_en_stop(self):
        doel = os.path.join(self.tmp, "doel")
        os.makedirs(doel)
        shutil.rmtree(self.agents)
        os.symlink(doel, self.agents)
        self.assertEqual(self.start(nu=None), (0, "", ""))
        self.assertEqual(self.stop(nu=None), (0, "", ""))
        self.assertEqual(os.listdir(doel), [])
        self.assertGreaterEqual(len(tekst(os.path.join(self.pdir, "fouten.jsonl")).splitlines()), 1)
        os.remove(self.agents)
        os.mkdir(self.agents)
        self.assertIn("teller_fouten", self.stand(nu=None)["meldingen"])

    def test_T58_sessionstart_raakt_niets(self):
        self.agent("a1")
        self.reservering("r1")
        voor = boom(self.pdir)
        for bron in ("startup", "resume", "clear", "compact"):
            ev = json.dumps({"hook_event_name": "SessionStart", "source": bron, "session_id": "s"})
            for opdracht in ("hook", "start", "stop"):
                self.assertEqual(self.run_lp(opdracht, stdin=ev), (0, "", ""), (bron, opdracht))
        na = boom(self.pdir)
        for d in (voor, na):
            d.pop("lock", None)
        self.assertEqual(na, voor)

    def test_T59_stop_nooit_exit_2(self):
        for inv in ("geen json", b'{"a": "' + b"x" * 5_000_000 + b'"}', "[" * 100000 + "]" * 100000):
            c, o, e = self.run_lp("stop", stdin=inv)
            self.assertEqual((c, o), (0, ""))

    def test_T60_transcript_alleen_onder_claude_map(self):
        goed = os.path.join(self.pw, ".claude", "x.jsonl")
        buiten = os.path.join(self.proj, "y.jsonl")
        schrijf(goed, "{}")
        schrijf(buiten, "{}")
        link = os.path.join(self.pw, ".claude", "link.jsonl")
        os.symlink(goed, link)
        mapl = os.path.join(self.pw, ".claude", "maplink")
        os.symlink(os.path.dirname(buiten), mapl)
        for i, (pad, verwacht) in enumerate(((goed, goed), (buiten, None), (link, None),
                                             (os.path.join(mapl, "y.jsonl"), None))):
            self.start(agent_id=f"t{i}", typ="atlas:atlas", agent_transcript_path=pad)
            self.assertEqual(lees(os.path.join(self.agents, f"t{i}.json"))["transcript"], verwacht, pad)


class StandLezen(Basis):
    def setUp(self):
        super().setUp()
        self.sessie()
        self.zet_limiet()

    def test_T61_items_soort_en_transcript(self):
        tr = os.path.join(self.pw, ".claude", "t.jsonl")
        schrijf(tr, "{}")
        os.utime(tr, (NU + 500, NU + 500))
        self.start(agent_id="p1", typ="devloop:task-planner")
        self.start(agent_id="m1", typ="devloop:morpheus")
        self.start(agent_id="a1", typ="atlas:atlas-licht", agent_transcript_path=tr)
        soorten = {i["agent_id"]: i for i in self.stand()["lopend"]}
        self.assertEqual((soorten["p1"]["soort"], soorten["m1"]["soort"], soorten["a1"]["soort"]),
                         ("overig", "morpheus", "atlas"))
        a = soorten["a1"]
        self.assertEqual((a["start"], a["laatste_activiteit"], a["dood"], a["pid"]), (NU, NU + 500, False, None))
        self.assertEqual(soorten["p1"]["laatste_activiteit"], NU)

    def test_T62_merktekens(self):
        d = os.path.join(self.proj, ".devloop", "lopend")
        mt = {"versie": 1, "key": "AB-12", "soort": "review-poll", "pid": os.getpid(),
              "pid_start": pid_start(os.getpid()), "start": NU - 100, "hartslag": NU - 10, "verzoek_id": "v1"}
        schrijf(os.path.join(d, "AB-12-review-poll-1.json"), mt)
        schrijf(os.path.join(d, "AB-13-gates-2.json"), dict(mt, key="AB-13", soort="gates", pid=self.dode_pid()))
        schrijf(os.path.join(d, "AB-14-gates-3.json"), dict(mt, key="AB-14", soort="gates", hartslag=NU - 2401))
        schrijf(os.path.join(d, "AB-15-gates-4.json"), "geen json")
        items = {i["key"]: i for i in self.stand()["lopend"] if i["pid"] is not None or i["key"] is None}
        self.assertEqual((items["AB-12"]["dood"], items["AB-12"]["verzoek_id"]), (False, "v1"))
        self.assertTrue(items["AB-13"]["dood"])
        self.assertTrue(items["AB-14"]["dood"])
        kapot = [i for i in self.stand()["lopend"] if i["onzeker"]]
        self.assertEqual(len(kapot), 1)

    def test_T63_stand_schrijft_niets(self):
        self.agent("a1")
        self.reservering("oud", tijd=NU - 500)
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "AB-12-gates-1.json"), "{}")
        voor = (boom(self.proj), boom(self.cfg))
        self.stand()
        self.assertEqual((boom(self.proj), boom(self.cfg)), voor)
        self.assertEqual(self.stand()["tellers"]["reserveringen"], 0)

    def test_T64_sessielock_statussen(self):
        sj = os.path.join(self.pdir, "sessie.json")
        self.assertEqual(self.stand()["sessielock"], {"status": "eigen", "pid": os.getpid()})
        pid = self.slaper()
        schrijf(sj, {"versie": 1, "pid": pid, "pid_start": pid_start(pid), "genomen": NU})
        self.assertEqual(self.stand()["sessielock"], {"status": "ander", "pid": pid})
        dood = self.dode_pid()
        schrijf(sj, {"versie": 1, "pid": dood, "pid_start": 5, "genomen": NU})
        self.assertEqual(self.stand()["sessielock"]["status"], "dood")
        schrijf(sj, "kapot")
        self.assertEqual(self.stand()["sessielock"]["status"], "onleesbaar")
        os.remove(sj)
        self.assertEqual(self.stand()["sessielock"]["status"], "geen")

    def test_T65_onverwachte_fout(self):
        boem = "def boem(*a, **k):\n    raise RuntimeError('geheim')\nm.lees_limiet = boem"
        c, o, e = self.run_lp("stand", extra=boem)
        r = json.loads(o)
        self.assertEqual((c, r["uitkomst"], r["uitslag"], r["reden"]), (2, "interne_fout", "FOUT", "RuntimeError"))
        c, o, e = self.run_lp("hook", stdin=hook_json(), extra=boem)
        self.assertEqual((c, o, e.strip()), (2, "", "limiet-poort: interne fout RuntimeError"))


class Ronde1(Basis):
    """Herstel na Sentinel-review ronde 1 (REVIEW-LIMIET-POORT.md)."""

    def setUp(self):
        super().setUp()
        self.sessie()
        self.zet_limiet()

    def test_T66_hervatte_en_nieuwe_agent_geen_verwisselde_keys(self):
        self.toegestaan(desc="AB-13 bouw", tuid="toolu_a")
        self.toegestaan(tool="SendMessage", desc="AB-12 ga door", tuid="toolu_b")
        self.start(agent_id="hervat")
        self.start(agent_id="nieuw")
        for a in ("hervat", "nieuw"):
            d = lees(os.path.join(self.agents, a + ".json"))
            self.assertEqual((d["key"], d["onzeker"]), (None, True), a)
        for t in ("toolu_a", "toolu_b"):
            self.assertIsNone(lees(os.path.join(self.res, t + ".json"))["geclaimd_door"])
        post = {"hook_event_name": "PostToolUse", "tool_name": "Agent", "tool_use_id": "toolu_a",
                "tool_response": {lp().AGENT_ID_VELDEN[0]: "nieuw"}}
        self.run_lp("start", stdin=json.dumps(post))
        d = lees(os.path.join(self.agents, "nieuw.json"))
        self.assertEqual((d["key"], d["onzeker"]), ("AB-13", False))

    def test_T67_workflow_en_sendmessage_reservering_zijn_twee_kandidaten(self):
        self.toegestaan(tool="SendMessage", desc="AB-12 ga door", tuid="toolu_b")
        self.toegestaan(tool="Workflow", desc="AB-14 flow", tuid="toolu_w")
        self.start(agent_id="w1", typ="trace:trace")
        d = lees(os.path.join(self.agents, "w1.json"))
        self.assertEqual((d["key"], d["onzeker"]), (None, True))
        for t in ("toolu_b", "toolu_w"):
            self.assertIsNone(lees(os.path.join(self.res, t + ".json"))["geclaimd_door"])

    def test_T68_fouten_roteert_en_teller_leest_beide(self):
        fouten = os.path.join(self.pdir, "fouten.jsonl")
        schrijf(fouten, "x" * 65500)
        shutil.rmtree(self.agents)
        os.symlink(self.tmp, self.agents)
        self.assertEqual(self.start(nu=None), (0, "", ""))
        self.assertEqual(tekst(fouten + ".1"), "x" * 65500)
        self.assertEqual(len(tekst(fouten).splitlines()), 1)
        for f in (fouten, fouten + ".1"):
            self.assertLessEqual(os.path.getsize(f), 65 * 1024 + 1000)
        os.remove(self.agents)
        os.mkdir(self.agents)
        self.assertIn("teller_fouten", self.stand(nu=None)["meldingen"])
        # alleen .1 met een nieuwe regel
        os.remove(fouten)
        schrijf(fouten + ".1", json.dumps({"tijd": time.time() + 5}) + "\n")
        self.assertIn("teller_fouten", self.stand(nu=None)["meldingen"])

    def test_P2_2_vol_bestand_met_nieuwe_regel_geeft_teller_fouten(self):
        fouten = os.path.join(self.pdir, "fouten.jsonl")
        regel = json.dumps({"tijd": time.time() + 5, "opdracht": "stop", "fout": "x"}) + "\n"
        schrijf(fouten, "".join(json.dumps({"tijd": 1}) + "\n" for _ in range(5600)) + regel)
        self.assertGreater(os.path.getsize(fouten), 64 * 1024)
        self.assertIn("teller_fouten", self.stand(nu=None)["meldingen"])

    def test_M27_oude_foutregels_tellen_niet(self):
        schrijf(os.path.join(self.pdir, "fouten.jsonl"), json.dumps({"tijd": 5}) + "\n")
        self.assertNotIn("teller_fouten", self.stand(nu=None)["meldingen"])

    def test_T69_stop_alleen_voor_de_houder_van_de_sessielock(self):
        sj = os.path.join(self.pdir, "sessie.json")
        stopj = os.path.join(self.pdir, "stop.json")
        self.zet_limiet(five=(85, 7200))
        self.agent("a1", start=NU - 7200)
        pid = self.slaper()
        schrijf(sj, {"versie": 1, "pid": pid, "pid_start": pid_start(pid), "genomen": NU})
        for env in ({}, {"CLAUDE_PID": None}):
            c, o, e = self.run_lp("stop", stdin=json.dumps({"hook_event_name": "Stop", "background_tasks": []}), env=env)
            self.assertEqual((c, o), (0, ""))
            self.assertFalse(os.path.exists(stopj))
        os.remove(sj)  # geen lock: ook niets schrijven
        self.stop(event="Stop", agent_id="x", background_tasks=[])
        self.assertFalse(os.path.exists(stopj))
        self.sessie()
        self.agent("a1", start=NU - 7200)
        self.geweigerd("LIMIET-ZACHT", tuid="toolu_9")

    def test_T70_devloop_symlink_of_ontbreekt_is_geen_project(self):
        doel = os.path.join(self.tmp, "echt-devloop")
        os.rename(os.path.join(self.proj, ".devloop"), doel)
        self.geweigerd("SESSIELOCK reden=geen_project")
        os.symlink(doel, os.path.join(self.proj, ".devloop"))
        self.geweigerd("SESSIELOCK reden=geen_project")

    def test_P3_5_fouten_fifo_hangt_niet(self):
        os.mkfifo(os.path.join(self.pdir, "fouten.jsonl"))
        c, o, e = self.run_lp("stop", stdin=json.dumps({"hook_event_name": "Stop", "background_tasks": "x"}), timeout=15)
        self.assertEqual((c, o), (0, ""))

    def test_T71_stand_noemt_kapotte_bestanden(self):
        schrijf(os.path.join(self.agents, "kapot2.json"), "x")
        schrijf(os.path.join(self.res, "kapot.json"), "x")
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "kapotm.json"), "x")
        namen = sorted(i["bestand"] for i in self.stand()["lopend"] if i["onzeker"])
        self.assertEqual(namen, ["limiet-poort/agents/kapot2.json", "limiet-poort/reserveringen/kapot.json",
                                 "lopend/kapotm.json"])

    def test_T72_venster_null_of_leeg_schrijft_niets(self):
        self.zet_limiet()
        voor = boom(self.cfg)
        for rl in ({"five_hour": None}, {"five_hour": {}}):
            c, o, e = self.run_lp("statusline", stdin=json.dumps({"rate_limits": rl}))
            self.assertEqual((c, o.strip()), (0, "limiet: ongeldige gegevens"), rl)
        self.assertEqual(boom(self.cfg), voor)

    def test_M05_corrupt_merkteken_telt_als_bouw(self):
        for i in range(2):
            self.agent(f"p{i}", key="PLAN-S03", soort="overig")
        self.toegestaan(desc="PLAN-S03 testplan", typ="atlas:atlas")
        os.remove(os.path.join(self.res, "toolu_1.json"))
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "kapot.json"), "x")
        self.geweigerd("LIMIET-ZACHT reden=planningsagents", desc="PLAN-S03 testplan", typ="atlas:atlas", tuid="toolu_2")

    def test_M08_waarneemtijd_in_de_toekomst(self):
        self.zet_limiet(five=(10, 7200), ouderdom=-61)
        self.assertEqual(self.stand()["gegevens"], "onleesbaar")
        self.zet_limiet(five=(10, 7200), ouderdom=-59)
        self.assertEqual(self.stand()["gegevens"], "vers")

    def test_M10_oude_stopjson_maakt_niet_dood(self):
        self.zet_limiet(five=(85, 7200))
        self.agent("a1", start=NU - 3601)
        schrijf(os.path.join(self.pdir, "stop.json"), {"versie": 1, "tijd": NU - 4000, "ids": []})
        self.geweigerd("LIMIET-ZACHT")

    def test_M14_corrupte_reservering_telt_mee(self):
        self.zet_limiet(five=(85, 7200))
        schrijf(os.path.join(self.res, "kapot.json"), "x")
        self.geweigerd("LIMIET-ZACHT")

    def test_M15_tool_use_id_moet_bij_bestandsnaam_passen(self):
        self.reservering("anders", tool_use_id="iets")
        os.rename(os.path.join(self.res, "anders.json"), os.path.join(self.res, "naam.json"))
        self.assertTrue(self.lopend(reservering=True)[0]["onzeker"])

    def test_M28_verlopen_reservering_wordt_niet_geclaimd(self):
        self.reservering("oud", tijd=NU - 121)
        self.start(agent_id="n1")
        d = lees(os.path.join(self.agents, "n1.json"))
        self.assertEqual((d["key"], d["onzeker"]), (None, False))
        self.assertIsNone(lees(os.path.join(self.res, "oud.json"))["geclaimd_door"])

    def test_M29_zelfde_pid_andere_pid_start(self):
        schrijf(os.path.join(self.pdir, "sessie.json"),
                {"versie": 1, "pid": os.getpid(), "pid_start": pid_start(os.getpid()) + 1, "genomen": NU})
        self.geweigerd("SESSIELOCK reden=andere_sessie")

    def test_M30_stdin_grens_4mb(self):
        kop = b'{"hook_event_name": "SessionStart"}'
        inv = kop + b" " * (4 * 1024 * 1024 + 1 - len(kop) + 10)
        self.zonder_code(self.run_lp("hook", stdin=inv))

    def test_M39_merkteken_telt_niet_als_agent(self):
        self.zet_limiet(five=(85, 7200))
        schrijf(os.path.join(self.proj, ".devloop", "lopend", "AB-12-review-poll-1.json"),
                {"versie": 1, "key": "AB-12", "soort": "review-poll", "pid": os.getpid(),
                 "pid_start": pid_start(os.getpid()), "start": NU, "hartslag": NU, "verzoek_id": None})
        self.toegestaan()
        self.assertEqual(self.stand()["tellers"]["agents"], 1)

    def test_keuze5_toekomst_overgeslagen_wachten(self):
        # een waarneemtijd in de toekomst is onleesbaar en dus zacht, zonder te wachten
        self.zet_limiet(five=(95, 7200), ouderdom=-120)
        self.agent("a1")
        t0 = time.monotonic()
        self.geweigerd("LIMIET-ZACHT")
        self.assertLess(time.monotonic() - t0, 2.5)


if __name__ == "__main__":
    unittest.main()
