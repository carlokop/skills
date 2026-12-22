"""regels-opruimen: verwijdert (na archiveren) het regelbestand van een afgeronde of verlaten feature.

Python 3, alleen standaardbibliotheek, geen netwerk, geen git.
Aanroep: python3 -I regels-opruimen.py --regelmap M --project P (--lijst | --feature F --reden afgerond|verlaten) [--toepassen]
Standaard dry-run. Exit 0 = OK (ook dry-run), 1 = geweigerd, 2 = invoerfout.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import stat
import sys

NAAM = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
MAX_BYTES = 256 * 1024
ARCHIEFMAP = "archief"


def uit(obj, code=0):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def weiger(reden, **extra):
    uit(dict({"resultaat": "GEWEIGERD", "reden": reden, "gewijzigd": False}, **extra), 1)


def nu():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def geldige_naam(n):
    return bool(NAAM.match(n)) and ".." not in n and not n.endswith(".json")


def binnen(pad, wortel):
    return os.path.commonpath([pad, wortel]) == wortel and pad != wortel


def lees_regelbestand(pad, verwachte_feature):
    """Geeft (inhoud_bytes, regels, fout). Raakt alleen een gewoon bestand aan: geen symlink, geen hardlink."""
    try:
        st = os.lstat(pad)
    except FileNotFoundError:
        return None, None, "regelbestand bestaat niet"
    if stat.S_ISLNK(st.st_mode):
        return None, None, "regelbestand is een symlink"
    if not stat.S_ISREG(st.st_mode):
        return None, None, "regelbestand is geen gewoon bestand"
    if st.st_nlink != 1:
        return None, None, "regelbestand heeft meerdere harde links"
    if st.st_size > MAX_BYTES:
        return None, None, "regelbestand is te groot voor een regelbestand"
    fd = os.open(pad, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as f:
        data = f.read(MAX_BYTES + 1)
    try:
        r = json.loads(data.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return data, None, "geen geldige JSON"
    if not isinstance(r, dict):
        return data, None, "schema: geen object"
    if r.get("versie") != 1:
        return data, None, "schema: versie is niet 1"
    if r.get("feature") != verwachte_feature:
        return data, None, "schema: veld feature komt niet overeen met de bestandsnaam"
    for k in ("hoofdcheckout", "worktree"):
        if not isinstance(r.get(k), str) or not r[k]:
            return data, None, f"schema: {k} ontbreekt of is geen tekst"
    if not isinstance(r.get("agents"), dict):
        return data, None, "schema: agents ontbreekt of is geen object"
    return data, r, None


def projectmap(regelmap, project):
    """Realpath van de projectmap, of een weigering. De map zelf mag geen symlink zijn."""
    wortel = os.path.realpath(regelmap)
    if not os.path.isdir(wortel):
        uit({"resultaat": "INVOERFOUT", "reden": "regelmap bestaat niet of is geen map"}, 2)
    if not geldige_naam(project):
        weiger("ongeldige projectnaam")
    pm = os.path.join(wortel, project)
    try:
        st = os.lstat(pm)
    except FileNotFoundError:
        weiger("projectmap bestaat niet in de regelmap")
    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
        weiger("projectmap is een symlink of geen map")
    if os.path.realpath(pm) != pm or not binnen(pm, wortel):
        weiger("projectmap valt na realpath buiten de regelmap")
    return wortel, pm


def worktree_bestaat(r):
    return os.path.lexists(r["worktree"])


def cmd_lijst(wortel, pm):
    items = []
    for naam in sorted(os.listdir(pm)):
        if not naam.endswith(".json"):
            continue
        feature = naam[:-5]
        _, r, fout = lees_regelbestand(os.path.join(pm, naam), feature) if geldige_naam(feature) else (None, None, "ongeldige naam")
        if fout:
            items.append({"bestand": naam, "geldig": False, "reden": fout, "aanraakbaar": False})
        else:
            bestaat = worktree_bestaat(r)
            items.append({"bestand": naam, "geldig": True, "worktree": r["worktree"], "worktree_bestaat": bestaat,
                          "hint": "worktree is weg: mogelijk verlaten of afgerond; alleen een expliciete --feature en --reden ruimt op"
                          if not bestaat else "worktree bestaat: loopt", "aanraakbaar": not bestaat})
    uit({"resultaat": "OK", "opdracht": "lijst", "gewijzigd": False, "regelbestanden": items})


def schrijf_event(pad, feature, reden, verwijzing, sha):
    regel = {"ts": nu(), "feature": feature, "taak": "", "stap": "opruimen", "agent": "regels-opruimen",
             "actie": f"regelbestand opgeruimd ({reden})", "verwijzing": verwijzing, "resultaat": "gearchiveerd en verwijderd",
             "sha256": sha}
    fd = os.open(pad, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW, 0o644)
    with os.fdopen(fd, "ab") as f:
        f.write((json.dumps(regel, ensure_ascii=False) + "\n").encode())


def main():
    p = argparse.ArgumentParser(prog="regels-opruimen", description=__doc__)
    p.add_argument("--regelmap", required=True)
    p.add_argument("--project", required=True)
    p.add_argument("--lijst", action="store_true", help="alleen lezen: toon de regelbestanden van het project")
    p.add_argument("--feature")
    p.add_argument("--reden", choices=("afgerond", "verlaten"))
    p.add_argument("--toepassen", action="store_true", help="zonder dit is het een dry-run")
    p.add_argument("--events", help="optioneel: pad naar een events.jsonl (bijv. <hoofdcheckout>/.devloop/events.jsonl); standaard <regelmap>/archief/events.jsonl")
    a = p.parse_args()

    if a.lijst:
        if a.feature or a.reden or a.toepassen:
            uit({"resultaat": "INVOERFOUT", "reden": "--lijst combineert niet met --feature, --reden of --toepassen"}, 2)
        wortel, pm = projectmap(a.regelmap, a.project)
        cmd_lijst(wortel, pm)
    if not a.feature or not a.reden:
        uit({"resultaat": "INVOERFOUT", "reden": "--feature en --reden zijn verplicht (een feature geldt alleen als afgerond of verlaten als de aanroeper dat zegt)"}, 2)
    if not geldige_naam(a.feature):
        weiger("ongeldige featurenaam")
    wortel, pm = projectmap(a.regelmap, a.project)

    bron = os.path.join(pm, a.feature + ".json")
    if os.path.realpath(os.path.dirname(bron)) != pm or not binnen(bron, wortel):
        weiger("pad valt buiten de regelmap")
    data, r, fout = lees_regelbestand(bron, a.feature)
    if fout:
        weiger(fout)
    if worktree_bestaat(r):
        weiger("worktree bestaat nog: de feature loopt; ruim eerst de worktree op (worktree-lifecycle opruim)", worktree=r["worktree"])

    sha = hashlib.sha256(data).hexdigest()
    archief = os.path.join(wortel, ARCHIEFMAP)
    stempel = datetime.datetime.now().strftime("%Y%m%dT%H%M%S")
    # plat in een map zonder submappen en zonder .json-eind: de padhook leest dat niet als regelbestand en ziet geen onbekende indeling
    doel = os.path.join(archief, f"{a.project}__{a.feature}__{stempel}.bak")
    events = a.events or os.path.join(archief, "events.jsonl")
    plan = {"regelbestand": bron, "reden": a.reden, "sha256": sha, "archiefkopie": doel, "eventlog": events}
    if not a.toepassen:
        uit(dict({"resultaat": "DRY-RUN", "gewijzigd": False, "let_op": "niets gedaan; herhaal met --toepassen"}, **plan))

    if a.events and (os.path.basename(events) != "events.jsonl" or not os.path.isdir(os.path.dirname(os.path.abspath(events)))):
        weiger("--events moet een bestaande map hebben en events.jsonl heten")
    if os.path.lexists(archief):
        st = os.lstat(archief)
        if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
            weiger("archiefmap is een symlink of geen map")
    else:
        os.mkdir(archief, 0o700)
    if os.path.realpath(archief) != archief or not binnen(archief, wortel):
        weiger("archiefmap valt buiten de regelmap")
    try:
        fd = os.open(doel, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    except FileExistsError:
        weiger("archiefkopie bestaat al (niet overschrijven); probeer het over een seconde opnieuw")
    with os.fdopen(fd, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    with open(doel, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != sha:
            weiger("archiefkopie komt niet overeen met het origineel; origineel niet verwijderd")
    # de bytes die we archiveerden zijn de bytes die we gaan verwijderen
    with open(bron, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != sha:
            weiger("regelbestand is tijdens het opruimen gewijzigd; niets verwijderd (archiefkopie blijft staan)")
    try:
        schrijf_event(events, a.feature, a.reden, doel, sha)
    except OSError as e:
        weiger(f"logregel schrijven mislukt ({e}); origineel niet verwijderd, archiefkopie staat er", archiefkopie=doel)
    os.unlink(bron)
    uit(dict({"resultaat": "OPGERUIMD", "gewijzigd": True,
              "herstel": f"cp {doel} {bron}  (handmatig; kopieer terug onder de oorspronkelijke naam)"}, **plan))


if __name__ == "__main__":
    main()
