# Organisatie dev-loop (Loop 2)

**Status:** Goedgekeurd (2026-12-15, Carlo), versie 0.13, door Socrates (AGT-02). Wijziging CHG-213 (besluit B-205): gate-runner uitgebreid en toegestaan, memory-check en ui-gates vervallen, schermcontrole in de browser door de hoofdsessie, Trace en Neo mogen de browser gebruiken, oude kopieën opgeruimd. Daarvoor CHG-212 (besluit B-204): geen `notify` en geen `decision-inbox`; melding bij Klaar voor merge en vragen aan Carlo in de sessie en als Jira-commentaar op het epic. Daarvoor CHG-211 (besluit B-203): besluiten van stap 8 in het model (hersteltaken per oorzaak, backendtaak die het scherm raakt, nieuwe taakbrief per poging, pakketten installeren, besluitenlogboek in Jira en `.devloop/`, testplan in twee fasen, routering met voorrang, de bouwer lost een mergeconflict op, skillstatus na stap 8). Daarvoor CHG-210 (besluit B-202): registers gelijkgetrokken vóór de doorvoer (skillstatus, ritme vervallen, plugin devloop en padhook als feit, besluit 33 vervallen). Daarvoor CHG-209 (besluit B-201): rechtzetting volgens ADR-007 (cloud-Sentinel) en ADR-008 (branch- en PR-model); F1 beantwoord. Daarvoor CHG-208 (besluit B-200, versie 0.8): Jira als backlog en geheugen, taakbranches in de hoofdworktree, featurebranch vanaf het oppakken, Sentinel in de cloud, backlog-manager. Versie 0.7 (2026-12-10): vragen 1-38 beantwoord (afwijkend: 4b, 11, 23, 32). Doorvoeren in agents, skills, plugins, ADR's en `.bpmn` alleen na een aparte go van Carlo. **Bron van waarheid:** [register.yaml](register.yaml). **Besluiten:** [open-vragen.md](open-vragen.md). **Doorvoeren:** [doorvoerlijst.md](doorvoerlijst.md). **Procesmodellen CHG-208:** [processen/](processen/).
**Legenda:** D doel · PRC proces · ACT activiteit · ROL rol · AGT agent · CAP capability · GOV goedkeuringsmoment van Carlo · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel · CHG wijziging · B besluit · G-xx gate uit pakket 1 · m01..m09 procesmodel uit pakket 1 · epic = groep taken in Jira van één feature (slice).
**Eindontwerp:** `eindontwerp.html`, gepubliceerd als privé-artifact op 2026-12-15: https://claude.ai/artifact/DTbDxxFURq8DK3CuzPKC8m (Loop 1 en de dev-loop, klikbaar BPMN, per agent RACI en taken). Goedgekeurd door Carlo op 2026-12-15.
**Labels:** *feit* (met bron) · *pakket 1* (ontwerp, door Carlo bevestigd als basis, vraag 3) · *besluit* (vraagnummer, of C1..C37 bij B-200) · *aanname* (ASM) · *open* (OPEN).

## Plek en nummering
Dit model staat apart in `docs/dev-loop/organisatie/` (besluit 1). Nummering (besluit 2): eigen reeks met het oude nummer in `was`. Vanaf CHG-208 ook besluit-ID's B-200 en hoger.

## Scope
Van een backlog in Jira (na het akkoord op het backlog in Loop 1) tot de merge van de feature-PR door Carlo (ROL-01) en de release-handoff. Loop 1 (model 1.0) is één deelproces (ACT-21.1) en verandert niet (C7). In de pilot valt de release buiten de loop (besluit 24a).

## Huidige situatie (as-is)
- Er draait geen Loop 2. Carlo bouwt zelf met de agents na het backlog. *Feit: model 1.0 B-29.*
- Neo, Neo-licht, Neo-diep, Trace en Sentinel bestaan en worden los aangeroepen; de devloop-plugin (skills, task-planner, simplicity-guard) staat als concept in `agents/devloop` en is geïnstalleerd en aangezet (2026-12-11). *Feit (`installed_plugins.json`, `settings.json`).*
- De padhook draait niet: op besluit van Carlo (2026-12-15, B-202) is de PreToolUse-regel uit `~/.claude/settings.json` gehaald; de bestanden in `~/.config/devloop/` staan er nog. *Feit.*
- Sentinel draait als zelfgehoste GitHub App op Carlo's NAS (`/home/carlo/Development/docker/sentinel`), aangeroepen met `@<APP_SLUG> code review` of `security review`; definitie `sentinel/config/`. *Feit (ADR-007); slug bij de eerste start gevraagd, account na te lopen (OPEN-230).*
- Het backlog staat volgens model 1.0 in Jira (CHG-081, B-58); doorvoer in skills en dev-loop staat open. *Feit.*
- Het ritme van model 1.0 (weekmoment, inhaalcheck, dagstart) is vervallen (CHG-082, B-59); over blijft de melding bij openen. PRC-02 start alleen op verzoek van Carlo, op het signaal van de backlog-manager (ACT-30.8) of na PRC-01 voor slice 1. De skill `backlog-regie` bevat het ritme nog tot de doorvoer. *Feit.*

