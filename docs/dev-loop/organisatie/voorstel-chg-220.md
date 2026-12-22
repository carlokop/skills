# Voorstel CHG-220 – Meerdere developers en planning via Jira (aanvulling op CHG-219)

Status: **Goedgekeurd (2026-12-21, Carlo)** op vraag 38-90 (B-211, B-212, B-213). Vraag 39, 45, 49, 54, 55 en 68 met eigen tekst van Carlo; vraag 68 omgedraaid (de volgorde ligt in de workflow); vraag 86 vervallen; vraag 85 met 180 in plaats van 300 minuten. Eindontwerp goedgekeurd (2026-12-21, Carlo, B-214): eindontwerp.html 0.17 · Versie: 1.3 · Datum: 2026-12-21 · Door: Socrates (AGT-02) · Verwerkt in `register.yaml` 0.15 (B-211) en 0.17 (CHG-220b: B-212, B-213)

**Akkoord.** De antwoorden op vraag 38-64 vormen samen het akkoord. Vraag 37 (CHG-219, npm-lock) is met nee beantwoord: eerst zonder lock uitproberen. Open voorwaarde vóór de eerste echte slice-run: OPEN-242 (Carlo bevestigt dat de NAS Sentinel v0.1.5 draait). De eerste echte slice-run met reviews is de proef voor CONCURRENCY 5 (OPEN-243) en meet ook geheugenpiek en npm-processen (OPEN-240).

| | |
| --- | --- |
| Rust op | `register.yaml` 0.14 (B-210); `voorstel-chg-219.md` v1.0; `processen/PRC-39-slice-build.md` 1.0; ADR-007 (r.13, r.20, r.56, r.80, S7); Sentinel-commit `5c59a46`; skills `jira-taakstroom`, `architect-vertical-slices`, `architect-implementation-plan` (r.201-207), `ontwerp-controle`; `agents/devloop/agents/backlog-manager.md` |
| Aanleiding | Eis van Carlo in de sessie (2026-12-21): "kun je in de modellering er alvast vanuit gaan dat er meerdere developers zijn waarbij planning via jira zal verlopen." |
| Verwerkt | 0.2 en 0.3: toetsen socrates-licht en atlas-licht. 1.0: antwoorden van Carlo (2026-12-21). 1.1 en 1.2: aanvulling CHG-220b, toets atlas-licht, nacontrole socrates-licht. 1.3: antwoorden van Carlo op vraag 68-90 (B-213) |
| Wijzigt | Verwerkt in register 0.15, PRC-39 1.1, PRC-27 0.9, de overzichten en `eindontwerp-voorstel-chg-219.html` (0.15); aanvulling CHG-220b in register 0.17, PRC-39 1.3 en het eindontwerp 0.17 (met Loop 1). Agents, skills, werkmiddelen en ADR's blijven ongewijzigd tot de doorvoer (doorvoerlijst, deel CHG-220) |
| Controle | [controle/2026-12-21-voorstel-chg-220.md](controle/2026-12-21-voorstel-chg-220.md); [controle/2026-12-21-chg-220-doorvoer.md](controle/2026-12-21-chg-220-doorvoer.md); [controle/2026-12-21-chg-220b.md](controle/2026-12-21-chg-220b.md) |

**Legenda.** Codes zoals in voorstel CHG-219. **Epic** = samenhangend stuk functionaliteit in Jira; in het sliceplan heet de kolom "epic" (niet "feature", dat in de skills de feature-PR betekent). **Slice-taak** = één Jira-taak voor één hele slice, met een link naar `docs/slices/SL-n.md`. **Projectprofiel**: *solo* of *team*. **Developer** = mens die een slice bouwt. **Reviewjob** = één code- of securityreview bij Sentinel. **[vN]** = vraag N in §8.

## 1. Aanleiding (feiten)

| # | Uitspraak | Bron |
| --- | --- | --- |
| 1 | Carlo wil dat het model uitgaat van meerdere developers en planning via Jira | sessie 2026-12-21 |
| 2 | Zijn eerdere reden voor Jira: het backlog in `docs/backlog` liep tussen worktrees uiteen | sessie 2026-12-21 |
| 3 | De logboeken zijn te groot voor Jira ("tegen de grens van wat ik in jira kan posten") | sessie 2026-12-21 |
| 4 | Zijn ontwerp: epic per feature; per slice één taak die naar het bestand met uitleg verwijst | sessie 2026-12-21 |
| 5 | Het sliceplan kent geen epic per slice; "feature" en "epic-item" hebben in de skills al een andere betekenis | atlas-licht |
| 6 | CHG-219: Jira vervalt (vraag 10), backlog-manager zonder taak in Loop 2 (vraag 11), alleen Carlo start, beantwoordt en merget (vraag 9, 23) | B-210 |
| 7 | Plaatser van een reviewverzoek moet in ALLOWED_USERS staan én owner, member of collaborator zijn; Sentinel draait op Carlo's abonnement en NAS; ADR-007 r.20 "lock per PR" is achterhaald (per PR en type) | ADR-007 (atlas-licht) |
| 8 | Sinds `5c59a46`: langste job 5 + 10 + (rondes + 1) × 12 minuten: 75 bij 10 delen, 123 bij 24; Sentinel controleert bij de start de 180 minuten | atlas-licht |
| 9 | jira-taakstroom wees In Progress zonder toewijzing aan Carlo toe; `jira.json` heeft één accountId en status Tests, per machine buiten git; koppelingen tussen epics bestaan (ACT-30.4) | atlas-licht |
| 10 | Atlassian-v1-endpoint vervalt 2027-03-01 | atlas-licht |
| 11 | Carlo: "er zijn geen harde eisen wie mag mergen. ik wil niet dat agents dit doen. dit doe ik of een andere developer. geen harde eisen van twee reviewers" | sessie 2026-12-21 (vraag 49) |
| 12 | Carlo: serverbelasting tijdens een review is laag; de tokenlimiet is de echte grens; een grote review kan uren duren en andere reviews moeten doorlopen; daarom hoogstens 5 tegelijk; per slice geen limiet | sessie 2026-12-21 (vraag 54, 55) |
| 13 | Carlo: wachten met de codereview tot alle herstel gedaan en goedgekeurd is, en de securityreview pas na de codereview | sessie 2026-12-21 (vraag 55, 64) |
| 14 | Carlo: eerst zonder npm-lock uitproberen | sessie 2026-12-21 (vraag 37) |

## 2. Welke eerdere antwoorden van CHG-219 dit wijzigt (besloten)

| Vraag CHG-219 | Was (B-210) | Nu (B-211) |
| --- | --- | --- |
| 10 Jira vervalt | geen Jira | Jira voor planning, toewijzing en status per slice; logs en besluiten blijven lokaal |
| 11 Backlog-manager vervalt in Loop 2 | geen taak | lichte vorm als enige schrijvende agent naar Jira |
| 2 Spec enige uitvoer van Loop 1 | alleen de spec | plus epic en per slice een Jira-taak |
| 3, 7, 8, 9, 19, 20, 21, 22, 25 | alles bij Carlo | solo ongewijzigd; team per rol (§3.5) |
| 23 Carlo merget | Carlo | een mens merget: Carlo of een andere developer, nooit een agent; geen harde eisen |
| 27-32 Maximum, geheugen, limiet-poort | geen machine genoemd | per machine; limiet-poort per developer |
| 35 Hoogstens 2 slices in de reviewfase | 2 slices tot OPEN-243 | vervallen: geen aparte reviewgrens (een slice in de reviewfase telt wel mee in het maximum per machine, XS3); Sentinel doet hoogstens 5 reviews tegelijk |
| onderbouwing §7 ("4 jobs, 147 min") | onjuist | rechtgezet: per slice één job tegelijk (code, dan security); langste 75 min (10 delen), 123 (24) |
| 37 npm-lock (CHG-219, open) | open | nee: eerst zonder; meetpunt in de eerste echte slice |

## 3. Ontwerp (besloten)

