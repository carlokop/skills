# Gelijkheidsrapport doorvoerstap 8, groep verdict-brief (2026-12-15)

**Skills:** `verdict-normalization`, `task-brief`, `conformity-check` en `status-report` in `agents/devloop/skills/`.
**Getoetst tegen:** register 0.10 (skillrijen r.253, 254, 259 en 261; ACT-31.3, 32.4, 32.5, 33.4, 33.11, 34.3, 34.5, 34.6 en 34.8; ROL-20, 23, 28; ASM-223, 227, 231, 232), PRC-31..34 en PRC-36, ADR-007 (besluit 5, S1, S2, S8, aanvulling 2026-12-15), de doorvoerlijst (stap 8 en werkregel 7b), de feitencontrole van 2026-12-14, de proef Jira en `TERMS.md`.
**Werkwijze:** eerst per oude skill de lijst met regels gemaakt (de tabellen hieronder), daarna de skill herschreven (Engels, ingekort, met dezelfde logica). Wat Carlo leest blijft letterlijk Nederlands. Elke skill zegt uitdrukkelijk dat de uitvoer voor Carlo, Jira en GitHub Nederlands is.
**Onafhankelijke toets (werkregel 7b, stap 3):** gedaan door een lichte controleur in opdracht van de hoofdsessie; de uitkomst is verwerkt in de herstelronde hieronder.

Statussen: `gelijk` · `anders verwoord` · `gewijzigd door het model` (met bron) · `vervallen door het model` (met bron) · `naar references/` · `weggevallen` (komt niet voor).

## 1. verdict-normalization

