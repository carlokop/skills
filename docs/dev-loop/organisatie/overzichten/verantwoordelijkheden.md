# Verantwoordelijkheden dev-loop: RACI, goedkeuringen, conflicten

**Afgeleid uit:** [../register.yaml](../register.yaml) (`raci`, `goedkeuringen`), versie 0.26 (CHG-228, B-225: statussen van skills en werkmiddelen bijgewerkt), daarvoor versie 0.25 (CHG-227, B-222: geen RACI gewijzigd; bij ACT-39.10 beslist het script op feiten), daarvoor versie 0.24 (CHG-226, B-221, en CHG-225, B-219: geen RACI of goedkeuring gewijzigd), daarvoor versie 0.22 (doorvoer CHG-224: geen RACI of goedkeuring gewijzigd), daarvoor versie 0.21, Goedgekeurd (2026-12-22, Carlo; CHG-224, B-218: geen RACI gewijzigd; plan-werkmap en spec-PR door AGT-08 staan in het register bij AGT-08 en ACT-21.1); daarvoor 0.20 (2026-12-22, Carlo; CHG-223, B-217: geen RACI of goedkeuring gewijzigd); daarvoor 0.19 (2026-12-22, Carlo; CHG-221, B-215: Neo of Neo-diep per werkpakket, fixrondes op Neo-diep, modelgrens in GOV-46; CHG-222, B-216: Neo-licht, Morpheus en simplicity-guard vervallen, eenvoudscheck door AGT-10); daarvoor 0.17, Goedgekeurd (2026-12-21, Carlo; CHG-220b, B-212, B-213); daarvoor Goedgekeurd (2026-12-21, Carlo; CHG-220, B-211; CHG-219, B-210; eerder CHG-208..213). Kolommen tonen het profiel solo; "team" staat erbij waar het anders is (ROL-32 = developer, mens). Alleen de geldende activiteiten; de RACI-rijen van PRC-30..36 zijn vervallen (CHG-219) en staan met status in het register, net als de oudere vervallen rijen.
**Legenda:** R uitvoerder · A één verantwoordelijke rol · Besl beslisser · Ctl controleur (niet de uitvoerder) · C geraadpleegd · I geïnformeerd · ACT activiteit · ROL rol · AGT agent · GOV goedkeuringsmoment van Carlo (ROL-01) · FND bevinding · "werkmiddel" = script van de agent die de stap doet (ASM-203). Korte namen: register `korte_namen`.
**Regels voor A:** de rol die instaat voor de output (ASM-207); Carlo is eindverantwoordelijk via de GOV-momenten (ASM-202).

## RACI per activiteit