### 3.1 Projectprofielen
| Profiel | Wie | Planning | Akkoorden |
| --- | --- | --- | --- |
| solo | Carlo met agents | Jira | alle akkoorden bij Carlo |
| team | product owner (ROL-01), developers (ROL-32) | Jira | per rol (§3.5) |

Jira is altijd te gebruiken [v39]. ASM-283.

### 3.2 Jira-structuur
| Element | Inhoud | Niet |
| --- | --- | --- |
| Epic | één per samenhangend stuk functionaliteit; link naar het sliceplan; deel-epic als eigen epic met koppeling | geen epic in een epic |
| Slice-taak | één per slice; parent = één epic; titel `SL-n <titel>`; link naar `docs/slices/SL-n.md`; één toegewezen mens; koppeling "wordt geblokkeerd door" per afhankelijkheid; opvolger pas na de merge van zijn voorgangers | geen subtaken, taken per werkpakket of hersteltaken |
| Status [v44] | To Do (ook toegewezen) · In Progress (start tot einde van een run, ook tijdens de reviews) · In Review (run voorbij, slice-PR open, wacht op een besluit) · Klaar voor merge · Done; vervolgrun weer In Progress; geen status Tests | geen labels per stap |
| Commentaar | per statuswissel één korte regel met link, onder het account van de developer wiens sessie schrijft | geen VR/BES, logs of reviewuitkomsten |

### 3.3 Bronnen van waarheid
Inhoud (spec, sliceplan, ontwerp): repo, alleen op main. Planning, toewijzing, status: Jira. Logs, gate-uitslagen, Sentinel-uitkomsten, besluitenlogboek: `.devloop/` per machine en de slice-PR. Geen statuskolom in het sliceplan. ASM-284.

### 3.4 Schrijven naar Jira
- Eén schrijvende agent: de backlog-manager (AGT-32) in een lichte vorm, gestart door de hoofdsessie; eerst lezen, dan alleen het verschil [v43]. Mensen mogen zelf toewijzen en status zetten.
- Alleen op de grenzen van een run: start of vervolgrun (In Progress), einde van de run (Klaar voor merge, In Review of To Do met reden). Niet tijdens de run; de reviewfase is in Jira niet apart te zien [v57].
- Done na de merge: de hoofdsessie zet bij het lezen van de stand en vóór het oppakken slice-taken op Done waarvan de slice-PR gemerged is; wie een opvolger oppakt, kijkt op GitHub [v62].
- Vervalt in jira-taakstroom: taken per werkpakket, hersteltaken, labels per stap, VR/BES, status Tests. De oude regel "In Progress zonder toewijzing → aan Carlo" wordt de regel van §3.6.
- `jira.json` per machine en per developer (eigen accountId), buiten git. De overstap van het v1-endpoint gebeurt samen met de herschrijving van `backlog-manager.md` (OPEN-255).
PRP-255.

### 3.5 Rollen en akkoorden per profiel
| Element | Solo | Team |
| --- | --- | --- |
| ROL-01 | Carlo: alle akkoorden | product owner: spec-PR (GOV-31), productvragen (ook schema, contract of pakket buiten de spec, "toch bouwen", wijzigingsverzoeken van Atlas), scherm (GOV-48), planwijziging of stoppen (GOV-37), securityrisico (GOV-47), model boven grens (GOV-46), release-go (GOV-43) |
| ROL-32 (nieuw) developer | — | mens die een toegewezen slice bouwt; start zijn run (GOV-32); technische vragen, open P2/P3 en eerste escalatie na de run; mag een slice-PR mergen |
| GOV-42 slice-PR mergen | Carlo | een mens: Carlo of een andere developer, nooit een agent; geen branch protection, geen harde eis van een tweede goedkeurder of van wie mergt; de merger kijkt zelf naar de Sentinel-uitkomst en de CI [v49] |

ROL-33 (merger als aparte rol, v0.3) is niet ingevoerd: mergen is een taak van ROL-01 of ROL-32.

**RACI team:**
| Stap of GOV | R | A | Beslisser | Controleur |
| --- | --- | --- | --- | --- |
| ACT-39.24 slice toewijzen of oppakken | ROL-01 of ROL-32; in Carlo's sessie AGT-08 (toewijzen aan Carlo) | ROL-01 | ROL-01 | AGT-08 (XS1, teruglezen) |
| ACT-39.23 slice-status in Jira | AGT-32 (licht) | ROL-30 | script | AGT-08 (leest terug) |
| GOV-32 start (akkoord) | toegewezen mens (ROL-01 of ROL-32) | ROL-01 | toegewezen mens | — |
| ACT-39.4 slice-build starten (uitvoering) | AGT-08 (werkmiddel slice-build) | ROL-02 | toegewezen mens (GOV-32) | limiet-poort |
| GOV-45 / ACT-27.4 vragen na de run | toegewezen mens (technisch), ROL-01 (product) | ROL-01 | idem | — |
| GOV-37 escalatie | toegewezen mens (eerste), ROL-01 (planwijziging, stoppen) | ROL-01 | idem | — |
| GOV-42 / ACT-39.20 slice-PR mergen | ROL-01 of ROL-32 (mens) | ROL-01 | de merger | de merger kijkt zelf naar Sentinel en CI |
| GOV-31 spec-PR mergen | ROL-01 | ROL-01 | ROL-01 | AGT-23 eenvoudscheck |
| GOV-48, GOV-47, GOV-46, GOV-43 | ROL-01 | ROL-01 | ROL-01 | — |

### 3.6 Verdeling van werk
- De slice is de eenheid; onafhankelijke slices kunnen naar verschillende mensen, elk met een eigen werkmap op een eigen machine.
- **Toewijzen (ACT-39.24)** [v39, v45]: staat een slice-taak op iemand anders toegewezen, dan pakt Carlo's sessie hem niet op; heeft hij geen toewijzing, dan wijst de sessie hem aan Carlo toe en pakt hem op; een developer mag een vrije slice met gemergde voorgangers aan zichzelf toewijzen. Toewijzen verandert de status niet (To Do); In Progress volgt bij de start.
- **Vergrendeling (XS1)** [v56]: de toewijzing in Jira is een afspraak, geen harde lock. XS1: toegewezen aan deze mens, of zonder toewijzing en To Do → door; toegewezen aan een ander of In Progress bij een ander → geen run, melding. Na een crash zet de developer of Carlo de taak terug naar To Do. ASM-287.
- **Onafhankelijkheid (XS4, ACT-39.2)** [v61]: de lopende slices zijn alle slice-taken die in Jira In Progress of In Review staan, ook bij andere developers.
- **Andere werkwijze** [v46]: dezelfde slice-PR tegen dezelfde spec, met per criterium een test, groene CI, code- en securityreview zonder ernstige bevinding en dezelfde PR-tekst. ASM-286.

### 3.7 Grenzen
- **Per machine** [v51]: maximum slices tegelijk (ASM-278), geheugenregel en gate-lock (ASM-279). Geen npm-lock (vraag 37 nee); de eerste echte slice meet geheugenpiek en het aantal gelijktijdige npm-processen (OPEN-240), zodat een lock alsnog kan komen.
- **Per developer:** limiet-poort (eigen abonnement), melding aan die developer. Reviews draaien op Carlo's abonnement en NAS [v59].
- **Reviews** [v55, v63, v64]: er is geen aparte reviewgrens en geen limiet per slice; een slice in de reviewfase telt wel mee in het maximum slices per machine (XS3, ASM-278). Binnen één slice start de codereview pas als het herstel uit de build klaar en gecontroleerd is (gates, afzwakcontrole en criteriacontrole groen), en de securityreview pas na een codereview zonder P0/P1; een nieuwe commit na een securityafkeur geeft eerst weer een codereview. De enige grens is wat Sentinel tegelijk doet: CONCURRENCY 5 (Carlo zet dat direct op de NAS); wat erboven komt, wacht in Sentinels rij. De eerste echte slice-run met reviews is de proef: tokenverbruik, time-out en `incomplete` noteren; blijkt de tokenlimiet de grens, dan verlaagt Carlo de waarde (OPEN-243).
- **Wachten in de rij** [v54]: review-poll begint de wachttijd van 180 minuten pas bij een start-marker van Sentinel (een nieuw PR-commentaar, geen reactie) en krijgt een aparte grens op wachten in de rij; aanpassing in Sentinel (job.ts, marker.ts) en review-poll; nodig zodra er meer dan 5 reviewverzoeken tegelijk open staan: het 6e kan bij de langste jobs al boven 180 minuten komen (123 + 123). PRP-257. Aangepast door vraag 75 en 85: zie §10.3.
- **Onderbouwing** [v60]: per slice loopt één reviewjob tegelijk; langste job 75 minuten (10 delen) of 123 (24 delen); "4 jobs, 147 minuten" in CHG-219 §7 is rechtgezet.
- **Toegang:** wie een reviewverzoek plaatst, staat in ALLOWED_USERS én is owner, member of collaborator (OPEN-252).