| Oude regel | Status |
|---|---|
| Beschrijving: één G-06-verdict uit de rapporten van Sentinel, Trace, simplicity-guard en de design review | gewijzigd door het model: alleen de uitkomst van de cloud-Sentinel (register r.253, invoer; ACT-33.4) |
| Status "concept in staging", verwijzing naar P2-n | anders verwoord (zonder herkomst) |
| Hoofdsessie leest velden en past de tabel toe, oordeelt niet; geen test op "twijfel" | gelijk |
| Onduidelijk rapport of ontbrekend verplicht veld = ONVOLLEDIG | gelijk ("een veld dat je niet mechanisch kunt lezen") |
| Invoer: rapportbestanden en simplicity-guard uit de event-log, met hash-controle | gewijzigd door het model: marker en tekst van de uitkomst via review-poll; geldige marker = bot, na het verzoek, type, sha = head (ADR-007 §F1, ACT-33.2). Event-log en hash-controle vervallen (register: geen state.json of event-log, B-200 C25) |
| Nooit de redenering van de bouwer | gelijk |
| Sentinel-tabel met vier besluiten (GOEDGEKEURD, WIJZIGINGEN GEVRAAGD, OPMERKINGEN, ONVOLLEDIG) en zeven rijen | gewijzigd door het model: het verdict komt uit de marker (`approved`, `changes`, `incomplete`); een skip met de vorige marker `approved` telt als geslaagd; `too_big` gaat naar GOV-37 (d) (register r.253, validatie; PRC-33 X0, X1, X17) |
| GOEDGEKEURD met P2/P3 = APPROVE_WITH_REMARKS, carry-over | gewijzigd door het model: P2/P3 gaan naar review-triage (register r.253; PRC-33 X2) |
| WIJZIGINGEN GEVRAAGD (P0/P1) = herstelronde | gewijzigd door het model: P0/P1 gaan altijd mee in het herstel (PRC-33 X2, ACT-33.5) |
| OPMERKINGEN met P0/P1: security naar GOV-47, anders één keer opnieuw reviewen | vervallen door het model: het verdict `changes` volgt al uit critical of high (ADR-007, `verdict.ts`). De regel "een open securityrisico accepteert de hoofdsessie niet: GOV-47" blijft (sectie Security review) |
| OPMERKINGEN met mislukte `ci`: herstel na onderscheid storing of code | vervallen door het model: Sentinel ziet geen CI (ADR-007); de CI loopt via de gate-runner en ACT-34.11 |
| Een open ontwerpvraag gaat naar Atlas, de taak wacht | gewijzigd door het model: "Open vragen" worden gesplitst, ontwerp en gewijzigde regel- of ontwerpbestanden gaan naar Atlas (ACT-33.11, PRC-33 X8) |
| Een open specvraag gaat via de vraagroute van `question-pack` | gewijzigd door het model: naar Socrates via de vragenstroom, label `geblokkeerd`, daarna X19 (ACT-33.16) |
| Een niet uitgevoerde controle of ONVOLLEDIG: één keer opnieuw, daarna GOV-37 | gewijzigd door het model: zo ook bij `incomplete` of zonder geldige marker; de escalatie is GOV-37 (a) (PRC-33 X0, ACT-33.3) |
| Velden `hoogste_ernst`, `ci`, `ontwerpvragen`, `specvragen` en `niet_uitgevoerde_controles` | vervallen door het model: rapportformat van de lokale Sentinel; de cloud levert marker, ernst en Open vragen (ADR-007) |
| "Niet zelf uitgevoerd, uitslag gate-runner" is geen niet uitgevoerde controle | gewijzigd door het model: vaste beperkingen zijn notities en blokkeren niet (ADR-007 besluit 5, S8) |
| Volgorde bij meerdere punten: ONVOLLEDIG, ci, ontwerp- of specvraag, ernst; de eerste die past beslist; de rest in de samenvatting | anders verwoord: ONVOLLEDIG, dan Open vragen, dan bevindingen (volgorde PRC-33 X0, X8, X2); `ci` vervalt (zie boven) |
| Zonder de velden kan het niet mechanisch: ONVOLLEDIG | gelijk (geen geldige marker = ONVOLLEDIG) |
| Trace-tabel: PASS, FAIL, "niet getest" = FAIL | vervallen door het model (invoer alleen AGT-34, register r.253). De testuitslag beslist PRC-32 X2; "niet getest is niet geslaagd" staat in `verification-before-completion` r.18 |
| Design review: PASS = APPROVE, FAIL = herstel, hoogstens 3 rondes UI-route | vervallen door het model hier: PRC-36 X2 (3 keer, daarna GOV-37) |
| simplicity-guard-tabel (taak, testplan, plan) | vervallen door het model (register r.253: "simplicity-guard-rijen vervallen"; ROL-21 alleen plan-modus) |
| Taakverdict = het strengste van de toetsers; elke toetser verantwoordelijk (ASM-207) | vervallen door het model: één uitkomst per review; samenvoegen (ACT-24.5) vervallen (CHG-208) |
| Bevinding zonder bestand:regel, testnaam of log = ONVOLLEDIG | vervallen door het model: ONVOLLEDIG is strikt gedefinieerd als `incomplete` of geen geldige marker (register r.253, validatie; ADR-007 besluit 5). Een ontbrekend bewijs bij een bevinding maakt de uitkomst dus niet meer onbruikbaar |
| Herhaalde review na ONVOLLEDIG telt niet als herstelronde | gelijk (de teller telt hersteltaken, ASM-223) |
| Security-reviewer: één aanroep, dezelfde tabel | gewijzigd door het model: type `security`, na een geslaagde codereview (ASM-233); dezelfde tabellen |
| Uitvoer: één blok in de event-log en in het inbox-item | gewijzigd door het model: één blok voor de backlog-manager en het inbox-item; het Jira-commentaar volgt het ene sjabloon "Reviewuitkomst" in `jira-taakstroom` (ACT-33.9, ACT-33.17; besluit H4) |
| Crash of time-out van een toetser = storing, herplan, geen herstelronde | gewijzigd door het model: fout = één nieuw verzoek, daarna GOV-37 (a); nooit een herstelronde (PRC-33 X1, X16) |

**Nieuw uit het model:**
- Ernst: critical = P0, high = P1, medium = P2, low en info = P3 (register r.253; ADR-007 besluit 5).
- Hoogstens 2 herstelrondes per PR; daarna P2/P3 overslaan met de vaste reden "niet hersteld: maximum van 2 herstelrondes bereikt" (besluit H5) en P0/P1 naar GOV-37 (b) (register r.253; PRC-33 X2).
- De teller is het aantal hersteltaken met de koppeling "herstel van" en begint opnieuw na GOV-37 (ASM-223; PRC-33).
- Notities en gaten: vaste beperkingen zijn notities en gaan altijd mee naar Jira; gaten geven `incomplete` (ADR-007 besluit 5, S8). Zolang Sentinel geen aparte gaten meldt, is elke beperking een notitie.
- Aantal delen en hun grenzen gaan mee naar Jira (ADR-007 S7; register r.253).
- Een afwijking van een criterium die Socrates bevestigt, wordt een bevinding die altijd hersteld wordt (PRC-33 ACT-33.16, opmerking bij het diagram).
- Skip met de vorige marker `approved` telt als geslaagd; met een vorige marker die niet `approved` is, als ONVOLLEDIG (register r.253; PRC-33 X1).

