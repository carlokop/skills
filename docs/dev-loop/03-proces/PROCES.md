# Procesmodellen Loop 2: het verhaal in gewone taal

> **Historisch (2026-12-15), niet meer bijgewerkt.** Vervangen door [organisatie/](../organisatie/) (model 0.11, PRC-30..36), [ADR-007/008](../10-adr/) en de plugin `agents/devloop`. Zie [00-samenvatting.md](../00-samenvatting.md).

**Doel:** laten zien hoe Loop 2 werkt, zodat Carlo kan goedkeuren zonder BPMN te kennen.
**Beslissingen:** zie `../GOEDKEURING-PROCES.md`. **Open punten:** staan per model onderaan.
Elk model is een `.bpmn`-bestand (opent in bpmn.io of Camunda Modeler) met een `.svg`-plaatje ernaast. Een snelle tekstversie staat in [mermaid-preview.md](mermaid-preview.md). Gele blokken met een U zijn jouw touchpoints, groene met een S zijn scripts, blauwe zijn agentwerk, dikke randen zijn deelprocessen die een eigen model hebben. Regelverwijzingen (G-01 enz.) staan in [../04-gates-rapportage-veiligheid.md](../04-gates-rapportage-veiligheid.md).

## m01 Bedrijfsproces (L0): van idee tot release
Loop 1 (ongewijzigd) levert slices. Jij keurt het slice-plan goed (Draft wordt Ready) en geeft daarna op de **startpoort** de go, of je start zelf. Zonder go gebeurt er niets. Dan bouwen de features, elk in een eigen worktree. Escalaties komen bij jou in de Decision Inbox. Een PR die klaar is, beoordeel en merge jij. Wil je wijzigingen, dan gaat de feature terug in de bouw; bij akkoord volgt de release naar je eigen server. Een tweede ingang: de backlog-bewaking meldt dat de voorraad laag wordt (m06).
Open punt: geen.

## m02 Samenwerking van de agents (één taak, L2)
Het hoofdmodel voor "wie geeft wat aan wie". De orchestratie start een taak. `task-planner` schrijft de taakbrief, `test-engineer` het testplan, `simplicity-guard` toetst dat plan, `developer` bouwt met TDD. Een script draait de gates. Daarna lopen toetsers **parallel**: `test-engineer` (criteria), `code-reviewer`, `simplicity-guard` en, alleen bij een risico-trigger, `security-reviewer`. Afgekeurd: herstelronde (m04). Goedgekeurd: `atlas` toetst aan het plan, `pr-manager` pusht en werkt de PR bij, CI geeft de uitslag. Na ronde 3 gaat een escalatie naar jou. De bestandsnamen op de pijlen zijn de overdracht; niemand krijgt de redenering van een ander.
Open punt: of `simplicity-guard` zowel het testplan als de code toetst is een keuze (vermindert het aantal agents, maar één agent toetst dan twee dingen).

## m03 Feature-levenscyclus (L1)
Eén feature: geheugen controleren, worktree en branch maken, taken één voor één uitvoeren (herhalend deelproces), een infrastructuurfout opnieuw inplannen zonder dat het een herstelronde kost, dan `atlas` op feature-niveau (planafwijking gaat naar jou), de hele feature laten reviewen, rebasen en CI, de draft op ready zetten en jou een bericht sturen. Jij merget of vraagt wijzigingen; wijzigingen worden een gelabelde rework-taak binnen de scope. Open punt: ADR-003 (start van de draft-PR).

## m04 Herstelronde (L3)
Een afgekeurde taak krijgt een ronde erbij; hoogstens 3, ronde 3 mag een zwaarder model. Een crash, time-out of geheugentekort is een infrastructuurfout: opnieuw inplannen en niet meetellen. Na ronde 3 maakt de orchestratie een samenvatting met aanbeveling; jij kiest: extra ronde, planwijziging via Loop 1, of stoppen. Niemand beslecht zelf een onenigheid tussen agents.

