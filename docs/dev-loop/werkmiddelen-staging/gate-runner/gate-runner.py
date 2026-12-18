#!/usr/bin/env python3
"""gate-runner (B8). Zie README.md.
Status: In gebruik (CHG-213, 2026-12-15) als ~/.config/devloop/bin/gate-runner.py; hier de wijziging van CHG-214/215
(WIJZIGINGEN-CHG-214-216-SPEC.md par. 5): werkmap en key, eis-schoon, logsubmap per run, lopend-merkteken, omgevingsbestand.

Voert de project-commando's (G-05) uit na validatie tegen een allowlist, zonder shell,
met een kleine omgeving, een time-out en een logbestand per commando.
Alleen standaardbibliotheek. Geen netwerk door dit script (de commando's zelf kunnen dat wel).
LET OP: het project-commando draait projectcode (build-targets, tests) met de rechten van de gebruiker.
Uitvoer: JSON op stdout (ook bij -h en een onverwachte fout). Exitcode 0 = groen, 1 = rood of vuil, 2 = geweigerd of invoerfout,
3 = infrastructuurfout.
"""
import argparse
import hashlib
import json
import os
import pwd
import re
import shlex
import signal
import stat
import subprocess
import sys
import time

TOKEN = re.compile(r"^[A-Za-z0-9_./:=,@+-]+$")
DOTNET_SUB = {"build", "test", "format"}
DOTNET_VLAG = {"-warnaserror", "--no-restore", "--no-build", "--verify-no-changes", "--nologo", "-p:TreatWarningsAsErrors=true"}
DOTNET_VLAG_MET_WAARDE = {"-c", "--configuration", "-v", "--verbosity"}
OMGEVING_BEHOUD = ("PATH", "HOME", "LANG", "LC_ALL", "TERM", "TMPDIR", "DOTNET_ROOT", "DOTNET_CLI_HOME", "NUGET_PACKAGES")
GEEN_TESTS = re.compile(r"No test is available|Total tests: 0\b|Total:\s+0\b|No tests were executed")
GIT_VEILIG = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null",
              "-c", "protocol.ext.allow=never"]
GIT_TIMEOUT = 120   # G-1
WACHT_STAP = 60     # G-9: wachten in stappen, zodat de hartslag doorloopt
MAX_KLEIN = 64 * 1024     # G-3
MAX_BRIEF = 256 * 1024
MAX_WORKTREES = 200       # G-10
MAX_LOGMAP_NR = 99        # G-11
MAX_VUIL = 50
BASIS_SHA = re.compile(r"[0-9a-fA-F]{7,64}")  # alleen een sha: nooit een waarde die als git-optie gelezen kan worden
JIRA_KEY = re.compile(r"[A-Z][A-Z0-9]+-[0-9]+")
TAAK_NAAM = re.compile(r"([A-Z][A-Z0-9]+-[0-9]+)-([A-Z][A-Z0-9]+-[0-9]+)")
ENV_NAAM = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,63}")
ENV_WAARDE = re.compile(r"[A-Za-z0-9_.:/@=;-]{0,200}")
ENV_REGEL = re.compile(r'([^=\s"]+)="([^"\n]*)"')
ENV_VERBODEN = {"PATH", "HOME", "SHELL", "USER", "LANG", "TERM", "TMPDIR", "CI", "ENV", "IFS", "PROMPT_COMMAND"}
ENV_VOORVOEGSEL = ("LC_", "LD_", "DYLD_", "PYTHON", "NODE_", "NPM_", "DOTNET_", "NUGET_", "GIT_", "SSH_", "GH_", "GITHUB_",
                   "ANTHROPIC_", "CLAUDE_", "BASH_")
MAX_ENV_VARIABELEN = 50
# repo-eigen config die code laat draaien of verkeer omleidt; filter.* draait bij `git status` (zelfde lijst als worktree-lifecycle)
RISICO_CONFIG = re.compile(
    r"(?i)^(core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)|credential\..*|filter\..*\.(clean|smudge|process)|"
    r"diff\..*\.(command|textconv)|diff\.external|merge\..*\.driver|gpg\..*program|gpg\.program|include\.path|includeif\..*|"
    r"sequence\.editor|protocol\..*|url\..*\.(pushinsteadof|insteadof)|remote\..*\.(uploadpack|receivepack|proxy|vcs|push|mirror))$")


