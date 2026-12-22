# Wie praat met wie, en wie doet wat (RACI)

> **Historisch (2026-12-15), niet meer bijgewerkt.** Vervangen door [organisatie/](../organisatie/) (model 0.11, PRC-30..36), [ADR-007/008](../10-adr/) en de plugin `agents/devloop`. Zie [00-samenvatting.md](../00-samenvatting.md).

**Doel:** vastleggen wat tussen wie wordt doorgegeven, en wie nooit rechtstreeks met wie praat.
Alles loopt via bestanden in `.devloop/<feature>/<task>/` en de orchestratie; geen agent praat rechtstreeks met een andere agent. Hieronder staat per rij de afzender, per kolom de ontvanger.

## Matrix 1: wat gaat waarheen (A = afzender, rij naar kolom)

| Van \ naar | Orchestratie | task-planner | test-engineer | developer | code-reviewer | simplicity-guard | security-reviewer | atlas | pr-manager | status-reporter | Carlo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Orchestratie** | n.v.t. | opdracht | brief | brief + goedgekeurd testplan; bevindingen | brief + diff | brief + diff; testplan | brief + diff | brief + diff | commit-opdracht | event-log | Decision Inbox, STATUS.md |
| **task-planner** | `task-brief.md` | | | | | | | | | | via inbox (vraag) |
| **test-engineer** | `test-report.md`, testplan | | | | | | | | | | |
| **developer** | `dev-report.md` | | | | | | | | | | |
| **code-reviewer** | `review-report.md` | | | | | | | | | | |
| **simplicity-guard** | bevindingen (SCHRAPPEN, VEREENVOUDIGEN, RECHTVAARDIGEN, OK) | | | | | | | | | | |
| **security-reviewer** | bevindingen | | | | | | | | | | |
| **atlas** | `atlas-verdict.md` | | | | | | | | | | via inbox bij MAJOR of PLAN_GAP |
| **pr-manager** | uitslag push en CI | | | | | | | | | | notificatie PR klaar |
| **status-reporter** | `STATUS.md`, Feature Brief | | | | | | | | | | Decision Inbox-items |
| **Carlo** | besluit, go, merge | | | | | | | | | | |

`ui-designer`, `design-reviewer` en `release-manager` volgen hetzelfde patroon als de andere agents: opdracht en brief via de orchestratie in, rapport via de orchestratie uit (zie m08 en m09). Ze staan niet als eigen kolom omdat ze buiten de pilot vallen.

## Wie praat **nooit** rechtstreeks met wie

| Regel | Waarom |
|---|---|
| `code-reviewer`, `simplicity-guard`, `security-reviewer` en `test-engineer` krijgen **nooit de redenering** van `developer` (alleen brief, diff, criteria) | Onafhankelijke controle (R6); anders erven ze de blinde vlek van de bouwer |
| `developer` praat nooit rechtstreeks met een reviewer of tester | Niemand overtuigt de controleur |
| Toetsers praten niet onderling | Parallel en onafhankelijk; samenvoegen doet de orchestratie |
| Geen agent beslist over een plan of design system | Planwijziging en design system zijn van Carlo |
| Geen agent mergt, releaset of schrijft in `main` | Technisch afgedwongen (04-gates) |
| Een agent wijzigt nooit het werk van de agent die hem controleert | Geen zelfgoedkeuring |
| Antwoorden van Carlo gaan via het besluitenlogboek, niet "mondeling" naar een agent | Niets wordt twee keer gevraagd |

## Matrix 2: RACI per stap (R = voert uit, C = controleert, A = beslist, I = geïnformeerd; C is altijd een ander dan R; "n.v.t." betekent dat de uitvoerder zelf de controle is: een script of een toetser die niet de bouwer is)

| Stap | Uitvoerder (R) | Controleur (C) | Beslisser (A) | Geïnformeerd (I) |
|---|---|---|---|---|
| Slice-plan goedkeuren (G-01) | Loop 1 (Socrates, Atlas) | `simplicity-guard` (plan-modus) | Carlo | status-reporter |
| Startpoort (G-02) | status-reporter (inbox-item) | n.v.t. | Carlo | Orchestratie |
| Taakbrief | task-planner | atlas bij twijfel over plan | Orchestratie (DoR) | developer |
| Testplan (G-04) | test-engineer | simplicity-guard | Orchestratie | developer |
| Bouwen | developer | code-reviewer, test-engineer | Orchestratie | status-reporter |
| Gates draaien (G-05) | script | n.v.t. (deterministisch) | Orchestratie | |
| Taakverdict (G-06) | test-engineer, code-reviewer, simplicity-guard, security-reviewer | elkaar niet; orchestratie telt op | Orchestratie volgens regel | Carlo bij escalatie |
| Herstelronde (G-07) | developer | dezelfde toetsers (niet de bouwer), opnieuw | Orchestratie; na ronde 3 Carlo | Carlo |
| Atlas-conformiteit (G-08) | atlas | n.v.t. (niet de bouwer) | Carlo bij MAJOR of PLAN_GAP | Orchestratie |
| UI-ontwerp (G-09) | ui-designer | design-reviewer | Carlo (major) | developer |
| Feature-review (G-10) | code-reviewer, security-reviewer | andere agents dan de bouwer | Orchestratie | Carlo |
| Ready zetten (G-11) | pr-manager | CI (script) | Orchestratie bij groene CI | Carlo (notificatie) |
| Mergen (G-12) | Carlo | n.v.t. | Carlo | status-reporter |
| Release-go (G-13) | release-manager (voorbereiding) | Carlo | Carlo | status-reporter |
| Backlog-drempel (G-14) | script, atlas, task-planner | simplicity-guard (bij nieuw plan) | Carlo | status-reporter |
| Vragenpakket (G-15) | de vragende agent, status-reporter | n.v.t. | Carlo; standaardantwoord als aanname behalve risicovol | logboek |
