# Activiteit-skillmatrix dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`activiteiten`, `raci`), versie 0.13, Goedgekeurd (2026-12-15, Carlo; CHG-208, CHG-209, CHG-210, CHG-211, CHG-212, CHG-213). Sinds CHG-213 geen werkmiddelen memory-check en ui-gates; ACT-36.5 is een taak van AGT-08 met browser-testing-with-devtools. Sinds CHG-212 geen werkmiddelen notify en decision-inbox; de vijf geraakte devloop-skills zijn doorgevoerd en staan op bestaat (CHG-212a). Sinds CHG-211 staan de devloop-skills op bestaat of koppelen (stap 8 doorgevoerd); in de vervallen rijen staat nog de stand van toen. De rijen van PRC-22, 23, 24, 26, 28 en ACT-25.3-25.6 hieronder zijn vervallen (historisch); de geldende rijen van PRC-30..36 staan onderaan. Versie 0.7 (2026-12-10): Besloten inrichting in de pilot. Elke activiteit is nagelopen op: geen geschikte uitvoerder, agent zonder afgebakende verantwoordelijkheid, ontbrekende skill, skill bij meerdere agents, onnodige overlap, één agent, onvoldoende verificatie, conflicterende verantwoordelijkheid. Elke skill met status nieuw valt ook onder FND-227.
**Legenda:** ACT activiteit · CAP capability · AGT agent · ROL rol · FND bevinding. SENTINEL-SET = sentinel-review, code-review-and-quality, security-and-hardening, secrets-detectie, dependency-audit, design-drift (bestaat), rls-isolation-reviewer (bestaat, bij multi-tenant).

