# Capabilities en skills dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`capabilities`, `skills`, `werkmiddelen`, `raci`), versie 0.26 (CHG-228, B-225: statussen van skills en werkmiddelen bijgewerkt), daarvoor versie 0.25 (CHG-227, B-222: geen capability of skillstatus gewijzigd; werkmiddelen afzwak-feiten en slice-meting nieuw), daarvoor versie 0.24 (CHG-226, B-221, en CHG-225, B-219: geen capability of skillstatus gewijzigd; de wijzigingen per skill en aan slice-build staan in de velden chg225 en chg226 van het register), daarvoor versie 0.22 (doorvoer CHG-224: skillstatussen bij CAP-60, 62, 69, 77, 87 en in de skilltabel bijgewerkt), daarvoor versie 0.21, Goedgekeurd (2026-12-22, Carlo; CHG-224, B-218: geen capability gewijzigd; skill-router blijft; skillstatussen gelijk tot de doorvoer); daarvoor 0.20 (2026-12-22, Carlo; CHG-223, B-217: skills Engels, verdict-normalization verwijderd); daarvoor 0.19 (2026-12-22, Carlo; CHG-221, B-215; CHG-222, B-216); daarvoor 0.17, Goedgekeurd (2026-12-21, Carlo; CHG-220b, B-212, B-213); daarvoor Goedgekeurd (2026-12-21, Carlo; CHG-220, B-211; CHG-219, B-210; eerder CHG-208..213). CHG-219: slice-build (PRC-39); taakstroom en hersteltaken vervallen; AC-verificatie op Sonnet medium. CHG-220: Jira licht terug voor planning per slice (CAP-87, jira-taakstroom ombouwen); code- en daarna securityreview; Sentinel 5 tegelijk; geen npm-lock (vraag 37 nee). Status volgens bpmn-conventies.
**Legenda:** CAP capability · AGT agent · ACT activiteit · FND bevinding · PRP voorstel · OPEN open vraag · ASM aanname. Status: bestaat · uitbreiden · koppelen · nieuw · onbekend. Externe skills staan op onbekend tot Carlo werking en koppeling bevestigt (ASM-206, OPEN-206). Werkmiddelen zijn scripts, geen skills (ASM-203).

## Per capability (geldend)