## m05 Orkestratie: toelating, hervatten, pauze, noodstop
Hervatten na een onderbreking vanuit `state.json` en de event-log, zonder dubbele commits of PR's, met lage parallelliteit. Alleen Ready-features (nooit Draft) komen in aanmerking; bij voorspelde overlap wacht de feature in een wachtrij. Voor een zware stap controleert een klein script het geheugen: genoeg, dan starten; anders wachten. Jij kunt pauzeren (lopende stap afronden en stand bewaren) of de noodstop gebruiken. Een geheugenpiek op je computer neemt VS Code en Claude Code mee; zware stappen krijgen daarom waar mogelijk een eigen limiet.

## m06 Backlog-bewaking
Na elke afgeronde taak berekent een script of de voorraad onder de drempel komt. Zo ja en er is geen open verzoek: `atlas` beoordeelt de plandekking, `task-planner` omvang en Definition of Ready, `status-reporter` bundelt het advies in **één** Decision Inbox-item. Alleen 🔴 meldt actief; de rest wacht in de inbox. Jij kiest niets/verfijnen, nieuw slice-plan, pauzeren of later (met een voorwaarde, geen timer). Het bouwen gaat intussen door.

## m07 Vragenstroom
Een agent beantwoordt eerst zelf wat uit code, docs en het logboek te halen is. De rest wordt één vragenpakket met per vraag het waarom en een standaardantwoord, in de Decision Inbox. Blokkerend betekent: alleen de afhankelijke taak wacht. Geen antwoord? Dan door op het standaardantwoord als gemarkeerde aanname, **behalve** bij risicovolle of onomkeerbare beslissingen: die blijven blokkeren en melden rood. Elk besluit komt in het besluitenlogboek. Interactief grillen doe je alleen als je zelf een sessie start.

## m08 UI-route
Alleen bij `ui_impact` minor of major. Zonder door jou goedgekeurd design system staat de taak op Blocked. Anders: design brief, ontwerp binnen jouw design system, bij `major` jouw akkoord op screenshots (geen code), bouwen, UI-gates en design review. Een afkeuring gaat terug (hoogstens 3 rondes). Het design system wijzigt de loop nooit.

## m09 Release-handoff
Na jouw merge bereidt de `release-manager` voor (migratie, rollback, smoke-plan). Scripts rollen uit naar staging en draaien de smoke-test; mislukt die, dan terugdraaien en naar jou. Jij geeft go of no-go voor productie. Daarna monitoren; ongezond betekent rollback en melden. De `release-manager` deployt nooit zelf.

## Wat is bewust niet getekend
- **Sentinel in de cloud** (GitHub-commentaar): vervalt op jouw verzoek; de review loopt binnen Claude Code (ADR-005).
- **Sequentiediagram van één taak:** hieronder, als snelle lezing.

## Sequentiediagram van één taak

```mermaid
sequenceDiagram
  participant O as Orchestratie
  participant P as task-planner
  participant T as test-engineer
  participant S as simplicity-guard
  participant D as developer
  participant R as code-reviewer
  participant X as security-reviewer
  participant A as atlas
  participant M as pr-manager
  participant G as GitHub en CI
  participant C as Carlo
  O->>P: opdracht
  P-->>O: task-brief.md
  O->>T: task-brief
  T-->>O: testplan
  O->>S: testplan
  S-->>O: goedgekeurd of afgewezen
  O->>D: task-brief + goedgekeurd testplan
  D-->>O: dev-report.md
  O->>O: gate-runner (script)
  par parallel toetsen
    O->>T: brief + diff + criteria
    T-->>O: test-report.md (PASS of FAIL)
  and
    O->>R: brief + diff
    R-->>O: review-report.md
  and
    O->>S: brief + diff
    S-->>O: eenvoud-bevindingen
  and bij risico-trigger
    O->>X: brief + diff
    X-->>O: security-bevindingen
  end
  alt FAIL of REQUEST_CHANGES
    O->>D: bevindingen (herstelronde, max 3)
  else na ronde 3
    O->>C: Decision Inbox: escalatie
  else goedgekeurd
    O->>A: brief + diff (bij trigger, altijd op feature-niveau)
    A-->>O: atlas-verdict.md
    O->>M: commit, push, PR bijwerken
    M->>G: push
    G-->>O: CI-uitslag
  end
```