def uit(obj, code):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def fout(uitkomst, reden, **extra):
    uit({"uitslag": "FOUT", "uitkomst": uitkomst, "reden": reden, "uitgevoerd": False, **extra}, 2)


def infra(uitkomst, reden, **extra):
    uit({"uitslag": "INFRASTRUCTUUR", "uitkomst": uitkomst, "reden": reden, "uitgevoerd": False, "telt_als_herstelronde": False,
         **extra}, 3)


class Afwijking(Exception):
    pass


class Gestopt(BaseException):
    """SIGTERM, SIGINT of SIGHUP (G-8)."""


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


def gestopt_handler(signum, frame):
    raise Gestopt(signum)


# ---------- git ----------

def run_git(cwd, *args, tekst=True):
    """git met time-out (G-1). Time-out: INFRASTRUCTUUR git_timeout, exit 3."""
    try:
        return subprocess.run([*GIT_VEILIG, *args], cwd=cwd, capture_output=True, text=tekst, timeout=GIT_TIMEOUT,
                              stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        infra("git_timeout", f"git {args[0] if args else ''} duurde langer dan {GIT_TIMEOUT} s")


def git_show(worktree, basis, pad):
    r = run_git(worktree, "show", f"{basis}:{pad}", tekst=False)
    return r.stdout if r.returncode == 0 else None


def basis_scripts(worktree, basis):
    """package.json-scripts uit de BASIS (git show), niet uit de werkmap."""
    if not basis:
        return None
    data = git_show(worktree, basis, "package.json")
    try:
        return dict(json.loads(data).get("scripts", {})) if data is not None else None
    except (ValueError, AttributeError):
        return None


def controleer_npm(worktree, basis, scripts, naam):
    """P2-9: de inhoud van het script, `pre<naam>`/`post<naam>` en .npmrc in de werkmap moet gelijk zijn aan de basis.
    Gooit Afwijking; een script dat de bouwer in de werkmap veranderde is nooit groen."""
    if naam not in scripts:
        raise ValueError(f"script {naam!r} staat niet in package.json van de basis")
    try:
        with open(os.path.join(worktree, "package.json"), encoding="utf-8") as f:
            werk = dict(json.load(f).get("scripts", {}))
    except (OSError, ValueError, AttributeError) as e:
        raise Afwijking(f"package.json in de werkmap is niet te lezen: {e}")
    for n in (naam, "pre" + naam, "post" + naam):
        if werk.get(n) != scripts.get(n):
            raise Afwijking(f"script {n!r} in de werkmap wijkt af van de basis")
    basis_rc = git_show(worktree, basis, ".npmrc")
    try:
        with open(os.path.join(worktree, ".npmrc"), "rb") as f:
            werk_rc = f.read()
    except OSError:
        werk_rc = None
    if werk_rc != basis_rc:
        raise Afwijking(".npmrc in de werkmap wijkt af van de basis")


def valideer(cmd, scripts, exact, worktree=None, basis=None):
    """Geeft (argv, None) of (None, reden). Een reden die met AFWIJKING begint: de werkmap wijkt af van de basis."""
    if cmd in exact:
        return shlex.split(cmd), None
    try:
        t = shlex.split(cmd)
    except ValueError as e:
        return None, f"niet te lezen: {e}"
    if not t:
        return None, "leeg commando"
    for x in t:
        if not TOKEN.match(x):
            return None, f"teken of woord niet toegestaan: {x!r}"
        if x.startswith("/") or ".." in x.split("/") or x.startswith("~"):
            return None, f"pad buiten de worktree niet toegestaan: {x}"
    if t[0] == "dotnet":
        if len(t) < 2 or t[1] not in DOTNET_SUB:
            return None, "dotnet alleen met build, test of format"
        i = 2
        while i < len(t):
            x = t[i]
            if x in DOTNET_VLAG:
                i += 1
            elif x in DOTNET_VLAG_MET_WAARDE and i + 1 < len(t) and re.fullmatch(r"[A-Za-z]+", t[i + 1]):
                i += 2
            elif not x.startswith("-") and re.search(r"\.(sln|slnx|csproj)$", x):
                i += 1
            else:
                return None, f"dotnet-argument niet op de allowlist: {x}"
        return t, None
    if t[0] in ("npm", "pnpm"):
        if t == [t[0], "test"]:
            naam = "test"
        elif len(t) == 3 and t[1] == "run":
            naam = t[2]
        else:
            return None, f"{t[0]} alleen met 'test' of 'run <script>'"
        if scripts is None:
            return None, "script niet te controleren: geef --basis met package.json in de basis"
        try:
            controleer_npm(worktree, basis, scripts, naam)
        except Afwijking as e:
            return None, f"AFWIJKING: {e}"
        except ValueError as e:
            return None, str(e)
        return t, None
    return None, f"programma niet op de allowlist: {t[0]}"



# ---------- onbetrouwbare bestanden (G-3) ----------

def lees_bestand(pad, grens):
    """Gewoon bestand, geen symlink (O_NOFOLLOW), hoogstens `grens` bytes, strikt UTF-8. OSError of ValueError bij een probleem."""
    fd = os.open(pad, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError(f"geen gewoon bestand: {pad}")
        data = bytearray()
        while len(data) <= grens:
            blok = os.read(fd, min(65536, grens + 1 - len(data)))
            if not blok:
                break
            data += blok
    finally:
        os.close(fd)
    if len(data) > grens:
        raise ValueError(f"bestand groter dan {grens} bytes: {pad}")
    return bytes(data).decode("utf-8")   # UnicodeDecodeError is een ValueError


def commando_uit_brief(pad):
    tekst = lees_bestand(pad, MAX_BRIEF).split("\n")
    if not tekst or tekst[0].strip() != "---":
        raise ValueError("brief heeft geen kopblok")
    cmds, actief = [], False
    for r in tekst[1:]:
        if r.strip() == "---":
            break
        if r.startswith("controlecommando:"):
            w = r.split(":", 1)[1].strip().strip("\"'")
            actief = not w
            cmds += [c.strip() for c in w.split("&&") if c.strip()]
        elif actief and r.strip().startswith("- "):
            cmds.append(r.strip()[2:].strip().strip("\"'"))
        elif r[:1] not in (" ", "-"):
            actief = False
    if not cmds:
        raise ValueError("controlecommando ontbreekt in de brief")
    return cmds


def schone_omgeving(behoud, home, variabelen=None):
    env = {k: v for k, v in os.environ.items() if k in OMGEVING_BEHOUD or k in behoud}
    env.update({"CI": "1", "DOTNET_NOLOGO": "1", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"})
    if home:
        env["HOME"] = home
    env.update(variabelen or {})   # het omgevingsbestand wint van --env-behoud
    return env


def lees_omgeving(pad):
    """Regels NAAM="waarde" (SPEC par. 2.4). ValueError bij alles wat afwijkt; geeft [(naam, waarde)]."""
    tekst = lees_bestand(pad, MAX_KLEIN)
    regels = tekst[:-1].split("\n") if tekst.endswith("\n") else tekst.split("\n")
    if tekst == "":
        return []
    if len(regels) > MAX_ENV_VARIABELEN:
        raise ValueError(f"meer dan {MAX_ENV_VARIABELEN} variabelen")
    uitv = []
    for r in regels:
        m = ENV_REGEL.fullmatch(r)
        if not m:
            raise ValueError(f"regel is niet van de vorm NAAM=\"waarde\": {r[:40]!r}")
        naam, waarde = m.groups()
        if not ENV_NAAM.fullmatch(naam) or naam.upper() in ENV_VERBODEN or naam.upper().startswith(ENV_VOORVOEGSEL) \
                or naam.upper().endswith("_OPTIONS"):
            raise ValueError(f"naam niet toegestaan: {naam}")
        if not ENV_WAARDE.fullmatch(waarde):
            raise ValueError(f"waarde van {naam} bevat een niet toegestaan teken of is te lang")
        uitv.append((naam, waarde))
    return uitv



def draai(argv, cwd, log, timeout, env, mt=None):
    start = time.time()
    with open(log, "xb") as f:
        try:
            p = subprocess.Popen(argv, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, start_new_session=True)
        except FileNotFoundError:
            return "infra", None, "programma niet gevonden", 0.0
        eind = time.monotonic() + timeout
        try:
            while True:
                rest = eind - time.monotonic()
                if rest <= 0:
                    return "infra", None, f"time-out na {timeout} s", time.time() - start
                if mt:
                    mt.tik(WACHT_STAP)   # hartslag; MerkertekenFout als die 1800 s niet te verversen is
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
        return "infra", rc, "proces gedood door signaal (crash of geheugen)", time.time() - start
    return ("pass" if rc == 0 else "fail"), rc, "", time.time() - start


# Grens voor --allowlist: de echte home uit de wachtwoordendatabase, nooit uit $HOME of een optie.
def devloop_map():
    return os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".config", "devloop")


def project_naam(worktree):
    """GR-a: staat het echte pad direct onder een map `.worktrees`, dan de mapnaam daarboven; anders de mapnaam van het echte pad."""
    echt = os.path.realpath(worktree)
    boven = os.path.dirname(echt)
    if os.path.basename(boven) == ".worktrees":
        return os.path.basename(os.path.dirname(boven))
    return os.path.basename(echt)


def allowlist_weigering(allowlist, worktree):
    """(echt pad, reden). Reden is None als het echte pad (symlinks opgelost) onder devloop_map() ligt
    en allowlist-<project>.json heet (project volgens project_naam). Lees daarna alleen het echte pad."""
    echt = os.path.realpath(allowlist)
    try:
        map_ = os.path.realpath(devloop_map())
    except KeyError as e:
        fout("passwd", f"geen passwd-regel voor deze gebruiker: {e}")
    if os.path.commonpath([echt, map_]) != map_:
        return echt, f"allowlist ligt niet onder {map_}"
    verwacht = f"allowlist-{project_naam(worktree)}.json"
    if os.path.basename(echt) != verwacht:
        return echt, f"allowlist moet {verwacht} heten (naam van het project)"
    return echt, None


def lees_allowlist(echt):
    d = json.loads(lees_bestand(echt, MAX_KLEIN))
    if not isinstance(d, dict):
        raise ValueError("allowlist is geen object")
    return set(d["exact"])


# ---------- werkmap, key, paden ----------

def bepaal_werkmap(worktree):
    """GR-b: (soort, hoofd, naam). soort `hoofd` of `gekoppeld`. Anders FOUT onbekende_worktree; symlinks onder .worktrees: FOUT."""
    echt = os.path.realpath(worktree)
    if not os.path.isdir(echt):
        fout("onbekende_worktree", f"werkmap bestaat niet: {worktree}")
    r = run_git(echt, "worktree", "list", "--porcelain")
    if r.returncode != 0:
        fout("onbekende_worktree", "git worktree list faalt: geen git-werkmap")
    paden = [regel[9:] for regel in r.stdout.splitlines() if regel.startswith("worktree ")]
    if not paden or len(paden) > MAX_WORKTREES:
        fout("onbekende_worktree", "geen of te veel worktrees in de lijst (fail-closed)")
    hoofd = os.path.realpath(paden[0])
    if echt == hoofd:
        return "hoofd", hoofd, os.path.basename(hoofd)
    naam = os.path.basename(echt)
    if not any(os.path.realpath(p) == echt for p in paden[1:]):
        fout("onbekende_worktree", f"{naam} is geen geregistreerde worktree van {hoofd}")
    wmap = os.path.join(hoofd, ".worktrees")
    if not os.path.isdir(wmap) and not os.path.islink(wmap):
        fout("onbekende_worktree", f"{naam} staat niet onder {wmap}")
    for pad in (wmap, os.path.join(wmap, naam)):
        if os.path.islink(pad) or not os.path.isdir(pad):
            fout("symlink", f"{pad} is een symlink of geen echte map")
    if os.path.realpath(os.path.join(wmap, naam)) != echt or naam.startswith("plan-"):
        fout("onbekende_worktree", f"{naam} is geen taak-, integratie- of featurewerkmap onder {wmap}")
    return "gekoppeld", hoofd, naam


def verwachte_key(naam):
    """G-7: taakworktree <E>-<T> -> T; <E>-integratie en <E>-feature -> E. None als de naam geen werkmap van de loop is."""
    for achtervoegsel in ("-integratie", "-feature"):
        if naam.endswith(achtervoegsel) and JIRA_KEY.fullmatch(naam[:-len(achtervoegsel)]):
            return naam[:-len(achtervoegsel)]
    m = TAAK_NAAM.fullmatch(naam)
    return m.group(2) if m else None


def beheerd_pad(hoofd, naam, pad, maak=False):
    """G-4: het echte pad onder <hoofd>/<naam> (.devloop). Elke map vanaf <naam> krijgt een lstat: een symlink is een fout.
    Geeft het pad terug; met maak=True worden ontbrekende mappen met 0700 aangemaakt (<naam> zelf moet bestaan)."""
    basis = os.path.join(hoofd, naam)
    delen = os.path.abspath(pad).split(os.sep)
    for i, d in enumerate(delen):
        if d != naam or os.path.realpath(os.sep.join(delen[:i + 1]) or os.sep) != basis:
            continue
        huidig = os.sep.join(delen[:i + 1])
        try:
            st = os.lstat(huidig)
        except FileNotFoundError:
            infra("devloop_onbruikbaar", f"{basis} ontbreekt")
        if not stat.S_ISDIR(st.st_mode):
            infra("devloop_onbruikbaar", f"{basis} is geen echte map (symlink?)")
        echt = basis
        for c in delen[i + 1:]:
            huidig, echt = os.path.join(huidig, c), os.path.join(echt, c)
            try:
                st = os.lstat(huidig)
            except FileNotFoundError:
                if not maak:
                    continue
                os.mkdir(echt, 0o700)
                continue
            if not stat.S_ISDIR(st.st_mode):
                fout("log_dir_symlink", f"{huidig} is een symlink of geen map")
        return echt
    fout("log_dir_buiten_devloop", f"{pad} ligt niet onder {basis}")


def maak_logsubmap(hoofd, log_dir):
    """G-11: <log_dir>/<n>, n = hoogste + 1 (hoogstens 99); bij een botsing het volgende nummer."""
    basis = beheerd_pad(hoofd, ".devloop", log_dir)   # eerst controleren, pas daarna aanmaken
    rel = os.path.relpath(basis, os.path.join(hoofd, ".devloop"))
    if rel == "." or rel.split(os.sep)[0] in ("lopend", "omgeving"):
        fout("log_dir_gereserveerd", f"--log-dir mag .devloop, lopend of omgeving (of daaronder) niet zijn: {log_dir}")
    beheerd_pad(hoofd, ".devloop", log_dir, maak=True)
    try:
        bestaand = [int(n) for n in os.listdir(basis) if n.isdigit()]
        for n in range(max(bestaand, default=0) + 1, MAX_LOGMAP_NR + 1):
            try:
                os.mkdir(os.path.join(basis, str(n)), 0o700)
                return os.path.join(basis, str(n))
            except FileExistsError:
                continue
    except OSError as e:
        infra("logmap_niet_te_maken", f"logmap niet aan te maken: {e}")
    infra("logmap_vol", f"geen vrij nummer (hoogstens {MAX_LOGMAP_NR}) in {basis}")


def risico_config(cwd):
    r = run_git(cwd, "config", "--list", "--show-scope")
    gevonden = []
    for regel in r.stdout.splitlines() if r.returncode == 0 else []:
        scope, _, rest = regel.partition("\t")
        sleutel, _, waarde = rest.partition("=")
        if scope in ("local", "worktree") and (RISICO_CONFIG.match(sleutel) or
                                               (re.fullmatch(r"(?i)remote\..*\.(url|pushurl)", sleutel) and "::" in waarde)):
            gevonden.append(sleutel)
    return gevonden


def eis_schoon(worktree, soort):
    """GR-c. Riskante config: GEWEIGERD. Niet-lege `git status --porcelain -uall`: (VUIL-uitvoer, 1). Anders None.
    Op de hoofdworktree telt .devloop (eigen merkteken en logs) niet mee."""
    risico = risico_config(worktree)
    if risico:
        uit({"uitslag": "GEWEIGERD", "uitkomst": "riskante_config", "uitgevoerd": False, "sleutels": risico,
             "reden": "de config van de werkmap bevat instellingen die code laten draaien of verkeer omleiden"}, 2)
    spec = ["--", ".", ":(exclude).devloop"] if soort == "hoofd" else []
    r = run_git(worktree, "status", "--porcelain", "-uall", *spec)
    if r.returncode != 0:
        infra("git_status_faalt", "git status faalde")
    regels = [x for x in r.stdout.splitlines() if x]
    if not regels:
        return None
    return {"uitslag": "VUIL", "uitkomst": "vuil", "vuil": regels[:MAX_VUIL], "aantal_vuil": len(regels),
            "volgende": "terug naar de bouwer (geen gatesronde)", "telt_als_herstelronde": False, "uitgevoerd": False}, 1


# ---------- cli ----------

def invoerfout(reden):
    uit({"uitslag": "FOUT", "uitkomst": "invoerfout", "reden": reden, "uitgevoerd": False}, 2)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        invoerfout(message)


def maak_parser():
    p = Parser(prog="gate-runner", add_help=False)
    p.add_argument("opdracht", choices=("run", "valideer"))
    p.add_argument("--worktree", required=True)
    p.add_argument("--log-dir")
    p.add_argument("--key")
    p.add_argument("--gate", action="append", default=[], help="label=commando")
    p.add_argument("--brief", help="task-brief.md met controlecommando")
    p.add_argument("--basis", help="sha van de basis; package.json-scripts worden daaruit gelezen")
    p.add_argument("--allowlist", help="JSON {\"exact\": [commando, ...]}; alleen onder ~/.config/devloop/ (allowlist-<project>.json)")
    p.add_argument("--eis-schoon", action="store_true", dest="eis_schoon")
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--home", help="andere HOME voor het project-commando (bv. lege map)")
    p.add_argument("--env-behoud", action="append", default=[])
    return p


def valideer_gates(a, scripts, exact):
    plan, geweigerd = [], []
    gates = []
    for g in a.gate:
        label, _, c = g.partition("=")
        gates.append((label, c))
    if a.brief:
        gates += [(f"controle{i + 1}", c) for i, c in enumerate(commando_uit_brief(a.brief))]
    if not gates:
        fout("geen_commandos", "geen commando's opgegeven")
    for label, c in gates:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", label):
            geweigerd.append({"gate": label, "commando": c, "reden": "ongeldig label"})
            continue
        argv, reden = valideer(c, scripts, exact, a.worktree, a.basis)
        (plan.append((label, c, argv)) if argv else geweigerd.append({"gate": label, "commando": c, "reden": reden}))
    return plan, geweigerd


def _main(argv):
    a = maak_parser().parse_args(argv)
    if a.timeout < 1:
        invoerfout("--timeout moet minstens 1 zijn")
    if a.key is not None and (len(a.key) > 32 or not JIRA_KEY.fullmatch(a.key)):
        invoerfout("--key moet een Jira-key zijn, bijvoorbeeld AB-12")
    if a.opdracht == "run" and (not a.key or not a.log_dir):
        invoerfout("run vraagt --key en --log-dir")
    if a.basis is not None and not BASIS_SHA.fullmatch(a.basis):
        invoerfout("--basis moet een commit-sha (7 tot 64 hexadecimale tekens) zijn")
    soort, hoofd, naam = bepaal_werkmap(a.worktree)
    if a.opdracht == "run" and soort == "gekoppeld":
        verwacht = verwachte_key(naam)
        if verwacht is None:
            fout("onbekende_worktree", f"{naam} is geen taak-, integratie- of featurewerkmap")
        if a.key != verwacht:
            fout("key_past_niet", f"--key {a.key} past niet bij {naam} (verwacht {verwacht})")

    if a.opdracht == "valideer":
        return _valideer(a)
    logmap = maak_logsubmap(hoofd, a.log_dir)
    oud = {s: signal.signal(s, gestopt_handler) for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)}
    mt = Merkteken(hoofd, a.key, "gates", None)
    try:
        try:
            mt.maak()
        except MerkertekenFout as e:
            infra("merkteken_fout", str(e), logmap=logmap)
        res = _run(a, soort, hoofd, naam, logmap, mt)
    except MerkertekenFout as e:
        res = ({"uitslag": "INFRASTRUCTUUR", "uitkomst": "merkteken_fout", "reden": str(e), "telt_als_herstelronde": False,
                "logmap": logmap}, 3)
    except Gestopt:
        res = ({"uitslag": "INFRASTRUCTUUR", "uitkomst": "gestopt", "reden": "gestopt door een signaal",
                "telt_als_herstelronde": False, "logmap": logmap}, 3)
    except SystemExit:
        raise
    finally:
        for s in oud:
            signal.signal(s, signal.SIG_IGN)   # geen onderbreking tijdens het wissen
        mt.wis()
        for s, h in oud.items():
            signal.signal(s, h)
    uit(*res)


def _allowlist_en_validatie(a):
    echt = None
    if a.allowlist:
        echt, reden = allowlist_weigering(a.allowlist, a.worktree)
        if reden:
            uit({"uitslag": "GEWEIGERD", "reden": reden, "uitgevoerd": False}, 2)
    try:
        exact = lees_allowlist(echt) if echt else set()
        scripts = basis_scripts(a.worktree, a.basis)
        plan, geweigerd = valideer_gates(a, scripts, exact)
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as e:
        fout("invoer", str(e))
    if geweigerd:
        afw = any(g["reden"].startswith("AFWIJKING") for g in geweigerd)
        uit({"uitslag": "AFWIJKING" if afw else "GEWEIGERD", "geweigerd": geweigerd, "uitgevoerd": False}, 2)
    return plan


def _valideer(a):
    plan = _allowlist_en_validatie(a)
    uit({"uitslag": "OK", "uitgevoerd": False, "commandos": [c for _, c, _ in plan]}, 0)


def _run(a, soort, hoofd, naam, logmap, mt):
    if a.eis_schoon:
        vuil = eis_schoon(a.worktree, soort)
        if vuil:
            vuil[0]["logmap"] = logmap
            return vuil
    plan = _allowlist_en_validatie(a)
    variabelen, omgeving = {}, None
    if soort == "gekoppeld":
        omgeving = os.path.join(hoofd, ".devloop", "omgeving", naam + ".env")
        beheerd_pad(hoofd, ".devloop", os.path.dirname(omgeving))   # symlink als tussenmap: FOUT (het bestand zelf: O_NOFOLLOW)
        try:
            variabelen = dict(lees_omgeving(omgeving))
        except FileNotFoundError:
            infra("omgeving_ontbreekt", f"omgevingsbestand ontbreekt: {omgeving}", logmap=logmap)
        except (OSError, ValueError) as e:
            fout("omgeving_ongeldig", f"omgevingsbestand onbruikbaar: {e}", omgeving=omgeving)
    env = schone_omgeving(a.env_behoud, a.home, variabelen)
    res = []
    for n, (label, c, argv) in enumerate(plan, 1):
        log = os.path.join(logmap, f"{n:02d}-{label}.log")
        staat, rc, reden, sec = draai(argv, a.worktree, log, a.timeout, env, mt)
        if staat == "pass" and (label == "suite" or argv[1:2] == ["test"]):
            with open(log, errors="replace") as f:
                if GEEN_TESTS.search(f.read()):
                    staat, reden = "fail", "geen tests gedraaid"
        with open(log, "rb") as f:
            data = f.read()
        res.append({"gate": label, "commando": c, "uitslag": {"pass": "PASS", "fail": "FAIL", "infra": "INFRA"}[staat],
                    "exitcode": rc, "reden": reden, "seconden": round(sec, 2), "log": log,
                    "log_sha256": hashlib.sha256(data).hexdigest()})
    if any(r["uitslag"] == "FAIL" for r in res):
        totaal, code, volgende, herstel = "rood", 1, "terug naar de bouwer", True
    elif any(r["uitslag"] == "INFRA" for r in res):
        totaal, code, volgende, herstel = "infrastructuur", 3, "herplannen (geen herstelronde)", False
    else:
        totaal, code, volgende, herstel = "groen", 0, "toetsing (G-06)", False
    uitv = {"uitslag": totaal.upper(), "gate": "G-05", "uitkomst": totaal, "volgende": volgende,
            "telt_als_herstelronde": herstel, "logmap": logmap, "resultaten": res}
    if omgeving:
        uitv.update(omgeving=omgeving, variabelen_namen=list(variabelen))
    return uitv, code


def main(argv=None):
    try:
        _main(argv)
    except SystemExit:
        raise
    except Gestopt:
        infra("gestopt", "gestopt door een signaal")
    except BaseException as e:   # G-2: alleen het type, geen traceback
        uit({"uitslag": "FOUT", "uitkomst": "interne_fout", "reden": type(e).__name__}, 2)


if __name__ == "__main__":
    main()
