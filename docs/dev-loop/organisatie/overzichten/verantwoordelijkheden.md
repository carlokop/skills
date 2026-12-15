# Verantwoordelijkheden dev-loop: RACI, goedkeuringen, conflicten

**Afgeleid uit:** [../register.yaml](../register.yaml) (`raci`, `goedkeuringen`), versie 0.13, Goedgekeurd (2026-12-15, Carlo; CHG-208, CHG-209, CHG-210, CHG-211, CHG-212, CHG-213). Sinds CHG-213 geen werkmiddelen memory-check en ui-gates; ACT-36.5 is een taak van AGT-08 in de browser. Sinds CHG-212 geen werkmiddelen notify en decision-inbox: vragen en besluiten voor Carlo in de sessie en als VR-commentaar op het epic. In "RACI per activiteit" zijn de rijen van PRC-22, 23, 24, 26, 28 en ACT-25.3-25.6 vervallen (historisch); de geldende RACI van PRC-30..36 staat in "RACI CHG-208". Versie 0.7 (2026-12-10): Dit is de besloten inrichting in de pilot (besluiten 2026-12-09). Kolom "Pakket 1 / later" noemt wat pakket 1 nu nog zegt, of wat na de pilot geldt; doorvoeren: [../doorvoerlijst.md](../doorvoerlijst.md).
**Legenda:** R uitvoerder · A één verantwoordelijke rol · Besl beslisser · Ctl controleur (niet de uitvoerder) · C geraadpleegd · I geïnformeerd · ACT activiteit · ROL rol · AGT agent · GOV goedkeuringsmoment van Carlo (ROL-01) · FND bevinding · PRP voorstel · "werkmiddel" = script van de agent die de stap doet (ASM-203). Korte namen: register `korte_namen`.
**Regels voor A:** de rol die instaat voor de output (ASM-207, bevestigd); Carlo is eindverantwoordelijk via de GOV-momenten (ASM-202).

## RACI per activiteit