**Grootte:** oud 6.850 bytes, nieuw 4.662 bytes. **Beschrijving:** oud 315 tekens, nieuw 188.

## 2. task-brief

| Oude regel | Status |
|---|---|
| Doel: één brief zonder het gesprek; verwijst, herhaalt niet; voegt alleen toe wat de bouw nodig heeft | gelijk (Jira-taak in plaats van taakbestand) |
| De planner wijzigt het taakbestand niet | gewijzigd door het model: wijzigt niets in Jira of de repo (alleen AGT-32 schrijft in Jira, register Jira) |
| Aflevering als eindbericht; de hoofdsessie bewaart hem letterlijk als `task-brief.md`; geen Write | gewijzigd door het model: plek `.devloop/<epic>/<taak>/`, lokaal en buiten git (ACT-31.3; register `.devloop/`) |
| Invoer: taakbestand en `plan-uittreksel.md` | gewijzigd door het model: Jira-taak via AGT-32, subtaken als checklist, eerder commentaar, plan-uittreksel (register r.254; ACT-31.3; ASM-227) |
| Inhoud van het uittreksel (werkpakket, plansecties, regelbestanden, conventiebestand, eisen, NFR's en ADR's, pakketlijst met versies) | gelijk; het pilotvoorbeeld F1-001 is weggelaten als herkomst |
| Geen Bash, geen versies opzoeken; wat niet in het uittreksel staat, staat niet in de brief | gelijk |
| Verder: bestaande code en carry-over | gelijk |
| Stap 1: omvang van één sessie en elk criterium testbaar, anders stoppen en teruggeven; nooit zelf kleiner of groter maken | gelijk; aangevuld met de schatting `omvang`, boven ~400 regels alleen een signaal (besluit C2) |
| Stap 1: de hoofdsessie stuurt de taak naar Loop 1 of Atlas | anders verwoord: terug naar Atlas (Loop 1) (register r.254, validatie; besluit C2) |
| Stap 2: criteria met eis-ID, AC-n; een criterium zonder meetbaar resultaat is een vraag | gelijk |
| Stap 2: afleiding uit "Klaar als"; de eerste zin zei "de gebruiker of Atlas bevestigt" | anders verwoord: de oude skill sprak zichzelf hier tegen; de latere zin ("in beide gevallen de gebruiker, niet Atlas") is gevolgd |
| Stap 2: "geen AC" met alleen NFR's en ADR's: criteria voorstellen, goedkeuring vóór de bouw | gelijk |
| Stap 2: beide gevallen samen, "voorgesteld" apart gemarkeerd | gelijk |
| Stap 2: de gebruiker bevestigt, niet Atlas; niet Ready; `goedkeuring_gebruiker: open`; alleen de hoofdsessie vult de goedkeuring in | gelijk |
| Stap 3: verwachte bestanden en `stack`; één stack per taak, tenzij het contract wijzigt; `overig` zonder stack-skill | gelijk |
| Stap 4: `ui_impact` uit de paginabrief | gelijk |
| Stap 4: UI zonder goedgekeurd design system: Blocked, geen brief | gewijzigd door het model: of er een ontwerp is, toetst de hoofdsessie (PRC-36 X1, ACT-36.8, ACT-36.1, label `geblokkeerd`); de status Blocked bestaat niet meer |
| Stap 5: risico-triggers met `risk-triggers` | gelijk |
| Stap 5: een trigger geeft één securityaanroep per taak en een Atlas-conformiteitstoets per taak | gewijzigd door het model: securityreview na de codereview (ACT-33.14, ASM-233); de conformiteit stelt Trace voor elke taak vast (ACT-32.4) |
| Stap 5: risico-triggers zijn "de zes van 04 §3" | anders verwoord ("within the six" in de validatie; verwijzing naar 04 weg als herkomst) |
| Stap 5: contractwijziging en nieuwe dependency = planwijziging (GOV-38), behalve de pakketlijst; letterlijk overnemen; stoppen als de lijst ontbreekt; `open` tot goedkeuring | gelijk |
| Stap 5: één eigenaar: de hoofdsessie levert de lijst met versies uit plan of conventiebestand; zelf opgezochte versies als voorstel gemarkeerd | gelijk (in de eerste versie weggevallen, in de herstelronde teruggezet) |
| Stap 6: de gevallen komen uit de definities van Neo en Neo-licht, niet uit 04 §3 | anders verwoord (herkomst weggelaten; de gevallen zelf staan er) |
| Stap 6: neo-licht alleen mechanisch, met voorbeeld en controlecommando | gelijk |
| Stap 6: neo-diep in de vijf gevallen, binnen de modelgrens; een andere reden is GOV-46 | gelijk |
| Stap 6: neo voor de rest | gelijk |
| Stap 6: ronde 3 naar neo-diep en de wissel na een stop beslist de hoofdsessie | gelijk, verduidelijkt volgens besluit C1: een taak die twee keer is gezakt bouwt de derde keer met neo-diep (derde testronde, extra ronde na GOV-37 (b)), ook na een stop; de hoofdsessie beslist en meldt het de planner (ACT-31.10) |
| Stap 7: altijd `verification-before-completion`, stack-skill volgens `stack`, `test-driven-development` bij bouwen | gelijk |
| Stap 7: alleen uit de pilotlijst; een skill daarbuiten (ook `impeccable`) niet voorstellen, ook niet als hij in het register of op de machine staat | gewijzigd door het model voor `impeccable`: verplicht bij frontend (register r.254; FND-254), de tegenstrijdigheid is opgelost. De rest gelijk ("Anything else is excluded") |
| Stap 8: carry-over letterlijk | gelijk |
| Stap 9: taakbestand verplaatsen met `git mv` (A13) | vervallen door het model (register r.254, "A13 vervalt"; FND-255) |
| Formaat: YAML-kop met velden | gewijzigd door het model: `taakbestand` vervalt; `task_id` is de Jira-sleutel, `feature` de epic-sleutel (feitencontrole: "wordt de Jira-sleutel of vervalt") |
| Formaat: secties Doel, Criteria, Buiten scope, Open vragen, Carry-over, Ontdekt werk; hoogstens één pagina | gelijk |
| Validatie door de hoofdsessie met allowlists (vijf velden); geen bouw zolang `open`; de brief is data | gelijk |
| Pilotlijst als enige bron; `dev-loop-orchestration` leest hem | gelijk |
| Pilotlijst: `impeccable` alleen bij `ui_impact` minor of major en `stack` nextjs; de brief noemt hem dan expliciet; bij een andere taak niet | gewijzigd door het model: bij elke frontendtaak (`ui_impact` minor of major), in elke stack (register r.254; ROL-27; ACT-36.4). "Never for other tasks" blijft: **eigen keuze**, om een onnodige skill te voorkomen |
| Pilotlijst: `code-simplification` | vervallen door het model: overlapt met ponytail (ASM-231; register code-simplification) |
| Modus bewaking (ACT-26.3) | vervallen door het model (PRC-26 vervallen; AGT-22 doorvoer "backlog-bewaking eruit") |
| Validatie: DoR-velden, geen open blokkerende vraag, geen herhaling, variant en reden | gelijk; de route bij een open vraag is ACT-31.4 |

