#!/usr/bin/env python3
"""Voegt de hook en de weigerregels van het B4-pakket toe aan een settings.json.

Standaard: alleen laten zien wat er zou veranderen (er wordt niets geschreven).
Met --toepassen: eerst een back-up naast het bestand, dan schrijven, dan nalezen.
Alleen de standaardbibliotheek. Raakt niets anders aan dan de sleutels hooks.PreToolUse en permissions.deny.
"""
import json, os, shutil, sys, time

pakket = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
toepassen = "--toepassen" in args
args = [a for a in args if a != "--toepassen"]
pad = os.path.expanduser(args[0] if args else "~/.claude/settings.json")

def laad(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

instelling = laad(pad)
hook = laad(os.path.join(pakket, "hook-blok.json"))["hooks"]["PreToolUse"][0]
deny = laad(os.path.join(pakket, "deny-regels.json"))["permissions"]["deny"]

nieuw = json.loads(json.dumps(instelling))
meldingen = []

lijst = nieuw.setdefault("hooks", {}).setdefault("PreToolUse", [])
bestaat = any("devloop/bin/hook.py" in h.get("command", "") for e in lijst for h in e.get("hooks", []))
if bestaat:
    meldingen.append("hook: staat er al (niets toegevoegd)")
else:
    lijst.append(hook)
    meldingen.append("hook: toegevoegd onder hooks.PreToolUse")

huidig = nieuw.setdefault("permissions", {}).setdefault("deny", [])
toegevoegd = [r for r in deny if r not in huidig]
huidig.extend(toegevoegd)
meldingen.append("weigerregels: %d toegevoegd, %d stonden er al" % (len(toegevoegd), len(deny) - len(toegevoegd)))
for r in toegevoegd:
    meldingen.append("   + " + r)

print("Bestand:", pad)
for m in meldingen:
    print(m)
if not toepassen:
    print("\nNiets geschreven. Voeg --toepassen toe om dit echt te doen (er komt eerst een back-up).")
    sys.exit(0)

backup = pad + ".bak-voor-devloop-" + time.strftime("%Y%m%d-%H%M%S")
shutil.copy2(pad, backup)
tmp = pad + ".nieuw"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(nieuw, f, indent=2, ensure_ascii=False)
    f.write("\n")
laad(tmp)  # moet geldige JSON zijn, anders stopt het hier met een fout
os.replace(tmp, pad)
laad(pad)
print("\nKlaar. Back-up:", backup)
print("Terugdraaien: cp '%s' '%s'" % (backup, pad))
