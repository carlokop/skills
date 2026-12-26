# PRC-39 – Slice bouwen met slice-build
Status: Goedgekeurd (2026-12-22, Carlo; B-210, B-211, B-212, B-213, B-215; eindontwerp 0.17 goedgekeurd, B-214); CHG-227 goedgekeurd (2026-12-26, Carlo; B-222) · Versie: 1.5 · Bron: voorstel-chg-219.md v1.0, voorstel-chg-220.md v1.3, voorstel-chg-221.md v1.0, voorstel-chg-227.md v1.0

**Legenda:** ACT stap · XS beslispunt · GOV akkoord · ROL rol · AGT agent · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel. Wie: ROL-01 Carlo (solo: alles; team: product owner) · ROL-32 developer (team) · AGT-03 Atlas · AGT-08 hoofdsessie (van de mens die de slice bouwt) · AGT-30 Neo (Sonnet medium) · AGT-21 Neo-diep (Opus high) · AGT-31 Trace · AGT-32 backlog-manager (licht, enige schrijvende agent naar Jira) · AGT-34 Sentinel cloud · AGT-35 workflow-agent slice-build (preflight, gate-proef, gates, guard, basis, slice-pr, review-code, review-security, ci). **Toegewezen mens** = ROL-01 of ROL-32 aan wie de slice-taak in Jira is toegewezen. **Aanpak** = veld per werkpakket in de spec: `standaard` (Neo) of `oordeel` (Neo-diep), gezet door Atlas volgens het criterium in `architect-implementation-plan` (CHG-221). **Vangnet** = één herstart van een werkpakket met Neo-diep nadat Neo `diep_nodig` meldt. Slice-run = één Workflow-run van slice-build; vervolgrun = slice-run op de bestaande branch vanaf rood, bouw, controle, basis of review. RACI per stap: `register.yaml`, sectie raci (ACT-39.x, met veld `team`).

## Doel en uitkomst
Eén slice van gemergde spec tot slice-PR met groene gates, criteria met bewijs, code- en daarna securityreview zonder P0/P1 op dezelfde head en groene CI, gemerged door een mens (Carlo of een developer), nooit een agent.

## Trigger, start- en eindconditie
- Trigger: een slice-taak in Jira, toegewezen of op te pakken (ACT-39.24), en een start door de toegewezen mens (GOV-32), na de merge van de spec-PR (GOV-31).
- Start: spec op `origin/main`; slice-taak toegewezen aan deze mens of vrij; geen lopende run en geen open slice-PR; `slice/SL-n` bestaat en staat op de basis.
- Einde: slice-PR gemerged, slice-taak Done, werkmap en lokale branch opgeruimd; of gestopt na GOV-37 (taak terug naar To Do).

## Eigenaar, rollen en systemen
Eigenaar ROL-01; beheer ROL-02. Rollen: ROL-01, ROL-02, ROL-04, ROL-22, ROL-27, ROL-28, ROL-29, ROL-30, ROL-31, ROL-32. Systemen: Claude Code (Workflow-tool), Jira (planning, toewijzing, status), git en worktrees, GitHub en CI, Sentinel-server (CONCURRENCY 5), `.devloop/`. Werkmiddelen: slice-build, gate-runner, review-poll, worktree-lifecycle, limiet-poort.