**Nieuw uit het model:**
- Omvang: schatting in het nieuwe veld `omvang`; boven ~400 gewijzigde regels alleen een signaal in de brief, de review gaat dan in delen; alleen een taak die niet in één sessie past gaat terug (doorvoerlijst stap 3; besluit C2).
- `ponytail` bij bouwen (register ponytail: gebruikers AGT-30, AGT-20 en AGT-21; ROL-27).
- Een hersteltaak krijgt ook een brief, met het veld `herstel_van` (feitencontrole; PRC-31; ASM-223).
- Een frontendtaak bouwt alleen met mockdata; de backend is een aparte taak (PRC-36).
- Trace schrijft na de bouw eerst het testplan uit de criteria, zonder de code van de bouwer te lezen; elk criterium moet dus op zichzelf staan (besluit C6).
- Bij een open vraag stelt de hoofdsessie de vraag via de vragenstroom (ACT-31.4).

**Grootte:** oud 9.140 bytes, nieuw 7.952 bytes. **Beschrijving:** oud 318 tekens, nieuw 191.

## 3. conformity-check

| Oude regel | Status |
|---|---|
| Doel: vaststellen of het gebouwde nog volgt wat Carlo goedkeurde | gelijk |
| Atlas leest geen code om te reviewen; alleen de code die een gemelde afwijking noemt | gelijk (Atlas-modus stap 2) |
| Invoer 1: taakbrief (bij een feature: de briefs) | gewijzigd door het model: per modus (register r.259, invoer) |
| Invoer 2: plansecties uit de basis met `git show`, basis-sha en hashes in het uittreksel, niet uit de werkmap | gelijk; basis-sha staat in het epic (ASM-229) |
| Invoer 3: design-drift-rapport van Sentinel uit het reviewrapport | gewijzigd door het model: de eigen design-drift van Trace (ACT-32.4, ACT-34.3); de Open vragen van de review (ACT-33.11) |
| Invoer 3: ontbreekt het rapport, stop en vraag eerst de review (eerst feature-review, dan Atlas) | gewijzigd door het model: Trace levert de design-drift, zodat de skill niet meer op de review wacht (FND-269); volgorde feature: featuretest, Atlas, feature-PR, securityreview (PRC-34). Ontbrekende invoer blijft "stop en vraag de hoofdsessie" |
| Invoer 4: niet de redenering van de bouwer | gelijk |
| Niveau taak alleen bij een trigger | gewijzigd door het model: Trace toetst elke taak (ACT-32.4); Atlas alleen bij een afwijking of twijfel (PRC-32 X3) |
| Niveau feature altijd, na de feature-review; bij afkeuring pas na herstel | gewijzigd door het model: altijd, na de featuretest en vóór de feature-PR (PRC-34 ACT-34.3, ACT-34.5) |
| Stap 1: per melding afwijking, codefout of gat in het plan; alleen de genoemde code lezen | gelijk (Atlas-modus stap 2) |
| Stap 2: per werkpakket de verwachte onderdelen | gelijk (Trace-modus stap 2) |
| Stap 3: verdicten CONFORM, DEVIATION_MINOR, DEVIATION_MAJOR, PLAN_GAP | gewijzigd door het model: Trace conform of afwijking; Atlas aanvaardbaar, code terug of GOV-38 (register r.259, uitvoer; PRC-32 X4). MINOR = aanvaardbaar; MAJOR en PLAN_GAP = GOV-38; codefout = code terug |
| MAJOR en PLAN_GAP: de taak stopt, de gebruiker beslist | gelijk (GOV-38) |
| Stap 4: elke bevinding verwijst naar een plansectie | gelijk |
| Uitvoer `atlas-verdict-r<n>.md` onder `docs/architecture/verdicts/` | gewijzigd door het model: bij de lokale rapporten, buiten git (`.devloop/<epic>/<taak>/`), met een samenvatting in Jira via AGT-32 (register r.259; FND-268) |
| Inhoud: niveau, taak, verdict, plansectie, herkomst, opties en advies bij MAJOR of PLAN_GAP | gelijk; het verdictbestand is Nederlands (TERMS.md: lokale rapportbestanden zijn Nederlands) |
| Een besluit over het plan neemt Atlas niet | gelijk |
| Grens: Atlas heeft Write, Edit en Bash; in deze toets schrijft hij alleen het verdictbestand | gelijk (zonder de herkomst) |
| Geen code-review, geen plan wijzigen, geen taken maken | gelijk |
| Vragen over de bedoeling van een eis gaan naar Socrates via de aanroeper | gelijk |
| Ontwerpwijziging alleen melden; in de loop geen wijzigingsverzoek of ADR (padcontrole) | gewijzigd door het model: padhook vervallen (B-202); de regel blijft; na aanvaarding bij GOV-38 volgt een wijzigingsverzoek buiten de loop (register r.259; GOV-38) |
| Validatie: plansectie, geen codebevindingen buiten het rapport, gebruiker beslist bij MAJOR of PLAN_GAP | gelijk (bronnen: Trace, review, triage) |