### 3.8 Loop 1
Loop 1 maakt per slice de spec en de spec-PR, en per epic de epic en per slice de Jira-taak met de koppelingen uit het sliceplan, met één terugleescontrole. Het sliceplan krijgt per slice precies één epic (PRP-256). Vervalt blijvend: itemplan, items per werkpakket, vingerafdruk, Morpheus-items. Uitwerking in het aparte voorstel voor model 1.0. [v41, v52]

### 3.9 Procesverloop (aanvulling op PRC-39, nu in PRC-39 1.1)
ACT-39.23 slice-status in Jira bijwerken (AGT-32, op de grenzen van een run en bij het lezen van de stand); ACT-39.24 slice toewijzen of oppakken; XS1 met Jira-toewijzing; XS3 zonder reviewfase-grens; XS4 over alle developers; ACT-39.14 code- en daarna securityreview. Diagram in `processen/PRC-39-slice-build.md` 1.1.

## 4. Geraakte rijen in het register (doorgevoerd in 0.15)
Systemen Jira (terug, licht); AGT-32 (lichte vorm); AGT-34 (CONCURRENCY 5); ROL-01, ROL-30, ROL-32 (nieuw); CAP-87 (terug als Jira-planning per slice), CAP-88 (code dan security, CONCURRENCY 5); skills jira-taakstroom, status-report, backlog-regie, architect-vertical-slices, architect-implementation-plan, ontwerp-controle; werkmiddelen review-poll, slice-build; ACT-21.1, ACT-25.1, ACT-39.14, ACT-39.23 en 39.24 (nieuw); RACI ACT-27.1 (R AGT-08, vraag 53), 27.4, 39.4, 39.20, 39.23, 39.24; GOV-31, 32, 37, 42, 43, 45, 46, 47, 48 (per profiel); ASM-213, 220, 221, 225, 226, 233, 278, 279 (gewijzigd), ASM-282 (afgewezen), ASM-283..287 (nieuw); OPEN-240, 243 (gewijzigd), OPEN-252..255 (nieuw); D20, D21. Bij de modelcontrole gelijkgetrokken met GOV-32 en GOV-42: RACI ACT-21.4 en 21.7 (controle D-1).

## 5. Aannames, open vragen, bevindingen, voorstellen

| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-283 | aanname | Twee projectprofielen; Jira in beide | bevestigd (vraag 39) |
| ASM-284 | aanname | Jira voor planning en status; main voor inhoud; `.devloop/` voor logs | bevestigd (vraag 42) |
| ASM-285 | aanname | Grenzen per machine; limiet-poort per developer; reviews op Carlo's abonnement; Sentinel CONCURRENCY 5 voor alle reviews | bevestigd (vraag 51, 55, 59, 63) |
| ASM-286 | aanname | Andere werkwijze levert dezelfde slice-PR | bevestigd (vraag 46) |
| ASM-287 | aanname | Toewijzing in Jira is een afspraak, niet atomair | bevestigd (vraag 56) |
| ASM-282 | aanname | npm-lock | afgewezen (vraag 37): eerst zonder, meten in OPEN-240 |
| OPEN-252 | open | ALLOWED_USERS en repo-rechten per developer die reviewverzoeken plaatst (ROL-01) | open |
| OPEN-253 | open | Statussen van §3.2 en koppeltype "hoort bij" tussen epics in het Jira-project (ROL-01) | open |
| OPEN-254 | open | Welke developers schrijf- en mergerechten op GitHub krijgen; het agent-account mag niet mergen (ASM-219) (ROL-01) | open |
| OPEN-255 | open | Overstap Atlassian-endpoint vóór 2027-03-01, samen met de herschrijving van backlog-manager.md | open |
| FND-299 | risico | Zware npm-processen (meer dan 5 gaf OOM); Neo en Trace starten ze buiten de gate-lock | open: meetpunt OPEN-240, geen lock (vraag 37) |
| FND-300 | hiaat | Sliceplan zonder epic; termbotsing feature/epic | besloten → PRP-256 |
| FND-301, FND-302 | feit | Status in `docs/` liep uiteen; logs te groot voor Jira | besloten |
| FND-303 | hiaat | Reviewgrens over developers niet te tellen | opgelost: de loop telt niet; Sentinel begrenst met CONCURRENCY 5 (vraag 55, 63) |
| FND-304 | risico | Onderbouwing CHG-219 §7 onjuist | rechtgezet (vraag 60) |
| FND-305 | risico | Reviews op Carlo's abonnement | aanvaard en meten (vraag 59, 63) |
| FND-306 | hiaat | Done na de merge zonder trigger | besloten (vraag 62) |
| PRP-254 | voorstel | npm-lock | afgewezen (vraag 37) |
| PRP-255 | voorstel | Backlog-manager licht; jira-taakstroom ombouwen; backlog-manager.md herschrijven met endpoint-overstap | aangenomen (vraag 43) |
| PRP-256 | voorstel | Epic-kolom en term in architect-vertical-slices, architect-implementation-plan r.201-207, ontwerp-controle | aangenomen (vraag 41) |
| PRP-257 | voorstel | Start-marker en grens op wachten in de rij (Sentinel, review-poll) | aangenomen (vraag 54) |

## 6. Gevolgen (doorvoerlijst, deel CHG-220)
- **Beschermd, apart akkoord:** `backlog-manager.md` herschrijven naar de lichte rol (alleen Jira op slice-niveau; pr-lifecycle en de Bash-regels voor worktree-lifecycle en taak-merge eruit; git- en GitHub-werk bij AGT-35 en AGT-08), samen met de endpoint-overstap.
- **Skills:** jira-taakstroom, status-report, backlog-regie, dev-loop-orchestration (ACT-39.23, 39.24, XS1, XS3, XS4, Done-synchronisatie, profiel, toewijzingsregel), architect-vertical-slices, architect-implementation-plan, ontwerp-controle, slice-build-PR-tekst als sjabloon.
- **Werkmiddelen:** slice-build (code- en securityreview na elkaar, niet tegelijk; was r.163-166), review-poll en Sentinel (PRP-257); Sentinel CONCURRENCY 5 op de NAS (Carlo).
- **ADR's:** nieuw ADR "slice-branch en slice-PR": een mens merget, nooit een agent, geen harde eisen; aanvulling ADR-007: lock per PR en type (r.20), code dan security per slice (r.56), CONCURRENCY 5, start-marker en grens op wachten, ALLOWED_USERS per developer.
- **Model 1.0:** het aparte voorstel voor Loop 1 neemt §3.8 mee.

## 7. Doorvoer in het model
Gedaan op 2026-12-21: register 0.15, PRC-39 1.1, PRC-27 0.9, overzichten, ORGANISATIE.md, open-vragen.md (H37-H64), bevindingen.md, voorstellen.md, doorvoerlijst.md, wijzigingen.md, eindontwerp-voorstel-chg-219.html bijgewerkt naar 0.15; CHG-219 §7 rechtgezet (vraag 60). Aanvulling CHG-220b (§10): register 0.17, PRC-39 1.3, eindontwerp 0.17.

