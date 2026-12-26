# Activiteit-skillmatrix dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`activiteiten`, `raci`), versie 0.26 (CHG-228, B-225: statussen van skills en werkmiddelen bijgewerkt), daarvoor versie 0.25 (CHG-227, B-222: geen koppeling gewijzigd; gewijzigde stappen in PRC-39 1.5), daarvoor versie 0.24 (CHG-226, B-221, en CHG-225, B-219: geen activiteit of skillstatus gewijzigd; ACT-21.1 bijgewerkt), daarvoor versie 0.22 (doorvoer CHG-224: skillstatussen van ACT-21.1, 21.2, 27.5, 39.17, 39.23, 39.24 bijgewerkt), daarvoor versie 0.21, Goedgekeurd (2026-12-22, Carlo; CHG-224, B-218: geen rij gewijzigd; skillstatussen gelijk tot de doorvoer); daarvoor 0.20 (2026-12-22, Carlo; CHG-223, B-217: geen activiteit gewijzigd); daarvoor 0.19 (2026-12-22, Carlo; CHG-222, B-216; CHG-221, B-215); daarvoor 0.17 (2026-12-21, Carlo; CHG-220b, B-212, B-213; CHG-220, B-211; CHG-219, B-210; eerder CHG-208..213). Alleen de geldende activiteiten; de activiteiten van PRC-30..36 zijn vervallen (CHG-219) en staan met status in het register; de oudere vervallen rijen (PRC-22..28, ACT-25.3..25.6) ook. Elke activiteit is nagelopen op: geen geschikte uitvoerder, agent zonder afgebakende verantwoordelijkheid, ontbrekende skill, skill bij meerdere agents, overlap, één agent, onvoldoende verificatie, conflicterende verantwoordelijkheid.
**Legenda:** ACT activiteit · CAP capability · AGT agent · ROL rol · FND bevinding. **Bijgewerkt naar register 0.15 (CHG-220, B-211):** ACT-39.23 en 39.24 nieuw; ACT-27.1 door AGT-08; ACT-39.14 code dan security; ACT-39.20 een mens; geen npm-lock (vraag 37 nee). **Register 0.17 (CHG-220b, B-212, B-213):** ACT-39.11 in groepen, hoogstens 3 Trace-agents per machine; too_big zonder vaste grens; CI vóór de reviews; route per soort fout van Sentinel; de workflow bewaakt code → security. **Register 0.18 (CHG-221, B-215):** ACT-39.8 door Neo bij `standaard` en Neo-diep bij `oordeel`, vangnet; ACT-39.12 en het conflict in ACT-39.22 door Neo-diep. **Register 0.19 (CHG-222, B-216):** ACT-21.2 door AGT-10 met ontwerp-controle; risk-triggers uitbreiden.

