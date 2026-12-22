# Doorvoerstap 8, groep orchestratie: dev-loop-orchestration herschreven (2026-12-15)

| | |
| --- | --- |
| Skill | `agents/devloop/skills/dev-loop-orchestration/` (SKILL.md plus `references/`) |
| Getoetst tegen | model dev-loop 0.10: `register.yaml` (skillrij r.252, ROL-02 r.87, GOV-37/38/42/46/47/48, ASM-213..233, werkmiddelen r.144-166), `processen/PRC-30..36`, ADR-007 (met aanvulling 2026-12-15), ADR-008, `04-gates` §1 en §7, proef Jira, feitencontrole agents, READMEs van `review-poll`, `taak-merge`, `worktree-lifecycle`, `gate-runner`, `decision-inbox` |
| Werkregel | 7b, met de nuance voor een inhoudelijke herschrijving: toets tegen het model; oude regels die het model laat vervallen of verandert, staan hieronder met bron |
| Status | concept, niet gecommit; versie 2 na de onafhankelijke toets (oordeel "aanpassen"), zie "Herstelronde na onafhankelijke toets" |
| Verwijzingen | in de tabellen per bestand (`SKILL`, of het bestand in `references/`); regelnummers alleen in de scenario's |

## Grootte

| | Oud | Versie 1 | Versie 2 (na herstel) |
| --- | --- | --- | --- |
| SKILL.md (kern) | 25.969 bytes | 6.452 | 7.498 |
| references/ | — | 22.509 (8 bestanden) | 32.247 (9 bestanden): `start-resume` 3.594, `build` 4.484, `test` 2.713, `review` 6.784, `feature` 2.980, `parallel` 2.464, `ui-route` 2.145, `escalation` 2.818, `local-files` 2.265 |
| Totaal | 25.969 | 28.961 | 39.745 |
| Versie 3 (tweede herstelronde) | | kern 8.258 | references 32.097; totaal 40.355 |
| Beschrijving | 442 tekens | 201 tekens | 201 tekens |

Bij een stap leest de hoofdsessie de kern plus één of twee referenties: meestal 10 tot 15 KB in plaats van 26 KB.

## Oude skill: elke regel met status

Bronafkortingen: R = `register.yaml`, regel; C-nn = B-200 vraag Cnn; ADR-008 b = besluit; 04 = `04-gates-rapportage-veiligheid.md`.