## Doelen

| ID | Naam | Gedekt door | Label |
|---|---|---|---|
| D20 | features bouwen tot merge | PRC-21, 27, 30, 31, 32, 33, 34, 36 | feit; gewijzigd door B-200 |
| D21 | tijd van Carlo beschermen in de bouw | PRC-21, 27, 30, 36 | feit; GOV-48 erbij, GOV-44 eruit |
| D22 | onafhankelijke controle | PRC-32, 33, 34 | feit; geen aparte eenvoudscontrole per taak meer (C27, FND-270) |
| D23 | volgende slice op tijd | PRC-30 | besluit C7 (vervangt de runway van 4b) |
| D24 | veilig en hervatbaar | PRC-25, 29, 30, 34, 35 | feit; hervatten uit Jira |
| D25 | eenvoud in plan, tests en code | PRC-21, 31, 32 | feit; ponytail bij de bouw (C28) |
| D26 | release met go van Carlo | PRC-29 | feit; in de pilot buiten de loop (besluit 24a) |

**Mate van automatisering:** begeleid-automatisch na het starten van de loop (GOV-32, koude start); daarna pakt de loop zelf de volgende feature (C6); stap-modus in de pilot. **Blijft bij Carlo:** GOV-31 (= GOV-18 van model 1.0), GOV-32, GOV-37, GOV-38, GOV-42, GOV-43, GOV-45, GOV-46, GOV-47, GOV-48 (frontend met mockdata, C32); nooit automatisch: de loop starten zonder go, mergen, plan of design system wijzigen, releasen, dependency buiten budget, hoger model dan goedgekeurd.

## Processen
Zie [overzichten/proces-catalogus.md](overzichten/proces-catalogus.md). Geldend: PRC-21 (m01, gewijzigd), PRC-25 (m05, gewijzigd: hervatten, pauze, noodstop), PRC-27 (m07), PRC-29 (m09) en de nieuwe PRC-30 t/m PRC-36 (Mermaid in [processen/](processen/), versie 1.0). Vervangen: PRC-22, 23, 24, 26 en 28 (CHG-208). De `.bpmn`-bestanden van pakket 1 zijn niet gewijzigd.

## Rollen en agents (besloten inrichting)

| Rol | Uitvoerder | Later | Label |
|---|---|---|---|
| ROL-01 project owner | Carlo; levert design system en het ontwerp van een nieuw soort scherm, keurt de frontend met mockdata goed (GOV-48), richt Jira in | — | feit; C2, C30-C32 |
| ROL-02 regie | AGT-08 hoofdsessie: orkestreert PRC-30..36 vanuit de hoofdworktree, normaliseert uitkomsten, beantwoordt vragen over alle worktrees | — | feit; B-200 |
| ROL-03 business analist | AGT-02 Socrates; vragen over de bedoeling eerst via AGT-09 | — | feit; besluit 5 |
| ROL-04 systeemarchitect | AGT-03 Atlas: beoordeelt afwijkingen per taak, ontwerpafwijkingen uit de review en de feature; onafhankelijkheid bij twijfel; ADR-007, ADR-008 | — | feit; C14, C33 |
| ROL-27 developer | AGT-30 Neo, AGT-20 Neo-licht, AGT-21 Neo-diep; taakbranch in de hoofdworktree, ponytail, Impeccable voor frontend | — | feit; C28, C30 |
| ROL-28 tester | AGT-31 Trace: tests na de bouw (testplan: eerst de rijen uit de criteria zonder de code te lezen, dan de acties), conform vaststellen, featuretest; ook ROL-25 | — | feit; C14, C24, C26; C6 (stap 8) |
| ROL-29 reviewer code en security | AGT-34 Sentinel cloud (GitHub App, ADR-007): codereview per taak, securityreview per feature en per risicotaak na een geslaagde codereview; AGT-29 lokaal buiten de loop | — | B-200; B-201 |
| ROL-30 backlog- en integratiebeheer (nieuw) | AGT-32 backlog-manager (ook reviewverzoeken, één tegelijk, label review-bezig), AGT-33 poll-subagent | — | C8, C17; B-201 |
| ROL-09 controleur | AGT-09, AGT-10 | — | feit |
| ROL-20 taakplanner | AGT-22 task-planner; ook P2/P3-beoordeling en hersteltaken | — | C21 |
| ROL-21 eenvoudscontroleur | AGT-23 simplicity-guard, alleen plan-modus | — | C26, C27 |
| ROL-22 PR-beheer | AGT-32 | — | B-200 (AGT-24 vervallen) |
| ROL-23 statusrapportage | AGT-32 en Jira; Feature Brief | — | B-200 (AGT-25 vervallen) |
| ROL-24 UI-ontwerper | Carlo (nieuw soort scherm), AGT-30 (scherm dat lijkt op een goedgekeurd scherm) | AGT-26 niet nodig | C30, C31 |
| ROL-25 designreviewer | AGT-31 Trace (met Impeccable) | AGT-27 design-reviewer | besluit 22c |
| ROL-26 releasevoorbereiding | ROL-01, buiten de loop | AGT-28 release-manager | besluit 24a, 24b |