## Input en output
- Input: spec `docs/slices/SL-n.md` met vaste velden (AC-id's als `AC-n.m`; werkpakketten met id, titel, ui, aanpak en reden, hoogstens 10; stack; schatting; open vragen), slice-taak in Jira, allowlist, basis-sha.
- Output: slice-PR met AC-tabel, aannames en open vragen (zonder reviewuitkomsten); uitkomst van de run met `meting` (per werkpakket en per fixronde, OPEN-257); status en één korte regel in Jira; besluiten in `.devloop/besluiten.md`.

## Relatie met andere processen
Volgt op Loop 1 (ACT-21.1: spec, epic en slice-taken; model 1.0 PRC-02). Vervangt PRC-30..38. Vragen via PRC-27; hervatten, pauze en limiet via PRC-25 (ACT-25.1 zet gemergde slices op Done); release PRC-29.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-39.24 | Slice toewijzen of oppakken | ROL-01 of ROL-32; in Carlo's sessie AGT-08 | slice-taken in Jira; voorgangers gemerged (GitHub) | taak op een ander: niet oppakken; zonder toewijzing: in Carlo's sessie aan Carlo; een developer wijst een vrije slice aan zichzelf toe; status blijft To Do; teruggelezen | GOV-32 |
| ACT-39.1 | Slice-run voorbereiden | AGT-08 | start door de toegewezen mens (GOV-32); `git fetch origin` (één keer); slice-taak in Jira (toewijzing, status) en de slices In Progress of In Review van alle developers (via AGT-32); open PR's en runs; limiet-poort; geheugenregel per machine | args of melding | XS1 |
| ACT-39.2 | Onafhankelijkheid van slices beoordelen | AGT-03 | lijst van de slices die in Jira In Progress of In Review staan (alle developers), aangeleverd door AGT-08 (Atlas heeft geen Jira-tool); per slice spec en ontwerp of implementatieplan; spec en ontwerp van de nieuwe slice | onafhankelijk of afhankelijk | XS4 |
| ACT-39.3 | Slice-werkmap maken | AGT-08 (worktree-lifecycle) | slice, basis | branch `slice/SL-n` op de basis; `.worktrees/SL-n-feature` met poortblok, env-bestand, installatie | ACT-39.23 |
| ACT-39.23 | Slice-status in Jira bijwerken | AGT-32 (licht), gestart door AGT-08 | moment, uitkomst, Jira-stand; de mergestatus geeft AGT-08 mee in de opdracht (AGT-32 doet geen git of GitHub) | start of vervolgrun: In Progress; einde run: Klaar voor merge, In Review of To Do met reden; na stoppen (ACT-39.21): To Do met reden; stand: Done als gemerged; één korte regel met link | ACT-39.4, of na de run XS15, of einde |
| ACT-39.4 | Slice-build starten, vervolgen of hervatten | AGT-08 (Workflow-tool, slice-build) | args; vervolg: `args.vervolg`, `vanaf_wp`, antwoorden; na een onderbreking: `resumeFromRunId`; **CHG-227:** `vervolg.herstel` als er na een run nog iets gewijzigd moet worden | lopende slice-run | ACT-39.5 |
| ACT-39.5 | Preflight uitvoeren | AGT-35 preflight | spec op `origin/main` (alleen lezen), werkmap | AC-id's, werkpakketten met aanpak (`standaard` of `oordeel`, B-215 vraag 91), stack, gates, schatting (alleen ter informatie in de uitkomst, B-212 vraag 65), productvragen; **CHG-227:** alle problemen in één keer; pakketten uit §11 van de spec staan in het manifest | XS5 |
| ACT-39.6 | Gate-proef op de basis draaien | AGT-35 gate-proef (gate-runner) | gates, allowlist, `<hoofdworktree>/.devloop` | GROEN, ROOD of INFRA | XS6 |
| ACT-39.7 | Rode tests per AC schrijven | AGT-31 | spec, contract; geen productiecode | per AC een falende test, commit `test(SL-n): rode tests per AC`; **CHG-227:** gedeelde testdata in losse bestanden per werkpakket, met een bewakende vaste test; per AC `groen_na` | XS7 |
| ACT-39.8 | Werkpakket bouwen | AGT-30 bij `standaard`, AGT-21 bij `oordeel` (B-215 vraag 91); na `diep_nodig` één keer AGT-21 (vangnet, vraag 94) | spec, vaste tests alleen-lezen; Impeccable bij UI; bij het vangnet ook `diep_reden` en de werkboom van de eerste poging | commits, snelle gates groen, productvraag, of `diep_nodig` met reden; **CHG-227:** gerichte tests tijdens de bouw, elke snelle gate één keer aan het eind | XS8 |
| ACT-39.9 | Gates draaien | AGT-35 gates (gate-runner) | branch | GROEN, ROOD of INFRA | XS9 |
| ACT-39.10 | Afzwakking controleren | AGT-35 guard | diff `red_sha..HEAD` | schoon of lijst; **CHG-227:** per feit uit `afzwak-feiten.py` een oordeel: geen, aanvaard of afgezwakt; het script beslist en zoekt zelf het letterlijke akkoord van Carlo (§9 of §11 van de gemergde spec, of een antwoord) | XS9 |
| ACT-39.11 | AC's verifiëren, in groepen | AGT-31 per groep samenhangende criteria, hoogstens 3 tegelijk per machine, over alle slices samen (vraag 88) (Sonnet medium, instelling op de aanroep; B-212 vraag 66, 67) | spec, branch, uitkomst van de gates (hergebruikt) | per AC PASS, FAIL, ONZEKER (= FAIL) met bewijs, ook ontwerptrouw; de workflow voegt de groepen samen tot één lijst; duur en tokens per groep genoteerd (OPEN-245, ASM-288) | XS10 |
| ACT-39.12 | Bevindingen herstellen | AGT-21 (elke fixronde, B-215 vraag 93) | open bevindingen; vaste tests niet wijzigen | commits, of productvraag | XS12 |
| ACT-39.22 | Main in de slice-branch mergen | AGT-35 basis; conflict AGT-21 (fixronde) | `origin/main`, branch | `git merge --no-ff origin/main` | ACT-39.9 |
| ACT-39.13 | Slice-PR maken of bijwerken | AGT-35 slice-pr | branch | push, slice-PR naar main; **CHG-227:** draait zelf geen tests | ACT-39.16 (eerst de CI, vraag 70) |
| ACT-39.14 | Reviews aanvragen en afwachten | AGT-35 review-code, review-security (review-poll) | PR, head; pas na gecontroleerd herstel (XS9, XS10 groen) en groene CI (XS18); eerste verzoek zonder `parts` tot en met 10 delen | De workflow bewaakt de volgorde (vraag 64, 68): eerst de codereview; de securityreview pas na een codereview met approved en zonder P0/P1, niet incomplete, too_big of fout. Per type verdict, head, P0-P3, vragen. too_big: één nieuw verzoek met de delen uit de marker, zonder vaste grens (vraag 65). Wachten per review na de startmarker: verwachte duur + 15 min (vraag 75); van verzoek tot startmarker hoogstens 180 min (vraag 85); **CHG-227:** delen = regels / 250, boven 10 delen al in het eerste verzoek; alle bevindingen geteld en opgehaald | XS13, bij een fout XS19 |
| ACT-39.15 | Code- of securityreview uitvoeren | AGT-34 (extern, hoogstens 5 tegelijk) | `@ck-sentinel <type> review`; elke aanvraag wordt los uitgevoerd, ook een security review zonder voorafgaande codereview (vraag 68) | startmarker met aantal delen en verwachte duur (vraag 87); uitkomst met marker als PR-commentaar in GitHub (kan uren duren; 👀 zolang hij loopt) | ACT-39.14 |
| ACT-39.16 | CI afwachten | AGT-35 ci (werkmiddel met merkteken, vraag 76) | PR, head | vóór de reviews (vraag 70); groen, rood, hangt of niet gestart; falende checks één keer herhaald, flaky check in de uitkomst (vraag 72); hangende CI na 30 min één keer opnieuw gestart (vraag 82); **CHG-227:** niet gestart (betaling, limiet) = direct stoppen met de melding | XS18 |
| ACT-39.17 | Uitkomst verwerken en melden | AGT-08 | uitkomst van de run | melding; vragen, P2/P3 en ontwerpvragen gebundeld met advies, naar de juiste mens (team: technisch naar de toegewezen developer, product naar ROL-01); besluiten vastgelegd; **CHG-227:** aanvaarde afwijkingen worden bij de PR getoond | ACT-39.23, XS15 |
| ACT-39.18 | Ontwerpafwijkingen beoordelen | AGT-03 | ontwerpvragen, spec, ontwerp | "code terug" (beslist Atlas) of wijzigingsverzoek (productvraag, ook in een team naar ROL-01) | ACT-39.19 of GOV-45 |
| ACT-39.19 | Vervolgopdracht vastleggen | AGT-08 | besluit van de toegewezen mens, ROL-01 of Atlas; conflict met main | args voor de vervolgrun; bij een specwijziging eerst een nieuwe spec-PR (GOV-31) | XS3 |
| ACT-39.20 | Slice-PR mergen | een mens: ROL-01 of ROL-32, nooit een agent (GOV-42) | slice-PR klaar | gemerged, wijzigingen of conflict met main; **CHG-227:** de hoofdsessie merkt de merge zelf op | ACT-39.21 of ACT-39.19 |
| ACT-39.21 | Werkmap en branch opruimen | AGT-08 (worktree-lifecycle `opruim`, met `--archief` als `.devloop/` aanwezig; lokale branch apart) | gemergde of gestopte slice | werkmap, poortblok, branch vrij | ACT-39.23 (Done), einde |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| XS1 | Nieuwe run: slice-taak toegewezen aan deze mens of vrij en To Do; spec op main; geen open slice-PR? | ja → XS3 | toegewezen aan een ander of In Progress bij een ander → melding, geen run |
| XS3 | Ruimte op deze machine (nieuwe run én vervolgrun): onder het maximum (ASM-278: een slice in de reviewfase telt mee, behalve een slice die alleen op Sentinel of de CI wacht, als de run na de poll geen fixronde zelf start maar via XS3 terugkomt; vraag 76), geheugenregel (ASM-279), limiet-poort normaal? | nieuwe run → XS4; vervolgrun → ACT-39.23 (In Progress) | maximum of geheugen → wachten; poort zacht of hard → melding, geen start |
| XS4 | Onafhankelijk van de slices die in Jira In Progress of In Review staan (alle developers)? Geen: ja | ja → ACT-39.3; twijfel → ACT-39.2 | nee of afhankelijk → wachten |
| XS5 | Preflight in orde? | nieuwe run → ACT-39.6; vervolgrun → startpunt (ACT-39.7, 39.8, 39.9, 39.22, 39.14); gewijzigde AC's → vanaf rood | meer dan 10 werkpakketten → GEBLOKKEERD (blijft tot de eerste echte slice; vraag 69); aanpak ontbreekt of is niet `standaard` of `oordeel` → GEBLOKKEERD, ook een bestaande spec zonder kolom Aanpak en ook bij een vervolgrun (B-215 vraag 91); `vanaf_wp` geen id van een werkpakket uit de spec → GEBLOKKEERD (vraag 95); productvragen → WACHT_OP_CARLO; andere fout → GEBLOKKEERD; → ACT-39.17. Geen regelgrens en geen "toch bouwen" meer (B-212 vraag 65) |
| XS6 | Gates groen op de basis? | GROEN → ACT-39.7 | ROOD of INFRA → GEBLOKKEERD |
| XS7 | Elke AC een test die rood is om de juiste reden? | ja → ACT-39.8 | nee → GEBLOKKEERD |
| XS8 | Uitkomst werkpakket (eerst `diep_nodig`, dan productvraag, dan ok; B-215 vraag 94) | `diep_nodig` van AGT-30 → één keer ACT-39.8 met AGT-21 (vangnet); volgend → ACT-39.8; alle klaar → ACT-39.9 en 39.10; **CHG-227:** zijn alleen tests van een later werkpakket rood, dan bouwt de run door; na het laatste werkpakket moet alles groen zijn | productvraag (ook schema, contract of pakket buiten de spec) → WACHT_OP_CARLO; `diep_nodig` van AGT-21, of fout → GEBLOKKEERD (de werkmap is dan vuil: GOV-37, met het advies het halve werk als `wip`-commit te bewaren; zonder akkoord commit of stasht niemand) |
| XS9 | Gates en guard | groen en schoon → ACT-39.11; eerste time-out → ACT-39.9; rood of afgezwakt → XS11 | INFRA → GEBLOKKEERD direct; **CHG-227:** blijft alleen een punt over dat Carlo moet aanvaarden → WACHT_OP_CARLO |
| XS10 | Elke AC PASS? | ja → XS17 | nee → XS11 |
| XS17 | Nog geen review én main voorbij de basis? | nee → ACT-39.13; ja → ACT-39.22 | conflict → XS11 (fixronde) |
| XS11 | Minder dan 2 fixrondes in deze run? | ja → ACT-39.12 | nee → GEBLOKKEERD |
| XS12 | Uitkomst herstel | ok → ACT-39.9 | productvraag → WACHT_OP_CARLO; fout → GEBLOKKEERD |
| XS18 | CI-uitkomst (vóór de reviews; vraag 70, 71, 72, 82) | groen (of `zonder_ci`) → ACT-39.14 (codereview); rood, eerste keer → herhaling van de falende checks; hangt, eerste keer → herstart (ACT-39.16) | rood na herhaling → XS11 (fixronde, daarna opnieuw CI en de reviews vanaf de codereview); hangt na herstart → GEBLOKKEERD → GOV-37; **CHG-227:** niet gestart → direct GEBLOKKEERD, geen fixronde |
| XS13 | Reviewbevindingen (niet het verdict) | codereview approved zonder P0/P1 → securityreview (ACT-39.14); securityreview zonder P0/P1 → XS14, P2/P3 als open punt; P0/P1 → XS11 (na het herstel eerst weer CI en codereview); `too_big` → één nieuw verzoek met de delen uit de marker, zonder vaste grens (vraag 65) | fout of onvolledig → XS19 |
| XS19 | Soort fout van Sentinel (vraag 73, 74, 83, 84) | tijdelijk (timeout, restart, internal, invalid, verdict incomplete, herstartbericht zonder marker, geen 👀 binnen 5 min, 👀 weg), eerste keer → één nieuw verzoek voor dezelfde review en head (ACT-39.14); too_big, eerste keer → één nieuw verzoek met de delen uit de marker | limit → REVIEW_ONVOLLEDIG (limit) → XS15 → ACT-39.19, zonder GOV-37; refusal, closed, onbekende modelalias, tweede mislukking, tweede too_big met de melding wat Sentinel tegenhield → REVIEW_ONVOLLEDIG → XS15 → GOV-37 |
| XS14 | Beide reviews en de CI groen op dezelfde head (of `zonder_ci`)? | ja → KLAAR_VOOR_CARLO | nee → FIX_OF_HERREVIEW |
| XS15 | Status van de run | klaar: ontwerpvragen → ACT-39.18, open punten → GOV-45, geen → GOV-48 of GOV-42; wacht → GOV-45; "geen resultaat" eerste keer → ACT-39.19; onvolledig door limit → ACT-39.19 (AGT-08 start de vervolgrun vanaf de review zodra de limiet-poort normaal is; telt niet mee in de 3 vervolgrondes; vraag 83) | onvolledig met uitkomst van Sentinel, tweede "geen resultaat", geblokkeerd, FIX_OF_HERREVIEW → GOV-37. Jira (ACT-39.23): klaar → Klaar voor merge; met open slice-PR → In Review; zonder slice-PR → To Do met reden, toewijzing blijft (vraag 77) |
| XS16 | Raakt het antwoord code of spec? | ja, of de run wachtte → ACT-39.19; nee en de run was klaar → GOV-48 of GOV-42 | na 3 vervolgrondes → GOV-37 |
| GOV-31 | Spec-PR mergen (solo: Carlo; team: product owner) | gemerged → slice-taken klaar om op te pakken | terug naar Loop 1 |
| GOV-32 | Slice-run starten (toegewezen mens) | → ACT-39.1 | niets start |
| GOV-45 | Vragen en open punten beantwoorden (team: technisch de toegewezen developer; product ROL-01, ook een wijzigingsverzoek van Atlas uit ACT-39.18) | → XS16 | slice wacht; geen aanname bij productkeuze of P0/P1 |
| GOV-37 | Escalatie (team: eerst de toegewezen developer; planwijziging of stoppen ROL-01) | opnieuw → ACT-39.19 of ACT-39.1; securitybevinding houden → GOV-47; planwijziging → Loop 1 | stoppen → ACT-39.21 en To Do |
| GOV-47 | Open securityrisico accepteren (ROL-01) | → GOV-42 | herstel (ACT-39.19) |
| GOV-48 | Scherm goedkeuren bij de slice-PR (ROL-01, alleen UI) | → GOV-42 | ACT-39.19 |
| GOV-42 | Slice-PR mergen (een mens, Carlo of een developer; geen harde eisen; de merger kijkt zelf naar Sentinel en CI) | gemerged → ACT-39.21 | wijzigingen of conflict met main → ACT-39.19 |

## Uitzonderingen en loops
- Fixrondes: hoogstens 2 per run (controle, conflict met main, rode CI en review samen; vraag 71), dan GEBLOKKEERD. Elke fixronde draait op Neo-diep (B-215 vraag 93).
- Aanpak per werkpakket (B-215 vraag 91, 92): Neo bij `standaard`, Neo-diep bij `oordeel`; de merge van de spec-PR (GOV-31) is ook het akkoord op de aanpak. Binnen de modelgrens van GOV-46 (register): geen akkoord per werkpakket of fixronde.
- Vangnet (vraag 94): meldt Neo bij een `standaard`-werkpakket `diep_nodig`, dan start de run dat werkpakket één keer opnieuw als Neo-diep, op de werkboom van de eerste poging (commits en niet-gecommitte wijzigingen) met `diep_reden` (ASM-293). Bij een fixronde is het vangnet niet nodig.
- Meting (vraag 95): elke uitkomst van de run, ook een vroege uitgang, heeft `meting` (per werkpakket id, aanpak, bouwer(s), commits; per fixronde bron en P0/P1 van Sentinel met bestand); een crash of harde limiet zonder return levert geen meting. AGT-08 voegt de metingen van alle runs van een slice samen en legt ze vast bij OPEN-257.
- INFRA stopt direct; alleen een time-out krijgt één herhaling.
- Review mislukt: route per soort fout (XS19; vraag 73, 74, 83, 84). Een limietfout geeft een vervolgrun vanaf de review, gestart door AGT-08 zodra de limiet-poort normaal is; die telt niet mee in de 3 vervolgrondes.
- Wachten op Sentinel: de uitkomst komt als marker in de PR en kan uren duren; GitHub is daarvoor het overzicht (👀, startmarker, uitkomstmarker); in Jira staat de slice tot het einde van de run In Progress (vraag 57). Per review: na de startmarker de verwachte duur + 15 min (vraag 75); van verzoek tot startmarker hoogstens 180 min (vraag 85); 👀-grens 5 min blijft (ASM-290). Een verzoek achter een zeer grote review kan de rijgrens voorbijlopen en gaat dan naar GOV-37.
- Volgorde: de workflow bewaakt code → security (vraag 64, 68); Sentinel voert elke aanvraag los uit.
- Slice-PR bij falen: blijft open; alleen "stoppen" (GOV-37) sluit hem.
- Grootte: geen regelgrens en geen maximum aantal delen (B-212 vraag 65); de grens van 10 werkpakketten (CHG-218) blijft tot de eerste echte slice (vraag 69). Technisch blijven tot de doorvoer: maxParts op de NAS, MAX_PARTS_HARD = 24 en de startcontrole van 180 min in Sentinel (vervallen bij de doorvoer, vraag 87), wachtgrens 180 min (PRP-260).
- Vervolgrondes: hoogstens 3 per slice, dan GOV-37; elke vervolgrun gaat langs XS3, zet de taak op In Progress en doet de preflight.
- Onderbreking: hervatten met `resumeFromRunId` (bewezen); na OOM of crash niet bewezen (OPEN-247); de Jira-taak blijft In Progress tot een mens hem terugzet.
- Reviews: er is geen aparte reviewgrens en geen limiet per slice; een slice in de reviewfase telt mee in het maximum slices per machine, behalve als hij alleen wacht (XS3, ASM-278, vraag 76). Sentinel doet hoogstens 5 jobs tegelijk (CONCURRENCY 5, proef OPEN-243), de rest wacht in zijn rij. Per slice code- en daarna securityreview. Verwachte duur van een review: hoogstens 5 min setup + 10 min range bij security + (ceil(K/3) + 1 als K > 1) × 12 min: 75 minuten bij 10 delen, 123 bij 24. Daarom telt de wachttijd vanaf de startmarker en is er een eigen rijgrens van 180 min (PRP-257, vraag 75, 85).
- Zware processen: geheugenregel en gate-lock per machine (ASM-279); geen npm-lock (vraag 37 nee); de eerste echte slice meet geheugenpiek en npm-processen (OPEN-240).
- Voorwaarde vóór de eerste echte slice-run: OPEN-242 (Carlo bevestigt Sentinel v0.1.5 op de NAS). Volgorde van inzet: eerst één slice alleen (OPEN-240), dan 2 tegelijk (OPEN-244), dan tot 3 per machine.
- Sneller, zelfde grenzen (CHG-227, B-222): `vervolg.herstel` geeft Neo-diep een herstelopdracht van een mens of Atlas vóór de volledige controle; dat telt niet als fixronde. Open P2/P3 en aanvaarde afwijkingen blijven bekend over een vervolgrun.
- Doorlopen in de nacht (CHG-227 K, B-223): Carlo noemt vooraf de slices en de volgorde, hoogstens 3 (XS3). Wacht een slice op hem, dan gaat de hoofdsessie door met de volgende genoemde slice; vragen komen in één ochtendbundel. Geen besluit van Carlo wordt overgenomen.
- Meting per slice (CHG-227): `slice-meting.py` maakt de meetregel per slice, zodat zichtbaar is waar de tijd heen ging.

## Tussendiagram

```mermaid
flowchart TB
  subgraph mens["Toegewezen mens (ROL-01 of ROL-32)"]
    G31{{"GOV-31 Spec-PR mergen (product owner)"}}
    A24["ACT-39.24 Slice toewijzen of oppakken"]
    G32{{"GOV-32 Slice-run starten"}}
    G45{{"GOV-45 Vragen beantwoorden"}}
    G37{{"GOV-37 Escalatie beslissen"}}
    G47{{"GOV-47 Securityrisico accepteren"}}
    G48{{"GOV-48 Scherm goedkeuren (bij UI)"}}
    G42{{"GOV-42 / ACT-39.20 Slice-PR mergen (een mens)"}}
  end
  subgraph hs["Hoofdsessie (AGT-08)"]
    A1["ACT-39.1 Slice-run voorbereiden"]
    XS1{"XS1 Slice van mij of vrij?"}
    XS3{"XS3 Maximum, geheugen, poort?"}
    XS4{"XS4 Onafhankelijk?"}
    A3["ACT-39.3 Slice-werkmap maken"]
    A4["ACT-39.4 Slice-build starten, vervolgen of hervatten"]
    A17["ACT-39.17 Uitkomst verwerken en melden"]
    XS15{"XS15 Status van de run"}
    XS16{"XS16 Code of spec geraakt?"}
    A19["ACT-39.19 Vervolgopdracht vastleggen"]
    A21["ACT-39.21 Werkmap en branch opruimen"]
  end
  subgraph bm["Backlog-manager licht (AGT-32)"]
    A23["ACT-39.23 Slice-status in Jira bijwerken"]
  end
  subgraph atlas["Atlas (AGT-03)"]
    A2["ACT-39.2 Onafhankelijkheid beoordelen"]
    A18["ACT-39.18 Ontwerpafwijkingen beoordelen"]
  end
  subgraph wf["Workflow slice-build (AGT-35)"]
    A5["ACT-39.5 Preflight uitvoeren"]
    XS5{"XS5 Preflight in orde?"}
    A6["ACT-39.6 Gate-proef draaien"]
    XS6{"XS6 Basis groen?"}
    XS7{"XS7 Elke AC rood?"}
    XS8{"XS8 Uitkomst werkpakket"}
    A9["ACT-39.9 Gates draaien"]
    A10["ACT-39.10 Afzwakking controleren"]
    XS9{"XS9 Gates en guard"}
    XS10{"XS10 Elke AC PASS?"}
    XS17{"XS17 Nog geen review en main verder?"}
    A22["ACT-39.22 Main in de slice-branch mergen"]
    XS11{"XS11 Minder dan 2 fixrondes?"}
    XS12{"XS12 Uitkomst herstel"}
    A13["ACT-39.13 Slice-PR maken"]
    A14["ACT-39.14 Codereview, daarna securityreview"]
    XS13{"XS13 Reviewbevindingen"}
    A16["ACT-39.16 CI afwachten"]
    XS14{"XS14 Klaar?"}
    XS18{"XS18 CI-uitkomst"}
    XS19{"XS19 Soort fout van Sentinel"}
  end
  subgraph trace["Trace (AGT-31)"]
    A7["ACT-39.7 Rode tests per AC schrijven"]
    A11["ACT-39.11 AC's verifiëren (groepen, hoogstens 3 tegelijk)"]
  end
  subgraph neo["Neo of Neo-diep (AGT-30, AGT-21)"]
    A8["ACT-39.8 Werkpakket bouwen (Neo bij standaard, Neo-diep bij oordeel)"]
    A12["ACT-39.12 Bevindingen herstellen (Neo-diep)"]
  end
  subgraph ext["Sentinel cloud (AGT-34)"]
    A15["ACT-39.15 Review uitvoeren (hoogstens 5 tegelijk)"]
  end

  S(["Epic, slice-taken en spec-PR (Loop 1)"]) --> G31
  G31 -- gemerged --> A24
  G31 -. wijzigingen .-> L1(["Terug naar Loop 1"])
  A24 --> G32 --> A1 --> XS1
  XS1 -- bij een ander --> E0(["Melding, geen run"])
  XS1 -- van mij of vrij --> XS3
  XS3 -- maximum of geheugen --> W(["Wachten tot een run klaar is"])
  W -. run klaar .-> XS3
  XS3 -- poort zacht of hard --> E1(["Melding, geen start"])
  XS3 -- ja, nieuwe run --> XS4
  XS3 -- ja, vervolgrun --> A23
  XS4 -- ja --> A3
  XS4 -- twijfel --> A2
  A2 -- onafhankelijk --> A3
  A2 -- afhankelijk --> W
  XS4 -- nee --> W
  A3 --> A23
  A23 -- "In Progress" --> A4 --> A5 --> XS5
  XS5 -- ok, nieuwe run --> A6 --> XS6
  XS5 -. vervolg vanaf rood .-> A7
  XS5 -. vervolg vanaf bouw .-> A8
  XS5 -. vervolg vanaf controle .-> A9
  XS5 -. vervolg vanaf basis .-> A22
  XS5 -. vervolg vanaf review .-> A14
  XS5 -- productvraag of blokkade --> A17
  XS6 -- groen --> A7 --> XS7
  XS6 -- rood of INFRA --> A17
  XS7 -- ja --> A8 --> XS8
  XS7 -- nee --> A17
  XS8 -. volgend werkpakket .-> A8
  XS8 -. "diep_nodig van Neo: één herstart met Neo-diep" .-> A8
  XS8 -- alle klaar --> A9
  XS8 -- alle klaar --> A10
  XS8 -- productvraag of fout --> A17
  A9 --> XS9
  A10 --> XS9
  XS9 -- groen en schoon --> A11 --> XS10
  XS9 -. time-out eerste keer .-> A9
  XS9 -- INFRA --> A17
  XS9 -- "alleen Carlo mag het aanvaarden" --> A17
  XS9 -- rood of afgezwakt --> XS11
  XS10 -- ja --> XS17
  XS10 -- nee --> XS11
  XS17 -- nee --> A13
  XS17 -- ja --> A22
  A22 -. gemerged .-> A9
  A22 -- conflict --> XS11
  A13 --> A16 --> XS18
  XS18 -- groen --> A14
  XS18 -. "rood, eerste keer: herhaling" .-> A16
  XS18 -. "hangt, eerste keer: herstart" .-> A16
  XS18 -- rood na herhaling --> XS11
  XS18 -- hangt na herstart --> A17
  A14 --> A15 --> A14
  A14 --> XS13
  XS11 -- ja --> A12 --> XS12
  XS11 -- nee --> A17
  XS12 -. ok .-> A9
  XS12 -- productvraag of fout --> A17
  XS13 -. "code approved zonder P0/P1: security" .-> A14
  XS13 -- security zonder P0/P1 --> XS14
  XS13 -- P0/P1 --> XS11
  XS13 -. too_big, delen uit de marker .-> A14
  XS13 -- fout of onvolledig --> XS19
  XS19 -. "tijdelijk of too_big, eerste keer: één nieuw verzoek" .-> A14
  XS19 -- "limit, weigering, gesloten PR, tweede keer" --> A17
  XS15 -. "onvolledig door limit: vervolgrun na de poort" .-> A19
  XS14 -- ja of nee --> A17
  A17 -- einde run --> A23
  A17 --> XS15
  XS15 -- klaar, ontwerpvragen --> A18
  A18 -- code terug --> A19
  A18 -- "wijzigingsverzoek (product: ROL-01)" --> G45
  XS15 -- klaar of wacht --> G45
  XS15 -- klaar zonder open punten --> G48
  XS15 -. geen resultaat, eerste keer .-> A19
  XS15 -- geblokkeerd of onvolledig --> G37
  G45 --> XS16
  XS16 -- ja, of run wachtte --> A19
  A19 -. vervolgrun, hoogstens 3 .-> XS3
  A19 -- spec gewijzigd --> L1
  XS16 -- nee, run klaar --> G48
  G48 -- akkoord of geen UI --> G42
  G48 -. afgewezen .-> A19
  G42 -- gemerged --> A21 --> A23
  A23 -- "Done" --> E(["Slice gemerged; opvolgers vrij"])
  A23 -. "To Do met reden, na stoppen" .-> ES(["Slice gestopt"])
  G42 -. wijzigingen of conflict .-> A19
  G37 -. opnieuw .-> A19
  G37 -- securitybevinding houden --> G47
  G47 -- akkoord --> G42
  G47 -. afgewezen .-> A19
  G37 -- planwijziging --> L1
  G37 -- stoppen --> A21
```

## Aannames en open vragen
ASM-226, ASM-233, ASM-250, ASM-255, ASM-277, ASM-278, ASM-279, ASM-281, ASM-283..290, ASM-292 (te meten), ASM-293 (te testen); ASM-282 afgewezen; ASM-291 vervallen. Open: OPEN-240, OPEN-242, OPEN-243, OPEN-244, OPEN-245, OPEN-246, OPEN-247, OPEN-249, OPEN-252..257; OPEN-239 besloten (B-212). Bevindingen FND-282..315 in `bevindingen.md`.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-21 | Aangemaakt uit voorstel-chg-219.md v1.0 (akkoord B-210) | Socrates (AGT-02) |
| 1.1 | 2026-12-21 | CHG-220 (voorstel, akkoord 2026-12-21, B-211): ACT-39.23 en ACT-39.24 nieuw; XS1 met Jira-toewijzing; XS3 zonder reviewfase-grens; XS4 over alle developers; ACT-39.14 en XS13: codereview na gecontroleerd herstel, securityreview na een codereview zonder P0/P1; GOV's per profiel; merge door een mens; Sentinel 5 tegelijk; geen npm-lock | Socrates (AGT-02) |
| 1.2 | 2026-12-21 | CHG-220b: besloten (B-212): XS5 zonder regelgrens en "toch bouwen"; too_big zonder vaste grens; ACT-39.11 in groepen, hoogstens 3 Trace-agents. Voorstel, gemarkeerd: [v68, v86, v87] volgorde bij Sentinel (vervallen in 1.3); [v70..v72, v82] CI vóór de reviews, XS18; [v73, v74, v83, v84] XS19; [v75, v85] wachttijd en rij; [v76] XS3; [v77] Jira na de run; [v88] Trace-agents per machine. Na de toets van atlas-licht en de nacontrole van socrates-licht bijgewerkt (zelfde versie, nog niet goedgekeurd) | Socrates (AGT-02) |
| 1.3 | 2026-12-21 | Antwoorden van Carlo (B-213) verwerkt, alles besloten: CI vóór de reviews (A13 → A16 → XS18 → A14), XS18, XS19, XS13 → XS14; volgorde code → security in de workflow, Sentinel voert elke aanvraag los uit (vraag 68 omgedraaid; geen gecombineerd verzoek); startmarker per review, wachten verwachte duur + 15 min, rijgrens 180 min; limiet-route; Jira na de run; 3 Trace-agents per machine; wachtende slice telt niet mee; markeringen [vN] weg | Socrates (AGT-02) |
| 1.4 | 2026-12-22 | CHG-221 (voorstel v1.0, akkoord B-215, go op de doorvoer van het model): aanpak per werkpakket in input en ACT-39.5; XS5 blokkeert bij ontbrekende of ongeldige aanpak en onbekende `vanaf_wp`; ACT-39.8 Neo of Neo-diep volgens de aanpak; XS8 met het vangnet `diep_nodig`; ACT-39.12 en het conflict in ACT-39.22 door Neo-diep; meting in de uitkomst; lane "Neo of Neo-diep (AGT-30, AGT-21)"; legenda met AGT-21 | Socrates (AGT-02) |
| 1.5 | 2026-12-26 | CHG-227 (voorstel v1.0, akkoord B-222, B-223): doorbouwen, afzwakcontrole op feiten, reviewdelen, CI die niet start, `vervolg.herstel`, meting per slice | hoofdsessie (AGT-08) |
