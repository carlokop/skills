# Capabilities en skills dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`capabilities`, `skills`, `werkmiddelen`, `raci`), versie 0.8, Goedgekeurd (2026-12-14, Carlo; CHG-208, B-200).
**Legenda:** CAP capability · AGT agent · ACT activiteit · FND bevinding · PRP voorstel · OPEN open vraag · ASM aanname. Status: bestaat · uitbreiden · koppelen · nieuw · onbekend (bpmn-conventies). Externe skills staan op onbekend tot Carlo werking en koppeling bevestigt (ASM-206, OPEN-206). Werkmiddelen zijn scripts, geen skills (ASM-203). De lokale Sentinel-skills blijven voor lokaal testen, buiten de loop (CHG-208).

## Per capability

| CAP | Naam | Skills (status) | Werkmiddelen |
|---|---|---|---|
| CAP-82 | implementeren via TDD | test-driven-development (bestaat), ponytail (nieuw, extern), skill-router (koppelen), incremental-implementation, debugging-and-error-recovery, git-workflow-and-versioning, frontend-ui-engineering (onbekend), stack-dotnet, stack-nextjs (nieuw) | — |
| CAP-83 | testplan uit acceptatiecriteria | testplan-economy (nieuw; bij de tests na de bouw), testplan-en-rapport (onbekend, niet gekoppeld) | — |
| CAP-84 | criteria toetsen met bewijs | verification-before-completion (nieuw), browser-testing-with-devtools, performance-optimization (onbekend) | — |
| CAP-85 | codereview | cloud-definitie AGT-34 (onbekend, OPEN-226); lokaal buiten de loop: sentinel-review, code-review-and-quality (bestaat) | — |
| CAP-86 | securityreview | cloud-definitie AGT-34 (onbekend); lokaal buiten de loop: sentinel-review, security-and-hardening, secrets-detectie, dependency-audit, rls-isolation-reviewer (bestaat) | — |
| CAP-60 | orkestratie en toestand | dev-loop-orchestration, verdict-normalization (nieuw), regie (uitbreiden) | pause-and-stop (state-and-event-log en admission-queue vervallen) |
| CAP-61 | taakbrief en DoR | task-brief (nieuw), planning-and-task-breakdown (onbekend) | — (rework-task vervallen) |
| CAP-62 | eenvoudstoets (alleen plan) | simplicity-review (nieuw), code-simplification (onbekend) | — |
| CAP-63 | conformiteitstoets aan plan | conformity-check (nieuw; Trace- en Atlas-modus), architect-clarification (bestaat), design-drift (koppelen aan AGT-31) | — |
| CAP-64 | deterministische poorten | ci-cd-and-automation (onbekend) | gate-runner |
| CAP-65 | git- en PR-beheer | pr-lifecycle (nieuw), git-workflow-and-versioning (onbekend), pr (koppelen) | — (rebase-push vervallen) |
| CAP-66 | status en Decision Inbox | status-report (nieuw) | notify, decision-inbox |
| CAP-67 | voorraadmeting backlog | vervallen met PRC-26 (CHG-208) | — (runway-metrics vervallen) |
| CAP-68 | vragen bundelen en vastleggen | question-pack, decision-log (nieuw), vragen-en-akkoordrondes (uitbreiden), domain-modeling (onbekend) | decision-inbox |
| CAP-69 | risicobeoordeling | risk-triggers, task-brief (nieuw) | — |
| CAP-70 | UI-ontwerp binnen design system | impeccable (koppelen), frontend-ui-engineering (onbekend), paginalijst-en-paginabrieven (bestaat) | — |
| CAP-71 | designreview en UI-poorten | impeccable (koppelen), browser-testing-with-devtools, accessibility-review (onbekend); later design-review (nieuw) | ui-gates |
| CAP-72 | releasevoorbereiding | later release-readiness (nieuw), shipping-and-launch (onbekend) | — |
| CAP-73 | uitrol en rollback | ci-cd-and-automation (onbekend) | deploy-pipeline (later) |
| CAP-74 | resourcebewaking | dev-loop-orchestration (nieuw) | memory-check |
| CAP-75 | beslissen en goedkeuren (mens) | n.v.t. (Carlo) | — |
| CAP-76 | escalatie samenvatten | dev-loop-orchestration (nieuw) | — |
| CAP-77 | analyse en planning (Loop 1) | regie, backlog-regie (uitbreiden) en de skills van model 1.0 | — |
| CAP-78 | werkruimtebeheer | git-workflow-and-versioning (onbekend) | worktree-lifecycle (uitbreiden) |
| CAP-79 | interactief bevragen | grilling (onbekend) | — |
| CAP-80 | plandekking en afhankelijkheid beoordelen | architect-implementation-plan (uitbreiden), task-brief (nieuw) | — |
| CAP-81 | vraag zelf beantwoorden of doorverwijzen | requirements-clarification (uitbreiden), architect-clarification (bestaat) | — |
| CAP-87 | Jira-taakstroom beheren | jira-taakstroom (nieuw) | — |
| CAP-88 | cloudreview aanvragen en uitlezen | pr-lifecycle (nieuw) | review-poll (nieuw) |
| CAP-89 | reviewbevindingen beoordelen | review-triage (nieuw) | — |
| CAP-90 | taken in de feature integreren | pr-lifecycle (nieuw), git-workflow-and-versioning (onbekend) | taak-merge (nieuw) |

