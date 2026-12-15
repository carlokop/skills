# Feitencontrole agents tegen model 0.9 (doorvoerlijst stap 5)

| | |
| --- | --- |
| Datum | 2026-12-14 |
| Door | Neo, Trace en task-planner, elk over zijn eigen rol. Alleen gelezen, niets gewijzigd. Verzameld door de hoofdsessie (AGT-08). |
| Getoetst tegen | `register.yaml` 0.9, `processen/PRC-31..36`, `voorstel-chg-208.md` §8.1 en §8.2 |
| Doel | Bij de doorvoer (stap 7-10) weten wat er in de definities moet veranderen. |

Legenda: **klopt niet** = de definitie botst met het model · **ontbreekt** = staat in het model, nog niet in de definitie (dat wordt bij de doorvoer toegevoegd).

## Neo, neo-licht, neo-diep (`agents/neo/agents/*.md`)

**Klopt:**
- AGT-ID's en modellen (register r.101-103).
- TDD (neo.md r.7-8, r.22; neo-diep r.20). Neo-licht doet alleen mechanisch werk.
- Kleine commits.
- Stoppen bij schema, contract of een nieuwe afhankelijkheid (X9, GOV-38).
- Reviewt zijn eigen werk niet.
- Leest en schrijft geen geheimen.

**Klopt niet:**
- **Pushen:** alleen pushen naar main is verboden, en dat "tenzij de gebruiker het in deze chat vraagt" (neo.md r.50, neo-diep r.36). Volgens het model pusht Neo nooit; dat doet AGT-32 (ACT-31.5, ROL-27). Dat wordt een strak verbod.
- **Mergen:** het verbod geldt zonder uitzondering (neo.md r.50, neo-licht r.40). Het botst met ACT-33.12: Neo lost mergeconflicten op in de taakbranch. Er komt een uitzondering: alleen lokaal, in de taakbranch.
- **Tools:** er is geen `tools` en geen `disallowedTools`, dus Neo erft de Jira-tools. Nodig: `disallowedTools: mcp__*` (PRP-245, FND-262).
- **Branch:** de definitie zegt "featurebranch" (r.29, r.28, r.24); het model zegt "taakbranch".

**Ontbreekt:**
- Werken in de hoofdworktree op de uitgecheckte taakbranch. Niet-gecommitte wijzigingen van Carlo blokkeren (ASM-230).
- Jira-commentaar in het eindbericht, met vaste kop: branch, commit, samenvatting (ACT-31.7).
- Ponytail op niveau full (C28, PRP-238). `code-simplification` moet dan niet in de brief staan (ASM-231).
- Impeccable verplicht bij frontend, frontend eerst met mockdata (PRC-36, C30), incremental-implementation.
- Mergeconflict oplossen (ACT-33.12).
- Hersteltaken ("Herstel n", branch van de oorspronkelijke taak, ASM-223). Een ontwerpkwestie betekent stoppen.
- Neo-diep als laatste stap voor GOV-37.
- Koppeling met skill-router.

## Trace (`agents/trace/agents/trace.md`; Trace heeft geen eigen skills)

**Klopt:**
- Schrijft alleen testcode.
- Commit.
- Mergt niet.
- Levert bewijs per acceptatiecriterium (verification-before-completion).
- Featuretest deels (§2 "Aanvullen na de laatste taak").
- Design review deels.

**Klopt niet:**
- **Testplan vóór de code:** trace.md r.3, r.23, r.31-37 en testplan-economy r.3, r.14 gaan nog uit van een testplan vóór de code. Het model zegt: testen na de bouw (C26).
- **Branch:** trace.md r.22 en r.43 noemen de featurebranch. Het model zegt: per taak de taakbranch (ACT-32.2), de featurebranch alleen bij de featuretest (ACT-34.3).
- **Rapport:** trace.md r.22 en r.46 laten Trace een rapportbestand schrijven. Het model wil het Jira-commentaar in het eindbericht en lokale rapporten buiten git (ACT-32.5). verification-before-completion r.22 noemt `test-report.md`.
- **Tools:** er is geen `disallowedTools`, dus Trace erft de Jira-tools (FND-262).

**Ontbreekt:**
- "Niet pushen" (AGT-32 pusht).
- Werken in de hoofdworktree.
- design-drift draaien (ACT-32.4, ACT-34.3). Die skill is geschreven voor sentinel-review. Testmappen uitsluiten en de manifesten zitten er niet in. Werkt een skill uit een andere plugin? Niet getest (FND-271).
- Alleen "conform" vaststellen, afwijkingen naar Atlas. conformity-check zegt nu "alleen Atlas" en heeft geen Trace-modus. Een pakket dat Trace zelf toevoegt, gaat naar Atlas (FND-267).
- Featuretest: design-drift op de featurebranch en commentaar op het epic.
- Design review: Impeccable (critique, audit) en accessibility-review.
- Skills: testplan-economy, verification-before-completion, stack-*, design-drift, conformity-check, impeccable.

## task-planner (`agents/devloop/agents/task-planner.md`, skills task-brief en risk-triggers)

**Klopt:**
- De brief is het eindbericht.
- De variantkeuze.
- risk-triggers.
- Splitst geen taken (FND-258).
- Impeccable bij frontend.
- Beslist niet over ontwerp of eisen.
- GOV-46 boven de modelgrens.
- Geen testplan vóór de code.
- ACT-36.8 hoort bij AGT-08.

**Klopt niet:**
- **Input uit bestanden:** de definitie gaat uit van `docs/backlog/` en een taakbestand (task-planner.md r.15, 24, 25, 32, 38; task-brief r.5, 9, 12, met todo/, in-progress/, done/ en "Draft"). Het model: de Jira-taak via AGT-32, met subtaken als checklist, eerder commentaar en een plan-uittreksel (ASM-227).
- **git mv:** task-brief stap 9 (`git mv`) en het veld `taakbestand` vervallen (A13 vervalt).
- **Bewaking:** de modus bewaking (ACT-26.3, task-planner.md r.46-47) verwijst naar activiteiten die in CHG-208 zijn vervallen (ACT-22.1, ACT-26.3).

**Ontbreekt:**
- P2/P3 beoordelen met de nieuwe skill `review-triage` (ACT-33.5).
- Hersteltaak beschrijven (ACT-33.6). AGT-32 zet hem in Jira.
- Een hersteltaak krijgt weer een brief (PRC-31).

**Open bij de doorvoer:** het veld `taakbestand` wordt de Jira-sleutel of vervalt.

## Gemeenschappelijk bij de doorvoer
- `disallowedTools: mcp__*` bij Neo (3 varianten) en Trace.
- Bij elke rol "werken in de hoofdworktree" en "niet pushen".
- Eindbericht met een vaste commentaarkop voor Jira, die AGT-32 overneemt.
- Testplan vóór de code verwijderen uit trace.md en testplan-economy.
