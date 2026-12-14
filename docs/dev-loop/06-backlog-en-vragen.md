# Backlog-bewaking, vragen en plan-eenvoudscheck

**Doel:** voorraadgestuurd vragen (geen kalender) en een lichte controle op een overengineerd plan.
**Beslissingen:** drempels zijn startwaarden (aanname, in de pilot te kalibreren). **Open punten:** onderaan. Modellen: m06, m07.

## 1. Metrics (script, LLM pas bij een drempel)

| Metric | Betekenis | Drempel (start) |
|---|---|---|
| **Runway** | startbare `Ready`-voorraad ÷ gemeten doorvoer (werkdagen) | 🟡 onder 3 werkdagen, 🔴 onder 1 |
| **Lead time nieuw plan** | jouw reactietijd + planning; de drempel houdt de runway **groter** dan dit | gemeten, start 3 dagen |
| **Planafwijking** | open voorstellen, `DEVIATION_MAJOR`, `PLAN_GAP` | 🟡 bij 1 of meer open, 🔴 als het bouwen erop wacht |
| **Plandekking** | deel van het plan dat al taken heeft | informatief, voedt `atlas` |
| **Veroudering** | `Ready`-items ouder dan 4 weken | 🟡 |

Alleen deze vijf: elke metric stuurt een beslissing. Anders wordt hij niet gemeten.

## 2. Triggers

| Trigger | Conditie | Urgentie | Wat jij gevraagd wordt |
|---|---|---|---|
| Voorraad laag | runway onder 3 dagen | 🟡 | Nieuw slice-plan nodig? |
| Voorraad kritiek | runway onder 1 dag | 🔴 | Idem, met aanbeveling en gevolg bij niets doen |
| Planafwijking open | open voorstel of MAJOR/PLAN_GAP | 🟡 (🔴 als blokkerend) | Besluit over de afwijking |
| Plan verouderd | items ouder dan 4 weken | 🟡 | Herijken of schrappen |
| Backlog leeg | geen `Ready` meer | 🔴 | Wat nu? (met "niets" als antwoord) |

**Afkoeling:** één open verzoek tegelijk. Bij "later" geef je een voorwaarde (bijvoorbeeld "als feature 14 klaar is"), geen vaste timer.

## 3. Beslisladder (niet elke trigger is een nieuw plan)

1. Niets doen (drempel was ruis of de voorraad groeit al).
2. Bestaande items verfijnen.
3. Binnen het plan uitbreiden.
4. Nieuw slice-plan (Loop 1 start, vragen asynchroon).
5. Loop pauzeren.

Het script rekent, `atlas` beoordeelt de plandekking, `task-planner` de omvang en Definition of Ready, `status-reporter` bundelt dit tot **één** Decision Inbox-item met een aanbevolen keuze. Een aparte `backlog-curator` is niet nodig (bewust niet opgenomen).

## 4. Meldbeleid en rustige uren

Alleen 🔴 en echt blokkerend onderbreekt je actief; de rest wacht in de inbox. Rustige uren zijn instelbaar (start: 20:00 tot 08:00 en weekend). In plaats van dagstart en weekmoment: een **stille samenvatting** bij het openen van een sessie ("sinds je laatste sessie: …"), zonder vragen.

## 5. Vragenpakket en besluitenlogboek (m07)

Eerst zelf beantwoorden uit code, docs en het logboek. Dan één pakket per plan, met een vragenbudget (start: maximaal 6 vragen per pakket).

| Veld | Inhoud |
|---|---|
| Vraag | Eén zin, met "Het gaat om" in gewone taal |
| Waarom | Wat hangt ervan af |
| Standaardantwoord | Wat de loop doet zonder antwoord |
| Blokkerend? | Alleen de afhankelijke taak wacht |
| Risicovol of onomkeerbaar? | Dan nooit doorgaan op de aanname |

Antwoorden en aannames gaan in het **besluitenlogboek** (`docs/besluiten.md`, door mensen leesbaar, versiebeheerd) zodat niets twee keer wordt gevraagd. Een open niet-blokkerende vraag wordt een gemarkeerde **aanname** en blijft zichtbaar in `STATUS.md`. Interactief grillen (`grill-with-docs`) alleen als jij zelf een sessie start of iets echt blokkeert; grilling is niet voor agent-tegen-agent.

## 6. Samenspel met Loop 1

Nieuwe items beginnen als `Draft` en worden pas `Ready` na jouw akkoord (G-01). De orchestratie pakt nooit `Draft` op en een backlog-wijziging verandert nooit een lopende taak. Loop 2-agents wijzigen alleen **status** en voegen **voorstellen** toe. De concrete wijziging in Loop 1 staat in [loop1-wijzigingsvoorstel.md](loop1-wijzigingsvoorstel.md).

## 7. Plan-eenvoudscheck (R16)

Overengineering begint in het plan. De check blijft licht.

**Voorkomen:** elke slice en architectuurkeuze heeft een veld "eenvoudigste alternatief" (waarom onvoldoende?); een complexiteitsbudget per project (nieuwe dependencies, services, tabellen, lagen; standaard nul tenzij gemotiveerd); bevestigde schaalaannames (gebruikers, datavolume).

**Opsporen (onafhankelijk, niet door de opsteller):** `simplicity-guard` in plan-modus, schone context. Controleert herleidbaarheid van elk plan-element naar een eis of risico, de ponytail-ladder op planniveau ("bestaat het al?"), speculatieve algemeenheid, slice-kwaliteit, te vroege onomkeerbare keuzes en hergebruik.

**Uitkomst:** per bevinding `SCHRAPPEN`, `VEREENVOUDIGEN`, `RECHTVAARDIGEN` of `OK`, als één regel in het inbox-item van het slice-plan ("eenvoudscheck: 3 schrappen, 2 vereenvoudigen, 1 te rechtvaardigen").

**Niet doorslaan:** een lijst **onaantastbare eisen** die de check niet mag schrappen: beveiliging, toegankelijkheid, back-up en rollback, minimale observability, Definition of Done, tests voor criteria. Bij onenigheid tussen de check en de opsteller beslist niemand van beiden: escalatie naar jou. Ook onderengineering wordt gemeten.

**Waar:** bij elk nieuw slice-plan, uitbreiding binnen een plan, architectuurbeslissing van `atlas`, design-system-voorstel en op dit Loop 2-ontwerp zelf (resultaat in [CONTROLE.md](CONTROLE.md)). Meten in de pilot: hoeveel de check schrapt en hoeveel daarvan terecht was.

## 8. Open punten
- Alle drempels en het vragenbudget zijn aannames (aanname A2 in de samenvatting).
- Of een stille samenvatting bij sessiestart volstaat of dat je ook een kort ochtendbericht wilt: vraag voor pakket 2.
