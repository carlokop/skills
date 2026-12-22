# Voorstel CHG-208: de dev-loop met Jira, taakbranches in de hoofdworktree en Sentinel in de cloud

| | |
| --- | --- |
| Status | Goedgekeurd (2026-12-14, Carlo; besluit B-200) op versie 0.4: alle 37 vragen volgens het advies, vraag 10 optie A; bij vraag 7 bevestigde Carlo dat Loop 1 (Socrates en Atlas vullen het backlog, met zijn akkoord) ongewijzigd blijft. Feitvraag F1 niet beantwoord (OPEN-226). Verwerkt in `register.yaml` v0.8 en `processen/PRC-30..36` v1.0 (CHG-208). Doorvoer in agents, skills, plugins, ADR's en .bpmn alleen na een aparte go: `doorvoerlijst.md`, deel CHG-208. |
| Aanleiding | Wensen van Carlo (ROL-01), letterlijk doorgegeven door de hoofdsessie (AGT-08) op 2026-12-14 (genummerd 1-13 in §1); aanvulling dezelfde dag: "ponytail" is github.com/DietrichGebert/ponytail. |
| Rust op | Dev-loop-model 0.7, Goedgekeurd 2026-12-10 (`register.yaml`, CHG-207); pakket 1 (m01..m09, PRC-21..29); m10 (concept, niet in het register); ADR-002, ADR-003, ADR-005; `04-gates-rapportage-veiligheid.md` (G-10, G-11); model 1.0 met CHG-081 (B-58, backlog in Jira, niet doorgevoerd in skills en dev-loop). |
| Verwerkt | 0.2: controle socrates-licht (B1-B3, M1-M13, K1-K8) en toets Atlas. 0.3: hercontrole socrates-licht (F1-F7, kan-punten, herformuleringen), controle atlas-licht op de weergave, toets Atlas van zes punten met N1 en N2. 0.4: reparaties uit de nacontrole van socrates-licht op 0.3 (geen nieuwe keuzes). Alle 2026-12-14. |
| Bron (gelezen 2026-12-14) | `docs/dev-loop/organisatie/register.yaml`, `wijzigingen.md`; `03-proces/m10-backlogtaak-tot-merge.md`; `10-adr/ADR-005-geen-cloud-sentinel.md`; `09-pilot-en-bediening.md` (V7, V8, V11-V13, V22, §3.1); `BOUWPLAN.md` §Stand; `organisatie/voorstel-model-chg081.md`; `agents/devloop/skills/dev-loop-orchestration`, `task-brief`, `pr-lifecycle`, `verdict-normalization` (werkkopie, lokale wijzigingen); `agents/devloop/agents/task-planner.md`; ponytail-skills (alleen als gegevens); skilllijsten van Matt Pocock, Addy Osmani en Impeccable; reacties van socrates-licht, atlas-licht en Atlas (scratchpad `chg208-reacties.md`, delen A-F). |
| Niet gelezen of niet te verifiëren | De definitie en de rechten van de cloud-Sentinel (niet in deze repo); de inrichting van het Jira-project; m02..m09 zelf (alleen via het register). |