**Nieuw uit het model:**
- Trace-modus: na de tests stelt Trace alleen "conform" vast; elke afwijking of twijfel gaat naar Atlas (ACT-32.4; ROL-28; RACI: "ROL-28 alleen conform; elke afwijking ROL-04").
- Trace deelt niet in (register r.259, validatie).
- Eigen design-drift met de testmappen uitgesloten en de pakketten in alle manifesten (ACT-32.4).
- Een pakket of project dat Trace zelf toevoegde, gaat naar Atlas (register r.259; FND-267).
- Conform: Jira-commentaar via AGT-32; bij de feature op het epic (ACT-32.4, ACT-34.3).
- Atlas-modus met drie ingangen: na Trace (ACT-32.5), Open vragen of een ontwerpkwestie uit de review (ACT-33.11) en de feature (ACT-34.5).
- Route bij een afwijking: code terug geeft In Progress (PRC-32 X4) of een hersteltaak (PRC-33 X9, PRC-34 X3); GOV-38 stopt de taak.

**Grootte:** oud 3.996 bytes, nieuw 4.608 bytes. Licht gegroeid door de nieuwe Trace-modus. **Beschrijving:** oud 357 tekens, nieuw 181.

## 4. status-report

| Oude regel | Status |
|---|---|
| Doel: Carlo ziet in één blik wat er speelt, zonder rapporten | gelijk |
| De hoofdsessie doet het in de pilot; later AGT-25 | gewijzigd door het model: AGT-25 vervallen; ROL-23 bezet door AGT-32 en Jira; AGT-32 schrijft ook de inbox-items, de aanbeveling komt van de hoofdsessie (register r.261, ROL-23) |
| Plek: STATUS.md, inbox en event-log in `.devloop/` van de hoofdcheckout | gewijzigd door het model: STATUS.md en de event-log vervallen; de stand staat in Jira (register r.261; ROL-23); de inbox blijft in `.devloop/` |
| Agents lezen ze niet | gelijk (de inbox) |
| STATUS.md: kop, per feature status, taken, stap, wacht op jou, PR, rondes, kosten; hoogstens 25 regels | vervallen door het model: geen STATUS.md, de stand staat in Jira (register r.261; ROL-23). Een overzicht op verzoek staat niet in het model en is niet opgenomen (besluit H7) |
| Sjabloon inbox-item | gelijk |
| Typen: development starten, batch starten, escalatie, planafwijking, PR klaar, release-go, backlog bijna leeg, vragenpakket, design system, ontwerp goedkeuren, modelkeuze, open securityrisico | gewijzigd door het model: "batch starten" vervalt (GOV-32: daarna geen go per feature, C6); "backlog bijna leeg" vervalt (GOV-44 vervallen, signaal ACT-30.8); "ontwerp goedkeuren" wordt GOV-48 (GOV-39 vervallen); "PR klaar" wordt Klaar voor merge (ACT-34.8). De typenamen blijven gelijk aan het werkmiddel `decision-inbox` |
| "Modelkeuze" omvat ook een lager model voor Sentinel, Atlas of Trace | gelijk ("een reviewer, Atlas of Trace") |
| Eén item per beslissing | gelijk |
| Eén open verzoek tegelijk voor de backlog-drempel | vervallen door het model (GOV-44 vervallen) |
| Alleen 🔴 en echt blokkerend onderbreekt | gelijk |
| Feature Brief: inhoud, hoogstens één pagina, ook in de PR | gelijk |
| Elke bewering eindigt met een verwijzing naar een rapport; alleen uit rapporten | gewijzigd door het model: bronnen zijn Jira-commentaar, reviewuitkomsten en lokale rapporten (register: rapporten lokaal, Jira als geheugen, B-200 C25) |
| Mechanische controle vóór ready: verwijzing en bestaande sectie, anders weg of opvragen; geen tweede lezer | gelijk; het moment is bij het schrijven (ACT-34.6) en na elke bijwerking na de securityreview en de CI, vóór Klaar voor merge; "ready" van de draft-PR vervalt (ADR-008, besluit 8) |
| Meetpunt pilot (verwijzing naar 09-pilot-en-bediening) | vervallen: verwijzing naar een pakket-1-document (besluit H8); het meten hoort bij de pilotrun, niet bij deze skill |
| Validatie: één scherm, geen item zonder aanbeveling, geen bewering zonder verwijzing | gelijk; "één scherm" geldt nu voor het bericht |