## 8. Vragen en antwoorden
Antwoorden van Carlo in de sessie (2026-12-21), doorgegeven door de hoofdsessie.

| Nr | Kern | Antwoord |
| --- | --- | --- |
| 37 (CHG-219) | npm-lock rond alle zware processen | **nee**: "een harde lock lijkt mij niet nodig. Ik wil dit eerst zonder lock uitproberen" |
| 38 | apart voorstel CHG-220 | ja |
| 39 | Jira voor elk project | ja, met regel: Jira is altijd te gebruiken; een taak op een ander wordt niet opgepakt; een taak zonder toewijzing wijst de sessie aan Carlo toe en pakt hem op |
| 40 | epic en taak per slice met koppelingen | ja |
| 41 | epic per slice in het sliceplan | ja (Carlo typte "ja3"; bevestigd: "ja3 betekent ja") |
| 42 | alleen planning, status en korte regel in Jira | ja |
| 43 | backlog-manager licht, met endpoint-overstap | ja |
| 44 | statusdefinitie | ja |
| 45 | toewijzen | ja, met eigen tekst: een taak op een ander pakt Carlo niet op; zonder toewijzing wijst de sessie hem aan Carlo toe; een developer mag een vrije slice met gemergde voorgangers aan zichzelf toewijzen |
| 46 | andere werkwijze | ja |
| 47 | toegewezen developer start zelf | ja |
| 48 | vragen na de run per rol | ja |
| 49 | merge in een team | ja, met eigen tekst: geen harde eisen wie mag mergen en geen twee reviewers; nooit een agent; Carlo of een andere developer |
| 50 | product owner merget spec-PR | ja |
| 51 | grenzen per machine | ja |
| 52 | Loop 1 maakt epic en taken | ja |
| 53 | hoofdsessie zoekt het antwoord (ACT-27.1) | ja |
| 54 | start-marker en grens op wachten | ja, nodig zodra meer dan 5 verzoeken tegelijk wachten |
| 55 | reviewgrens | ja, met eigen tekst: geen limiet per slice; Sentinel 5 tegelijk (tokenlimiet is de grens; grote reviews mogen anderen niet blokkeren); codereview pas na het herstel, security pas na de codereview |
| 56 | toewijzing als afspraak | ja |
| 57 | status alleen op de grenzen van een run | ja |
| 58 | overige akkoorden bij de product owner | ja |
| 59 | reviews op Carlo's abonnement | ja |
| 60 | onderbouwing CHG-219 §7 rechtzetten | ja |
| 61 | onafhankelijkheid over alle developers | ja |
| 62 | Done na de merge | ja |
| 63 (nieuw) | Carlo zet CONCURRENCY op de NAS direct op 5; de eerste echte slice-run met reviews is de proef; verlagen als de tokenlimiet de grens blijkt | ja |
| 64 (nieuw) | binnen één slice: codereview pas na gecontroleerd herstel, securityreview pas na een codereview zonder ernstige bevinding | ja ("klopt zo") |
| 65 (nieuw, na het akkoord) | geen maximum aantal delen of reviews per slice, zodat slices groter kunnen zijn | **besluit Carlo 2026-12-21:** geen maximum aantal delen, geen regelgrens, "toch bouwen" vervalt. De bestaande grens van 10 werkpakketten (CHG-218) blijft tot de eerste echte slice (vraag 69, ja) |

**Vraag 65: eerst alleen vastgelegd; verwerkt in register 0.16 (§10).** Carlo verwacht meer wijzigingen. De uitwerking in register, PRC-39, overzichten en eindontwerp volgt gebundeld met die wijzigingen, met modelcontrole en versieverhoging. Tot dan zeggen register 0.15 en PRC-39 1.1 nog het oude: CHG-219 vraag 25, XS5 "boven circa 4000 regels → WACHT_OP_CARLO", ASM-255 (tot 10 en 12 delen), XS13 (too_big tot 12 delen), GOV-31, GOV-37 (d). De technische gevolgen staan als open punt in de doorvoerlijst (deel CHG-220).

| Vraag | Onderwerp | Antwoord |
| --- | --- | --- |
| 66 (nieuw, na het akkoord) | criteriacontrole (AC-verificatie, ACT-39.11) parallel door meerdere agents | **besluit Carlo 2026-12-21: AC-verificatie parallel**, omdat het een tijdrovende klus is; Carlo noemt de criteriacontrole het knelpunt. Ja: **Goedgekeurd (2026-12-21, Carlo)** |
| 67 (nieuw, na het akkoord) | hoogstens 3 agents tegelijk voor de criteriacontrole, met de groepering hieronder | ja: **Goedgekeurd (2026-12-21, Carlo)** |

**Vraag 66 en 67: eerst alleen vastgelegd; verwerkt in register 0.16 (§10).**
- **Inhoud:** de criteria worden in groepen verdeeld. Samenhangende criteria, bijvoorbeeld per use case, of criteria die dezelfde code of data delen, vormen één groep. Elke groep krijgt een eigen Trace-agent (Sonnet medium via de aanroep). De uitkomsten worden samengevoegd tot één lijst PASS, FAIL of ONZEKER; ONZEKER telt als FAIL.
- **Wat er nu is:** slice-build.js r.114-118 gebruikt één agent `ac-verificatie` voor alle criteria.
- **Gevolg voor besluit 5:** volgens besluit 5 werkt een slice alleen parallel als de bouw het knelpunt is. Voor de criteriacontrole vervalt die regel, omdat Carlo die het knelpunt noemt.
- **Randvoorwaarden (vraag 67, Goedgekeurd 2026-12-21, Carlo):**
  - hoogstens 3 agents tegelijk;
  - geen eigen npm test per agent zonder te letten op het geheugen. Er komt geen npm-lock (vraag 37 nee), dus er is OOM-risico bij meer dan 5 gelijktijdige npm-processen. Gebruik de uitkomst van de gates opnieuw waar het kan;
  - het kost meer tokens, omdat elke agent de spec opnieuw leest;
  - de eerste echte slice meet de duur en de tokens per groep en de geheugenpiek (OPEN-240).
- **Uitwerking in het model** volgt gebundeld; zie de doorvoerlijst, deel CHG-220.

| Vraag | Onderwerp | Antwoord |
| --- | --- | --- |
| 68 (nieuw, na het akkoord) | wie zorgt binnen een slice voor de volgorde codereview → securityreview (ACT-39.14, 39.15) | **omgedraaid (B-213):** de volgorde ligt in de workflow, Sentinel voert elke aanvraag los uit. (Eerste richting op 2026-12-21 was "Sentinel zelf"; die is vervallen.) |

**Vraag 68: VERVALLEN, historie, niet geldend.** De eerste uitwerking ging uit van een gecombineerd commando bij Sentinel. Atlas heeft die getoetst, waarna Carlo de richting omdraaide (B-213). Wat nu geldt: §10.3, "Volgorde in de workflow".

## 9. Gereserveerde ID's
CHG-220; B-211; ROL-32 (ROL-33 gereserveerd, niet ingevoerd); ACT-39.23, ACT-39.24; ASM-283..287; OPEN-252..255; FND-300..306; PRP-255..257; vragen 38-64. Aanvulling CHG-220b: B-212, B-213; ASM-288..291 (ASM-291 vervallen); OPEN-256; FND-307..313; PRP-258..261; XS18, XS19; vragen 65-90. Daarna vrij: CHG-221, B-214, ROL-34, ASM-292, OPEN-257, FND-314, PRP-262; vraag 91.

## 10. Aanvulling CHG-220b: groter werk, parallelle criteriacontrole, en falende CI en reviews

**Aanleiding.** Op 2026-12-21 heeft Carlo:
- vraag 65, 66 en 67 beantwoord (Goedgekeurd, B-212);
- bij vraag 68 een richting gegeven;
- daarna gezegd: "in github zal sentinel de uitkomst posten en dat kan even duren. ik zie niet in de workflow wat er gebeurt als de ci faalt of reviews falen. verder lijkt het eindontwerp goed."