| ACT | Naam | R | CAP | Skills | Werkmiddel | Hiaten |
|---|---|---|---|---|---|---|
| ACT-21.1 | Loop 1 | AGT-08 | CAP-77 | regie (bestaat), backlog-regie (uitbreiden) | — | FND-238 |
| ACT-21.2 | plan op eenvoud toetsen | AGT-23 | CAP-62 | simplicity-review (bestaat), code-simplification (onbekend) | — | — |
| ACT-21.3 | slice-plan goedkeuren | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.4 | development starten | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.5 | features bouwen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | FND-200 |
| ACT-21.6 | besluit nemen (vraag in de sessie) | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.7 | PR beoordelen en mergen | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.8 | releasen | ROL-01 | CAP-72, 73 | n.v.t. in de pilot; later release-readiness (nieuw) | — | — |
| ACT-22.1 | taakbrief schrijven | AGT-22 | CAP-61, 69 | task-brief, risk-triggers (nieuw), planning-and-task-breakdown (onbekend) | — | FND-216 |
| ACT-22.2 | testplan schrijven | AGT-31 | CAP-83 | testplan-economy (nieuw) | — | FND-227 |
| ACT-22.3 | testplan toetsen | AGT-23 | CAP-62 | simplicity-review (nieuw) | — | — |
| ACT-22.4 | bouwen met TDD | AGT-30 (of AGT-20, AGT-21) | CAP-82 | test-driven-development (bestaat), skill-router (koppelen), incremental-implementation, debugging-and-error-recovery, git-workflow-and-versioning, ci-cd-and-automation (onbekend), stack-dotnet, stack-nextjs (nieuw) | — | — |
| ACT-22.5 | gate-runner draaien | AGT-08 | CAP-64 | dev-loop-orchestration (nieuw) | gate-runner | — |
| ACT-22.6 | criteria toetsen | AGT-31 | CAP-84 | verification-before-completion (nieuw), browser-testing-with-devtools (onbekend), test-driven-development (bestaat), performance-optimization (onbekend), stack-dotnet, stack-nextjs (nieuw) | — | — |
| ACT-22.7 | code reviewen | AGT-29 | CAP-85, 86 | SENTINEL-SET | — | FND-236, FND-209 |
| ACT-22.8 | eenvoud en scope toetsen | AGT-23 | CAP-62 | simplicity-review (nieuw) | — | — |
| ACT-22.9 | security toetsen | AGT-29 | CAP-86, 85 | SENTINEL-SET | — | FND-236 |
| ACT-22.10 | herstelronde uitvoeren | AGT-08 | CAP-60 | dev-loop-orchestration, verdict-normalization (nieuw) | — | — |
| ACT-22.11 | conformiteit taak toetsen | AGT-03 | CAP-63 | conformity-check (nieuw), architect-clarification (bestaat) | — | FND-236 |
| ACT-22.12 | pushen, PR bijwerken | AGT-08 | CAP-65 | pr-lifecycle (nieuw), git-workflow-and-versioning, pr (onbekend) | — | FND-200 |
| ACT-22.13 | escalatie beslissen (taak) | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-22.14 | CI en draft-PR | extern | CAP-64 | n.v.t. (extern); inrichting ci-cd-and-automation (onbekend) | — | — |
| ACT-23.1 | geheugen controleren | AGT-08 | CAP-74 | dev-loop-orchestration (nieuw) | memory-check | — |
| ACT-23.2 | worktree en branch maken | AGT-08 | CAP-78 | dev-loop-orchestration (nieuw), git-workflow-and-versioning (onbekend) | worktree-lifecycle | — |
| ACT-23.3 | taken uitvoeren | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | — | — |
| ACT-23.4 | feature toetsen aan plan | AGT-03 | CAP-63 | conformity-check (nieuw), architect-clarification (bestaat) | — | FND-236 |
| ACT-23.5 | feature reviewen | AGT-29 | CAP-85, 86 | SENTINEL-SET | — | FND-208, FND-209, FND-236 |
| ACT-23.6 | rebasen en CI | AGT-08 | CAP-65, 64 | pr-lifecycle (nieuw) | rebase-push | — |
| ACT-23.7 | ready, Feature Brief | AGT-08 | CAP-65, 66 | pr-lifecycle, status-report (nieuw) | — | FND-217 |
| ACT-23.8 | rework-taak toevoegen | AGT-08 | CAP-61 | backlog-regie (uitbreiden) | rework-task | — |
| ACT-23.9 | PR beoordelen | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-24.1 | ronde tellen | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | state-and-event-log | — |
| ACT-24.2 | bevindingen oplossen | AGT-30 (ronde 3: AGT-21) | CAP-82 | test-driven-development (bestaat), debugging-and-error-recovery (onbekend) | — | — |
| ACT-24.3 | opnieuw inplannen | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | state-and-event-log | FND-216 |
| ACT-24.4 | gate-runner (herstel) | AGT-08 | CAP-64 | dev-loop-orchestration (nieuw) | gate-runner | — |
| ACT-24.5 | opnieuw testen en reviewen | AGT-31, AGT-29, AGT-23 | CAP-84, 85, 86, 62 | SENTINEL-SET, verification-before-completion, simplicity-review, verdict-normalization (nieuw) | — | FND-236 |
| ACT-24.6 | samenvatting en aanbeveling | AGT-08 | CAP-76 | dev-loop-orchestration (nieuw) | — | — |
| ACT-24.7 | escalatie beslissen (herstel) | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-25.1 | stand lezen, open vragen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | FND-200 |
| ACT-25.2 | laatste stap bepalen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | state-and-event-log | — |
| ACT-25.3 | Ready-features kiezen | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | admission-queue | — |
| ACT-25.4 | in wachtrij zetten | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | admission-queue | — |
| ACT-25.5 | geheugen controleren (toelating) | AGT-08 | CAP-74 | dev-loop-orchestration (nieuw) | memory-check | — |
| ACT-25.6 | feature starten | AGT-08 | CAP-60 | dev-loop-orchestration (nieuw) | — | — |
| ACT-25.7 | stand bewaren (pauze) | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | pause-and-stop | — |
| ACT-25.8 | alles stoppen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | pause-and-stop | — |
| ACT-26.1 | metrics berekenen | AGT-08 | CAP-67 | backlog-regie (uitbreiden) | runway-metrics | FND-238 |
| ACT-26.2 | plandekking beoordelen | AGT-03 | CAP-80 | architect-implementation-plan (uitbreiden) | — | FND-224 |
| ACT-26.3 | omvang en DoR beoordelen | AGT-22 | CAP-61, 80 | task-brief (nieuw); bij Atlas (C): architect-implementation-plan (uitbreiden) | — | — |
| ACT-26.4 | advies bundelen | AGT-08 | CAP-66 | status-report (nieuw) | — | — |
| ACT-26.5 | actief melden | AGT-08 | CAP-66 | status-report (nieuw) | notify | — |
| ACT-26.6 | beslissen backlog-drempel | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-27.1 | zelf beantwoorden | vragende agent | CAP-81 | geen eigen skill; bij doorverwijzen requirements-clarification (uitbreiden), architect-clarification (bestaat) | — | FND-233 |
| ACT-27.2 | vragenpakket maken | AGT-08 | CAP-68 | question-pack (bestaat) | — | — |
| ACT-27.3 | vragenpakket aan Carlo stellen | AGT-08 | CAP-66, 68, 87 | question-pack (bestaat), status-report (bestaat; AGT-32), jira-taakstroom (bestaat; AGT-32) | — | vragenpakket en besluiten op dezelfde manier: AGT-32 plaatst VR (CHG-212) |
| ACT-27.4 | vragenpakket beantwoorden | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-27.5 | doorgaan op standaardantwoord | AGT-08 | CAP-68, 69 | question-pack, risk-triggers (bestaat) | — | — |
| ACT-27.6 | besluit vastleggen | AGT-08 (Jira via AGT-32) | CAP-68 | decision-log (bestaat), domain-modeling (onbekend) | — | — |
| ACT-27.7 | interactief grillen | AGT-08 | CAP-79 | grilling (onbekend) | — | — (geen GOV: geen akkoordmoment) |
| ACT-28.1 | ontwerpbrief | AGT-02 | CAP-70 | paginalijst-en-paginabrieven (bestaat); later design-brief (nieuw) | — | — |
| ACT-28.2 | ontwerp maken | ROL-01 | CAP-70 | n.v.t. (mens); later impeccable, frontend-ui-engineering (onbekend) | — | FND-230 |
| ACT-28.3 | ontwerp goedkeuren | ROL-01 | CAP-75 | n.v.t. (mens) | — | FND-230 |
| ACT-28.4 | bouwen volgens ontwerp | AGT-30 | CAP-82 | frontend-ui-engineering (onbekend), test-driven-development (bestaat), stack-nextjs (nieuw) | — | — |
| ACT-28.5 | UI-gates draaien | AGT-08 | CAP-71 | browser-testing-with-devtools (onbekend) | ui-gates | FND-226 |
| ACT-28.6 | design review | AGT-31 | CAP-71 | browser-testing-with-devtools (onbekend); later design-review (nieuw), accessibility-review (onbekend) | — | FND-226 |
| ACT-29.1 | release voorbereiden | ROL-01 | CAP-72 | n.v.t. in de pilot; later release-readiness (nieuw), shipping-and-launch (onbekend) | — | — |
| ACT-29.2 | naar staging | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.3 | smoke-test | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.4 | staging terugdraaien | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.5 | go of no-go | ROL-01 | CAP-75 | n.v.t. (mens) | — | FND-216 |
| ACT-29.6 | naar productie | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.7 | monitoren | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.8 | rollback | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |

