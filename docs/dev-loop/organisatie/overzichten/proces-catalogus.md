# Procescatalogus dev-loop

**Afgeleid uit:** [../register.yaml](../register.yaml) (`processen`, `activiteiten`, `raci`, `open_vragen`), versie 0.26 (CHG-228, B-225: statussen van skills en werkmiddelen bijgewerkt), daarvoor versie 0.25 (CHG-227, B-222: PRC-39 1.5 en PRC-27 1.0), daarvoor versie 0.24 (CHG-226, B-221, en CHG-225, B-219: geen proces gewijzigd; OPEN-267..270 beantwoord; OPEN-271 nieuw, deels beantwoord; Loop 1 in model 1.0 volgt met CHG-088), daarvoor versie 0.22 (doorvoer CHG-224: geen proces gewijzigd; Loop 1 in model 1.0 bijgewerkt met CHG-087; OPEN-267..269 nieuw), daarvoor versie 0.21, Goedgekeurd (2026-12-22, Carlo; CHG-224, B-218: geen proces gewijzigd; model 1.0 (Loop 1) volgt in een eigen CHG daar); daarvoor 0.20 (2026-12-22, Carlo; CHG-223, B-217: geen proces gewijzigd); daarvoor 0.19 (2026-12-22, Carlo; CHG-221, B-215; CHG-222, B-216); daarvoor 0.17, Goedgekeurd (2026-12-21, Carlo; CHG-220b, B-212, B-213); daarvoor Goedgekeurd (2026-12-21, Carlo; CHG-220, B-211; CHG-219, B-210; eerder CHG-208..213, B-200..205). Procesmodellen: `docs/dev-loop/03-proces/` (pakket 1, zonder versienummer, FND-228) en [../processen/](../processen/) (PRC-39 versie 1.4; PRC-27 versie 0.9). Loop 1 (PRC-01..07) staat in model 1.0 (`organisatie/register.yaml`) en als weergave in het eindontwerp (eindontwerp.html 0.19, bijgewerkte weergave van het register; 0.17 Goedgekeurd 2026-12-21, B-214; voorstel-chg-220.md §10.5).
**Legenda:** PRC proces · ROL rol · GOV goedkeuringsmoment van Carlo · FND bevinding · PRP voorstel · OPEN open vraag · ASM aanname · m01..m09 procesmodel.

## Geldend

| ID | Naam | Model | Doel | Aanleiding en start | Eigenaar | Rollen | Input | Output | Afhankelijkheden | Risico's | Open |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PRC-21 | bedrijfsproces idee tot release | m01 (gewijzigd, .bpmn niet bijgewerkt) | van wens tot gemergde en uitgerolde slice | wens of project; GOV-31 en GOV-32 | ROL-01 | ROL-01, 02; Loop 1 (ROL-03, 04) | wens | release (in de pilot door ROL-01) | model 1.0, PRC-25, 27, 29, 39 | — | Loop 1 in model 1.0: apart voorstel |
| PRC-25 | orkestratie en hervatten | m05 (gewijzigd door CHG-219) | hervatten, pauzeren, stoppen | hervatten; pauze; noodstop | ROL-01 (beheer ROL-02) | ROL-01, ROL-02 | GitHub, slice-werkmappen, runs | hervatpunt (run-id) of vervolgrun | PRC-39 | hervatten na OOM onbewezen | OPEN-247 |
| PRC-27 | vragenstroom | processen/PRC-27 (0.9) | vragen gebundeld, niets twee keer | stop of uitkomst van een slice-run; sessie van Carlo | ROL-01 (beheer ROL-02) | ROL-01, 02, 03, 04, 09, 32 | vragen met advies | besluit in .devloop/besluiten.md | PRC-39 | — | — |
| PRC-29 | release-handoff | m09 | uitrol naar eigen server met go | slice gemerged | ROL-01 | ROL-01 (ook ROL-26) | merge | release, teruggedraaid of no-go | productie-geheim | in de pilot buiten de loop (24a) | — |
| PRC-39 | slice bouwen met slice-build | processen/PRC-39 (1.4) | één slice van gemergde spec tot slice-PR met reviews en CI, gemerged door een mens | toegewezen slice-taak in Jira en start door de toegewezen mens (GOV-32), na de spec-PR (GOV-31) | ROL-01 (beheer ROL-02) | ROL-01, 02, 04, 22, 27, 28, 29, 30, 31, 32 | spec, slice-taak, allowlist, basis-sha | slice-PR, uitkomst van de run, Jira-status, besluiten | PRC-21, 25, 27, 29; Loop 1 | geheugen zonder npm-lock (FND-284, FND-299), Sentinel-versie (OPEN-242), zelfcontrole (FND-294), toewijzing niet atomair (ASM-287), falende CI en reviews (FND-307..313), criterium `oordeel` te smal (ASM-292), vangnet op een vuile werkmap (ASM-293) | OPEN-240, 242, 243, 244, 245, 246, 247, 249, 252..257 |

## Vervallen (CHG-219)

| ID | Naam | Model | Vervangen door |
|---|---|---|---|
| PRC-30 | taken oppakken in Jira | processen/PRC-30 (1.2) | PRC-39 (ACT-39.1, 39.2) |
| PRC-31 | bouw per taak | processen/PRC-31 (1.2) | PRC-39 (ACT-39.5, 39.8, 39.9) |
| PRC-32 | test en toets aan het plan | processen/PRC-32 (1.3) | PRC-39 (ACT-39.7, 39.11) |
| PRC-33 | review afhandelen | processen/PRC-33 (1.2) | PRC-39 (ACT-39.13..39.15, 39.18) |
| PRC-34 | feature-integratie | processen/PRC-34 (1.3) | PRC-39 (ACT-39.13..39.17, 39.22) |
| PRC-35 | parallelle features | processen/PRC-35 (1.1) | PRC-39 (XS3, XS4, ACT-39.2, 39.3, 39.21) |
| PRC-36 | UI-route frontend eerst | processen/PRC-36 (1.2) | PRC-39 (ACT-39.8; GOV-48 bij de slice-PR) |
| PRC-37 | parallelle taakstroom (CHG-214, nooit doorgevoerd) | processen/PRC-37 (0.10) | PRC-39 |
| PRC-38 | vragenoverzicht en antwoordtaken (CHG-214, nooit doorgevoerd) | processen/PRC-38 (0.9) | ACT-39.17, GOV-45 |

## Vervangen (CHG-208)

| ID | Naam | Model | Vervangen door |
|---|---|---|---|
| PRC-22 | samenwerking één taak | m02 | PRC-31, 32, 33 (vervallen CHG-219) |
| PRC-23 | feature-levenscyclus | m03 | PRC-34 (vervallen CHG-219) |
| PRC-24 | herstelronde | m04 | hersteltaken (vervallen CHG-219) |
| PRC-26 | backlog-bewaking | m06 | signaal ACT-30.8 (vervallen CHG-219) |
| PRC-28 | UI-route | m08 | PRC-36 (vervallen CHG-219) |

**Activiteiten per geldend proces:** PRC-21: 8 · PRC-25: 4 (25.1, 25.2, 25.7, 25.8) · PRC-27: 7 · PRC-29: 8 · PRC-39: 24 (ACT-39.23, 39.24 nieuw in CHG-220) · totaal 51. Vervallen in CHG-219: 72 (PRC-30: 9, 31: 10, 32: 9, 33: 18, 34: 11, 35: 8, 36: 7); eerder vervallen: 46.
