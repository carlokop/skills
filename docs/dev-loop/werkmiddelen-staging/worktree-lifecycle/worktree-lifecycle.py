#!/usr/bin/env python3
"""worktree-lifecycle (CONCEPT, niet geinstalleerd). Zie README.md.
Bron: WIJZIGINGEN-CHG-214-216-SPEC.md v0.3 par. 1 en 2 (CHG-214, CHG-215, CHG-216; ADR-008).

Alleen standaardbibliotheek; git en de pakketbeheerders alleen als proces zonder shell; geen netwerk door dit script.
Opdrachten: featurebranch, maak-plan, maak-integratie, verzet, maak-taak, maak-feature, installeer, opruim,
controleer, ignore-voorstel. Het script voert nooit een databasecommando uit en doet nooit een `git fetch` of push.
Uitvoer: JSON op stdout. Exitcode 0 = OK, 1 = geweigerd of mislukt, 2 = invoerfout of FOUT, 3 = infrastructuur (installeer).
"""
import argparse
import fcntl
import hashlib
import json
import os
import pwd
import re
import shutil
import signal
import socket
import stat
import subprocess
import sys
import time

# git in een repo van de bouwer: geen core.fsmonitor, geen hooks (ook geen post-checkout), geen optionele locks (G-1)
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
# repo-eigen config die code laat draaien of verkeer omleidt; filter.* draait bij `git status` en bij een checkout
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|include\.path|includeif\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|vcs|push|mirror))$")

# constanten die de tests via de wrapper vervangen (nooit via omgeving of argv)
GIT_TIMEOUT_S = 120
REGISTER_WACHT_S = 5
WACHT_STAP = 60         # G-9: wachten in stappen, zodat de hartslag doorloopt

MAX_BESTAND = 64 * 1024
MAX_BRIEF = 256 * 1024
MAX_INGANGEN = 20000
MAX_LIJST = 200
MAX_REGELS = 50
MAX_PROJECTEN = 20
MAX_PAKKETTEN = 50
OVERSLAAN = {".git", "node_modules", ".worktrees", "bin", "obj"}
OMGEVING_BEHOUD = ("PATH", "HOME", "LANG", "LC_ALL", "TERM", "TMPDIR", "DOTNET_ROOT", "DOTNET_CLI_HOME", "NUGET_PACKAGES")
MIN_AANTAL = 14  # 5 + 5 (maxima ASM-238) + 2 (integratie en feature) + marge 2 (ASM-254)

NAAM = r"[A-Za-z0-9][A-Za-z0-9._/-]*"
JIRA = r"[A-Z][A-Z0-9]+-[0-9]+"
SLICE = r"[A-Za-z0-9][A-Za-z0-9._-]{0,39}"
PREFIX = r"[A-Za-z0-9][A-Za-z0-9._/-]{0,39}"
WORKTREES = ".worktrees"
DEVLOOP = ".devloop"


class Geweigerd(Exception):
    """Exit 1. `uitslag` is GEWEIGERD of MISLUKT."""
    def __init__(self, uitkomst, reden, uitslag="GEWEIGERD", **extra):
        super().__init__(reden)
        self.uitkomst, self.reden, self.uitslag, self.extra = uitkomst, reden, uitslag, extra


class Invoerfout(Exception):
    """Exit 2, uitkomst invoerfout (uitslag GEWEIGERD, bij installeer FOUT)."""


class Fout(Exception):
    """Exit 2, uitslag FOUT met een eigen uitkomst."""
    def __init__(self, uitkomst, reden=""):
        super().__init__(reden)
        self.uitkomst, self.reden = uitkomst, reden


class Gestopt(BaseException):
    pass


# ---------------------------------------------------------------- git en namen

def git(cwd, *args):
    """(returncode, stdout, stderr). Time-out per aanroep, behalve bij het schrijven van een hele werkmap."""
    lang = args[:2] == ("worktree", "add") or ("checkout" in args and "--detach" in args)
    try:
        r = subprocess.run([*GIT_VEILIG, *args], cwd=cwd, capture_output=True, text=True, errors="replace",
                           timeout=None if lang else GIT_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        raise Fout("git_timeout", "git duurde te lang")
    return r.returncode, r.stdout.rstrip("\n"), r.stderr.strip()


def geldige_naam(n):
    return (isinstance(n, str) and len(n) <= 100 and bool(re.fullmatch(NAAM, n)) and ".." not in n
            and not n.endswith(("/", ".lock", ".")))


def eis_naam(n, wat):
    if not geldige_naam(n):
        raise Invoerfout(f"ongeldige {wat} (geen '-' vooraan, geen '..')")
    return n


def eis_jira(n, wat):
    if not (isinstance(n, str) and len(n) <= 32 and re.fullmatch(JIRA, n)):
        raise Invoerfout(f"ongeldige {wat}: verwacht een Jira-key")
    return n


def eis_sha(n):
    if not (isinstance(n, str) and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", n)):
        raise Invoerfout("--sha moet 40 (sha1) of 64 (sha256) hexadecimale tekens (kleine letters) zijn")
    return n


def risico_config(cwd):
    """Sleutels in de lokale of worktree-config die uitvoerbaar of omleidend zijn, ook remote.*.url met '::' (ext::)."""
    rc, o, _ = git(cwd, "config", "--list", "--show-scope")
    gevonden = []
    for regel in o.splitlines() if rc == 0 else []:
        scope, _, rest = regel.partition("\t")
        sleutel, _, waarde = rest.partition("=")
        if scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.(url|pushurl)", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def weiger_bij_risico(cwd):
    risico = risico_config(cwd)
    if risico:
        raise Geweigerd("riskante_config", "de config van de repo bevat instellingen die code laten draaien of verkeer omleiden",
                        sleutels=risico)


def default_branch(repo, opgegeven):
    if opgegeven:
        return opgegeven
    rc, o, _ = git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if rc == 0 and o:
        return o.split("/", 1)[1]
    for naam in ("main", "master"):
        if git(repo, "rev-parse", "--verify", "-q", "refs/heads/" + naam)[0] == 0:
            return naam
    raise Geweigerd("default_onbekend", "default branch niet te bepalen; geef --default")


def lokaal(repo, branch):
    rc, o, _ = git(repo, "rev-parse", "--verify", "-q", f"refs/heads/{branch}^{{commit}}")
    return o if rc == 0 else None


def remote_ref(repo, naam):
    rc, o, _ = git(repo, "rev-parse", "--verify", "-q", f"refs/remotes/origin/{naam}^{{commit}}")
    return o if rc == 0 else None


# ---------------------------------------------------------------- worktrees

def lijst_worktrees(repo):
    rc, o, e = git(repo, "worktree", "list", "--porcelain")
    if rc != 0:
        raise Fout("git_fout", e[:200])
    wl, cur = [], None
    for r in o.splitlines() + [""]:
        if r.startswith("worktree "):
            cur = {"pad": os.path.realpath(r[9:]), "head": None, "branch": None, "losgekoppeld": False}
        elif cur is not None and r.startswith("HEAD "):
            cur["head"] = r[5:]
        elif cur is not None and r.startswith("branch refs/heads/"):
            cur["branch"] = r[18:]
        elif cur is not None and r == "detached":
            cur["losgekoppeld"] = True
        elif r == "" and cur is not None:
            wl.append(cur)
            cur = None
    if len(wl) > MAX_LIJST:
        raise Fout("te_veel_worktrees", f"meer dan {MAX_LIJST} worktrees")
    return wl


def hoofd(repo):
    """(echt pad van de hoofdworktree, worktreelijst). --repo moet de hoofdworktree zijn (G-4)."""
    r = os.path.realpath(repo)
    if not os.path.isdir(r):
        raise Invoerfout("--repo bestaat niet")
    wl = lijst_worktrees(r)
    if not wl or wl[0]["pad"] != r:
        raise Invoerfout("--repo is niet de hoofdworktree")
    return r, wl


def beheerd(H, pad, wortel, fout=None):
    """Een pad onder <H>/<wortel>: via commonpath, en elke map vanaf <wortel> is geen symlink (G-4)."""
    fout = fout or (lambda r: Fout("pad_ongeldig", r))
    root = os.path.join(H, wortel)
    p = os.path.abspath(pad)
    if os.path.commonpath([p, root]) != root:
        raise Invoerfout(f"pad ligt niet onder {wortel}/")
    cur = root
    for d in [""] + ([] if p == root else os.path.relpath(p, root).split(os.sep)):
        cur = os.path.join(cur, d) if d else cur
        try:
            if stat.S_ISLNK(os.lstat(cur).st_mode):
                raise fout(f"{cur} is een symlink")
        except FileNotFoundError:
            break
    if os.path.lexists(p) and os.path.commonpath([os.path.realpath(p), os.path.realpath(root)]) != os.path.realpath(root):
        raise fout("pad valt buiten de beheerde map")
    return p


def zorg_map(H, pad, wortel):
    """Maakt de ontbrekende mappen onder <H>/<wortel> aan (0700, os.mkdir), na de symlinkcontrole."""
    p = beheerd(H, pad, wortel)
    cur = os.path.join(H, wortel)
    for d in [""] + ([] if p == cur else os.path.relpath(p, cur).split(os.sep)):
        cur = os.path.join(cur, d) if d else cur
        try:
            st = os.lstat(cur)
        except FileNotFoundError:
            try:
                os.mkdir(cur, 0o700)
            except FileExistsError:
                pass
            except OSError as e:
                raise Fout("map_niet_te_maken", f"{cur}: {e.strerror}")
            continue
        if not stat.S_ISDIR(st.st_mode):
            raise Fout("pad_ongeldig", f"{cur} is geen echte map")
    return p


def lees_bestand(pad, grens):
    """Een gewoon bestand (geen symlink, geen FIFO), strikt UTF-8, hoogstens `grens` bytes (G-3)."""
    try:
        fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    except (OSError, ValueError) as e:
        raise Invoerfout(f"kan {os.path.basename(pad)} niet lezen: {getattr(e, 'strerror', None) or e}")
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise Invoerfout(f"{os.path.basename(pad)} is geen gewoon bestand")
        data = bytearray()
        while len(data) <= grens:
            blok = os.read(fd, min(65536, grens + 1 - len(data)))
            if not blok:
                break
            data += blok
    except OSError as e:
        raise Invoerfout(f"kan {os.path.basename(pad)} niet lezen: {e.strerror}")
    finally:
        os.close(fd)
    if len(data) > grens:
        raise Invoerfout(f"{os.path.basename(pad)} is groter dan {grens} bytes")
    try:
        return bytes(data).decode("utf-8")
    except UnicodeDecodeError:
        raise Invoerfout(f"{os.path.basename(pad)} is geen geldige UTF-8")


def lees_json_object(pad, grens=MAX_BESTAND):
    try:
        d = json.loads(lees_bestand(pad, grens))
    except (ValueError, RecursionError):
        raise Invoerfout(f"{os.path.basename(pad)} is geen geldige JSON")
    if not isinstance(d, dict):
        raise Invoerfout(f"{os.path.basename(pad)} is geen JSON-object")
    return d


def schrijf_bestand(pad, data, modus=0o600):
    """Tijdelijk bestand in dezelfde map (O_EXCL, O_NOFOLLOW), fsync, os.replace. Een doel dat een symlink is: weigeren (G-5)."""
    if os.path.islink(pad):
        raise Fout("symlink_doel", f"{os.path.basename(pad)} is een symlink")
    mapnaam, naam = os.path.split(pad)
    tmp = os.path.join(mapnaam, f".{naam}.{os.getpid()}.tmp")
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, modus)
    except OSError as e:
        raise Fout("schrijffout", f"{naam}: {e.strerror}")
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


# ---------------------------------------------------------------- omgeving uit de allowlist (par. 2.4)

def devloop_map():
    return os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".config", "devloop")