Dat laatste is geen goedkeuring van het eindontwerp: het model veranderde daarna nog.

### 10.1 Verwerkt als besloten (B-212)
- **Vraag 65:** geen maximum aantal delen en geen regelgrens.
  - "Toch bouwen" en XS5 "boven circa 4000 regels" vervallen. De preflight noemt de schatting alleen in de uitkomst.
  - too_big leidt tot een nieuw verzoek met de delen uit de marker, zonder vaste grens.
  - GOV-37 (d) "te groot" vervalt.
  - De technische grenzen staan in de doorvoerlijst:
    - maxParts op de NAS;
    - de vaste grens van 24 delen in de code van Sentinel (`MAX_PARTS_HARD`, types.ts): daarboven antwoordt Sentinel "split the pull request" (toets Atlas);
    - de startcontrole van 180 minuten in agents.ts;
    - de grens 1..12 in review-poll;
    - de wachtgrens.
    
    "Geen maximum" geldt pas na die codewijzigingen; tot dan is 24 delen het technische maximum. Vraag 65 blijft besloten; de doorvoer wordt groter (vraag 87).
  - De bestaande grens van 10 werkpakketten (uit CHG-218) blijft tot de eerste echte slice (vraag 69, ja).
- **Vraag 66 en 67:** de criteriacontrole (ACT-39.11) loopt in groepen samenhangende criteria.
  - Elke groep krijgt een eigen Trace-agent, met hoogstens 3 tegelijk.
  - De uitkomst van de gates wordt hergebruikt.
  - De uitkomsten worden samengevoegd tot één lijst; ONZEKER telt als FAIL.
  - Besluit 5 geldt hier niet meer.
  - De eerste echte slice meet duur en tokens per groep en de geheugenpiek (ASM-288, OPEN-245).
- **Vraag 68:** de richting "Sentinel bewaakt de volgorde" is door Carlo omgedraaid (B-213). De volgorde ligt in de workflow en Sentinel voert elke aanvraag los uit (§10.3).

### 10.2 Wat er nu gebeurt bij falen (feiten, slice-build.js en PRC-39 1.1)
| Situatie | slice-build.js nu | PRC-39 1.1 | Hiaat |
| --- | --- | --- | --- |
| Reviews aanvragen | code en security **tegelijk** (`parallel`, r.163-166) | eerst code, dan security (vraag 64) | FND-307 |
| CI | pas **na** beide reviews (r.177-178); `gh pr checks --watch` hoogstens 30 min; uitkomst groen, rood of geen | ACT-39.16 na XS13 | FND-308 |
| CI rood | `FIX_OF_HERREVIEW` (r.181), geen fixronde | XS14 nee → XS15 → GOV-37 | FND-308: elke rode CI gaat naar Carlo of de developer; na een fix vervallen beide reviews (nieuwe head) |
| CI hangt of start niet | valt onder "rood" of "geen" (schema) | niet beschreven | FND-309 |
| Flaky CI | geen herhaling | niet beschreven | FND-309 |
| Review incomplete, fout, 👀 weg | de review-agent plaatst zelf één nieuw verzoek (r.161), daarna `REVIEW_ONVOLLEDIG` | XS13 → REVIEW_ONVOLLEDIG → GOV-37 | FND-310: limit, refusal, closed, invalid en timeout worden gelijk behandeld; `incomplete` (verdict bij een deeltime-out) en een herstartbericht zonder marker hebben geen eigen route |
| too_big | geen route in de prompt; `REVIEW_ONVOLLEDIG` (r.168-169) | XS13: één nieuw verzoek met de delen uit de marker (B-212) | FND-311; een herhaling kan opnieuw mislukken: het aantal delen in de marker kan lager zijn dan het echte, en bij de grens per deel (maxDiffBytes) helpt `parts=` niet |
| Geen uitkomst | review-poll: 5 min voor 👀, 180 min na het eerste verzoek | GOV-37 (a) | FND-312 |
| Wachten op Sentinel | de workflow-agent wacht in de run, uren bij grote slices; de slice houdt een plek bezet (XS3) | "telt mee in het maximum" (ASM-278) | FND-312 |
| P0/P1 | fixronde, samen hoogstens 2 per run (`MAX_FIX`), daarna `GEBLOKKEERD` | XS13 → XS11 | geen |
| `changes` zonder P0/P1 | het script fixt ook P2/P3 (r.173) | P2/P3 als open punt | FND-297, PRP-252 (al besloten) |
| Jira na een mislukte run | — | einde run: Klaar voor merge, In Review of To Do met reden | FND-313: zonder slice-PR niet bepaald |

**Feiten uit de toets van Atlas** (Sentinel-broncode gelezen, geen configuratie; 2026-12-21):
- **Lock:** er is al een lock per PR en per soort review (db.ts `claim()`). Code- en securityreview van één PR kunnen nu dus al tegelijk lopen.
- **Duur van een job:** Sentinel draait 3 delen tegelijk (partConcurrency). Een ronde van 3 delen duurt hoogstens 12 minuten.
  - Bovengrens: setup 5 min, plus 10 min range bij security, plus (ceil(K/3) + 1 als K > 1) × 12 min.
  - Codefase bij 24 delen hoogstens 113 min; securityfase 123 min.
  - (Historie, voor de vervallen gecombineerde job: samen 150 min bij 10 delen, 236 min bij 24 delen.)
  - Het echte aantal delen K kan tot ongeveer 2 keer de schatting ceil(regels/400) zijn.
- **Startcontrole:** agents.ts controleert bij de start dat één review binnen 180 minuten past.
- **Grens in de code:** `MAX_PARTS_HARD = 24` (types.ts).
- **Foutsoorten:** de acht soorten kloppen met marker.ts en review-poll.
  - `invalid` is een onbruikbaar modelresultaat of een API-fout (bijv. tijdelijke overload 529), geen ongeldig verzoek. Alleen een onbekende modelalias is een fout van de aanvrager.
  - `limit` komt pas als ook de fallback mislukte.
  - Na `restart` in de securityfase kan alleen een los `security review` volgen.
- **Wachten zichtbaar:** wachten op Sentinel is zichtbaar (review-poll schrijft `.devloop/lopend/<key>-review-poll-<pid>.json`). Wachten op de CI niet (`gh pr checks --watch` in een agent zonder merkteken).

### 10.3 Besloten uitwerking (vraag 68-90, B-213)
De markering [vN] hieronder verwijst naar het vraagnummer; alles is besloten.

**Overzicht (Carlo, punt 1).**
- Sentinel post zijn uitkomst als marker in de PR; dat kan uren duren. GitHub is daarvoor het overzicht: 👀 bij een lopende review, en na afloop een marker.
- Sentinel zet bij elke review ook een startmarker [v87].
- In Jira is de reviewfase niet apart te zien (vraag 57): de slice staat In Progress tot het einde van de run.

**Volgorde in de workflow [v68, omgedraaid].** Carlo: "de volgorde moet niet in sentinel zijn vastgelegd maar in de workflow."
- **Sentinel:** voert elke aanvraag gewoon uit. Een `security review` op een PR loopt ook zonder voorafgaande codereview.
- **Workflow:** vraagt eerst de codereview aan. Pas als die goedgekeurd is (approved, geen P0/P1, niet incomplete, too_big of fout), start hij de securityreview, om tokens te besparen. Dit is vraag 64 en die blijft gelden.
- **Na een fixronde:** nieuwe head, eerst weer de codereview.
- **slice-build.js:** start de reviews nu tegelijk met `parallel()` (FND-307) en moet ze na elkaar starten.
- **Vervalt:** het gecombineerde commando `full review`, de gecombineerde job (vraag 86), de ketenkolom, `skip=code-not-passed` en ASM-291.