## Nieuwe of gewijzigde skills: wat ze moeten kunnen

| Skill (werknaam) | Capability | Activiteiten | Input | Output | Validatie |
|---|---|---|---|---|---|
| dev-loop-orchestration | CAP-60, 74, 76 | ACT-21.5, 30.5, 30.9, 31.1, 31.6, 31.8, 31.10, 34.7, 35.1-35.8, 36.5, 36.8 | start, Jira-stand, plan-uittreksel | subagents, genormaliseerde uitkomsten, inbox-items | PRC-30..36; altijd hoofdworktree; geen state.json; grenzen 2 en 3, daarna GOV-37 |
| verdict-normalization | CAP-60 | ACT-33.4 | PR-commentaar AGT-34, uitkomst AGT-31 | besluit, P0..P3, ontwerpafwijkingen | P0/P1 herstel; P2/P3 naar triage; 2 rondes per PR; onleesbaar = ONVOLLEDIG |
| task-brief | CAP-61, 69, 80 | ACT-31.3 | Jira-taak, subtaken, commentaar, werkpakket | task-brief.md | DoR; geen git mv; impeccable bij frontend (FND-254) |
| conformity-check | CAP-63 | ACT-32.4, 32.5, 33.11, 34.5 | taakbrief of featurediff, plansecties, design-drift | conform; of aanvaardbaar, code terug, GOV-38 | elke uitkomst met plansectie; Trace deelt niet in |
| pr-lifecycle | CAP-65, 88, 90 | ACT-30.7, 31.2, 32.6, 32.8, 33.3, 33.10, 34.1, 34.6, 34.10, 34.11 | branch, taak, feature | push, PR's, `@ck-sentinel`, merges | merge-commits; geen rebase of force na eerste push; taak-merge alleen als de featurebranch nergens is uitgecheckt |
| status-report | CAP-66 | ACT-34.6, 34.8 | uitkomsten in Jira, rapporten | Feature Brief, bericht | elke bewering met verwijzing; geen STATUS.md |
| simplicity-review | CAP-62 | ACT-21.2 | plan, eisen, budget | SCHRAPPEN/VEREENVOUDIGEN/RECHTVAARDIGEN/OK | alleen plan-modus |
| testplan-economy | CAP-83 | ACT-32.2 | taakbrief, bestaande tests | testplantabel | elk criterium een rij |
| jira-taakstroom | CAP-87 | ACT-30.1-30.4, 30.6, 31.7, 32.1, 32.3, 32.7, 32.9, 33.7, 33.9, 33.13, 34.4, 34.8, 34.9, 36.7 | Jira-project, stand | taken, statussen, labels, commentaar, hersteltaken | zoekvolgorde wens 5; ASM-224; teller per PR; Jira onbereikbaar → GOV-37 |
| review-triage | CAP-89 | ACT-33.5, 33.6 | P2/P3, taakbrief, diff | echt, onterecht, bewust; hersteltaak | geen afwijzing zonder geval; ontwerpkwestie naar Atlas |
| ponytail (extern) | CAP-82 | ACT-31.5 | taak | kleinste volledige wijziging | niveau full; niet snijden in validatie, security, a11y |

Werkmiddelen nieuw: taak-merge (ACT-33.10), review-poll (ACT-33.2). Niet in de loop: ponytail-review, -audit, -debt, -gain, -task-to-pr (op verzoek, C29); Matt Pocock tdd, diagnosing-bugs, code-review, implement, implement-spec, to-tickets, triage, wayfinder, prototype (ASM-231).
