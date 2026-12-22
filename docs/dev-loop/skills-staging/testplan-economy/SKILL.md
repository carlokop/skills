---
name: testplan-economy
description: Maakt uit de acceptatiecriteria van een taakbrief een compact testplan als tabel (niveau, case-type, actie UITBREIDEN, AANPASSEN, NIEUW of SKIP) waarin bestaande tests eerst worden uitgebreid. Gebruik voor Trace bij het testplan van een taak, vóór er code is.
---

# Testplan-economie

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Elk criterium wordt gedekt, met zo min mogelijk nieuwe tests. Het testplan is het enige over tests dat toetsers lezen (04 §4).

## Invoer
`task-brief.md` (criteria AC-n, verwachte bestanden, stack) en de **bestaande tests** in de repo. Je leest geen productiecode voor het plan (trace.md r.23); testcode lezen mag en is nodig om te zien wat al gedekt is.

## Stappen
1. Per criterium één rij. Geen criterium zonder rij.
2. **Nodig?** Voor elk criterium: is het al gedekt door een bestaande test? Dan SKIP, met verwijzing naar de test.
3. **Eerst uitbreiden.** Kan een bestaande test het criterium erbij nemen, kies dan UITBREIDEN (of AANPASSEN als het gedrag bewust verandert, met reden). Alleen NIEUW als dat niet kan.
4. **Niveau:** het laagste niveau dat het criterium bewijst: unit, dan integratie, dan e2e. E2e alleen als het criterium over de keten gaat.
5. **Case-type:** happy, grens, fout; alleen de grens- en foutgevallen die het criterium of een risico noemt.
6. Doelbestand en reden per rij, in één regel.

## Formaat
Tabel in de sectie `## Testplan` van `test-report.md` (fase: plan):
`AC-id | niveau | case-type | actie | doelbestand | reden`.
Onder de tabel de maat: aantal UITBREIDEN : NIEUW : AANPASSEN en de netto verwachte testregels.

## Grenzen
- Een bestaande test wordt nooit aangepast om groen te worden; AANPASSEN alleen met een reden uit het criterium.
- Onder de criteria wordt niet geminimaliseerd: elk criterium heeft minstens één test die kan falen.
- Is een criterium niet toetsbaar: stop en geef de vraag terug aan de aanroeper (trace.md r.37).

## Validatie
Elk criterium een rij; de verhouding UITBREIDEN eerst; geen test zonder faalmogelijkheid; geen productiecode gelezen om het plan te schrijven.
