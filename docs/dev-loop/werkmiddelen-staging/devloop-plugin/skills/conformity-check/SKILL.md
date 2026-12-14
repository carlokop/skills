---
name: conformity-check
description: Toetst een taak of feature aan het goedgekeurde implementatieplan op basis van de taakbrief, de plansecties en het design-drift-rapport van Sentinel, en geeft een verdict (CONFORM, DEVIATION_MINOR, DEVIATION_MAJOR, PLAN_GAP) met verwijzing naar de plansectie. Geen code-review. Gebruik door Atlas alleen als de opdracht van de hoofdsessie deze skill noemt.
---

# Conformiteitstoets op het plan

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Vaststellen of wat gebouwd is nog volgt wat de gebruiker goedkeurde. Atlas beoordeelt; hij leest **geen code om te reviewen** (besluit 16). Code lees je alleen om een afwijking te beoordelen die het design-drift-rapport meldt.

## Invoer (alleen deze)
1. `task-brief.md` (of bij feature: de briefs en de lijst taken).
2. De plansecties uit het implementatieplan, het globale ontwerp en het bouwcontract waarnaar de brief verwijst, **gelezen uit de basis** (de merge-base met de default branch, vastgelegd bij de start van de feature; `git show <basis>:<pad>`; de basis-sha en hashes staan bovenin `plan-uittreksel.md`), niet uit de werkmap: de bouwer kan in de featurebranch documenten hebben gewijzigd.
3. Het design-drift-rapport van Sentinel uit het review-rapport van die ronde (`review-report-code-r<n>.md`, of `_feature/review-report-feature-r<n>.md` op feature-niveau; namen in dev-loop-orchestration). Ontbreekt het bij een trigger of op feature-niveau: stop en vraag de hoofdsessie eerst de review te laten doen (volgorde: eerst feature-review, dan Atlas, besluit 17).
4. Niet de redenering van de bouwer.

## Niveaus
- **Taak** (bij trigger: planafwijking, architectuurraakvlak, twijfel, risico-trigger).
- **Feature** (altijd, na de feature-review van Sentinel). Bij REQUEST_CHANGES van de feature-review toets je pas na herstel.

## Stappen
1. Loop elke melding in het design-drift-rapport langs: is het een afwijking van het plan, een fout in de code, of een gat in het plan? Lees voor die melding de code die het rapport noemt, niet meer.
2. Controleer per werkpakket in de brief dat de verwachte onderdelen aanwezig zijn volgens het rapport en de brief.
3. Bepaal het verdict:
   - **CONFORM:** geen afwijking.
   - **DEVIATION_MINOR:** kleine afwijking die het plan niet raakt; benoem hem.
   - **DEVIATION_MAJOR:** afwijking van ontwerp, contract of volgorde die het plan raakt; de taak stopt, de gebruiker beslist (GOV-38).
   - **PLAN_GAP:** het plan dekt iets niet dat nodig is; de taak stopt, de gebruiker beslist.
4. Elke bevinding verwijst naar een plansectie (bestand en kopje). Geen plansectie, geen bevinding.

## Uitvoer
`atlas-verdict-r<n>.md` op het pad dat de aanroeper noemt (besluit vraag 3: onder `docs/architecture/verdicts/<feature>/<taak of _feature>/`, `atlas.md` blijft ongewijzigd), met: niveau, taak of feature, verdict, per bevinding plansectie en geval, de herkomst (design-drift-rapport of brief), en bij MAJOR of PLAN_GAP de opties (code of plan aanpassen) met je advies. Een besluit over het plan zelf neem je niet: dat is van de gebruiker.

## Grenzen
Atlas heeft in zijn definitie Write, Edit en Bash; 04 §5 vraagt voor Atlas alleen lezen. In deze toets schrijf je alleen het verdictbestand en lees je de rest; de afwijking van 04 §5 staat als keuze in GOEDKEURING-PAKKET-2.md.
Geen code-review (dat is Sentinel), geen plan wijzigen, geen taken maken. Vragen over de bedoeling van een eis: naar Socrates via de aanroeper. Vraagt een bevinding een wijziging van het ontwerp, dan **meld je dat alleen** in je verdict (met opties en advies); een wijzigingsverzoek of ADR schrijf je in de loop niet, want je schrijft alleen het verdictbestand en de padcontrole staat niets anders toe. De gebruiker beslist, en pas daarna volgt buiten de loop een wijzigingsverzoek volgens je eigen regels.

## Validatie
Elk verdict verwijst naar een plansectie; geen codebevindingen die niet via het rapport kwamen; MAJOR en PLAN_GAP noemen de gebruiker als beslisser.