WEIGER_EXACT = {"PATH", "HOME", "SHELL", "USER", "LANG", "TERM", "TMPDIR", "CI", "ENV", "IFS", "PROMPT_COMMAND"}
WEIGER_VOOR = ("LC_", "LD_", "DYLD_", "PYTHON", "NODE_", "NPM_", "DOTNET_", "NUGET_", "GIT_", "SSH_", "GH_", "GITHUB_",
               "ANTHROPIC_", "CLAUDE_", "BASH_")
PLAATS = re.compile(r"\{(?:id|basis|basis\+([1-9][0-9]{0,4}))\}")
LETTERS = re.compile(r"[A-Za-z0-9_.:/@=;-]*")


def ongeldig(reden):
    return Geweigerd("omgeving_ongeldig", reden)


def valideer_omgeving(o):
    if not isinstance(o, dict) or set(o) != {"basis", "stap", "aantal", "variabelen"}:
        raise ongeldig("omgeving moet precies basis, stap, aantal en variabelen hebben")
    for k in ("basis", "stap", "aantal"):
        if type(o[k]) is not int:
            raise ongeldig(f"{k} moet een geheel getal zijn")
    basis, stap, aantal, var = o["basis"], o["stap"], o["aantal"], o["variabelen"]
    if not (1024 <= basis <= 65000 and 2 <= stap <= 100 and 1 <= aantal <= 200 and basis + stap * aantal <= 65535):
        raise ongeldig("basis 1024..65000, stap 2..100, aantal 1..200 en basis + stap x aantal <= 65535")
    if not isinstance(var, dict) or len(var) > 50:
        raise ongeldig("variabelen: een object met hoogstens 50 namen")
    for naam, w in var.items():
        if not (isinstance(naam, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}", naam)):
            raise ongeldig(f"ongeldige variabelenaam: {str(naam)[:40]!r}")
        hoofd_naam = naam.upper()
        if hoofd_naam in WEIGER_EXACT or hoofd_naam.startswith(WEIGER_VOOR) or hoofd_naam.endswith("_OPTIONS"):
            raise ongeldig(f"variabelenaam niet toegestaan: {naam}")
        if not isinstance(w, str) or len(w) > 200:
            raise ongeldig(f"ongeldige waarde voor {naam}")
        for m in PLAATS.finditer(w):
            if m.group(1) and not 1 <= int(m.group(1)) < stap:
                raise ongeldig(f"plaatshouder buiten de stap in {naam}")
        if not LETTERS.fullmatch(PLAATS.sub("", w)):
            raise ongeldig(f"teken niet toegestaan in de waarde van {naam}")
    return o


def lees_omgeving(H):
    """De sleutel `omgeving` uit allowlist-<project>.json; pad en naam volgens de regels van de gate-runner (G-13)."""
    try:
        map_ = os.path.realpath(devloop_map())
    except KeyError as e:
        raise Fout("geen_home", f"geen passwd-regel voor deze gebruiker: {e}")
    echt = os.path.realpath(os.path.join(map_, f"allowlist-{os.path.basename(H)}.json"))
    if os.path.commonpath([echt, map_]) != map_:
        raise Geweigerd("allowlist_geweigerd", f"allowlist ligt niet onder {map_}")
    if os.path.basename(echt) != f"allowlist-{os.path.basename(H)}.json":
        raise Geweigerd("allowlist_geweigerd", f"allowlist moet allowlist-{os.path.basename(H)}.json heten")
    try:
        d = lees_json_object(echt)
    except Invoerfout as e:
        raise ongeldig(str(e))
    if "omgeving" not in d:
        raise ongeldig("de allowlist heeft geen sleutel omgeving")
    o = valideer_omgeving(d["omgeving"])
    if o["aantal"] < MIN_AANTAL:
        raise Geweigerd("te_weinig_poortblokken", f"aantal moet minstens {MIN_AANTAL} zijn (5 + 5 + 2 + marge 2)")
    return o


def invullen(w, id_, basis):
    return PLAATS.sub(lambda m: id_ if m.group(0) == "{id}" else str(basis + (int(m.group(1)) if m.group(1) else 0)), w)


def poort_vrij(p):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", p))
        return True
    except OSError:
        return False
    finally:
        s.close()


SOORTEN = {"taak", "integratie", "feature"}


class Register:
    """<H>/.devloop/poortblokken.json onder flock op poortblokken.lock (par. 2.4)."""

    def __init__(self, H):
        self.H = H
        self.dir = os.path.join(H, DEVLOOP)
        self.pad = os.path.join(self.dir, "poortblokken.json")
        self.fd = None
        self.blokken = {}

    def __enter__(self):
        zorg_map(self.H, self.dir, DEVLOOP)
        try:
            self.fd = os.open(os.path.join(self.dir, "poortblokken.lock"), os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        except OSError as e:
            raise Fout("register_fout", f"lockbestand: {e.strerror}")
        eind = time.time() + REGISTER_WACHT_S
        try:
            while True:
                try:
                    fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.time() >= eind:
                        raise Fout("register_bezet", "een ander proces houdt het register vast")
                    time.sleep(0.1)
            self.lees()
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None

    def lees(self):
        if not os.path.lexists(self.pad):
            self.blokken = {}
            return
        try:
            d = lees_json_object(self.pad)
        except Invoerfout as e:
            raise Fout("register_ongeldig", str(e))
        b = d.get("blokken")
        if type(d.get("versie")) is not int or d["versie"] != 1 or not isinstance(b, dict):
            raise Fout("register_ongeldig", "versie 1 met een object blokken verwacht")
        namen = set()
        for k, v in b.items():
            if not (isinstance(k, str) and k.isascii() and k.isdecimal() and len(k) <= 5) or not isinstance(v, dict):
                raise Fout("register_ongeldig", "ongeldige blokindex")
            if not (isinstance(v.get("naam"), str) and isinstance(v.get("key"), str) and v.get("soort") in SOORTEN
                    and isinstance(v.get("sinds"), (int, float)) and not isinstance(v.get("sinds"), bool)):
                raise Fout("register_ongeldig", "ongeldig blok")
            if v["naam"] in namen:
                raise Fout("register_ongeldig", "dubbele naam")
            namen.add(v["naam"])
        self.blokken = b

    def schrijf(self):
        schrijf_bestand(self.pad, json.dumps({"versie": 1, "blokken": self.blokken}, ensure_ascii=False, indent=2).encode())

    def index_van(self, naam):
        return next((k for k, v in self.blokken.items() if v["naam"] == naam), None)

    def kies(self, naam, omg):
        """(index, overgeslagen). Bestaat de naam al: hetzelfde blok. Anders het laagste vrije blok met bindbare poorten."""
        i = self.index_van(naam)
        if i is not None:
            return int(i), []
        offsets = {0} | {int(m.group(1)) for w in omg["variabelen"].values() for m in PLAATS.finditer(w) if m.group(1)}
        over = []
        for i in range(omg["aantal"]):
            if str(i) in self.blokken:
                continue
            if all(poort_vrij(omg["basis"] + omg["stap"] * i + k) for k in offsets):
                return i, over
            over.append(i)
        raise Geweigerd("geen_vrij_poortblok", "geen vrij poortblok", overgeslagen=over)

    def zet(self, i, naam, key, soort):
        self.blokken[str(i)] = {"naam": naam, "key": key, "soort": soort, "sinds": time.time()}

    def vrij(self, naam):
        i = self.index_van(naam)
        if i is not None:
            del self.blokken[i]
        return i is not None


def lees_ruw(pad):
    with open(pad, "rb") as f:
        return f.read(MAX_BESTAND + 1)


def met_blok(H, omg, naam, key, soort, pad, maken=None, na=None, nieuwe_branch=None):
    """Blok in het register, worktree maken, omgevingsbestand schrijven; bij een mislukking na het register terugdraaien.
    `maken` is None als de worktree al bestaat. Geeft het deel van de uitvoer over blok en omgeving."""
    omgeving_map = os.path.join(H, DEVLOOP, "omgeving")
    beheerd(H, omgeving_map, DEVLOOP)  # symlink: FOUT voor er iets is gemaakt
    env_pad = os.path.join(omgeving_map, naam + ".env")
    id_ = naam.lower().replace("-", "_")
    with Register(H) as reg:
        i, over = reg.kies(naam, omg)
        nieuw_blok = reg.index_van(naam) is None
        if nieuw_blok:
            reg.zet(i, naam, key, soort)
        reg.schrijf()
        gemaakt, extra = False, {}
        try:
            if maken:
                maken()
                gemaakt = True
            if na:
                extra = na()
            if os.path.islink(env_pad):
                raise Fout("symlink_doel", f"{naam}.env is een symlink")
            basis = omg["basis"] + omg["stap"] * i
            waarden = {k: invullen(w, id_, basis) for k, w in omg["variabelen"].items()}
            if any(len(w) > 200 for w in waarden.values()):
                raise ongeldig("een ingevulde waarde is langer dan 200 tekens")
            inhoud = "".join(f'{k}="{w}"\n' for k, w in waarden.items()).encode()
            if maken or not os.path.lexists(env_pad) or lees_ruw(env_pad) != inhoud:  # ook bij een ander blok dan eerst (P2-2)
                zorg_map(H, omgeving_map, DEVLOOP)
                schrijf_bestand(env_pad, inhoud)
        except BaseException:
            if gemaakt:
                git(H, "worktree", "remove", pad)
                if nieuwe_branch:
                    git(H, "branch", "-D", nieuwe_branch)
            if nieuw_blok:
                reg.vrij(naam)
                reg.schrijf()
            raise
    basis = omg["basis"] + omg["stap"] * i
    uit = {"poortblok": {"index": i, "basis": basis}, "overgeslagen": over, "id": id_,
           "variabelen": {k: invullen(w, id_, basis) for k, w in omg["variabelen"].items()}, "omgeving": env_pad}
    uit.update(extra)
    return uit


# ---------------------------------------------------------------- gemeenschappelijke controles

def voorbereiding(a, maak):
    """--repo is de hoofdworktree, geen riskante config; bij maak-* ook .worktrees/ genegeerd en geen symlink."""
    H, wl = hoofd(a.repo)
    weiger_bij_risico(H)
    if maak:
        if os.path.islink(os.path.join(H, WORKTREES)):
            raise Geweigerd("worktrees_symlink", ".worktrees is een symlink")
        if git(H, "check-ignore", "-q", WORKTREES + "/x")[0] != 0:
            raise Geweigerd("worktrees_niet_genegeerd", ".worktrees/ wordt niet genegeerd; voer ignore-voorstel uit en kies een regel "
                            "(dit script schrijft .gitignore nooit zelf)")
    return H, wl


def worktree_op(wl, pad):
    return next((w for w in wl if w["pad"] == pad), None)


def kopieer_env(repo, bron):
    """Controles vooraf (geen worktree aanmaken bij een afwijzing); geeft het opgeloste bronpad terug."""
    b = os.path.abspath(bron)
    if os.path.islink(b):
        raise Geweigerd("env_bron_ongeldig", f"--env-van is een symlink: {b}")
    wortel = os.path.realpath(repo)
    echt = os.path.realpath(b)  # ook een symlinkmap of '..' die naar buiten wijst
    if not (echt + os.sep).startswith(wortel + os.sep) or echt == wortel:
        raise Geweigerd("env_bron_ongeldig", f"--env-van ligt niet binnen de hoofdrepo: {b}")
    if not os.path.isfile(echt):
        raise Geweigerd("env_bron_ongeldig", f"--env-van is geen bestaand bestand: {b}")
    return b, echt


def env_voor(a, H, start_ref):
    env = None
    if a.env_van is not None:
        env = kopieer_env(H, a.env_van)
        if git(H, "cat-file", "-e", f"{start_ref}:.env")[0] == 0:
            raise Geweigerd("env_bestaat", ".env bestaat al in de worktree (staat in git op het startpunt): niet overschrijven")
    return env


def env_kopie(env, pad):
    """Na het maken van de worktree: .env moet genegeerd worden; kopieer met O_EXCL, nooit de inhoud in de uitvoer."""
    if env is None:
        return {}
    if git(pad, "check-ignore", "-q", ".env")[0] != 0:
        raise Geweigerd("env_niet_genegeerd", "env_niet_genegeerd",
                        uitleg=".env wordt in de worktree niet genegeerd: niet gekopieerd; worktree en branch zijn weer verwijderd "
                        "(voer ignore-voorstel uit en kies een regel voor .env)")
    doel = os.path.join(pad, ".env")
    try:
        fd = os.open(doel, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "wb") as uitf, open(env[1], "rb") as inf:
            shutil.copyfileobj(inf, uitf)
        return {"env": {"bron": env[0], "doel": doel, "gekopieerd": True}}
    except OSError as e:
        return {"env": {"bron": env[0], "doel": doel, "gekopieerd": False, "reden": e.strerror}}


def voeg_worktree_toe(H, *args):
    rc, _, err = git(H, "worktree", "add", *args)
    if rc != 0:
        raise Geweigerd("worktree_mislukt", err, uitslag="MISLUKT")


# ---------------------------------------------------------------- featurebranch en maak-plan

def cmd_featurebranch(a):
    f, b = eis_naam(a.branch, "--branch"), eis_naam(a.basis, "--basis")
    H, _ = voorbereiding(a, False)
    if f in ("main", "master", b):
        raise Geweigerd("beschermde_branch", f"{f} mag geen featurebranch zijn (main, master of de basis)")
    van = remote_ref(H, b)
    if van is None:
        raise Geweigerd("basis_onbekend", f"refs/remotes/origin/{b} bestaat niet")
    sha = lokaal(H, f)
    if sha:
        return {"uitslag": "OK", "uitkomst": "al_aanwezig", "branch": f, "sha": sha, "van": f"origin/{b}"}, 0
    if remote_ref(H, f):
        raise Geweigerd("bestaat_op_origin", f"origin/{f} bestaat al; lokaal niet: de aanroeper beslist")
    rc, _, err = git(H, "branch", "--no-track", f, f"refs/remotes/origin/{b}")
    if rc != 0:
        raise Geweigerd("branch_mislukt", err, uitslag="MISLUKT")
    return {"uitslag": "OK", "uitkomst": "gemaakt", "branch": f, "sha": van, "van": f"origin/{b}"}, 0


def open_planbranches(H, prefix, basis_sha, uitgezonderd):
    """[(committerdatum, naam, sha)] van refs/remotes/origin/<prefix>* die geen voorouder zijn van origin/<basis>."""
    rc, o, e = git(H, "for-each-ref", "--format=%(refname)\t%(committerdate:unix)\t%(objectname)",
                   f"refs/remotes/origin/{prefix}*")
    if rc != 0:
        raise Fout("git_fout", e[:200])
    regels = [r for r in o.splitlines() if r]
    if len(regels) > MAX_LIJST:
        raise Fout("te_veel_refs", f"meer dan {MAX_LIJST} planbranches")
    res = []
    for r in regels:
        ref, datum, sha = r.split("\t")
        naam = ref[len("refs/remotes/origin/"):]
        if not naam.startswith(prefix) or naam == uitgezonderd:
            continue
        if git(H, "merge-base", "--is-ancestor", sha, basis_sha)[0] == 0:
            continue
        res.append((int(datum), naam, sha))
    return res


def cmd_maak_plan(a):
    if not re.fullmatch(SLICE, a.slice) or ".." in a.slice:
        raise Invoerfout("ongeldige --slice")
    if not re.fullmatch(PREFIX, a.plan_prefix) or ".." in a.plan_prefix:
        raise Invoerfout("ongeldige --plan-prefix")
    p, b = eis_naam(a.branch, "--branch"), eis_naam(a.basis, "--basis")
    if not p.startswith(a.plan_prefix):
        raise Invoerfout("--branch moet met --plan-prefix beginnen")
    H, wl = voorbereiding(a, True)
    basis_sha = remote_ref(H, b)
    if basis_sha is None:
        raise Geweigerd("basis_onbekend", f"refs/remotes/origin/{b} bestaat niet")
    kand = open_planbranches(H, a.plan_prefix, basis_sha, p)
    open_ = sorted(n for _, n, _ in kand)[:MAX_REGELS]
    pad = os.path.join(H, WORKTREES, "plan-" + a.slice)
    for w in wl:
        if os.path.dirname(w["pad"]) == os.path.join(H, WORKTREES) and os.path.basename(w["pad"]).startswith("plan-") and w["pad"] != pad:
            raise Geweigerd("andere_planwerkmap", "er is al een andere plan-werkmap", pad=w["pad"])
    e = worktree_op(wl, pad)
    uit = {"uitslag": "OK", "worktree": pad, "branch": p, "open_planbranches": open_}
    if e:
        if e["branch"] != p:
            raise Geweigerd("andere_branch", f"{pad} staat op een andere branch", branch=e["branch"])
        return {**uit, "uitkomst": "al_aanwezig", "start": {"ref": None, "sha": e["head"]}}, 0
    if os.path.lexists(pad):
        raise Geweigerd("pad_bestaat", f"pad bestaat al maar is geen worktree: {pad}")
    origin_p = remote_ref(H, p)
    lok = lokaal(H, p)
    if origin_p:
        if lok is None:
            start, ref, args = origin_p, f"origin/{p}", ["-b", p, pad, origin_p]
        elif lok == origin_p:
            start, ref, args = origin_p, f"origin/{p}", [pad, p]
        else:
            raise Geweigerd("lokaal_wijkt_af", "de lokale planbranch wijkt af van origin", lokaal_sha=lok, origin_sha=origin_p)
        if lok and any(w["branch"] == p for w in wl):
            raise Geweigerd("uitgecheckt_elders", f"{p} staat elders uitgecheckt", pad=next(w["pad"] for w in wl if w["branch"] == p))
    else:
        if lok:
            raise Geweigerd("bestaat_lokaal", f"de lokale branch {p} bestaat al zonder origin: niet hergebruikt")
        if kand:
            _, naam, start = max(kand, key=lambda x: (x[0], x[1]))
            ref = f"origin/{naam}"
        else:
            start, ref = basis_sha, f"origin/{b}"
        args = ["-b", p, pad, start]
    voeg_worktree_toe(H, *args)
    return {**uit, "uitkomst": "gemaakt", "start": {"ref": ref, "sha": start}}, 0


# ---------------------------------------------------------------- maak-taak, maak-integratie, maak-feature

def cmd_maak_taak(a):
    e_, t_ = eis_jira(a.epic, "--epic"), eis_jira(a.taak, "--taak")
    b, van = eis_naam(a.branch, "--branch"), eis_naam(a.van, "--van")
    if a.default is not None:
        eis_naam(a.default, "--default")
    H, wl = voorbereiding(a, True)
    omg = lees_omgeving(H)
    basis = default_branch(H, a.default)
    if b in ("main", "master", basis) or b == van:
        raise Geweigerd("beschermde_branch", "de taakbranch mag niet main, master, de default branch of --van zijn")
    if van in ("main", "master", basis):
        raise Geweigerd("van_beschermd", f"--van mag niet main, master of de default branch zijn: {van}")
    van_sha = lokaal(H, van)
    if van_sha is None:
        raise Geweigerd("van_onbekend", f"--van bestaat niet als lokale branch: {van}")
    naam = f"{e_}-{t_}"
    pad = os.path.join(H, WORKTREES, naam)
    e = worktree_op(wl, pad)
    uit = {"uitslag": "OK", "worktree": pad, "branch": b, "van": van}
    if e:
        if e["branch"] != b:
            raise Geweigerd("andere_branch", f"{pad} staat op een andere branch", branch=e["branch"])
        blok = met_blok(H, omg, naam, t_, "taak", pad)
        return {**uit, "uitkomst": "al_aanwezig", "branch_status": "bestaand", "start_sha": e["head"], **blok}, 0
    if os.path.lexists(pad):
        raise Geweigerd("pad_bestaat", f"pad bestaat al maar is geen worktree: {pad}")
    b_sha = lokaal(H, b)
    elders = next((w for w in wl if w["branch"] == b), None)
    if elders:
        raise Geweigerd("uitgecheckt_elders", f"{b} staat elders uitgecheckt", pad=elders["pad"])
    env = env_voor(a, H, f"refs/heads/{van}")
    start_sha = b_sha or van_sha
    args = [pad, b] if b_sha else ["-b", b, pad, van]
    blok = met_blok(H, omg, naam, t_, "taak", pad, maken=lambda: voeg_worktree_toe(H, *args), na=lambda: env_kopie(env, pad),
                    nieuwe_branch=None if b_sha else b)
    return {**uit, "uitkomst": "gemaakt", "branch_status": "bestaand" if b_sha else "nieuw", "start_sha": start_sha, **blok}, 0


def cmd_maak_integratie(a):
    e_, sha = eis_jira(a.epic, "--epic"), eis_sha(a.sha)
    H, wl = voorbereiding(a, True)
    omg = lees_omgeving(H)
    if git(H, "cat-file", "-e", sha + "^{commit}")[0] != 0:
        raise Geweigerd("onbekende_sha", f"{sha} is geen bestaande commit")
    naam = f"{e_}-integratie"
    pad = os.path.join(H, WORKTREES, naam)
    e = worktree_op(wl, pad)
    uit = {"uitslag": "OK", "worktree": pad, "sha": sha}
    if e:
        if not e["losgekoppeld"] or e["head"] != sha:
            raise Geweigerd("andere_sha", "de integratieworktree staat op een andere sha (gebruik verzet)", head=e["head"])
        return {**uit, "uitkomst": "al_aanwezig", **met_blok(H, omg, naam, e_, "integratie", pad)}, 0
    if os.path.lexists(pad):
        raise Geweigerd("pad_bestaat", f"pad bestaat al maar is geen worktree: {pad}")
    blok = met_blok(H, omg, naam, e_, "integratie", pad, maken=lambda: voeg_worktree_toe(H, "--detach", pad, sha))
    return {**uit, "uitkomst": "gemaakt", **blok}, 0


def status_regels(wt):
    rc, o, e = git(wt, "status", "--porcelain", "-uall")
    if rc != 0:
        raise Fout("git_fout", e[:200])
    return [r for r in o.splitlines() if r]


def cmd_verzet(a):
    e_, sha = eis_jira(a.epic, "--epic"), eis_sha(a.sha)
    H, wl = voorbereiding(a, False)
    pad = os.path.join(H, WORKTREES, f"{e_}-integratie")
    e = worktree_op(wl, pad)
    if not e or not e["losgekoppeld"]:
        raise Geweigerd("geen_integratieworktree", "er is geen losgekoppelde integratieworktree voor deze epic")
    weiger_als_het_loopt(H, e_)
    weiger_bij_risico(pad)
    if git(H, "cat-file", "-e", sha + "^{commit}")[0] != 0:
        raise Geweigerd("onbekende_sha", f"{sha} is geen bestaande commit")
    v = status_regels(pad)
    if v:
        raise Geweigerd("vuil", "de integratieworktree is niet schoon", vuil=v[:MAX_REGELS])
    if e["head"] == sha:
        return {"uitslag": "OK", "uitkomst": "al_aanwezig", "worktree": pad, "sha": sha}, 0
    rc, _, err = git(pad, "-c", "advice.detachedHead=false", "checkout", "--detach", sha)
    if rc != 0:
        raise Geweigerd("checkout_mislukt", err, uitslag="MISLUKT")
    return {"uitslag": "OK", "uitkomst": "verzet", "worktree": pad, "oud": e["head"], "nieuw": sha}, 0


def cmd_maak_feature(a):
    e_, f = eis_jira(a.epic, "--epic"), eis_naam(a.branch, "--branch")
    H, wl = voorbereiding(a, True)
    omg = lees_omgeving(H)
    basis = default_branch(H, None)
    if f in ("main", "master", basis):
        raise Geweigerd("beschermde_branch", f"{f} mag niet main, master of de default branch zijn")
    sha = lokaal(H, f)
    if sha is None:
        raise Geweigerd("branch_onbekend", f"de featurebranch bestaat niet lokaal: {f}")
    naam = f"{e_}-feature"
    pad = os.path.join(H, WORKTREES, naam)
    e = worktree_op(wl, pad)
    uit = {"uitslag": "OK", "worktree": pad, "branch": f}
    if e:
        if e["branch"] != f:
            raise Geweigerd("andere_branch", f"{pad} staat op een andere branch", branch=e["branch"])
        return {**uit, "uitkomst": "al_aanwezig", **met_blok(H, omg, naam, e_, "feature", pad)}, 0
    if os.path.lexists(pad):
        raise Geweigerd("pad_bestaat", f"pad bestaat al maar is geen worktree: {pad}")
    elders = next((w for w in wl if w["branch"] == f), None)
    if elders:
        raise Geweigerd("uitgecheckt_elders", f"{f} staat elders uitgecheckt", pad=elders["pad"])
    env = env_voor(a, H, f"refs/heads/{f}")
    blok = met_blok(H, omg, naam, e_, "feature", pad, maken=lambda: voeg_worktree_toe(H, pad, f), na=lambda: env_kopie(env, pad))
    return {**uit, "uitkomst": "gemaakt", **blok}, 0


# ---------------------------------------------------------------- opruim

GRENS_PROCES_S = 2400  # limiet-poort par. 4.6: zo lang geen hartslag is een merkteken dood


def proces_start(pid):
    try:
        with open(f"/proc/{int(pid)}/stat", "rb") as f:
            t = f.read(8192).decode("utf-8", "replace")
        return int(t[t.rindex(")") + 1:].split()[19])
    except (OSError, ValueError, IndexError):
        return None


MERKTEKEN_NAAM = re.compile(f"({JIRA})-([a-z][a-z-]*)-([0-9]+)\\.json")


def loopt_nog(H, key):
    """Namen van lopend-merktekens met deze key in de bestandsnaam (elke soort) die levend zijn volgens limiet-poort par. 4.6.
    Een merkteken met deze key dat niet te lezen of ongeldig is, telt als levend (fail-closed). Andere keys en namen die niet
    op <KEY>-<soort>-<pid>.json passen tellen niet."""
    d = beheerd(H, os.path.join(H, DEVLOOP, "lopend"), DEVLOOP)
    try:
        namen = sorted(os.listdir(d))
    except OSError:
        return []
    if len(namen) > MAX_LIJST:
        raise Fout("te_veel_merktekens", f"meer dan {MAX_LIJST} bestanden in .devloop/lopend")
    levend = []
    for n in namen:
        m = MERKTEKEN_NAAM.fullmatch(n)
        if not m or m.group(1) != key:
            continue
        try:
            d_ = lees_json_object(os.path.join(d, n))
        except Invoerfout:
            levend.append(n)
            continue
        pid, ps, hs = d_.get("pid"), d_.get("pid_start"), d_.get("hartslag")
        geldig = (d_.get("versie") == 1 and d_.get("key") == key and type(pid) is int and pid > 0 and type(ps) is int
                  and isinstance(hs, (int, float)) and not isinstance(hs, bool))
        if not geldig or (proces_start(pid) == ps and time.time() - hs <= GRENS_PROCES_S):
            levend.append(n)
    return levend


def weiger_als_het_loopt(H, key):
    if key and (namen := loopt_nog(H, key)):
        raise Geweigerd("loopt_nog", f"er loopt nog werk voor {key} (lopend-merkteken {', '.join(namen)})", merktekens=namen)


def ruim_ingang_op(H, wt):
    """Verwijdert alleen de beheeringang van een worktree waarvan de map weg is (zoals `git worktree prune`, maar voor een)."""
    rc, o, e = git(H, "rev-parse", "--git-common-dir")
    if rc != 0:
        raise Fout("git_fout", e[:200])
    wdir = os.path.join(os.path.realpath(os.path.join(H, o)), "worktrees")
    doel = os.path.realpath(wt)
    for n in sorted(os.listdir(wdir))[:MAX_LIJST]:
        d = os.path.join(wdir, n)
        try:
            tekst = lees_bestand(os.path.join(d, "gitdir"), 4096).strip()
        except Invoerfout:
            continue
        if os.path.islink(d) or os.path.realpath(os.path.dirname(os.path.join(d, tekst))) != doel:  # tekst mag relatief zijn t.o.v. de ingang
            continue
        if os.path.lexists(os.path.join(d, "locked")):
            raise Geweigerd("vergrendeld", "de worktree-ingang is vergrendeld (git worktree lock)")
        shutil.rmtree(d)
        return
    raise Geweigerd("ingang_niet_gevonden", "geen beheeringang van git voor deze worktree gevonden")

def vuil_zonder_devloop(wt):
    """Niet-genegeerde wijzigingen behalve .devloop/ (genegeerde bestanden tellen niet)."""
    return [r for r in status_regels(wt) if not (r[3:].strip('"') == DEVLOOP or r[3:].strip('"').startswith(DEVLOOP + "/"))]


def cmd_opruim(a):
    H, wl = hoofd(a.repo)
    wt = os.path.abspath(a.pad)
    naam = os.path.basename(wt)
    is_plan = naam.startswith("plan-")
    if a.branch_verwijderen and (is_plan or re.fullmatch(JIRA + "-feature", naam)):
        raise Invoerfout("--branch-verwijderen is niet toegestaan op een feature- of plan-werkmap")
    onder = os.path.dirname(wt) == os.path.join(H, WORKTREES)
    e = worktree_op(wl, os.path.realpath(wt))
    if os.path.lexists(wt) and (e is None or e is wl[0]):
        raise Geweigerd("geen_gekoppelde_worktree", f"--pad is geen gekoppelde worktree van --repo (de hoofdworktree of een andere map telt niet): {wt}")
    if not os.path.lexists(wt) and not onder:
        raise Geweigerd("ontbreekt", "worktree bestaat niet")
    if not os.path.lexists(wt) and e is wl[0]:
        raise Geweigerd("ontbreekt", "worktree bestaat niet")
    plan_map = os.path.join(H, DEVLOOP, naam) if is_plan else None
    if plan_map:
        beheerd(H, plan_map, DEVLOOP, fout=lambda r: Geweigerd("plan_concept_symlink", r))
    beheerd(H, os.path.join(H, DEVLOOP, "omgeving"), DEVLOOP)
    env_pad = os.path.join(H, DEVLOOP, "omgeving", naam + ".env")
    heeft_dl = os.path.isdir(os.path.join(H, DEVLOOP))
    archief, verwijderd, env_verwijderd = None, False, False

    def register_en_rest():
        blok_vrij = False
        if heeft_dl:
            with Register(H) as reg:
                if reg.vrij(naam):
                    reg.schrijf()
                    blok_vrij = True
        env_weg = False
        if os.path.lexists(env_pad):
            os.unlink(env_pad)
            env_weg = True
        plan_weg = False
        if plan_map and os.path.lexists(plan_map):
            shutil.rmtree(plan_map)
            plan_weg = True
        return {"blok_vrij": blok_vrij, "omgevingsbestand_verwijderd": env_weg, "plan_concept_verwijderd": plan_weg}

    weiger_als_het_loopt(H, key_voor(naam))
    if not os.path.lexists(wt):
        if e is not None:  # geregistreerd maar de map is weg (S2): alleen die ingang opruimen
            ruim_ingang_op(H, wt)
        uit = {"uitslag": "OK", "uitkomst": "ontbrak_opgeruimd" if e is not None else "al_opgeruimd", "worktree_verwijderd": False,
               "branch_verwijderd": False, "archief": None, "env_verwijderd": False, **register_en_rest()}
        if e is not None and e["branch"] and a.branch_verwijderen:
            rc, _, err = git(H, "branch", "-d", e["branch"])
            uit["branch_verwijderd"] = rc == 0
            if rc != 0:
                uit["reden_branch"] = err
        return uit, 0
    weiger_bij_risico(wt)
    v = vuil_zonder_devloop(wt)
    if v:
        raise Geweigerd("vuil", "worktree is niet schoon; nooit dirty opruimen", vuil=v[:MAX_REGELS])
    branch = e["branch"]
    bron = os.path.join(wt, DEVLOOP)
    if os.path.islink(bron) or (os.path.lexists(bron) and not (os.path.realpath(bron) + "/").startswith(os.path.realpath(wt) + "/")):
        raise Geweigerd("devloop_symlink", ".devloop is een symlink of valt buiten de worktree: niet gearchiveerd")
    if os.path.lexists(bron) and not a.archief:  # git worktree remove wist .devloop/ (rapporten) mee
        raise Geweigerd("archief_nodig", ".devloop/ bestaat: geef --archief, anders gaan de rapporten verloren")
    if a.archief:
        archief = os.path.join(os.path.abspath(a.archief), re.sub(r"[^A-Za-z0-9._-]", "_", branch or naam))
        if os.path.exists(archief):
            raise Geweigerd("archief_bestaat", f"archief bestaat al (niet overschrijven): {archief}")
        if not os.path.isdir(bron):
            archief = None
    if archief:
        shutil.copytree(bron, archief, symlinks=True)  # symlinks blijven symlinks: nooit de inhoud van het doel kopieren
    # een genegeerde .env in de wortel wordt door git worktree remove zelf mee verwijderd
    env_aanwezig = os.path.lexists(os.path.join(wt, ".env")) and git(wt, "check-ignore", "-q", ".env")[0] == 0
    rc, _, err = git(H, "worktree", "remove", wt)  # zonder --force
    if rc != 0:
        if archief:
            shutil.rmtree(archief, ignore_errors=True)  # geen archief laten staan bij een geweigerde verwijdering
        raise Geweigerd("verwijderen_geweigerd", "git weigert te verwijderen: " + err, archief=None, env_verwijderd=False)
    env_verwijderd = env_aanwezig
    rest = register_en_rest()
    uit = {"uitslag": "OK", "uitkomst": "opgeruimd", "worktree_verwijderd": True, "branch_verwijderd": False, "archief": archief,
           "env_verwijderd": env_verwijderd, **rest}
    if a.branch_verwijderen:
        if branch is None:
            uit["reden_branch"] = "worktree was losgekoppeld: geen branch"
        else:
            rc, _, err = git(H, "branch", "-d", branch)  # -d: alleen als gemerged
            uit["branch_verwijderd"] = rc == 0
            if rc != 0:
                uit["reden_branch"] = err
    return uit, 0


# ---------------------------------------------------------------- controleer

def cmd_controleer(a):
    basis = eis_naam(a.basis, "--basis") if a.basis else None
    H, wl = hoofd(a.repo)
    res = []
    for i, w in enumerate(wl):
        naam = os.path.basename(w["pad"])
        ond = os.path.dirname(w["pad"]) == os.path.join(H, WORKTREES)
        epic = taak = None
        if i == 0:
            soort = "hoofd"
        elif ond and naam.startswith("plan-"):
            soort = "plan"
        elif ond and (m := re.fullmatch(f"({JIRA})-({JIRA})", naam)):
            soort, epic, taak = "taak", m.group(1), m.group(2)
        elif ond and (m := re.fullmatch(f"({JIRA})-(integratie|feature)", naam)):
            soort, epic = m.group(2), m.group(1)
        else:
            soort = "onbekend"
        if soort == "plan":
            res.append({"pad": w["pad"], "naam": naam, "soort": soort, "overgeslagen": True})
            continue
        r = {"pad": w["pad"], "naam": naam, "soort": soort, "epic": epic, "taak": taak, "branch": w["branch"],
             "losgekoppeld": w["losgekoppeld"], "head": w["head"], "ontbreekt": not os.path.isdir(w["pad"])}
        if i == 0 and basis:
            r["op_basis"] = w["branch"] == basis
        if not r["ontbreekt"]:
            risico = risico_config(w["pad"])
            if risico:
                r["risico"] = risico
            else:
                r["vuil"] = status_regels(w["pad"])[:MAX_REGELS]
        res.append(r)
    return {"uitslag": "OK", "worktrees": res}, 0


def cmd_ignore_voorstel(a):
    # check-ignore met een voorbeeldpad: dekt .gitignore, info/exclude en globale regels
    devloop = git(a.repo, "check-ignore", "-q", ".devloop/x")[0] == 0
    worktrees = git(a.repo, "check-ignore", "-q", WORKTREES + "/x")[0] == 0
    if devloop and worktrees:
        return {"uitslag": "OK", "al_genegeerd": True, "worktrees_genegeerd": True, "voorstel": []}, 0
    regels = ([] if devloop else [".devloop/"]) + ([] if worktrees else [WORKTREES + "/"])
    gitdir = git(a.repo, "rev-parse", "--git-common-dir")[1]
    return {"uitslag": "OK", "al_genegeerd": devloop, "worktrees_genegeerd": worktrees, "voorstel": [
        {"optie": "gitignore", "bestand": ".gitignore", "regels": regels,
         "let_op": "dit is een commit in de klantrepo (keuze voor Carlo of de aanroeper)"},
        {"optie": "info-exclude", "bestand": os.path.join(os.path.abspath(a.repo), gitdir, "info", "exclude"),
         "regels": regels, "let_op": "zonder commit; geldt voor alle worktrees van deze repo (aanname, getest in deze test)"}],
        "toegepast": False}, 0


# ---------------------------------------------------------------- installeer (par. 2.9) en het lopend-merkteken (G-8)

# ---------- lopend-merkteken (G-8; limiet-poort SPEC par. 4.6): dit blok is gelijk in review-poll, gate-runner en worktree-lifecycle ----------

HARTSLAG_TIK = 120      # verversen
HARTSLAG_GRENS = 1800   # A5: zo lang niet ververst: het werkmiddel stopt


class MerkertekenFout(Exception):
    pass


def eigen_pid_start():
    """Veld 22 van /proc/self/stat, geteld na de laatste ')'."""
    with open("/proc/self/stat", "rb") as f:
        tekst = f.read(8192).decode("utf-8", "replace")
    return int(tekst[tekst.rindex(")") + 1:].split()[19])


def schrijf_atomair(pad, data):
    """Tijdelijk bestand in dezelfde map (O_EXCL, O_NOFOLLOW, 0600), fsync, os.replace; een symlink als doel wordt geweigerd."""
    if os.path.islink(pad):
        raise OSError("doel is een symlink")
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


class Merkteken:
    def __init__(self, hoofd, key, soort, verzoek_id, nu=time.time):
        self.nu, self.key, self.soort, self.verzoek_id = nu, key, soort, verzoek_id
        self.map = os.path.join(hoofd, ".devloop", "lopend")
        self.pad = os.path.join(self.map, f"{key}-{soort}-{os.getpid()}.json")
        self.start = self.laatste_ok = self.laatste_poging = None

    def _schrijf(self, nu):
        schrijf_atomair(self.pad, json.dumps({
            "versie": 1, "key": self.key, "soort": self.soort, "pid": os.getpid(), "pid_start": eigen_pid_start(),
            "start": self.start, "hartslag": nu, "verzoek_id": self.verzoek_id}, ensure_ascii=False).encode("utf-8"))

    def maak(self):
        """Voor de eerste handeling die tijd kost. .devloop moet een echte map zijn; lopend/ wordt zo nodig gemaakt."""
        try:
            for pad in (os.path.dirname(self.map), self.map):
                try:
                    st = os.lstat(pad)
                except FileNotFoundError:
                    if pad != self.map:
                        raise
                    os.mkdir(pad, 0o700)
                    continue
                if not stat.S_ISDIR(st.st_mode):
                    raise OSError(f"{pad} is geen echte map")
            self.start = self.laatste_ok = self.laatste_poging = self.nu()
            self._schrijf(self.start)
        except (OSError, ValueError) as e:
            raise MerkertekenFout(f"merkteken niet te schrijven: {e}")

    def tik(self, volgende=0):
        """Voor en na elke wachtstap (`volgende` = lengte van de komende stap): ververs de hartslag als hij anders ouder dan
        HARTSLAG_TIK zou worden; mislukt dat, dan bij de volgende tik opnieuw. Is de hartslag HARTSLAG_GRENS niet ververst:
        MerkertekenFout (het werkmiddel stopt)."""
        nu = self.nu()
        if nu - self.laatste_poging + volgende >= HARTSLAG_TIK or self.laatste_ok < self.laatste_poging:
            self.laatste_poging = nu
            try:
                self._schrijf(nu)
                self.laatste_ok = nu
            except OSError:
                pass
        if nu - self.laatste_ok >= HARTSLAG_GRENS:
            raise MerkertekenFout(f"hartslag {HARTSLAG_GRENS} s niet te verversen")

    def wis(self):
        try:
            os.unlink(self.pad)
        except OSError:
            pass


# ---------- einde lopend-merkteken (G-8) ----------


def kleine_omgeving():
    env = {k: v for k, v in os.environ.items() if k in OMGEVING_BEHOUD}
    env.update({"CI": "1", "DOTNET_NOLOGO": "1", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"})
    return env



def draai(argv, cwd, log, timeout, env, mt):
    """(staat, exitcode, reden, seconden); staat is pass, fail of infra. Wacht in stappen van hoogstens WACHT_STAP s (G-9)."""
    start = time.time()
    with open(log, "xb") as f:
        try:
            p = subprocess.Popen(argv, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                 start_new_session=True)
        except OSError:
            return "infra", None, "programma niet gevonden of niet te starten", 0.0
        eind = time.monotonic() + timeout
        try:
            while True:
                rest = eind - time.monotonic()
                if rest <= 0:
                    return "infra", None, f"time-out na {timeout} s", time.time() - start
                mt.tik(WACHT_STAP)   # hartslag; MerkertekenFout als die HARTSLAG_GRENS niet te verversen is
                try:
                    rc = p.wait(timeout=min(WACHT_STAP, rest))
                    break
                except subprocess.TimeoutExpired:
                    pass
        finally:   # time-out, signaal, merkteken_fout of normaal einde: de hele procesgroep gaat mee (G-8, G-9)
            try:
                os.killpg(p.pid, signal.SIGKILL)
            except OSError:
                pass
            p.wait()
    if rc < 0 or rc == 137:
        return "infra", rc, "proces gedood door signaal", time.time() - start
    return ("pass" if rc == 0 else "fail"), rc, "", time.time() - start


SEMVER = r"[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.-]{1,40})?"
PAKKET_NPM = re.compile(r"(@[a-z0-9][a-z0-9._-]{0,213}/)?[a-z0-9][a-z0-9._-]{0,213}@" + SEMVER)
PAKKET_NUGET = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}@" + SEMVER)
LOCKFILES = (("package-lock.json", "npm-ci", ["npm", "ci", "--ignore-scripts"]),
             ("pnpm-lock.yaml", "pnpm-install", ["pnpm", "install", "--frozen-lockfile", "--ignore-scripts"]),
             ("yarn.lock", "yarn-install", ["yarn", "install", "--frozen-lockfile", "--ignore-scripts"]))


def lees_brief(pad):
    """(stack, [pakket]) uit het kopblok tussen ---regels; elk ander formaat is een fout."""
    regels = lees_bestand(pad, MAX_BRIEF).split("\n")
    if regels[0].strip() != "---":
        raise Invoerfout("brief heeft geen kopblok")
    kop = []
    for r in regels[1:]:
        if r.strip() == "---":
            break
        kop.append(r)
    else:
        raise Invoerfout("het kopblok van de brief is niet gesloten")
    stack, pakketten = None, None
    for i, r in enumerate(kop):
        if r.startswith("stack:"):
            stack = r.split(":", 1)[1].strip().strip("\"'")
        elif r.startswith("pakketten:"):
            if pakketten is not None:
                raise Invoerfout("pakketten staat twee keer in de brief")
            w = r.split(":", 1)[1].strip()
            pakketten = []
            if w != "[]":
                if w:
                    raise Invoerfout("pakketten: alleen '[]' of regels '  - naam@versie'")
                for x in kop[i + 1:]:
                    m = re.fullmatch(r"[ \t]+-[ \t]+(.+?)[ \t]*", x)
                    if not m:
                        break
                    pakketten.append(m.group(1).strip("\"'"))
                if not pakketten:
                    raise Invoerfout("pakketten: geen regels '  - naam@versie' gevonden")
    pakketten = pakketten or []  # itemplan laat het veld weg als er geen pakketten zijn
    if len(pakketten) > MAX_PAKKETTEN:
        raise Invoerfout("te veel pakketten in de brief")
    if pakketten:
        if stack not in ("nextjs", "dotnet"):
            raise Invoerfout("stack moet nextjs of dotnet zijn bij een niet-lege pakkettenlijst")
        eis = PAKKET_NPM if stack == "nextjs" else PAKKET_NUGET
        for p in pakketten:
            if not eis.fullmatch(p):
                raise Invoerfout(f"ongeldig pakket: {p[:60]!r}")
    return stack, pakketten


def zoek_projecten(W):
    """(lockfile-commando's, csproj-commando's, notities) met mapdoorloop volgens G-10."""
    n, locks, csproj, notities = 0, [], [], []
    for dirpad, dirs, files in os.walk(W):
        dirs[:] = sorted(d for d in dirs if d not in OVERSLAAN)
        n += len(dirs) + len(files)
        if n > MAX_INGANGEN:
            raise Fout("te_veel_ingangen", f"meer dan {MAX_INGANGEN} ingangen in de worktree")
        gewoon = {f for f in files if stat.S_ISREG(os.lstat(os.path.join(dirpad, f)).st_mode)}
        rel = os.path.relpath(dirpad, W)
        for naam, label, argv in LOCKFILES:  # per map hoogstens een pakketbeheerder (npm voor pnpm voor yarn)
            if naam in gewoon:
                locks.append({"label": label, "argv": argv, "cwd": dirpad})
                for ander, _, _ in LOCKFILES:
                    if ander != naam and ander in gewoon:
                        notities.append(f"{rel}/{ander}: overgeslagen (een pakketbeheerder per map: {naam} gaat voor)")
                break
        else:
            if "package.json" in gewoon:
                notities.append(f"{rel}/package.json zonder lockfile: niets uitgevoerd (geen vastgezet pakketoverzicht)")
        for f in sorted(gewoon):
            if f.endswith(".csproj"):
                p = os.path.normpath(os.path.join(rel, f))
                csproj.append({"label": "dotnet-restore", "argv": ["dotnet", "restore", p] +
                               (["--locked-mode"] if "packages.lock.json" in gewoon else []), "cwd": W})
    if len(locks) > MAX_PROJECTEN or len(csproj) > MAX_PROJECTEN:
        raise Fout("te_veel_projecten", f"meer dan {MAX_PROJECTEN} lockfiles of .csproj-bestanden")
    if csproj:
        notities.append("dotnet restore kent geen --ignore-scripts: MSBuild-targets van het project kunnen code draaien")
    return locks, csproj, notities


def pakket_commandos(W, stack, pakketten, doel):
    """Commando's en te bewaren bestanden voor stap 3 (doel van de aanroeper, geen gok)."""
    if not pakketten:
        return [], []
    if not doel:
        raise Invoerfout("--pakket-doel is verplicht bij een niet-lege pakkettenlijst")
    if os.path.isabs(doel) or ".." in doel.split("/"):
        raise Invoerfout("--pakket-doel moet een relatief pad binnen de worktree zijn")
    p = os.path.realpath(os.path.join(W, doel))
    if os.path.commonpath([p, os.path.realpath(W)]) != os.path.realpath(W):
        raise Invoerfout("--pakket-doel valt buiten de worktree")
    rel = os.path.normpath(doel)
    cmds = []
    if stack == "dotnet":
        if not (os.path.isfile(p) and p.endswith(".csproj")):
            raise Invoerfout("--pakket-doel moet bij dotnet een bestaand .csproj zijn")
        for pk in pakketten:
            naam, _, versie = pk.rpartition("@")
            cmds.append({"label": "dotnet-add", "argv": ["dotnet", "add", rel, "package", naam, "--version", versie], "cwd": W, "pakket": True})
        return cmds, [p, os.path.join(os.path.dirname(p), "packages.lock.json")]
    if not (os.path.isdir(p) and os.path.isfile(os.path.join(p, "package.json"))):
        raise Invoerfout("--pakket-doel moet bij nextjs een map met package.json zijn")
    for lock, _, _ in LOCKFILES:
        if os.path.isfile(os.path.join(p, lock)):
            break
    else:
        raise Fout("doel_zonder_lockfile", "geen vastgezet pakketoverzicht in de map van het doel")
    beheerder = {"package-lock.json": ("npm-install", ["npm", "install", "--save-exact", "--ignore-scripts"]),
                 "pnpm-lock.yaml": ("pnpm-add", ["pnpm", "add", "--save-exact", "--ignore-scripts"]),
                 "yarn.lock": ("yarn-add", ["yarn", "add", "--exact", "--ignore-scripts"])}[lock]
    for pk in pakketten:
        cmds.append({"label": beheerder[0], "argv": [*beheerder[1], pk], "cwd": p, "pakket": True})
    return cmds, [os.path.join(p, "package.json"), os.path.join(p, lock)]


def bewaar(pad):
    try:
        with open(pad, "rb") as f:
            return f.read(), stat.S_IMODE(os.fstat(f.fileno()).st_mode)
    except FileNotFoundError:
        return None, None


def herstel(bestanden):
    """Zet manifest en lockfile terug zoals ervoor; een lockfile die er eerst niet was, weer weg. Meldt wat mislukte."""
    fouten = []
    for pad, (data, modus) in bestanden.items():
        try:
            if data is None:
                if os.path.lexists(pad):
                    os.unlink(pad)
            else:
                if os.path.islink(pad):
                    os.unlink(pad)
                schrijf_bestand(pad, data, modus)
        except (OSError, Fout) as e:
            fouten.append(f"{os.path.basename(pad)}: {getattr(e, 'strerror', None) or e}")
    return fouten


def key_voor(naam):
    m = re.fullmatch(f"{JIRA}-({JIRA})", naam)
    if m:
        return m.group(1)
    m = re.fullmatch(f"({JIRA})-(integratie|feature)", naam)
    return m.group(1) if m else None


def volgende_submap(L):
    """Volgende runmap: hoogste nummer + 1, aangemaakt met os.mkdir; bij een botsing het volgende nummer, hoogstens 99 (G-11)."""
    hoogste = max([int(d) for d in os.listdir(L) if d.isascii() and d.isdecimal()] + [0])
    for n in range(hoogste + 1, 100):
        try:
            p = os.path.join(L, str(n))
            os.mkdir(p, 0o700)
            return p
        except FileExistsError:
            continue
    raise Fout("logmap_vol", "meer dan 99 runs in deze logmap")


def cmd_installeer(a):
    H, wl = hoofd(a.repo)
    W = beheerd(H, a.pad, WORKTREES)
    naam = os.path.basename(W)
    if os.path.dirname(W) != os.path.join(H, WORKTREES) or naam.startswith("plan-"):
        raise Invoerfout("--pad moet direct onder .worktrees/ liggen en geen plan-werkmap zijn")
    e = worktree_op(wl, os.path.realpath(W))
    if e is None or e is wl[0]:
        raise Invoerfout("--pad is geen geregistreerde gekoppelde worktree")
    key = eis_jira(a.key, "--key")
    if key_voor(naam) != key:
        raise Fout("key_past_niet", f"--key {key} past niet bij {naam}")
    if not 1 <= a.timeout <= 86400:
        raise Invoerfout("--timeout moet 1 tot en met 86400 seconden zijn")
    L = beheerd(H, a.log_dir, DEVLOOP)
    for beheer in ("", "lopend", "omgeving"):  # werkregel 4: nooit .devloop zelf of de beheermappen van de werkmiddelen
        b = os.path.join(H, DEVLOOP, beheer) if beheer else os.path.join(H, DEVLOOP)
        if L == b or (beheer and os.path.commonpath([L, b]) == b):
            raise Invoerfout("--log-dir mag niet .devloop, .devloop/lopend of .devloop/omgeving (of daaronder) zijn")
    stack, pakketten = None, []
    if a.brief:
        stack, pakketten = lees_brief(beheerd(H, a.brief, DEVLOOP))
    pk_cmds, bestanden = pakket_commandos(W, stack, pakketten, a.pakket_doel)
    locks, csproj, notities = zoek_projecten(W)
    cmds = locks + csproj + pk_cmds
    uit = {"uitslag": "GROEN", "uitkomst": "klaar", "worktree": W, "key": key, "notities": notities}
    if not cmds:
        return {**uit, "niets_te_doen": True, "resultaten": [], "overgeslagen": [], "logmap": None}, 0

    def gestopt(signum, frame):
        raise Gestopt(signum)
    oud = {sg: signal.signal(sg, gestopt) for sg in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)}
    merk = Merkteken(H, key, "installatie", None)
    res, bewaard, stop, reden_stop = [], None, None, ""
    try:
        try:
            try:
                merk.maak()
            except MerkertekenFout:
                return {"uitslag": "INFRASTRUCTUUR", "uitkomst": "merkteken_fout",
                        "reden": "lopend-merkteken niet te schrijven; niets uitgevoerd",
                        "resultaten": [], "overgeslagen": [" ".join(c["argv"]) for c in cmds]}, 3
            logmap = volgende_submap(zorg_map(H, L, DEVLOOP))
            env = kleine_omgeving()
            for n, c in enumerate(cmds, 1):
                if c.get("pakket") and bewaard is None:
                    bewaard = {p: bewaar(p) for p in bestanden}  # vóór stap 3: manifest en lockfile om terug te draaien
                log = os.path.join(logmap, f"{n:02d}-{c['label']}.log")
                staat, rc, reden, sec = draai(c["argv"], c["cwd"], log, a.timeout, env, merk)
                with open(log, "rb") as f:
                    sha = hashlib.sha256(f.read()).hexdigest()
                res.append({"label": c["label"], "commando": " ".join(c["argv"]), "cwd": os.path.relpath(c["cwd"], W),
                            "uitslag": {"pass": "PASS", "fail": "FAIL", "infra": "INFRA"}[staat], "exitcode": rc,
                            "reden": reden, "seconden": round(sec, 2), "log": log, "log_sha256": sha})
                if staat != "pass":
                    break
        except Gestopt:
            stop, reden_stop = "gestopt", "signaal ontvangen"
        except MerkertekenFout as e:
            stop, reden_stop = "merkteken_fout", str(e)
        finally:
            for sg in oud:
                signal.signal(sg, signal.SIG_IGN)   # geen onderbreking tijdens het wissen, het terugdraaien en de uitvoer
            merk.wis()
        alles_pass = not stop and all(r["uitslag"] == "PASS" for r in res)
        teruggedraaid = herstel(bewaard) if bewaard and not alles_pass else None
        overgeslagen = [" ".join(c["argv"]) for c in cmds[len(res):]]
        if stop:
            return {"uitslag": "INFRASTRUCTUUR", "uitkomst": stop, "reden": reden_stop, "resultaten": res,
                    "overgeslagen": overgeslagen, "terugdraaien": teruggedraaid}, 3
        uit.update(logmap=logmap, resultaten=res, overgeslagen=overgeslagen, niets_te_doen=False)
        if teruggedraaid is not None:
            uit["terugdraaien"] = {"fouten": teruggedraaid}
        if any(r["uitslag"] == "INFRA" for r in res):
            return {**uit, "uitslag": "INFRASTRUCTUUR", "uitkomst": "infrastructuur"}, 3
        if any(r["uitslag"] == "FAIL" for r in res):
            return {**uit, "uitslag": "MISLUKT", "uitkomst": "mislukt"}, 1
        return uit, 0
    finally:
        for sg, h in oud.items():
            signal.signal(sg, h)


# ---------------------------------------------------------------- aanroep

OPDRACHTEN = ("featurebranch", "maak-plan", "maak-integratie", "verzet", "maak-taak", "maak-feature", "installeer", "opruim",
              "controleer", "ignore-voorstel")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Invoerfout(message)


def bouw():
    p = Parser(prog="worktree-lifecycle", allow_abbrev=False, add_help=False)
    sp = p.add_subparsers(dest="opdracht")

    def sub(naam, *opties, **bijzonder):
        s = sp.add_parser(naam, allow_abbrev=False, add_help=False)
        for o in opties:
            s.add_argument("--" + o, required=True)
        for o, kw in bijzonder.items():
            s.add_argument("--" + o.replace("_", "-"), **kw)
        return s
    sub("featurebranch", "repo", "branch", "basis")
    sub("maak-plan", "repo", "slice", "branch", "basis", "plan-prefix")
    sub("maak-integratie", "repo", "epic", "sha")
    sub("verzet", "repo", "epic", "sha")
    sub("maak-taak", "repo", "epic", "taak", "branch", "van", default={}, env_van={})
    sub("maak-feature", "repo", "epic", "branch", env_van={})
    sub("installeer", "repo", "pad", "key", "log-dir", brief={}, pakket_doel={}, timeout={"type": int, "default": 1800})
    sub("opruim", "repo", "pad", archief={}, branch_verwijderen={"action": "store_true"})
    sub("controleer", "repo", basis={})
    sub("ignore-voorstel", "repo")
    return p


def run(argv):
    naam = argv[0] if argv and argv[0] in OPDRACHTEN else None
    invoer_uitslag = "FOUT" if naam == "installeer" else "GEWEIGERD"
    try:
        a = bouw().parse_args(argv)
        if a.opdracht is None:
            raise Invoerfout("geef een opdracht: " + ", ".join(OPDRACHTEN))
        res, code = globals()["cmd_" + a.opdracht.replace("-", "_")](a)
        return {"opdracht": naam, **res}, code
    except Geweigerd as e:
        return {"opdracht": naam, "uitslag": e.uitslag, "uitkomst": e.uitkomst, "reden": e.reden, **e.extra}, 1
    except Invoerfout as e:
        return {"opdracht": naam, "uitslag": invoer_uitslag, "uitkomst": "invoerfout", "reden": str(e)}, 2
    except Fout as e:
        return {"opdracht": naam, "uitslag": "FOUT", "uitkomst": e.uitkomst, "reden": e.reden}, 2
    except RecursionError:
        return {"opdracht": naam, "uitslag": invoer_uitslag, "uitkomst": "invoerfout", "reden": "te diep geneste invoer"}, 2
    except Exception as e:  # vangnet: altijd JSON, alleen het type van de fout
        return {"opdracht": naam, "uitslag": "FOUT", "uitkomst": "interne_fout", "reden": type(e).__name__}, 2


def main(argv=None):
    res, code = run(sys.argv[1:] if argv is None else argv)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.stdout.flush()
    sys.exit(code)


if __name__ == "__main__":
    main()
