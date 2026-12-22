---
name: risk-triggers
description: Bepaalt of een taak, diff of vraag een risico-trigger raakt (de zes van 04 §3) en wat dat betekent voor de review en de goedkeuring. Gebruik door de task-planner bij de taakbrief, door Atlas voor technisch risico en door de hoofdsessie bij een standaardantwoord op een vraag.
---

# Risico-triggers

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Per taak, diff of vraag een duidelijk ja of nee met reden, volgens de lijst van 04 §3. Een gemiste trigger is duurder dan een extra controle; twijfel is ja.

## Triggerlijst (letterlijk 04 §3)
1. Auth of betalingen.
2. Databasemigraties.
3. Secrets of configuratie.
4. Nieuwe dependency (valt buiten het complexiteitsbudget tenzij goedgekeurd).
5. Publieke API of contractwijziging.
6. Infra of CI.

## Gevolg (04 §3)
- Bij een trigger: `security-reviewer` per taak (in de pilot één aanroep van Sentinel, besluit 18), Atlas per taak en een zwaarder model bij herstel (binnen de modelgrens).
- **Contractwijziging en nieuwe dependency zijn altijd een planwijziging naar de gebruiker (GOV-38).** Een nieuw publiek endpoint dat een goedgekeurd contract uitvoert, is trigger 5 (zwaardere review) maar geen planwijziging.
- Een open securityrisico accepteert alleen de gebruiker (GOV-47).
- Bij een vraag (ACT-27.5): een risicovolle of onomkeerbare keuze blijft blokkeren (m07, besluit 8).

## Niet in deze lijst
Tenant-isolatie, RLS, autorisatie in detail, schemawijziging en prestatiewerk staan niet als aparte trigger in 04 §3. Ze komen voor in de definities van Neo en Neo-diep als reden om naar Neo-diep te gaan (zie `task-brief`). Een uitbreiding van de triggerlijst zou een besluit van de gebruiker zijn; dit pakket doet dat niet. **Besloten (U5, vraag 11, advies gevolgd):** tenant-isolatie en RLS zijn geen trigger, terwijl de agents ze wel als hoog-risico behandelen (Neo-diep). Zonder trigger krijgt zo'n taak geen aparte securityaanroep van Sentinel; de lijst wordt niet uitgebreid (GOEDKEURING-PAKKET-2-bijlage.md, punt U5).

## Wie gebruikt het
- **task-planner:** triggers in de brief, met reden.
- **Atlas:** alleen het technische risico (architectuur, contract, migratie, dependency).
- **hoofdsessie:** voor een standaardantwoord, en bij een diff die een trigger raakt die de brief niet noemde: melden aan de gebruiker, niet zelf beslissen.

## Uitvoer
`trigger: ja of nee` · nummers · reden in één zin met verwijzing · gevolg.

## Validatie
Alle zes de triggers zijn getoetst en dat is in de uitvoer te zien, ook bij "nee".
