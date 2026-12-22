#!/usr/bin/env python3
"""limiet-poort (CONCEPT, niet geinstalleerd). Zie README.md en SPEC.md. Bron: CHG-214 v0.11, CHG-215 v0.9, ADR-009.

Zes opdrachten: statusline, hook (PreToolUse), start, stop, sessie, stand. Alleen standaardbibliotheek.
Het werkmiddel start geen proces, gebruikt geen netwerk en schrijft nooit in Jira of git.
Uitvoer: hook/start/stop volgen het hookprotocol (stdout leeg; weigering = exit 2 met een regel op stderr),
statusline geeft een regel, sessie en stand geven JSON met opdracht, uitkomst en uitslag.
"""
import errno
import fcntl
import json
import math
import os
import pwd
import re
import stat
import sys
import time
from datetime import datetime, timezone
from types import SimpleNamespace

# Constanten (SPEC par. 2); wijzigen via een CHG
VERSHEID_S = 600
WACHT_S = 3
RESERVERING_S = 120
GRENS_PROCES_S = 2400
PLAN_MAX_BOUW = 2
PLAN_MAX_STIL = 5
MAX_STDIN = 4 * 1024 * 1024
MAX_KLEIN = 64 * 1024
MAX_STOP = 256 * 1024
MAX_MAP = 200
MAX_SCAN = 5000
MAX_INGANGEN = 500
PROC = "/proc"
TOOLS = ("Agent", "SendMessage", "Workflow")
VENSTERS = ("five_hour", "seven_day")
RANG = {"normaal": 0, "zacht": 1, "hard": 2}

# Bewijspuntvelden (SPEC par. 3): alleen hier aanpassen na de proef
BERICHT_VELDEN = ("message", "content", "text")  # BP-3: veld met de berichttekst van SendMessage
AGENT_ID_VELDEN = ("agent_id", "agentId")  # BP-11: agent_id in tool_response van PostToolUse op Agent

NAAM = re.compile(r"[A-Za-z0-9_-]{1,128}")
BESTAND = re.compile(r"[A-Za-z0-9_-]{1,128}\.json")
JIRA_KEY = re.compile(r"[A-Z][A-Z0-9]+-[0-9]+")
PLAN_KEY = re.compile(r"PLAN-[A-Z0-9]{1,20}")
STANDAARD = {"zacht_pct": 80, "hard_pct": 92, "reset_marge_s": 1800, "grens_agent_s": 3600}
BEREIK = {"zacht_pct": (1, 100), "hard_pct": (1, 100), "reset_marge_s": (0, 86400), "grens_agent_s": (600, 86400)}
SOORT = {"neo:neo": "bouwer", "neo:neo-licht": "bouwer", "neo:neo-diep": "bouwer", "trace:trace": "tester",
         "atlas:atlas": "atlas", "atlas:atlas-licht": "atlas", "socrates:socrates": "socrates",
         "socrates:socrates-licht": "socrates", "devloop:morpheus": "morpheus", "devloop:backlog-manager": "schrijver"}
SOORTEN = set(SOORT.values()) | {"overig"}
MERKTEKEN_SOORTEN = ("gates", "installatie", "review-poll")


class Eigenfout(Exception):
    pass


class Invoerfout(Eigenfout):
    pass


class Registerfout(Eigenfout):
    pass


class Projectfout(Eigenfout):
    pass


class Leesfout(Eigenfout):
    def __init__(self, soort):
        super().__init__(soort)
        self.soort = soort  # "ontbreekt" of "onleesbaar"


# ---------------------------------------------------------------- basis

def nu():
    return time.time()


def devloop_map():
    return os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".config", "devloop")


def paden(project):
    d = os.path.join(project, ".devloop")
    p = os.path.join(d, "limiet-poort")
    return SimpleNamespace(project=project, devloop=d, pdir=p, agents=os.path.join(p, "agents"),
                           res=os.path.join(p, "reserveringen"), lock=os.path.join(p, "lock"),
                           sessie=os.path.join(p, "sessie.json"), stop=os.path.join(p, "stop.json"),
                           fouten=os.path.join(p, "fouten.jsonl"), lopend=os.path.join(d, "lopend"))


def getal(x):
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return False
    try:
        return math.isfinite(x)
    except OverflowError:
        return False


def tekst_ok(x, n):
    return isinstance(x, str) and len(x) <= n


def naam_ok(x):
    return isinstance(x, str) and NAAM.fullmatch(x) is not None


def key_ok(x):
    return x is None or (isinstance(x, str) and len(x) <= 32 and (JIRA_KEY.fullmatch(x) or PLAN_KEY.fullmatch(x)) is not None)


def is_plan(key):
    return key is not None and PLAN_KEY.fullmatch(key) is not None


def fmt(p):
    return f"{round(p, 1):g}"


def epoch(r):
    return r if isinstance(r, int) else (int(r) if r.is_integer() else r)


def lokaal(r):
    try:
        return datetime.fromtimestamp(r, tz=timezone.utc).astimezone().isoformat()
    except (OverflowError, OSError, ValueError):
        return None