**Nieuw uit het model:**
- Bericht bij Klaar voor merge via `notify`, met PR-link (ACT-34.8), met een Nederlands sjabloon: "Securityreview geslaagd" of "Securityreview overgeslagen op jouw besluit" (GOV-37 (d)).
- De Feature Brief wordt na de securityreview en de CI bijgewerkt, vóór Klaar voor merge (PRC-34).
- Wie schrijft: AGT-32 de Feature Brief en het bericht; de aanbeveling komt van de hoofdsessie, nooit van AGT-32 ("geen oordeel", AGT-32).

**Grootte:** oud 2.781 bytes, nieuw 3.363 bytes. Licht gegroeid door de koppeling van de inboxtypen aan de GOV-momenten en het nieuwe bericht. **Beschrijving:** oud 321 tekens, nieuw 147 (tussen aanhalingstekens, geldige YAML).

## Open vragen voor Carlo

Geen. De oude vraag 1 (omvang) is beantwoord met besluit C2. De oude vraag 2 (Impeccable buiten Next.js) vervalt: het model zegt "verplicht bij frontend" zonder stack.

## Signalen voor andere stappen (geen vraag)
- `agents/devloop/agents/task-planner.md` (stap 9) zegt nog "stel nooit `impeccable` voor", noemt het taakbestand, Blocked en de modus bewaking. Dat botst nu met `task-brief`.
- `dev-loop-orchestration` (andere groep) zei bij de eerste versie nog: `impeccable` alleen bij `stack` nextjs.
- Het werkmiddel `decision-inbox` kent de typen "batch starten" en "backlog bijna leeg" nog en noemt STATUS.md. Het staat in staging en valt buiten deze opdracht.
- `ponytail` is nog niet geïnstalleerd (stap 10). Tot die tijd noemt de brief een skill die Neo niet kan laden.
- Zolang Sentinel geen aparte gaten meldt, kan de loop een echt gat in de review niet mechanisch herkennen: elke beperking telt dan als notitie. Dat restrisico volgt uit ADR-007 (het onderscheid ligt in het uitvoerformaat).