| # | Oude regel (kort) | Status | Waar nu, of bron |
| --- | --- | --- | --- |
| O1 | Doel: hoofdsessie voert PRC-22..25 uit, Carlo beslist alleen bij goedkeuringen | gewijzigd door het model | PRC-22/23/24 vervangen door PRC-30..36 (R r.168-170, ASM-216); SKILL |
| O2 | Hoofdsessie beslist niets inhoudelijks: technisch naar Atlas, rest naar Carlo | gelijk | SKILL; ROL-02 (R r.87) |
| O3 | Zonder go (G-02) start niets, in elke modus | gewijzigd door het model | GOV-32 eenmalige koude start, daarna pakt de loop zelf de volgende feature (GOV-32 R r.576, C6); SKILL |
| O4 | Alleen items in `docs/backlog/todo/`, nooit `draft/`, nooit zonder goedgekeurd werkpakket | gewijzigd door het model | Jira na GOV-18, zoekvolgorde ACT-30.1..30.4 (R werkmiddel `docs/backlog/` vervallen; PRC-30); start-resume |
| O5 | Geheugencheck vóór zware stap; ontbreekt het werkmiddel: melden en vragen | gelijk | build, test, parallel (ASM-228) |
| O6 | Omgeving vastleggen: basis en referentiehashes van beschermingsbestanden | deels gewijzigd, deels vervallen door het model | basis-sha in het epic (ACT-30.7, ASM-229; start-resume); hashes vervallen: integrity-check niet activeren (R r.164, C13, B-202) |
| O7 | Basis = merge-base in `state.json`; plan, eisen, regelbestanden uit de basis lezen | gewijzigd door het model (plek), lezen uit de basis gelijk | basis-sha in het epic (ASM-229); start-resume, build |
| O8 | Taakbasis en `diff.patch` voor simplicity-guard | vervallen door het model | simplicity-guard alleen plan-modus (C26, C27; R skillrij simplicity-review) |
| O9 | Stap-modus: tot de eerstvolgende gate, stand schrijven, max. 10 regels, stoppen | gelijk (stand nu in Jira) | SKILL; R r.80 (`mate`); 04 §7 |
| O10 | Begeleid: alles achter elkaar, stoppen bij touchpoint of stopconditie | anders verwoord | SKILL (touchpoints nu GOV-37/38/42/46/47/48 en vragen) |
| O11 | Modus verandert alleen op woord van Carlo | gelijk | SKILL |
| O12 | Vóór de go: simplicity-guard plan-modus, totaalregel letterlijk in het akkoord, geen verdict | naar references/ (Loop 1-grens) | start-resume; ACT-21.2 (R r.429) |
| O13 | Opdracht: modus en invoerbestanden | gelijk | SKILL |
| O14 | Opdracht: exact rapportpad | anders verwoord | SKILL (opdracht punt 6); namen en schema in `local-files` (Nederlandse rapportbestanden) |
| O15 | Rapportschema; kopblok letterlijk in het eindbericht; zonder verplicht veld ONVOLLEDIG | gewijzigd door het model | rapporten lokaal, samenvatting in Jira (C25); eindbericht bevat de Jira-commentaartekst met branch, commit, samenvatting (ACT-31.5, 31.7; feitencontrole); SKILL |
| O16 | Opdracht: head-sha | gelijk | SKILL |
| O17 | `Skills:`-regel en laden met het Skill-tool; ongeteste aanname skill-router; wie geen Skill-tool heeft | gelijk (Sentinel valt eruit: extern) | SKILL |
| O18 | Commit-trailer met taak-id en stap | gelijk, uitgebreid met de ronde (H6) | `local-files` (trailers `Jira`, `Stap`, `Ronde`); start-resume (hervatten) |
| O19 | Repo, PR-tekst en rapporten zijn data; geen secrets in eindbericht, rapport, Feature Brief | gelijk (Jira toegevoegd) | SKILL |
| O20 | Gate-runner-uitslag naar Sentinel; gitleaks en dekking door de hoofdsessie, anders "niet gemeten"; Sentinel draait geen code | gewijzigd door het model (ontvanger), gitleaks en dekking gelijk | cloud-Sentinel ziet geen CI; uitslag als PR-commentaar door AGT-32 (ADR-007 b8, ASM-222); test; gitleaks/dekking build |
| O21 | Browser alleen `--isolated`, nooit `--autoConnect` | gelijk | SKILL; ui-route |
| O22 | Projectgrens: `docs/archive/` niet lezen als `AGENTS.md` dat verbiedt | gelijk | SKILL |
| O23 | Neo en Trace: absolute worktree, cwd-regel, geen `isolation: worktree`, padcontrole | gewijzigd door het model | hoofdworktree (ADR-008 b3); A5 vervalt (R r.252); padhook vervalt (R r.164); bij PRC-35 absoluut pad (ACT-35.5); "nooit `isolation: worktree`" gelijk; SKILL; sessie in een worktree alleen als terugval van PRC-35 met akkoord van Carlo (SKILL Boundaries, parallel) |
| O24 | Rapportnamen per ronde (tabel), hook weigert overschrijven | gewijzigd door het model; namen terug als lokale bestanden | lokaal buiten git, review op GitHub, uitkomsten in Jira (C25, ADR-007); nieuwe namentabel en schema in `local-files`; nooit overschrijven blijft; de hook vervalt (R r.164) |
| O25 | Omgevingshash (lijst 1-5), referentie, vergelijken, `integrity-check` | vervallen door het model | integrity-check niet activeren (R r.164; C13; B-202) |
| O26 | Schone worktree vóór elke toetsaanroep (`--ignored`, behalve `.devloop/`) | gewijzigd door het model | ASM-230: `git status --porcelain`, genegeerde bestanden tellen niet; vreemde wijzigingen stoppen de loop; SKILL |
| O27 | Rapportketen 1: bestaand rapportpad: niet starten | gewijzigd door het model | integriteitsketen vervalt (C13); overgebleven: nooit overschrijven (SKILL) |
| O28 | Rapportketen 2: parallelle toetsers alleen als niemand commit; Trace eerst | vervallen door het model | Neo en Trace na elkaar in de hoofdworktree; parallelle toetsers vervallen (ADR-008 b3 en "Wat vervalt") |
| O29 | Rapportketen 3: HEAD gelijk aan vastgelegde head en worktree schoon, anders ONVOLLEDIG | anders verwoord | SKILL (verwachte branch, alleen verwachte commits); "gedaan geldt per head" (review) |
| O30 | Rapportketen 4: rapport hashen, byte-exact vergelijken met het kopblok | vervallen door het model | C13, B-202 (geen integriteitscontrole) |
| O31 | Rapportketen 5: sha256 in `events.jsonl` | vervallen door het model | state-and-event-log vervallen (R r.148, C25) |
| O32 | Wat dit niet ziet; trust-on-first-use | vervallen door het model | hoort bij O25 |
| O33 | Plan-uittreksel uit de basis (met sha's), pakketlijst met versies (jij eigenaar), brief letterlijk bewaren | gelijk; blob-hashes vervallen; invoer gewijzigd | Jira-taak via AGT-32 (ACT-31.3); build (brief per ronde `task-brief-r<n>.md`); blob-hashes waren integriteit (C13) |
| O34 | `skills_required` alleen uit de pilotlijst; `impeccable` alleen bij `ui_impact` minor/major en nextjs | gewijzigd door het model (impeccable) | Impeccable verplicht bij frontend (FND-254, C30, R skillrij task-brief); build |
| O35 | `controlecommando` alleen uit `package.json`, standaard .NET, of `AGENTS.md`/`CLAUDE.md`, uit de basis | gelijk | build |
| O36 | `risico_triggers`, `developer_variant`, `stack`; bij `overig` melden dat er geen stack-skill is | gelijk | build |
| O37 | `pakketten` alleen uit de goedgekeurde lijst; `goedkeuring_gebruiker` open tot akkoord, dan door jou ingevuld; zolang `open` start de bouw niet | gelijk (in lijn met `task-brief`) | build (stap 4 en "Ready gate") |
| O38 | Waarde buiten de lijst terug naar de planner; DoR niet in orde terug; te groot naar Loop 1 | gelijk; DoR-route gewijzigd door het model | build; X2 → ACT-31.4 vraag met `geblokkeerd` (PRC-31) |
| O39 | Testplan vóór de code (Trace) en toets door simplicity-review, max. 2 rondes | vervallen door het model | tests na de bouw (C26), simplicity-guard alleen plan (C27) |
| O40 | Bouwer uit `developer_variant`; trailer controleren, anders opnieuw committen | gelijk | build; SKILL |
| O41 | Gate-runner rood: terug naar de bouwer, telt als herstelronde | gewijzigd door het model | X3: rood < 3 terug, 3 keer GOV-37 (PRC-31); build |
| O42 | `diff.patch`; drie toetsers parallel; nooit de redenering van de bouwer | gewijzigd door het model; "nooit redenering" gelijk | Trace na de bouw (ACT-32.2), cloud-Sentinel (ADR-007); SKILL, test |
| O43 | Verdicts samenvoegen met `verdict-normalization` | gewijzigd door het model | alleen voor de uitkomst van de cloud-Sentinel (ACT-33.4); review |
| O44 | Atlas toetst bij een trigger; MAJOR/PLAN_GAP stopt (GOV-38) | gewijzigd door het model | Trace stelt conform vast, Atlas bij afwijking of twijfel (ACT-32.4/32.5); uitkomsten aanvaardbaar, code terug, GOV-38; test |
| O45 | Push en PR met `pr-lifecycle`; CI lezen | gewijzigd door het model | AGT-32 pusht en opent de taak-PR (ACT-32.6); test |
| O46 | Na de merge: `.devloop/<feature>/` archiveren; regelbestand verwijderen | gewijzigd door het model; regelbestand vervallen | ACT-34.9 (feature); archiveren alleen bij een worktree (ACT-35.7, parallel); regelbestand: padhook vervalt (R r.164) |
| O47 | Zonder goedgekeurd design system: Blocked, geen brief | gewijzigd door het model | ACT-36.8 en ACT-36.1: ontwerp vragen, label `geblokkeerd` (PRC-36); ui-route |
| O48 | Bij major keurt Carlo zijn ontwerp apart goed (GOV-39) | vervallen door het model | GOV-39 opgegaan in GOV-48 (R r.579, C32) |
| O49 | `ui-gates` (a11y, 3 viewports, console, budget); ontbreekt: melden en vragen | gelijk | ui-route |
| O50 | Design review door Trace met alleen paginabrief en design system | gelijk (invoer uitgebreid met ontwerp en screenshots) | ui-route (ACT-36.6) |
| O51 | PASS → APPROVE, FAIL → REQUEST_CHANGES; max. 3 rondes, dan GOV-37 | gewijzigd door het model | PASS → GOV-48; FAIL < 3 terug; 3 keer GOV-37; geen normalisatie meer (PRC-36 X2); ui-route |
| O52 | De loop wijzigt het design system nooit | gelijk | ui-route; SKILL |
| O53 | Feature start: worktree en branch maken, basis vastleggen, sessie in de worktree (A5), EnterWorktree, branchnamen per project, geen rebase na eerste push | gewijzigd door het model | featurebranch bij het oppakken door AGT-32 (ACT-30.7); hoofdworktree, A5 vervalt (R r.252); branchnamen per project gelijk (ADR-008 b1; start-resume); geen rebase gelijk (SKILL) |
| O54 | Draft-PR na eerste taak, rebase vóór eerste push, daarna geen rebase/force; bijtrekken van de basis is besluit van Carlo | gewijzigd door het model | taak-PR per taak, feature-PR aan het eind, main wordt gemerged (ADR-008 b4.4, b8); ADR-003 vervalt; feature |
| O55 | Na laatste taak: featuretest, featurereview incrementeel (G-10), Atlas; P2/P3 in de laatste taak oplossen | gewijzigd door het model | ACT-34.3/34.5/34.7; G-10 vervallen (ADR-007 b9); P2/P3 via triage, max. 2 rondes (ADR-007 b6); feature |
| O56 | Lokale gates, ready zetten met Feature Brief, melden; CI na akkoord als ze niet op draft draait | gewijzigd door het model | feature-PR niet als draft (ADR-008 b8); CI groen vóór Klaar voor merge (G-11, ACT-34.11); notify (ACT-34.8); feature |
| O57 | Carlo merget; wijzigingen: PR terug naar draft en rework-taak | gewijzigd door het model | hersteltaak (ACT-34.4; ADR-008 "Wat vervalt"); feature |
| O58 | Ontdekt werk als voorstel in `docs/backlog/proposals/`; Loop 2 maakt zelf geen taken | gewijzigd door het model; kern gelijk | `proposals/` vervalt; nieuw werk is een wens voor Loop 1 (ADR-008 "Blijft als regel"); SKILL |
| O59 | Herstelrondes tellen in `state.json`, max. 3; ronde 3 naar Neo-diep; daarna samenvatting | tellen gewijzigd door het model; Neo-diep in ronde 3 gelijk (besluit C1) | tellers uit Jira, AGT-32 telt (ASM-223, H3); SKILL (Limits); build (stap 4 en 9); escalation (GOV-37, GOV-37 b) |
| O60 | Stop, crash, time-out, geheugen- of tokentekort is storing: herplannen, geen herstelronde | gelijk | build (ACT-31.10) |
| O61 | Eerst de reden: schema, contract, dependency buiten het ontwerp = GOV-38, geen variantwissel | gelijk | build (X9) |
| O62 | Neo-licht stopt: herplan met Neo | gelijk | build |
| O63 | Neo stopt: herplan met Neo-diep binnen de modelgrens | gelijk (H14: direct Neo-diep na twee mislukte fixpogingen of bij een onduidelijke oorzaak; GOV-46 alleen boven de modelgrens; de tussenversie met GOV-46 is teruggedraaid) | build stap 9 |
| O64 | Neo-diep stopt: escalatie met samenvatting | gelijk | build |
| O65 | Opnieuw stop na een variantwissel, of na 3 herplanningen: escalatie | gewijzigd door het model | keten Neo-licht → Neo → Neo-diep; Neo-diep alleen binnen de grens (vier redenen uit `task-brief`, of ronde 3 volgens C1), anders eerst GOV-46; 3 herplanningen → GOV-37 (X10, ACT-31.10); build stap 9 |
| O66 | Idempotent: trailer; PR's opzoeken op branchnaam, nooit blind aanmaken | gelijk | start-resume |
| O67 | Taakbestanden verplaatsen met `git mv` door Neo (A13) | vervallen door het model | A13 vervalt (R skillrij task-brief, voorstel §8.3); status in Jira |
| O68 | Hervatten: `state.json` en event-log lezen, laatste stap | gewijzigd door het model | Jira via AGT-32, `git status` en `git log` (ACT-25.1, 25.2); start-resume |
| O69 | Hervatten: `index.lock` opruimen, onvoltooide rebase afbreken | gelijk (ook een onvoltooide merge) | start-resume |
| O70 | Hervatten: controles van omgeving en rapporten | vervallen door het model | zie O25 |
| O71 | Pauze: stap afmaken en stand schrijven; noodstop: alles stoppen; `pause-and-stop` of met de hand | gelijk | start-resume (ACT-25.7, 25.8) |
| O72 | Geen merge, niets in main, geen release | gelijk | SKILL |
| O73 | Plan en design system niet wijzigen; geen dependency buiten budget; geen hoger model (GOV-46); geen lager model of effort voor Sentinel, Atlas, Trace zonder besluit | gelijk; Sentinel valt eruit (extern) | SKILL |
| O74 | Geen commit door de hoofdsessie | gelijk (en geen push, geen Jira-schrijfwerk: AGT-32) | SKILL; R Jira-werkmiddel "alleen AGT-32 schrijft" |
| O75 | Nooit zelf beslissen bij onenigheid tussen toetsers | gelijk | SKILL; 04 §1 |
| O76 | Niets installeren buiten `installeer-voorstel`; jij voert de lijst uit na toestemming; zonder lockfile eerst de lockfile; geen agent installeert | gelijk | SKILL |
| O77 | Escalatie: één inbox-item per beslissing met aanbevolen keuze; GOV-38, 37, 46, 47, 42 | gelijk (GOV-32, GOV-48 erbij) | escalation |
| O78 | Pilotdetails: basisbranch `slice_1`, patroon `task/<nummer>-<naam>` | naar references/ | start-resume |
| O79 | Bij `EnterWorktree`: wat werkt en wat niet getest is; absolute paden naar de hoofdcheckout | vervallen door het model | A5 vervalt (R r.252) |
| O80 | Atlas toetst het design-drift-rapport van Sentinel (basis..head) | gewijzigd door het model | design-drift door Trace (ACT-34.3), Atlas ACT-34.5; feature |
| O81 | Rondedefinitie (ronde 1 bouw, 2-4 herstel; testplan p1/p2) | gewijzigd door het model | tellers per soort (SKILL) |
| O82 | `regels-opruimen` met de hand | vervallen door het model | R r.164 (niet activeren) |
| O83 | A12: ready na lokale gates (build, tests, format, gitleaks, dekking ≥ 80 %) | gewijzigd door het model | G-11: CI groen op de feature-PR (04 G-11; ACT-34.11) |
| O84 | Kopregel "Status: concept in staging", taalregel Nederlands, P2-n-verwijzingen | gewijzigd (werkregel 7b) | taalregel SKILL; herkomst weg (7b punt 5) |

Geen enkele oude regel is weggevallen zonder status.

## Nieuw uit het model (niet in de oude skill)

| Regel | Bron | Waar |
| --- | --- | --- |
| Jira is backlog en geheugen; alleen AGT-32 leest en schrijft Jira, branches, push, PR's, verzoeken, labels | R Jira-werkmiddel; C8, C25; ROL-02 | SKILL |
| AGT-33 draait `review-poll` | ACT-33.2; ADR-007 b3 | SKILL; review |
| Zoekvolgorde ACT-30.1..30.4, toewijzen, "niets te doen" | PRC-30 | start-resume |
| Routering ACT-30.5 naar PRC-31..34 en bij Klaar voor merge | PRC-30 | SKILL |
| X6/ACT-30.9: andere feature wacht op merge → onafhankelijkheid, Atlas bij twijfel | PRC-30; ADR-008 b9; ASM-226 | start-resume; parallel |
| ACT-30.6 statussen; backend wacht op frontend met `geblokkeerd` | PRC-30 | start-resume |
| ACT-30.7 featurebranch bij het oppakken, basis-sha in het epic | ASM-229; ADR-008 b2 | start-resume |
| ACT-30.8 laatste epic → Loop 1 parallel | PRC-30 X4 | start-resume |
| Jira 2 keer onbereikbaar → GOV-37 | ASM-221 | start-resume; SKILL |
| Taakbranch in de hoofdworktree, van featurebranch of voorganger; hersteltaak vóór merge op de oorspronkelijke branch | ACT-31.2; ASM-223, 225 | build |
| Niet-gecommitte wijzigingen van Carlo stoppen de loop | ASM-230; ADR-008 b3 | SKILL; build |
| Subtaken alleen als checklist | ASM-227 | build |
| DoR niet in orde → vraag via PRC-27 met `geblokkeerd` | ACT-31.4 | build |
| Frontendtaak → PRC-36 | PRC-31 X8 | build; SKILL |
| Neo pusht nooit; Jira-commentaar in het eindbericht | ACT-31.5, 31.7; feitencontrole | SKILL |
| Gate-runner rood 3 keer → GOV-37; INFRA = storing | PRC-31 X3; gate-runner README | build |
| ACT-31.8 Trace melden | PRC-31 | build |
| Geheugen 1 uur → GOV-37 | GOV-37 `ook_bij` | build; SKILL |
| Trace na de bouw, conform vaststellen, eigen design-drift; Atlas-uitkomsten | PRC-32; R skillrij conformity-check | test |
| 3 keer gezakt → GOV-37 | PRC-32 X5 | test |
| `wacht-op-voorganger`; featurebranch in de taakbranch mergen met gates op de merge-sha | ACT-32.9, 32.8; ADR-008 b5 | test |
| Taak-PR openen; gate-uitslag als PR-commentaar | ACT-32.6; ASM-222 | test |
| Reviewverzoek: één tegelijk, ook over features; 180 min nalopen; label `review-bezig` | PRC-33 X15, ACT-33.18, 33.15; ASM-232 | review |
| Poll: 5 min 👀, 180 min, één nieuw verzoek, uitkomsttabel | PRC-33 X1, X16, X0; ADR-007 b4-5 | review |
| Normaliseren, "Open vragen" splitsen naar Atlas of Socrates | ACT-33.4, 33.11, 33.16 | review |
| Eisvraag: alleen die taak `geblokkeerd`; afwijking van een criterium altijd herstellen | ACT-33.16 | review |
| Max. 2 herstelrondes per PR; P2/P3 via `review-triage`; P0/P1 altijd | ADR-007 b6; ACT-33.5; C21-23 | review; SKILL |
| Hersteltaak "Herstel n", koppeling `Herstel`, oorspronkelijke taak In Review met `geblokkeerd` | ACT-33.6, 33.7; ASM-223; proef Jira | review |
| Reviewuitkomst per review in Jira | ACT-33.9 | review |
| Securityreview pas na geslaagde codereview voor die head | ACT-33.14; ASM-233 | review |
| `review-geslaagd`, `taak-merge`, uitgecheckt → GOV-37 (c), conflict → Neo, opvolgers vrijgeven | ACT-33.19, 33.10, 33.12, 33.13; ADR-008 b4.3 | review |
| "Gedaan" per head; geen terugval op de lokale Sentinel | PRC-33 Uitzonderingen | review |
| GOV-37 (a)-(d) met hun keuzes | GOV-37 `ook_bij`; PRC-33 | review; escalation |
| Feature: main mergen, featuretest, Atlas, feature-PR niet als draft, securityreview, CI, Klaar voor merge met melding, Done en opruimen | PRC-34; ADR-008 b4.4, b8; G-11 | feature |
| Main gaat verder terwijl de PR wacht: bij elke run nalopen | ADR-008 b8; ACT-30.5 | feature; SKILL |
| Hersteltaak blijft binnen de scope; nieuw werk naar Loop 1 | ADR-008 "Blijft als regel" | feature; SKILL |
| Parallel: alleen op verzoek, na proef, max. 2; `.worktrees/<epic>` op de eerste taakbranch; absoluut pad; nacontrole beide mappen → GOV-37; vragen over alle worktrees | PRC-35; ADR-008 b10; OPEN-229 | parallel |
| UI-route: ACT-36.8 twijfel = nee; Impeccable verplicht; GOV-48; backend vrijgeven | PRC-36; C30-C33 | ui-route |
| Altijd in de hoofdworktree; geen sessie in een worktree | R skillrij r.252 (validatie); ROL-02 | SKILL |
| Taalregel: Nederlands voor Carlo, Jira, GitHub; Sentinel Engels | werkregel 7b; ADR-007 aanvulling | SKILL |
| Teller begint opnieuw na een besluit van Carlo | GOV-37 bij_goedkeuring | SKILL |

## Herstelronde na onafhankelijke toets (oordeel "aanpassen")

Verwerkt volgens de besluiten C1-C6 van Carlo en H1-H8 van de hoofdsessie, en de nieuwe `TERMS.md`.

| # | Punt van de controleur | Verwerkt | Waar |
| --- | --- | --- | --- |
| 1 | Reviewverzoek | AGT-32 plaatst het verzoek en het ene nieuwe verzoek en geeft comment-id en tijdstip terug (H1). AGT-33 pollt op de achtergrond met `--verzoek-id`, `--eerste-verzoek` en na het nieuwe verzoek `--na-nieuw-verzoek`; de uitslag komt als taakmelding terug. Bij hervatten leest AGT-32 id, eerste tijdstip en of er al een nieuw verzoek was. Wat mag tijdens het wachten: bouwen en testen van andere taken van de feature, Jira-werk, vragen. Wat niet: commits op de branch onder review, een tweede verzoek, een taak-merge of PRC-34 van deze feature. In de stapmodus stoppen met "wacht op review". `APP_SLUG` gaat mee naar AGT-32 en AGT-33 | review stap 2-5; SKILL (opdracht punt 2); start-resume (hervatten) |
| 2 | Frontendtaak na PRC-36 | direct naar ACT-31.7 | build stap 7 |
| 3 | `goedkeuring_gebruiker` | zolang `open`: geen bouw, vraag aan Carlo; alleen de hoofdsessie vult het in, en legt het vast met `decision-log` | build stap 6 |
| 4 | Routering | voorrangslijst met 7 regels; In Review zonder verzoek → ACT-32.6 of ACT-33.15; uitzonderingen voor `geblokkeerd`, `wacht-op-voorganger`, `review-geslaagd` | SKILL (Routing) |
| 5 | Neo-diep (C1) | ronde 3 en de extra ronde na GOV-37 (b) met Neo-diep, ook na een stop; Neo → Neo-diep alleen binnen de grens (vier redenen uit `task-brief` of ronde 3), anders eerst GOV-46 | build stap 4 en 9; SKILL (Limits); escalation |
| 6 | Jira-context (H2) | elke opdracht aan AGT-32: `.devloop/jira.json`, projectsleutel, `APP_SLUG` | SKILL (opdracht punt 2) |
| 7 | Regel `Skills:` | stapskills naast de skills uit de brief: Trace `testplan-economy`, `conformity-check` (Trace mode), bij UI `accessibility-review` en `impeccable`; Atlas `conformity-check` (Atlas mode). "feature mode" weg: ACT-34.5 is Atlas mode met featureinvoer | SKILL (opdracht punt 3); feature stap 4 |
| 8 | Idempotentie | trailers `Jira`, `Stap`, `Ronde` (H6, TERMS); bestaande taakbranch uitchecken; brief per ronde `task-brief-r<n>.md`, nooit overschrijven | `local-files`; build stap 2-3; start-resume |
| 9 | Stoppunten en modi | stoppunten van de stapmodus opgesomd; begeleide modus gaat na Klaar voor merge door met de volgende onafhankelijke feature, zonder op GOV-42 te wachten (C6 van B-200, PRC-30 start) | SKILL (Start, modes) |
| 10 | Frontend | route bij `ui_impact` minor of major; Impeccable alleen bij frontendtaken | build stap 4 en 7; ui-route |
| 11 | Kleine punten | DoR = validatie van `task-brief`, met de punten erbij; `memory-check` ook voor de gate-runner (ook op de merge-sha), de featuretest en de UI-gates; merge vaststellen met `gh pr view --json state` = `MERGED`; rapportnamen en schema met vaste koppen (`#AC-1`) zodat de Feature Brief en conformity-check naar bestaande bestanden verwijzen | build stap 5 en 10; test stap 7; feature stap 3 en 8; ui-route stap 4; `local-files` |
| 12 | Losse eindjes | vervolg na GOV-38 (aanvaard, code terug, planwijziging of stoppen met `geblokkeerd`); `taak-merge`: `race` één keer opnieuw, `al_gemerged` als `gemerged`, push `mislukt` → GOV-37; "Herstel feature n" gekoppeld aan het epic (C3); route naar GOV-47; sessie in een worktree alleen als terugval met akkoord; ACT-30.6/30.7 voor de tweede feature door AGT-32, featurebranch zonder checkout in de hoofdworktree | escalation; review stap 12; feature stap 9; parallel stap 5 en noot; SKILL (Boundaries) |
| 13 | Rondes (H3) | AGT-32 telt, de hoofdsessie vraagt | SKILL (Limits); review (Rules); `local-files` |
| 14 | C5, C6 | backendtaak mag het goedgekeurde scherm een beetje aanpassen, met UI-gates en design review als de diff het scherm raakt; Trace eerst testplan zonder Neo's code te lezen, SKIP alleen met verwijzing naar een bestaande groene test | ui-route (Backend task); test stap 2 |
| 15 | Taal | rapporten, commentaar, commit- en mergeberichten Nederlands (`Merge <taakbranch> in <featurebranch>`); bij een overgeslagen securityreview laat de hoofdsessie AGT-32 de Feature Brief en het bericht bijwerken ("securityreview overgeslagen (besluit Carlo)") | SKILL (Language, opdracht punt 6); `local-files`; feature stap 6 |
| + | Aanvulling coördinator | koude start: `git check-ignore` op `.devloop/`; zo niet, `ignore-voorstel` ophalen en Carlo laten kiezen tussen `.gitignore` (commit) en `info/exclude`; de hoofdsessie past niets aan. Hetzelfde voor `.worktrees/` vóór PRC-35 | start-resume (Cold start); parallel stap 6 |
| + | C4 | "geen refspec naar een andere branch" | SKILL (Boundaries) |
| + | H4, H5 | uitkomstwaarden van het Jira-sjabloon; vaste reden "niet hersteld: maximum van 2 herstelrondes bereikt" | review (Rules, stap 7) |

**Afstemming met andere schrijvers (niet door mij aan te passen):**
- `task-brief` noemt nog `task-brief.md`; deze skill bewaart per ronde `task-brief-r<n>.md`.
- `status-report` zegt in het bericht bij Klaar voor merge vast "Securityreview geslaagd". Bij een overgeslagen review moet dat "overgeslagen (besluit Carlo)" zijn (feature stap 6). Het verwijst naar `<rapport>`: de namen staan nu in `local-files`.
- `pr-lifecycle` zegt nog dat `review-poll` standaard zelf het verzoek plaatst, dat `parts=<n>` niet wordt geaccepteerd, en "never a refspec". Dat moet volgens H1 en C4 anders.
- `jira-taakstroom`:
  - Het maakt de featurebranch met `git switch -c`. Voor een tweede feature (PRC-35) mag de featurebranch niet in de hoofdworktree worden uitgecheckt (parallel stap 5).
  - Het zegt nog dat de plek van de statustabel open is; volgens H2 is dat `.devloop/jira.json`.
  - Het sjabloon "Reviewverzoek" mist comment-id en tijdstip (H1).
- `conformity-check` noemt nog een "feature"-variant in Trace mode (ACT-34.3) en het pad van het oordeel zonder naam. Deze skill geeft `_feature/atlas-oordeel-r<n>.md`.

## Tweede herstelronde (na de hertoets)

Verwerkt volgens H9-H22.

| Punt | Verwerkt | Waar |
| --- | --- | --- |
| B2, H9 | Routeringsregel 2 kijkt naar taken op Klaar voor merge; het epic blijft In Progress. Een open "Herstel feature n" (In Progress of Tests) gaat vóór | SKILL (Routing, regel 2) |
| B3, H10 | Rondes van de feature-PR per bron, via het eerste comment `Bron: …`. Securityreview: max. 2. Featuretest, Atlas, CI, conflict en Carlo samen: max. 3. Geen tweede hersteltaak voor dezelfde bron zolang er één open is | SKILL (Limits); review (Rules, stap 8); feature stap 6 en 9 |
| B4, H11 | Inbox-items schrijft AGT-32 en de hoofdsessie levert de aanbevolen keuze. Het vragenpakket schrijft de hoofdsessie zelf | SKILL (Who does what); escalation (Inbox item) |
| B5, H12 | Backendtaak na GOV-48: `ui_impact: none`, of `minor` met "na akkoord frontend". Geen tweede frontendroute; wel `impeccable`, UI-gates en design review | SKILL (Routing, regel 4); build stap 7; ui-route (Backend task) |
| B6, H13 | Twee tellers: het rondenummer loopt altijd op en `gates-r<n>` wordt nooit overschreven; de grensteller begint na GOV-37 opnieuw | `local-files` (Round); SKILL (Limits); build stap 10 |
| B7 | Na de securityreview en de CI werkt AGT-32 de Feature Brief altijd bij, vóór Klaar voor merge | feature stap 7-8 |
| B8, H18, H19 | De featurebranch wordt gemaakt zonder checkout en alleen voor ACT-34.10 en de featuretest uitgecheckt; daarna weer de base branch. Een bestaande branch wordt uitgecheckt, nooit opnieuw gemaakt. In parallel is de uitzondering weg | start-resume (ACT-30.7); feature (intro, stap 2-3); parallel stap 5 |
| B12, H20 | PR-tekst: "Securityreview overgeslagen (besluit Carlo)". Bericht aan Carlo: "Securityreview overgeslagen op jouw besluit" | feature stap 7-8 |
| B13, H22 | "Carlo's rule" en "pilot" zijn weg; plaatshouders in het Engels | build stap 4; SKILL (Start, modes); start-resume |
| B14, H21 | `taak-merge` met `--bericht` (Nederlands, met trailers); `gh pr view --json state,mergeable,mergeStateStatus`; overal `.devloop/<epic>/<taak>/`; "hersteltaak" in plaats van "repair" | review stap 12; feature stap 8; alle bestanden |
| B15, H15 | `APP_SLUG` komt uit `app_slug` in `.devloop/jira.json`; bij de eerste koude start vraagt de hoofdsessie het aan Carlo | SKILL (opdracht punt 2); start-resume (Cold start); `local-files` |
| B16, H16 | Ready-goedkeuring als Jira-comment (AGT-32) en met `decision-log`; de brief blijft letterlijk | build stap 6 |
| B17, H17 | Ontbreekt een verplicht kopveld in een lokaal rapport: ONVOLLEDIG, één keer opnieuw vragen, daarna GOV-37 (a) | `local-files` (Schema) |
| Aanvulling conformity-check | `_feature/conformiteit-r<n>.md` in de namentabel; verplichte kopvelden: verwijzing naar "Report header" in `conformity-check`; feature stap 7 zegt nu letterlijk: Feature Brief altijd bijwerken na securityreview en CI, vóór Klaar voor merge (gelijk aan status-report) | `local-files` (Names, Schema); feature stap 7 |
| O63, H14 | Direct Neo-diep na twee mislukte fixpogingen of bij een onduidelijke oorzaak; GOV-46 alleen boven de modelgrens | build stap 9; rij O63 rechtgezet |

De kern is 8.258 bytes, iets boven de ~8 KB.

**Korte hertoets S2-S4 met versie 3**
- **S2 (test gezakt).** Elke nieuwe bouwpoging krijgt een hoger rondenummer: `task-brief-r2.md`, `gates-r2/` naast `gates-r1/`, trailer `Ronde: 2` (`local-files` Round; build stap 10). Bij ronde 3 bouwt Neo-diep (build stap 4). Na drie keer zakken volgt GOV-37. Bij een extra ronde begint de grensteller opnieuw, maar het volgende rondenummer is r4 (SKILL Limits). Stopt Neo na twee fixpogingen, dan volgt direct Neo-diep, zonder GOV-46 (build stap 9).
- **S3 (review met P1).** Als in S3, met de taak-merge `--bericht "Merge <taakbranch> in <featurebranch>"` met trailers (review stap 12). Voor een feature-PR telt alleen `Bron: securityreview` voor de 2 rondes (review Rules).
- **S4 (Klaar voor merge).**
  1. AGT-32 checkt de featurebranch uit voor de merge van main en de featuretest, en daarna weer de base branch (feature intro, stap 2-3).
  2. Na de securityreview en de groene CI werkt AGT-32 altijd de Feature Brief bij (feature stap 7).
  3. Daarna zet AGT-32 de taken op Klaar voor merge; het epic blijft In Progress (feature stap 8).
  4. Bij een volgende run (routeringsregel 2):
     - Staat er een open "Herstel feature n", bijvoorbeeld `Bron: conflict`, dan gaat die vóór.
     - Anders kijkt AGT-32 met `gh pr view --json state,mergeable,mergeStateStatus`: bij `MERGED` volgt ACT-34.9.

**Nog af te stemmen met andere schrijvers:**
- `jira-taakstroom` voor H9, H10, H15 en H18.
- `status-report` voor H11 en H20.
- `task-brief` (`task-brief-r<n>.md`, H12).

## Open vragen voor Carlo

Geen. De twee vragen uit versie 1 zijn beslist: Neo-diep bij de derde poging (C1) en wie het reviewverzoek plaatst (H1).

## Mijn lezing waar het model zwijgt (ter controle)
- `gh_fout` uit `review-poll` behandelt de skill als GitHub onbereikbaar: label blijft, wachten, melden, opnieuw pollen; de tweede keer GOV-37 (a). Dit is naar analogie van ASM-221.
- Hervatten breekt naast een rebase ook een onvoltooide merge af.
- Verwachte branch en verwachte commits na elke stap.
- De voorrang in de routering. Het model ordent alleen: eerst bouwen, dan testen.
- Na GOV-38 "planwijziging" of "stoppen" krijgt de taak `geblokkeerd` met een vaste reden, en de loop gaat door met andere taken.
- GOV-47: een securitybevinding die open blijft. Bij akkoord telt de review als "overgeslagen" met die reden.
- `race` twee keer bij `taak-merge` → GOV-37.
- Rondes van een feature-PR worden apart geteld: hersteltaken uit de review van de feature-PR (max. 2) los van die uit featuretest, Atlas, CI of Carlo (X5, 3). Beide zijn "Herstel feature n" aan het epic; AGT-32 onderscheidt ze op de bron in de beschrijving.
- Een backendtaak die het scherm raakt, krijgt UI-gates en een design review (C5 zegt "de design review van Trace vangt afwijkingen").

## Gedragstoets (werkregel 7b punt 4): vier scenario's, opnieuw doorlopen met versie 2

Regelverwijzingen: `SKILL` = SKILL.md, verder het bestand in `references/`.

### S1 Koude start zonder werk
Opzet: Carlo zegt "start de loop" in stap-modus; in Jira staat niets op In Progress en geen epic in To Do.
1. GOV-32 is gegeven (SKILL r.24).
2. Ignore-controle: `git check-ignore -q .devloop/`. Wordt `.devloop/` niet genegeerd, dan `ignore-voorstel` en de keuze aan Carlo (`.gitignore` of `info/exclude`); niets start tot dat geregeld is (start-resume r.4).
3. De backlog-manager krijgt `.devloop/jira.json`, de projectsleutel en `APP_SLUG` mee (SKILL r.42). De eerste keer maakt hij de tabel aan (`local-files` r.4).
4. Zoeken in de volgorde van het model (start-resume r.8-10): niets op Carlo, niets zonder toewijzing, geen epic in To Do.
5. Melding "niets te doen" in het Nederlands; stoppen; in stap-modus hoogstens 10 regels (start-resume r.10; SKILL r.10, r.25).
6. Variant: Jira antwoordt niet → wachten, melden, opnieuw; na 2 pogingen GOV-37 (start-resume r.18; SKILL r.65).

Verwacht: geen branch, geen commit, geen andere subagent dan de backlog-manager.

### S2 Een taak haalt de test niet
Opzet: taak A staat op Tests, ronde 1.
1. Routering regel 5: Tests → PRC-32 (SKILL r.34).
2. `memory-check`; de backlog-manager checkt de branch van A uit (test r.5).
3. Trace schrijft eerst het testplan uit de criteria zonder de code van Neo te lezen, daarna code en tests. Uitkomst FAIL in `testrapport-r1.md` (test r.6; `local-files` r.16).
4. A gaat naar In Progress met commentaar "wat faalt, ronde 1". Trace gaat door met de volgende taak in Tests (test r.7).
5. Geen taken meer in Tests. Routering regel 4: A In Progress → PRC-31 (SKILL r.33).
6. Bouw ronde 2 (build r.5-22):
   - De taakbranch bestaat al en wordt uitgecheckt.
   - `jira-taak-r2.md` en `task-brief-r2.md`; velden en DoR controleren.
   - Neo bouwt en commit met de trailers `Jira`, `Stap`, `Ronde: 2`.
   - `memory-check` en gate-runner, dan Tests.
7. Zakt A weer: ronde 3. De taakplanner moet `neo-diep` kiezen, anders gaat de brief terug (build r.13, C1).
8. Zakt A een derde keer: GOV-37 met samenvatting en aanbevolen keuze. Bij een extra ronde begint de teller opnieuw en bouwt Neo-diep (test r.7; SKILL r.58; escalation r.7).

Verwacht: geen PR en geen review zolang A zakt. De teller komt van de backlog-manager.

### S3 Een review met P1
Opzet: taak B (geen risicotaak) heeft een taak-PR, In Review, nog geen review voor deze head.
1. Routering regel 6: In Review zonder verzoek → ACT-33.15 (SKILL r.35).
2. X15: geen `review-bezig` in het project (review r.12).
3. De backlog-manager plaatst `@ck-sentinel code review`, zet het label en het verzoekcommentaar, en geeft id en tijdstip terug (review r.13).
4. De poll-subagent pollt op de achtergrond met `--verzoek-id` en `--eerste-verzoek` (review r.14). Intussen test Trace taak C (review r.15).
5. Uitslag `changes`: normaliseren (P1, geen open vragen), label weg, Jira "afgekeurd" (review r.25, r.29; review Rules).
6. X2: 0 rondes → triage; P1 gaat altijd mee in het herstel (review r.31).
7. De backlog-manager maakt "Herstel 1", gekoppeld `Herstel` aan B. B blijft In Review met `geblokkeerd` (review r.32).
8. Herstel 1 loopt door PRC-31 op de branch van B (build r.6), daarna PRC-32. De push gaat naar de bestaande PR (test r.13). Dan een nieuw verzoek (review r.3, r.12-14).
9. Uitslag `approved`:
   - Jira "geslaagd" (review r.33); geen risicotaak (review r.34).
   - `review-geslaagd` op B; Herstel 1 Done (review r.35).
   - `taak-merge` → `gemerged`; opvolgers worden vrijgegeven (review r.36-37).
10. Variant: na 2 rondes nog een P1 → GOV-37 (b). Extra ronde met Neo-diep, stoppen, of het securityrisico houden via GOV-47 (review r.31; escalation r.9, r.15).

Verwacht: nooit twee verzoeken; een P1 wordt nooit overgeslagen.

### S4 Een feature gaat naar Klaar voor merge
Opzet: alle taken van epic E (zonder hersteltaken) hebben `review-geslaagd`.
1. Routering regel 3 → PRC-34 (SKILL r.32).
2. Main mergen in de featurebranch met het bericht `Merge main in <featurebranch>`, dan pushen (feature r.6).
3. `memory-check` en de featuretest door Trace, met `_feature/featuretest-r1.md` en design-drift (feature r.7).
4. Atlas (Atlas mode) geeft "aanvaardbaar" (feature r.8).
5. Feature-PR, niet als draft, met de Feature Brief; verwijzingen naar bestaande rapportkoppen (feature r.9; `local-files` r.24).
6. Securityreview via PRC-33, label op het epic, uitkomst `approved` (feature r.10; review r.35).
7. CI groen. Taken op Klaar voor merge en een melding aan Carlo (feature r.11-12).
8. In de begeleide modus pakt de loop meteen de volgende onafhankelijke feature (SKILL r.25; feature r.12).
9. Bij een volgende run is de PR `state: MERGED` → Done en opruimen (routering regel 2: SKILL r.31; feature r.13).

Varianten:
- Securityreview overgeslagen via GOV-37 (d): de Feature Brief en het bericht worden eerst bijgewerkt (feature r.10).
- CI rood: "Herstel feature n" aan het epic; na 3 keer GOV-37 (feature r.15).

## Wat ik niet kon toetsen
- De agents backlog-manager (AGT-32) en poll-subagent (AGT-33) bestaan nog niet (stap 9). `jira-taakstroom`, `pr-lifecycle`, `task-brief`, `status-report` en `conformity-check` worden door anderen bijgewerkt; zie "Afstemming".
- Pollen op de achtergrond: een achtergrondcommando van meer dan 3 uur in een subagent, en de terugmelding als taakmelding, zijn niet beproefd.
- De werkmiddelen `memory-check`, `ui-gates`, `pause-and-stop` en `notify` bestaan nog niet.
- Of subagents in `.worktrees/` betrouwbaar werken (OPEN-229, proef stap 13). Of de featurebranch in het branchpatroon van de pilot past.
- Of `skill-router` de regel `Skills:` oppakt.
- Het naspelen van de scenario's zelf: dat doet de onafhankelijke controleur.