Bevoegdheden in het kort: alleen Carlo beslist over plan, design system, frontend met mockdata, merge, release, escalaties (ook een te grote wijziging voor de review: opsplitsen, override of doorgaan zonder review), modelkeuze boven de grens en open securityrisico's. Geen agent merget naar `main`; de backlog-manager merget alleen taken in de featurebranch en main in de featurebranch. De cloud-Sentinel kan niet pushen of mergen en keurt nooit goed; na S4 heeft hij ook technisch geen goedkeurrecht meer (FND-277). Alleen de backlog-manager schrijft in Jira; Neo en Trace krijgen `disallowedTools: mcp__*` (C8).

## Systemen
Claude Code (hoofdsessie altijd in de hoofdworktree) · git (featurebranch per epic, taakbranch per taak, merge-commits; `.worktrees/<epic>` alleen bij parallel werk) · GitHub en CI (taak-PR's naar de featurebranch, feature-PR naar main, cloud-Sentinel) · Jira (statussen, labels, geheugen, vragen VR-<nr>) · `.devloop/` (lokale taakbrief en rapporten per ronde, besluitenlogboek, Jira-tabel; buiten git) · besluitenlogboek (Jira-commentaar `BES-<nr>` op het epic en `.devloop/besluiten.md`) · eigen server (in de pilot uitrol door Carlo). Werkmiddelen: zie register `werkmiddelen` (nieuw: taak-merge, review-poll).

## Overdrachten

| Van | Naar | Wat | Waar |
|---|---|---|---|
| Loop 1 (AGT-08, AGT-02, AGT-03) | Jira, Carlo | backlog na GOV-18 = GOV-31 | ACT-21.3 |
| Carlo | AGT-08 | start van de loop, besluiten, akkoord frontend, merge, release-go | GOV-32, 37, 38, 48, 42, 43 |
| AGT-32 | AGT-08 | stand uit Jira | ACT-30.1-30.5 |
| AGT-08 | AGT-22 | opdracht met Jira-taak | ACT-31.3 |
| AGT-22 | AGT-30 (via AGT-08) | task-brief-r<n>.md | ACT-31.5 |
| AGT-30, AGT-31 | AGT-32 (via AGT-08) | commentaartekst voor Jira | ACT-31.7, 32.3, 32.7 |
| AGT-31 | AGT-03 | afwijking met design-drift | ACT-32.5, 34.5 |
| AGT-32 | GitHub, AGT-34 | push, PR; reviewverzoek `@<APP_SLUG> <type> review`, één tegelijk | ACT-32.6, 34.6, 33.15 |
| AGT-34 | AGT-33, AGT-08 | reviewcommentaar | ACT-33.1-33.4 |
| AGT-08 | AGT-22, AGT-03 | P2/P3, ontwerpkwestie | ACT-33.5, 33.11 |
| AGT-32 | Carlo | bericht Klaar voor merge | ACT-34.8 |
| AGT-08 | AGT-09, AGT-02 of AGT-03 | vraag over eis, paginabrief of ontwerp | ACT-27.1 |

## Wat Carlo moet weten
- **Agents en skills zijn nog niet doorgevoerd.** De volgorde staat in de [doorvoerlijst](doorvoerlijst.md), deel CHG-208; F1 is beantwoord (ADR-007) en het eindontwerp is goedgekeurd (stap 6a). Stap 7 en verder beginnen met jouw aparte go.
- **Sentinel vraagt eerst jouw wijzigingen:** S0 (anders faalt mogelijk elke review, FND-275) en verder S1, S2, S4-S9 (doorvoerlijst stap 3a), plus OPEN-230 (slug en account).
- **Wachten op Sentinel:** 👀 binnen 5 minuten na het eerste verzoek; daarna wacht de loop tot hoogstens 3 uur; nooit twee reviewverzoeken tegelijk (ook niet over features heen).
- **Twee proeven gaan voor:** Jira in een subagent (C9) en parallel werk in `.worktrees/` (C36).
- **Restrisico's:** geen onafhankelijke eenvoudscontrole per taak (FND-270); geen padcontrole, alleen review en nacontrole (C13); Jira-commentaar onder jouw naam (ASM-220); eigen ontwerp zonder onafhankelijke toets (FND-230).
- **Model 1.0** heeft de Jira-statussen, labels en het splitsen van UI-werk doorgevoerd in CHG-082 (B-59, stap 3 van de doorvoerlijst) en de skillstatus gelijkgetrokken in CHG-083 (B-60).