def parse_json(data):
    try:
        d = json.loads(data.decode("utf-8"))
    except (ValueError, RecursionError):  # UnicodeDecodeError is een ValueError
        raise Leesfout("onleesbaar")
    if not isinstance(d, dict):
        raise Leesfout("onleesbaar")
    return d


def lees_bytes(pad, grens):
    """Gewoon bestand, geen symlink, hoogstens `grens` bytes."""
    try:
        fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    except OSError as e:
        raise Leesfout("ontbreekt" if e.errno == errno.ENOENT else "onleesbaar")
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise Leesfout("onleesbaar")
        data = bytearray()
        while len(data) <= grens:
            blok = os.read(fd, min(65536, grens + 1 - len(data)))
            if not blok:
                break
            data += blok
    except OSError:
        raise Leesfout("onleesbaar")
    finally:
        os.close(fd)
    if len(data) > grens:
        raise Leesfout("onleesbaar")
    return bytes(data)


def lees_obj(pad, grens=MAX_KLEIN):
    return parse_json(lees_bytes(pad, grens))


def lees_stdin():
    data = sys.stdin.buffer.read(MAX_STDIN + 1)
    if len(data) > MAX_STDIN:
        raise Invoerfout("stdin te groot")
    try:
        return parse_json(data)
    except Leesfout:
        raise Invoerfout("stdin is geen JSON-object")