**Startmarker en duur [v87].**
- Sentinel zet na het plannen van de delen per review een startmarker, met het aantal delen K en de verwachte duur: `<!-- sentinel:start=1;type=…;sha=…;parts=K;budget=M -->`.
- `MAX_PARTS_HARD = 24` (types.ts) en de startcontrole van 180 minuten (agents.ts) vervallen; dat is nodig voor vraag 65.
- Verwachte duur van een review (Atlas): 5 min setup, plus 10 min range bij security, plus (ceil(K/3) + 1 als K > 1) × 12 min. Dat is 75 min bij 10 delen en 123 min bij 24 delen (security).
- **review-poll:** de grens 1..12 voor delen gaat weg, en er komt een tak voor `start=1`.

**Wachten per review [v75, v85].**
- **Na de startmarker:** wachten tot de verwachte duur plus 15 minuten.
- **In de rij:** van verzoek tot startmarker hoogstens 180 minuten. Carlo stelde dit bij van 300; de 300 was berekend voor de gecombineerde job, die niet komt.
  - Een verzoek wacht alleen als alle 5 plekken bezet zijn, en dan tot de eerste klaar is. Een losse review duurt hoogstens 75 min (10 delen) of 123 min (24 delen).
  - De totale wachttijd is de rij, plus de verwachte duur, plus 15 min.
  - Achter een zeer grote review kan een verzoek de rijgrens voorbijlopen en naar GOV-37 gaan. Dat is gewenst.
- **👀:** de grens van 5 minuten blijft.
- **Proef:** OPEN-243 stelt de getallen bij.
- **Tussenoplossing tot de doorvoer:** review-poll `--max` meegeven op basis van de schatting van K.

**CI [v70, v71, v72, v82].**
- Na het maken of bijwerken van de slice-PR wacht de run eerst op de CI. De codereview start pas bij groene CI [v70].
- **CI rood:**
  - eerst één herhaling van de falende checks, voor flaky checks [v72]; een check die pas bij de herhaling groen werd, staat als flaky in de uitkomst;
  - blijft hij rood, dan een fixronde door Neo (ACT-39.12), binnen dezelfde 2 fixrondes per run [v71];
  - na de fix: nieuwe head, opnieuw CI, daarna de reviews van voren af aan;
  - na 2 fixrondes `GEBLOKKEERD` → GOV-37.
- **CI hangt (30 min) of start niet:** één keer opnieuw starten, daarna GOV-37 [v82].
- "Geen CI" telt alleen bij `zonder_ci`.

**Reviews die mislukken [v73, v83, v84, v74] (XS19):**
- **Tijdelijk [v73]:** één nieuw verzoek per review en head (zoals nu, ADR-007 r.55); een tweede keer → GOV-37. Dit geldt voor:
  - timeout, restart, internal en invalid (onbruikbaar modelresultaat of API-fout);
  - het verdict `incomplete` (een deel liep op een time-out; review-poll meldt onvolledig of onvolledig_herhaald);
  - een herstartbericht zonder marker;
  - geen 👀 binnen 5 min, of 👀 weg.
  
  Na `restart` volgt een nieuw verzoek voor dezelfde soort review.
- **Limiet [v83]:**
  - de run stopt zonder escalatie, met `REVIEW_ONVOLLEDIG` (limit);
  - de hoofdsessie start de vervolgrun vanaf de review zodra de limiet-poort weer normaal is (bij het lezen van de stand of op het moment van de poort);
  - deze vervolgrun telt niet mee in de 3 vervolgrondes;
  - `limit` komt pas als ook de fallback van Sentinel mislukte.
- **Weigering of gesloten PR [v84]:** refusal en closed gaan direct naar GOV-37, zonder nieuw verzoek. Dat geldt ook voor een onbekende modelalias, een fout van de aanvrager.
- **too_big [v74]:** zolang Sentinel nog een grens heeft, volgt één nieuw verzoek met de delen uit de marker (B-212). Bij nog eens too_big → GOV-37, met de melding van wat Sentinel tegenhield: het aantal delen, of de grootte per deel (maxDiffBytes, waar `parts=` niet helpt).
- **P0/P1:** fixronde (zoals nu). Daarna eerst weer de codereview; de securityreview wordt overgeslagen tot de codereview geen P0/P1 meer heeft.
- **P2/P3:** open punt naar GOV-45, geen fixronde.
- **De slice-PR** blijft bij elk falen open en wordt alleen bij "stoppen" (GOV-37) gesloten.

**Plek op de machine [v76].**
- Een slice-run die alleen op Sentinel of de CI wacht, telt niet mee in het maximum van 3 per machine. Twee voorwaarden:
  1. Na de poll start de run geen fixronde zelf. Hij stopt en komt als vervolgrun via XS3 terug, anders kunnen zware gates en npm starten zonder dat er om ruimte is gevraagd.
  2. Het wachten op de CI loopt via een werkmiddel met merkteken (zoals review-poll), want `gh pr checks --watch` in een agent is niet zichtbaar.
- De geheugenregel blijft gelden.
- Wachten op Sentinel is nu al zichtbaar.

**Jira na de run [v77].**
- Zoals besloten (vraag 44, 57): einde run Klaar voor merge, In Review (slice-PR open, wacht op een besluit) of To Do met reden; na stoppen To Do met reden.
- Nieuw: stopt een run vóór er een slice-PR is, dan To Do met reden, en de toewijzing blijft.

**Criteriacontrole per machine [v88].** Vraag 67 zegt "hoogstens 3 Trace-agents tegelijk", maar niet of dat per run of per machine geldt. Besloten: per machine, over alle slices samen.
- Per run zou het bij 3 slices tot 9 Trace-agents tegelijk kunnen worden, zonder npm-lock (vraag 37).
- ASM-278 ("hoogstens één bouwer en één tester tegelijk") geldt per run, behalve bij de criteriacontrole.

**Risico's.**
- Een zeer grote slice kost veel tokens en tijd.
- Met de CI vóór de reviews wordt de muurtijd langer als de CI traag is.
- Een slice die niet meetelt, kan geheugen gebruiken als de CI lokaal draait; daarom blijft de geheugenregel gelden.
- De eerste echte slice meet duur, tokens, delen, CI-duur en flaky checks (OPEN-240, OPEN-243, OPEN-256).

**In het model.** Het besloten deel staat in PRC-39 1.3 en register 0.17, met een verwijzing naar het vraagnummer. Geraakt:
- ACT-39.13, 39.14, 39.16;
- XS13, XS14, XS15;
- XS18 (CI-uitkomst, nieuw) en XS19 (soort fout van Sentinel, nieuw);
- de RACI van ACT-39.16 en de akkoorden GOV-37 en GOV-45.

**Nieuwe ID's.**
- ASM-288 (criteriacontrole parallel, besloten);
- ASM-289 (CI vóór reviews en CI-route, besloten);
- ASM-290 (reviewroute per soort fout en wachten, besloten);
- ASM-291 (volgorde bij Sentinel met gecombineerd verzoek; vervallen door vraag 68, niet hergebruiken);
- OPEN-256 (CI-duur en flaky checks meten);
- FND-307..313;
- PRP-258 (slice-build: CI vóór reviews, CI-fixronde, herhaling);
- PRP-259 (review-agent: route per soort fout, too_big zonder vaste grens);
- PRP-260 (review-poll en Sentinel: geen grens 1..12, MAX_PARTS_HARD en de startcontrole van 180 min vervangen door een budget in de startmarker, wachtgrens en rijgrens van 180 min; geen gecombineerd verzoek);
- PRP-261 (slice-build: criteriacontrole in groepen).

### 10.4 Vragen aan Carlo en antwoorden
**Antwoorden van Carlo (2026-12-21, B-213):**
- **68: omgedraaid.** "de volgorde moet niet in sentinel zijn vastgelegd maar in de workflow. als ik in github een security review aanvraag op een pr moet deze gewoon worden uitgevoerd ongeacht of er eerst een code review is geweest. in de workflow moet echter de code review eerst zijn gedaan en goedgekeurd en daarna starten we de security review pas om tokens te besparen". Zie §10.3.
- **86:** vervalt.
- **85: ja, met 180 minuten** in plaats van 300 ("300 minuten is wel lang. moet dat niet 180 minuten zijn?").
- **Ja:** 87, 75, 70, 71, 72, 82, 73, 83, 84, 74, 69, 88, 76, 77, 90, 89, 78, 79, 80, 81.
- **Vraag 41:** "ja3 betekent ja", bevestigd.

