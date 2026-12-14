#!/usr/bin/env python3
"""Zet de zes werkmiddelen van B7 en B8 in de map waar de loop ze verwacht.

Standaard: alleen laten zien wat er zou gebeuren (er wordt niets gemaakt of geschreven).
Met --toepassen: kopieert, en controleert daarna elk bestand met sha256 en byte-voor-byte.
Een bestaand bestand dat afwijkt krijgt eerst een back-up naast zich (.bak-voor-devloop-<tijd>).
Bewust niet erbij: rebase-push (wacht op B8b), de tests en de README's, en hook.py (dat is B4).
Gebruik: python3 -I zet-werkmiddelen.py [--doel MAP] [--toepassen]
Standaard doel: ~/.config/devloop/bin. Alleen de standaardbibliotheek.
"""
import hashlib, os, shutil, sys, time

staging = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# (map in staging, bestandsnaam). Elk script is zelfstandig en staat los in de doelmap.
LIJST = [
    ("integrity-check", "integrity-check.py"),
    ("worktree-lifecycle", "worktree-lifecycle.py"),
    ("state-and-event-log", "state-and-event-log.py"),
    ("gate-runner", "gate-runner.py"),
    ("decision-inbox", "decision-inbox.py"),
    ("regels-opruimen", "regels-opruimen.py"),
]

args = sys.argv[1:]
toepassen = "--toepassen" in args
doel = "~/.config/devloop/bin"
if "--doel" in args:
    i = args.index("--doel")
    if i + 1 >= len(args):
        sys.exit("--doel heeft een map nodig")
    doel = args[i + 1]
doel = os.path.abspath(os.path.expanduser(doel))


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def zelfde(a, b):
    with open(a, "rb") as f, open(b, "rb") as g:
        return f.read() == g.read()


print("Bron :", staging)
print("Doel :", doel, "(bestaat al)" if os.path.isdir(doel) else "(bestaat nog niet)")
acties = []
fout = False
for map_, naam in LIJST:
    bron = os.path.join(staging, map_, naam)
    if not os.path.isfile(bron):
        print("FOUT  %-26s bron ontbreekt: %s" % (naam, bron))
        fout = True
        continue
    dst = os.path.join(doel, naam)
    if os.path.islink(dst):
        print("FOUT  %-26s doel is een symlink; niets gedaan" % naam)
        fout = True
    elif not os.path.exists(dst):
        print("NIEUW %-26s sha256 %s" % (naam, sha(bron)[:16]))
        acties.append((bron, dst, False))
    elif zelfde(bron, dst):
        print("GELIJK %-25s staat er al, niets te doen" % naam)
    else:
        print("WIJKT AF %-23s bestaand bestand krijgt een back-up en wordt vervangen" % naam)
        acties.append((bron, dst, True))
if fout:
    sys.exit("Gestopt: los de meldingen hierboven op.")
if not toepassen:
    print("\nNiets geschreven. Voeg --toepassen toe om dit echt te doen.")
    sys.exit(0)

os.makedirs(doel, exist_ok=True)
stempel = time.strftime("%Y%m%d-%H%M%S")
for bron, dst, bestaat in acties:
    if bestaat:
        shutil.copy2(dst, dst + ".bak-voor-devloop-" + stempel)
    tmp = dst + ".nieuw"
    shutil.copyfile(bron, tmp)
    os.replace(tmp, dst)
print("\nControle (sha256 en byte-voor-byte):")
slecht = 0
for map_, naam in LIJST:
    bron, dst = os.path.join(staging, map_, naam), os.path.join(doel, naam)
    ok = os.path.isfile(dst) and sha(bron) == sha(dst) and zelfde(bron, dst)
    slecht += 0 if ok else 1
    print("%-6s %-26s %s" % ("gelijk" if ok else "FOUT", naam, sha(dst)[:16] if os.path.isfile(dst) else "ontbreekt"))
if slecht:
    sys.exit("Controle mislukt voor %d bestand(en)." % slecht)
print("Klaar. Terugdraaien: verwijder de zes bestanden, of zet een .bak-voor-devloop-%s terug." % stempel)
