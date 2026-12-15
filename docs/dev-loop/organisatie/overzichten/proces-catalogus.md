# Procescatalogus dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`processen`, `activiteiten`, `raci`, `open_vragen`), versie 0.13, Goedgekeurd (2026-12-15, Carlo; CHG-208, B-200; CHG-209, B-201; CHG-210, B-202; CHG-211, B-203; CHG-212, B-204; CHG-213, B-205). Procesmodellen: `docs/dev-loop/03-proces/` (pakket 1, zonder versienummer, FND-228) en [../processen/](../processen/) (PRC-35 versie 1.1; PRC-30, 31, 33, 36 versie 1.2; PRC-32, 34 versie 1.3).
**Legenda:** PRC proces · ROL rol · GOV goedkeuringsmoment van Carlo · FND bevinding · PRP voorstel · OPEN open vraag · ASM aanname · m01..m09 procesmodel.

## Geldend

| ID | Naam | Model | Doel | Aanleiding en start | Eigenaar | Rollen | Input | Output | Afhankelijkheden | Risico's | Open |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PRC-21 | bedrijfsproces idee tot release | m01 (gewijzigd, .bpmn niet bijgewerkt) | van wens tot gemergde en uitgerolde feature | wens of project; GOV-32; signaal ACT-30.8 | ROL-01 | ROL-01, 02; Loop 1 (ROL-03, 04) | wens | release (in de pilot door ROL-01) | model 1.0, PRC-25, 29, 30..36 | — | — |
| PRC-25 | orkestratie en hervatten | m05 (gewijzigd) | hervatten, pauzeren, stoppen | hervatten; pauze; noodstop | ROL-01 (beheer ROL-02) | ROL-01, ROL-02 | Jira-stand | hervatpunt | PRC-30 | één agent (FND-200) | — |
| PRC-27 | vragenstroom | m07 (gewijzigd door CHG-212: ACT-27.3; .bpmn niet bijgewerkt) | vragen gebundeld, asynchroon, niets twee keer | vraag bij een agent; sessie van Carlo | ROL-01 (beheer ROL-02) | vragende agent, ROL-01, 02, 03, 04, 09, 20 | vraag | antwoord of aanname | alle processen | — | — |
| PRC-29 | release-handoff | m09 | uitrol naar eigen server met go | feature gemerged | ROL-01 | ROL-01 (ook ROL-26) | merge | release, teruggedraaid of no-go | productie-geheim | in de pilot buiten de loop (24a) | — |
| PRC-30 | taken oppakken in Jira | processen/PRC-30 | één feature per werkmap, volgorde van wens 5 | koude start (GOV-32) of vorige feature Klaar voor merge of Done | ROL-01 (beheer ROL-02) | ROL-01, 02, 04, 30 | Jira | feature In Progress, featurebranch, route | PRC-31..35; Loop 1 | Jira in een subagent (FND-261) | OPEN-227 |
| PRC-31 | bouw per taak | processen/PRC-31 | taak gebouwd en op Tests | taken In Progress | ROL-01 (beheer ROL-02) | ROL-01, 02, 20, 27, 30 | Jira-taak, plan-uittreksel | commits, Tests | PRC-32, 36, 27 | eigen wijzigingen van Carlo (ASM-230) | — |
| PRC-32 | test en toets aan het plan | processen/PRC-32 | getest, getoetst, ter review | ACT-31.8 of ACT-33.13 | ROL-01 (beheer ROL-02) | ROL-01, 04, 28, 30 | taken in Tests | In Review, taak-PR | PRC-33 | skill over plugins (FND-271) | — |
| PRC-33 | review afhandelen | processen/PRC-33 (1.2) | PR beoordeeld en hersteld, max. 2 rondes, één verzoek tegelijk | PR klaar voor review (ACT-32.6, 33.14, 34.6) | ROL-01 (beheer ROL-02) | ROL-01, 02, 03, 04, 20, 22, 27, 29, 30 | PR, type, head | reviewuitkomst, review-geslaagd, merge in featurebranch, hersteltaak of escalatie | PRC-27, 31, 32, 34, 35 | Sentinel-versie en rechten (FND-275, 277) | OPEN-230 |
| PRC-34 | feature-integratie tot Klaar voor merge | processen/PRC-34 | feature-PR met securityreview en groene CI bij Carlo | alle taken review-geslaagd | ROL-01 (beheer ROL-02) | ROL-01, 04, 22, 23, 27, 28, 30 | featurebranch | Klaar voor merge, na merge Done | PRC-33, 29, 30 | eigen PR goedkeuren (FND-264) | — |
| PRC-35 | parallelle features | processen/PRC-35 | tweede feature zonder dat ze elkaar raken | verzoek van Carlo, na proef | ROL-01 (beheer ROL-02) | ROL-01, 02, 04, 30 | onafhankelijk epic | feature in `.worktrees/` | PRC-30..34 | geen padcontrole; FND-265, 272; start niet vóór OPEN-231 | OPEN-229, OPEN-231 |
| PRC-36 | UI-route frontend eerst | processen/PRC-36 | geen backend vóór goedgekeurde frontend | frontendtaak in PRC-31, of backendtaak na akkoord frontend die het scherm raakt (PRC-31 X11) | ROL-01 (beheer ROL-02) | ROL-01, 02, 25, 27, 30 | taakbrief, ontwerp, design system | frontend goedgekeurd, backend vrij | PRC-31, 32, 33 | eigen ontwerp zonder toets (FND-230); browserkoppeling nog niet geïnstalleerd (stap 11c) | — |

## Vervangen (CHG-208)

| ID | Naam | Model | Vervangen door |
|---|---|---|---|
| PRC-22 | samenwerking één taak | m02 | PRC-31, 32, 33 |
| PRC-23 | feature-levenscyclus | m03 | PRC-34 (featurebranch: PRC-30) |
| PRC-24 | herstelronde | m04 | hersteltaken in PRC-32..34; storingen in ACT-31.10 |
| PRC-26 | backlog-bewaking | m06 | signaal ACT-30.8 |
| PRC-28 | UI-route | m08 | PRC-36 |

**Activiteiten per geldend proces:** PRC-21: 8 · PRC-25: 4 geldend (25.1, 25.2, 25.7, 25.8) · PRC-27: 7 · PRC-29: 8 · PRC-30: 9 · PRC-31: 10 · PRC-32: 9 · PRC-33: 18 · PRC-34: 11 · PRC-35: 8 · PRC-36: 7 · totaal 99 (ACT-31.11 nieuw, CHG-211). Vervallen: 46 (PRC-22: 14, 23: 9, 24: 7, 25: 4, 26: 6, 28: 6).