**Goedgekeurd (2026-12-21, Carlo).** De vragen hieronder staan zoals ze gesteld zijn.

Nummers zijn vast, ook al is de volgorde hieronder per onderwerp. Groepen van hoogstens 5.

**Groep A: Sentinel en wachten**
68. Het gaat om de volgorde van code- en securityreview: de workflow vraagt één gecombineerde review aan (`full review`), en Sentinel start de securityreview zelf op dezelfde versie als de codereview geen ernstige bevinding heeft. Daarvoor veranderen Sentinel en review-poll. Advies: ja, zoals je richting. Bij nee vraagt de workflow de twee reviews zelf na elkaar aan, zonder wijziging in Sentinel. *(Gesteld; besloten: omgedraaid.)*
86. Het gaat om hoe Sentinel die twee stappen uitvoert: samen in één job, met één plek in de rij van 5, in plaats van twee aparte jobs. Advies: ja (minste werk, 👀 blijft kloppen). Bij nee worden het twee jobs: eerlijker voor andere reviews, maar meer code, en review-poll moet een vals "👀 weg" opvangen. *(Vervallen.)*
87. Het gaat om grote reviews: Sentinel meldt na het plannen zelf het aantal delen en de verwachte duur in een startmarker, in plaats van de vaste startcontrole van 180 minuten en de vaste grens van 24 delen. Zonder die wijziging geldt jouw "geen maximum" (vraag 65) technisch niet. Advies: ja. Bij nee blijft 24 delen (ongeveer 9600 regels) het technische maximum, en daarboven antwoordt Sentinel "split the pull request".
75. Het gaat om hoe lang de run op een lopende review wacht: vanaf de startmarker de verwachte duur uit die marker plus 15 minuten, in plaats van vast 180 minuten na het verzoek. Advies: ja. Bij nee loopt een gecombineerde review van een grote slice (tot ongeveer 4 uur) altijd op een escalatie.
85. Het gaat om wachten in de rij van Sentinel: van het verzoek tot de startmarker wacht de run hoogstens 300 minuten; de 5 minuten voor 👀 blijven. Advies: ja. Bij nee telt de tijd in de rij mee in de gewone wachttijd, en een volle rij geeft dan snel een escalatie. *(Gesteld; besloten: 180 minuten.)*

**Groep B: CI**
70. Het gaat om de volgorde van CI en reviews: de run wacht na de slice-PR eerst op de CI en vraagt pas bij groene CI de codereview aan. Advies: ja. Bij nee blijft de CI na de reviews, en een rode CI kost na de fix een volledige nieuwe reviewronde.
71. Het gaat om een rode CI: die wordt een fixronde door Neo, binnen dezelfde 2 fixrondes per run, en pas daarna gaat hij naar jou of de developer. Advies: ja. Bij nee gaat elke rode CI direct naar jou of de developer (zoals het script nu doet).
72. Het gaat om flaky checks: falende checks worden één keer herhaald voordat ze als rood tellen. Advies: ja. Bij nee wordt elke flaky check een fixronde.
82. Het gaat om een CI die hangt of niet start: na 30 minuten één herstart, daarna escalatie. Advies: ja. Bij nee gaat een hangende CI direct naar jou of de developer.

**Groep C: mislukte reviews**
73. Het gaat om tijdelijke fouten van Sentinel (time-out, herstart, interne fout, onbruikbaar modelresultaat, onvolledige review, geen 👀): één nieuw verzoek, en bij een tweede keer escalatie. Advies: ja. Bij nee gaat elke tijdelijke fout direct naar jou of de developer.
83. Het gaat om een limietfout van Sentinel: de run stopt zonder escalatie, en de hoofdsessie start de review opnieuw zodra de limiet weer normaal is; die vervolgrun telt niet mee in de 3 vervolgrondes. Advies: ja. Bij nee wordt een limietfout een escalatie bij jou of de developer.
84. Het gaat om een weigering van het model of een gesloten PR: direct escalatie, zonder nieuw verzoek. Advies: ja. Bij nee volgt eerst één nieuw verzoek, dat naar verwachting ook mislukt.
74. Het gaat om een tweede too_big na het verzoek met meer delen: escalatie, met de melding wat Sentinel tegenhield (te veel delen of een deel te groot). Advies: ja. Bij nee probeert de run het nog een keer met meer delen.

**Groep D: grenzen en status**
69. Het gaat om de bestaande grens van 10 werkpakketten per slice (uit CHG-218): die blijft staan tot de eerste echte slice laat zien hoe lang een run duurt. Advies: ja. Bij nee vervalt de grens, en een slice kan dan zo groot worden dat één run vele uren bouwt.
88. Het gaat om de criteriacontrole: de 3 Trace-agents tegelijk gelden per machine, over alle slices samen, niet per run. Advies: ja, want zonder npm-lock kunnen 9 tegelijk een OOM geven. Bij nee kunnen er bij 3 slices tot 9 tegelijk lopen.
76. Het gaat om plekken op de machine: een slice die alleen op Sentinel of de CI wacht, telt niet mee in het maximum van 3 per machine, op voorwaarde dat de run na de poll geen fixronde zelf start maar als vervolgrun terugkomt, en dat het wachten op de CI zichtbaar wordt via een werkmiddel. Advies: ja. Bij nee telt een wachtende slice mee, zoals nu in het model, en houdt een review van uren een plek bezet.
77. Het gaat om de Jira-status als een run stopt vóór er een slice-PR is: To Do met reden, en de toewijzing blijft. Advies: ja. Bij nee blijft zo'n taak In Progress tot iemand hem zelf terugzet.
90. Het gaat om de omvang van een werkpakket: de richtlijn van circa 400 gewijzigde regels per werkpakket (uit de oude taakstroom, ASM-131 van model 1.0) vervalt, omdat er geen taak-PR per werkpakket meer is. Advies: ja; Atlas houdt een werkpakket zo groot dat Neo het in één keer kan bouwen. Bij nee blijft de richtlijn in het implementatieplan staan.

### 10.5 Loop 1 in het eindontwerp (verzoek van Carlo, 2026-12-21)
"kun je ook loop 1 in het eindmodel van 220 laten zetten zodat daar alle modelleringen in staan?"

**Wat er nu in het eindontwerp staat.** Het voorstelbestand toont Loop 1 als weergave:
- **PRC-01 en PRC-02:** in detail, met de besluiten van CHG-219 en CHG-220 erover gelegd.
- **PRC-03..07:** de ondersteunende processen (akkoord-poort, vragenloop, afkeuring, blokkade, melding bij openen), ongewijzigd.
- **Bron:** het goedgekeurde model 1.0 (`organisatie/register.yaml`, PRC-01..07) en de besluiten van CHG-219 vraag 1-5 en CHG-220 vraag 40, 41, 43, 52. Het goedgekeurde `eindontwerp.html` blijft ongewijzigd.

**Aansluiting op PRC-39:**
- **Sliceplan:** PRC-01 (ACT-01.16) en PRC-02 (ACT-02.5) leveren het sliceplan, met per slice precies één epic [CHG-220 v41], ter goedkeuring (GOV-17).
- **Spec en spec-PR:** per slice maakt PRC-02 de spec `docs/slices/SL-n.md`:
  - Atlas stelt hem samen uit de criteria van Socrates, het testplan van Trace, zijn werkpakketten (hoogstens 10), het contract en de schatting [CHG-219 v1];
  - de spec is de enige uitvoer, zonder backlog-items, itemplan of plan-PR [CHG-219 v2].
  
  De merge van de spec-PR is het akkoord op contract en spec samen: GOV-06 en GOV-18 van model 1.0 vallen samen in GOV-31 [CHG-219 v3].