| CAP | Naam | Skills (status) | Werkmiddelen |
|---|---|---|---|
| CAP-82 | implementeren via TDD | test-driven-development (bestaat), ponytail (bestaat, extern), skill-router (koppelen), incremental-implementation, debugging-and-error-recovery, frontend-ui-engineering (onbekend), stack-nextjs (bestaat), stack-dotnet (bestaat) | slice-build (ACT-39.8, 39.12) |
| CAP-83 | testplan uit acceptatiecriteria (rode tests vóór de bouw) | testplan-economy (bestaat), testplan-en-rapport (onbekend, niet gekoppeld) | slice-build (ACT-39.7) |
| CAP-84 | criteria toetsen met bewijs | verification-before-completion (bestaat), browser-testing-with-devtools, performance-optimization (onbekend) | slice-build (ACT-39.11) |
| CAP-85 | codereview | definitie AGT-34 in `sentinel/config/` (ADR-007); lokaal buiten de loop: sentinel-review, code-review-and-quality (bestaat) | — |
| CAP-86 | securityreview | definitie AGT-34 in `sentinel/config/` (ADR-007); lokaal buiten de loop: sentinel-review, security-and-hardening, secrets-detectie, dependency-audit, rls-isolation-reviewer (bestaat) | — |
| CAP-60 | orkestratie en toestand | dev-loop-orchestration (bestaat), regie (bestaat) | slice-build, limiet-poort |
| CAP-62 | eenvoudstoets (spec en implementatieplan, CHG-222) | ontwerp-controle (bestaat: rij eenvoudscheck, AGT-10), code-simplification (onbekend); simplicity-review verwijderd (CHG-222) | — |
| CAP-63 | conformiteitstoets aan plan en ontwerp | conformity-check (bestaat), architect-clarification (bestaat), architect-implementation-plan (bestaat), design-drift (koppelen) | — |
| CAP-64 | deterministische poorten | ci-cd-and-automation (onbekend) | gate-runner (uitbreiden; lock rond zware gates, vraag 30) |
| CAP-65 | git- en PR-beheer | pr-lifecycle (bestaat), git-workflow-and-versioning (onbekend) | slice-build (ACT-39.13, 39.22) |
| CAP-66 | status en meldingen aan Carlo | status-report (bestaat) | — |
| CAP-68 | vragen bundelen en vastleggen | question-pack (bestaat), decision-log (bestaat), vragen-en-akkoordrondes (bestaat), domain-modeling (onbekend) | — |
| CAP-69 | risicobeoordeling | risk-triggers (bestaat: CHG-221 r.22 en r.28, CHG-222 r.3, r.25, r.31 doorgevoerd in 4efd0e0) | — |
| CAP-70 | UI-ontwerp binnen design system | impeccable (bestaat), frontend-ui-engineering (onbekend), paginalijst-en-paginabrieven (bestaat) | — |
| CAP-71 | designreview en UI-poorten | impeccable (bestaat), browser-testing-with-devtools (onbekend; OPEN-249), accessibility-review (onbekend); later design-review (nieuw) | — |
| CAP-72 | releasevoorbereiding | later release-readiness (nieuw), shipping-and-launch (onbekend) | — |
| CAP-73 | uitrol en rollback | ci-cd-and-automation (onbekend) | deploy-pipeline (later) |
| CAP-74 | resourcebewaking per machine (geheugenregel vóór elke run, ASM-279; geen npm-lock, vraag 37 nee; meten in OPEN-240) | dev-loop-orchestration (bestaat) | gate-runner (lock rond zware gates), limiet-poort |
| CAP-75 | beslissen en goedkeuren (mens) | n.v.t. (Carlo) | — |
| CAP-76 | escalatie samenvatten | dev-loop-orchestration (bestaat) | — |
| CAP-77 | analyse en planning (Loop 1) | regie (bestaat), backlog-regie (bestaat; Jira-deel licht), slice-spec (bestaat, Atlas: kolommen Aanpak en Reden, CHG-221), architect-implementation-plan (bestaat: aanpak per werkpakket, §5 en §6 per item, CHG-221), architect-vertical-slices en ontwerp-controle (bestaat: epic per slice) en de skills van model 1.0 | — |
| CAP-78 | werkruimtebeheer | dev-loop-orchestration (bestaat) | worktree-lifecycle (in gebruik) |
| CAP-79 | interactief bevragen | grilling (onbekend) | — |
| CAP-80 | plandekking en afhankelijkheid beoordelen | architect-implementation-plan (bestaat) | — |
| CAP-81 | vraag zelf beantwoorden of doorverwijzen | requirements-clarification (uitbreiden), architect-clarification (bestaat) | — |
| CAP-88 | cloudreview aanvragen en uitlezen (code, dan security; Sentinel 5 tegelijk; too_big zonder vaste grens, B-212) | geen skill in de run (prompt in slice-build.js) | review-poll (in gebruik: PRP-257, PRP-260; wachten vanaf de startmarker, rijgrens 180 min); route per soort fout (PRP-259; B-213) |
| CAP-87 | Jira-planning per slice (terug in lichte vorm, CHG-220) | jira-taakstroom (bestaat: slice-niveau en Create), status-report (bestaat) | — |
| CAP-91 | afzwakcontrole (nieuw) | constraint-driven-development (koppelen) | slice-build (ACT-39.10) |

**Vervallen (CHG-219):** CAP-61 taakbrief en DoR (task-brief vervallen in Loop 2, task-allocation vervallen); CAP-87 (in CHG-220 licht terug, zie boven); CAP-89 reviewbevindingen beoordelen (review-triage vervallen); CAP-90 taken in de feature integreren (taak-merge vervallen). Eerder vervallen: CAP-67 (CHG-208). verdict-normalization verwijderd (CHG-223).

## Nieuwe of gewijzigde skills: wat ze moeten kunnen (CHG-219)