def schrijf_atomair(pad, data):
    """Tijdelijk bestand in dezelfde map (O_EXCL, O_NOFOLLOW, 0600), fsync, os.replace. Een symlink als doel wordt geweigerd."""
    if os.path.islink(pad):
        raise Eigenfout("doel is een symlink")
    map_, naam = os.path.split(pad)
    tmp = os.path.join(map_, f".{naam}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, pad)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def schrijf_json(pad, d):
    schrijf_atomair(pad, json.dumps(d, ensure_ascii=False, allow_nan=False).encode("utf-8"))


def wis(pad):
    try:
        os.unlink(pad)
    except FileNotFoundError:
        pass


def echte_map(pad, fout=Registerfout, mag_ontbreken=False):
    """lstat: een beheerde map moet een echte map zijn. Geeft False als hij ontbreekt en dat mag."""
    try:
        st = os.lstat(pad)
    except FileNotFoundError:
        if mag_ontbreken:
            return False
        raise fout("map ontbreekt")
    if not stat.S_ISDIR(st.st_mode):
        raise fout("beheerde map is geen echte map")
    return True


def lijst(pad, mag_ontbreken=False, grens=MAX_MAP):
    """Geldige bestandsnamen (par. 2); andere namen worden genegeerd. Meer dan `grens`: Registerfout."""
    if not echte_map(pad, Registerfout, mag_ontbreken):
        return []
    namen, n = [], 0
    with os.scandir(pad) as it:
        for e in it:
            n += 1
            if n > MAX_SCAN:
                raise Registerfout("te veel ingangen")
            if BESTAND.fullmatch(e.name):
                namen.append(e.name)
                if len(namen) > grens:
                    raise Registerfout("te veel bestanden")
    return sorted(namen)


class Slot:
    """Eén lock per project: flock op .devloop/limiet-poort/lock, elke 50 ms opnieuw tot `wacht` seconden."""

    def __init__(self, pad, wacht):
        self.pad, self.wacht = pad, wacht

    def __enter__(self):
        fd = os.open(self.pad, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        try:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise Eigenfout("lock is geen gewoon bestand")
            eind = time.monotonic() + self.wacht
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except OSError as e:
                    if e.errno not in (errno.EAGAIN, errno.EACCES) or time.monotonic() >= eind:
                        raise Eigenfout("lock niet gekregen")
                    time.sleep(0.05)
        except BaseException:
            os.close(fd)
            raise
        self.fd = fd
        return self

    def __exit__(self, *a):
        os.close(self.fd)


# ---------------------------------------------------------------- processen (/proc)

def parse_stat(tekst):
    """(ouder-pid, starttijd) uit de tekst van /proc/<pid>/stat; de velden staan na de LAATSTE ')'."""
    velden = tekst[tekst.rindex(")") + 1:].split()
    return int(velden[1]), int(velden[19])


def proc_stat(pid):
    try:
        fd = os.open(f"{PROC}/{int(pid)}/stat", os.O_RDONLY)
        try:
            return parse_stat(os.read(fd, 8192).decode("utf-8", "replace"))
        finally:
            os.close(fd)
    except (OSError, ValueError, IndexError):
        return None


def proces_comm(pid):
    try:
        fd = os.open(f"{PROC}/{int(pid)}/comm", os.O_RDONLY)
        try:
            return os.read(fd, 256).decode("utf-8", "replace").strip()
        finally:
            os.close(fd)
    except (OSError, ValueError):
        return ""


def leeft(pid, start):
    s = proc_stat(pid)
    return s is not None and s[1] == start


def claude_proces():
    """(pid, pid_start) van het claude-proces: CLAUDE_PID als voorouder, anders de dichtstbijzijnde voorouder 'claude'."""
    keten, pid = [], os.getpid()
    for _ in range(64):
        s = proc_stat(pid)
        if s is None or s[0] <= 0:
            break
        pid = s[0]
        keten.append(pid)
    cp = os.environ.get("CLAUDE_PID", "")
    if cp.isascii() and cp.isdigit() and len(cp) <= 10 and int(cp) in keten:
        s = proc_stat(int(cp))
        if s is not None:
            return int(cp), s[1]
    for pid in keten:
        if proces_comm(pid) == "claude":
            s = proc_stat(pid)
            if s is not None:
                return pid, s[1]
    return None


# ---------------------------------------------------------------- instellingen en limietgegevens

def lees_instellingen():
    """(instellingen, geldig). Ongeldig: het hele bestand telt niet."""
    inst = dict(STANDAARD)
    try:
        d = lees_obj(os.path.join(devloop_map(), "limiet-poort.json"))
    except Leesfout as e:
        return inst, e.soort == "ontbreekt"
    for k, v in d.items():
        if k not in STANDAARD or not getal(v) or not BEREIK[k][0] <= v <= BEREIK[k][1]:
            return inst, False
    cand = dict(inst, **d)
    if cand["zacht_pct"] > cand["hard_pct"]:
        return inst, False
    return cand, True


def venster_ok(w):
    """Geldig venster -> opgeschoond dict, anders None (par. 4.2)."""
    if not isinstance(w, dict) or not getal(w.get("used_percentage")) or not getal(w.get("resets_at")):
        return None
    if w["used_percentage"] < 0:
        return None
    return {"used_percentage": min(w["used_percentage"], 100), "resets_at": w["resets_at"]}


def lees_limiet():
    """(gegevens, data) met gegevens in vers, verouderd, ontbreekt, onleesbaar."""
    try:
        d = lees_obj(os.path.join(devloop_map(), "limiet.json"))
    except Leesfout as e:
        return e.soort, None
    w = d.get("waarneemtijd")
    if d.get("versie") != 1 or not getal(w):
        return "onleesbaar", None
    for v in VENSTERS:
        if d.get(v) is not None and venster_ok(d.get(v)) is None:
            return "onleesbaar", None
    n = nu()
    if w > n + 60:  # een waarneemtijd in de toekomst houdt gegevens anders eeuwig vers
        return "onleesbaar", None
    return ("verouderd" if n - w > VERSHEID_S else "vers"), d


def limiet_met_wachten():
    """Wacht (vóór de lock) hoogstens WACHT_S op verse gegevens als het bestand ontbreekt of verouderd is."""
    t0 = time.monotonic()
    while True:
        g, d = lees_limiet()
        if g in ("vers", "onleesbaar") or time.monotonic() - t0 >= WACHT_S:
            return g, d
        time.sleep(0.5)


def stand_uit(gegevens, data, inst, n):
    """Par. 6.1 zonder het instellingenverhaal: dict met stand, reden, resets_at, vensters_hard, vensters."""
    if gegevens != "vers":
        melding = {"verouderd": "gegevens_verouderd", "ontbreekt": "gegevens_ontbreken",
                   "onleesbaar": "gegevens_onleesbaar"}[gegevens]
        return {"stand": "zacht", "reden": melding, "resets_at": None, "vensters_hard": [], "vensters": {}}
    vens = []
    for naam in VENSTERS:
        w = data.get(naam)
        if w is None or w["resets_at"] <= n:
            continue  # geen gegevens of voorbij resets_at: 0%
        p, r = w["used_percentage"], w["resets_at"]
        if p >= inst["hard_pct"] or (p >= inst["zacht_pct"] and r - n <= inst["reset_marge_s"]):
            st = "hard"
        elif p >= inst["zacht_pct"]:
            st = "zacht"
        else:
            st = "normaal"
        vens.append((naam, p, r, st))
    totaal = max((v[3] for v in vens), key=RANG.get, default="normaal")
    inn = [v for v in vens if v[3] == totaal]
    if totaal == "hard":
        resets, hard = max(v[2] for v in inn), [v[0] for v in inn]
    else:
        resets, hard = (min(v[2] for v in inn) if inn else None), []
    reden = None if totaal == "normaal" else ", ".join(f"{v[0]} {fmt(v[1])}%" for v in inn)
    return {"stand": totaal, "reden": reden, "resets_at": resets, "vensters_hard": hard,
            "vensters": {v[0]: v[1] for v in vens}}


def bepaal_stand(gegevens, data, n):
    """(stand-dict, meldingen, instellingen). Ongeldige instellingen: minstens zacht."""
    inst, geldig = lees_instellingen()
    s = stand_uit(gegevens, data, inst, n)
    meldingen = []
    if gegevens != "vers":
        meldingen.append(s["reden"])
    if not geldig:
        meldingen.append("instellingen_ongeldig")
        if RANG[s["stand"]] < RANG["zacht"]:
            s = {"stand": "zacht", "reden": "instellingen_ongeldig", "resets_at": None, "vensters_hard": [], "vensters": {}}
    return s, meldingen, inst


# ---------------------------------------------------------------- register

def geldig_agent(d, id_):
    return (d.get("versie") == 1 and d.get("agent_id") == id_ and tekst_ok(d.get("agent_type"), 128)
            and key_ok(d.get("key")) and d.get("soort") in SOORTEN and isinstance(d.get("vrijgesteld"), bool)
            and isinstance(d.get("onzeker"), bool) and (d.get("tool_use_id") is None or naam_ok(d.get("tool_use_id")))
            and getal(d.get("start")) and getal(d.get("gezien"))
            and (d.get("transcript") is None or tekst_ok(d.get("transcript"), 4096)))


def geldig_reservering(d, id_):
    return (d.get("versie") == 1 and d.get("tool_use_id") == id_ and d.get("tool_name") in TOOLS
            and (d.get("subagent_type") is None or tekst_ok(d.get("subagent_type"), 128)) and key_ok(d.get("key"))
            and d.get("soort") in SOORTEN and isinstance(d.get("vrijgesteld"), bool) and getal(d.get("tijd"))
            and (d.get("geclaimd_door") is None or naam_ok(d.get("geclaimd_door"))))


def geldig_merkteken(d):
    return (d.get("versie") == 1 and isinstance(d.get("key"), str) and JIRA_KEY.fullmatch(d["key"]) is not None
            and d.get("soort") in MERKTEKEN_SOORTEN and isinstance(d.get("pid"), int) and not isinstance(d.get("pid"), bool)
            and d["pid"] > 0 and isinstance(d.get("pid_start"), int) and not isinstance(d.get("pid_start"), bool)
            and getal(d.get("start")) and getal(d.get("hartslag"))
            and (d.get("verzoek_id") is None or tekst_ok(d.get("verzoek_id"), 64)))


def nieuw_item(type_, **kw):
    i = {"type": type_, "key": None, "soort": None, "agent_id": None, "pid": None, "verzoek_id": None, "start": None,
         "laatste_activiteit": None, "vrijgesteld": False, "reservering": type_ == "reservering", "dood": False,
         "onzeker": False, "plan": False, "levend": True, "geclaimd": False, "verlopen": False}
    i.update(kw)
    return i


def lees_stopinfo(P):
    try:
        d = lees_obj(P.stop, MAX_STOP)
    except Leesfout:
        return None
    if d.get("versie") != 1 or not getal(d.get("tijd")) or not isinstance(d.get("ids"), list):
        return None
    if not all(isinstance(x, str) for x in d["ids"]):
        return None
    return {"tijd": d["tijd"], "ids": set(d["ids"])}


def transcript_mtime(t):
    if not isinstance(t, str):
        return None
    try:
        st = os.lstat(t)
        return st.st_mtime if stat.S_ISREG(st.st_mode) else None
    except (OSError, ValueError):
        return None


def lees_register(P, n, grens_agent_s, strikt):
    """Alle items: agenten, reserveringen en merktekens. strikt: ontbrekende agents/ en reserveringen/ is een fout."""
    stop = lees_stopinfo(P)
    items = []
    for naam in lijst(P.agents, not strikt):
        id_ = naam[:-5]
        try:
            d = lees_obj(os.path.join(P.agents, naam))
        except Leesfout as e:
            if e.soort == "ontbreekt":
                continue
            items.append(nieuw_item("agent", agent_id=id_, soort="overig", onzeker=True, pad="limiet-poort/agents/" + naam))
            continue
        if not geldig_agent(d, id_):
            items.append(nieuw_item("agent", agent_id=id_, soort="overig", onzeker=True, pad="limiet-poort/agents/" + naam))
            continue
        laatste = max(x for x in (d["start"], d["gezien"], transcript_mtime(d.get("transcript"))) if x is not None)
        dood = (n - laatste > grens_agent_s and stop is not None and stop["tijd"] > laatste
                and id_ not in stop["ids"])
        items.append(nieuw_item("agent", key=d["key"], soort=d["soort"], agent_id=id_, start=d["start"],
                                laatste_activiteit=laatste, vrijgesteld=d["vrijgesteld"], dood=dood,
                                onzeker=d["onzeker"], plan=is_plan(d["key"]), levend=not dood))
    for naam in lijst(P.res, not strikt):
        id_ = naam[:-5]
        try:
            d = lees_obj(os.path.join(P.res, naam))
        except Leesfout as e:
            if e.soort == "ontbreekt":
                continue
            items.append(nieuw_item("reservering", soort="overig", onzeker=True, bestand=naam, pad="limiet-poort/reserveringen/" + naam))
            continue
        if not geldig_reservering(d, id_):
            items.append(nieuw_item("reservering", soort="overig", onzeker=True, bestand=naam, pad="limiet-poort/reserveringen/" + naam))
            continue
        geclaimd = d["geclaimd_door"] is not None
        verlopen = not geclaimd and d["tijd"] + RESERVERING_S < n
        items.append(nieuw_item("reservering", key=d["key"], soort=d["soort"], start=d["tijd"],
                                laatste_activiteit=d["tijd"], vrijgesteld=d["vrijgesteld"], plan=is_plan(d["key"]),
                                levend=not geclaimd and not verlopen, geclaimd=geclaimd, verlopen=verlopen,
                                bestand=naam, data=d, pad="limiet-poort/reserveringen/" + naam))
    for naam in lijst(P.lopend, True):
        try:
            d = lees_obj(os.path.join(P.lopend, naam))
        except Leesfout as e:
            if e.soort == "ontbreekt":
                continue
            items.append(nieuw_item("merkteken", onzeker=True, pad="lopend/" + naam))
            continue
        if not geldig_merkteken(d):
            items.append(nieuw_item("merkteken", onzeker=True, pad="lopend/" + naam))
            continue
        dood = not leeft(d["pid"], d["pid_start"]) or n - d["hartslag"] > GRENS_PROCES_S
        items.append(nieuw_item("merkteken", key=d["key"], soort=d["soort"], pid=d["pid"], verzoek_id=d["verzoek_id"],
                                start=d["start"], laatste_activiteit=d["hartslag"], dood=dood, levend=not dood))
    return items


def tellers(items):
    tel = [i for i in items if i["type"] != "merkteken" and i["levend"] and not i["vrijgesteld"]]
    bouw = (any(not i["plan"] for i in tel)
            or any(i["type"] == "merkteken" and i["levend"] and (i["soort"] in ("gates", "installatie") or i["onzeker"])
                   for i in items))
    return {"agents": len(tel), "planning": sum(1 for i in tel if i["plan"]),
            "reserveringen": sum(1 for i in items if i["type"] == "reservering" and i["levend"]), "bouw_of_test": bouw}


# ---------------------------------------------------------------- sessielock

def lees_sessie(P):
    """(status, data): status geen, onleesbaar of ok."""
    if not echte_map(P.devloop, Projectfout, True) or not echte_map(P.pdir, Registerfout, True):
        return "geen", None
    try:
        d = lees_obj(P.sessie)
    except Leesfout as e:
        return ("geen" if e.soort == "ontbreekt" else "onleesbaar"), None
    ok = (d.get("versie") == 1 and isinstance(d.get("pid"), int) and not isinstance(d.get("pid"), bool) and d["pid"] > 0
          and isinstance(d.get("pid_start"), int) and not isinstance(d.get("pid_start"), bool) and d["pid_start"] >= 0
          and getal(d.get("genomen")))
    return ("ok", d) if ok else ("onleesbaar", None)


def project_uit_omgeving():
    p = os.environ.get("CLAUDE_PROJECT_DIR")
    if not p or not os.path.isabs(p) or not os.path.isdir(p):
        return None
    return os.path.realpath(p)


def sessielock_reden(P, cp):
    """None als de lock van deze sessie is, anders de reden voor SESSIELOCK (par. 6.2)."""
    if P is None:
        return "geen_project"
    if cp is None:
        return "geen_claude_proces"
    try:
        echte_map(P.devloop, Projectfout)
        status, d = lees_sessie(P)
    except Projectfout:
        return "geen_project"
    if status == "geen":
        return "geen_lock"
    if status == "onleesbaar":
        return "onleesbaar"
    return None if (d["pid"], d["pid_start"]) == cp else "andere_sessie"


# ---------------------------------------------------------------- hook

def eerste_woord_key(tekst):
    if not isinstance(tekst, str):
        return None
    w = tekst.split(None, 1)
    if not w or len(w[0]) > 32:
        return None
    return w[0] if (JIRA_KEY.fullmatch(w[0]) or PLAN_KEY.fullmatch(w[0])) else None


def aanroep_key(tool, ti):
    if tool == "SendMessage":
        tekst = next((ti[v] for v in BERICHT_VELDEN if isinstance(ti.get(v), str)), None)
    else:
        tekst = ti.get("description")
    return eerste_woord_key(tekst)


def beslis(stand, items, key, agt32):
    """(toegestaan, regel). Par. 6.3."""
    t = tellers(items)
    vrij_levend = any(i["levend"] and i["vrijgesteld"] for i in items if i["type"] != "merkteken")
    vrijgesteld = agt32 and not vrij_levend
    if stand["stand"] == "hard":
        if vrijgesteld:
            return True, None
        r = stand["resets_at"]
        return False, (f"LIMIET-HARD resets_at={epoch(r)} lokaal={lokaal(r) or 'onbekend'} "
                       f"vensters={','.join(stand['vensters_hard'])}")
    if vrijgesteld:
        return True, None
    reden = None
    if stand["stand"] == "zacht" and t["agents"] >= 1:
        reden = "een_tegelijk"
    elif is_plan(key) and t["planning"] >= (PLAN_MAX_BOUW if t["bouw_of_test"] else PLAN_MAX_STIL):
        reden = "planningsagents"
    if reden:
        return False, f"LIMIET-ZACHT reden={reden} lopend={t['agents']} planning={t['planning']}"
    return True, None


def cmd_hook(argv):
    try:
        if len(argv) != 1:
            raise Invoerfout("extra argumenten")
        d = lees_stdin()
        ev = d.get("hook_event_name")
        if ev == "SessionStart":
            return 0
        if ev != "PreToolUse":
            raise Invoerfout("hook_event_name")
        tool = d.get("tool_name")
        if tool not in TOOLS:
            return 0
        tuid = d.get("tool_use_id")
        if not naam_ok(tuid):
            raise Invoerfout("tool_use_id")
        ti = d.get("tool_input")
        ti = ti if isinstance(ti, dict) else {}
        project = project_uit_omgeving()
        P = paden(project) if project else None
        reden = sessielock_reden(P, claude_proces() if P else None)
        if reden:
            return weiger(f"SESSIELOCK reden={reden}")
        gegevens, data = limiet_met_wachten()
        stand, _, inst = bepaal_stand(gegevens, data, nu())
        typ = ti.get("subagent_type") if tekst_ok(ti.get("subagent_type"), 128) else None
        key = aanroep_key(tool, ti)
        desc = ti.get("description")
        agt32 = (tool == "Agent" and typ == "devloop:backlog-manager" and isinstance(desc, str)
                 and "[devloop:schrijver]" in desc and ti.get("run_in_background") is not True)
        with Slot(P.lock, 2):
            n = nu()
            items = lees_register(P, n, inst["grens_agent_s"], True)
            for i in items:
                if i["type"] == "reservering" and i["verlopen"]:
                    wis(os.path.join(P.res, i["bestand"]))
            ok, regel = beslis(stand, items, key, agt32)
            if not ok:
                return weiger(regel)
            schrijf_json(os.path.join(P.res, tuid + ".json"),
                         {"versie": 1, "tool_use_id": tuid, "tool_name": tool, "subagent_type": typ, "key": key,
                          "soort": SOORT.get(typ, "overig"),
                          "vrijgesteld": agt32 and not any(i["levend"] and i["vrijgesteld"] for i in items
                                                           if i["type"] != "merkteken"),
                          "tijd": n, "geclaimd_door": None})
        return 0
    except Exception as e:  # fail-closed (K-8): een eigen fout is een weigering zonder code
        return weiger(f"limiet-poort: interne fout {type(e).__name__}")


def weiger(regel):
    sys.stderr.write(regel + "\n")
    return 2


# ---------------------------------------------------------------- start en stop (fail-open)

def log_fout(P, opdracht, reden):
    try:
        echte_map(P.devloop, Projectfout)
        echte_map(P.pdir)
        vlaggen = os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK
        fd = os.open(P.fouten, vlaggen, 0o600)
        regel = (json.dumps({"tijd": nu(), "opdracht": opdracht, "fout": str(reden)[:200]}) + "\n").encode()
        st = os.fstat(fd)
        if stat.S_ISREG(st.st_mode) and st.st_size + len(regel) > MAX_KLEIN:  # roteren: .1 overschrijft de vorige
            os.close(fd)
            os.replace(P.fouten, P.fouten + ".1")
            fd = os.open(P.fouten, vlaggen, 0o600)
            st = os.fstat(fd)
        try:
            if stat.S_ISREG(st.st_mode):
                os.write(fd, regel)
        finally:
            os.close(fd)
    except Exception:
        pass


def hookgebeurtenis(argv, opdracht, f):
    """start en stop: altijd exit 0, stdout leeg; een fout komt in fouten.jsonl."""
    P = None
    try:
        project = project_uit_omgeving()
        if project is None or len(argv) != 1:
            return 0
        P = paden(project)
        f(P, lees_stdin())
    except Exception as e:
        if P is not None:
            log_fout(P, opdracht, str(e) if isinstance(e, Eigenfout) and type(e) is Eigenfout else type(e).__name__)
    return 0


def beheerde_mappen(P):
    echte_map(P.devloop, Projectfout)
    for pad in (P.pdir, P.agents, P.res):
        echte_map(pad)


def verwerk_start(P, d):
    ev = d.get("hook_event_name")
    if ev == "SubagentStart":
        typ = d.get("agent_type")
        if typ is None or typ == "":
            return  # interne agent (BP-12)
        if not tekst_ok(typ, 128):
            raise Eigenfout("agent_type")
        aid = d.get("agent_id")
        if not naam_ok(aid):
            raise Eigenfout("agent_id")
        beheerde_mappen(P)
        n = nu()
        with Slot(P.lock, 5):
            pad = os.path.join(P.agents, aid + ".json")
            try:
                a = lees_obj(pad)
            except Leesfout as e:
                if e.soort != "ontbreekt":
                    return  # corrupt bestand blijft staan
                a = None
            if a is not None:
                if geldig_agent(a, aid):
                    a["gezien"] = n
                    schrijf_json(pad, a)
                return
            key, vrij, tuid, onzeker, claim = None, False, None, False, None
            kand = []
            for naam in lijst(P.res):
                try:
                    r = lees_obj(os.path.join(P.res, naam))
                except Leesfout:
                    continue
                if geldig_reservering(r, naam[:-5]) and r["geclaimd_door"] is None and r["tijd"] + RESERVERING_S >= n:
                    kand.append(r)
            # kandidaten: Agent-reserveringen van hetzelfde type plus alle SendMessage- en Workflow-reserveringen;
            # alleen claimen bij precies één, anders onzeker (O1)
            groep = [r for r in kand if r["tool_name"] != "Agent" or r["subagent_type"] == typ]
            if len(groep) == 1:
                claim = groep[0]
                key, vrij, tuid = claim["key"], claim["vrijgesteld"], claim["tool_use_id"]
            elif len(groep) >= 2:
                onzeker = True
            tr = d.get("agent_transcript_path")
            schrijf_json(pad, {"versie": 1, "agent_id": aid, "agent_type": typ, "key": key, "soort": SOORT.get(typ, "overig"),
                               "vrijgesteld": vrij, "onzeker": onzeker, "tool_use_id": tuid, "start": n, "gezien": n,
                               "transcript": transcript_ok(tr)})
            if claim is not None:
                claim["geclaimd_door"] = aid
                schrijf_json(os.path.join(P.res, tuid + ".json"), claim)
    elif ev == "PostToolUse" and d.get("tool_name") == "Agent":
        tuid = d.get("tool_use_id")
        resp = d.get("tool_response")
        aid = next((resp[v] for v in AGENT_ID_VELDEN if isinstance(resp, dict) and naam_ok(resp.get(v))), None)
        if not naam_ok(tuid) or aid is None:
            return
        beheerde_mappen(P)
        with Slot(P.lock, 5):
            rpad = os.path.join(P.res, tuid + ".json")
            apad = os.path.join(P.agents, aid + ".json")
            try:
                r, a = lees_obj(rpad), lees_obj(apad)
            except Leesfout:
                return
            if not geldig_reservering(r, tuid) or not geldig_agent(a, aid):
                return
            a.update(key=r["key"], vrijgesteld=r["vrijgesteld"], tool_use_id=tuid, onzeker=False)
            schrijf_json(apad, a)
            wis(rpad)


def transcript_ok(t):
    """Alleen een gewoon bestand onder <pw_dir>/.claude/ zonder symlink in het pad (BP-6)."""
    if not isinstance(t, str) or len(t) > 4096 or "\0" in t:
        return None
    basis = os.path.join(os.path.dirname(os.path.dirname(devloop_map())), ".claude")
    if not t.startswith(basis + os.sep) or os.path.normpath(t) != t:
        return None
    if os.path.realpath(t) != os.path.realpath(basis) + t[len(basis):]:
        return None
    return t if transcript_mtime(t) is not None else None


def verwerk_stop(P, d):
    ev = d.get("hook_event_name")
    if ev == "SubagentStop":
        aid = d.get("agent_id")
        if not naam_ok(aid):
            raise Eigenfout("agent_id")
        beheerde_mappen(P)
        with Slot(P.lock, 5):
            wis(os.path.join(P.agents, aid + ".json"))
            for naam in lijst(P.res):
                try:
                    r = lees_obj(os.path.join(P.res, naam))
                except Leesfout:
                    continue
                if r.get("geclaimd_door") == aid:
                    wis(os.path.join(P.res, naam))
    elif ev == "Stop":
        bt = d.get("background_tasks")
        if not isinstance(bt, list) or len(bt) > MAX_INGANGEN:
            raise Eigenfout("background_tasks")
        ids = []
        for ing in bt:
            if isinstance(ing, dict):
                ids += [ing[k] for k in ("id", "agent_id", "task_id") if tekst_ok(ing.get(k), 128)]
        beheerde_mappen(P)
        status, sd = lees_sessie(P)
        if status != "ok" or (sd["pid"], sd["pid_start"]) != claude_proces():
            return  # alleen de houder van de sessielock schrijft stop.json (P3-3)
        schrijf_json(P.stop, {"versie": 1, "tijd": nu(), "ids": ids})


# ---------------------------------------------------------------- statusline

def cmd_statusline(argv):
    try:
        if len(argv) != 1:
            raise Invoerfout("extra argumenten")
        d = lees_stdin()
        if "rate_limits" not in d:
            print("limiet: geen gegevens")
            return 0
        rl = d["rate_limits"]
        if not isinstance(rl, dict):
            print("limiet: ongeldige gegevens")
            return 0
        data = {"versie": 1, "waarneemtijd": nu()}
        for v in VENSTERS:
            if v not in rl:
                data[v] = None
            else:
                data[v] = venster_ok(rl[v])
                if data[v] is None:
                    print("limiet: ongeldige gegevens")
                    return 0
        schrijf_json(os.path.join(devloop_map(), "limiet.json"), data)
        stand, _, _ = bepaal_stand("vers", data, data["waarneemtijd"])

        def deel(v):
            w = data[v]
            return "–" if w is None else fmt(0 if w["resets_at"] <= data["waarneemtijd"] else w["used_percentage"]) + "%"
        print(f"limiet: {stand['stand']} · 5u {deel('five_hour')} · week {deel('seven_day')}")
    except Exception:
        print("limiet: fout")
    return 0


# ---------------------------------------------------------------- sessie en stand (JSON)

def uit_json(res, code):
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return code


def cmd_sessie():
    cp = claude_proces()
    if cp is None:
        return {"opdracht": "sessie", "uitkomst": "geen_claude_proces", "uitslag": "FOUT"}, 2
    P = paden(os.getcwd())
    echte_map(P.devloop, Projectfout)
    for pad in (P.pdir, P.agents, P.res):
        if not echte_map(pad, Registerfout, True):
            os.mkdir(pad, 0o700)
    with Slot(P.lock, 5):
        status, d = lees_sessie(P)
        if status == "onleesbaar":
            return {"opdracht": "sessie", "uitkomst": "sessie_onleesbaar", "uitslag": "FOUT"}, 2
        if status == "ok":
            if (d["pid"], d["pid_start"]) == cp:
                return {"opdracht": "sessie", "uitkomst": "al_genomen", "uitslag": "GROEN", "pid": cp[0]}, 0
            if leeft(d["pid"], d["pid_start"]):
                return {"opdracht": "sessie", "uitkomst": "bezet", "uitslag": "ROOD", "pid": d["pid"]}, 1
        for pad in (P.agents, P.res):
            for naam in lijst(pad, grens=MAX_SCAN):
                wis(os.path.join(pad, naam))
        wis(P.stop)
        schrijf_json(P.sessie, {"versie": 1, "pid": cp[0], "pid_start": cp[1], "genomen": nu()})
    return {"opdracht": "sessie", "uitkomst": "genomen", "uitslag": "GROEN", "pid": cp[0]}, 0


def teller_fouten(P, genomen):
    for pad in (P.fouten, P.fouten + ".1"):  # elk hoogstens 64 KB plus een regel
        try:
            for r in lees_bytes(pad, 2 * MAX_KLEIN).decode("utf-8").splitlines():
                d = json.loads(r)
                if isinstance(d, dict) and getal(d.get("tijd")) and d["tijd"] > genomen:
                    return True
        except (Leesfout, ValueError, RecursionError):
            pass
    return False


def cmd_stand():
    P = paden(os.getcwd())
    echte_map(P.devloop, Projectfout)
    n = nu()
    gegevens, data = lees_limiet()
    s, meldingen, inst = bepaal_stand(gegevens, data, n)
    items = lees_register(P, n, inst["grens_agent_s"], False)
    status, sd = lees_sessie(P)
    cp = claude_proces()
    if status == "ok":
        status = ("dood" if not leeft(sd["pid"], sd["pid_start"]) else
                  "eigen" if cp == (sd["pid"], sd["pid_start"]) else "ander")
    if teller_fouten(P, sd["genomen"] if sd else 0):
        meldingen.append("teller_fouten")
    t = tellers(items)
    lopend = [{k: i[k] for k in ("key", "soort", "agent_id", "pid", "verzoek_id", "start", "laatste_activiteit",
                                 "vrijgesteld", "reservering", "dood", "onzeker")}
              | ({"bestand": i.get("pad") or f"limiet-poort/agents/{i['agent_id']}.json"} if i["onzeker"] and (i.get("pad") or i["agent_id"]) else {}) for i in items if not i["geclaimd"] and not i["verlopen"]]
    r = s["resets_at"]
    return {"opdracht": "stand", "uitkomst": s["stand"], "uitslag": "GROEN", "stand": s["stand"], "reden": s["reden"],
            "resets_at": r, "resets_at_lokaal": lokaal(r) if r is not None else None, "vensters_hard": s["vensters_hard"],
            "gegevens": gegevens, "waarneemtijd": data["waarneemtijd"] if data else None, "meldingen": meldingen,
            "sessielock": {"status": status, "pid": sd["pid"] if sd else None},
            "tellers": {k: t[k] for k in ("agents", "planning", "reserveringen")}, "lopend": lopend}, 0


def cmd_json(opdracht, argv, f):
    try:
        if len(argv) != 1:
            raise Invoerfout("geen argumenten toegestaan")
        res, code = f()
    except Invoerfout as e:
        res, code = {"opdracht": opdracht, "uitkomst": "invoerfout", "uitslag": "FOUT", "reden": str(e)}, 2
    except Registerfout as e:
        res, code = {"opdracht": opdracht, "uitkomst": "register_onleesbaar", "uitslag": "FOUT", "reden": str(e)}, 2
    except Projectfout as e:
        res, code = {"opdracht": opdracht, "uitkomst": "project_ongeldig", "uitslag": "FOUT", "reden": str(e)}, 2
    except Exception as e:  # vangnet: altijd JSON, alleen het type van de fout
        res, code = {"opdracht": opdracht, "uitkomst": "interne_fout", "uitslag": "FOUT", "reden": type(e).__name__}, 2
    return uit_json(res, code)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    opdracht = argv[0] if argv else None
    if opdracht == "hook":
        code = cmd_hook(argv)
    elif opdracht == "start":
        code = hookgebeurtenis(argv, "start", verwerk_start)
    elif opdracht == "stop":
        code = hookgebeurtenis(argv, "stop", verwerk_stop)
    elif opdracht == "statusline":
        code = cmd_statusline(argv)
    elif opdracht in ("sessie", "stand"):
        code = cmd_json(opdracht, argv, cmd_sessie if opdracht == "sessie" else cmd_stand)
    else:
        code = uit_json({"opdracht": None, "uitkomst": "invoerfout", "uitslag": "FOUT",
                         "reden": "geef een opdracht: statusline, hook, start, stop, sessie of stand"}, 2)
    sys.stdout.flush()
    sys.exit(code)


if __name__ == "__main__":
    main()