| ACT | Naam | R | A | Besl | Ctl | C | I | Pakket 1 / later |
|---|---|---|---|---|---|---|---|---|
| ACT-21.1 | Loop 1 | AGT-08 | ROL-02 | ROL-01 (GOV's 1.0; G-01 = GOV-18) | AGT-09, AGT-10 | AGT-02, AGT-03 | — | — |
| ACT-21.2 | plan op eenvoud toetsen | AGT-23 | ROL-21 | — (regel in GOV-31) | n.v.t. | — | AGT-08 | — |
| ACT-21.3 | slice-plan goedkeuren | ROL-01 | ROL-01 | ROL-01 (GOV-31 = GOV-18) | AGT-03 toetst de backlog-items tegen de werkpakketten vóór GOV-18 (1.0 ASM-83); AGT-23 levert de eenvoudscheck | — | AGT-08 | pakket 1: apart akkoord (PRP-208); daarna verplaatst AGT-08 draft/ naar todo/ (besluit 36a) |
| ACT-21.4 | development starten | ROL-01 | ROL-01 | ROL-01 (GOV-32) | — | — | AGT-08 | — |
| ACT-21.5 | features bouwen | AGT-08 | ROL-02 | — | PRC-22, PRC-23 | — | ROL-01 | — |
| ACT-21.6 | besluit nemen (vraag in de sessie) | ROL-01 | ROL-01 | ROL-01 (GOV-37, 38, 46, 47) | — | AGT-03 | AGT-08 | — |
| ACT-21.7 | PR beoordelen en mergen | ROL-01 | ROL-01 | ROL-01 (GOV-42) | — | — | AGT-08 | — |
| ACT-21.8 | releasen | ROL-01 | ROL-01 | ROL-01 (GOV-43) | — | — | AGT-08 | later: R AGT-28, A ROL-26 (PRP-211) |
| ACT-22.1 | taakbrief schrijven | AGT-22 | ROL-20 | ROL-02 (DoR) | AGT-03 bij twijfel | AGT-03 | AGT-30 | — |
| ACT-22.2 | testplan schrijven | AGT-31 | ROL-28 | ROL-21 (G-04) | AGT-23 | — | AGT-30 | — |
| ACT-22.3 | testplan toetsen | AGT-23 | ROL-21 | ROL-21 | n.v.t. | — | AGT-08 | — |
| ACT-22.4 | bouwen met TDD | AGT-30, AGT-20 of AGT-21 (taakbrief) | ROL-27 | — | AGT-31, AGT-29, AGT-23 | AGT-03 | AGT-08 | pakket 1: Neo; rapport zelf (PRP-215, 223) |
| ACT-22.5 | gate-runner draaien | AGT-08 (werkmiddel gate-runner) | ROL-02 | script | n.v.t. | — | AGT-30 | — |
| ACT-22.6 | criteria toetsen | AGT-31 | ROL-28 | ROL-28 | n.v.t.; testcode in ACT-23.5 | — | AGT-08 | — |
| ACT-22.7 | code reviewen | AGT-29 | ROL-29 | ROL-29 | n.v.t. | — | AGT-08 | rapport zelf na PRP-223, 224 (FND-236) |
| ACT-22.8 | eenvoud en scope toetsen | AGT-23 | ROL-21 | ROL-21 | n.v.t. | — | AGT-08 | — |
| ACT-22.9 | security toetsen | AGT-29 | ROL-29 | ROL-29 | n.v.t. | — | AGT-08 | pakket 1: aparte aanroep (PRP-220) |
| ACT-22.10 | herstelronde uitvoeren | AGT-08 | ROL-02 | ROL-01 na ronde 3 (GOV-37) | PRC-24 | — | ROL-01 | — |
| ACT-22.11 | conformiteit taak toetsen | AGT-03 | ROL-04 | ROL-04; ROL-01 bij MAJOR, PLAN_GAP (GOV-38) | n.v.t. | — | AGT-08 | pakket 1: brief en diff (PRP-206, 223) |
| ACT-22.12 | pushen, PR bijwerken | AGT-08 | ROL-22 | — | extern (CI) | — | ROL-01 | pakket 1: pr-manager, ook committen (PRP-201, 212) |
| ACT-22.13 | escalatie beslissen (taak) | ROL-01 | ROL-01 | ROL-01 (GOV-37, 38) | — | AGT-03 | AGT-08 | — |
| ACT-22.14 | CI en draft-PR | extern | ROL-22 | script | n.v.t. | — | AGT-08 | — |
| ACT-23.1 | geheugen controleren | AGT-08 (werkmiddel memory-check) | ROL-02 | script | n.v.t. | — | — | — |
| ACT-23.2 | worktree en branch maken | AGT-08 (werkmiddel worktree-lifecycle) | ROL-02 | — | n.v.t. | — | — | — |
| ACT-23.3 | taken uitvoeren | AGT-08 | ROL-02 | — | PRC-22 | — | — | — |
| ACT-23.4 | feature toetsen aan plan | AGT-03 | ROL-04 | ROL-04; ROL-01 bij MAJOR, PLAN_GAP (GOV-38) | n.v.t. | — | AGT-08 | pakket 1: vóór de feature-review (PRP-219) |
| ACT-23.5 | feature reviewen | AGT-29 | ROL-29 | ROL-29 | n.v.t. | — | AGT-08, ROL-01 | ook testcode (PRP-222) |
| ACT-23.6 | rebasen en CI | AGT-08 (werkmiddel rebase-push) | ROL-22 | — | extern (CI) | — | AGT-08 | pakket 1: pr-manager (PRP-201) |
| ACT-23.7 | ready, Feature Brief | AGT-08 | ROL-22 | ROL-02 (alleen bij groene CI) | — (mechanische controle, FND-217) | — | ROL-01 | pakket 1: pr-manager, status-reporter (PRP-201, 217) |
| ACT-23.8 | rework-taak toevoegen | AGT-08 (werkmiddel rework-task) | ROL-02 | — | — | AGT-02 of AGT-03 bij twijfel over de scope | ROL-01 | pakket 1: lane Atlas, A ROL-04 (PRP-210) |
| ACT-23.9 | PR beoordelen | ROL-01 | ROL-01 | ROL-01 (GOV-42) | — | — | AGT-08 | na de merge verplaatst AGT-08 de taken en het epic naar done/ (besluit 32, 36b) |
| ACT-24.1 | ronde tellen | AGT-08 (werkmiddel state-and-event-log) | ROL-02 | script (G-07) | n.v.t. | — | — | — |
| ACT-24.2 | bevindingen oplossen | AGT-30; ronde 3 AGT-21 | ROL-27 | — | AGT-31, AGT-29, AGT-23 | AGT-03 | AGT-08 | PRP-215 |
| ACT-24.3 | opnieuw inplannen | AGT-08 (werkmiddel state-and-event-log) | ROL-02 | script; stop van de developer telt hier; na 3 keer GOV-37 | n.v.t. | — | — | PRP-215 |
| ACT-24.4 | gate-runner (herstel) | AGT-08 (werkmiddel gate-runner) | ROL-02 | script | n.v.t. | — | AGT-30 | — |
| ACT-24.5 | opnieuw testen en reviewen | AGT-31, AGT-29, AGT-23 | ROL-02 | elke toetser eigen verdict; ROL-02 voegt samen | n.v.t. | — | — | — |
| ACT-24.6 | samenvatting en aanbeveling | AGT-08 | ROL-02 | — | — | — | ROL-01 | — |
| ACT-24.7 | escalatie beslissen (herstel) | ROL-01 | ROL-01 | ROL-01 (GOV-37) | — | — | AGT-08 | — |
| ACT-25.1 | stand lezen, open vragen | AGT-08 (Jira via AGT-32) | ROL-02 | — | n.v.t. | — | — | — |
| ACT-25.2 | laatste stap bepalen | AGT-08 | ROL-02 | — | n.v.t. | — | — | — |
| ACT-25.3 | Ready-features kiezen | AGT-08 (werkmiddel admission-queue) | ROL-02 | ROL-01 (binnen GOV-32) | n.v.t. | — | — | — |
| ACT-25.4 | in wachtrij zetten | AGT-08 (werkmiddel admission-queue) | ROL-02 | script | n.v.t. | — | — | — |
| ACT-25.5 | geheugen controleren (toelating) | AGT-08 (werkmiddel memory-check) | ROL-02 | script; na 1 uur ROL-01 | n.v.t. | — | — | — |
| ACT-25.6 | feature starten | AGT-08 | ROL-02 | — | PRC-23 | — | — | — |
| ACT-25.7 | stand bewaren (pauze) | AGT-08 (werkmiddel pause-and-stop) | ROL-02 | ROL-01 (start) | n.v.t. | — | ROL-01 | — |
| ACT-25.8 | alles stoppen | AGT-08 (werkmiddel pause-and-stop) | ROL-02 | ROL-01 (start) | n.v.t. | — | ROL-01 | — |
| ACT-26.1 | metrics berekenen | AGT-08 (werkmiddel runway-metrics) | ROL-02 | script | n.v.t. | — | — | PRP-225 |
| ACT-26.2 | plandekking beoordelen | AGT-03 | ROL-04 | — | — | — | AGT-08 | — |
| ACT-26.3 | omvang en DoR beoordelen | AGT-22 | ROL-20 | — | — | AGT-03 | AGT-08 | — |
| ACT-26.4 | advies bundelen | AGT-08 | ROL-23 | — | — | — | ROL-01 | pakket 1: status-reporter (PRP-201) |
| ACT-26.5 | actief melden | AGT-08 (werkmiddel notify) | ROL-23 | script | n.v.t. | — | ROL-01 | pakket 1: status-reporter (PRP-201) |
| ACT-26.6 | beslissen backlog-drempel | ROL-01 | ROL-01 | ROL-01 (GOV-44) | — | AGT-03, AGT-22 | AGT-08 | — |
| ACT-27.1 | zelf beantwoorden | vragende agent (AGT-29 geeft terug) | ROL-02 | ROL-02 deelt in (besluit 6) | — | AGT-09 of AGT-02; AGT-02; AGT-03 | — | pakket 1: rest naar het pakket (PRP-205) |
| ACT-27.2 | vragenpakket maken | AGT-08 | ROL-02 | — | — | — | — | pakket 1: met reporter (PRP-201) |
| ACT-27.3 | vragenpakket aan Carlo stellen | AGT-08 (vragen in de sessie); VR en labels via AGT-32 | ROL-02 | — | n.v.t. | — | ROL-01 | — |
| ACT-27.4 | vragenpakket beantwoorden | ROL-01 | ROL-01 | ROL-01 (GOV-45) | — | — | AGT-08 | — |
| ACT-27.5 | doorgaan op standaardantwoord | AGT-08 | ROL-02 | — (X_risk ervoor; nooit bij productkeuze) | — | — | ROL-01 | PRP-205 |
| ACT-27.6 | besluit vastleggen | AGT-08 (Jira via AGT-32) | ROL-02 | — | — | — | alle agents | — |
| ACT-27.7 | interactief grillen | AGT-08 | ROL-01 | ROL-01 (geen GOV) | — | — | — | — |
| ACT-28.1 | ontwerpbrief | AGT-02 (paginabrief uit Loop 1) | ROL-03 | — | — | — | AGT-08 | later: R AGT-22, A ROL-20 (PRP-211) |
| ACT-28.2 | ontwerp maken | ROL-01 | ROL-01 | ROL-01 (GOV-39) | geen onafhankelijke toets (FND-230) | — | AGT-08 | later: R AGT-26, A ROL-24, ctl AGT-27 |
| ACT-28.3 | ontwerp goedkeuren | ROL-01 | ROL-01 | ROL-01 (GOV-39) | — (eigen ontwerp, alleen bij major; ASM-208) | — | AGT-08 | bij minor geen akkoord (besluit 37) |
| ACT-28.4 | bouwen volgens ontwerp | AGT-30 | ROL-27 | — | AGT-31, UI-gates | — | AGT-08 | later: ctl AGT-27 |
| ACT-28.5 | UI-gates draaien | AGT-08 (werkmiddel ui-gates) | ROL-02 | script | n.v.t. | — | AGT-30 | — |
| ACT-28.6 | design review | AGT-31 | ROL-25 | ROL-25 | n.v.t. | — | AGT-08 | later: R AGT-27 |
| ACT-29.1 | release voorbereiden | ROL-01 | ROL-01 | ROL-01 (met GOV-43) | — | — | AGT-08 | later: R AGT-28, A ROL-26, ctl ROL-01 |
| ACT-29.2 | naar staging | ROL-01 | ROL-01 | — | n.v.t. | — | — | later: werkmiddel deploy-pipeline, A ROL-26 |
| ACT-29.3 | smoke-test | ROL-01 | ROL-01 | — | n.v.t. | — | — | later: werkmiddel, A ROL-26 |
| ACT-29.4 | staging terugdraaien | ROL-01 | ROL-01 | — | n.v.t. | — | — | later: werkmiddel, A ROL-26 |
| ACT-29.5 | go of no-go | ROL-01 | ROL-01 | ROL-01 (GOV-43) | — | — | AGT-08 | — |
| ACT-29.6 | naar productie | ROL-01 | ROL-01 | ROL-01 (GOV-43) | n.v.t. | — | AGT-08 | later: werkmiddel met geheim na go |
| ACT-29.7 | monitoren | ROL-01 | ROL-01 | — | n.v.t. | — | — | later: werkmiddel, A ROL-26 |
| ACT-29.8 | rollback | ROL-01 | ROL-01 | — (nooit bij onomkeerbare migratie) | n.v.t. | — | — | later: werkmiddel, A ROL-26 |

## RACI CHG-208 (PRC-30..36, geldend)

Besl = beslisser; Ctl = controleur. Bron: register `raci` (CHG-208).

| ACT | R | A | Besl | Ctl | C | I |
|---|---|---|---|---|---|---|
| ACT-30.1-30.4, 30.6 | AGT-32 | ROL-30 | — (Jira-volgorde van Carlo) | — (mechanisch) | — | AGT-08 / ROL-01 |
| ACT-30.5 | AGT-08 | ROL-02 | — | — | — | — |
| ACT-30.7 | AGT-32 | ROL-30 | — | — | — | AGT-08 |
| ACT-30.8 | AGT-08 | ROL-02 | ROL-01 (GOV-07, GOV-18 in Loop 1) | Loop 1 | AGT-02, AGT-03 | ROL-01 |
| ACT-30.9, 35.2 | AGT-08 | ROL-02 | AGT-03 bij twijfel | — | AGT-03 | — |
| ACT-31.1, 31.8, 31.10 | AGT-08 | ROL-02 | script; GOV-37, GOV-46 bij grens | — | — | ROL-01 (31.10) |
| ACT-31.11 | AGT-08 | ROL-02 | — (lijst goedgekeurd door ROL-01 bij de Ready-poort; toestemming van de harness is geen akkoordmoment) | controle na elke stap; gate-runner en review | — | ROL-01 |
| ACT-31.2, 31.7, 32.1, 32.3, 32.7, 32.9, 33.3, 33.7, 33.9, 33.13, 34.1, 34.4, 34.9, 36.7 | AGT-32 | ROL-30 | — | — | — | ROL-01 of AGT-08 |
| ACT-31.3 | AGT-22 | ROL-20 | ROL-02 (DoR) | AGT-08 | AGT-03 | AGT-30 |
| ACT-31.4, 36.1 | AGT-08 | ROL-02 | volgens PRC-27 | — | AGT-09, AGT-02, AGT-03 | ROL-01 |
| ACT-31.5 | AGT-30/20/21 | ROL-27 | — | AGT-31, AGT-34 | AGT-03 | AGT-08 |
| ACT-31.6 | AGT-08 (werkmiddel gate-runner) | ROL-02 | script; exit 2 en secret-scan-vondst: GOV-37 | n.v.t. | — | AGT-30 |
| ACT-36.5 | AGT-08 (browser-testing-with-devtools, --isolated, alleen localhost) | ROL-02 | — (mechanisch) | n.v.t. | — | AGT-30, AGT-31 |
| ACT-32.2, 34.3 | AGT-31 | ROL-28 | ROL-28 | n.v.t. (toetser) | — | AGT-08 |
| ACT-32.4 | AGT-31 | ROL-28 | alleen "conform"; afwijking ROL-04 | AGT-03 | — | AGT-08 |
| ACT-32.5, 33.11, 34.5 | AGT-03 | ROL-04 | ROL-04; ROL-01 bij planwijziging (GOV-38) | n.v.t. | — | AGT-08 |
| ACT-32.6, 34.6, 34.11 | AGT-32 | ROL-22 | — | cloud-review / CI | — | ROL-01 |
| ACT-33.15 | AGT-32 | ROL-22 | — (X15, ASM-232) | — | — | AGT-08 |
| ACT-33.14, 33.17, 33.18, 33.19 | AGT-32 | ROL-30 | mechanisch; 33.18 bij een open job GOV-37 (a) | — | — | AGT-08 / ROL-01 |
| ACT-33.16 | AGT-08 | ROL-02 | volgens PRC-27 | — | AGT-09, AGT-02 | ROL-01 |
| ACT-32.8, 34.10 | AGT-32 (+ AGT-08 gate-runner) | ROL-30 | — | gate-runner, featuretest | — | AGT-08 |
| ACT-33.1 | AGT-34 (extern) | ROL-29 | ROL-29 | n.v.t. | — | AGT-08 |
| ACT-33.2 | AGT-33 (review-poll) | ROL-30 | script | n.v.t. | — | AGT-08 |
| ACT-33.4 | AGT-08 | ROL-02 | — (mechanisch) | — | — | — |
| ACT-33.5, 33.6 | AGT-22 | ROL-20 | ROL-20 | AGT-03 bij ontwerpkwestie | AGT-03 | AGT-08 |
| ACT-33.10 | AGT-32 (taak-merge) | ROL-30 | script; uitgecheckt of twee keer race: GOV-37 (c) | review ervoor | — | AGT-08 |
| ACT-33.12, 34.2 | bouwer van de taak (AGT-30 of AGT-21; bij Neo-licht AGT-30) | ROL-27 | — | AGT-31, AGT-34 | — | AGT-08 |
| ACT-34.7 | AGT-08 (PRC-33) | ROL-02 | zie PRC-33 | zie PRC-33 | — | ROL-01 |
| ACT-34.8 | AGT-32 (Jira-commentaar); AGT-08 toont het bericht in de sessie | ROL-23 | — | — | — | ROL-01 |
| ACT-35.1, 35.5, 35.6 | AGT-08 | ROL-02 | ROL-01 (verzoek, 35.1) | ACT-35.8 | — | ROL-01 |
| ACT-35.3 | AGT-03 | ROL-04 | ROL-04 | — | — | AGT-08 |
| ACT-35.4, 35.7 | AGT-32 (worktree-lifecycle) | ROL-30 | — | ACT-35.8 | — | AGT-08 |
| ACT-35.8 | AGT-08 | ROL-02 | mechanisch; afwijking GOV-37 | n.v.t. (is de controle) | — | ROL-01 |
| ACT-36.2 | ROL-01 | ROL-01 | ROL-01 | — | — | AGT-08 |
| ACT-36.4 | AGT-30 | ROL-27 | — | AGT-31, UI-gates, GOV-48 | — | AGT-08 |
| ACT-36.6 | AGT-31 | ROL-25 | ROL-25 | n.v.t. (toetser) | — | AGT-08 |
| ACT-36.8 | AGT-08 | ROL-02 | vergelijking; twijfel = nee | GOV-48 | — | — |

## Goedkeuringsmomenten

| GOV | Gate | Naam | Bevoegd | Informatie | Bij goedkeuring | Bij afwijzing | Escalatie | Stand |
|---|---|---|---|---|---|---|---|---|
| GOV-31 | G-01 | slice-plan goedkeuren | ROL-01 | akkoord op het backlog (GOV-18) met eenvoudscheck | Draft → Ready | terug naar Loop 1 | onenigheid check en opsteller: Carlo hier | besluit 4a |
| GOV-32 | G-02 | startpoort (loop starten) | ROL-01 | Jira-stand na GOV-18; bij de eerste koude start de naam van de Sentinel-app | loop start, pakt daarna zelf de volgende feature | niets start | geen | gewijzigd (C6; CHG-211) |
| GOV-37 | G-07 | escalatie beslissen | ROL-01 | samenvatting en aanbeveling | extra ronde (via een nieuwe taakbrief; na (b) met Neo-diep) of opnieuw vragen; teller voor de grens opnieuw, rondenummer loopt door; bij AFWIJKING van de gate-runner ook: Carlo keurt het gewijzigde script goed, die commit wordt de basis (BES) | planwijziging of stoppen (taak `geblokkeerd` met reden, de loop gaat door) | laatste trap; ook: gate-runner exit 2 (geen ronde), secret-scan vindt iets (direct), P0/P1 na 2 reviewrondes (derde keuze: securitybevinding houden via GOV-47), review twee keer mislukt of 180 min zonder uitkomst of oud verzoek loopt nog (a), te grote wijziging `too_big` met de keuzes opsplitsen, override of doorgaan zonder review (d), 3 keer gezakt (taak, feature, CI, design review, GOV-48), 3 herplanningen, Jira 2 keer onbereikbaar, GitHub 2 keer onbereikbaar tijdens de poll (a), nacontrole tweede worktree, featurebranch uitgecheckt of twee keer race bij taak-merge (c), lokaal rapport zonder verplicht kopveld (a) | gewijzigd (CHG-208, CHG-211, CHG-213) |
| GOV-38 | G-08 | planafwijking beslissen | ROL-01 | verdict met plansecties (ACT-32.5, 33.11, 34.5) of stop van Neo | afwijking aanvaard; daarna wijzigingsverzoek van Atlas voor het plan | code terug; planwijziging of stoppen: taak `geblokkeerd` met reden, de loop gaat door | laatste trap | gewijzigd (CHG-208, CHG-211) |
| GOV-39 | G-09 | UI-ontwerp goedkeuren | — | — | — | — | — | vervallen (C32): opgegaan in GOV-48 |
| GOV-42 | G-12 | merge van de feature (was GOV-16) | ROL-01 | feature-PR op Klaar voor merge, Feature Brief, securityreview geslaagd of op besluit van Carlo overgeslagen, CI groen | merge; Done en opruimen | hersteltaak | na 3 rondes GOV-37 | gewijzigd (CHG-208, CHG-211) |
| GOV-43 | G-13 | release-go | ROL-01 | release-plan, smoke, monitorcriterium | uitrol | no-go | laatste trap | in de pilot maakt ROL-01 ook het plan (besluit 24b) |
| GOV-44 | G-14 | backlog-drempel beslissen | — | — | — | — | — | vervallen (C7): signaal ACT-30.8 |
| GOV-48 | nieuw | frontend met mockdata goedkeuren | ROL-01 | werkend scherm per viewport, design review | backendtaak vrij | terug naar ACT-36.4 | na 3 keer GOV-37 | nieuw (C32) |
| GOV-45 | G-15 | vragenpakket beantwoorden | ROL-01 | pakket met standaardantwoord | antwoord in logboek | aanname alleen technisch en omkeerbaar | rood (blokkerend én risicovol of onomkeerbaar): meteen gevraagd in de sessie | besluit 8; CHG-212 |
| GOV-46 | — | model boven grens | ROL-01 | taak, reden, kosten | zwaarder model | standaardmodel | GOV-37 | aangenomen, nog door te voeren |
| GOV-47 | — | securityrisico accepteren | ROL-01 | bevinding met ernst (niet te herstellen in de feature, of keuze bij GOV-37 b) | vastgelegd met decision-log; review telt voor die head als overgeslagen | herstel verplicht | — | aangenomen, nog door te voeren; aangevuld (CHG-211) |

## Beslissingsbevoegdheden

| Wie | Beslist | Beslist nooit |
|---|---|---|
| ROL-01 Carlo | alle GOV; pauze en noodstop; design system; ontwerp van een nieuw soort scherm; Jira-inrichting | — |
| ROL-02 regie (AGT-08) | DoR-check, uitkomsten normaliseren (mechanisch), indeling en route van een vraag, stap per feature uit Jira, onafhankelijkheid mechanisch, of een scherm lijkt op een goedgekeurd scherm (twijfel = nee) | plan, scope, product, inhoud van een onenigheid, P2/P3-beoordeling |
| ROL-30 backlog- en integratiebeheer (AGT-32) | niets inhoudelijks; voert statussen, labels, branches, PR's en merges in de featurebranch uit | code, merge naar main, oordeel |
| ROL-04 Atlas | afwijking aanvaardbaar of code terug; onafhankelijkheid bij twijfel; technisch risico van een vraag; technische punten bij onenigheid | plan wijzigen zonder GOV-38 |
| ROL-20 taakplanner | P2/P3: echt, onterecht of bewust | ontwerpkwestie (naar Atlas) |
| ROL-28 Trace | "conform" of "afwijking" | indelen van een afwijking; eigen testpakketten beoordelen |
| ROL-29 Sentinel cloud | eigen reviewuitkomst (verdict in de marker) | pushen, mergen, goedkeuren (na S4 ook technisch niet; FND-277) |
| ROL-27 developer | — (bouwt) | eigen goedkeuring |

## Onafhankelijke controle
Elke toets op code heeft een andere uitvoerder dan de bouwer: Trace (ACT-32.2, 32.4, 34.3, 36.6), Sentinel cloud (ACT-33.1), Atlas (ACT-32.5, 33.11, 34.5). Bewuste uitzonderingen en restrisico's: geen onafhankelijke eenvoudscontrole per taak (FND-270, C27); geen padcontrole, alleen review en nacontrole (C13); Carlo's eigen ontwerp zonder onafhankelijke toets (FND-230); de Feature Brief heeft alleen een mechanische controle (FND-217); in de pilot maakt en keurt Carlo ook het release-plan (GOV-43).

## Conflicten

| Conflict | Waar | FND | Stand |
|---|---|---|---|
| Agents schrijven zelf hun rapport, maar Sentinel is read-only en pakket 1 eist read-only reviewers | ACT-22.7, 22.9, 23.5, 22.11 | FND-236 | Sentinel-variant aangenomen als voorstel (vraag 34); apart akkoord in pakket 2; Atlas, Neo en Trace open (OPEN-219) |
| Besluit 16 "atlas.md ongewijzigd" tegenover PRP-223 | ACT-22.11, 23.4 | FND-241 | voorwaardelijk; advies: alternatief voor Atlas |
| Hoofdsessie verplaatst de taakbestanden tegenover "alleen ik of mijn bouwsessie" | backlog (model 1.0) | FND-240 | besloten (vraag 32); doorvoeren (PRP-226) |
| `.devloop/` in de klantrepo tegenover niet schrijven buiten de worktree | ACT-22.x | FND-239 | open: pakket 2 |
| CI-regel van Sentinel tegenover de volgorde | ACT-22.7, 23.5 | FND-209 | besloten; apart akkoord (PRP-224) |
| Eigen ontwerp goedkeuren | ACT-28.2, 28.3 | FND-230 | restrisico, bewust aanvaard |
| Ritme van model 1.0 tegenover de runway-variant | PRC-26; model 1.0 PRC-07 | FND-237, FND-238 | opgelost: ritme vervallen in model 1.0 (B-59, CHG-082); runway-deel vervallen door C7; besluit 33 vervallen (B-202) |
| Na CHG-208: rijen 1, 3, 4 en 5 hierboven | — | FND-236, 240, 239, 209 | vervallen voor de loop (Sentinel lokaal buiten de loop; status in Jira; `.devloop/` in de hoofdworktree) |
| Nieuwe statussen tegenover model 1.0 (To Do, In Progress, Done) | PRC-30..34 | FND-244, FND-274 | besloten (C2, C3); CHG in organisatie/ |
| Feature-PR onder het eigen account tegenover zelf goedkeuren | ACT-34.6, GOV-42 | FND-264 | restrisico tot V8 is nagelopen (ASM-219) |
