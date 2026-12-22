---
name: simplicity-review
description: Toetst een plan, testplan of taak (brief en diff, inclusief testcode) op overengineering en scope, met per bevinding SCHRAPPEN, VEREENVOUDIGEN, RECHTVAARDIGEN of OK en een lijst onaantastbare eisen die nooit geschrapt worden. Gebruik voor de simplicity-guard in plan-modus, testplan-modus en taak-modus.
---

# Eenvoudstoets

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Overengineering vroeg vinden, zonder kwaliteit te slopen. Geen geval, geen bevinding: elke bevinding noemt het concrete geval (bestand:regel of plan-element) en waarom het niet nodig is. De toets is onafhankelijk: de opsteller of bouwer legt niets uit; je krijgt alleen de stukken.

## Modi en invoer
| Modus | Wanneer | Invoer |
|---|---|---|
| plan | slice-plan, uitbreiding, architectuurkeuze (ACT-21.2) | plan, eisen, "eenvoudigste alternatief", complexiteitsbudget |
| testplan | vóór de bouw (ACT-22.3) | testplan in `test-report.md`, brief, bestaande tests |
| taak | na de bouw en na herstel (ACT-22.8, 24.5) | brief, `diff.patch`, criteria |

## Vragen per modus
**Plan:** is elk plan-element te herleiden naar een eis of risico? Bestaat het al (ponytail-ladder: bestaat het al, kan het kleiner, kan het later)? Speculatieve algemeenheid, te vroege onomkeerbare keuze, slice-kwaliteit, hergebruik, complexiteitsbudget (nieuwe dependencies, services, tabellen, lagen; standaard nul).
**Testplan:** nodig, al gedekt elders, eerst uitbreiden dan nieuw; criteria zonder test; tests zonder aanleiding, zonder faalmogelijkheid, dubbel, overmatig mocken.
**Taak:** code of tests zonder criterium; abstractie zonder tweede gebruiker; extra opties, lagen of bestanden; bestaande helper niet gebruikt; scope buiten de brief.

## Uitkomst per bevinding
- **SCHRAPPEN:** hoort er niet; geef het geval.
- **VEREENVOUDIGEN:** het kan met minder; zeg hoe in één zin.
- **RECHTVAARDIGEN:** onduidelijk waarom; de opsteller moet het onderbouwen.
- **OK:** alleen de totale regel, niet per element.

Sluit af met één regel: `eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen`. Noteer ook `onderengineering: ja of nee` met het geval: een criterium zonder test of een onaantastbare eis die ontbreekt (06 §7: ook onderengineering wordt gemeten).

## Onaantastbaar (nooit schrappen)
Beveiliging, toegankelijkheid, back-up en rollback, minimale observability, de Definition of Done, en tests voor acceptatiecriteria. Onder het aantal tests dat de criteria vragen wordt nooit geminimaliseerd. Ponytail geldt voor productiecode, niet voor tests onder de criteria (01 §7 regel 4).

## Grenzen
Alleen lezen, niets wijzigen. Bij onenigheid met de opsteller beslist niemand van beiden: dat is een escalatie naar de gebruiker (GOV-31 bij een plan, GOV-37 bij een taak).

## Validatie
Elke bevinding heeft een geval met verwijzing; geen enkele bevinding raakt een onaantastbare eis; de totaalregel staat erin.