## Wat ik niet kon toetsen
- Gedrag in een echte run: de marker met `incomplete`, tellingen, skip en `too_big` (die wijzigingen aan Sentinel draaien nog niet), design-drift van Trace over plugins heen (FND-271), en de plek `.devloop/<epic>/<taak>/` in een klantrepo.
- Of de verwijzingen in de Feature Brief naar Jira-commentaar mechanisch te controleren zijn met de Atlassian-koppeling van AGT-32.

## Herstelronde na onafhankelijke toets (2026-12-15)

Verwerkt volgens de besluiten C1-C6 en H1-H8 en de nieuwe `TERMS.md`:
- **verdict-normalization:** het eigen Jira-sjabloon is weg. De skill verwijst nu naar het ene sjabloon "Reviewuitkomst" in `jira-taakstroom` (H4), met de waarden geslaagd, afgekeurd, onvolledig, overgeslagen, mislukt, tijd op en te groot. Na 2 rondes geldt de vaste reden uit H5. De codes van de Sentinel-wijzigingen zijn vervangen door "zolang Sentinel geen … meldt" (H8). De teller noemt de koppeling `Herstel` en de backlog-manager als teller (H3). Bij F11 (bevinding zonder bewijs) is de onderbouwing hersteld: de regel vervalt omdat ONVOLLEDIG strikt is gedefinieerd, niet omdat review-triage hem afwijst.
- **task-brief:**
  - Omvang volgens C2: boven ~400 regels alleen een signaal; alleen "niet in één sessie" gaat terug naar Atlas (Loop 1).
  - Neo-diep in de derde ronde volgens C1.
  - Impeccable is verplicht bij elke frontendtaak, in elke stack. "Never for other tasks" blijft staan als eigen keuze.
  - "By Carlo's rule" is weg.
  - Trace na de bouw volgens C6: elk criterium moet op zichzelf staan.
  - Na de vergelijking met HEAD is de regel "één eigenaar van de pakketlijst" teruggezet; die was in de eerste versie weggevallen. Ook vier tabelrijen zijn rechtgezet: stap 1, stap 2, stap 5 en stap 6.
