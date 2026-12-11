---
name: question-pack
description: Bundelt vragen van agents in de bouw tot één vragenpakket in de Decision Inbox, na eerst de route te bepalen (bedoeling van een eis, paginabrief, ontwerp of product), met "Het gaat om", waarom, standaardantwoord alleen bij technisch en omkeerbaar, blokkerend en risicovol. Gebruik in de hoofdsessie als een agent een vraag teruggeeft die niet uit code, docs of het besluitenlogboek te beantwoorden is.
---

# Vragenpakket

**Status:** concept in staging. **Taal:** Nederlands, gewone taal. Elke vraag begint met "Het gaat om" (de afspraak van de gebruiker voor vragen).

## Stap 1: eerst zelf beantwoorden
Zoek het antwoord in de code, de docs en `docs/besluiten.md`. Is het gevonden: leg het vast met `decision-log`, vraag niets.

## Stap 2: de route (besluit 5 en 6)
De hoofdsessie deelt in naar het document waar het antwoord in hoort; bij twijfel is het een productvraag.
| Vraag gaat over | Route |
|---|---|
| bedoeling van een eis, use case of bedrijfsregel | eerst Socrates-licht; lukt dat niet letterlijk uit het document, Socrates |
| een paginabrief | Socrates |
| ontwerp of implementatie (model, contract, plan) | Atlas |
| productkeuze, of twijfel | de gebruiker, in het pakket |
De hoofdsessie beslist nooit inhoudelijk (besluit 21).

## Stap 3: het pakket
Voor wat overblijft, één pakket per plan met maximaal 6 vragen. Per vraag:
| Veld | Inhoud |
|---|---|
| Vraag | "Het gaat om …", één zin, gewone taal |
| Waarom | wat ervan afhangt |
| Standaardantwoord | wat de loop doet zonder antwoord; alleen bij een technische, omkeerbare keuze (besluit 8); een keuze die een risico-trigger raakt blijft blokkeren (m07: risicovol of onomkeerbaar; de toets met `risk-triggers` is een aanscherping van dit pakket) |
| Blokkerend | alleen de afhankelijke taak wacht |
| Risicovol of onomkeerbaar | dan nooit doorgaan op de aanname; rood melden |
Een productkeuze krijgt geen standaardantwoord: de taak blijft staan. Meer dan 6 vragen: prioriteer, de rest wacht of wordt een taakvraag in Loop 1.

## Stap 4: plaatsing
In de inbox met het werkmiddel `decision-inbox`. Antwoorden en aannames gaan met `decision-log` in het besluitenlogboek. Alleen een open, niet-blokkerende **technische en omkeerbare** vraag met standaardantwoord wordt een gemarkeerde aanname en blijft zichtbaar in `STATUS.md`. Een productkeuze blijft een open vraag: alleen de afhankelijke taak wacht (besluit 8). Dat wijkt af van de algemene zin in 06 §5 ("een open niet-blokkerende vraag wordt een aanname") en volgt besluit 8.

## Grenzen
Interactief grillen alleen als de gebruiker zelf een sessie start, nooit agent-tegen-agent. Productvragen en grill-vragen tijdens de voorbereiding van een slice in Loop 1 volgen besluit 33 en vallen buiten deze skill. Akkoorden op documenten blijven vragen in de sessie.

## Validatie
Route bepaald vóór het pakket; elke vraag begint met "Het gaat om"; geen standaardantwoord op een productkeuze of risicovolle keuze; niet meer dan 6.
