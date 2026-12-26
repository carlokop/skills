# slice-meting

**Status: in gebruik sinds 2026-12-26** als `~/.config/devloop/bin/slice-meting.py`. Meet waar de tijd van een slice blijft, uit de runs van `slice-build`.

Python 3, alleen standaardbibliotheek, alleen lezen: `python3 -I slice-meting.py <runmap> [...]`

Een runmap is `~/.claude/projects/<project>/<sessie>/subagents/workflows/<run-id>`. Geef alle runs van een slice in één aanroep, anders ontbreekt de tijd ertussen. Een hervatte run is één runmap.

## Uitvoer

Eén regel per slice op stdout. Voorbeeld:

```
F2a: 2 run(s), 13 agents (1 afgebroken) | in runs 5,0 min | tussen runs 21,8 min (langste 21,3 min: 24-12 18:08 tot 24-12 18:30) | 2 testaanroepen | preflight 19 s, gates 1,4 min, ...
```

De hoofdsessie zet die regel na elke slice in `.devloop/metingen.md`, met de reden van de langste wachttijd erachter. Het werkmiddel schrijft zelf niets.

Exitcode 0 = gemeten; 2 = geen runmap opgegeven of een map zonder `journal.jsonl` (melding op stderr).

## Hoe er gemeten wordt

- **Tijd van een agent:** van het eerste assistant-bericht tot het laatste bericht. Regels daarvóór kunnen de tijd van een eerdere run dragen en tellen niet mee.
- **Stap:** het label van de agent, met alle `ac-*` samen als `ac`, `neo-fix-<bron>` als `fix-<bron>` en de overige `neo-*` als `bouw`. Gelijktijdige agents van een stap tellen van eerste start tot laatste einde; herhalingen worden opgeteld. Stappen kunnen tegelijk lopen (gates en guard), dus hun som kan hoger zijn dan de tijd in runs.
- **Tussen runs:** alle tijd zonder agent tussen de eerste en laatste agent van de slice. Ook een stilstand van meer dan 60 s binnen een hervatte run telt hier.
- **Slice-id:** uit `args.slice` in `<sessie>/workflows/<run-id>.json`, anders uit `docs/slices/<id>.md` in de opdracht van de agents (meer slices: `F2c+F2d`), anders `onbekend`.
- **Afgebroken:** een agent zonder resultaat in het journal, dus ook een agent die nog loopt.
- **Onbekend:** ontbreekt een tijd of is hij onleesbaar, dan staat er `onbekend`, nooit 0.
- **Dubbel:** een agent-id telt één keer, ook als hij in meer runmappen staat (cache).
- **Testaanroepen:** Bash-aanroepen die een testrunner of gate-runner starten; hoogstens één per aanroep. Dit is een patroonherkenning: tests die via een eigen script lopen, vallen erbuiten.

## Beperkingen

- Een agent die tijdens een lang commando is afgebroken, telt tot zijn laatste bericht; de echte duur kan langer zijn.
- De tijd tot het eerste antwoord van een agent telt niet mee (meestal enkele seconden).
- Een run zonder agents (bijvoorbeeld gestopt op foute args) heeft geen tijd en telt alleen als run.

## Test

`python3 -I test_slice_meting.py` (nagemaakte runmappen in een tijdelijke map).
