# Capabilities en skills dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`capabilities`, `skills`, `werkmiddelen`, `raci`), versie 0.13, Goedgekeurd (2026-12-15, Carlo; CHG-208, B-200; CHG-209, B-201; CHG-210, B-202; CHG-211, B-203; CHG-212, B-204; CHG-213, B-205). CHG-213: memory-check en ui-gates vervallen; gate-runner uitbreiden (allowlist alleen uit ~/.config/devloop/). CHG-212: notify en decision-inbox vervallen; dev-loop-orchestration, status-report, question-pack, decision-log en jira-taakstroom doorgevoerd in stap 11a en weer op bestaat (CHG-212a). De 16 devloop-skills zijn in stap 8 doorgevoerd in `agents/devloop/skills/` (plugin devloop). Status volgens bpmn-conventies: bestaat als de skill in een agentbestand staat of de gebruiker AGT-08 is, anders koppelen (CHG-211).
**Legenda:** CAP capability · AGT agent · ACT activiteit · FND bevinding · PRP voorstel · OPEN open vraag · ASM aanname. Status: bestaat · uitbreiden · koppelen · nieuw · onbekend (bpmn-conventies). Externe skills staan op onbekend tot Carlo werking en koppeling bevestigt (ASM-206, OPEN-206). Werkmiddelen zijn scripts, geen skills (ASM-203). De lokale Sentinel-skills blijven voor lokaal testen, buiten de loop (CHG-208).

## Per capability

| CAP | Naam | Skills (status) | Werkmiddelen |
|---|---|---|---|
| CAP-82 | implementeren via TDD | test-driven-development (bestaat), ponytail (nieuw, extern), skill-router (koppelen), incremental-implementation, debugging-and-error-recovery, git-workflow-and-versioning, frontend-ui-engineering (onbekend), stack-dotnet, stack-nextjs (bestaat) | — |
| CAP-83 | testplan uit acceptatiecriteria | testplan-economy (bestaat; na de bouw, in twee fasen), testplan-en-rapport (onbekend, niet gekoppeld) | — |
| CAP-84 | criteria toetsen met bewijs | verification-before-completion (koppelen), browser-testing-with-devtools, performance-optimization (onbekend) | — |
| CAP-85 | codereview | definitie AGT-34 in `sentinel/config/` (ADR-007); lokaal buiten de loop: sentinel-review, code-review-and-quality (bestaat) | — |
| CAP-86 | securityreview | definitie AGT-34 in `sentinel/config/` (ADR-007); lokaal buiten de loop: sentinel-review, security-and-hardening, secrets-detectie, dependency-audit, rls-isolation-reviewer (bestaat) | — |
| CAP-60 | orkestratie en toestand | dev-loop-orchestration, verdict-normalization, regie (bestaat) | pause-and-stop (state-and-event-log en admission-queue vervallen) |
| CAP-61 | taakbrief en DoR | task-brief (bestaat), planning-and-task-breakdown (onbekend) | — (rework-task vervallen) |
| CAP-62 | eenvoudstoets (alleen plan) | simplicity-review (bestaat), code-simplification (onbekend) | — |
| CAP-63 | conformiteitstoets aan plan | conformity-check (bestaat; Trace- en Atlas-modus), architect-clarification (bestaat), design-drift (koppelen aan AGT-31) | — |
| CAP-64 | deterministische poorten | ci-cd-and-automation (onbekend) | gate-runner (uitbreiden, CHG-213) |
| CAP-65 | git- en PR-beheer | pr-lifecycle (bestaat); pr vervallen (CHG-211) | — (rebase-push vervallen) |
| CAP-66 | status en meldingen aan Carlo | status-report (bestaat) | — (notify en decision-inbox vervallen, CHG-212) |
| CAP-67 | voorraadmeting backlog | vervallen met PRC-26 (CHG-208) | — (runway-metrics vervallen) |
| CAP-68 | vragen bundelen en vastleggen | question-pack, decision-log, vragen-en-akkoordrondes (bestaat), domain-modeling (onbekend) | — (decision-inbox vervallen, CHG-212) |
| CAP-69 | risicobeoordeling | risk-triggers, task-brief (bestaat) | — |
| CAP-70 | UI-ontwerp binnen design system | impeccable (koppelen), frontend-ui-engineering (onbekend), paginalijst-en-paginabrieven (bestaat) | — |
| CAP-71 | designreview en UI-poorten | impeccable (koppelen), browser-testing-with-devtools (onbekend; ACT-36.5 zonder werkmiddel, koppeling stap 11c), accessibility-review (onbekend); later design-review (nieuw) | — (ui-gates vervallen, CHG-213) |
| CAP-72 | releasevoorbereiding | later release-readiness (nieuw), shipping-and-launch (onbekend) | — |
| CAP-73 | uitrol en rollback | ci-cd-and-automation (onbekend) | deploy-pipeline (later) |
| CAP-74 | resourcebewaking (alleen vóór een tweede feature, PRC-35 X9; OPEN-231) | dev-loop-orchestration (bestaat) | — (memory-check vervallen, CHG-213) |
| CAP-75 | beslissen en goedkeuren (mens) | n.v.t. (Carlo) | — |
| CAP-76 | escalatie samenvatten | dev-loop-orchestration (bestaat) | — |
| CAP-77 | analyse en planning (Loop 1) | regie (bestaat), backlog-regie (uitbreiden) en de skills van model 1.0 | — |
| CAP-78 | werkruimtebeheer | dev-loop-orchestration (bestaat; ACT-31.11 en de opdracht aan AGT-32 voor ACT-35.4, 35.7) | worktree-lifecycle (uitbreiden) |
| CAP-79 | interactief bevragen | grilling (onbekend) | — |
| CAP-80 | plandekking en afhankelijkheid beoordelen | architect-implementation-plan (uitbreiden), task-brief (bestaat) | — |
| CAP-81 | vraag zelf beantwoorden of doorverwijzen | requirements-clarification (uitbreiden), architect-clarification (bestaat) | — |
| CAP-87 | Jira-taakstroom beheren | jira-taakstroom (bestaat) | — |
| CAP-88 | cloudreview aanvragen, uitlezen en afsluiten (één verzoek tegelijk) | pr-lifecycle, jira-taakstroom (bestaat) | review-poll (nieuw) |
| CAP-89 | reviewbevindingen beoordelen | review-triage (bestaat) | — |
| CAP-90 | taken in de feature integreren | pr-lifecycle (bestaat), git-workflow-and-versioning (onbekend; alleen bij Neo en Trace) | taak-merge (nieuw) |