- **Jira:** epic en slice-taken met de koppelingen uit het sliceplan, door de backlog-manager in lichte vorm, met één terugleescontrole [CHG-220 v40, v43, v52]. Het moment is vraag 78.
- **Overdracht:** de gemergde spec en de slice-taak zijn de start van PRC-39 (ACT-39.24, GOV-32).
- **Vervalt in de weergave van PRC-02:**
  - ACT-02.11 (backlog-items maken);
  - ACT-02.54 (backlog gereed);
  - ACT-02.60 en 02.61 in de oude vorm (items per werkpakket in Jira);
  - het aparte akkoord GOV-18;
  - het signaal van de backlog-manager uit PRC-30 (ACT-30.8), omdat PRC-30 met CHG-219 is vervallen (vraag 80).
- **Nieuw in de weergave** (de ID's komen in het voorstel voor model 1.0):
  - "testplan per criterium" (Trace);
  - "slice-spec samenstellen" (Atlas, skill slice-spec);
  - "spec-PR openen" (hoofdsessie);
  - "epic en slice-taken in Jira" (backlog-manager licht).

**Afwijkingen en onduidelijkheden** (als vraag, niet stil ingevuld):
- het moment van de Jira-taken (vraag 78). De Jira-stap staat zowel in PRC-01 (eerste sliceplan) als in PRC-02 (sliceplan van een wens): het is dezelfde stap na elk akkoord op een sliceplan;
- wie de spec-PR opent en wie de spec vóór de merge controleert: in model 1.0 controleerde Atlas de backlog-items (ASM-83), maar die vervallen (vraag 79);
- de start van PRC-02 zonder het signaal van ACT-30.8 (vraag 80);
- de vaste controles van de hoofdsessie (ACT-02.53): in model 1.0 mechanisch ná GOV-06; in de weergave vóór de spec-PR, omdat GOV-06 samenvalt met de merge (vraag 89);
- de richtlijn van circa 400 regels per werkpakket (ASM-131) bij ACT-02.9 (vraag 90). De sectie Breaking changes in het implementatieplan blijft.

**Gevolgen van CHG-219 in de weergave, geen nieuwe keuze:**
- **PRC-03:** de route met Atlas als controleur bij GOV-18 (ACT-03.5, 03.6, 03.10, 03.14) valt weg, omdat GOV-18 samenvalt met GOV-31 (vraag 3).
- **PRC-04:** de hoofdsessie als vrager tijdens ACT-02.11 valt weg, omdat ACT-02.11 vervalt (vraag 2).

**Apart voorstel in model 1.0.** Dit valt niet samen met het eindontwerp. Het eindontwerp is een weergave; model 1.0 zelf (`organisatie/register.yaml`, PRC-02) beschrijft nog backlog-items, Jira per werkpakket en GOV-06 en GOV-18 apart. Vraag 4 van CHG-219 besloot daarom een apart voorstel in model 1.0. Dat blijft nodig om de twee modellen gelijk te houden. Vraag 81 vraagt of jouw akkoord op het eindontwerp ook dat akkoord mag zijn, zodat dat voorstel alleen nog doorvoert.

### 10.6 Vragen aan Carlo over Loop 1 (groep E)
89. Het gaat om de vaste controles van de hoofdsessie (elk werkpakket verwijst naar een eis, geen nieuwe scope, juiste contractversie): die gebeuren op de spec vóór de spec-PR, omdat het aparte akkoord op het contract nu samenvalt met de merge. Advies: ja. Bij nee gebeuren ze na de merge, en een fout komt dan pas na jouw akkoord boven.
78. Het gaat om wanneer de Jira-taken ontstaan: na jouw akkoord op het sliceplan maakt de backlog-manager het epic en meteen alle slice-taken van dat epic, in To Do, met het pad naar de spec; een slice-taak is pas op te pakken als zijn spec op main staat. Advies: ja, zo zien jij en de developers vroeg wat eraan komt. Bij nee komt elke slice-taak pas na de merge van zijn spec-PR.
79. Het gaat om de spec vóór de merge: Atlas stelt de spec samen, de hoofdsessie opent de spec-PR, en atlas-licht controleert de spec voordat jij (of de product owner) merget. Advies: ja. Bij nee blijft de toets door Atlas zelf uit model 1.0, die over backlog-items ging die niet meer bestaan.
80. Het gaat om de start van Loop 1 voor een volgende slice of wens: die start alleen op jouw verzoek (of na de eerste analyse); bij het lezen van de stand meldt de hoofdsessie wanneer alle slice-taken van een epic zijn opgepakt. Advies: ja. Bij nee is er geen melding en houd je dat zelf bij.
81. Het gaat om het aparte voorstel voor Loop 1 in organisatiemodel 1.0: jouw akkoord op dit eindontwerp geldt ook als akkoord op de Loop 1-wijzigingen, en dat voorstel voert ze daarna alleen nog door (met controle, zonder nieuwe vragen tenzij de controle iets vindt). Advies: ja. Bij nee krijg je voor Loop 1 later nog een eigen vragenronde.

Het akkoord op vraag 68-90 (B-213, met 68 omgedraaid, 86 vervallen en 85 op 180 minuten) is samen het akkoord op §10.3 en §10.5. Het eindontwerp is goedgekeurd op 2026-12-21 (B-214).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-21 | Opgesteld na de eis van Carlo, als aanvulling op CHG-219 | Socrates (AGT-02) |
| 0.2 | 2026-12-21 | Toets socrates-licht en atlas-licht (punten 1-13) | Socrates (AGT-02) |
| 0.3 | 2026-12-21 | Nacontrole socrates-licht en toets atlas-licht (B1, B2, W1-W9, A1-A6) | Socrates (AGT-02) |
| 1.0 | 2026-12-21 | Antwoorden van Carlo verwerkt: vraag 37 nee; 39, 45, 49, 54, 55 met eigen tekst; 63 en 64 nieuw en ja; ROL-33 niet ingevoerd; reviewgrens per slice vervalt, Sentinel CONCURRENCY 5; code dan security per slice. **Goedgekeurd (2026-12-21, Carlo)**; verwerkt in register 0.15 (B-211) | Socrates (AGT-02) |
| 1.0 + notitie | 2026-12-21 | Vraag 65 vastgelegd (besluit Carlo, geen maximum aantal delen en geen regelgrens); vraag 66 vastgelegd (besluit Carlo, AC-verificatie parallel); vraag 66 en 67 (hoogstens 3 agents, groepering) Goedgekeurd 2026-12-21, Carlo; vraag 68 vastgelegd (richting Carlo: volgorde code → security bij Sentinel; uitwerking nog niet getoetst); nog niet uitgewerkt in het model; open: grens van 10 werkpakketten | Socrates (AGT-02) |
| 1.1 | 2026-12-21 | §10 (CHG-220b): vraag 65-67 verwerkt als besloten (B-212); vraag 68 gemarkeerd; nieuw voorstel falende CI en reviews met vraag 69-77 en Loop 1 in het eindontwerp met vraag 78-81 (Concept, ter goedkeuring); register 0.16, PRC-39 1.2 | Socrates (AGT-02) |
| 1.2 | 2026-12-21 | Toets van atlas-licht (vraag 68, v73, v74, v75, v76) en nacontrole van socrates-licht verwerkt: vraag 68 uitgewerkt met 86 en 87; samengestelde vragen gesplitst (82-85); nieuw 88-90; getallen van de wachttijd rechtgezet (12 min per ronde van 3 delen); `invalid` en `incomplete` ingedeeld; gevolg bij nee herschreven waar het besloten tekst tegensprak; vragen in groepen A-E | Socrates (AGT-02) |
| 1.3 | 2026-12-21 | Antwoorden van Carlo verwerkt (B-213): 68 omgedraaid (volgorde in de workflow, Sentinel voert elke aanvraag los uit, geen gecombineerd verzoek; ASM-291 vervallen), 86 vervallen, 85 met 180 minuten, de rest ja; vraag 41 bevestigd. **Goedgekeurd (2026-12-21, Carlo)** op vraag 38-90; register 0.17, PRC-39 1.3 | Socrates (AGT-02) |