**Skill bij meerdere agents** (bewust, 0.7): test-driven-development (AGT-30, AGT-21, AGT-31), risk-triggers (AGT-22, AGT-03, AGT-08), git-workflow-and-versioning (AGT-30, AGT-31, AGT-08), requirements-clarification (AGT-02, AGT-09), browser-testing-with-devtools (AGT-30, AGT-31, AGT-08). design-drift (AGT-29) levert input voor conformity-check (AGT-03), besluit 16.

## Nieuw in CHG-208 (versie 0.8)

Hiaten per activiteit nagelopen op dezelfde punten als hierboven. Gewijzigd in PRC-21 en PRC-25: ACT-21.1 (start ook door ACT-30.8), 21.4 (loop starten), 21.5 (roept PRC-30..36 aan), 21.7 (feature-PR), 25.1 en 25.2 (hervatten uit Jira).

| ACT | Naam | R | CAP | Skills | Werkmiddel | Hiaten |
|---|---|---|---|---|---|---|
| ACT-30.1 | In Progress op Carlo zoeken | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | FND-261 |
| ACT-30.2 | In Progress zonder toewijzing zoeken | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-30.3 | taken aan Carlo toewijzen | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-30.4 | eerste epic in To Do kiezen | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-30.5 | feature en stap bepalen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | FND-200 |
| ACT-30.6 | feature op In Progress | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-30.7 | featurebranch en basis | AGT-32 | CAP-65 | pr-lifecycle (bestaat) | — | — |
| ACT-30.8 | volgende slice aanvragen | AGT-08 | CAP-60, 77 | dev-loop-orchestration (bestaat), regie (bestaat), backlog-regie (uitbreiden) | — | — |
| ACT-30.9 | onafhankelijkheid toetsen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-31.1 | volgende taak | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-31.2 | taakbranch maken | AGT-32 | CAP-65, 87 | pr-lifecycle (bestaat), jira-taakstroom (bestaat) | — | — |
| ACT-31.3 | taakbrief schrijven | AGT-22 | CAP-61, 69 | task-brief (bestaat), risk-triggers (bestaat), planning-and-task-breakdown (onbekend) | — | FND-254 |
| ACT-31.4 | vraag via vragenstroom | AGT-08 | CAP-68 | question-pack (bestaat) | — | — |
| ACT-31.5 | bouwen met TDD | AGT-30/20/21 | CAP-82 | test-driven-development (bestaat), ponytail (nieuw), incremental-implementation, debugging-and-error-recovery (onbekend), stack-dotnet (koppelen), stack-nextjs (bestaat), impeccable (koppelen; alleen backendtaak na akkoord frontend die het scherm raakt), verification-before-completion (koppelen), skill-router (koppelen) | — | FND-262 |
| ACT-31.6 | gate-runner | AGT-08 | CAP-64 | dev-loop-orchestration (bestaat) | gate-runner | — |
| ACT-31.7 | status Tests | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-31.8 | Trace melden | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-31.10 | herplannen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-31.11 | goedgekeurde pakketten installeren | AGT-08 | CAP-78 | dev-loop-orchestration (bestaat) | — | mislukt: alleen een melding (CHG-211 W13) |
| ACT-32.1 | taak in Tests ophalen | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-32.2 | tests schrijven en draaien | AGT-31 | CAP-83, 84 | testplan-economy (bestaat), verification-before-completion (koppelen), test-driven-development (bestaat), stack-dotnet (koppelen), stack-nextjs (bestaat), browser-testing-with-devtools (onbekend) | — | — |
| ACT-32.3 | terug naar In Progress | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-32.4 | taak aan het plan toetsen | AGT-31 | CAP-63 | conformity-check (bestaat), design-drift (koppelen) | — | FND-267, FND-271 |
| ACT-32.5 | afwijking beoordelen | AGT-03 | CAP-63 | conformity-check (bestaat), architect-clarification (bestaat) | — | FND-268 |
| ACT-32.6 | pushen en taak-PR openen | AGT-32 | CAP-65 | pr-lifecycle (bestaat) | — | FND-263 |
| ACT-32.7 | In Review zetten | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-32.8 | featurebranch in taakbranch | AGT-32, AGT-08 | CAP-90 | pr-lifecycle (bestaat) | gate-runner | FND-273 |
| ACT-32.9 | label wacht-op-voorganger | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-33.1 | review uitvoeren | AGT-34 | CAP-85, 86 | definitie `sentinel/config/` (ADR-007) | — | FND-275, FND-277 |
| ACT-33.2 | wachten met review-poll | AGT-33 | CAP-88 | geen | review-poll | — |
| ACT-33.3 | verzoek opnieuw | AGT-32 | CAP-88 | pr-lifecycle (bestaat) | — | — |
| ACT-33.4 | uitkomst normaliseren | AGT-08 | CAP-60 | verdict-normalization (bestaat) | — | FND-278 |
| ACT-33.5 | P2 en P3 beoordelen | AGT-22 | CAP-89 | review-triage (bestaat) | — | — |
| ACT-33.6 | hersteltaak beschrijven | AGT-22 | CAP-89 | review-triage (bestaat) | — | — |
| ACT-33.7 | hersteltaak in Jira | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-33.9 | review geslaagd vastleggen | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-33.10 | taak in featurebranch | AGT-32 | CAP-90 | pr-lifecycle (bestaat) | taak-merge | FND-273 |
| ACT-33.11 | ontwerpafwijking beoordelen | AGT-03 | CAP-63 | conformity-check (bestaat), architect-clarification (bestaat) | — | — |
| ACT-33.12 | mergeconflict oplossen | bouwer van de taak (AGT-30 of AGT-21; Neo bij Neo-licht) | CAP-82, 90 | git-workflow-and-versioning (onbekend) | — | — |
| ACT-33.13 | opvolgers vrijgeven | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-33.14 | securityreview vragen | AGT-32 | CAP-88 | pr-lifecycle (bestaat), risk-triggers (bestaat) | — | — |
| ACT-33.15 | reviewverzoek plaatsen | AGT-32 | CAP-88 | pr-lifecycle (bestaat), jira-taakstroom (bestaat) | — | OPEN-230 |
| ACT-33.16 | eisvraag doorzetten | AGT-08 | CAP-68 | question-pack (bestaat) | — | — |
| ACT-33.17 | reviewverzoek afsluiten | AGT-32 | CAP-88, 87 | jira-taakstroom (bestaat) | — | — |
| ACT-33.18 | oud reviewverzoek nalopen | AGT-32 | CAP-88 | pr-lifecycle (bestaat) | — | — |
| ACT-33.19 | taak review-geslaagd zetten | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-34.1 | featurebranch controleren | AGT-32 | CAP-90 | pr-lifecycle (bestaat) | — | — |
| ACT-34.2 | mergeconflict oplossen | bouwer van de taak in het conflict (AGT-30 of AGT-21; Neo bij Neo-licht) | CAP-82, 90 | git-workflow-and-versioning (onbekend) | — | — |
| ACT-34.3 | feature testen, design-drift | AGT-31 | CAP-84, 63 | verification-before-completion (koppelen), test-driven-development (bestaat), design-drift (koppelen) | — | FND-271 |
| ACT-34.4 | hersteltaak in Jira | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-34.5 | feature aan het plan toetsen | AGT-03 | CAP-63 | conformity-check (bestaat), architect-clarification (bestaat) | — | — |
| ACT-34.6 | feature-PR openen | AGT-32 | CAP-65 | pr-lifecycle, status-report (bestaat) | — | — |
| ACT-34.7 | securityreview afhandelen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | deelproces PRC-33 |
| ACT-34.8 | Klaar voor merge, melden | AGT-32 (+ AGT-08 in de sessie) | CAP-66, 87 | status-report (bestaat), jira-taakstroom (bestaat) | — | — |
| ACT-34.9 | Done, opruimen | AGT-32 | CAP-87, 78 | jira-taakstroom (bestaat), pr-lifecycle (bestaat) | — | — |
| ACT-34.10 | main in featurebranch | AGT-32 | CAP-90 | pr-lifecycle (bestaat) | — | — |
| ACT-34.11 | CI lezen | AGT-32 | CAP-64 | pr-lifecycle (bestaat) | — | FND-263 |
| ACT-35.1 | kandidaat-feature kiezen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-35.2 | onafhankelijkheid toetsen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-35.3 | afhankelijkheid beoordelen | AGT-03 | CAP-80 | architect-implementation-plan (uitbreiden) | — | — |
| ACT-35.4 | worktree maken | AGT-32 | CAP-78 | geen eigen skill bij AGT-32 (opdracht van AGT-08, dev-loop-orchestration) | worktree-lifecycle | FND-265, FND-272 |
| ACT-35.5 | feature in worktree | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | OPEN-229 |
| ACT-35.6 | vragen beantwoorden | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-35.7 | worktree opruimen | AGT-32 | CAP-78 | geen eigen skill bij AGT-32 (opdracht van AGT-08, dev-loop-orchestration) | worktree-lifecycle | — |
| ACT-35.8 | beide mappen nacontroleren | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-36.1 | ontwerp vragen | AGT-08 | CAP-68 | question-pack (bestaat) | — | — |
| ACT-36.2 | ontwerp aanleveren | ROL-01 | CAP-70, 75 | n.v.t. (mens) | — | FND-230 |
| ACT-36.4 | frontend met mockdata | AGT-30 | CAP-82, 70 | impeccable (koppelen), frontend-ui-engineering (onbekend), stack-nextjs (bestaat), test-driven-development (bestaat) | — | — |
| ACT-36.5 | UI-gates (browsercontrole, dev-server) | AGT-08 | CAP-71 | browser-testing-with-devtools (onbekend; koppeling stap 11c) | — | — |
| ACT-36.6 | design review | AGT-31 | CAP-71 | impeccable (koppelen), browser-testing-with-devtools, accessibility-review (onbekend) | — | — |
| ACT-36.7 | backendtaak vrijgeven | AGT-32 | CAP-87 | jira-taakstroom (bestaat) | — | — |
| ACT-36.8 | lijkt op goedgekeurd scherm | AGT-08 | CAP-70 | dev-loop-orchestration (bestaat) | — | twijfel = nee |

**Skill bij meerdere agents** (bewust, 0.8): conformity-check (AGT-31, AGT-03), design-drift (AGT-29 lokaal, AGT-31), impeccable (AGT-30, AGT-31), git-workflow-and-versioning (AGT-30, AGT-31; sinds CHG-211 niet meer bij AGT-32; bij een mergeconflict ook de bouwer AGT-21), test-driven-development (AGT-30, AGT-21, AGT-31). **Eén agent:** AGT-32 draagt alle Jira- en PR-stappen (vgl. FND-200).
