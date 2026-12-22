# Voorstel CHG-209: model 0.8 rechtzetten volgens ADR-007 en ADR-008 (cloud-Sentinel, branch- en PR-model)

| | |
| --- | --- |
| Status | Goedgekeurd (2026-12-14, Carlo; besluit B-201) op versie 0.3: vraag 1 en 2 ja (volgens advies); ASM-232 en ASM-233 bevestigd. Verwerkt in `register.yaml` 0.9 en `processen/PRC-32..35` 1.1 (CHG-209). |
| Rust op | Dev-loop-model 0.8, Goedgekeurd 2026-12-14 (CHG-208, B-200): `register.yaml` 0.8, `processen/PRC-32..35` 1.0. |
| Aanleiding | ADR-007 (cloud-Sentinel) en ADR-008 (branch- en PR-model), geschreven door Atlas en geaccepteerd door Carlo op 2026-12-14 (`docs/dev-loop/10-adr/`). F1 (OPEN-226) is beantwoord: de cloud-Sentinel is de zelfgehoste GitHub App in `/home/carlo/Development/docker/sentinel`. ADR-007 noemt 15 verschillen met het model (V1-V15); Carlo's antwoorden in ADR-007 zijn besluiten. Aanvulling van Carlo (2026-12-14), doorgegeven door de hoofdsessie: "👀 zouden binnen 5 minuten moeten verschijnen. waarschijnlijk zelfs binnen paar seconden" (besluit: de grens voor 👀 wordt 5 minuten). |
| Verwerkt in 0.2 | Controle socrates-licht (B1, B2, M1, M3, M4, L2-L5, vragen) en atlas-licht (B3: ontbrekende 👀 na het nieuwe verzoek is geen mislukking), 2026-12-14. |
| Bron (gelezen 2026-12-14) | ADR-007 en ADR-008 (volledig); `register.yaml` 0.8; `processen/PRC-32..35`. De code van Sentinel heb ik niet zelf gelezen; de feiten komen uit ADR-007. |
| Buiten dit voorstel | V15 (taak-PR's van hoogstens circa 400 regels in het plan van Atlas) hoort in model 1.0 en gaat mee in de aparte CHG voor model 1.0 (doorvoerlijst, stap 3). De Sentinel-wijzigingen S0-S9 voert Carlo zelf door in de Sentinel-repo. |

**Legenda.** CHG wijziging · B besluit · PRC proces · ACT stap · GOV akkoordmoment van Carlo · ROL rol · AGT agent · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel · V1..V15 verschillen in ADR-007 · S0..S9 wijzigingen in Sentinel (ADR-007) · vr. n = vraag n van CHG-208 (C n in `open-vragen.md`) · AGT-32 backlog-manager · AGT-33 poll-subagent · AGT-34 Sentinel cloud · 👀 = de "eyes"-reactie van Sentinel · P0..P3 ernst (P0 kritiek, P1 hoog, P2 middel, P3 detail) · marker = de verborgen regel `<!-- sentinel:... -->` aan het eind van een uitkomst van Sentinel · head = de laatste commit van de PR.

## 1. Lezing

- Dit is een rechtzetting, geen nieuw ontwerp: model 0.8 volgde aannames over Sentinel (ASM-211); ADR-007 vervangt die door feiten en besluiten. Ik zet alleen de rijen recht die V1-V14, besluit 1-11 van ADR-007, ADR-008 en de 5-minutengrens raken.
- De vragen van CHG-208 blijven beantwoord. Waar ADR-007 een antwoord van toen bijstelt (vr. 18, 19, 20), noem ik het nieuwe besluit.
- Twee punten heb ik zelf moeten invullen; die staan als vraag in §6 (ASM-232, ASM-233).

## 2. Wat verandert (kort)

1. **Verzoek plaatsen hoort bij PRC-33.** De loop heeft nooit twee reviewverzoeken tegelijk open, ook niet over features heen (ADR-007 besluit 3). Een nieuwe stap ACT-33.15 plaatst elk verzoek, en alleen als er geen ander open is (X15). ACT-32.6 en ACT-34.6 openen alleen nog de PR. Welk verzoek open is, staat in Jira (label `review-bezig`, ASM-232, te bevestigen in vraag 1).
2. **Securityreview bij een risicotaak.** ADR-007 besluit 3: de securityreview komt "pas na de uitkomst van de codereview". Ik lees dat als: pas als de codereview van die taak geslaagd is, na eventuele herstelrondes (ASM-233, te bevestigen in vraag 2). Een review die Carlo bewust overslaat (GOV-37 d), telt voor die head als gedaan.
3. **Wachten (review-poll, V4, V14, ADR-007 besluit 3).**
   - Per ronde van 30 s eerst kijken naar een uitkomst, een skip-marker ("geen nieuwe commits") of een fout-marker; pas daarna naar 👀.
   - Geen 👀 en geen uitkomst binnen **5 min** na het eerste verzoek (besluit Carlo), of 👀 weg zonder uitkomst, of een fout-marker: één nieuw verzoek.
   - Na dat nieuwe verzoek is een ontbrekende 👀 géén mislukking: 👀 kan ontbreken terwijl de eerste job nog loopt (het nieuwe verzoek wordt dan stil genegeerd). De loop wacht op een uitkomst of fout. Alleen een fout-marker, 👀 weg zonder uitkomst, of een ONVOLLEDIGE uitkomst tellen als tweede mislukking: GOV-37 (a).
   - Zolang er geen uitkomst is, wacht de loop, tot hoogstens **180 min** na het eerste verzoek; daarna GOV-37 (a). De vaste 15 min vervalt.
4. **Uitkomst (V2, V5, V11, V13).**
   - Geldig: een uitkomst van `<APP_SLUG>[bot]` (vóór S4 een PR-review, na S4 een PR-commentaar), ingediend na het verzoek, met een marker van het gevraagde type en `sha` gelijk aan de head.
   - "Geen nieuwe commits" (skip) telt als geslaagd als de vorige marker voor die head `approved` is.
   - ONVOLLEDIG = verdict `incomplete` of geen geldige marker.
   - Fout-marker `too_big` (meer dan 4000 regels, meer dan 10 delen) gaat direct naar Carlo met drie keuzes (GOV-37 d).
   - Ernst: critical = P0, high = P1, medium = P2, low en info = P3.
   - "Open vragen" worden gesplitst: ontwerp en gewijzigde regel- of ontwerpbestanden naar Atlas; eisen en acceptatiecriteria naar Socrates via de vragenstroom.
5. **Grootte (V10).** Sentinel reviewt een grote wijziging zelf in delen van 200-400 regels (S7) en meldt het aantal delen; dat gaat mee in Jira.
6. **Feiten over AGT-34 (V1, V3, V7, V9).** Definitie: `sentinel/config/`. Rechten na S4: Contents read, Metadata read, Pull requests read, Issues read & write; tot S4 draait kan hij technisch goedkeuren. Bereik: vanaf de laatste geslaagde review van dat type, anders de hele PR. Aanroep: een regel die begint met `@<APP_SLUG>`, door een account in `ALLOWED_USERS` dat owner, member of collaborator is.
7. **CI-commentaar (V6).** De gate-uitslag op de PR is een spoor voor Carlo en Jira, geen invoer voor Sentinel.
8. **`review-geslaagd` pas na de laatste review.** Een taak krijgt het label pas als alle reviews voor die head klaar zijn (bij een risicotaak ook de securityreview). ACT-33.9 legt per review de uitkomst vast; de nieuwe stap ACT-33.19 zet het label.
9. **ADR-status.** ADR-005, ADR-002 en ADR-003 vervallen; PRP-237 en PRP-243 zijn uitgevoerd; G-10 vervalt, G-11 aangepast.

## 3. Geraakte rijen

### 3.1 register.yaml

| Plek | Nu (0.8) | Voorstel |
| --- | --- | --- |
| meta | versie 0.8 | 0.9; `wijziging_chg209` met verwijzing naar ADR-007, ADR-008 en B-201 |
| besluiten | B-200 | B-201 (nieuw, bij akkoord): akkoord op CHG-209; besluit van Carlo 2026-12-14: grens voor 👀 is 5 minuten na het eerste verzoek |
| ROL-22 (r.82) | "...feature-PR naar main openen, @ck-sentinel-commentaar plaatsen, gate-uitslag als PR-commentaar..." | "...feature-PR naar main openen, reviewverzoeken plaatsen als eigen regel `@<APP_SLUG> <type> review` (één tegelijk, ACT-33.15), gate-uitslag als PR-commentaar (spoor)..." |
| ROL-29 | "...bereik = de PR (base..head); uitkomst als PR-commentaar met besluit en P0..P3 (ASM-211); leest code, schrijft commentaar, pusht, merget en keurt niet goed (B-200 vraag C20)..." | "Codereview op elke taak-PR; securityreview op de feature-PR en op een risicotaak-PR, op een moment volgens ASM-233 (te bevestigen); via `@<APP_SLUG>` op GitHub. Bereik: vanaf de laatste geslaagde review van hetzelfde type door de eigen bot, anders de hele PR (merge-base tot head). Uitkomst: één uitkomst met marker (type, sha, base, verdict `approved`, `changes` of na S8 `incomplete`; na S1 tellingen per ernst); ernst critical..info; ontwerpafwijkingen en vragen als 'Open vragen'; grote wijzigingen in delen (S7). Pusht en merget niet; keurt niet goed (na S4 ook technisch niet). Bezet door AGT-34; AGT-29 buiten de loop." (V1, V2, V3, V9, V10, V11) |
| AGT-34 | label "nieuw; bestaat volgens ROL-01 (ASM-211), niet geverifieerd"; definitie "...reageert op @ck-sentinel ...; alleen leesrechten ... (aanname tot F1); definitie en draaiwijze onbekend (OPEN-226)" | label "feit (ADR-007, F1 beantwoord 2026-12-14)"; definitie "zelfgehoste GitHub App, webhook-server op de NAS van ROL-01 (Docker), reviewt met `claude -p`, alleen lezen; bron `/home/carlo/Development/docker/sentinel`, definitie `sentinel/config/` (geldend voor de loop; vier gedeelde skills gelijktrekken, S6); aanroep: een regel die begint met `@<APP_SLUG> code review` of `@<APP_SLUG> security review`, buiten citaten en codeblokken, door een account in `ALLOWED_USERS` dat owner, member of collaborator is; bots en anderen stil genegeerd; 👀 bij wachtrij, weg na afloop; één job tegelijk, lock per PR; een tweede verzoek terwijl de job wacht of loopt wordt stil genegeerd; rechten nu Contents read, Metadata read, Pull requests read & write, Issues read & write; na S4 Pull requests read" (V1, V7, V9) |
| CAP-88 (r.194) | "@ck-sentinel-verzoek plaatsen, op de uitkomst wachten, gate-uitslag als PR-commentaar" | "reviewverzoek plaatsen (één tegelijk), op de uitkomst wachten, verzoek afsluiten; gate-uitslag als PR-commentaar (spoor)" |
| systemen "GitHub en CI" | "...anders de lokale gate-runner als CI met uitslag als PR-commentaar..." | erbij: "de gate-uitslag op de PR is een spoor voor ROL-01 en Jira; Sentinel ziet geen CI en leest geen PR-commentaar" (V6) |
| systemen (nieuw) "Sentinel-server" | — | "zelfgehoste GitHub App op de NAS van ROL-01; afhankelijk van beschikbaarheid en het Claude-abonnement van ROL-01; code van het project gaat naar de NAS en naar Claude (ADR-007 Gevolgen)"; label feit (ADR-007) |
| werkmiddel review-poll | "elke 30 s via gh ...; time-out 2 min (eyes) en 15 min (uitkomst)" | "elke 30 s via `gh`. Per ronde eerst de uitkomst-, skip- of fout-marker, daarna 👀. Uitkomst = een uitkomst van `<APP_SLUG>[bot]` (vóór S4 een PR-review, na S4 een PR-commentaar), ingediend na het eerste verzoek van deze review, met marker van het gevraagde type en `sha` = head; vóór S1/S2 is een commentaar van de bot dat begint met 'Sentinel:' zonder marker een fout. Meldt aan AGT-08: uitkomst, skip, `too_big`, fout, '👀 weg zonder uitkomst', 'geen 👀 binnen 5 min na het eerste verzoek' (alleen vóór een nieuw verzoek) of '180 min na het eerste verzoek'. Na een nieuw verzoek wacht hij op uitkomst of fout, ook zonder 👀. Ander commentaar is data." (V4, V14; besluit 5 min; ADR-007 besluit 3) |
| skill sentinel-review (r.201) | opmerking "...de cloud-Sentinel geeft volgens aanname hetzelfde formaat (B-200 vraag C19, ASM-211)" | opmerking "...buiten de loop (CHG-208); de cloud-Sentinel gebruikt deze skill niet; zijn formaat staat in ADR-007 (marker; ernst critical..info, omgezet volgens r.125)" |
| skill verdict-normalization | input "PR-commentaar van AGT-34 (identiteit, tijd, head-sha), uitkomst van AGT-31"; validatie "...onleesbaar = ONVOLLEDIG, één keer opnieuw vragen..." | input "marker en tekst van de uitkomst van AGT-34"; output "verdict uit de marker; ernst omgezet: critical = P0, high = P1, medium = P2, low en info = P3; 'Open vragen' gesplitst: ontwerp en gewijzigde regel- of ontwerpbestanden → Atlas (ACT-33.11), eisen en acceptatiecriteria → Socrates via de vragenstroom (ACT-33.16); notities (vaste beperkingen) en aantal delen apart, voor Jira"; validatie "ONVOLLEDIG = verdict `incomplete` of geen geldige marker; `too_big` → GOV-37 (d); skip = geslaagd als de vorige marker voor die head `approved` is; P0/P1 altijd herstel; P2/P3 naar triage; max. 2 herstelrondes per PR" (V2, V5, V11, V13) |
| skill pr-lifecycle | output "... @ck-sentinel-commentaar, gate-uitslag als PR-commentaar ..." | "... reviewverzoek als eigen regel `@<APP_SLUG> <type> review` (ACT-33.15), alleen als er geen ander verzoek open is (ASM-232); bij een eenmalige override `parts=<n>`; gate-uitslag als PR-commentaar (spoor)" (V7, V12) |
| skill jira-taakstroom | validatie "...ASM-224..." | erbij: label `review-bezig` met tijdstip in een Jira-commentaar (ASM-232); per review een commentaar met type, head, uitkomst (geslaagd, afgekeurd, overgeslagen), notities en, bij een review in delen, het aantal delen en hun grenzen (ADR-007 besluit 5) |
| ASM-211 | status "aanname tot F1" | status "vervangen door feiten en besluiten in ADR-007 (F1 beantwoord 2026-12-14)"; tekst blijft historisch |
| ASM-219 | "gh in de loop gebruikt het agent-account zonder merge-rechten (V8)..." | erbij: "Dat account staat in `ALLOWED_USERS` en is collaborator, anders negeert Sentinel het verzoek; of 'collaborator, wel pushen, geen merge-rechten' op GitHub te scheiden is, is niet nagelopen (ADR-008 Open, FND-276)"; status "na te lopen (OPEN-230)" |
| ASM-222 | "...AGT-32 zet sha en uitslag als PR-commentaar vóór het reviewverzoek, zodat Sentinel 'CI ontbreekt, lokale gates groen op <sha>' kan melden..." | "...AGT-32 zet sha en uitslag als PR-commentaar, als spoor voor ROL-01 en Jira; Sentinel ziet geen CI en leest geen PR-commentaar (V6)..." |
| ASM-224 | "Labels: devloop; geblokkeerd (wacht op ROL-01, een ontwerp, een herstel, of backend op frontend; ...: ACT-31.4, 33.9, 36.1, 36.7); wacht-op-voorganger ...; review-geslaagd." | "Labels: devloop; geblokkeerd (wacht op ROL-01, een ontwerp, een herstel, een eisvraag uit de review (ACT-33.16), of backend op frontend; AGT-32 haalt het weg als de reden vervalt: ACT-31.4, 33.16, 33.19, 36.1, 36.7); wacht-op-voorganger (ACT-32.9, weg in ACT-33.13); review-geslaagd (pas na de laatste review voor die head, ACT-33.19); review-bezig (ASM-232)." |
| ASM-229 | ongewijzigd | ongewijzigd (V8 wordt opgelost door S5 in Sentinel; het model leest al uit de basis) |
| ASM-232 (nieuw) | — | "Welk reviewverzoek open is, houdt de loop in Jira bij: label `review-bezig` op de taak (taak-PR) of het epic (feature-PR), met een Jira-commentaar met tijdstip, type, PR en head. AGT-32 zet het bij ACT-33.15 (bij ACT-33.3 blijft het staan, met nieuw tijdstip) en haalt het weg in ACT-33.17 (verzoek afsluiten), op elk pad waarop het verzoek eindigt: genormaliseerde uitkomst, skip, `too_big`, tweede mislukking of 180 min; bij een oud verzoek dat nog loopt (X18) en de keuze "stoppen" haalt AGT-32 het weg na het besluit. X15 zoekt in het hele Jira-project; is het label ouder dan 180 min, dan kijkt AGT-32 op GitHub (ACT-33.18): geen open job → label weg; wel een open job → GOV-37 (a). Na een herstart hervat AGT-08 de poll van het open verzoek." Status: te bevestigen (vraag 1) |
| ASM-233 (nieuw) | — | "'Pas na de uitkomst van de codereview' (ADR-007 besluit 3) betekent: bij een risicotaak vraagt de loop de securityreview pas als de codereview van die taak voor de huidige head geslaagd is, na eventuele herstelrondes. Een review die ROL-01 bewust overslaat (GOV-37 d), telt voor die head als gedaan. Een nieuwe commit maakt eerdere uitkomsten ongeldig; na een securityafkeur volgt na het herstel eerst weer een codereview." Status: te bevestigen (vraag 2) |
| OPEN-226 | "open (feitvraag F1, niet beantwoord ...)" | "beantwoord (2026-12-14): zelfgehoste GitHub App, `/home/carlo/Development/docker/sentinel`; feiten in ADR-007" |
| OPEN-230 (nieuw) | — | "Is `APP_SLUG` gelijk aan `ck-sentinel`, en staat het account van de loop in `ALLOWED_USERS` en is het collaborator?" wie ROL-01; status open (ADR-007 Open) |
| GOV-37 ook_bij | "...review komt niet of blijft onleesbaar na herhaling (PRC-33)..." | "...review mislukt twee keer (fout-marker, 👀 weg zonder uitkomst of ONVOLLEDIG na een nieuw verzoek), geen uitkomst 180 min na het eerste verzoek, of een oud open verzoek blijkt nog te lopen (GOV-37 a); P0/P1 na 2 herstelrondes (b); featurebranch uitgecheckt (c); te grote wijziging `too_big`, meer dan 4000 regels (d), met de keuzes opsplitsen, eenmalige override met meer delen, of doorgaan zonder deze review (risico voor ROL-01; telt voor die head als gedaan)..." |
| activiteiten en raci | zie §3.2 | gewijzigd: ACT-32.6, 33.1, 33.2, 33.3, 33.4, 33.9, 33.11, 34.6, 34.7; nieuw: ACT-33.14..33.19 |
| korte_namen | — | CHG-209, B-201, ASM-232, ASM-233, OPEN-230, ACT-33.14..33.19 |

### 3.2 Activiteiten en RACI (register en procesbeschrijvingen)

| ACT | Nu | Voorstel |
| --- | --- | --- |
| ACT-32.6 | "Pushen, taak-PR openen, review vragen"; "...`@ck-sentinel code review` (+ `security review` bij een risico, C15); commentaar in Jira"; RACI skills "pr-lifecycle, pr, risk-triggers (voor het securityverzoek)" | "Pushen en taak-PR openen"; resultaat "push; taak-PR naar de featurebranch (hersteltaak: bestaande PR); gate-uitslag als PR-commentaar (spoor, V6); commentaar in Jira"; vervolg PRC-33 met type `code`; RACI skills "pr-lifecycle (nieuw), pr (koppelen)" |
| ACT-33.15 (nieuw) | — | "Reviewverzoek plaatsen"; AGT-32; input "PR, type (code of security), head; geen ander verzoek open (X15)"; resultaat "eigen regel `@<APP_SLUG> <type> review` (bij override `parts=<n>`); label `review-bezig` en commentaar met tijdstip (ASM-232)"; vervolg ACT-33.1 en ACT-33.2 (parallel) |
| ACT-33.18 (nieuw) | — | "Oud reviewverzoek nalopen"; AGT-32; input "label `review-bezig` ouder dan 180 min"; resultaat "op GitHub: is er voor dat verzoek nog een job (👀, geen uitkomst)? Nee: label weg. Ja: GOV-37 (a)"; vervolg X18 |
| ACT-33.1 | "eyes, daarna reviewcommentaar (ASM-211)"; RACI skills "cloud-definitie (onbekend, OPEN-226)" | "👀 bij de wachtrij; één uitkomst met marker, in delen bij meer dan 400 regels (S7); bij een fout een commentaar met fout-marker (na S2) of 'Sentinel: ...'; 👀 weg na afloop (ADR-007). Extern: de cloud-Sentinel, geen agent die de loop start"; RACI skills "definitie `sentinel/config/` (ADR-007)" |
| ACT-33.2 | "... time-out (geen 'eyes' binnen 2 min, geen uitkomst binnen 15 min) ..." | "uitkomst, skip, `too_big`, fout, '👀 weg zonder uitkomst', 'geen 👀 binnen 5 min na het eerste verzoek' (alleen vóór een nieuw verzoek) of '180 min na het eerste verzoek'; per ronde eerst uitkomst, skip of fout, dan 👀; na een nieuw verzoek wachten op uitkomst of fout, ook zonder 👀" (V4, V14, besluit 5 min) |
| ACT-33.3 | "Reviewverzoek opnieuw plaatsen"; input "time-out of onleesbare uitkomst" | input "eerste mislukking: geen 👀 binnen 5 min, 👀 weg zonder uitkomst, fout-marker (niet `too_big`) of ONVOLLEDIG"; resultaat "één nieuw verzoek per review; label `review-bezig` blijft staan, tijdstip in het commentaar bijgewerkt (geen gat waarin een ander verzoek kan starten)"; vervolg ACT-33.2 |
| ACT-33.17 (nieuw) | — | "Reviewverzoek afsluiten"; AGT-32; input "einde van het verzoek: genormaliseerde uitkomst (approved of changes), skip, `too_big`, tweede mislukking (ook ONVOLLEDIG na een nieuw verzoek) of 180 min"; resultaat "label `review-bezig` weg; commentaar met de uitkomst"; vervolg X17 |
| ACT-33.4 | "besluit, P0..P3 per bevinding, ontwerpafwijkingen apart; onleesbaar = ONVOLLEDIG" | "verdict uit de marker; ernst omgezet (critical = P0, high = P1, medium = P2, low en info = P3); 'Open vragen' gesplitst (ontwerp en regelbestanden → ACT-33.11, eisen → ACT-33.16); notities en delen voor Jira; ONVOLLEDIG = `incomplete` of geen geldige marker" |
| ACT-33.16 (nieuw) | — | "Eisvraag doorzetten"; AGT-08; input "vraag over eisen of acceptatiecriteria uit 'Open vragen'"; resultaat "vraag via de vragenstroom (PRC-27) naar Socrates; de taak wacht met label `geblokkeerd` tot het antwoord er is (besluit 8 = vraag 8 van model 0.7: een productkeuze wacht, alleen de afhankelijke taak staat stil; register ACT-27.5, GOV-45; verantwoordelijkheden.md); AGT-32 haalt het label weg na het antwoord; wijkt de code volgens het antwoord af van een acceptatiecriterium, dan wordt dat een bevinding die altijd hersteld wordt (X2)"; vervolg X19 |
| ACT-33.11 | input "afwijking uit de review of kwestie uit ACT-33.5" | input "'Open vragen' over ontwerp of gewijzigde regel- en ontwerpbestanden, of kwestie uit ACT-33.5" (V11, V13) |
| ACT-33.9 | "Review geslaagd vastleggen"; "label `review-geslaagd` op de oorspronkelijke taak; hersteltaak Done ..." | "Reviewuitkomst vastleggen"; resultaat "Jira-commentaar per review: type, head, geslaagd of bewust overgeslagen (GOV-37 d), overgeslagen P2/P3 met reden, notities en delen"; vervolg X13 |
| ACT-33.14 (nieuw) | — | "Securityreview vragen"; AGT-32; input "risicotaak, codereview voor deze head geslaagd of bewust overgeslagen, securityreview voor deze head nog niet geslaagd of overgeslagen (ASM-233)"; resultaat "type `security`"; vervolg X15 |
| ACT-33.19 (nieuw) | — | "Taak review-geslaagd zetten"; AGT-32; input "alle reviews voor deze head geslaagd of bewust overgeslagen (X13 nee), taak-PR"; resultaat "label `review-geslaagd` op de oorspronkelijke taak; een hersteltaak gaat op Done en haalt `geblokkeerd` van de oorspronkelijke taak; hersteltaken tellen niet mee in X7 en PRC-34"; vervolg X12 |
| ACT-34.6 | "Feature-PR openen en securityreview vragen"; "... `@ck-sentinel security review`" | "Feature-PR openen"; resultaat "push, PR naar main met Feature Brief"; vervolg ACT-34.7 |
| ACT-34.7 | "Securityreview afhandelen (deelproces PRC-33)" | "Securityreview afhandelen"; deelproces PRC-33 met type `security`; het verzoek gaat via X15 en ACT-33.15 |

RACI nieuw (allemaal A ROL-30 tenzij anders, I AGT-08): ACT-33.14 R AGT-32, cap CAP-88, skills pr-lifecycle, risk-triggers. ACT-33.15 R AGT-32, A ROL-22, cap CAP-88, skills pr-lifecycle, jira-taakstroom. ACT-33.16 R AGT-08, A ROL-02, C AGT-09/AGT-02, cap CAP-68, skills question-pack. ACT-33.17 R AGT-32, cap CAP-88, CAP-87, skills jira-taakstroom. ACT-33.18 R AGT-32, besl "mechanisch; open job: GOV-37", cap CAP-88, skills pr-lifecycle. ACT-33.19 R AGT-32, cap CAP-87, skills jira-taakstroom.

### 3.3 PRC-33 (vervangt versie 1.0 door 1.1)

| Sectie | Nu | Voorstel |
| --- | --- | --- |
| Trigger, start | "reviewverzoek op een taak-PR (ACT-32.6) of de feature-PR (ACT-34.6)" | "PR klaar voor review: taak-PR met type code (ACT-32.6), risicotaak-PR met type security (ACT-33.14), feature-PR met type security (ACT-34.6)" |
| Input en output | "Input: PR met `@ck-sentinel`-verzoek, head-sha. Output: ..." | "Input: PR, type, head. Output: reviewuitkomst vastgelegd; bij een taak-PR na de laatste review `review-geslaagd` en merge in de featurebranch; of hersteltaak, eisvraag of escalatie" |
| Activiteiten | zie §3.2 | ACT-33.1..33.7, 33.9..33.19 |
| Beslissingen | X1, X0, X8, X9, X2, X6, X10, X12, X11, X7 | erbij X15 (ander verzoek open?), X18 (oud verzoek nog open op GitHub?), X16 (al een nieuw verzoek?), X17 (soort uitkomst), X19 (ook ontwerpvragen?), X13 (nog een review nodig voor deze head?); GOV-37 (d) nieuw; GOV-37 (a) ook bij een oud open verzoek |
| Uitzonderingen en loops | zie 1.0 | zie hieronder |
| Aannames en open vragen | "ASM-211 (formaat en rechten, aanname tot F1), ASM-214, ASM-218, ASM-223, ASM-224; OPEN-226" | "ASM-214, ASM-218, ASM-223, ASM-224, ASM-232, ASM-233; OPEN-230; feiten over Sentinel: ADR-007" |

**Uitzonderingen en loops (nieuwe tekst):** Per review hoogstens één nieuw verzoek. De eerste mislukking (geen 👀 binnen 5 min na het eerste verzoek, 👀 weg zonder uitkomst, een fout-marker of ONVOLLEDIG) geeft dat ene nieuwe verzoek. Daarna is een ontbrekende 👀 geen mislukking: het nieuwe verzoek kan stil genegeerd zijn omdat de eerste job nog loopt; de loop wacht op een uitkomst of fout. Een tweede fout-marker, 👀 weg zonder uitkomst of ONVOLLEDIG geeft GOV-37 (a). Geen uitkomst 180 min na het eerste verzoek: GOV-37 (a). Nooit twee verzoeken tegelijk, ook niet over features heen (X15, ASM-232); een label `review-bezig` ouder dan 180 min wordt op GitHub nagelopen (ACT-33.18), zodat X15 niet eeuwig wacht. Elk pad waarop het verzoek eindigt, loopt via ACT-33.17 (label weg); bij een nieuw verzoek binnen dezelfde review (ACT-33.3) blijft het label staan, zodat er geen gat is waarin een ander verzoek start; een nieuw verzoek na een escalatie of override gaat weer via X15. Na `changes` reviewt Sentinel de hele PR opnieuw als er van dat type nog geen `approved` is, anders vanaf de laatste geslaagde review. "Gedaan" geldt per head: een nieuwe commit maakt eerdere uitkomsten ongeldig. Er is geen terugval op de lokale Sentinel.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37a{{"GOV-37 Escalatie: review mislukt, 180 min verstreken of oud verzoek loopt nog"}}
    G37b{{"GOV-37 Escalatie: P0 of P1 na 2 rondes"}}
    G37c{{"GOV-37 Escalatie: featurebranch uitgecheckt"}}
    G37d{{"GOV-37 Escalatie: wijziging te groot voor de review"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A4["ACT-33.4 Uitkomst normaliseren"]
    A16["ACT-33.16 Eisvraag doorzetten (PRC-27)"]
  end
  subgraph poll["AGT-33 Poll-subagent"]
    A2["ACT-33.2 Op de uitkomst wachten met review-poll"]
  end
  subgraph sen["AGT-34 Sentinel cloud"]
    A1["ACT-33.1 Review uitvoeren"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A11["ACT-33.11 Ontwerpafwijking of ontwerpkwestie beoordelen"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A5["ACT-33.5 P2 en P3 beoordelen"]
    A6["ACT-33.6 Hersteltaak beschrijven"]
  end
  subgraph neo["AGT-30 Neo"]
    A12["ACT-33.12 Mergeconflict oplossen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A18["ACT-33.18 Oud reviewverzoek nalopen"]
    A15["ACT-33.15 Reviewverzoek plaatsen"]
    P1{"+"}
    A3["ACT-33.3 Reviewverzoek opnieuw plaatsen"]
    A17["ACT-33.17 Reviewverzoek afsluiten"]
    A7["ACT-33.7 Hersteltaak in Jira zetten"]
    A9["ACT-33.9 Reviewuitkomst vastleggen"]
    A14["ACT-33.14 Securityreview vragen"]
    A19["ACT-33.19 Taak review-geslaagd zetten"]
    A10["ACT-33.10 Taak in de featurebranch mergen"]
    A13["ACT-33.13 Wachtende opvolgers vrijgeven"]
  end
  S(["PR klaar voor review, met type code of security"]) --> X15{"ander reviewverzoek open (label review-bezig)?"}
  X15 -.->|"ja, jonger dan 180 min: wachten"| X15
  X15 -->|"ja, ouder dan 180 min"| A18 --> X18{"oud verzoek nog open op GitHub?"}
  X18 -->|"nee: label weg"| X15
  X18 -->|"ja"| G37a
  X15 -->|"nee"| A15 --> P1
  P1 --> A1
  P1 --> A2 --> X1{"uitkomst van de poll"}
  X1 -->|"geen 👀 binnen 5 min na het eerste verzoek"| A3
  X1 -->|"fout of 👀 weg zonder uitkomst"| X16{"al een nieuw verzoek gedaan?"}
  X1 -->|"geen nieuwe commits, vorige niet approved: onvolledig"| X16
  X16 -->|"nee"| A3 --> A2
  X16 -->|"ja"| A17
  X1 -->|"geen nieuwe commits met vorige approved, of te groot"| A17
  X1 -->|"180 min na het eerste verzoek"| A17
  X1 -->|"geldige uitkomst"| A4 --> X0{"verdict"}
  X0 -->|"incomplete of geen geldige marker, nog geen nieuw verzoek"| A3
  X0 -->|"incomplete of geen geldige marker, al een nieuw verzoek"| A17
  X0 -->|"approved of changes"| A17
  A17 --> X17{"waarom afgesloten?"}
  X17 -->|"tweede mislukking of 180 min"| G37a
  X17 -->|"te groot: too_big"| G37d
  X17 -->|"geen nieuwe commits, vorige approved"| A9
  X17 -->|"approved of changes"| X8{"open vragen?"}
  X8 -->|"alleen ontwerp of regelbestanden"| A11 --> X9{"besluit Atlas"}
  X8 -->|"eisen, eventueel ook ontwerp"| A16
  A16 -.->|"antwoord"| X19{"ook ontwerpvragen?"}
  X19 -->|"ja"| A11
  X19 -->|"nee"| X2
  X8 -->|"geen"| X2
  X9 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X2
  X9 -->|"code terug"| A6
  X9 -->|"grote afwijking of gat in het plan"| G38
  X2{"bevindingen en rondes"}
  X2 -->|"geen bevindingen"| A9
  X2 -->|"alleen P2 of P3, al 2 rondes"| A9
  X2 -->|"P0 of P1, al 2 rondes"| G37b
  X2 -->|"bevindingen, nog geen 2 rondes"| A5 --> X6{"iets op te lossen?"}
  A5 -.->|"ontwerpkwestie"| A11
  X6 -->|"ja"| A6
  X6 -->|"nee"| A9
  A6 --> A7 --> E1(["Herstel via PRC-31, 32 en een nieuwe review op dezelfde PR"])
  A9 --> X13{"nog een review nodig voor deze head?"}
  X13 -->|"ja: risicotaak, security nog niet geslaagd of overgeslagen"| A14 --> X15
  X13 -->|"nee"| X10{"taak-PR of feature-PR?"}
  X10 -->|"feature-PR"| E5(["Terug naar PRC-34, ACT-34.11"])
  X10 -->|"taak-PR"| A19 --> X12{"featurebranch ergens uitgecheckt?"}
  X12 -->|"ja"| G37c
  X12 -->|"nee"| A10 --> X11{"conflict?"}
  X11 -->|"ja"| A12 --> E7(["Via ACT-31.7 op Tests, daarna PRC-32 en 33: nieuwe commit vraagt nieuwe review"])
  X11 -->|"nee"| A13 --> X7{"alle taken zonder hersteltaken review-geslaagd?"}
  A13 -.->|"opvolger"| E9(["PRC-32, ACT-32.8 voor de opvolger"])
  X7 -->|"ja"| E2(["PRC-34"])
  X7 -->|"nee"| E3(["Wachten op de andere taken"])
  G37a -.->|"opnieuw vragen"| X15
  G37a -->|"stoppen"| E4(["Taak of feature gestopt"])
  G37b -.->|"extra ronde"| A6
  G37b -->|"stoppen"| E4
  G37c -.->|"opnieuw na vrijgeven"| X12
  G37c -->|"stoppen"| E4
  G37d -->|"opsplitsen"| E10(["Atlas en de loop delen de feature in twee feature-PR's"])
  G37d -.->|"eenmalige override met meer delen"| X15
  G37d -->|"doorgaan zonder deze review, telt voor deze head als gedaan"| A9
  G38 -.->|"afwijking aanvaard"| X2
  G38 -.->|"code terug naar plan"| A6
  G38 -->|"planwijziging of stoppen"| E4
```

Opmerkingen bij het diagram:
- Bij G37a "stoppen" is het label `review-bezig` al weg (ACT-33.17). Bij een oud verzoek dat nog loopt (X18) blijft het staan tot Carlo kiest; dan is alleen "stoppen" of "wachten tot de job klaar is" zinvol ("opnieuw vragen" wordt stil genegeerd zolang die job loopt). Bij "stoppen" haalt AGT-32 het label weg.
- Een skip-melding ("geen nieuwe commits") terwijl de vorige marker voor die head niet `approved` is, telt als ONVOLLEDIG (X1 → X16).
- Antwoordt Socrates op een eisvraag (ACT-33.16) dat de code afwijkt van een acceptatiecriterium, dan komt dat als bevinding in X2 en wordt het altijd hersteld, zoals P0/P1 (een niet gehaald criterium is niet geslaagd, besluit 12c van 0.7).

### 3.4 PRC-32, PRC-34, PRC-35 (alleen geraakte rijen)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| PRC-32 r.16 (Input en output) | "Output: In Review, taak-PR naar de featurebranch met `@ck-sentinel`-verzoek; of terug naar In Progress." | "Output: In Review, taak-PR naar de featurebranch, klaar voor de codereview (PRC-33); of terug naar In Progress." |
| PRC-32 diagram, knoop A6 | `A6["ACT-32.6 Pushen, taak-PR openen, review vragen"]` | `A6["ACT-32.6 Pushen en taak-PR openen"]` |
| PRC-32 diagram, knoop PR | `PR[("taak-PR met @ck-sentinel")]` | `PR[("taak-PR")]` |
| PRC-32 diagram, eind E2 | `E2(["PRC-33 voor deze taak"])` | `E2(["PRC-33 met type code"])` |
| PRC-32 tabel ACT-32.6 | zie §3.2 | zie §3.2 |
| PRC-34 diagram, knoop A6 | `A6["ACT-34.6 Feature-PR openen en securityreview vragen"]` | `A6["ACT-34.6 Feature-PR openen"]` |
| PRC-34 diagram, knoop C1 | `C1["ACT-34.7 Securityreview afhandelen (deelproces PRC-33)"]` | `C1["ACT-34.7 Securityreview afhandelen (PRC-33, type security)"]` |
| PRC-34 tabel ACT-34.6, ACT-34.7 | zie §3.2 | zie §3.2 |
| PRC-34 tekst | "Gaat main verder ..." | erbij: "Een feature boven 4000 gewijzigde regels is te groot voor de securityreview: GOV-37 (d) in PRC-33, met de keuzes opsplitsen, eenmalige override of doorgaan zonder deze review." |
| PRC-35 uitzonderingen | — | erbij: "De twee features delen één Sentinel: hun reviewverzoeken gaan na elkaar (PRC-33 X15, ASM-232)." |
| Versies | PRC-32, 33, 34, 35: 1.0 | 1.1 elk, met een regel in de wijzigingshistorie (CHG-209) |

### 3.5 Andere bestanden

| Bestand | Wijziging |
| --- | --- |
| `voorstellen.md` | PRP-230: "aangenomen; inhoud volgens CHG-209 (5 min vóór het nieuwe verzoek, wachten tot 180 min, volgorde uitkomst eerst)". PRP-233: "aangenomen; formaat volgens ADR-007 besluit 4-5". PRP-237 en PRP-243: "uitgevoerd: ADR-007 en ADR-008 geaccepteerd 2026-12-14". Nieuw PRP-248: "Sentinel-wijzigingen S0-S9 (door Carlo, in de Sentinel-repo)", FND-275, 277, 278 |
| `bevindingen.md` | FND-252: "besloten (F1 beantwoord)". Nieuw: FND-275 (draaiende versie gebruikt `o.paginate`; zonder S0 faalt mogelijk elke review; ADR-007 Open), FND-276 (spanning ASM-219: collaborator en pushen, maar geen merge-rechten; niet nagelopen), FND-277 (tot S4 kan de App technisch goedkeuren: vr. 20 niet technisch afgedwongen), FND-278 (tot S1/S2 herkent review-poll een fout alleen aan "Sentinel:" zonder marker) |
| `open-vragen.md` | F1: beantwoord (2026-12-14); C18: "bijgesteld door ADR-007 en CHG-209: 5 min voor 👀 na het eerste verzoek, wachten tot 180 min"; C19, C20: "bijgesteld door ADR-007 (formaat, rechten na S4)"; vragen van CHG-209 met antwoorden |
| `doorvoerlijst.md` | stap 1 en 2: gedaan (F1, ADR-007, ADR-008, 2026-12-14); stap 2 erbij: `04-gates` G-10 vervalt, G-11 aangepast (maker van pakket 1). Stap 3: erbij V15 (Atlas mikt op taak-PR's van hoogstens circa 400 regels, geen harde grens). Nieuwe stap vóór de eerste run: Carlo voert S0, S1, S2, S4, S5, S6, S7, S8, S9 door in `/home/carlo/Development/docker/sentinel` (S3 vervalt) en loopt OPEN-230 na (slug, `ALLOWED_USERS`, collaborator) |
| `ORGANISATIE.md`, overzichten | opnieuw afgeleid uit het register (rijen AGT-34, ROL-22, ROL-29, CAP-88, ACT-33.x, GOV-37, systemen, labels) |
| `wijzigingen.md` | één regel CHG-209 |

## 4. Nieuwe ID's

Gereserveerd, niet hergebruiken: CHG-209, B-201, ACT-33.14..33.19, ASM-232, ASM-233, OPEN-230, FND-275..278, PRP-248. Daarna vrij: CHG-210, B-202, ASM-234, OPEN-231, FND-279, PRP-249.

| ID | Korte naam |
| --- | --- |
| CHG-209 | rechtzetting volgens ADR-007 en ADR-008 |
| B-201 | akkoord CHG-209 |
| ACT-33.14 | securityreview vragen |
| ACT-33.15 | reviewverzoek plaatsen |
| ACT-33.16 | eisvraag doorzetten |
| ACT-33.17 | reviewverzoek afsluiten |
| ACT-33.18 | oud reviewverzoek nalopen |
| ACT-33.19 | taak review-geslaagd zetten |
| ASM-232 | label review-bezig |
| ASM-233 | security na geslaagde codereview |
| OPEN-230 | slug en account Sentinel |
| FND-275 | Sentinel-versie paginate |
| FND-276 | collaborator zonder merge-rechten |
| FND-277 | goedkeuren tot S4 |
| FND-278 | fout herkennen vóór S1/S2 |
| PRP-248 | Sentinel-wijzigingen S0-S9 |

## 5. Rollen en skills (controle)

- Geen nieuwe agent of rol. AGT-32 krijgt ACT-33.14, 33.15, 33.17, 33.18, 33.19; AGT-08 ACT-33.16.
- Onafhankelijke controle blijft: Sentinel reviewt, Atlas en Socrates beantwoorden de open vragen, de taakplanner beoordeelt P2/P3.
- Skills geraakt: verdict-normalization, pr-lifecycle, jira-taakstroom, sentinel-review (opmerking) (§3.1); question-pack voor ACT-33.16.

## 6. Vragen aan Carlo

Alleen voor wat ik zelf invulde; de rest is beslist in CHG-208, ADR-007, ADR-008 of jouw aanvulling over 👀. Beide samen vormen het akkoord op CHG-209.

1. Houdt de loop in Jira met een label "review-bezig" bij welk reviewverzoek open staat, zodat er ook na een herstart nooit twee tegelijk lopen? Het gaat om: je regel "nooit twee reviewverzoeken tegelijk" moet ook gelden als de sessie herstart, en Jira is het geheugen van de loop. Bij ja kan een label blijven staan als iets misloopt; daarom krijgt het een tijdstip, en is het ouder dan 3 uur, dan kijkt de loop op GitHub of het verzoek nog loopt (zo niet: label weg; wel: jij beslist). Advies: ja. Bij nee: de hoofdsessie houdt het alleen in haar sessie bij en kijkt na een herstart op GitHub of er nog een 👀 staat; maar een ontbrekende 👀 betekent niet altijd dat de review klaar is, dus dan kunnen er toch twee verzoeken tegelijk lopen, en het tweede wordt stil genegeerd.
2. Je zei bij ADR-007 (antwoord 3): de securityreview komt "pas na de uitkomst van de codereview". Bedoel je: pas als de codereview van die taak geslaagd is, dus na eventuele herstelrondes? Het gaat om: een nieuwe commit maakt een eerdere review ongeldig, dus een securityreview vóór het herstel moet nog eens. Bij ja komt na een securityafkeur en het herstel eerst weer een codereview, en dan pas weer de securityreview; de cyclus van een risicotaak wordt daardoor langer. Advies: ja. Bij nee: de securityreview volgt direct op de uitkomst van de codereview, ook bij afkeur, en na elke herstelronde opnieuw; in het model komt de stap "securityreview vragen" dan direct na het normaliseren van de codereview, vóór de beoordeling van de bevindingen.

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-14 | Voorstel aangemaakt op basis van ADR-007, ADR-008 en de aanvulling van Carlo over 👀 (5 min) | Socrates (AGT-02) |
| 0.2 | 2026-12-14 | Controle socrates-licht en atlas-licht verwerkt: 👀 na het nieuwe verzoek geen mislukking; ACT-33.17 (afsluiten), 33.18 (oud verzoek nalopen), 33.19 (review-geslaagd na de laatste review); overgeslagen review telt als gedaan per head; eis- en ontwerpvragen samen; ROL-22, CAP-88, sentinel-review, RACI ACT-32.6 en 33.1, PRC-32 en PRC-33 secties; vragen herschreven | Socrates (AGT-02) |
| 0.3 | 2026-12-14 | Waarschuwingen nacontrole verwerkt (W1 ACT-33.14 input, W2 skip niet approved = ONVOLLEDIG, W3 antwoord eisvraag als bevinding, W4 G37a bij oud lopend verzoek, W5 review-poll en bron besluit 8); akkoord van Carlo (B-201), doorgevoerd in model 0.9 | Socrates (AGT-02) |