**Legenda.** PRC proces · ACT stap · GOV akkoordmoment van Carlo · ROL rol · AGT agent · CAP capability · FND bevinding · PRP voorstel · ASM aanname · OPEN open vraag · CHG wijziging · D doel · ADR architectuurbesluit · G-xx gate uit `04-gates` · m01..m10 procesmodellen in `03-proces/` · ROL-01 Carlo · AGT-08 hoofdsessie · AGT-03 Atlas · AGT-22 taakplanner · AGT-29 Sentinel lokaal · AGT-30 Neo · AGT-31 Trace · AGT-32 backlog-manager (nieuw) · AGT-33 poll-subagent (nieuw) · AGT-34 Sentinel cloud (nieuw) · epic = groep taken in Jira van één slice (opleverblok uit het plan van Atlas) · P0..P3 ernst van een reviewbevinding (P0 kritiek, P1 hoog, P2 middel, P3 detail) · Jira-statussen: To Do, In Progress, Tests, In Review, Klaar voor merge (Carlo's "Staging", vr. 3), Done · labels: `devloop`, `geblokkeerd`, `wacht-op-voorganger`, `review-geslaagd` (ASM-224).

Korte namen van de nieuwe elementen: §10.

## 1. Lezing van de opdracht

Getoetst tegen Carlo's letterlijke tekst.

| Wens (Carlo's woorden, kort) | Lezing | Open (vraag in §13) |
| --- | --- | --- |
| 1 "sentinel verplaatst naar een cloud omgeving ... skills lokaal behouden ... geen blijvend onderdeel van de devloop" | Reviews via `@ck-sentinel` op GitHub; de lokale Sentinel-plugin blijft voor lokaal testen, buiten de loop. | formaat (19), rechten (20), definitie (F1) |
| 2 ".worktrees binnen het project ... standaard volledig in de hoofdworktree ... ai editor zit altijd in de hoofdsessie" | Standaard alles in de hoofdworktree; een worktree in `.worktrees/` (in `.gitignore`) alleen op verzoek of voor echt parallel werk. | 12, 13, 35-37 |
| 3 "taakplanner maakt een plan, neo implementeert ... volgens tdd ... trace test ... en controleren of de implementatie voldoet aan het plan van atlas" | Wie de toets aan het plan doet, zegt Carlo niet. | 14 |
| 4 "code en security reviews anders ... backlog in jira ... mogelijk een backlog manager agent ... denk hier over na" | Jira is bron en geheugen (CHG-081); advies over een backlog-manager gevraagd. | 8, 9, 25 |
| 5 "in-progres toegewezen aan mij ... niet toegewezen ... todo ... taken die bij een gegeven feature horen ... laatste feature ... atlas gevraagd de volgende slice in het backlog te zetten" | Zoekvolgorde letterlijk overgenomen (PRC-30), behalve dat de volgende slice via Socrates en Atlas loopt (vr. 7). | 1, 5, 6, 7 |
| 6 "branch per taak zouden we kunnen maken ... in jira bij welke branch ... gecommit maar nog niet gepushed ... status tests ... herhaald tot alle taken ... Hierna wachten" | Overgenomen (PRC-31). | 10 |
| 7 "trace ... taak in tests ... checkout van die branch ... tests ... commit ... fail in-progres, anders in-review ... uitkomst als commentaar" | Overgenomen: geslaagd → In Review, daarna de toets aan het plan (PRC-32). | 12, 26 |
| 8 "eerst getest of die voldoet aan het plan van atlas ... fail in-progres ... Commit de code en maak een PR ... @ck-sentinel code review ... trace verder met de volgende taak" | "Commit de code": Neo en Trace hebben al gecommit; de stap is pushen en de PR (ASM-212). | 11, 14, 15 |
| 9 "subagent die via polling iedere 30s ... fail bij p0 en p1 ... p2 beoordeeld ... nieuwe taak in het backlog in-progres ... maximaal 2x ... uit de reacties in jira opgemaakt ... na 2 rondes p2 of p3 overgeslagen" | Overgenomen (PRC-33), behalve het pollen via een script (vr. 17); hersteltaak als nieuwe Jira-taak (ASM-223). | 17, 18, 21, 22 |
| 10 "feature branch ... de agent die het backlog bijhoudt ... merged alle taken ... controleren tegen de specificaties van atlas ... pr ... @ck-sentinel security review ... fail terug naar in-progres tot dit wel goed is ... staging ... bericht ... dit doe ik zelf" | Overgenomen (PRC-34), behalve het moment van de featurebranch (vr. 10) en een grens op "tot het goed is" (vr. 23); "Staging" = wacht op Carlo's goedkeuring, geen uitrol. | 3, 4, 10, 23, 24 |
| 11 "meerdere features tegelijkertijd ... controleren dat deze niet afhankelijk ... tweede worktree ... hoofdvenster vragen beantwoorden over alle worktrees" | PRC-35. Of de loop dit zelf start, zegt Carlo niet ("eventueel"). | 34-37 |
| 12 "design systeem aanleveren ... pagina ontwerp ... prototype of paginas ... designer/frontend agent (of neo) ... paginas niet heel veel anders dan eerder goedgekeurd ... eerst frontend met mock data en na goedkeuring pas het backend" | PRC-36; GOV-48 geldt voor elke frontend (Carlo's regel). Wie bepaalt "niet heel veel anders", zegt Carlo niet. | 30-33 |
| 13 "kijk wat er nu aan modellering is ... skills en agents die we nu ook hebben ... bestaande skills uit de repos van matt pocock, ponytail en addyosmani" | §8: per element blijft, verandert, vervalt of verhuist. Gebruik van externe skills in de loop is een keuze. | 27, 28, 29 |

## 2. Wat er nu staat

- **Loop 2 (model 0.7):** één feature = één worktree buiten de repo (`<repo>-worktrees/<feature>/`, V22), één branch, één draft-PR (ADR-002, ADR-003); de sessie draait in de worktree (A5). Per taak: taakbrief, testplan vóór de code (Trace, getoetst door simplicity-guard), bouw met TDD, gate-runner, drie toetsers (Trace, Sentinel lokaal, simplicity-guard), samengevoegd verdict, Atlas alleen bij een trigger, push door de hoofdsessie. Max. 3 herstelrondes (G-07). Per feature: featuretest, featurereview (G-10), Atlas, CI (G-11), ready, merge door Carlo (GOV-42).
- **Review:** lokaal (ADR-005); `design-drift` van Sentinel is invoer voor Atlas (besluit 16).
- **Backlog:** `docs/backlog/` (B-44); CHG-081: Jira, epic = slice, taak = werkpakket, subtaken; statussen To Do, In Progress, Done (ASM-126); alleen Carlo of zijn bouwsessie zet de status na To Do (ASM-100).
- **Bescherming:** padhook (Neo en Trace alleen in hun worktree; een worktree in de hoofdcheckout weigert alles), `integrity-check`, weigerregels (geen `gh pr merge`, geen push naar main/master, geen force), branch protection en een agent-account zonder merge-rechten volgens Carlo (V8, niet geverifieerd).
- **Voorraad:** runway-metrics (niet gebouwd) en GOV-44 starten Loop 1 (besluit 4b).
- **m10** (concept, niet in het register) tekent taak → merge; dit voorstel vervangt hem.

## 3. Tegenstrijdigheden met goedgekeurde besluiten

| Besluit nu | Wens | Gevolg |
| --- | --- | --- |
| ADR-005, G-10 (incrementele feature-review door de lokale Sentinel), besluit 18 | 1, 8, 9, 10 | ADR-005 en G-10 vervallen: het bereik van elke review is de PR (base..head); bij een taak-PR is dat de taak, bij de feature-PR de hele feature (ADR-007, PRP-237). Securityreview per risicotaak: vr. 15. FND-242. |
| G-11: CI groen en rebase schoon, na G-10 | 8, 10 | G-11 start bij "securityreview van de feature-PR geslaagd" in plaats van "G-10 goed"; "rebase schoon" vervalt (main wordt in de featurebranch gemerged, regel 4 §4.2); CI groen blijft (ASM-222, vr. 16). |
| ADR-002 (één feature = één worktree) en ADR-003 (draft-PR per feature) | 2, 6, 10 | Vervallen; ADR-008 "branch- en PR-model" (PRP-243). |
| Besluit 16: Atlas toetst op Sentinels design-drift-rapport | 3, 8 | Trace draait `design-drift` (taak en feature); Trace stelt alleen "conform" vast, elke afwijking naar Atlas (vr. 14). FND-242, FND-269. |
| V22 en A5: worktree buiten de repo, sessie in de worktree | 2 | Padhook en `integrity-check` passen niet (vr. 13). FND-243. |
| Besluit 10, `pr-lifecycle`: één draft-PR per feature, hoofdsessie pusht | 6, 8, 10 | PR per taak plus feature-PR; pushen door de backlog-manager (vr. 8, 10, 11). |
| G-04: testplan vóór de code | 7 | Trace test na de bouw (vr. 26). |
| D22 en D25: onafhankelijke eenvoudscontrole per taak (simplicity-guard) | 7, 13 | Valt weg bij ja op vr. 27. FND-270. |
| G-07: max. 3 herstelrondes | 9, 10 | Review max. 2 per PR; voor tests, toets aan het plan en de securityreview van de feature zegt Carlo "tot het goed is" (vr. 22, 23). FND-251. |
| CHG-081 ASM-126: To Do, In Progress, Done | 5-10 | Tests, In Review, Klaar voor merge erbij (vr. 2, 3); model 1.0 (PRP-240). FND-244. |
| CHG-081: Atlas maakt geen backlog-items; items pas na GOV-18 in Jira | 5 | Via Loop 1 (vr. 7). FND-249. |
| Besluit 4b: runway-metrics en GOV-44 | 5 | Eenvoudiger signaal (vr. 7). |
| GOV-32: zonder go start niets | 5 | Go alleen bij het starten van de loop (vr. 6). |
| GOV-39 en ASM-208: Carlo keurt zijn ontwerp op screenshots goed (major) | 12 | GOV-48: werkende frontend met mockdata vóór de backend (vr. 32). |
| Besluit 21: de hoofdsessie beslist niets inhoudelijks | 9 | P2/P3-beoordeling door de taakplanner (vr. 21). FND-250. |
| A13: Neo verplaatst taakbestanden | 4 | Vervalt (FND-255). |
| m09/GOV-43: "staging" is de uitrolomgeving | 10 | Naamsbotsing met Carlo's status "Staging" (vr. 3). FND-274. |

## 4. Opties waar Carlo kiest

**4.1 Wie doet het Jira- en GitHub-werk (vr. 8, 9)**

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Nieuwe agent backlog-manager (advies) | Lichte agent (Haiku of Sonnet): Jira (zoeken, status, toewijzen, labels, commentaar, hersteltaken), branches, push, PR's, `@ck-sentinel`-commentaar, taken samenvoegen. Geen code, geen merge naar main, geen oordeel. Neo en Trace krijgen `disallowedTools: mcp__*` (FND-262). | Lange Jira- en GitHub-antwoorden blijven uit de hoofdsessie (minder tokens, minder compaction); goedkoper per stap; één plek die in Jira schrijft; volgt Carlo's "agent die het backlog bijhoudt". | Eén agent erbij; opstartkosten per aanroep; Jira-toegang van een subagent is gedocumenteerd maar niet getest (OPEN-227: proef, vr. 9). |
| B. De hoofdsessie zelf | Zoals PR-beheer in de pilot (besluit 14), plus Jira. | Geen nieuwe agent. | Duurder model leest elk Jira- en GitHub-antwoord; vollere context. |
| C. Neo en Trace schrijven zelf in Jira | Elke agent zet eigen status en commentaar. | Geen tussenstap. | Jira-toegang bij drie agents; meer statusfouten; feature-, PR- en pollwerk blijft voor A of B. |

**4.2 Hoe komen de taken in de featurebranch (vr. 10)**

Feit: Neo bouwt eerst alle taken (wens 6). Een taak B die op taak A voortbouwt, takt af van de branch van A en bouwt dus op code van A die nog niet gereviewd is. Wordt A hersteld, dan moet B de nieuwe versie van A overnemen.

Regels bij A (Atlas, 2026-12-14): (1) taken altijd met een merge-commit, nooit squash of rebase; (2) een afhankelijke taak takt af van de branch van zijn voorganger; zijn reviewverzoek volgt pas als de voorganger in de featurebranch zit en de featurebranch in de taakbranch is gemerged (ACT-32.8, daarna opnieuw gate-runner); (3) een geslaagde taak gaat zonder checkout in de featurebranch met het werkmiddel `taak-merge` (`git merge-tree --write-tree`, `commit-tree`, `update-ref`, gewone push; git ≥ 2.38, hier 2.53), alleen als de featurebranch in geen enkele worktree uitgecheckt staat; bij een conflict stopt het en lost Neo op; (4) vóór de feature-PR wordt main in de featurebranch gemerged en draait de featuretest opnieuw; (5) de basis-sha bij het oppakken komt in het epic (ASM-229).

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Featurebranch bij het oppakken, taak erin na geslaagde review (advies; wijkt af van wens 10) | Taak-PR naar de featurebranch; na de geslaagde codereview zet `taak-merge` de taak in de featurebranch. | Door regel 2 komt alleen gereviewde code in de featurebranch, ook in een keten; conflicten tussen onafhankelijke taken komen per taak en klein; elke taak-PR toont alleen die taak. Bij een lange keten is de winst kleiner: elke review wacht op de vorige. | Wijkt af van "pas aan het eind mergen"; meer merge-stappen. |
| C. Carlo's wens letterlijk | Taakbranches van main; taak-PR's naar main (alleen voor de review); aan het eind maakt de backlog-manager de featurebranch en merget alles. | Precies de wens. | Een taak die voortbouwt, wordt beoordeeld met de code van zijn voorganger erbij (dubbel); open PR's naar main kunnen per ongeluk gemerged worden; alle conflicten komen aan het eind. Gevolg in het model: ACT-30.7 vervalt (featurebranch pas in ACT-34.1), ACT-31.2 takt af van main of de voorganger, ACT-32.6 richt de PR op main, ACT-32.8 en ACT-33.10 vervallen, ACT-34.1 merget alle taakbranches. |

Optie B (featurebranch vooraf, mergen aan het eind) is vervallen: strijdig met regel 2 bij ketens en alleen werkbaar met gestapelde PR's en meer stappen dan A (Atlas).

**4.3 Wachten op Sentinel (vr. 17)**

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Subagent start een script (advies; wijkt licht af van wens 9) | AGT-33 (Haiku) start `review-poll`: elke 30 s via `gh`, stopt bij de uitkomst of de time-out. | Eén of twee modelaanroepen per review. | Een klein script bouwen en testen. |
| B. Subagent pollt zelf (wens 9 letterlijk) | De subagent kijkt elke 30 s en denkt telkens na. | Geen script. | Tientallen modelaanroepen per review met de volle context. |

**4.4 Toets aan het plan per taak (vr. 14)**

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Trace stelt alleen "conform" vast, Atlas beoordeelt afwijkingen (advies) | Trace draait na zijn tests `design-drift` en vergelijkt met de plansecties; alleen zonder enige afwijking is het "conform". Elke afwijking gaat naar Atlas: aanvaardbaar (geen afwijking of klein, binnen het plan), code terug, of bij een grote afwijking of een gat in het plan GOV-38. | Atlas (duurste stap) alleen waar nodig; Trace kan afwijkingen betrouwbaar vinden, niet indelen. | `conformity-check` moet worden aangepast (PRP-234). |
| B. Atlas toetst elke taak | Zoals nu bij een trigger, maar altijd. | De architect oordeelt altijd. | Per taak een Atlas-aanroep. |

**4.5 Padcontrole bij werk in de hoofdworktree (vr. 13)**

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Loslaten (advies) | Padhook en `integrity-check` niet activeren; bescherming = weigerregels, branch protection (nog niet nagelopen), cloud-review, toets aan het plan, en bij een tweede worktree de nacontrole (ACT-35.8). | Geen herbouw. | Neo of Trace kan buiten de taak schrijven; alleen review en nacontrole zien dat achteraf. |
| B. Herbouwen | Hook en `integrity-check` aanpassen. | Behoudt de grens. | Dagen werk, nieuwe tests en review. |

## 5. Advies

Optie A in elke tabel van §4 en "ja" op alle vragen in §13 (bij vraag 10: optie A).

## 6. Hoe de loop loopt na akkoord (advies op alle vragen)

1. **Oppakken (PRC-30).** Koude start: Carlo start de loop (GOV-32). De backlog-manager zoekt volgens wens 5, alleen taken met label `devloop`; eerst de epic van deze map, en een hersteltaak van een feature die op merge wacht vóór een nieuwe feature. Nieuwe feature: alle taken van het epic op In Progress, op Carlo, label `devloop`; alleen een backendtaak die op zijn frontendtaak wacht krijgt label `geblokkeerd`; featurebranch van main, basis-sha in het epic. Wacht een andere feature nog op Carlo's merge, dan eerst de onafhankelijkheidstoets. Laatste epic in To Do: tegelijk start de voorbereiding van de volgende slice in Loop 1.
2. **Bouw (PRC-31).** Per taak in Jira-volgorde (een afhankelijke taak na zijn voorganger, op diens branch): taakbranch, taakbrief, Neo bouwt met TDD in de hoofdworktree en commit, gate-runner, status Tests met commentaar. Frontendtaken via PRC-36.
3. **Test (PRC-32).** Trace test elke taak in Tests; geslaagd → In Review; dan design-drift en toets aan het plan; afwijking → Atlas. Wacht de taak op een voorganger die nog niet in de featurebranch zit: label `wacht-op-voorganger`, en Trace gaat door met de volgende taak. Anders: push, taak-PR naar de featurebranch, `@ck-sentinel code review` (en `security review` bij een risico).
4. **Review (PRC-33).** Wachten via `review-poll`; normaliseren; P0/P1 altijd herstel, P2/P3 beoordeelt de taakplanner (Atlas bij een ontwerpkwestie); max. 2 herstelrondes per PR. Geslaagd → label `review-geslaagd`, `taak-merge` in de featurebranch; wachtende opvolgers komen vrij.
5. **Feature (PRC-34).** Main in de featurebranch, featuretest en design-drift (Trace), toets aan het plan (Atlas), feature-PR met Feature Brief, `@ck-sentinel security review` (PRC-33), CI van het project groen → Klaar voor merge en bericht aan Carlo (GOV-42). Na de merge: Done, branches weg.
6. **Parallel (PRC-35).** Alleen op verzoek, na een geslaagde proef, hoogstens twee features; worktree in `.worktrees/<epic>`; nacontrole na elke agentstap.
7. **UI (PRC-36).** Frontend met mockdata (Neo met Impeccable), UI-gates, design review (Trace), GOV-48; daarna komt de backendtaak vrij.

## 7. Procesmodellen

### 7.1 Wat de nieuwe modellen vervangen of wijzigen

| Model nu | Proces | Na akkoord |
| --- | --- | --- |
| m01 | PRC-21 idee tot release | Wijzigt: start-event "go op Ready-items" wordt "Carlo start de loop" (ACT-21.4, GOV-32); ACT-21.5 roept PRC-30..36 aan; "per feature een worktree" vervalt; ACT-21.7 is de merge van de feature-PR bij Klaar voor merge; ACT-21.8 (release) en PRC-29 blijven. |
| m02 | PRC-22 samenwerking één taak | Vervangen door PRC-31, 32, 33. |
| m03 | PRC-23 feature-levenscyclus | Vervangen door PRC-34 (featurebranch: PRC-30). |
| m04 | PRC-24 herstelronde | Vervangen door de hersteltaken in PRC-32, 33, 34. Storingen (crash, time-out, stop van de bouwer) en GOV-46 (zwaarder model) blijven als regels in PRC-31 (ACT-31.10). |
| m05 | PRC-25 orkestratie en hervatten | Toelating (ACT-25.3..25.6) vervangen door PRC-30 en PRC-35; hervatten leest Jira (ACT-25.1, 25.2); pauze en noodstop (ACT-25.7, 25.8) blijven. |
| m06 | PRC-26 backlog-bewaking | Vervalt bij ja op vr. 7; signaal in ACT-30.8. |
| m07 | PRC-27 vragenstroom | Ongewijzigd; een wachtende taak krijgt label `geblokkeerd` (ASM-224). |
| m08 | PRC-28 UI-route | Vervangen door PRC-36. |
| m09 | PRC-29 release-handoff | Ongewijzigd: de uitrol blijft buiten de loop (besluit 24a); "Klaar voor merge" is geen uitrol. |
| m10 (concept) | niet in het register | Vervangen door PRC-30..34 (FND-256). |

Lanes per rol of agent, Jira en GitHub als systemen. Alle labels staan tussen aanhalingstekens; "kleiner dan" staat in woorden. Geen `.bpmn`. De diagrammen tekenen optie A van vr. 10.

### 7.2 PRC-30 Taken oppakken in Jira (a)

Doel: de loop werkt aan één feature per werkmap, in de volgorde van wens 5. Trigger: koude start door Carlo, of de vorige feature staat op Klaar voor merge of Done. Eind: route naar PRC-31..34, wachten, of "niets te doen". Eigenaar ROL-01, beheer ROL-02.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G32{{"GOV-32 Loop starten (koude start)"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A5["ACT-30.5 Feature en stap bepalen"]
    A8["ACT-30.8 Volgende slice aanvragen in Loop 1"]
    A9["ACT-30.9 Onafhankelijkheid toetsen (zoals ACT-35.2)"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A10["ACT-35.3 Afhankelijkheid beoordelen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-30.1 In Progress op Carlo met label devloop zoeken"]
    X1{"gevonden?"}
    A2["ACT-30.2 In Progress zonder toewijzing zoeken"]
    X2{"gevonden?"}
    A3["ACT-30.3 Taken aan Carlo toewijzen"]
    A4["ACT-30.4 Eerste epic in To Do kiezen"]
    X3{"epic gevonden?"}
    X6{"wacht een andere feature nog op merge?"}
    A6["ACT-30.6 Feature op In Progress zetten"]
    A7["ACT-30.7 Featurebranch maken en basis vastleggen"]
    X4{"laatste epic in To Do?"}
    P1{"+"}
  end
  subgraph jira["Jira"]
    J[("Jira-project")]
  end
  S1(["Koude start"]) --> G32 --> A1
  S2(["Vorige feature Klaar voor merge of Done"]) --> A1
  A1 --> X1
  X1 -->|"ja"| A5
  X1 -->|"nee"| A2 --> X2
  X2 -->|"ja"| A3 --> A5
  X2 -->|"nee"| A4 --> X3
  X3 -->|"nee"| E1(["Niets te doen: melding aan Carlo"])
  X3 -->|"ja"| X6
  X6 -->|"nee"| A6
  X6 -->|"ja"| A9 --> X7{"onafhankelijk?"}
  X7 -->|"ja"| A6
  X7 -->|"nee"| E4(["Wachten tot de andere feature Done is"])
  X7 -->|"twijfel"| A10 --> X8{"oordeel Atlas"}
  X8 -->|"onafhankelijk"| A6
  X8 -->|"afhankelijk"| E4
  A6 --> A7 --> X4
  X4 -->|"ja"| P1
  P1 --> A8 --> E3(["Loop 1 loopt parallel"])
  P1 --> A5
  X4 -->|"nee"| A5
  A5 --> E2(["PRC-31, 32, 33 of 34 volgens de status, bij Klaar voor merge wachten op GOV-42"])
  A1 -.->|"Jira 2 keer niet bereikbaar"| G37
  G37 -.->|"opnieuw proberen"| A1
  G37 -->|"stoppen"| E5(["Loop gestopt"])
  A1 -.- J
  A6 -.- J
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-30.1 | In Progress op Carlo met label devloop zoeken | AGT-32 | Jira, label `devloop` (vr. 5); eerst de epic van deze map, dan een hersteltaak van een feature die op merge wacht; ook taken op Klaar voor merge, zodat ACT-30.5 op conflicten met main kan controleren | taken per epic, met hun status | X1 |
| ACT-30.2 | In Progress zonder toewijzing zoeken | AGT-32 | Jira | taken zonder toewijzing | X2 |
| ACT-30.3 | Taken aan Carlo toewijzen | AGT-32 | gevonden taken | op Carlo, label `devloop`, commentaar | ACT-30.5 |
| ACT-30.4 | Eerste epic in To Do kiezen | AGT-32 | epics in To Do in Jira-volgorde, koppelingen | eerste epic waarvan de voorgangers Done zijn | X3 |
| ACT-30.5 | Feature en stap bepalen | AGT-08 | statussen en labels van de feature | In Progress → PRC-31; Tests → PRC-32; In Review zonder reviewverzoek → PRC-32; In Review met verzoek → PRC-33; alle taken `review-geslaagd` → PRC-34; Klaar voor merge → AGT-32 kijkt of de PR nog te mergen is (conflict met main → ACT-34.4), verder wachten | PRC-31..34 |
| ACT-30.6 | Feature op In Progress zetten | AGT-32 | epic | epic en taken In Progress, op Carlo, label `devloop`; een backendtaak die op zijn frontendtaak wacht: label `geblokkeerd` (ASM-224) | ACT-30.7 |
| ACT-30.7 | Featurebranch maken en basis vastleggen | AGT-32 | main | featurebranch (naam volgens het project), gepusht; naam en basis-sha in het epic (ASM-229) | X4 |
| ACT-30.8 | Volgende slice aanvragen in Loop 1 | AGT-08 | signaal "laatste epic" | start PRC-02 (model 1.0) met GOV-07 en GOV-18; items pas na GOV-18 in Jira | einde (parallel) |
| ACT-30.9 | Onafhankelijkheid toetsen | AGT-08 (zoals ACT-35.2) | beide epics | onafhankelijk, afhankelijk of twijfel (ASM-226) | X7 |

Jira niet bereikbaar: wachten, melden, na 2 mislukte pogingen GOV-37 (ASM-221).

### 7.3 PRC-31 Bouw per taak (b)

Doel: elke taak gebouwd, gecommit en op Tests. Trigger: ACT-30.5 met taken In Progress. Eind: alle bouwbare taken op Tests en melding aan PRC-32, of escalatie.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37{{"GOV-37 Escalatie beslissen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A1["ACT-31.1 Volgende taak kiezen en geheugen controleren"]
    X1{"taak In Progress zonder label geblokkeerd?"}
    X2{"DoR in orde?"}
    A4["ACT-31.4 Vraag via vragenstroom (PRC-27)"]
    X8{"frontendtaak?"}
    A6["ACT-31.6 Gate-runner draaien"]
    X3{"gates groen?"}
    A10["ACT-31.10 Herplannen met andere variant"]
    A8["ACT-31.8 Trace melden dat taken klaarstaan"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A2["ACT-31.2 Taakbranch maken en in Jira zetten"]
    A7["ACT-31.7 Status Tests zetten met commentaar"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A3["ACT-31.3 Taakbrief schrijven"]
  end
  subgraph neo["AGT-30 Neo, Neo-licht of Neo-diep"]
    A5["ACT-31.5 Bouwen met TDD en committen"]
    X9{"gestopt?"}
  end
  S(["Taken In Progress (ACT-30.5)"]) --> A1 --> X1
  X1 -->|"nee"| A8 --> E(["PRC-32"])
  X1 -->|"ja"| A2 --> A3 --> X2
  X2 -->|"nee"| A4
  A4 -.->|"antwoord"| A3
  X2 -->|"ja"| X8
  X8 -->|"ja"| E6(["PRC-36, daarna ACT-31.7"])
  X8 -->|"nee"| A5 --> X9
  X9 -->|"ja, schema, contract of pakket buiten het plan"| G38
  X9 -->|"ja, andere reden"| A10 --> X10{"3 keer herpland?"}
  X10 -->|"nee"| A5
  X10 -->|"ja"| G37
  X9 -->|"nee"| A6 --> X3
  X3 -->|"groen"| A7 --> A1
  X3 -.->|"rood, minder dan 3 keer"| A5
  X3 -->|"rood, 3 keer"| G37
  G37 -.->|"extra ronde"| A5
  G37 -->|"stoppen of planwijziging"| E2(["Taak gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| A5
  G38 -.->|"code terug naar plan"| A5
  G38 -->|"planwijziging of stoppen"| E2
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-31.1 | Volgende taak kiezen en geheugen controleren | AGT-08 (werkmiddel memory-check) | taken In Progress van de feature, Jira-volgorde, labels (ASM-213, ASM-228) | volgende taak, of "alle bouwbare taken gebouwd" | X1 |
| ACT-31.2 | Taakbranch maken en in Jira zetten | AGT-32 | featurebranch, of de branch van de voorganger (ASM-225) | taakbranch uitgecheckt in de hoofdworktree; naam in de Jira-taak. Hersteltaak vóór merge: de branch van de oorspronkelijke taak (ASM-223) | ACT-31.3 |
| ACT-31.3 | Taakbrief schrijven | AGT-22 | Jira-taak (door AGT-32 aangeleverd), subtaken als checklist (ASM-227), eerder commentaar, plan-uittreksel uit de basis | `task-brief.md` (lokaal, buiten git) | X2 |
| ACT-31.4 | Vraag via vragenstroom | AGT-08 | open punt | antwoord (PRC-27); taak label `geblokkeerd` zolang hij wacht; AGT-32 haalt het label weg zodra het antwoord er is | ACT-31.3 |
| ACT-31.5 | Bouwen met TDD en committen | AGT-30/20/21 | taakbrief | commits op de taakbranch (niet gepusht); commentaartekst in het eindbericht | X9 |
| ACT-31.6 | Gate-runner draaien | AGT-08 (werkmiddel gate-runner) | taakbranch | groen of rood | X3 |
| ACT-31.7 | Status Tests zetten met commentaar | AGT-32 | eindbericht Neo, gates | Jira: Tests, op Carlo, commentaar (branch, commit, samenvatting) | ACT-31.1 |
| ACT-31.8 | Trace melden dat taken klaarstaan | AGT-08 | alle bouwbare taken gebouwd | start PRC-32 | einde |
| ACT-31.10 | Herplannen met andere variant | AGT-08 | stop van de bouwer, crash of time-out (storing, geen herstelronde, 19c) | Neo-licht → Neo → Neo-diep; Neo-diep stopt → GOV-37; zwaarder model buiten de grens → GOV-46 | X10 |

Carlo's eigen niet-gecommitte wijzigingen in de hoofdworktree laten het uitchecken mislukken: de loop stopt en meldt het (ASM-230).

### 7.4 PRC-32 Test en toets aan het plan per taak (c)

Doel: elke taak getest, aan het plan getoetst en ter review aangeboden. Trigger: ACT-31.8, of een opvolger komt vrij (ACT-33.13). Eind: geen taken meer in Tests.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37{{"GOV-37 Escalatie beslissen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-32.1 Volgende taak in Tests ophalen"]
    A3["ACT-32.3 Terugzetten naar In Progress met commentaar"]
    A7["ACT-32.7 In Review zetten met testcommentaar"]
    A9["ACT-32.9 Label wacht-op-voorganger zetten"]
    A8["ACT-32.8 Featurebranch in de taakbranch mergen"]
    A6["ACT-32.6 Pushen, taak-PR openen, review vragen"]
  end
  subgraph trace["AGT-31 Trace"]
    A2["ACT-32.2 Tests schrijven, draaien en committen"]
    A4["ACT-32.4 Taak aan het plan toetsen (alleen conform vaststellen)"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A5["ACT-32.5 Afwijking beoordelen"]
  end
  subgraph gh["GitHub"]
    PR[("taak-PR met @ck-sentinel")]
  end
  S(["Melding: taken klaar (ACT-31.8)"]) --> A1 --> X1{"taak in Tests?"}
  S2(["Opvolger vrij (ACT-33.13)"]) --> A8
  X1 -->|"nee"| E(["Geen taken in Tests: terug naar ACT-30.5, taken In Progress naar PRC-31"])
  X1 -->|"ja"| A2 --> X2{"tests geslaagd?"}
  X2 -->|"nee"| A3 --> X5{"3 keer gezakt?"}
  X5 -->|"nee"| A1
  X5 -->|"ja"| G37
  X2 -->|"ja"| A7 --> A4 --> X3{"conform?"}
  X3 -->|"nee of twijfel"| A5 --> X4{"besluit Atlas"}
  X4 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X6
  X4 -->|"code terug"| A3
  X4 -->|"grote afwijking of gat in het plan"| G38
  X3 -->|"ja"| X6{"wacht de taak op een voorganger buiten de featurebranch?"}
  X6 -->|"ja"| A9 --> A1
  X6 -->|"nee"| A6
  A8 --> X7{"uitkomst merge en gates"}
  X7 -->|"conflict"| E7(["Merge afgebroken, In Progress met commentaar mergeconflict: ACT-33.12, daarna via ACT-31.7 op Tests"])
  X7 -->|"gates rood"| A3
  X7 -->|"groen"| A6
  A6 --> PR
  A6 --> A1
  PR --> E2(["PRC-33 voor deze taak"])
  G37 -.->|"extra ronde"| A3
  G37 -->|"stoppen"| E3(["Taak gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| X6
  G38 -->|"code terug naar plan"| A3
  G38 -->|"planwijziging of stoppen"| E3
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-32.1 | Volgende taak in Tests ophalen | AGT-32, met memory-check door AGT-08 (ASM-228) | Jira: Tests, op Carlo, `devloop`, lopende epic | taak, branch uitgecheckt | X1 |
| ACT-32.2 | Tests schrijven, draaien en committen | AGT-31 | taakbrief (criteria), geen redenering van Neo | testcommits; per criterium PASS/FAIL met bewijs; commentaartekst | X2 |
| ACT-32.3 | Terugzetten naar In Progress met commentaar | AGT-32 | uitkomst | In Progress, commentaar met wat faalt en de ronde | X5 |
| ACT-32.7 | In Review zetten met testcommentaar | AGT-32 | geslaagde tests | In Review, commentaar met de testuitkomst (wens 7) | ACT-32.4 |
| ACT-32.4 | Taak aan het plan toetsen | AGT-31 | taakbrief, plansecties uit de basis, diff; eigen `design-drift`: klassen en modules alleen buiten de testmappen, pakketten in alle manifesten | "conform" (geen afwijking), met Jira-commentaar via AGT-32; of "afwijking" met bevindingen. Een pakket of project dat Trace zelf toevoegde, gaat naar Atlas (FND-267) | X3 |
| ACT-32.5 | Afwijking beoordelen | AGT-03 | bevindingen, plansecties | aanvaardbaar (geen of klein, binnen het plan), code terug, of grote afwijking/gat in het plan → GOV-38; verdict bij de lokale rapporten (buiten git, vr. 25), samenvatting als Jira-commentaar via AGT-32 | X4 |
| ACT-32.9 | Label wacht-op-voorganger zetten | AGT-32 | taak met voorganger buiten de featurebranch | label `wacht-op-voorganger`, commentaar; Trace gaat door | ACT-32.1 |
| ACT-32.8 | Featurebranch in de taakbranch mergen | AGT-32 (checkt de taakbranch uit in de hoofdworktree, dan `git merge --no-ff`), daarna AGT-08 (gate-runner) | voorganger zit in de featurebranch (ACT-33.13) | merge-commit; gates op de merge-sha; merge-sha en uitslag als Jira-commentaar. Conflict: merge afbreken, In Progress met het commentaar "mergeconflict" (geen label), ACT-33.12 (telt niet als testronde); daarna zet ACT-31.7 de taak op Tests. Gates rood: ACT-32.3 (testronde) | X7 |
| ACT-32.6 | Pushen, taak-PR openen, review vragen | AGT-32 | taak klaar voor review; risico's uit de brief | push; taak-PR naar de featurebranch (bij een hersteltaak: de bestaande PR); als de CI niet op PR's naar een featurebranch draait: sha en uitslag van de gate-runner als PR-commentaar (ASM-222); `@ck-sentinel code review` (+ `security review` bij een risico, vr. 15); commentaar in Jira | PRC-33; ACT-32.1 |

Een taak die terug naar In Progress gaat, komt via ACT-30.5 weer in PRC-31. Tests van Trace op een oude versie van de voorganger: zonder conflict blijven de commits gelijk en draait de gate-runner alle tests opnieuw op de merge-sha; het bewijs geldt als merge-sha en uitslag in Jira staan (Atlas).

### 7.5 PRC-33 Review afhandelen (d)

Doel: een taak-PR of de feature-PR door de cloud-Sentinel beoordeeld en hersteld, met hoogstens 2 herstelrondes per PR. Trigger: ACT-32.6 (taak-PR) of ACT-34.6 (feature-PR). Eind: review geslaagd (taak in de featurebranch, of terug naar PRC-34), hersteltaak, of escalatie.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37a{{"GOV-37 Escalatie: review komt niet of is onleesbaar"}}
    G37b{{"GOV-37 Escalatie: P0 of P1 na 2 rondes"}}
    G37c{{"GOV-37 Escalatie: featurebranch uitgecheckt"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    P1{"+"}
    A4["ACT-33.4 Uitkomst normaliseren"]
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
    A3["ACT-33.3 Reviewverzoek opnieuw plaatsen"]
    A7["ACT-33.7 Hersteltaak in Jira zetten"]
    A9["ACT-33.9 Review geslaagd vastleggen"]
    A10["ACT-33.10 Taak in de featurebranch mergen"]
    A13["ACT-33.13 Wachtende opvolgers vrijgeven"]
  end
  S(["Reviewverzoek op taak-PR of feature-PR"]) --> P1
  P1 --> A1
  P1 --> A2 --> X1{"uitkomst binnen de tijd?"}
  X1 -->|"nee, eerste keer"| A3 --> A2
  X1 -->|"nee, tweede keer"| G37a
  X1 -->|"ja"| A4 --> X0{"volledig en leesbaar?"}
  X0 -->|"nee, eerste keer"| A3
  X0 -->|"nee, tweede keer"| G37a
  X0 -->|"ja"| X8{"ontwerpafwijking gemeld?"}
  X8 -->|"ja"| A11 --> X9{"besluit Atlas"}
  X9 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X2
  X9 -->|"code terug"| A6
  X9 -->|"grote afwijking of gat in het plan"| G38
  X8 -->|"nee"| X2{"bevindingen en rondes"}
  X2 -->|"geen bevindingen"| A9
  X2 -->|"alleen P2 of P3, al 2 rondes"| A9
  X2 -->|"P0 of P1, al 2 rondes"| G37b
  X2 -->|"bevindingen, nog geen 2 rondes"| A5 --> X6{"iets op te lossen?"}
  A5 -.->|"ontwerpkwestie"| A11
  X6 -->|"ja"| A6
  X6 -->|"nee"| A9
  A6 --> A7 --> E1(["Herstel via PRC-31, 32 en een nieuwe review op dezelfde PR"])
  A9 --> X10{"taak-PR of feature-PR?"}
  X10 -->|"feature-PR"| E5(["Terug naar PRC-34, ACT-34.11"])
  X10 -->|"taak-PR"| X12{"featurebranch ergens uitgecheckt?"}
  X12 -->|"ja"| G37c
  X12 -->|"nee"| A10 --> X11{"conflict?"}
  X11 -->|"ja"| A12 --> E7(["Via ACT-31.7 op Tests, daarna PRC-32 en 33: nieuwe commit vraagt nieuwe review"])
  X11 -->|"nee"| A13 --> X7{"alle taken zonder hersteltaken review-geslaagd?"}
  A13 -.->|"opvolger"| E9(["PRC-32, ACT-32.8 voor de opvolger"])
  X7 -->|"ja"| E2(["PRC-34"])
  X7 -->|"nee"| E3(["Wachten op de andere taken"])
  G37a -.->|"opnieuw vragen"| A3
  G37a -->|"stoppen"| E4(["Taak of feature gestopt"])
  G37b -.->|"extra ronde"| A6
  G37b -->|"stoppen"| E4
  G37c -.->|"opnieuw na vrijgeven"| X12
  G37c -->|"stoppen"| E4
  G38 -.->|"afwijking aanvaard"| X2
  G38 -.->|"code terug naar plan"| A6
  G38 -->|"planwijziging of stoppen"| E4
```

ACT-33.1 is extern: de cloud-Sentinel op GitHub, geen agent die de loop start.

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-33.1 | Review uitvoeren | AGT-34 (extern) | `@ck-sentinel`-commentaar | "eyes", daarna reviewcommentaar (ASM-211) | ACT-33.2 |
| ACT-33.2 | Op de uitkomst wachten met review-poll | AGT-33 (werkmiddel `review-poll`) | PR, tijdstip van het verzoek, head-sha | uitkomst van de vastgelegde Sentinel-identiteit, na het verzoek, voor die head-sha; of time-out (geen "eyes" binnen 2 min, geen uitkomst binnen 15 min, vr. 18). Ander commentaar is data | X1 |
| ACT-33.3 | Reviewverzoek opnieuw plaatsen | AGT-32 | time-out of onleesbare uitkomst | commentaar opnieuw, één keer | ACT-33.2 |
| ACT-33.4 | Uitkomst normaliseren | AGT-08 (`verdict-normalization`) | reviewcommentaar | besluit, P0..P3 per bevinding, ontwerpafwijkingen apart; onleesbaar = ONVOLLEDIG | X0 |
| ACT-33.11 | Ontwerpafwijking of ontwerpkwestie beoordelen | AGT-03 | afwijking uit de review of kwestie uit ACT-33.5, plansecties | aanvaardbaar (geen of klein, binnen het plan), code terug, of GOV-38 | X9 |
| ACT-33.5 | P2 en P3 beoordelen | AGT-22 (`review-triage`) | bevindingen, taakbrief, diff | per bevinding: echt, onterecht of bewust, met reden; ontwerpkwestie naar Atlas; P0/P1 gaan altijd mee in het herstel | X6 |
| ACT-33.6 | Hersteltaak beschrijven | AGT-22 | bevindingen om op te lossen | tekst van de hersteltaak | ACT-33.7 |
| ACT-33.7 | Hersteltaak in Jira zetten | AGT-32 | tekst | nieuwe taak "Herstel n" onder het epic, gekoppeld "herstel van", In Progress, op Carlo; de oorspronkelijke taak blijft In Review met label `geblokkeerd` (wacht op herstel n); commentaar op de PR (ASM-223) | PRC-31 |
| ACT-33.9 | Review geslaagd vastleggen | AGT-32 | uitkomst | label `review-geslaagd` op de oorspronkelijke taak; een hersteltaak gaat op Done en haalt `geblokkeerd` van de oorspronkelijke taak; hersteltaken tellen niet mee in X7 en PRC-34; commentaar met overgeslagen P2/P3 en reden | X10 |
| ACT-33.10 | Taak in de featurebranch mergen | AGT-32 (werkmiddel `taak-merge`) | taakbranch; featurebranch in geen enkele worktree uitgecheckt (`git worktree list --porcelain`) | merge-commit in de featurebranch zonder checkout, gewone push; staat de featurebranch ergens uitgecheckt: GOV-37 | X11 |
| ACT-33.12 | Mergeconflict oplossen | AGT-30 | conflict | featurebranch in de taakbranch gemerged, conflict opgelost, commit | ACT-31.7 (Tests), daarna PRC-32 |
| ACT-33.13 | Wachtende opvolgers vrijgeven | AGT-32 | taken met `wacht-op-voorganger` waarvan de voorganger nu in de featurebranch zit | label weg; per opvolger ACT-32.8 | X7; PRC-32 |

Teller per PR = aantal hersteltaken met de koppeling "herstel van" naar die taak of feature (ASM-223). Een nieuwe commit maakt een eerdere uitkomst ongeldig (ADR-007).

### 7.6 PRC-34 Feature-integratie en securityreview tot Klaar voor merge (e)

Doel: een geteste, getoetste en op security gereviewde feature-PR met groene CI bij Carlo. Trigger: alle taken `review-geslaagd` (hersteltaken tellen niet mee). Eind: merge door Carlo en Done, of escalatie.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G42{{"GOV-42 Feature-PR beoordelen en mergen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    C1["ACT-34.7 Securityreview afhandelen (deelproces PRC-33)"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-34.1 Featurebranch controleren"]
    A10["ACT-34.10 Main in de featurebranch mergen"]
    A6["ACT-34.6 Feature-PR openen en securityreview vragen"]
    A11["ACT-34.11 CI van het project lezen"]
    A8["ACT-34.8 Klaar voor merge zetten en Carlo melden"]
    A9["ACT-34.9 Done zetten en opruimen"]
    A4["ACT-34.4 Hersteltaak in Jira zetten"]
  end
  subgraph neo["AGT-30 Neo"]
    A2["ACT-34.2 Mergeconflict oplossen"]
  end
  subgraph trace["AGT-31 Trace"]
    A3["ACT-34.3 Feature testen en design-drift draaien"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A5["ACT-34.5 Feature aan het plan toetsen"]
  end
  S(["Alle taken zonder hersteltaken review-geslaagd"]) --> A1 --> A10 --> X1{"conflict?"}
  X1 -->|"ja"| A2 --> A10
  X1 -->|"nee"| A3 --> X2{"featuretest geslaagd?"}
  X2 -->|"nee"| A4
  X2 -->|"ja"| A5 --> X3{"uitkomst Atlas"}
  X3 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| A6
  X3 -->|"code terug"| A4
  X3 -->|"grote afwijking of gat in het plan"| G38
  A6 --> C1
  C1 -->|"geslaagd"| A11 --> X6{"CI groen?"}
  C1 -.->|"herstel nodig, hersteltaak gemaakt in PRC-33"| E1
  X6 -->|"nee"| A4
  X6 -->|"ja"| A8 --> G42
  A4 --> X5{"3 keer gezakt?"}
  X5 -->|"nee"| E1(["PRC-31 tot 33 voor de hersteltaak, daarna opnieuw ACT-34.1"])
  X5 -->|"ja"| G37
  G42 -->|"gemerged"| A9 --> E2(["Feature klaar: PRC-30"])
  G42 -.->|"wijzigingen gevraagd"| A4
  G37 -.->|"extra ronde"| E1
  G37 -->|"stoppen"| E3(["Feature gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| A6
  G38 -.->|"code terug naar plan"| A4
  G38 -->|"planwijziging of stoppen"| E3
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-34.1 | Featurebranch controleren | AGT-32 | taken met `review-geslaagd` | alle taken zitten in de featurebranch | ACT-34.10 |
| ACT-34.10 | Main in de featurebranch mergen | AGT-32 (`git merge --no-ff` in de uitgecheckte featurebranch) | main | merge-commit, gepusht (regel 4) | X1 |
| ACT-34.2 | Mergeconflict oplossen | AGT-30 | conflict | opgeloste merge | ACT-34.10 |
| ACT-34.3 | Feature testen en design-drift draaien | AGT-31 | featurebranch (in deze map uitgecheckt, nergens anders), criteria van alle taken | featuretest met bewijs; design-drift over de feature voor Atlas; commentaar op het epic | X2 |
| ACT-34.4 | Hersteltaak in Jira zetten | AGT-32 | bevinding (test, Atlas, CI, conflict met main, Carlo) | taak "Herstel feature n" onder het epic, eigen branch van de featurebranch, PR naar de featurebranch (ASM-223) | X5 |
| ACT-34.5 | Feature aan het plan toetsen | AGT-03 | featurediff, design-drift van Trace, plansecties uit de basis (`conformity-check`) | aanvaardbaar, code terug, of GOV-38 | X3 |
| ACT-34.6 | Feature-PR openen en securityreview vragen | AGT-32 | geslaagde feature | push, PR naar main met Feature Brief (`status-report`), `@ck-sentinel security review` | ACT-34.7 |
| ACT-34.7 | Securityreview afhandelen | AGT-08, deelproces PRC-33 | feature-PR | geslaagd of hersteltaak | ACT-34.11 |
| ACT-34.11 | CI van het project lezen | AGT-32 | feature-PR | groen of rood (G-11, ASM-222) | X6 |
| ACT-34.8 | Klaar voor merge zetten en Carlo melden | AGT-32 | groene CI | taken op Klaar voor merge (vr. 4); bericht met PR-link (werkmiddel `notify`) | GOV-42 |
| ACT-34.9 | Done zetten en opruimen | AGT-32 | merge door Carlo | taken en epic Done; branches verwijderd; worktree opgeruimd (PRC-35) | PRC-30 |

Gaat main verder terwijl de PR wacht: bij elke run van PRC-30 kijkt AGT-32 of de PR nog te mergen is (ACT-30.5); een conflict wordt een hersteltaak via ACT-34.4.

### 7.7 PRC-35 Parallelle features met worktrees (f)

Doel: een tweede feature tegelijk zonder dat ze elkaar raken. Trigger: verzoek van Carlo (vr. 35). Eind: tweede feature in `.worktrees/<epic>` gemerged en opgeruimd, of niet gestart.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    S(["Verzoek: tweede feature tegelijk"])
    V(["Vraag over een feature of worktree"])
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie (altijd in de hoofdworktree)"]
    X0{"proef geslaagd en minder dan 2 features actief?"}
    A1["ACT-35.1 Kandidaat-feature kiezen"]
    A2["ACT-35.2 Onafhankelijkheid toetsen"]
    X9{"geheugen genoeg?"}
    A5["ACT-35.5 Feature uitvoeren in de worktree"]
    A8["ACT-35.8 Beide mappen nacontroleren"]
    A6["ACT-35.6 Vragen over alle worktrees beantwoorden"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A3["ACT-35.3 Afhankelijkheid beoordelen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A4["ACT-35.4 Worktree maken in .worktrees"]
    A7["ACT-35.7 Worktree opruimen"]
  end
  S --> X0
  X0 -->|"nee"| E0(["Niet parallel: melding aan Carlo"])
  X0 -->|"ja"| A1 --> A2 --> X1{"onafhankelijk?"}
  X1 -->|"twijfel"| A3 --> X2{"oordeel Atlas"}
  X2 -->|"onafhankelijk"| X9
  X2 -->|"afhankelijk"| E1(["Wachten tot de eerste feature Done is"])
  X1 -->|"nee"| E1
  X1 -->|"ja"| X9
  X9 -->|"nee"| E0
  X9 -->|"ja"| A4 --> A5 --> A8 --> X10{"beide mappen zoals verwacht?"}
  X10 -->|"nee"| G37
  X10 -->|"ja"| X3{"feature gemerged?"}
  X3 -.->|"nee, volgende stap"| A5
  X3 -->|"ja"| A7 --> E2(["Worktree weg"])
  G37 -.->|"herstellen en doorgaan"| A5
  G37 -->|"stoppen"| E3(["Tweede feature gestopt"])
  V --> A6 --> E6(["Antwoord aan Carlo"])
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-35.1 | Kandidaat-feature kiezen | AGT-08 | regels van PRC-30 (via AGT-32) | volgend epic | ACT-35.2 |
| ACT-35.2 | Onafhankelijkheid toetsen | AGT-08 | Jira-koppelingen, verwachte bestanden uit plan en briefs | onafhankelijk, afhankelijk of twijfel (ASM-226) | X1 |
| ACT-35.3 | Afhankelijkheid beoordelen | AGT-03 (`architect-implementation-plan`) | beide epics (inhoud aangeleverd door AGT-08), plan | onafhankelijk of afhankelijk | X2 |
| ACT-35.4 | Worktree maken in .worktrees | AGT-32 (werkmiddel `worktree-lifecycle`) | epic, eerste taakbranch | `.worktrees/<epic>` op de eerste taakbranch (niet op de featurebranch, zodat `taak-merge` die kan bijwerken), met eigen `.env`, poorten en testdatabase | ACT-35.5 |
| ACT-35.5 | Feature uitvoeren in de worktree | AGT-08 | PRC-31..34, absoluut worktreepad in elke opdracht (`cd <wt> && ...`) | stap uitgevoerd (OPEN-229) | ACT-35.8 |
| ACT-35.8 | Beide mappen nacontroleren | AGT-08 | `git -C` op de hoofdmap en de worktree | elke map op de verwachte branch, alleen de verwachte nieuwe commits, geen andere wijzigingen | X10 |
| ACT-35.6 | Vragen over alle worktrees beantwoorden | AGT-08 | `git worktree list`, Jira | antwoord | einde |
| ACT-35.7 | Worktree opruimen | AGT-32 | merge | worktree en branches weg | einde |

### 7.8 PRC-36 UI-route: frontend eerst met mockdata (g)

Doel: geen backendwerk voor een scherm dat Carlo nog niet als werkende frontend zag. Trigger: frontendtaak in PRC-31 (X8). Eind: frontend goedgekeurd, backendtaak vrij en frontendtaak naar Tests; of de taak wacht met label `geblokkeerd`.

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    A2["ACT-36.2 Design system en paginaontwerp aanleveren"]
    G48{{"GOV-48 Frontend met mockdata goedkeuren"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A8["ACT-36.8 Beoordelen of het scherm lijkt op een goedgekeurd scherm"]
    A1["ACT-36.1 Ontwerp vragen"]
    A5["ACT-36.5 UI-gates draaien"]
  end
  subgraph neo["AGT-30 Neo met Impeccable"]
    A4["ACT-36.4 Frontend bouwen met mockdata"]
  end
  subgraph trace["AGT-31 Trace"]
    A6["ACT-36.6 Design review"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A7["ACT-36.7 Backendtaak vrijgeven"]
  end
  S(["Frontendtaak uit PRC-31"]) --> A8 --> X1{"design system aanwezig en ontwerp geleverd, of lijkt het scherm op een goedgekeurd scherm?"}
  X1 -->|"nee of twijfel"| A1 --> A2 --> A8
  X1 -->|"ja"| A4 --> A5 --> A6 --> X2{"design review geslaagd?"}
  X2 -.->|"nee, minder dan 3 keer"| A4
  X2 -->|"nee, 3 keer"| G37
  X2 -->|"ja"| G48
  G48 -->|"akkoord"| A7 --> E1(["Backendtaak in PRC-31, frontendtaak naar ACT-31.7"])
  G48 -.->|"niet akkoord, minder dan 3 keer"| A4
  G48 -->|"niet akkoord, 3 keer"| G37
  G37 -.->|"extra ronde"| A4
  G37 -->|"stoppen"| E3(["Taak gestopt"])
```

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-36.8 | Beoordelen of het scherm lijkt op een goedgekeurd scherm | AGT-08 | paginabrief, goedgekeurde schermen, design system | ja (zelfde soort pagina, zelfde onderdelen, andere inhoud), nee of twijfel; twijfel telt als nee (vr. 31) | X1 |
| ACT-36.1 | Ontwerp vragen | AGT-08 | taak zonder ontwerp | label `geblokkeerd`; vraag aan Carlo (PRC-27); AGT-32 haalt het label weg zodra het ontwerp er is (ACT-36.2) | ACT-36.2 |
| ACT-36.2 | Design system en paginaontwerp aanleveren | ROL-01 | vraag | design system, prototype of pagina's | ACT-36.8 |
| ACT-36.4 | Frontend bouwen met mockdata | AGT-30 | taakbrief, paginabrief, ontwerp of gelijkend goedgekeurd scherm, design system | frontend met mockdata, commits; Impeccable verplicht | ACT-36.5 |
| ACT-36.5 | UI-gates draaien | AGT-08 (werkmiddel `ui-gates`) | gebouwd scherm | a11y, 3 viewports, console, budget | ACT-36.6 |
| ACT-36.6 | Design review | AGT-31 | paginabrief, ontwerp, design system, screenshots | PASS of FAIL | X2 |
| ACT-36.7 | Backendtaak vrijgeven | AGT-32 | akkoord GOV-48 | label `geblokkeerd` weg bij de backendtaak (die al In Progress staat), commentaar | PRC-31 |

De splitsing in een frontend- en een backendtaak komt uit het plan van Atlas (vr. 33, PRP-239); de backendtaak is gekoppeld "wordt geblokkeerd door" de frontendtaak.

### 7.9 Goedkeuringsmomenten

| GOV | Na akkoord | Bevoegd | Informatie | Bij goedkeuring | Bij afwijzing | Escalatie |
| --- | --- | --- | --- | --- | --- | --- |
| GOV-32 Startpoort | alleen koude start van de loop (vr. 6) | ROL-01 | Jira-stand | PRC-30 | niets start | — |
| GOV-37 Escalatie | blijft; ook bij: P0/P1 na 2 reviewrondes, review die niet komt of onleesbaar blijft, 3 keer gezakt (taak, feature, design review, GOV-48), 3 herplanningen, Jira 2 keer onbereikbaar, nacontrole tweede worktree faalt, featurebranch uitgecheckt bij het samenvoegen van een taak (ACT-33.10) | ROL-01 | samenvatting met rondes en aanbeveling | extra ronde of opnieuw vragen; de teller begint daarna opnieuw | stoppen of planwijziging | laatste trap |
| GOV-38 Planafwijking | blijft; bron: Atlas (ACT-32.5, 33.11, 34.5) of Neo's stop (ACT-31.5) | ROL-01 | verdict met plansectie | afwijking aanvaard; daarna, buiten de loop, een wijzigingsverzoek van Atlas voor het plan (conformity-check r.38) | code terug, planwijziging of stoppen | laatste trap |
| GOV-39 UI-ontwerp (major) | vervalt in GOV-48 (vr. 32) | — | — | — | — | — |
| GOV-42 Merge | feature-PR bij Klaar voor merge, na securityreview en groene CI | ROL-01 | PR met Feature Brief, uitkomsten in Jira | merge; ACT-34.9 | hersteltaak (ACT-34.4) | na 3 keer GOV-37 |
| GOV-44 Backlog-drempel | vervalt (vr. 7) | — | — | — | — | — |
| GOV-48 Frontend met mockdata goedkeuren (nieuw) | nieuw | ROL-01 | link of screenshots per viewport, design review | backendtaak vrij | terug naar ACT-36.4 | na 3 keer GOV-37 |
| GOV-31, 43, 45, 46, 47 | ongewijzigd (GOV-47: bevinding van de cloud-Sentinel) | | | | | |

## 8. Rollen- en skillmodel

Ingediend samen met de procesmodellen (ASM-217); bindend pas met het akkoord op PRC-30..36.

### 8.1 Per activiteit

| ACT | R | A | Controleur | Capability | Skills (status) |
| --- | --- | --- | --- | --- | --- |
| 30.1-30.4, 30.6 | AGT-32 | ROL-30 | — (mechanisch) | CAP-87 | jira-taakstroom (nieuw) |
| 30.7 | AGT-32 | ROL-30 | — | CAP-65 | pr-lifecycle (uitbreiden), git-workflow-and-versioning (onbekend) |
| 30.5, 31.1, 31.8 | AGT-08 | ROL-02 | — | CAP-60, CAP-74 | dev-loop-orchestration (uitbreiden) |
| 30.8 | AGT-08 | ROL-02 | GOV-07/18 in Loop 1 | CAP-77 | regie, backlog-regie (uitbreiden) |
| 30.9, 35.1, 35.2, 35.5, 35.6, 35.8, 36.8 | AGT-08 | ROL-02 | AGT-03 bij twijfel (35.3); bij 36.8 telt twijfel als nee | CAP-60 | dev-loop-orchestration (uitbreiden) |
| 31.2, 31.7, 32.1, 32.3, 32.6, 32.7, 32.9, 33.3, 33.7, 33.9, 33.13, 34.1, 34.4, 34.6, 34.8, 34.9, 34.11, 36.7 | AGT-32 | ROL-30 | — (mechanisch; tests en review ervoor) | CAP-87, CAP-88 | jira-taakstroom (nieuw), pr-lifecycle (uitbreiden), pr (koppelen), status-report (uitbreiden; 34.6, 34.8) |
| 32.8, 34.10 | AGT-32 (`git merge --no-ff`) | ROL-30 | gate-runner, featuretest | CAP-90 | pr-lifecycle (uitbreiden), git-workflow-and-versioning (onbekend) |
| 33.10 | AGT-32 (werkmiddel taak-merge) | ROL-30 | review ervoor | CAP-90 | pr-lifecycle (uitbreiden) |
| 31.3 | AGT-22 | ROL-20 | AGT-08 (DoR, allowlist) | CAP-61, CAP-69 | task-brief (uitbreiden), risk-triggers (bestaat) |
| 31.4, 36.1 | AGT-08 | ROL-02 | — | CAP-68 | question-pack (bestaat) |
| 31.5 | AGT-30/20/21 | ROL-27 | AGT-31, AGT-34 | CAP-82 | test-driven-development (bestaat), ponytail (nieuw, vr. 28), incremental-implementation (onbekend), debugging-and-error-recovery (onbekend), stack-dotnet/-nextjs (bestaat), verification-before-completion (bestaat), skill-router (koppelen) |
| 31.6, 36.5 | AGT-08 (werkmiddel) | ROL-02 | script | CAP-64, CAP-71 | dev-loop-orchestration |
| 31.10 | AGT-08 | ROL-02 | — | CAP-60 | dev-loop-orchestration |
| 32.2, 34.3 | AGT-31 | ROL-28 | n.v.t. (toetser) | CAP-83, CAP-84 | testplan-economy (bestaat), verification-before-completion (bestaat), test-driven-development (bestaat), stack-* (bestaat), browser-testing-with-devtools (onbekend), design-drift (koppelen; 34.3) |
| 32.4 | AGT-31 | ROL-28 | AGT-03 bij elke afwijking | CAP-63 | conformity-check (uitbreiden), design-drift (koppelen) |
| 32.5, 33.11, 34.5 | AGT-03 | ROL-04 | n.v.t. (niet de bouwer) | CAP-63 | conformity-check (uitbreiden), architect-clarification (bestaat) |
| 35.3 | AGT-03 | ROL-04 | — | CAP-80 | architect-implementation-plan (uitbreiden) |
| 33.1 | AGT-34 | ROL-29 | n.v.t. | CAP-85, CAP-86 | cloud-definitie (onbekend, OPEN-226) |
| 33.2 | AGT-33 (werkmiddel review-poll) | ROL-30 | script | CAP-88 | geen skill |
| 33.4 | AGT-08 | ROL-02 | — (mechanisch) | CAP-60 | verdict-normalization (uitbreiden) |
| 33.5, 33.6 | AGT-22 | ROL-20 | AGT-03 bij een ontwerpkwestie (33.11) | CAP-89 | review-triage (nieuw) |
| 33.12, 34.2 | AGT-30 | ROL-27 | AGT-31, AGT-34 | CAP-82 | git-workflow-and-versioning (onbekend) |
| 34.7 | AGT-08, deelproces PRC-33 | ROL-02 | — | CAP-60 | dev-loop-orchestration |
| 35.4, 35.7 | AGT-32 (werkmiddel worktree-lifecycle) | ROL-30 | ACT-35.8 | CAP-78 | git-workflow-and-versioning (onbekend) |
| 36.2, GOV-48 | ROL-01 | ROL-01 | — | CAP-75 | n.v.t. (mens) |
| 36.4 | AGT-30 | ROL-27 | AGT-31, UI-gates, GOV-48 | CAP-82, CAP-70 | impeccable (koppelen; verplicht), frontend-ui-engineering (onbekend), stack-nextjs (uitbreiden), test-driven-development (bestaat) |
| 36.6 | AGT-31 | ROL-25 | n.v.t. (toetser) | CAP-71 | impeccable (koppelen: critique, audit), browser-testing-with-devtools (onbekend), accessibility-review (onbekend) |

Onafhankelijkheid: Neo bouwt; Trace, Sentinel cloud en Atlas toetsen. Trace stelt alleen "conform" vast; een pakket of project dat hij zelf toevoegde, gaat naar Atlas (FND-267). De backlog-manager en de hoofdsessie oordelen niet inhoudelijk (ACT-36.8 is een vergelijking; twijfel gaat naar Carlo). Met ja op vr. 27 is er geen onafhankelijke eenvoudscontrole per taak meer (FND-270).

### 8.2 Agents

| Agent | Na akkoord | Reden |
| --- | --- | --- |
| AGT-08 Hoofdsessie | verandert | Orkestreert PRC-30..36, normaliseert uitkomsten, controleert geheugen en (bij parallel werk) beide mappen, beoordeelt of een scherm op een goedgekeurd scherm lijkt, beantwoordt vragen over alle worktrees, blijft in de hoofdworktree; levert Atlas de inhoud van Jira-items. ROL-22 en ROL-23 gaan naar AGT-32. |
| AGT-32 backlog-manager (nieuw, ROL-30) | nieuw (vr. 8) | Licht model; tools: Jira-koppeling (of terugvalscript, vr. 9), Bash voor `git` en `gh`, werkmiddelen taak-merge en worktree-lifecycle; geen code, geen merge naar main, geen oordeel; schrijft Jira-commentaar namens Neo en Trace onder Carlo's account, met de agentnaam vooraan (ASM-220). |
| AGT-33 poll-subagent (nieuw, ROL-30) | nieuw (vr. 17) | Haiku; start `review-poll` en geeft de uitkomst terug. |
| AGT-34 Sentinel cloud (nieuw, ROL-29) | nieuw (to-be) | Cloud-agent op GitHub; leest code en schrijft PR-commentaar; pusht niet, merget niet en keurt niet goed (vr. 20); definitie en rechten niet in deze repo (OPEN-226). |
| AGT-29 Sentinel lokaal | buiten de loop | Lokaal testen (wens 1); sentinel.md r.24 plaatst niets op GitHub. PRP-223 en PRP-224 vervallen voor de loop. |
| AGT-22 task-planner | verandert | Leest de Jira-taak via AGT-32; beoordeelt P2/P3 en beschrijft hersteltaken (review-triage); ontwerpkwesties naar Atlas. |
| AGT-23 simplicity-guard | verandert | Alleen plan-modus in Loop 1 (G-01), bij ja op vr. 26 en 27. |
| AGT-30, AGT-20, AGT-21 Neo | verandert | Taakbranch in de hoofdworktree, pushen niet, ponytail (vr. 28), frontend met Impeccable (vr. 30), conflicten oplossen; `disallowedTools: mcp__*` (FND-262). |
| AGT-31 Trace | verandert | Tests na de bouw; design-drift (over plugins heen, FND-271) en "conform" vaststellen; featuretest; design review met Impeccable; `disallowedTools: mcp__*`. |
| AGT-03 Atlas | verandert | Beoordeelt elke afwijking per taak (ACT-32.5), ontwerpafwijkingen uit de review en ontwerpkwesties uit de beoordeling van P2/P3 (ACT-33.11) en de feature (ACT-34.5); onafhankelijkheid bij twijfel (ACT-35.3, `architect-implementation-plan`); bij een afwijking: aanvaardbaar (geen of klein, binnen het plan), code terug, of GOV-38; na een aanvaarding bij GOV-38 een wijzigingsverzoek voor het plan, buiten de loop (PRP-234); verdict bij de lokale rapporten, samenvatting in Jira via AGT-32; ADR-007 en ADR-008 (PRP-237, PRP-243); splitst UI-werkpakketten (PRP-239). Geen Jira-tool. |
| AGT-24 pr-manager, AGT-25 status-reporter | vervallen | In AGT-32 en Jira. |
| AGT-26 ui-designer | blijft "later", niet nodig | Neo bouwt de frontend (vr. 30). |
| AGT-27 design-reviewer | blijft "later" | Trace doet de design review. |
| AGT-28, AGT-02, AGT-09, AGT-10 | ongewijzigd | — |

Rollen: ROL-30 "Backlog- en integratiebeheer" (nieuw), bezet door AGT-32 en AGT-33. ROL-22 en ROL-23 (deels: Feature Brief): AGT-32. ROL-29: AGT-34. ROL-02, 04, 20, 21, 27, 28: volgens deze tabel.

### 8.3 Skills van de dev-loop en Sentinel

| Skill | Na akkoord | Reden |
| --- | --- | --- |
| dev-loop-orchestration | uitbreiden (herschrijven) | PRC-30..36; geen sessie in de worktree (A5), geen `state.json`, geen taakbestanden (A13); nacontrole bij parallel werk; ACT-36.8. |
| task-brief | uitbreiden | Invoer uit Jira; subtaken als checklist; stap 9 (A13) vervalt; tegenstrijdigheid Impeccable herstellen (FND-254). |
| pr-lifecycle | uitbreiden | Gebruiker AGT-32; taak-PR's naar de featurebranch, feature-PR naar main, `@ck-sentinel`, merge-regels van §4.2, gate-uitslag als PR-commentaar, main mergen vóór de feature-PR; geen rebase of force. |
| verdict-normalization | uitbreiden | Cloudcommentaar (identiteit, tijd, head-sha); regels van wens 9; ontwerpafwijkingen naar Atlas; simplicity-guard-rijen vervallen. |
| conformity-check | uitbreiden | Trace-modus: alleen "conform" vaststellen met eigen design-drift (testmappen uitgesloten, eigen pakketten naar Atlas); Atlas-modus: aanvaardbaar, code terug of GOV-38, daarna wijzigingsverzoek (r.29, r.38); feature-modus met design-drift van Trace. |
| testplan-economy, verification-before-completion | blijft | testplan-economy bij de tests na de bouw. |
| risk-triggers | blijft | Bepaalt ook het securityverzoek op de taak-PR (vr. 15). |
| simplicity-review | verandert | Alleen plan-modus (vr. 26, 27). |
| status-report | uitbreiden | Feature Brief blijft; `STATUS.md` vervalt (vr. 25); bericht bij Klaar voor merge; gebruiker AGT-32. |
| question-pack, decision-log | blijft | Besluitenlogboek per branch: OPEN-228. |
| stack-dotnet; stack-nextjs | blijft; stack-nextjs uitbreiden | Frontend eerst met mockdata. |
| sentinel-review, code-review-and-quality, secrets-detectie, dependency-audit, rls-isolation-reviewer | buiten de loop | Lokaal testen (wens 1). |
| security-and-hardening | blijft bij Neo | — |
| design-drift | koppelen aan AGT-31 | Invoer voor de toets aan het plan (taak en feature); skill van de sentinel-plugin (FND-271). |
| jira-taakstroom (werknaam) | nieuw | Zoekregels van wens 5, statussen, labels, branchveld, commentaarformaat, hersteltaken en teller, opvolgers vrijgeven, Jira onbereikbaar. |
| review-triage (werknaam) | nieuw | P2/P3 beoordelen (echt, onterecht, bewust), ontwerpkwestie naar Atlas, hersteltaak beschrijven; gebaseerd op §4c van ponytail-task-to-pr. |
| backlog-regie, regie | uitbreiden (CHG-081) | Signaal ACT-30.8 start PRC-02. |

### 8.4 Externe skills

Koppelingen die Carlo niet apart beslist: ASM-231.

| Skill | Bron | Na akkoord | Reden |
| --- | --- | --- | --- |
| impeccable | Impeccable | koppelen aan Neo en Trace | Harde eis van Carlo voor frontend. |
| ponytail | ponytail | nieuw: installeren, niveau "full", koppelen aan Neo (vr. 28) | Kleinste volledige wijziging; snijdt niet in validatie, security, a11y. Werking onbekend tot getest. |
| ponytail-task-to-pr, ponytail-review, -audit, -debt, -gain | ponytail | niet in de loop; niet registreren als loopskill (vr. 29) | task-to-pr start alleen op naam (`disable-model-invocation: true`) en doet zelf worktree, PR en tot 10 rondes zonder Jira of Sentinel; de rest zijn extra reviews of repo-audits. §4c gaat als idee in review-triage. |
| test-driven-development | Addy | bestaat (Neo, Trace) | Al voorgeladen bij Neo. |
| incremental-implementation | Addy | onbekend, blijft bij Neo | Dunne stappen binnen een taak; vult ponytail aan. |
| code-simplification | Addy | onbekend; niet in de taakbrief naast ponytail | Overlapt met ponytail (neo.md r.41 noemt hem). |
| debugging-and-error-recovery | Addy | onbekend, blijft | In neo.md. |
| git-workflow-and-versioning | Addy | onbekend; AGT-32, AGT-30 | Branches, merge, worktrees. |
| security-and-hardening | Addy | blijft bij Neo | — |
| frontend-ui-engineering, browser-testing-with-devtools | Addy | onbekend; Neo, Trace | UI. |
| planning-and-task-breakdown | Addy | onbekend (AGT-22) | Ongewijzigd. |
| code-review-and-quality | Addy | buiten de loop | Review is cloud. |
| spec-driven-development, constraint-driven-development | Addy | niet in Loop 2 | Loop 1. |
| shipping-and-launch, ci-cd-and-automation | Addy | ongewijzigd (later) | — |
| pr | Matt Pocock | koppelen (AGT-32) | PR-tekst. |
| tdd, diagnosing-bugs, code-review | Matt Pocock | niet koppelen | Overlap met Addy en de cloud-review. |
| implement, implement-spec | Matt Pocock | niet koppelen | Alleen op naam; overlap met Neo en de taakbrief. |
| to-tickets, triage, wayfinder | Matt Pocock | niet in Loop 2 | Alleen op naam; to-tickets kan Loop 1 helpen (Jira-koppelingen), buiten deze wijziging. |
| retro | Matt Pocock | buiten de loop, op verzoek | Terugblik na een feature. |
| prototype | Matt Pocock | niet koppelen | Carlo levert het prototype. |
| grilling, domain-modeling | Matt Pocock | ongewijzigd (PRC-27) | — |
| accessibility-review | design-plugin | onbekend (Trace) | Design review. |

### 8.5 Werkmiddelen

| Werkmiddel | Na akkoord | Reden |
| --- | --- | --- |
| gate-runner, pause-and-stop, notify, decision-inbox, ui-gates | blijft | gate-runner is voor taak-PR's de vervanging van CI als die daar niet draait (ASM-222). |
| memory-check | blijft | Vóór elke bouw- en teststap (ACT-31.1, ACT-32.1) en vóór een tweede feature (PRC-35) (ASM-228); tot het gebouwd is met de hand (09 V4). |
| deploy-pipeline | ongewijzigd (buiten de pilot) | — |
| worktree-lifecycle | uitbreiden | `.worktrees/<epic>` op de eerste taakbranch, eigen `.env`, poorten, testdatabase; alleen PRC-35. |
| taak-merge (nieuw) | nieuw (PRP-244) | Alleen ACT-33.10: mergen zonder checkout (`git merge-tree --write-tree`, `commit-tree`, `update-ref`, gewone push), alleen als de featurebranch nergens is uitgecheckt; stopt bij een conflict. Op een uitgecheckte branch zou `update-ref` index en werkmap laten staan (stille terugdraai). |
| review-poll (nieuw) | nieuw (PRP-230) | Elke 30 s via `gh`; alleen de vastgelegde Sentinel-identiteit, na het verzoek, met head-sha; time-out 2 en 15 min. |
| state-and-event-log | vervalt (vr. 25) | Jira is het geheugen. |
| admission-queue, rework-task, runway-metrics | vervallen | PRC-30, hersteltaken in Jira, signaal ACT-30.8. |
| rebase-push | vervalt voor de loop | Gewone push via pr-lifecycle; main komt via ACT-34.10. |
| padhook, integrity-check, regels-opruimen (niet in het register) | niet activeren (vr. 13) | Gebouwd op een aparte worktree. |

### 8.6 Nieuwe capabilities

CAP-87 Jira-taakstroom beheren · CAP-88 Cloudreview aanvragen en uitlezen · CAP-89 Reviewbevindingen beoordelen · CAP-90 Taken in de feature integreren.

## 9. Geraakte rijen

Na akkoord: eerst `register.yaml`, dan overzichten en `ORGANISATIE.md` opnieuw afgeleid, één regel in `wijzigingen.md`, versie 0.8. Elke gewijzigde rij krijgt `wijziging: CHG-208`.

| Plek in register.yaml | Nu | Voorstel |
| --- | --- | --- |
| meta (versie, status, bron_procesmodellen) | 0.7; m01..m09 | 0.8; m01, m05, m07, m09 plus PRC-30..36 (Mermaid in procesbeschrijvingen); m02, m03, m04, m08, m10 vervangen |
| D20 | "één draft-PR per feature, die alleen ROL-01 merget" | "taak-PR's naar de featurebranch en één feature-PR die alleen ROL-01 merget"; gedekt_door PRC-21, 30..34, 36 |
| D21 | vier touchpoints | GOV-48 erbij; GOV-44 eruit |
| D22 | onafhankelijke controle | erbij: "geen aparte eenvoudscontrole per taak (FND-270)" bij ja op vr. 27 |
| D23 | runway; besluit 4b | "signaal laatste epic start Loop 1 (ACT-30.8)"; gedekt_door PRC-30 |
| D24 | hervatten uit state.json | "hervatten uit Jira"; PRC-30, PRC-25 |
| D25 | plan-, testplan- en codeeenvoud | "plan-eenvoudscheck (G-01), ponytail bij de bouw, testplan-economy" |
| automatisering.menselijk | GOV-31, 32, 37-39, 42-47 | GOV-31, 32, 37, 38, 42, 43, 45, 46, 47, 48 |
| rollen ROL-02, 04, 20, 21, 22, 23, 27, 28, 29 | zie register | volgens §8.2 |
| rollen ROL-30 | — | nieuw |
| agents AGT-03, 08, 20, 21, 22, 23, 29, 30, 31 | zie register | volgens §8.2; AGT-29 "lokaal, buiten de loop" |
| agents AGT-24, AGT-25 | pakket 1 | `status: vervallen (CHG-208)` |
| agents AGT-32, AGT-33, AGT-34 | — | nieuw |
| systemen "Git en worktrees" | één worktree en branch per feature | "hoofdworktree; featurebranch per epic, taakbranch per taak, merge-commits; `.worktrees/<epic>` alleen bij parallel werk" |
| systemen "GitHub en CI" | draft-PR, CI | "cloud-Sentinel via `@ck-sentinel`; taak-PR's naar de featurebranch, feature-PR naar main; CI op de feature-PR (G-11), op taak-PR's de lokale gate-runner tenzij vr. 16 ja; agent-account zonder merge-rechten (ASM-219)" |
| systemen ".devloop/" | rapporten, state.json, event-log | "lokale taakbrief, rapporten en verdicts van Atlas, buiten git; geen state.json" |
| systemen "Decision Inbox en STATUS.md" | beide | "Decision Inbox; STATUS.md vervalt" |
| systemen "docs/backlog/" | taakbestanden | vervalt (CHG-081); nieuwe rij "Jira": statussen, labels, branch, basis-sha, commentaar per stap, hersteltaken |
| werkmiddelen | 13 | volgens §8.5 |
| processen PRC-21, 25, 26 | basis bevestigd | wijzigen volgens §7.1 (PRC-26 vervalt bij ja op vr. 7) |
| processen PRC-22, 23, 24, 28 | basis bevestigd | `status: vervangen door PRC-31..33 / 34 / 32..34 / 36 (CHG-208)` |
| processen PRC-30..36 | — | nieuw; eigenaar ROL-01, beheer ROL-02; `processen/PRC-3x-<slug>.md`, versie 0.1 |
| capabilities | CAP-60..86 | CAP-87..90 nieuw |
| skills | zie register | volgens §8.3, §8.4; nieuw: jira-taakstroom, review-triage, ponytail; gebruikers bijgewerkt (incremental-implementation, pr, impeccable, design-drift); ponytail-review en ponytail-task-to-pr niet als loopskill |
| activiteiten ACT-21.4, 21.5, 21.7, 25.1-25.6 | zie register | wijzigen of `vervangen_door` volgens §7.1 |
| activiteiten ACT-22.x, 23.x, 24.x, 26.x, 28.x | zie register | `status: vervallen (CHG-208)` met `vervangen_door` |
| activiteiten ACT-30.1 .. ACT-36.8 | — | nieuw, §7.2-7.8 |
| raci | rijen van vervallen ACT | vervallen; nieuwe rijen §8.1 |
| goedkeuringen GOV-32, 37, 38, 42 | zie register | §7.9 |
| goedkeuringen GOV-39, GOV-44 | zie register | `status: vervallen (CHG-208)` |
| goedkeuringen GOV-48 | — | nieuw |
| aannames, open_vragen | tot ASM-210, OPEN-225 | ASM-211..231, OPEN-226..229 |
| korte_namen | — | §10 |

Buiten dit register (andere eigenaren, apart akkoord):
- **Model 1.0 (`organisatie/`):** ASM-126 (statussen, labels), ASM-100 (de loop zet statussen), splitsen van UI-werkpakketten (PRP-239, PRP-240). Eigen CHG.
- **ADR's en gates:** ADR-005 → ADR-007 (G-10 vervalt, G-11 aangepast), ADR-002 en ADR-003 → ADR-008 (Atlas; PRP-237, PRP-243); `04-gates` G-10, G-11.
- **09-pilot-en-bediening.md, BOUWPLAN.md, m10:** V22, A5, A13, B8b, padhook-stappen; bijwerken na akkoord.
- **Agents en skills:** doorvoeren na akkoord; beschermde agents (Atlas, Sentinel, Neo) met apart akkoord.

## 10. Nieuwe ID's en korte namen

Gereserveerd, niet hergebruiken (ook bij afwijzing): CHG-208; PRC-30..36; ACT-30.1..30.9, 31.1..31.8, 31.10, 32.1..32.9, 33.1..33.7, 33.9..33.13, 34.1..34.11, 35.1..35.8, 36.1, 36.2, 36.4..36.8; GOV-48; ROL-30; AGT-32..34; CAP-87..90; FND-242..274; PRP-227..247; ASM-211..231; OPEN-226..229. Niet gebruikt en niet uit te geven: ACT-31.9, 33.8, 36.3. Daarna vrij: CHG-209, PRC-37, GOV-49, ROL-31, AGT-35, CAP-91, FND-275, PRP-248, ASM-232, OPEN-230.

| ID | Korte naam |
| --- | --- |
| CHG-208 | voorstel Jira, taakbranches, cloud-Sentinel |
| PRC-30 | taken oppakken in Jira |
| PRC-31 | bouw per taak |
| PRC-32 | test en toets aan het plan |
| PRC-33 | review afhandelen |
| PRC-34 | feature-integratie tot Klaar voor merge |
| PRC-35 | parallelle features |
| PRC-36 | UI-route frontend eerst |
| GOV-48 | frontend met mockdata goedkeuren |
| ROL-30 | backlog- en integratiebeheer |
| AGT-32 | backlog-manager |
| AGT-33 | poll-subagent |
| AGT-34 | Sentinel cloud |

Korte namen van ACT, CAP, FND, PRP, ASM en OPEN: kolom Naam of naamveld in hun eigen tabel.

## 11. Bevindingen, aannames, open vragen en voorstellen

### Bevindingen (FND)

| FND | Naam | Bevinding | Bewijs | Ernst |
| --- | --- | --- | --- | --- |
| FND-242 | cloud keert ADR-005 om | Wens 1 keert ADR-005 om; G-10 vervalt; de toets aan het plan verliest het design-drift-rapport (besluit 16). | ADR-005; 04 r.19-20; ACT-22.11 | hoog |
| FND-243 | worktree botst met padhook | Wens 2 botst met V22 en A5; padhook en `integrity-check` passen niet. | 09 §3.1, V22 | hoog |
| FND-244 | statussen niet in CHG-081 | Tests, In Review, Staging staan niet in ASM-126. | voorstel-model-chg081.md | hoog |
| FND-245 | feature ongedefinieerd | "Feature" tegenover epic, taak, subtaak niet bepaald. | wens 5; CHG-081 deel B | hoog |
| FND-246 | afhankelijke taken en merge | Een afhankelijke taak bouwt altijd op ongereviewde code van zijn voorganger; bij optie C komt alles pas aan het eind samen. | wens 6, 10; §4.2 | hoog |
| FND-247 | één map, één branch | Neo, Trace en herstel kunnen niet tegelijk andere branches uitchecken; Carlo's eigen wijzigingen blokkeren. | wens 2, 6, 7 | middel |
| FND-248 | toewijzing zegt niets | Alles staat op Carlo. | wens 5 | middel |
| FND-249 | Atlas maakt geen items | Atlas maakt geen backlog-items; items pas na GOV-18. | atlas.md r.43; CHG-081 | middel |
| FND-250 | P2 is inhoudelijk | De hoofdsessie mag P2 niet beoordelen. | besluit 21 | middel |
| FND-251 | grenzen ontbreken | Geen grens voor P0/P1 na 2 rondes, falende tests en toets, securityreview van de feature, poll. | wens 7-10 | middel |
| FND-252 | cloud niet in repo | Definitie, formaat en rechten van de cloud-Sentinel niet in de repo. | Grep `ck-sentinel` in `agents/` | middel |
| FND-253 | pollen kost tokens | Een denkende subagent per 30 s kost per poll een aanroep. | wens 9 | laag |
| FND-254 | impeccable tegenstrijdig | task-brief stap 7 sluit `impeccable` uit, r.38 en stack-nextjs r.43 eisen hem. | task-brief r.29, r.38 (lokale wijziging) | middel |
| FND-255 | taakbestanden vervallen | A13 en "Taakbestanden verplaatsen" vervallen met Jira. | task-brief stap 9 | laag |
| FND-256 | m10 los van register | m10 staat niet in het register. | m10 | laag |
| FND-257 | besluitenlogboek per branch | `docs/besluiten.md` verschilt per branch; de hoofdsessie commit niet. | ADR-006 | laag |
| FND-258 | splitsen UI-taak | Frontend eerst vraagt twee taken; de planner splitst niet. | task-brief stap 1 | middel |
| FND-259 | Trace in Carlo's map | Trace checkt uit en commit in de map waar Carlo werkt. | wens 2, 7 | laag |
| FND-260 | Jira onder Carlo's naam | Commentaar via de koppeling verschijnt als Carlo. | OPEN-55 (1.0) | laag (ASM-220) |
| FND-261 | Jira in subagent | Een subagent erft volgens de documentatie de MCP-tools van het hoofdgesprek (met een tools-lijst: `mcp__<server>__*`); een plugin-agent negeert alleen hooks, mcpServers en permissionMode; toestemming via `permissions.allow` geldt sessiebreed; `claude -p` kan geen OAuth. Niet getest. Terugval: werkmiddel via de Jira REST-API (v3 vraagt ADF voor commentaar, v2 platte tekst) of `acli`; sleutel in de keyring of een omgevingsvariabele, buiten de repo; een agent met Bash kan die sleutel lezen en tonen, dus het werkmiddel leest de sleutel zelf en de agent krijgt alleen vaste subcommando's. | Atlas 2026-12-14; B4 r.106 | middel (OPEN-227) |
| FND-262 | Neo en Trace erven Jira | neo.md en trace.md hebben geen tools-veld en erven de Jira-tools; "alleen de backlog-manager" vraagt `disallowedTools: mcp__*`. | Atlas 2026-12-14 | middel |
| FND-263 | CI op taak-PR's | CI die alleen op PR's naar main draait, slaat taak-PR's over; GOEDGEKEURD van Sentinel vraagt CI. | Atlas; sentinel-review r.128 | middel (ASM-222, vr. 16) |
| FND-264 | eigen PR goedkeuren | GitHub staat de auteur niet toe zijn eigen PR goed te keuren; opent de loop de PR onder Carlo's account, dan kan hij bij verplichte review alleen als admin mergen. | Atlas; V8 | middel (ASM-219) |
| FND-265 | twee CLAUDE.md-versies | Bij lezen in `.worktrees/` laadt een geneste `CLAUDE.md`: twee versies in één sessie (aanname Atlas). | Atlas | laag |
| FND-266 | Jira-koppeling verouderd | De Atlassian-koppeling gebruikt een v1-endpoint dat op 2027-03-01 vervalt. | Atlas; meldingen van de koppeling | middel |
| FND-267 | Trace en testpakketten | design-drift toetst ook testpakketten (r.45): een pakket of testproject dat Trace zelf toevoegt, zou hij zelf beoordelen; testklassen kunnen als "extra publieke klasse" (r.42) ten onrechte gemeld worden. | Atlas; design-drift r.42, r.45 | laag (ACT-32.4) |
| FND-268 | plek Atlas-verdict | conformity-check r.34 gaat uit van `docs/architecture/verdicts/`; dat botst met "niets van de loop in git" (ASM-230). Voorstel: bij de lokale rapporten, samenvatting in Jira. | Atlas | laag |
| FND-269 | conformity-check stopt | conformity-check is voor Atlas geschreven en stopt zonder design-drift-rapport. | Atlas; conformity-check r.3, 11, 16 | middel (PRP-234) |
| FND-270 | eenvoudscontrole weg | Zonder simplicity-guard per taak geen onafhankelijke eenvoudscontrole (D22, D25). | register D22, D25 | middel |
| FND-271 | skill over plugins heen | design-drift (sentinel-plugin) wordt geladen door Trace (trace-plugin). | Atlas | laag |
| FND-272 | tests vinden .worktrees | Testrunners en globs kunnen `.worktrees/` meenemen. | Atlas | laag |
| FND-273 | merge op uitgecheckte branch | `update-ref` op een uitgecheckte branch laat index en werkmap staan (stille terugdraai); daarom `git merge --no-ff` in ACT-32.8 en ACT-34.10, en `taak-merge` alleen als de featurebranch nergens is uitgecheckt. | Atlas | middel |
| FND-274 | Staging dubbel | "Staging" is in m09 en GOV-43 de uitrolomgeving. | register GOV-43 | middel |

### Aannames (ASM)

| ASM | Naam | Tekst | Status |
| --- | --- | --- | --- |
| ASM-211 | cloud werkt zoals Carlo zegt | De cloud-Sentinel reageert op `@ck-sentinel code review` en `security review`, zet eerst "eyes" en is na enkele minuten klaar. | bron Carlo, niet geverifieerd |
| ASM-212 | committen is pushen | Neo en Trace hebben al gecommit; de stap is pushen en de PR. | te bevestigen (vr. 11) |
| ASM-213 | volgorde uit Jira | Taken in Jira-volgorde; een afhankelijke taak na zijn voorganger. | aanname |
| ASM-214 | P3 als P2 | P3 volgt dezelfde beoordeling als P2. | te bevestigen (vr. 21) |
| ASM-215 | In Progress is bouwen | In Progress op Carlo met `devloop` zonder `geblokkeerd`: Neo bouwt of herstelt. | aanname |
| ASM-216 | nieuwe PRC-reeks | Nieuwe processen PRC-30..36; vervangen processen houden hun ID met status "vervangen". | modelkeuze |
| ASM-217 | rollenmodel samen | Rollen- en skillmodel samen met de procesmodellen ingediend. | modelkeuze |
| ASM-218 | PR merged na push | GitHub zet een taak-PR op "merged" zodra zijn commits in de featurebranch gepusht zijn. | aanname Atlas |
| ASM-219 | agent-account | `gh` in de loop gebruikt het agent-account zonder merge-rechten (V8), zodat Carlo de feature-PR kan goedkeuren. | volgens Carlo (2026-12-10), niet geverifieerd |
| ASM-220 | commentaar met agentnaam | Jira-commentaar loopt onder Carlo's account en begint met de agentnaam; een eigen Jira-account kan later. | te bevestigen (vr. 8) |
| ASM-221 | Jira onbereikbaar | Wachten en melden; na 2 mislukte pogingen GOV-37 (zoals CHG-081 deel F). | aanname |
| ASM-222 | CI-regel | Taak-PR's: draait de CI van het project niet op PR's naar een featurebranch, dan geldt de lokale gate-runner als CI; AGT-32 zet sha en uitslag als PR-commentaar vóór het reviewverzoek, zodat Sentinel "CI ontbreekt, lokale gates groen op <sha>" kan melden. Feature-PR: CI van het project groen vóór Klaar voor merge (G-11); rood → hersteltaak. | aanname Atlas; vr. 16 |
| ASM-223 | hersteltaak | Een hersteltaak is een nieuwe Jira-taak "Herstel n" onder het epic, gekoppeld "herstel van". Vóór de merge: op de branch en PR van de oorspronkelijke taak; de hersteltaak doorloopt In Progress → Tests → In Review en gaat op Done als de review slaagt; de oorspronkelijke taak blijft In Review met label `geblokkeerd` tot dan. Na de merge of op featureniveau: eigen branch van de featurebranch en eigen PR. Teller = aantal gekoppelde hersteltaken per PR. `review-geslaagd` komt op de oorspronkelijke taak; hersteltaken tellen niet mee bij "alle taken review-geslaagd" (PRC-33 X7, PRC-34). | aanname (volgt wens 9) |
| ASM-224 | labels | `devloop` (werk van de loop), `geblokkeerd` (wacht op Carlo, een ontwerp, een herstel, of backend op frontend; met commentaar; AGT-32 haalt het weg zodra de reden vervalt: ACT-31.4, ACT-33.9, ACT-36.1, ACT-36.7), `wacht-op-voorganger` (gezet in ACT-32.9, weg in ACT-33.13), `review-geslaagd`. | aanname |
| ASM-225 | geblokkeerd door | "Wordt geblokkeerd door" in Jira: de taak takt af van de branch van zijn voorganger, wordt wel gebouwd en getest, en pas gereviewd als de voorganger in de featurebranch zit. | aanname (regel 2, §4.2) |
| ASM-226 | onafhankelijkheid | Mechanisch via Jira-koppelingen en verwachte bestanden; Atlas bij twijfel. | aanname |
| ASM-227 | subtaken als checklist | Subtaken uit het plan zijn alleen een checklist voor de taakbrief; hun status verandert niet. | aanname |
| ASM-228 | geheugencheck | memory-check vóór elke bouw- en teststap (ACT-31.1, ACT-32.1) en vóór een tweede feature. | aanname (G-03) |
| ASM-229 | basis in het epic | De basis-sha bij het oppakken komt in het epic; plan en regels worden uit die basis gelezen. | aanname (Atlas) |
| ASM-230 | Carlo's wijzigingen stoppen de loop | Niet-gecommitte wijzigingen die niet van de loop zijn (`git status --porcelain`; genegeerde bestanden tellen niet), laten de loop stoppen met een melding. | aanname |
| ASM-231 | koppelingen externe skills | De koppelingen in §8.4 zonder eigen vraag (pr bij AGT-32; incremental-implementation, git-workflow-and-versioning en de UI-skills van Addy bij Neo en Trace; niet koppelen van overlappende skills) volgen het advies. | aanname |

### Open vragen (OPEN)

| OPEN | Naam | Vraag | Status |
| --- | --- | --- | --- |
| OPEN-226 | definitie cloud-Sentinel | Waar staat de definitie, welk formaat geeft hij, en waar worden zijn rechten ingesteld (Actions-workflow met `permissions:` en "Allow GitHub Actions to create and approve pull requests" uit, of een GitHub App met vaste rechten)? | feitvraag aan Carlo (F1); vr. 19, 20 |
| OPEN-227 | Jira in subagent | Kan AGT-32 de Jira-koppeling gebruiken? | deels beantwoord (FND-261), proef nodig: servernaam in de klantsessie, ToolSearch bij vaste tools-lijst, Haiku, toestemmingsvragen bij een achtergrond-subagent, schrijven (vr. 9) |
| OPEN-228 | besluitenlogboek | Waar komt het besluitenlogboek als het per branch verschilt? | later |
| OPEN-229 | subagents in tweede worktree | Werken subagents betrouwbaar in `.worktrees/`? | deels beantwoord: start in de cwd van het hoofdgesprek, `cd` blijft niet bewaard, `cd <wt> && ...` en absolute paden werken (B3a), `isolation: worktree` niet bruikbaar; niets dwingt de juiste map af; proef nodig (vr. 36); terugval: tweede feature in een eigen sessie in de worktree |

### Voorstellen (PRP)

| PRP | Naam | FND |
| --- | --- | --- |
| PRP-227 | agent backlog-manager (AGT-32, ROL-30) | FND-250, 253, 261, 262 |
| PRP-228 | skill jira-taakstroom | FND-244, 245, 248 |
| PRP-229 | skill review-triage | FND-250 |
| PRP-230 | werkmiddel review-poll en AGT-33 | FND-251, 253 |
| PRP-231 | dev-loop-orchestration herschrijven | FND-243, 247, 255 |
| PRP-232 | pr-lifecycle uitbreiden | FND-246, 263 |
| PRP-233 | verdict-normalization uitbreiden | FND-252 |
| PRP-234 | conformity-check: Trace-modus en route bij afwijking | FND-242, 267, 268, 269 |
| PRP-235 | task-brief uitbreiden en herstellen | FND-254, 255 |
| PRP-236 | worktree-lifecycle uitbreiden | FND-243, 272 |
| PRP-237 | ADR-007 cloudreview (vervangt ADR-005; G-10 vervalt, G-11 aangepast) | FND-242 |
| PRP-238 | ponytail bij Neo; simplicity-guard alleen plan-modus | FND-270 |
| PRP-239 | Atlas splitst UI-werkpakketten (model 1.0) | FND-258 |
| PRP-240 | Jira-statussen en labels in model 1.0 | FND-244, 248, 274 |
| PRP-241 | toestemmingsregels push, PR en commentaar | FND-247 |
| PRP-242 | padhook en integrity-check niet activeren | FND-243 |
| PRP-243 | ADR-008 branch- en PR-model (vervangt ADR-002, ADR-003) | FND-246 |
| PRP-244 | werkmiddel taak-merge | FND-246, 273 |
| PRP-245 | `disallowedTools: mcp__*` bij Neo en Trace | FND-262 |
| PRP-246 | proef Jira-koppeling in een subagent, terugvalscript | FND-261, 266 |
| PRP-247 | proef parallel werk in `.worktrees/` met nacontrole | FND-265, 272 |

## 12. Verzoek aan de agents

- **Atlas:** ADR-007 en ADR-008 als concept (PRP-237, PRP-243).
- **Feitencontrole** (`bpmn-conventies`): Neo, Trace en task-planner op §8.1 en §8.2.

## 13. Vragen aan Carlo

Elke vraag: één keuze; "ja" neemt het advies aan. Alle vragen samen vormen het akkoord op dit voorstel. [afwijking] = het advies wijkt af van je wens; [aanvulling] = je wens zegt er niets over.

1. Is een "feature" in de loop één epic in Jira (de groep taken van één opleverblok uit het plan van Atlas), met de taken daaronder als de stukken die Neo één voor één bouwt? Het gaat om: wat de loop in één keer oppakt en als één pull request bij jou brengt. Advies: ja. Bij nee: een feature is één Jira-taak en zijn subtaken zijn de bouwstukken; kleinere pull requests, maar onder de bouwstukken is in Jira geen niveau meer over.
2. Voeg je in Jira de statussen Tests, In Review en Klaar voor merge toe? Het gaat om: de loop kan alleen bestaande statussen gebruiken. Tests = gebouwd, wacht op testen; In Review = getest, wacht op de reviews; Klaar voor merge = alles klaar, wacht op jouw goedkeuring. Advies: ja. Bij nee: de fasen staan alleen in labels en zijn in Jira minder goed te zien.
3. Heet de laatste status "Klaar voor merge" in plaats van jouw "Staging"? [afwijking: naam] Het gaat om: "staging" is in ons model al de testserver voor een release. Advies: ja. Bij nee: de status heet Staging, met de notitie dat het geen uitrol is.
4. Zet de loop bij "Klaar voor merge" alle taken van de feature op die status, en na jouw merge de taken en het epic op Done? Het gaat om: waar je in Jira ziet dat er iets op je wacht, en wie het backlog na de merge bijwerkt. Advies: ja. Bij nee: alleen het epic krijgt die status, en jij zet na de merge alles zelf op Done.
5. Pakt de loop alleen taken met het label "devloop", zodat hij nooit een taak pakt waar jij zelf aan werkt? [aanvulling] Het gaat om: alles staat op jouw naam, dus aan de toewijzing is niet te zien wie eraan werkt. Advies: ja. Bij nee: de loop pakt elke In Progress-taak op jouw naam, ook je eigen werk.
6. Is het starten van de loop door jou genoeg als "go", zonder aparte go per feature? Het gaat om: nu begint elke feature pas na jouw expliciete go; met ja pakt de loop na jouw akkoord op het backlog zelf de volgende feature. Advies: ja. Bij nee: de loop vraagt per feature om een go.
7. Start de loop bij het oppakken van de laatste feature de voorbereiding van het volgende opleverblok door Socrates en Atlas, met jouw keuze en akkoord zoals nu, en vervalt daarmee de geplande voorraadmeting? [afwijking] Het gaat om: Atlas zet zelf niets in Jira, zodat er niets in To Do komt dat jij niet hebt goedgekeurd; de voorraadmeting (nog niet gebouwd) wordt dan overbodig. Advies: ja. Bij nee: Atlas zet het volgende blok direct in Jira, zonder jouw akkoord op de lijst.
8. Komt er een nieuwe, lichte agent "backlog-manager" die al het Jira-werk doet (ook het commentaar namens Neo en Trace, onder jouw account met de agentnaam vooraan), branches en pull requests beheert en taken samenvoegt, maar nooit code wijzigt (een conflict gaat naar Neo)? Het gaat om: lange Jira- en GitHub-antwoorden blijven buiten de hoofdsessie (minder tokens), een licht model is goedkoper, en er is één plek die in Jira schrijft; Neo en Trace krijgen dan expliciet geen Jira-toegang. Advies: ja. Bij nee: de hoofdsessie doet het zelf, met een vollere context en een duurder model per actie.
9. Doen we eerst een korte proef of de backlog-manager Jira kan gebruiken via de bestaande Jira-koppeling, met een script via de Jira-API als terugval? Het gaat om: dat een sub-agent de koppeling kan gebruiken staat in de documentatie maar is niet getest, en de huidige koppeling gebruikt een verouderde toegang die op 1 maart 2027 stopt. Advies: ja. Bij nee: we bouwen meteen het script, met een Jira-sleutel buiten de repo die het script zelf leest.
10. Hoe komen de taken in de featurebranch (B is vervallen, zie §4.2)? (A) De featurebranch ontstaat bij het oppakken; een taak gaat erin zodra zijn codereview geslaagd is; een taak die voortbouwt op een andere wordt pas beoordeeld als zijn voorganger erin zit. (C) Zoals je schreef: de featurebranch ontstaat pas aan het eind en dan worden alle taken samengevoegd. Het gaat om: wanneer conflicten tussen taken zichtbaar worden en of er niet-beoordeelde code in de feature kan komen. Omdat Neo eerst alle taken bouwt, bouwt een afhankelijke taak altijd op nog niet beoordeelde code; A vangt dat op door zo'n taak pas daarna te beoordelen en toont conflicten per taak. Advies: A [afwijking]. Bij C: je wens letterlijk; een taak die voortbouwt, wordt beoordeeld met de code van zijn voorganger erbij (dubbel), open pull requests naar main kunnen per ongeluk gemerged worden, en alle conflicten komen aan het eind.
11. Mag de loop zelf pushen, pull requests openen en het "@ck-sentinel"-commentaar plaatsen zonder dat Claude Code het elke keer vraagt (mergen, pushen naar main en force-push blijven geweigerd)? "Commit de code" lees ik als: Neo en Trace hebben al gecommit, de loop pusht. Het gaat om: tempo; zonder toestemmingsregels wacht elke push op jouw klik. Advies: ja. Bij nee: jij bevestigt elke push en elk commentaar; en als "commit de code" iets anders betekent, zeg dan wat.
12. Werken Neo en Trace na elkaar in de hoofdmap (eerst alle taken bouwen, dan testen), en werk jij zelf niet tegelijk in die map? [aanvulling] Het gaat om: een map kan maar één branch tegelijk open hebben; de loop wisselt steeds van branch, en jouw eigen niet-opgeslagen wijzigingen daar houden de loop tegen (hij stopt dan en meldt het). Advies: ja. Bij nee: Trace, of jij, krijgt een eigen map (worktree).
13. Laten we de padcontrole en de integriteitscontrole voor de loop los, met de weigerregels en de beveiliging van main op GitHub (nog niet nagelopen) als bescherming? Het gaat om: die controles zijn gebouwd om agents in een aparte map te houden en weigeren werk in de hoofdmap; herbouwen kost dagen plus een nieuwe review. Zonder die controles kan een agent buiten zijn taak schrijven, en dat zie je pas in de review. Advies: ja. Bij nee: beide worden herbouwd voordat de loop draait.
14. Stelt Trace per taak alleen vast óf de taak precies volgens het plan van Atlas is, en gaat elke afwijking naar Atlas, die beslist: aanvaardbaar (geen of een kleine afwijking binnen het plan), code terug, of bij een grote afwijking het plan aanpassen (dat laatste naar jou)? [aanvulling: "aanvaardbaar", en jouw beslissing bij een grote afwijking] Het gaat om: je schreef niet wie de toets aan het plan doet; Atlas is de duurste stap, maar alleen hij kan een afwijking beoordelen. Advies: ja. Bij nee: Atlas toetst elke taak zelf.
15. Plaatst de loop bij een taak met een risico (inloggen, rechten, een databasewijziging, een nieuw extern pakket) ook "@ck-sentinel security review" op de taak-pull request? [aanvulling] Het gaat om: in het huidige model krijgt zo'n taak een eigen securityreview; jouw wens noemt die alleen per feature, waardoor een fout pas later gevonden wordt. Advies: ja. Bij nee: security alleen per feature.
16. Laten we de CI van het project ook draaien op pull requests naar een featurebranch, waar dat kan? [aanvulling] Het gaat om: nu draait CI alleen op pull requests naar main. Bij een taak toetst dan alleen de lokale controle op jouw machine, en die kan anders uitvallen dan de CI. Advies: ja. Bij nee: per taak geldt de lokale controle als CI, met de uitslag zichtbaar op de pull request; de CI draait pas op de feature.
17. Laat de subagent die op Sentinel wacht het kijken (elke 30 seconden) over aan een klein script, in plaats van zelf elke 30 seconden na te denken? [afwijking, klein] Het gaat om: elke denkstap van een agent kost tokens; een script kost niets tot het antwoord er is. Advies: ja. Bij nee: tientallen modelaanroepen per review.
18. Plaatst de loop het reviewverzoek één keer opnieuw als Sentinel na 2 minuten nog niet "bezig" meldt of na 15 minuten niet klaar is, en krijg jij daarna bericht? [aanvulling] Het gaat om: een review die nooit komt mag de loop niet stilzetten. Advies: ja. Bij nee: de loop wacht onbeperkt.
19. Geeft de cloud-Sentinel dezelfde uitkomst als de lokale: een besluit plus bevindingen met een ernst van P0 (kritiek) tot P3 (detail)? Het gaat om: de loop moet automatisch zien of er een kritieke of hoge bevinding is. Advies: ja. Bij nee: eerst het formaat vastleggen.
20. Krijgt de cloud-Sentinel alleen leesrechten op code en pull requests, plus schrijfrechten op commentaar, zodat hij technisch niet kan pushen, mergen of goedkeuren? Het gaat om: op GitHub mag wie pull requests mag wijzigen ze ook goedkeuren. Alleen met deze rechtenset is "commentaar ja, goedkeuren nee" afgedwongen. Advies: ja. Bij nee: hij kan ook goedkeuren, en dat telt mee in de beveiliging van main als die goedkeuringen vraagt.
21. Beoordeelt de taakplanner per middelzware of lichte bevinding (P2 of P3) of die opgelost moet worden (echt probleem, onterecht of bewust zo), met Atlas erbij bij een ontwerpkwestie? [aanvulling: wie, en ook P3] Het gaat om: je schreef dat P2 beoordeeld moet worden, maar niet door wie; de hoofdsessie mag dat niet, en de planner is goedkoop en schrijft ook de hersteltaak. Advies: ja. Bij nee: Atlas beoordeelt elke bevinding; duurder.
22. Krijg jij een escalatie als na 2 herstelrondes nog een kritieke of hoge bevinding (P0 of P1) openstaat? [aanvulling] Het gaat om: je schreef alleen dat lichtere bevindingen dan mogen blijven liggen; zonder grens blijft de loop herstellen. Advies: ja. Bij nee: geen grens.
23. Krijg jij een escalatie als een taak of feature 3 keer zakt voor de tests, de toets aan het plan, de featuretest of de CI, en geldt voor de securityreview van de feature dezelfde regel als per taak (2 herstelrondes, daarna lichte bevindingen overslaan en bij een kritieke of hoge bevinding naar jou)? [afwijking: je schreef "tot het goed is"; voor de CI: aanvulling] Het gaat om: zonder grens kan een taak eindeloos heen en weer gaan en tokens kosten. Advies: ja. Bij nee: geen grens; de loop herstelt tot het goed is.
24. Test Trace per feature ook alle taken samen, naast de toets van Atlas? [aanvulling] Het gaat om: fouten tussen taken die elk apart wel slagen; zonder deze test zie je die pas bij jouw beoordeling. Advies: ja. Bij nee: alleen Atlas toetst de feature.
25. Is Jira het enige geheugen van de loop (status, branch, korte uitkomst per stap, rondes), zodat het standbestand (state.json) en STATUS.md vervallen, terwijl de volledige rapporten lokaal en buiten git blijven? Het gaat om: één bron die in elke map gelijk is; volledige rapporten in Jira kosten tokens bij elk teruglezen. Advies: ja. Bij nee: beide blijven en de loop houdt alles dubbel bij.
26. Vervalt het testplan dat Trace nu vóór de bouw schrijft, met de controle daarvan, omdat Trace volgens jouw wens pas na de bouw test? Het gaat om: nu schrijft Trace vóór de code een testplan dat een andere agent op eenvoud toetst; dat zijn twee stappen per taak. Advies: ja. Bij nee: de bouw wacht steeds op een goedgekeurd testplan.
27. Vervalt de aparte eenvoudscontrole per taak (een agent die kijkt of de code niet groter is dan nodig)? Het gaat om: die controle kost per taak een aanroep; zonder kijkt alleen de cloud-review nog naar overbodige code en is er geen aparte, onafhankelijke controle meer op eenvoud. De controle op het plan blijft. Advies: ja. Bij nee: die controle blijft per taak.
28. Installeren we ponytail en bouwt Neo ermee op het standaardniveau "full" (de kleinste wijziging die de taak helemaal oplost, zonder te snijden in validatie, beveiliging of toegankelijkheid)? Het gaat om: minder code per taak; dit vangt deels op wat de eenvoudscontrole deed. Advies: ja. Bij nee: Neo bouwt zoals nu.
29. Gebruiken we de overige ponytail-skills (task-to-pr, review, audit, debt, gain) niet in de loop, maar alleen als jij erom vraagt? Het gaat om: task-to-pr doet zelf alles van taak tot pull request, met tot 10 eigen reviewrondes en zonder Jira of Sentinel; de andere zijn extra reviews of controles van de hele repo die tokens kosten. Advies: ja. Bij nee: ze draaien in de loop naast Sentinel.
30. Bouwt Neo met Impeccable de frontend, zonder aparte ontwerp-agent? Het gaat om: je noemde "een designer/frontend-agent (of Neo)"; met Neo komt er geen nieuwe agent. Advies: ja. Bij nee: er komt een aparte ontwerp-agent.
31. Mag Neo zelf het ontwerp maken van een scherm dat sterk lijkt op een al goedgekeurd scherm (zelfde soort pagina, zelfde onderdelen, andere inhoud), en beslist de hoofdsessie of dat zo is? [aanvulling: wie beslist] Het gaat om: je schreef "niet heel veel anders"; iemand moet bepalen wanneer dat geldt. Bij twijfel vraagt de loop jou om een ontwerp. Advies: ja. Bij nee: jij levert het ontwerp voor elk scherm dat niet gelijk is aan een goedgekeurd scherm.
32. Keur jij elke frontend als werkend scherm met nepdata goed voordat het backenddeel begint, en vervalt daarmee je huidige aparte goedkeuring van ontwerp-screenshots? Het gaat om: dat is jouw regel; de oude goedkeuring op screenshots wordt dan dubbel. Advies: ja. Bij nee: beide goedkeuringen blijven.
33. Splitst Atlas in zijn plan elk scherm in een frontendtaak met nepdata en een backendtaak die daarop wacht? Het gaat om: de taakplanner mag taken niet splitsen; zo staat jouw regel "eerst frontend" zichtbaar in Jira. Advies: ja. Bij nee: één taak in twee fasen op één branch, minder zichtbaar.
34. Mag de loop aan de volgende feature beginnen terwijl de vorige op jouw goedkeuring wacht, als ze niet van elkaar afhangen? [aanvulling] Het gaat om: tempo; de hoofdmap is dan vrij, en de loop toetst eerst of de nieuwe feature de wachtende nodig heeft. Advies: ja. Bij nee: de loop wacht tot jij hebt gemerged.
35. Start de loop een tweede feature in een aparte map (.worktrees) alleen als jij erom vraagt? [aanvulling: je schreef "eventueel"] Het gaat om: wie bepaalt dat er tegelijk aan twee features gewerkt wordt. Advies: ja. Bij nee: de loop start zelf een tweede feature zodra er een onafhankelijke klaarstaat.
36. Start die tweede feature pas na een geslaagde proef met parallel werken? [aanvulling] Het gaat om: agents die in een andere map moeten werken, kunnen per ongeluk in de hoofdmap schrijven; dat is nog niet beproefd. Advies: ja. Bij nee: parallel werken mag direct, met het risico op schrijven in de verkeerde map.
37. Werken er hoogstens twee features tegelijk, en controleert de hoofdsessie na elke stap dat elke map op de verwachte branch staat, alleen de verwachte nieuwe commits heeft en geen andere wijzigingen? [aanvulling] Het gaat om: zonder padcontrole houdt niets een agent in zijn eigen map; deze controle vangt een fout direct na de stap. Advies: ja. Bij nee: meer features tegelijk en/of geen controle na elke stap; fouten zie je pas in de review.

**Feitvraag (geen keuze):** F1. Waar staat de definitie van de cloud-Sentinel (repo of pad), en hoe draait hij (GitHub Actions-workflow of GitHub App), zodat we hem en zijn rechten kunnen nalopen?

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-14 | Voorstel aangemaakt | Socrates (AGT-02) |
| 0.2 | 2026-12-14 | Controle socrates-licht (B1-B3, M1-M13, K1-K8) en toets Atlas verwerkt; lezing getoetst aan Carlo's tekst; vragen 39 → 32 + 1 feitvraag | Socrates (AGT-02) |
| 0.3 | 2026-12-14 | Hercontrole socrates-licht (F1-F7, kan-punten), controle atlas-licht en toets Atlas van zes punten verwerkt: optie B vervallen, label wacht-op-voorganger (ACT-32.9, 33.13), ACT-32.8 met gewone merge, taak-merge alleen ACT-33.10, GOV-37 per bron, ACT-36.8, ASM-222/223/230/231, N1 en N2; vragen 32 → 37 + 1 feitvraag | Socrates (AGT-02) |
| 0.4 | 2026-12-14 | Nacontrole socrates-licht op 0.3: review-geslaagd op de oorspronkelijke taak, hersteltaken niet in de telling; conflictroute via ACT-31.7 naar Tests, "mergeconflict" als commentaar; ACT-30.1 ziet Klaar voor merge; X12 → GOV-37 (G37c); checkout in ACT-32.8; label geblokkeerd weg bij ACT-31.4 en ACT-36.1; PRC-32 einde terug naar ACT-30.5; teller na GOV-37; GOV-38 "code terug" in PRC-31, 33, 34; ACT-33.1 extern; markering vr. 14 en woordkeus vr. 10, 23, 25. Vragen inhoudelijk ongewijzigd | Socrates (AGT-02) |
| 0.4 (Goedgekeurd) | 2026-12-14 | Akkoord van Carlo (B-200); verwerkt in register v0.8 | Socrates (AGT-02) |
