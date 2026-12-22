# regels-opruimen (BOUWPLAN B8, de opruimstap voor regelbestanden)

> **Niet activeren (CHG-208, doorvoerstap 7, 2026-12-15).** Ruimt regelbestanden van de padhook op, die niet in de loop zit.

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd, niet in Claude Code getest.** Bron: 02-agents.md par. 3.2 (regelbestand per feature in `~/.config/devloop/regels/<project>/<feature>.json`, schema in par. 4 en `padhook/regels.voorbeeld.json`), BOUWPLAN B8 en de risicotabel ("een regelbestand van een afgeronde feature blijft staan").

**Waarom:** een oud regelbestand laat de padhook Neo, Trace en de planner ook in andere projecten weigeren. Tot nu ruimde de hoofdsessie dat met de hand op. Dit script doet het veilig en herstelbaar.

Python 3, alleen standaardbibliotheek, geen netwerk, **geen git**. Aanroep: `python3 -I regels-opruimen.py --regelmap <map> --project <project> ...`. Uitvoer: JSON op stdout. **Exitcode:** 0 = OK (ook een dry-run), 1 = geweigerd, 2 = invoerfout.

| Aanroep | Gedrag |
|---|---|
| `--lijst` | alleen lezen: per `*.json` in de projectmap of het een geldig regelbestand is en of de worktree nog bestaat (`aanraakbaar` = geldig en worktree weg). Een hint, geen besluit |
| `--feature F --reden afgerond\|verlaten` | **dry-run (standaard):** toont wat er zou gebeuren (regelbestand, sha256, archiefkopie, logbestand) en wijzigt niets, ook geen archiefmap |
| idem `--toepassen` | kopieert het regelbestand naar `<regelmap>/archief/<project>__<feature>__<tijd>.bak` (nieuw bestand, nooit overschrijven, daarna byte-voor-byte gecontroleerd), schrijft een logregel, verwijdert dan pas het origineel |
| `--events PAD` | optioneel: eigen `events.jsonl`, bijvoorbeeld `<hoofdcheckout>/.devloop/events.jsonl`. Naam moet `events.jsonl` zijn, de map moet bestaan, een symlink wordt geweigerd. Standaard `<regelmap>/archief/events.jsonl` (het script schrijft dus niets buiten de regelmap, tenzij jij dit pad meegeeft) |

## Wanneer is een feature "afgerond"?

Alleen als de aanroeper het zegt: `--feature` en `--reden` zijn verplicht, er is geen automatische opruiming. **Besloten om de git-detectie (worktree weg en branch gemerged) weg te laten:** het regelbestand bevat geen branchnaam, de `hoofdcheckout` daarin komt uit een bestand dat agents kunnen wijzigen, en git in zo'n repo draaien (filters, hooks) is precies het risico dat de andere werkmiddelen moeten afdekken. De hoofdsessie weet bij het afronden welke feature het is en vraagt Carlo om bevestiging; `--lijst` helpt met de hint "worktree is weg".

## Wat het script weigert (exit 1, niets gewijzigd)

- **Een lopende feature:** bestaat het pad `worktree` uit het regelbestand nog (ook als symlink), dan is de feature niet af. Ruim eerst de worktree op met `worktree-lifecycle opruim`. Dit geldt ook voor `--reden verlaten`.
- **Pad buiten de regelmap:** project- en featurenaam moeten `[A-Za-z0-9][A-Za-z0-9._-]{0,63}` zijn, zonder `..`, zonder `/`, niet eindigend op `.json`; de projectmap mag geen symlink zijn en haar realpath moet onder de realpath van de regelmap vallen; het regelbestand mag geen symlink zijn, moet een gewoon bestand zijn met precies een harde link en maximaal 256 KiB; de archiefmap mag geen symlink zijn.
- **Verkeerde naam of schema:** het bestand heet `<feature>.json` en bevat een JSON-object met `versie` 1, `feature` gelijk aan de bestandsnaam, tekst in `hoofdcheckout` en `worktree`, en een object `agents`. Overige velden worden niet beoordeeld. Een bestand dat dat niet haalt wordt nooit aangeraakt (ook niet gearchiveerd).
- Origineel is tijdens het opruimen gewijzigd; archiefkopie al aanwezig; logregel schrijven mislukt: dan blijft het origineel staan.

## Herstellen

Het archief is een gewone kopie. Handmatig: `cp <regelmap>/archief/<project>__<feature>__<tijd>.bak <regelmap>/<project>/<feature>.json`. De uitvoer van `--toepassen` toont dat commando, en `sha256` in de logregel laat zien dat de kopie het origineel is.

**Indeling van het archief (belangrijk voor de padhook):** `lijst_regelbestanden` in `padhook/hook.py` leest elke `*.json` in de regelmap en in een projectmap als regelbestand, en weigert een map in een projectmap. Het archief is daarom een map `archief/` met alleen platte bestanden die op `.bak` en `.jsonl` eindigen, zodat de hook het negeert. Een project dat zelf `archief` heet kan niet (zou botsen); noem geen project zo.

## Logregel (conventie van `state-and-event-log`)

Een regel in `events.jsonl` met de velden `ts, feature, taak, stap, agent, actie, verwijzing, resultaat, sha256`: `taak` leeg, `stap` = `opruimen`, `agent` = `regels-opruimen`, `verwijzing` = pad van de archiefkopie, `sha256` = hash van het regelbestand. Open met `O_APPEND|O_NOFOLLOW`, een write.

## Testen

`cd regels-opruimen && python3 -I test_regels_opruimen.py` (tijdelijke map van het systeem, of `DEVLOOP_TESTMAP`). Zie `TESTUITSLAG.md`.

## Beperkingen

- Controle op het moment van de aanroep (geen slot tegen TOCTOU); alleen de hoofdsessie hoort dit aan te roepen, het script dwingt dat niet af. Alle agents draaien als dezelfde gebruiker en kunnen het archief of de regels ook met Bash wijzigen (02 par. 3.1).
- "Worktree bestaat niet meer" is een hint en geen bewijs van afronding; een verplaatste worktree lijkt verlaten. Daarom is de expliciete bevestiging verplicht.
- Het archief wordt niet automatisch opgeruimd of beperkt in grootte.
- Bij meerdere regelbestanden voor een hoofdcheckout beslist de hook met `"actief": true`; het script past `actief` niet aan en kijkt er niet naar.
- Niet gebouwd: opruimen van verdict- of rapportbestanden, de `.devloop/`-map en worktrees (dat doet `worktree-lifecycle`); een opdracht in `worktree-lifecycle` zelf (dit is een los script; samenvoegen kan later).