- **conformity-check:** het verdictbestand is Nederlands. De uitkomst van Atlas heet "planafwijking (GOV-38)" (TERMS.md). De beschrijving telt nu 181 tekens.
- **status-report:**
  - De beschrijving staat tussen aanhalingstekens.
  - Het "status overview on request" is geschrapt (H7).
  - De inbox-items komen van AGT-32.
  - Het bericht bij Klaar voor merge noemt "Securityreview geslaagd" of "Securityreview overgeslagen op jouw besluit".
  - De Feature Brief wordt bijgewerkt na de securityreview en de CI, vóór Klaar voor merge.
  - De verwijzing naar 09-pilot is weg.

**Bytes na herstel:**

| Skill | Bytes |
|---|---|
| verdict-normalization | 4.662 |
| task-brief | 7.329 |
| conformity-check | 4.076 |
| status-report | 2.947 |

## Tweede herstelronde na de hertoets (2026-12-15)

Verwerkt volgens de besluiten H9-H22:
- **task-brief:**
  - De paden zijn `.devloop/<epic>/<taak>/` (H21); de brief wordt bewaard als `task-brief-r<n>.md`.
  - De goedkeuring van criteria en pakketten zet de hoofdsessie als Jira-comment op de taak en in `docs/besluiten.md` met decision-log; de bewaarde taakbrief blijft letterlijk (H16).
  - Nieuw is de backendtaak na het akkoord op de frontend (GOV-48): `ui_impact: none` als het scherm niet verandert. Anders `minor` met de markering "na akkoord frontend": geen tweede frontendroute, wel `impeccable`, UI-gates en de design review van Trace (H12). Daarvoor is er een nieuw kopveld `markering`.
  - De regel voor `impeccable` luidt nu: bij elke taak met `ui_impact` minor of major (ook de backendtaak "na akkoord frontend"), nooit bij `none`. Dat laatste blijft een **eigen keuze**.
- **conformity-check:**
  - In de Trace-modus schrijft Trace `conformiteit-r<n>.md` in `.devloop/<epic>/<taak>/` (bij de feature in `_feature/`), in het Nederlands.
  - Atlas schrijft `atlas-oordeel-r<n>.md`, volgens de namen in `dev-loop-orchestration/references/local-files.md`.
  - "Hashes" is weg; alleen de basis-sha staat bovenaan `plan-uittreksel.md`.
  - Nieuw is een sectie "Report header" met de verplichte kopvelden. Een rapport zonder een verplicht kopveld is ONVOLLEDIG: één keer opnieuw vragen, daarna GOV-37 (a) (H17). Die regel staat in conformity-check en niet in verdict-normalization, omdat verdict-normalization alleen de uitkomst van Sentinel leest.
- **status-report:**
  - Inbox-items komen van AGT-32; de hoofdsessie levert de aanbevolen keuze en de opties. Het vragenpakket is van de hoofdsessie (H11).
  - Nieuw: de Feature Brief wordt altijd bijgewerkt na de securityreview (ACT-34.7) en de CI (ACT-34.11), vóór Klaar voor merge (ACT-34.8).
  - Bij een overgeslagen securityreview staat in de PR "Securityreview overgeslagen (besluit Carlo)" en in het bericht aan Carlo "Securityreview overgeslagen op jouw besluit". De skill zegt welke tekst waarvoor is (H20).
  - "Pilot" is weg (H22).

**Signalen voor andere groepen:**
- `dev-loop-orchestration/references/feature.md` stap 6 laat de Feature Brief alleen bijwerken als de securityreview is overgeslagen. Volgens B7 gebeurt dat altijd na de securityreview en de CI; de orchestratie moet dat overnemen.
- `local-files.md` noemt geen `_feature/conformiteit-r<n>.md` voor Trace op featureniveau. conformity-check gebruikt die naam wel.

**Bytes na de tweede herstelronde:**

| Skill | Bytes |
|---|---|
| verdict-normalization | 4.662 |
| task-brief | 7.952 |
| conformity-check | 4.608 |
| status-report | 3.363 |