| ACT | Naam | R | CAP | Skills | Werkmiddel | Hiaten |
|---|---|---|---|---|---|---|
| ACT-21.1 | Loop 1 (slice-spec) | AGT-08 | CAP-77 | regie, backlog-regie (bestaat), slice-spec (bestaat, AGT-03) | — | Loop 1 in model 1.0: CHG-087; OPEN-267..270 beantwoord (CHG-225); epic per slice vóór Create en niet koppelbare rol (CHG-226); model 1.0 CHG-088 volgt |
| ACT-21.2 | plan op eenvoud toetsen (eenvoudscheck in de spec-controle) | AGT-10 | CAP-62 | ontwerp-controle (bestaat: rij eenvoudscheck) | — | — |
| ACT-21.3 | spec-PR mergen | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.4 | slice-run aanvragen | de toegewezen mens: ROL-01 of ROL-32 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.5 | slices bouwen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | slice-build | — |
| ACT-21.6 | besluit nemen (vraag in de sessie) | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.7 | slice-PR beoordelen en mergen | een mens: ROL-01 of ROL-32, nooit een agent | CAP-75 | n.v.t. (mens) | — | — |
| ACT-21.8 | releasen | ROL-01 | CAP-72, 73 | n.v.t. in de pilot; later release-readiness (nieuw) | — | — |
| ACT-25.1 | stand lezen, open vragen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | — |
| ACT-25.2 | hervatpunt bepalen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | slice-build (run-id) | OPEN-247 |
| ACT-25.7 | stand bewaren (pauze) | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — (pause-and-stop vervallen) | OPEN-247 |
| ACT-25.8 | alles stoppen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | — | OPEN-247 |
| ACT-27.1 | zelf beantwoorden | AGT-08 (B-211 vraag 53) | CAP-81 | requirements-clarification (uitbreiden), architect-clarification (bestaat) bij doorverwijzen | — | FND-233 |
| ACT-27.2 | vragenpakket maken | AGT-08 | CAP-68 | question-pack (bestaat) | — | — |
| ACT-27.3 | vragenpakket aan Carlo stellen | AGT-08 | CAP-66, 68 | question-pack (bestaat), status-report (bestaat) | — | — |
| ACT-27.4 | vragenpakket beantwoorden | ROL-01 | CAP-75 | n.v.t. (mens) | — | — |
| ACT-27.5 | doorgaan op standaardantwoord | AGT-08 | CAP-68, 69 | question-pack (bestaat), risk-triggers (bestaat) | — | — |
| ACT-27.6 | besluit vastleggen | AGT-08 | CAP-68 | decision-log (bestaat), domain-modeling (onbekend) | — | — |
| ACT-27.7 | interactief grillen | AGT-08 | CAP-79 | grilling (onbekend) | — | — (geen GOV) |
| ACT-29.1 | release voorbereiden | ROL-01 | CAP-72 | n.v.t. in de pilot; later release-readiness (nieuw), shipping-and-launch (onbekend) | — | — |
| ACT-29.2 | naar staging | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.3 | smoke-test | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.4 | staging terugdraaien | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.5 | go of no-go | ROL-01 | CAP-75 | n.v.t. (mens) | — | FND-216 |
| ACT-29.6 | naar productie | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.7 | monitoren | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-29.8 | rollback | ROL-01 | CAP-73 | n.v.t. | later deploy-pipeline | — |
| ACT-39.1 | slice-run voorbereiden | AGT-08 | CAP-60, 74 | dev-loop-orchestration (bestaat) | limiet-poort | FND-284 (geheugenregel), FND-299 (geen npm-lock, meten in OPEN-240) |
| ACT-39.2 | onafhankelijkheid van slices beoordelen | AGT-03 | CAP-63 | architect-implementation-plan (bestaat) | — | FND-298 (atlas.md) |
| ACT-39.3 | slice-werkmap maken | AGT-08 | CAP-78 | dev-loop-orchestration (bestaat) | worktree-lifecycle | FND-283 |
| ACT-39.4 | slice-build starten, vervolgen of hervatten | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | slice-build, limiet-poort | FND-287 (vervolgmodus), OPEN-247 |
| ACT-39.5 | preflight uitvoeren | AGT-35 | CAP-60, 78 | geen (prompt) | slice-build | FND-282, FND-286 |
| ACT-39.6 | gate-proef draaien | AGT-35 | CAP-64 | geen | gate-runner | — |
| ACT-39.7 | rode tests per AC schrijven | AGT-31 | CAP-83, 84 | testplan-economy (bestaat), verification-before-completion (bestaat), test-driven-development (bestaat), stack-nextjs (bestaat), stack-dotnet (bestaat) | slice-build | FND-295; npm-processen buiten de gate-lock (FND-299) |
| ACT-39.8 | werkpakket bouwen | AGT-30 bij `standaard`, AGT-21 bij `oordeel`; vangnet één keer AGT-21 | CAP-82 | test-driven-development, ponytail (bestaat), impeccable (bestaat), stack-nextjs (bestaat), stack-dotnet (bestaat); dezelfde voor AGT-21 | slice-build (PRP-262, 263) | npm-processen buiten de gate-lock (FND-299); FND-314; ASM-292, 293 |
| ACT-39.9 | gates draaien | AGT-35 | CAP-64 | geen | gate-runner (lock rond zware gates) | — |
| ACT-39.10 | afzwakking controleren | AGT-35 | CAP-91 | constraint-driven-development (koppelen) | slice-build | — |
| ACT-39.11 | AC's verifiëren in groepen (Sonnet medium, hoogstens 3 tegelijk) | AGT-31 per groep | CAP-84, 63 | verification-before-completion (bestaat), conformity-check (bestaat) | slice-build (PRP-261) | FND-291, FND-294, OPEN-245, ASM-288 |
| ACT-39.12 | bevindingen herstellen | AGT-21 | CAP-82 | test-driven-development (bestaat) | slice-build | — |
| ACT-39.13 | slice-PR maken of bijwerken | AGT-35 | CAP-65 | pr-lifecycle (bestaat; niet geladen in de run) | slice-build | OPEN-246 |
| ACT-39.14 | codereview, daarna securityreview (volgorde in de workflow; wachten per review vanaf de startmarker) | AGT-35 | CAP-88 | geen | review-poll (PRP-257, PRP-260), slice-build (PRP-259) | FND-285, 293, 307, 310, 311, 312; OPEN-242, 243 |
| ACT-39.15 | code- en securityreview uitvoeren | AGT-34 | CAP-85, 86 | definitie `sentinel/config/` | — | OPEN-243 |
| ACT-39.16 | CI afwachten (vóór de reviews, herhaling, herstart) | AGT-35 | CAP-64 | geen | slice-build (PRP-258) | FND-308, 309; OPEN-256 |
| ACT-39.17 | uitkomst verwerken en melden | AGT-08 | CAP-66, 68, 69 | status-report (bestaat), question-pack (bestaat), decision-log (bestaat), risk-triggers (bestaat) | — | — |
| ACT-39.18 | ontwerpafwijkingen beoordelen | AGT-03 | CAP-63 | conformity-check (bestaat), architect-clarification (bestaat) | — | FND-298 |
| ACT-39.19 | vervolgopdracht vastleggen | AGT-08 | CAP-60 | dev-loop-orchestration (bestaat) | slice-build (vervolgmodus) | FND-287 |
| ACT-39.20 | slice-PR mergen | een mens: ROL-01 of ROL-32, nooit een agent | CAP-75 | n.v.t. (mens) | — | — |
| ACT-39.23 | slice-status in Jira bijwerken | AGT-32 (licht) | CAP-87 | jira-taakstroom (bestaat), status-report (bestaat) | — | OPEN-253, OPEN-255 |
| ACT-39.24 | slice toewijzen of oppakken | ROL-01 of ROL-32; AGT-08 in Carlo's sessie | CAP-87 | dev-loop-orchestration (bestaat), jira-taakstroom (bestaat) | — | toewijzing niet atomair (ASM-287) |
| ACT-39.21 | werkmap en branch opruimen | AGT-08 | CAP-78 | dev-loop-orchestration (bestaat) | worktree-lifecycle | lokale branch apart |
| ACT-39.22 | main in de slice-branch mergen | AGT-35; conflict AGT-21 | CAP-65 | git-workflow-and-versioning (onbekend) bij AGT-21 | slice-build | FND-292 |
