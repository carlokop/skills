# Wijzigingsvoorstel Loop 1: triggermechanisme

**Voorstel, niet doorgevoerd.** Loop 1 blijft ongewijzigd behalve dit. Gaat via het wijzigingsproces van `organisatie/` (CHG, gecontroleerd door socrates-licht, akkoord van Carlo) vóórdat skills veranderen. Bron: skill `backlog-regie` (socrates 0.2.0).

## Wat nu gebeurt en waarom het knelt

| Onderdeel | Nu (`backlog-regie`) | Probleem |
|---|---|---|
| Weekmoment | Cron maandag 12:00; start doorloop, meldt wachttijd | Kalender past slecht bij een snelle loop; vuurt alleen als Claude niets doet; verloopt |
| Inhaalcheck | Bij sessiestart: gemist weekmoment? Vraag aan Carlo | Vraag op een vervelend moment |
| Dagstart | Telt `todo/` plus `in-progress/`; bij 10 of minder start een doorloop; meldt wat wacht | Vaste drempel (10) zonder doorvoer; vragen en melding in één moment |
| Vragen | Interactief via vragendialoog, per doorloop | Onderbreekt terwijl er gebouwd wordt |

## Voorstel

| Nu | Voorstel |
|---|---|
| Weekmoment (cron) | **Vervalt.** Vervangen door backlog-bewaking (runway, m06). Geen `CronCreate` meer voor dit doel. |
| Inhaalcheck | **Vervalt** (er is geen kalendermoment meer om te missen). |
| Dagstart: telling en melding | Telling vervangt door **runway** (voorraad ÷ doorvoer). Melding wordt een **stille samenvatting** bij sessiestart, zonder vragen. |
| Doorloop starten bij drempel | Het script start nooit zelf een doorloop: het zet **één Decision Inbox-item** klaar; Carlo beslist (G-14). |
| Vragen in een doorloop | **Vragenpakket** asynchroon met standaardantwoord, aannames en besluitenlogboek (m07). Interactief alleen als Carlo zelf een sessie start. |
| Statussen | `Draft` bestaat nog niet: nieuwe items beginnen als `Draft` (map `docs/backlog/draft/`), worden `todo/` (= Ready) na G-01. Loop 2 pakt nooit `draft/`. |
| "Alleen de gebruiker verplaatst bestanden" | **Ongewijzigd.** Loop 2 houdt de status bij in `state.json` en de event-log. De orchestratie meldt in de inbox wanneer een taakbestand van map mag wisselen. Alternatief (raakt een Loop 1-regel): de orchestratie verplaatst de bestanden zelf. |
| Plan-eenvoudscheck | Nieuwe stap vóór G-01: `simplicity-guard` in plan-modus (06-backlog-en-vragen §7). |
| Aannames en besluitenlogboek | Nieuw bestand `docs/besluiten.md`; `stand-van-de-keten.md` krijgt een sectie "Aannames". |

## Gevolg voor lopende werkwijze
Eén skill (`backlog-regie`) en de regel in `regie` over "doorloop" veranderen; PRC-07 (ritme) in `organisatie/` vervalt of wordt herschreven. Nog niets is aangepast.

## Vraag aan Carlo (bij goedkeuring van pakket 1)
Blijft het bij het aanbevolen pad (status in `state.json`, jij of je bouwsessie verplaatst de bestanden), of mag de orchestratie de bestanden zelf verplaatsen? Het eerste houdt dit voorstel strikt bij "alleen het triggermechanisme"; het tweede is eenvoudiger maar raakt een bestaande regel.