| Skill (werknaam) | Status | Capability | Activiteiten | Input | Output | Validatie |
|---|---|---|---|---|---|---|
| dev-loop-orchestration | bestaat | CAP-60, 74, 76, 78 | ACT-21.5, 25.1, 25.2, 25.7, 25.8, 39.1, 39.3, 39.4, 39.19, 39.21, 39.24 (en de start van AGT-32 voor ACT-39.23) | verzoek van de toegewezen mens, Jira-stand, GitHub, runs, limiet-poort, geheugen | gestarte, vervolgde of hervatte slice-runs; opgeruimde werkmap | PRC-39 1.3 gevolgd; XS1 met Jira-toewijzing; XS3 vóór elke (vervolg)run, per machine, geen aparte reviewgrens; XS4 over alle developers; volgorde van inzet (ASM-278); hervatten alleen na een onderbreking; hoofdworktree op main |
| status-report | bestaat | CAP-66 | ACT-27.3, 39.17, 39.23 | uitkomst van de run | melding in de sessie; in Jira per statuswissel één korte regel met link (via AGT-32) | geen statuskolom in het sliceplan; geen logs in Jira; één scherm |
| decision-log | bestaat | CAP-68 | ACT-27.6 | antwoord of aanname | regel in `.devloop/besluiten.md` | geen Jira; niets twee keer gevraagd |
| pr-lifecycle | bestaat | CAP-65 | ACT-39.13 | branch | slice-PR naar main met AC-tabel, aannames, open vragen | geen reviewuitkomsten in de PR-tekst; `gh api -X PATCH`; geen rebase, nooit force |
| testplan-economy | bestaat | CAP-83 | ACT-39.7 | spec, contract | per AC een falende test vóór de bouw | rood om de juiste reden; geen productiecode lezen |
| conformity-check | bestaat | CAP-63 | ACT-39.11, 39.18 | spec, ontwerp, branch, ontwerpvragen | ontwerptrouw per AC; "code terug" of wijzigingsverzoek | elke uitkomst met verwijzing naar het ontwerp |
| regie, backlog-regie | bestaat (CHG-224, 8e3002c) | CAP-77 | ACT-21.1 | wens | slice-spec en spec-PR van de planbranch | model 1.0 CHG-087 |
| slice-spec | bestaat (Atlas; CHG-221, CHG-224) | CAP-77 | ACT-21.1 | criteria, testplan, werkpakketten met aanpak en reden, contract, schatting | spec met vaste velden, ook de kolommen Aanpak en Reden | het script leest alle velden; hoogstens 10 werkpakketten; aanpak gelijk aan het plan |
| jira-taakstroom | bestaat (CHG-220; Create in CHG-224) | CAP-87 | ACT-39.23, 39.24, 25.1 | Jira-stand, moment, uitkomst, mergestatus | status, toewijzing, één korte regel; Done na merge | alleen het verschil schrijven; toewijzingsregel; geen hersteltaken, VR/BES, status Tests |
| architect-vertical-slices, ontwerp-controle | bestaat (CHG-220; CHG-224) | CAP-77 | ACT-21.1 | sliceplan | epic per slice; geen richtlijn van circa 4000 regels meer, hoogstens een melding (B-212) | elke slice precies één epic; deel-epics met koppeling |
| constraint-driven-development | koppelen | CAP-91 | ACT-39.10 | diff `red_sha..HEAD` | schoon of lijst | leest de diff, niet de bewering van de bouwer |

**CHG-221 en CHG-222 (register 0.18 en 0.19):** risk-triggers (uitbreiden); ontwerp-controle (uitbreiden: aanpak en WP-ID's in de rij implementatieplan, kolom Aanpak in de rij slice-spec, rij eenvoudscheck met uitzondering op r.8 en r.55); impeccable, stack-nextjs, stack-dotnet, verification-before-completion ook bij AGT-21; verwijderd: task-allocation, task-brief, review-triage, simplicity-review (bestanden in doorvoerstap 4 en 6 van deel CHG-222).

**Werkmiddelen:** slice-build (in gebruik: CHG-227; CHG-221 aanpak en `vanaf_wp` controleren, Neo-diep bij `oordeel` en in fixrondes, vangnet, meting, PRP-262..264; PRP-250..253, Sonnet medium voor ACT-39.11), limiet-poort (bestaat, CHG-214), gate-runner (in gebruik; lock rond zware gates over runs nog niet gebouwd), review-poll (in gebruik: start-marker en grens op wachten, PRP-257), worktree-lifecycle (in gebruik; test met `slice/` niet toegevoegd), afzwak-feiten en slice-meting (in gebruik, CHG-227); slice-build ook: code- en daarna securityreview (CHG-220); geen regelgrens en geen cap op delen, criteriacontrole in groepen met hoogstens 3 Trace-agents per machine (B-212, B-213, PRP-261); CI vóór de reviews en CI-fixronde (PRP-258), route per soort fout (PRP-259), reviews na elkaar met de volgorde in de workflow (B-213). Vervallen: taak-merge, pause-and-stop, itemplan (Loop 2), memory-check (blijft vervallen). Afgewezen: npm-lock (PRP-254, vraag 37 nee).