## Nieuwe of gewijzigde skills: wat ze moeten kunnen

| Skill (werknaam) | Capability | Activiteiten | Input | Output | Validatie |
|---|---|---|---|---|---|
| dev-loop-orchestration | CAP-60, 74, 76, 78 | ACT-21.5, 30.5, 30.8, 30.9, 31.1, 31.6, 31.8, 31.10, 31.11, 34.7, 35.1-35.8, 36.5, 36.8 | start, Jira-stand, plan-uittreksel | subagents, genormaliseerde uitkomsten, vragen aan Carlo in de sessie (aanbevolen keuze) | PRC-30..36; routering met voorrang; altijd hoofdworktree; geen state.json; grenzen 2 en 3, daarna GOV-37; rood meteen, de rest bij het stoppunt; elke open VR hoogstens één keer per sessie; bij hervatten eerst de open VR (CHG-212) |
| verdict-normalization | CAP-60 | ACT-33.4 | marker en tekst van de uitkomst van AGT-34 | verdict; critical = P0, high = P1, medium = P2, low en info = P3; Open vragen gesplitst (Atlas, Socrates); notities en delen | ONVOLLEDIG = incomplete of geen geldige marker; too_big naar GOV-37 (d); P0/P1 herstel; P2/P3 naar triage; 2 rondes per PR |
| task-brief | CAP-61, 69, 80 | ACT-31.3 | Jira-taak, subtaken, commentaar, werkpakket | task-brief-r<n>.md per ronde | DoR; geen git mv; impeccable bij frontend (FND-254), ook backendtaak na akkoord frontend; ronde 3 neo-diep (C1); boven ~400 regels alleen signaal, terug naar Atlas alleen als de taak niet in één sessie past (C2) |
| conformity-check | CAP-63 | ACT-32.4, 32.5, 33.11, 34.5 | taakbrief of featurediff, plansecties, design-drift | conform; of aanvaardbaar, code terug, GOV-38 | elke uitkomst met plansectie; Trace deelt niet in |
| pr-lifecycle | CAP-65, 88, 90 | ACT-30.7, 31.2, 32.6, 32.8, 33.3, 33.10, 33.14, 33.15, 33.18, 34.1, 34.6, 34.10, 34.11 | branch, taak, feature | push, PR's (taak-PR met titel `<sleutel> <titel>` en tekst `Jira: <sleutel>`), reviewverzoek `@<APP_SLUG> <type> review` (één tegelijk), merges | merge-commits; geen rebase of force na eerste push; geen refspec naar een andere branch of naar main; taak-merge alleen als de featurebranch nergens is uitgecheckt |
| status-report | CAP-66 | ACT-27.3, 34.6, 34.8 | uitkomsten in Jira, rapporten | Feature Brief, commentaar VR-<nr> voor een vraag of besluit, bericht bij Klaar voor merge als Jira-commentaar op het epic | elke bewering met verwijzing; geen STATUS.md, geen inbox; geen VR zonder 'Het gaat om', aanbevolen keuze, blokkerend en risicovol; rood = blokkerend én risicovol of onomkeerbaar (CHG-212) |
| question-pack | CAP-68 | ACT-27.2, 27.3, 27.5, 31.4, 33.16, 36.1 | vragen van agents | vragen in de sessie (hoogstens 6 per pakket, dialogen van hoogstens 4) en VR per vraag op het epic via AGT-32 | eerst de route; 'Het gaat om'; standaardantwoord alleen technisch en omkeerbaar; budget 6; rood = blokkerend én risicovol of onomkeerbaar (CHG-212) |
| decision-log | CAP-68 | ACT-27.6 | antwoord of aanname; bij een vraag VR-<nr> op <epic> | BES op het epic en regel in `.devloop/besluiten.md`; `Antwoord op:` alleen bij besloten, aanname (open) of vervallen; `open (wacht)` alleen zonder VR (ASM-236) | niets twee keer gevraagd; vóór een vraag ook de open VR nagelopen (CHG-212) |
| simplicity-review | CAP-62 | ACT-21.2 | plan, eisen, budget | SCHRAPPEN/VEREENVOUDIGEN/RECHTVAARDIGEN/OK | alleen plan-modus |
| testplan-economy | CAP-83 | ACT-32.2 | taakbrief, bestaande tests | testplantabel | elk criterium een rij; rijen vóór het lezen van de code, acties daarna; SKIP alleen met verwijzing naar een bestaande groene test (C6) |
| jira-taakstroom | CAP-87 | ACT-27.3, 30.1-30.4, 30.6, 31.7, 32.1, 32.3, 32.7, 32.9, 33.7, 33.9, 33.13, 33.15, 33.17, 33.19, 34.4, 34.8, 34.9, 36.7 | Jira-project, stand | taken, statussen, labels, commentaar, hersteltaken, VR en label wacht-op-carlo | zoekvolgorde wens 5; epic van de werkmap uit de branch (C8); ASM-224; Reviewuitkomst met zeven waarden; teller per taak-PR, bij de feature-PR per bron; Jira onbereikbaar → GOV-37; VR-nummer hoogste + 1, vlak vóór plaatsen; bij hervatten `labels = wacht-op-carlo`, daarna alle commentaren (CHG-212) |
| review-triage | CAP-89 | ACT-33.5, 33.6 | P2/P3, taakbrief, diff | echt, onterecht, bewust; hersteltaak | geen afwijzing zonder geval; ontwerpkwestie naar Atlas |
| ponytail (extern) | CAP-82 | ACT-31.5 | taak | kleinste volledige wijziging | niveau full; niet snijden in validatie, security, a11y |

Werkmiddelen nieuw: taak-merge (ACT-33.10; push met refspec naar dezelfde branchnaam, race twee keer → GOV-37 (c)), review-poll (ACT-33.2; 👀 binnen 5 min na het eerste verzoek, wachten tot 180 min, uitkomst eerst, ook gh_fout; CHG-209, CHG-211). Uitbreiden: gate-runner (ACT-31.6, 32.8; --allowlist alleen onder ~/.config/devloop/ met de naam van het project; basis per aanroep; CHG-213). Vervallen: memory-check, ui-gates (CHG-213). Niet in de loop: ponytail-review, -audit, -debt, -gain, -task-to-pr (op verzoek, C29); Matt Pocock tdd, diagnosing-bugs, code-review, implement, implement-spec, to-tickets, triage, wayfinder, prototype, en sinds CHG-211 pr (ASM-231).
