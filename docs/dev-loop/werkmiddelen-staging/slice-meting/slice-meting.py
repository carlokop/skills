#!/usr/bin/env python3
"""slice-meting (CONCEPT, niet geactiveerd). Zie README.md.

Gebruik: python3 -I slice-meting.py <runmap> [...]
Leest per runmap journal.jsonl en de agent-transcripts en print per slice een regel: duur per stap, testaanroepen,
tijd in runs en tijd tussen runs. Alleen lezen, alleen standaardbibliotheek.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SLICE = re.compile(r"docs/slices/([A-Za-z._-]*\d[A-Za-z0-9._-]*?)\.md")   # met cijfer: SL-n is een plaatshouder
# Een testaanroep: een testrunner op de plaats van een opdracht, dus niet een grep naar "dotnet test".
TEST = re.compile(r"""(?:^|[;&({\n]|\|\|)\s*(?:\w+=\S*\s+|(?:time|do|then)\s+|env\s+(?:-u\s+\S+\s+)*|timeout\s+(?:-\S+\s+)*\S+\s+)*(?:
    dotnet\s+test\b
    | (?:npm|npx|pnpm|yarn)\s[^;&|\n]*\b(?:test|vitest|e2e|coverage)\b
    | \S*\bvitest\b | \S*\bplaywright\s+test\b | node\s+--test\b
    | (?:python3?\s+(?:-\S+\s+)*)?\S*(?:gate-runner\.py|\bpytest|\btest_\w+\.py)\b)""", re.X)
# shortcut: een gat van meer dan 60 s zonder agent telt als stilstand (hervatte run), ophogen als het script zelf wacht
STILSTAND = 60


def regels(pad):
    """Leesbare JSON-regels; een half geschreven regel van een afgebroken agent telt niet mee."""
    for regel in pad.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            o = json.loads(regel)
        except ValueError:
            continue
        if isinstance(o, dict):
            yield o


def lees_agent(pad):
    """(start, eind) of None als de tijd onbekend is, aantal testaanroepen, slice-id uit de opdracht of None."""
    tijden, tests, opdracht, gestart = [], 0, "", False
    try:
        rijen = list(regels(pad))
    except OSError:
        return None, 0, None
    for o in rijen:
        if o.get("type") not in ("user", "assistant"):
            continue
        inhoud = (o.get("message") or {}).get("content")
        # Regels vóór het eerste assistant-bericht kunnen de tijd van een eerdere run dragen.
        gestart = gestart or o["type"] == "assistant"
        if not gestart:
            opdracht = inhoud if isinstance(inhoud, str) else json.dumps(inhoud)
            continue
        try:
            tijden.append(datetime.fromisoformat(o["timestamp"].replace("Z", "+00:00")).timestamp())
        except (KeyError, AttributeError, ValueError):
            tijden.append(None)
        for b in inhoud if isinstance(inhoud, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Bash":
                tests += bool(TEST.search(str((b.get("input") or {}).get("command", ""))))
    bekend = tijden and None not in tijden and max(tijden) > tijden[0]
    m = SLICE.search(opdracht)
    return (tijden[0], max(tijden)) if bekend else None, tests, m and m[1]


def slice_uit_json(runmap):
    try:
        args = json.loads((runmap.parents[2] / "workflows" / f"{runmap.name}.json").read_text(encoding="utf-8"))["args"]
        for _ in range(2):  # slice-build aanvaardt args als tekst, ook dubbel verpakt
            args = json.loads(args) if isinstance(args, str) else args
        return args["slice"] or None
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        return None


def stapnaam(label):
    for patroon, naam in ((r"ac-.*", "ac"), (r"neo-fix-(.*)", r"fix-\1"), (r"neo-.*", "bouw")):
        if re.fullmatch(patroon, label):
            return re.sub(patroon + r"\Z", naam, label)
    return label


def lees_run(runmap, gezien):
    agents, klaar = {}, set()
    for o in regels(runmap / "journal.jsonl"):
        if o.get("type") == "started" and o["agentId"] not in gezien:
            gezien.add(o["agentId"])
            agents[o["agentId"]] = stapnaam(o.get("label") or "onbekend")
        elif o.get("type") == "result":
            klaar.add(o["agentId"])
    uit, namen = [], set()
    for aid, stap in agents.items():
        tijd, tests, naam = lees_agent(runmap / f"agent-{aid}.jsonl")
        namen.add(naam)
        uit.append({"stap": stap, "tijd": tijd, "tests": tests, "afgebroken": aid not in klaar})
    naam = slice_uit_json(runmap) or "+".join(sorted(namen - {None})) or "onbekend"
    return naam, uit


def blokken(tijden, gat=0):
    """Voegt overlappende (of hoogstens gat seconden uiteen liggende) tijden samen."""
    uit = []
    for a, b in sorted(tijden):
        if uit and a - uit[-1][1] <= gat:
            uit[-1][1] = max(uit[-1][1], b)
        else:
            uit.append([a, b])
    return uit


def som(bl):
    return sum(b - a for a, b in bl)


def duur(s):
    if s < 60:
        return f"{s:.0f} s"
    return (f"{s / 60:.1f} min" if s < 3600 else f"{s / 3600:.1f} u").replace(".", ",")


def met_onbekend(tijden):
    """Duur van een groep agents; onbekende tijd staat er los bij en is nooit 0."""
    bekend = [t for t in tijden if t]
    onbekend = len(tijden) - len(bekend)
    if not bekend:
        return "onbekend"
    return duur(som(blokken(bekend))) + (f" + {onbekend} onbekend" if onbekend else "")


def regel(naam, runs):
    agents = [a for r in runs for a in r]
    stappen = {}
    for a in agents:
        stappen.setdefault(a["stap"], []).append(a["tijd"])
    actief = blokken([b for r in runs for b in blokken([a["tijd"] for a in r if a["tijd"]], STILSTAND)])
    onbekend = sum(not a["tijd"] for a in agents)
    in_runs, tussen = "onbekend", "onbekend"
    if actief:
        in_runs = duur(som(actief)) + (f" + {onbekend} agent(s) onbekend" if onbekend else "")
        gaten = [(b[0] - a[1], a[1], b[0]) for a, b in zip(actief, actief[1:])]
        tussen = duur(sum(g[0] for g in gaten))
        if gaten:
            lang, van, tot = max(gaten)
            van, tot = (datetime.fromtimestamp(t).strftime("%d-%m %H:%M") for t in (van, tot))
            tussen += f" (langste {duur(lang)}: {van} tot {tot})"
    afgebroken = sum(a["afgebroken"] for a in agents)
    return (f"{naam}: {len(runs)} run(s), {len(agents)} agents ({afgebroken} afgebroken) | in runs {in_runs} | "
            f"tussen runs {tussen} | {sum(a['tests'] for a in agents)} testaanroepen | "
            + (", ".join(f"{s} {met_onbekend(t)}" for s, t in stappen.items()) or "geen stappen"))


def main(argv):
    runmappen = list(dict.fromkeys(Path(a).resolve() for a in argv))
    fout = [str(p) for p in runmappen if not (p / "journal.jsonl").is_file()]
    if not runmappen or fout:
        print("gebruik: slice-meting.py <runmap> [...]" if not fout
              else "geen journal.jsonl in: " + ", ".join(fout), file=sys.stderr)
        return 2
    slices, gezien = {}, set()
    for r in runmappen:
        naam, agents = lees_run(r, gezien)
        slices.setdefault(naam, []).append(agents)
    for naam, runs in slices.items():
        print(regel(naam, runs))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