| ACT | Naam | R | A | Besl | Ctl | C | I |
|---|---|---|---|---|---|---|---|
| ACT-21.1 | Loop 1 (slice-spec) | AGT-08 | ROL-02 | ROL-01 (GOV's 1.0) | AGT-09, AGT-10 | AGT-02, AGT-03 | — |
| ACT-21.2 | plan op eenvoud toetsen (eenvoudscheck in de spec-controle) | AGT-10 | ROL-21 | — (regel in GOV-31) | n.v.t. (is de controle op AGT-03) | — | AGT-08 |
| ACT-21.3 | spec-PR mergen | ROL-01 | ROL-01 | ROL-01 (GOV-31) | AGT-10 levert de eenvoudscheck | — | AGT-08 |
| ACT-21.4 | slice-run aanvragen | de toegewezen mens: ROL-01 of ROL-32 | ROL-01 | de toegewezen mens (GOV-32) | — | — | AGT-08 |
| ACT-21.5 | slices bouwen | AGT-08 | ROL-02 | — | zie PRC-39 | — | ROL-01 |
| ACT-21.6 | besluit nemen | ROL-01 | ROL-01 | ROL-01 (GOV-37, 46, 47) | — | AGT-03 (ontwerpafwijking) | AGT-08 |
| ACT-21.7 | slice-PR beoordelen en mergen | een mens: ROL-01 of ROL-32, nooit een agent | ROL-01 | de merger (GOV-42) | — | — | AGT-08 |
| ACT-21.8 | releasen | ROL-01 | ROL-01 | ROL-01 (GOV-43) | — | — | AGT-08 |
| ACT-25.1 | stand lezen | AGT-08 | ROL-02 | — | n.v.t. | — | — |
| ACT-25.2 | hervatpunt bepalen | AGT-08 | ROL-02 | — | n.v.t. | — | — |
| ACT-25.7 | stand bewaren (pauze) | AGT-08 | ROL-02 | ROL-01 (start pauze) | n.v.t. | — | ROL-01 |
| ACT-25.8 | alles stoppen | AGT-08 | ROL-02 | ROL-01 (start noodstop) | n.v.t. | — | ROL-01 |
| ACT-27.1 | zelf beantwoorden | AGT-08 (B-211 vraag 53) | ROL-02 | ROL-02 (product of technisch) | — | AGT-09 of AGT-02 (eisen), AGT-03 (ontwerp) | — |
| ACT-27.2 | vragenpakket maken | AGT-08 | ROL-02 | — | — | — | — |
| ACT-27.3 | vragenpakket stellen | AGT-08 | ROL-02 | — | n.v.t. | — | ROL-01 |
| ACT-27.4 | vragenpakket beantwoorden | ROL-01 (team: toegewezen developer voor technisch, ROL-01 voor product) | ROL-01 | ROL-01 (GOV-45) | — | — | AGT-08 |
| ACT-27.5 | doorgaan op standaardantwoord | AGT-08 | ROL-02 | — (alleen technisch en omkeerbaar) | — | — | ROL-01 |
| ACT-27.6 | besluit vastleggen | AGT-08 | ROL-02 | — | — | — | alle agents |
| ACT-27.7 | interactief grillen | AGT-08 | ROL-01 | ROL-01 | — | — | — |
| ACT-29.1..29.8 | release-handoff | ROL-01 | ROL-01 | ROL-01 (GOV-43 bij 29.5, 29.6) | — | — | AGT-08 |
| ACT-39.1 | slice-run voorbereiden | AGT-08 | ROL-02 | ROL-02; ROL-01 bij poort zacht of hard | n.v.t. | AGT-03 bij twijfel | ROL-01 |
| ACT-39.2 | onafhankelijkheid beoordelen | AGT-03 | ROL-04 | ROL-04 | n.v.t. | AGT-08 | AGT-08 |
| ACT-39.3 | slice-werkmap maken | AGT-08 (worktree-lifecycle) | ROL-02 | script | n.v.t. | — | — |
| ACT-39.4 | slice-build starten, vervolgen, hervatten | AGT-08 (slice-build) | ROL-02 | ROL-01 (GOV-32; team: toegewezen mens) | limiet-poort | — | ROL-01 |
| ACT-39.5 | preflight | AGT-35 preflight | ROL-30 | script | n.v.t. | — | AGT-08 |
| ACT-39.6 | gate-proef | AGT-35 gate-proef (gate-runner) | ROL-02 | script | CI | — | AGT-08 |
| ACT-39.7 | rode tests | AGT-31 | ROL-28 | ROL-28 | script; AGT-35 guard | — | AGT-08 |
| ACT-39.8 | werkpakket bouwen | AGT-30 bij `standaard`, AGT-21 bij `oordeel`; na `diep_nodig` één keer AGT-21 | ROL-27 | ROL-27; productvraag ROL-01 | ACT-39.9..39.11 | — | AGT-08 |
| ACT-39.9 | gates | AGT-35 gates (gate-runner) | ROL-02 | script | CI | — | AGT-08 |
| ACT-39.10 | afzwakcontrole | AGT-35 guard | ROL-31 | ROL-31 | n.v.t. (toetser) | — | AGT-08 |
| ACT-39.11 | AC's verifiëren in groepen | AGT-31 per groep, hoogstens 3 tegelijk (B-212) | ROL-28 | ROL-28 | n.v.t. (toetser); Sentinel en CI | — | AGT-08 |
| ACT-39.12 | bevindingen herstellen | AGT-21 | ROL-27 | ROL-27 | ACT-39.9..39.11, 39.15 | — | AGT-08 |
| ACT-39.22 | main in de slice-branch | AGT-35 basis; conflict AGT-21 | ROL-30 | script | ACT-39.9..39.11 | — | AGT-08 |
| ACT-39.13 | slice-PR | AGT-35 slice-pr | ROL-22 | script | n.v.t. | — | AGT-08 |
| ACT-39.14 | codereview, daarna securityreview | AGT-35 review-code, review-security | ROL-30 | script | n.v.t. | — | AGT-08 |
| ACT-39.15 | code- en securityreview | AGT-34 (extern) | ROL-29 | ROL-29 | n.v.t. (toetser) | — | AGT-08 |
| ACT-39.16 | CI afwachten | AGT-35 ci | ROL-30 | CI; script (XS18), fixronde AGT-21, na 2 fixrondes GOV-37 (B-213) | n.v.t. | — | AGT-08 |
| ACT-39.17 | uitkomst verwerken en melden | AGT-08 | ROL-02 | ROL-01 via GOV | n.v.t. | AGT-03 | ROL-01 |
| ACT-39.18 | ontwerpafwijkingen beoordelen | AGT-03 | ROL-04 | ROL-04 (code terug); ROL-01 (wijzigingsverzoek) | n.v.t. | — | AGT-08, ROL-01 |
| ACT-39.19 | vervolgopdracht vastleggen | AGT-08 | ROL-02 | ROL-01 of ROL-04 | vervolgrun | AGT-03 bij specwijziging | ROL-01 |
| ACT-39.20 | slice-PR mergen | een mens: ROL-01 of ROL-32, nooit een agent | ROL-01 | de merger (GOV-42) | de merger kijkt zelf naar Sentinel en CI | — | AGT-08 |
| ACT-39.23 | slice-status in Jira | AGT-32 (licht) | ROL-30 | script | AGT-08 (leest terug) | — | ROL-01, ROL-32 |
| ACT-39.24 | slice toewijzen of oppakken | ROL-01 of ROL-32; AGT-08 in Carlo's sessie | ROL-01 | ROL-01 | AGT-08 (XS1) | — | AGT-08 |
| ACT-39.21 | opruimen | AGT-08 (worktree-lifecycle, git) | ROL-02 | script | n.v.t. | — | ROL-01 |

## Goedkeuringen (solo: alleen ROL-01; team: zie de naam)

| GOV | Naam | Informatie | Criteria | Bij goedkeuring | Bij afwijzing | Escalatie |
|---|---|---|---|---|---|---|
| GOV-31 | spec-PR mergen (= GOV-18 van 1.0; GOV-06 valt samen) | spec-PR met vaste velden (ook aanpak en reden per werkpakket) en eenvoudscheck | alleen echte keuzes open; hoogstens 10 werkpakketten (CHG-218, blijft tot de eerste echte slice, vraag 69); geen regelgrens, "toch bouwen" vervalt (B-212); de merge is ook het akkoord op de aanpak per werkpakket (CHG-221) | spec op main; slice-run mogelijk | terug naar Loop 1 | GOV-08 (model 1.0); onenigheid over de eenvoudscheck als vraag vóór de spec-PR (CHG-222) |
| GOV-32 | slice-build starten (solo: ROL-01; team: de toegewezen mens) | toegewezen slice-taak | keuze van de toegewezen mens | ACT-39.1 | niets start | — |
| GOV-37 | escalatie beslissen (team: eerst de toegewezen developer; planwijziging of stoppen ROL-01) | samenvatting, geprobeerd, faalt, advies; niet meer bij "te groot" (B-212); ook bij rode CI na 2 fixrondes, hangende CI na herstart, refusal, closed, tweede mislukking, tweede too_big; niet bij limit (B-213) | keuze van de bevoegde mens | opnieuw (vervolgrun of nieuwe run), securitybevinding houden (GOV-47), planwijziging (Loop 1) | stoppen: slice-PR dicht, opruimen | ROL-01 is de laatste trap |
| GOV-42 | slice-PR mergen (een mens: Carlo of een developer, nooit een agent; geen harde eisen) | slice-PR, AC-tabel, aannames, open punten | de merger kijkt zelf: geen P0/P1, beide reviews op dezelfde head, CI groen, open punten beantwoord | merge, opruimen, Done | vervolgrun (ook bij conflict met main) | na 3 rondes GOV-37 |
| GOV-43 | release-go | release-plan, smoke | smoke geslaagd, rollback klaar | uitrol | no-go | ROL-01 |
| GOV-45 | vragen en open punten beantwoorden (team: technisch de toegewezen developer; product ROL-01, ook een wijzigingsverzoek van Atlas uit ACT-39.18) | één bundel per run met advies | per punt | besluit vastgelegd; XS16 | vraag blijft open; geen aanname bij productkeuze of P0/P1 | rood meteen |
| GOV-46 | model boven grens | taak, reden, kosten | modelgrens: zie register GOV-46 (CHG-221); AGT-20, AGT-22 en AGT-23 vervallen en vallen er niet onder (CHG-222); budget, nut | zwaarder model | standaardmodel of escalatie | GOV-37 |
| GOV-47 | open securityrisico accepteren | bevinding met ernst | begrepen en tijdelijk | vastgelegd; GOV-42 | herstel verplicht | — |
| GOV-48 | scherm goedkeuren bij de slice-PR (alleen UI) | werkend scherm op de slice-branch | design system, paginabrief | GOV-42 | vervolgrun | na 3 rondes GOV-37 |

**Vervallen:** GOV-38 planafwijking (CHG-219); GOV-49 vragenoverzicht (CHG-214, vervallen vóór de doorvoer); eerder GOV-39 en GOV-44 (CHG-208).

## Onafhankelijke controle en conflicten

| Punt | Stand | Bron |
|---|---|---|
| Zelfcontrole van de workflow | gates, guard en AC-verificatie zijn werk van de workflow; onafhankelijk zijn alleen CI en Sentinel; met `zonder_ci` alleen Sentinel | FND-294 |
| Trace schrijft en verifieert | Trace schrijft de rode tests (ACT-39.7) en verifieert de criteria (ACT-39.11); de vaste tests liggen vóór de bouw vast en de guard bewaakt ze | B-210 vraag 14; FND-294 |
| Bouwer toetst niet | Neo en Neo-diep (R ACT-39.8, 39.12, conflict in 39.22) zijn nergens controleur | register raci |
| Eenvoudscheck door de controleur van de spec | AGT-10 doet de eenvoudscheck (ROL-21) in dezelfde aanroep als de controle van de spec (ROL-09); hij maakte de spec niet, maar ziet ook de open vragen van Atlas; restrisico: een advies van Atlas overnemen in plaats van toetsen | ASM-294, ASM-295 (CHG-222) |
| Merge door een mens | een mens merget (Carlo of een developer), nooit een agent; geen harde eisen, geen tweede goedkeurder of branch protection vereist; "nooit een agent" rust op afspraak en de lokale deny op `gh pr merge`, niet op GitHub-rechten | B-211 vraag 49; OPEN-254; FND-276 |
| Akkoorden in een team | GOV-31, 43, 46, 47, 48 en productvragen bij de product owner (ROL-01); start, technische vragen, eerste escalatie bij de toegewezen developer | B-211 vraag 47, 48, 50, 58 |
| Atlas beslist zelf "code terug" | alleen terug naar het al goedgekeurde ontwerp; elke ontwerpwijziging gaat naar ROL-01 | B-210 vraag 19 |
| Workflow-agents zonder definitie | AGT-35 is werkmiddel van AGT-08; A bij ROL-02, ROL-22, ROL-30, ROL-31 | FND-282, ASM-277 |
