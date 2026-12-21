# Advies: ultracode of gewone parallelle agents

Dit is een voorstel. Er is niets gewijzigd of gestart. Wat niet zeker is, staat als "niet zeker" of "onbekend". Een korte woordenlijst staat onderaan.

## 1. Kort antwoord

- Ultracode is een instelling van de sessie waarmee Claude zelf workflows kiest. De Workflow-tool is het hulpmiddel dat een script uitvoert. Beide vervangen de gewone agents niet: een workflow voert een vaste lijn uit en kan tussendoor geen vragen aan jou stellen.
- Gebruik de Workflow-tool alleen voor de bouwlijn van één slice (rode tests, bouw, controles, PR, reviews), als eigen run met het script `slice-build`. Zet ultracode zelf niet sessiebreed aan.
- Loop 1 blijft bij de hoofdsessie en gewone agents. Daar zitten de vragen en akkoorden.
- Loop 2 vereenvoudigen we via één slice-run, niet via meer tegelijk. Alleen de controles (3) en reviews (2) lopen parallel.
- Honderd agents in de cloud zien we niet terug. Onze workflow-agents draaien op jouw computer. De grootste run (slice-build) had 30 agents, nooit meer dan 3 tegelijk. Niet zeker: dat elke workflow-agent in een gewone lokale sessie lokaal draait; dat staat niet letterlijk in de docs.
- Het plafond is je abonnement, niet je computer (momentopname). Aantalgrenzen blijven nu staan; ze eraf halen kan pas samen met een vaste geheugengrens en na een proef.
- Eerst de proef afmaken en vergelijken met de nulmeting, dan pas modelleren (stap 11).

## 2. Waar ultracode en waar gewone agents

"Vervalt" betekent hieronder steeds: volgens het advies over slices, nog niet besloten.

### Loop 1 (vaste keten met vragen en akkoorden)

| Stap | Aanbeveling | Reden |
|---|---|---|
| Keuze slice of wens (GOV-07) | Hoofdsessie | Jij beslist. |
| Eisen, use cases, paginalijst door Socrates | Gewone agent, na elkaar, vragen via de hoofdsessie | Agents kunnen jou niets vragen; elke stap bouwt op de vorige. |
| Toetsrondes Socrates-Atlas (lichte controle) | Gewone agents met SendMessage | Overleg tussen agents; een workflow kan dat niet. |
| Akkoord analysepakket (GOV-10) en sliceplan (GOV-17) | Hoofdsessie | Jouw akkoord, met vragendialoog. |
| Atlas: ontwerp, bouwcontract, conventies, implementatieplan | Gewone agent per stap | De stappen hangen van elkaar af; parallel helpt niet. |
| Schrijven van de slice-spec | Workflow, alleen als de keuzes al staan | Dan is het een afgebakende stap zonder vragen. |
| Akkoord bouwcontract (GOV-06) en backlog (GOV-18) | Hoofdsessie | Volgens het advies wordt dit één akkoord: de merge van de spec-PR (vervalt, nog niet besloten). |
| Morpheus per werkpakket en Trace deel A (rode tests) | Gewone agents zolang slice-build niet is besloten | Technisch kunnen ze in een workflow waaieren (één run per werkpakket), maar bij slice-build vervalt dit werk. |
| Items maken, Jira zetten, terugleescontrole, planbranch | Backlog-manager en hoofdsessie | Vervalt bij slice-build. |

Reden voor Loop 1 in het geheel: de nulmeting (oude loop, slice S01) gaf in Loop 1 ongeveer 3 uur, 38 agentruns, 32 vragen in 8 dialogen en 5 controlerondes. Een workflow stopt bij elke productvraag en moet dan hervat worden. (Een andere bron noemt ongeveer 55 vragen en 16 controlerondes; dat is niet bevestigd en we gebruiken het niet.)

### Loop 2 (bouwen en toetsen)

| Stap | Aanbeveling | Reden |
|---|---|---|
| Koude start (PRC-30 koude start en hervatten; akkoord GOV-32 start) | Hoofdsessie; in de workflow vervangen door de preflight-fase | Jij geeft de start. |
| Taak bouwen en gate-runner (PRC-31 taak bouwen) | Workflow | De kern: Neo bouwt per werkpakket achter elkaar; gates en controles lopen parallel. |
| Productvraag tijdens de bouw, DoR (controle dat de taak klaar is om te bouwen) | Stopmoment (WACHT_OP_CARLO), daarna hervatten | Een workflow kan midden in een run niets vragen. |
| Tests en plantoets (PRC-32 taak toetsen) | Workflow: Trace schrijft de rode tests eerst, daarna AC-verificatie | Past in één run. |
| Planafwijking beoordelen (GOV-38 akkoord planafwijking) | Hoofdsessie of gewone agent | Het is een beslissing. |
| Review (PRC-33 review) | Workflow: code- en securityreview parallel | Pas verstandig als Sentinel S-A (lock per soort review, twee tegelijk) klaar is. |
| Hersteltaken | Bij slice-build vervalt de losse hersteltaak; de fixrondes (maximaal 2) zitten in het script | Keuzes over P2/P3-bevindingen blijven bij de hoofdsessie. |
| Ontwerpafwijking (Atlas), escalatie (GOV-37 escalatie), securityrisico accepteren (GOV-47) | Hoofdsessie | Beslissingen bij jou of Atlas. |
| Feature-integratie en merge (PRC-34 feature-integratie; GOV-42 merge feature) | Jij merget; de integratielaag vervalt bij één slice-PR | Eén PR per slice. |
| Parallelle features en parallelle taakstroom (PRC-35, PRC-37) | Vervalt bij één slice tegelijk | Gate-runner en review-poll draaien in de hoofdworktree. |
| UI-route (PRC-36 UI-route; GOV-48 frontend goedkeuren) | Bouwen in workflow met Impeccable; goedkeuren blijft bij jou | Browsercheck in een workflow is niet bewezen (browserkoppeling niet getest). |
| Vragenoverzicht (PRC-38) en vragenstroom (PRC-27) | Hoofdsessie | Het zijn vragen aan jou. |
| Hervatten en limiet (PRC-25 hervatten en limiet) | Limiet-poort blijft; in de workflow één check bij de start | Zie sectie 3. |

## 3. Het maximum aantal agents

**Wat is een echte grens en wat is gewoonte?**

- Echte grenzen: de abonnementslimiet; de Sentinel-wachtrij (standaard CONCURRENCY=1; de uitgerolde waarde is niet vastgesteld); GitHub (PR's, CI, `gh`; niet onderzocht); schijf (92 GB vrij, ongeveer 0,6 GB per worktree) en 14 poortblokken voor omgevingen.
- Gewoonte of ontwerpkeuze: N en M (nu 2 en 2, maximaal 5 en 5), planning 2 tijdens bouw en 5 bij stilstand, "één tegelijk" in de zachte stand, en "één slice tegelijk". Die laatste is ook technisch, omdat gate-runner en review-poll in de hoofdworktree draaien. N en M zijn een instructie voor de orkestrator, geen code.

**Platformplafonds.** Workflows: standaard 16 gelijktijdige agents (instelbaar tot 256) en 1000 agent-aanroepen per run. Gewone subagents: minstens 20 tegelijk. Wij zaten op maximaal 3 (gewone agents) en maximaal 7 (een ontwerp-workflow van 8 agents). Die plafonds hoeven niet omhoog en hoeven niet weg.

**Ultracode en het maximum.** Met ultracode aan geldt de grens van 20 gelijktijdige subagents niet meer en verdwijnt de waarschuwing bij grote runs (meer dan 25 agents of 1,5 miljoen tokens). Elke taak kan dan meerdere workflows opleveren en je limiet raakt sneller op. Dat is een mogelijke verklaring voor het beeld van "wel 100 agents". Daarom ultracode niet sessiebreed aanzetten.

**Eén uitspraak per grens.**

- N, M en de planninggrenzen: nu laten staan. Eraf kan technisch, maar het levert niets op: ze hebben in de meting nauwelijks gewerkt (één weigering: de planninggrens weigerde op 20-12 de Morpheus-runs 3 en 4). Ze zijn dus geen kostenpost, maar ook niet bewezen overbodig. De aantallen zijn niet per rol (bouwer, tester, planning) gemeten. Als je ze wilt verhogen: eerst een proef met N en M gelijk aan 3, en alleen samen met een vaste geheugengrens.
- De machine: op dit moment geen knelpunt (momentopname: 20 cores, 16 GB beschikbaar, load ongeveer 0,4; `npm ci` piek 0,9 GB). Bij meer parallel is het niet gemeten (10 gates tegelijk is een rekensom van ongeveer 9 GB) en er bestaat geen geheugen- of CPU-bewaking meer (vervallen in CHG-213). Haal aantalgrenzen alleen weg samen met een vaste bovengrens voor geheugen.
- De limiet-poort (zacht 80%, hard 92%): blijft. Alleen de poort reageert op het verbruik. Let op: de poort telt een Workflow als één aanroep en ziet de agents binnen de run waarschijnlijk niet (afleiding uit een test). Tijdens een slice-run is er dus mogelijk geen stop bij 92%. Zie sectie 6.
- Size guideline van workflows (small, medium, large): geldt alleen voor workflows die Claude zelf schrijft en heeft geen effect op `slice-build`, dat een vast script is met tot 30 agents. Voor het verbruik is de poort de rem.
- `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`: een extra rem op het aantal tegelijk, geen grens op verbruik. Niet nodig zolang we op 3 tegelijk zitten.

**Wens (d): Loop 2 zo dat veel tegelijk kan.** Technisch lijkt meer tegelijk haalbaar (schijf ongeveer 6 GB bij 10 worktrees; 14 poortblokken). Maar het verbruik is de beperking: het weekvenster stond op 95% en liep daardoor stil. Parallelle Opus-bouwers breken de weeklimiet volgens het advies snel (schatting, niet gemeten). Meer tegelijk loont dus niet; winst zit in minder tokens per slice. Een proef met meer parallel kost een extra proefslice en meet alleen iets als de poort het verbruik bewaakt.

**Let op: verouderde gegevens.** De poort zet zichzelf op "zacht" (één agent tegelijk) als de venstergegevens ouder zijn dan 10 minuten. Dat is nu zo. De laatste meting (5-uursvenster 58%, week 7%) is ongeveer 75 minuten oud en kan verouderd zijn. Wie of wat de gegevens ververst, is niet vastgesteld; dat moet voor de start van een run worden uitgezocht.

## 4. Cloud of lokaal

**Staat vast:**
- De workflow-agents van onze proef draaien lokaal: de transcripten staan op jouw computer (map `/home/carlo/Development/skills`, Claude Code-versie 2.1.353, via VS Code).
- Sentinel (de reviews) draait buiten de computer, als eigen GitHub App op je NAS.
- Een cloudsessie draait op Anthropic-infrastructuur en telt mee voor je abonnement. Dat is een andere werkwijze dan wij gebruiken.
- In onze data is nergens een run met 100 agents gezien. De grootste is 30 agents.

**Staat niet vast (afleiding of onbekend):**
- De docs noemen het plafond van 16 een grens op "lokaal resourcegebruik". Daaruit volgt dat workflow-agents in een CLI-sessie lokaal draaien, maar het staat niet letterlijk. Hoe agents boven de 16 in de wachtrij komen, is niet vastgesteld.
- Of workflow-agents in een gewone lokale sessie nooit in de cloud draaien.
- Waar het beeld van "wel 100 agents" vandaan komt. Een workflow kan tot 1000 agent-aanroepen per run doen; met ultracode aan verdwijnt bovendien de grens van 20 subagents (zie sectie 3).
- Of ook lokale workflow-runs het abonnement belasten: dat staat vast voor cloudsessies; voor lokale runs is het niet apart vastgesteld, maar aannemelijk.

## 5. Wat de proef tot nu toe liet zien

- **Gewone agents:** 114 subagent-runs, nooit meer dan 3 tegelijk, gemiddeld 1,3 tot 1,7 tegelijk (alleen over de tijd dat er minstens één draaide).
- **Loop 1 en Loop 2 apart geteld:** transcripten 26 en 88 agents; nulmeting 38 en 76. Zelfde totaal; waarom het verschilt, is niet gevonden.
- **Workflow slice-build (SL-1 in test-slice):** 30 agents, ongeveer 25 minuten, 0,15 M uitvoertokens (inclusief mislukte pogingen). De grootste run, nooit meer dan 3 tegelijk. Het hoogste aantal tegelijk was 7, in een ontwerp-run van 8 agents; een onderzoeksrun had 4 agents tegelijk.
- **Stops:** poging 1 stopte op de AC-groepen (die werden niet uitgebreid tot losse id's). Daarna gaven de gates 6 keer INFRA (3 oorzaken, elk 2 keer: `.devloop` ontbrak, allowlist met verkeerde naam, gitleaks niet op de allowlist). Ronde 7 was groen. Geen enkele stop was een inhoudelijke afkeuring; het waren eenmalige inrichtingsfouten, nu hersteld. Poging 5 liep bij de meting nog.
- **Verspilling:** de dure Opus-AC-verificatie draaide in alle 7 rondes, ook toen de gates niet liepen. Die 7 runs zijn samen 58% van de uitvoertokens en 77% van de cache-lezen van de workflow (gemeten: 57,8% en 76,6%). Zes daarvan liepen voor niets: samen 48,6% van de uitvoertokens en 66,0% van de cache-lezen; per infra-stop gaat het dus om ongeveer een zevende van die 58%.
- **Nulmeting oude loop (slice S01):** 114 agentruns, 2,16 M uitvoertokens, Loop 2 in 2 u 34 min.
- **Nog niet vergelijkbaar:** de bouw was niet af (gates groen, slice-PR #7 gemaakt, code- en securityreview liepen nog). De 0,15 M telt de hoofdsessie en cloud-Sentinel niet mee. De cijfers komen uit een lopende run en kunnen nog veranderen.
- **Abonnement:** het weekvenster stond op 95% en de loop stond stil tot de reset. Dat was de echte rem, niet het aantal agents.
- Het advies noemt 12-18 agentruns per slice tegen 55-65 nu. Dat is een schatting, niet gemeten.

## 6. Risico's en wat nog onbekend is

- `slice-build` is nog nooit volledig geslaagd gedraaid: eerst alleen met nepagents getest, nu in de proef.
- Niet zeker: of auto mode `git push` en `gh` in workflow-agents toestaat. Eerder zijn ze geweigerd, maar slice-PR #7 bestaat. Nog vast te stellen welke stap die PR maakte.
- Binnen een slice-run bewaakt de poort het verbruik waarschijnlijk niet (zie sectie 3). Controleer vóór de start met ververste gegevens en test hoe de run zich bij de limiet gedraagt. Claude Code hervat zelf alleen onder voorwaarden (interactieve terminalsessie, `autoContinueAtUsageLimit` aan, reset binnen 24 uur). Onbekend: of VS Code (hier gebruikt) daaronder valt, en of de poort daarmee samenwerkt.
- Zolang Sentinel S-A (lock per soort review, twee tegelijk) en S-C (time-out geeft "onvolledig" in plaats van "changes") niet zijn uitgerold, geeft een time-out "changes" en gaat de workflow onterecht fixen. Of ze al zijn uitgerold, is niet vastgesteld.
- Zelfcontrole door de workflow is geen onafhankelijke controle; alleen CI en Sentinel zijn dat.
- Slechte aannames in de slice-spec kosten een herstart.
- Ultracode sessiebreed aan: geldt voor elke taak, verbruikt sneller je limiet en verbergt de waarschuwing voor grote runs.
- Onbekend: je abonnement (bepaalt standaardgrootte en automatisch hervatten), verbruik per slice in procenten van de weeklimiet, piekgeheugen bij meerdere parallelle gates, de GitHub-grenzen, en of `/ultracode` als los commando bestaat (de docs noemen `/effort ultracode` en het woord "ultracode" in een prompt). De omgevingsvariabele voor workflows vraagt versie 2.1.269 of nieuwer; jouw versie 2.1.353 voldoet.

## 7. Besluiten die Carlo moet nemen

1. **Ultracode-modus uit laten; slice-build starten als eigen Workflow-run.**
   **Besluit Carlo (2026-12-21): ja.** Reden: tokens zijn geen probleem, snelheid wel; hij wil voorkomen dat ultracode de gemodelleerde workflow omzeilt. Advies: Gevolg bij nee: elke taak kan meerdere workflows opleveren, je limiet raakt sneller op en de waarschuwing voor grote runs verdwijnt.

2. **Toestemming voor de Workflow-aanroep (regel `Workflow` in de permissies).**
   **Besluit Carlo (2026-12-21): ja.** Regel `Workflow(slice-build)` staat in `~/.claude/settings.json`; het script staat ook in `~/.claude/workflows/` en moet na een wijziging opnieuw gekopieerd worden. Advies: alleen voor slice-build. Gevolg bij nee: elke run vraagt om goedkeuring; de run kan dus niet zonder jou starten.

3. **Loop 1 blijft bij hoofdsessie en gewone agents.**
   **Besluit Carlo (2026-12-21): ja.** Advies: ja. Gevolg bij nee: de vragen en alle akkoorden (GOV-10 akkoord analysepakket, GOV-17 akkoord sliceplan, GOV-06 akkoord bouwcontract, GOV-18 akkoord backlog) moeten via stoppen en hervatten, wat slecht past (nulmeting: 32 vragen in 8 dialogen).

4. **De limiet-poort blijft; N, M en planninggrenzen niet verhogen en niet schrappen voordat een proef dat onderbouwt (met N en M gelijk aan 3 en een vaste geheugengrens).**
   **Besluit Carlo (2026-12-21): ja, met een maximum aantal.** Geheugenbewaking is belangrijk: een OOM sluit de workflow af. Schijfruimte is geen beperking zolang de schijf niet vol raakt. Advies: Gevolg bij nee: zonder poort verlies je de enige rem die op je abonnement reageert; schrappen zonder geheugengrens laat de machine onbewaakt (CHG-213 haalde die bewaking weg).

5. **Loop 2 vereenvoudigen via één slice-PR per slice, met parallel werken op sliceniveau.**
   **Besluit Carlo (2026-12-21): parallel blijft, om meer taken per uur af te ronden; eerst optie 1 (meerdere onafhankelijke slices tegelijk, elk een eigen worktree en slice-PR), met een maximum aantal en geheugenbewaking.** Optie 2 (parallelle taken binnen een slice) pas als de bouwstap de bottleneck blijkt. Eerste test: twee onafhankelijke slices tegelijk, meten op tijd en geheugen. Plan-PR, taakbrieven en hersteltaken vervallen. Advies: Gevolg bij nee: parallelle features en parallelle taakstroom (PRC-35, PRC-37) blijven bestaan; volgens het advies verbruikt dat vermoedelijk meer van de weeklimiet (niet gemeten).

6. **Infra-controle vóór de dure AC-verificatie.**
   **Stand (2026-12-21):** uitgevoerd in `slice-build.js` (commit `0bd24f4`) na Carlo's go "ja voer de drie maatregelen door"; geen apart besluit op dit nummer vastgelegd.
   Advies: laat de controlefase stoppen bij een infra-uitkomst van de gates. De bekende infra-fouten zijn hersteld, maar dit is goedkope bescherming. Gevolg bij nee: een nieuwe infra-fout laat de Opus-verificatie opnieuw voor niets draaien (ongeveer een zevende van de 58%, schatting).

7. **Sentinel S-A (lock per soort review, twee tegelijk) en S-C (time-out geeft "onvolledig") eerst uitrollen.**
   **Stand (2026-12-21):** S-A tot en met S-E zijn uitgerold in de Sentinel-stap van de afgesproken volgorde; geen apart besluit op dit nummer vastgelegd. Sentinel-modellen niet aanpassen is een uitspraak van Carlo, geen besluit in deze lijst.
   Advies: ja. Gevolg bij nee: time-outs geven onterecht "changes" en de workflow gaat fixen; reviews lopen vermoedelijk na elkaar (standaardwaarde CONCURRENCY=1; uitgerolde waarde niet vastgesteld).

8. **Eerst de proef afmaken en vergelijken met de nulmeting, dan pas modelleren (stap 11).**
   **Besluit Carlo (2026-12-21): ja.** De vergelijking staat in proef-fase5.md; de modellering kan starten en de schone tweede run draait als eerste echte slice. Advies: ja. Gevolg bij nee: het model rust op schattingen (12-18 agentruns) die niet gemeten zijn, en `slice-build` is nog nooit volledig geslaagd gedraaid.

**Vraag aan jou (geen besluit):** welk abonnement heb je (Pro, Max of Team)? Dat bepaalt de standaardgrootte van workflows en of de run zelf kan hervatten na een limiet.

## Woordenlijst

- **AC / AC-verificatie:** acceptatiecriteria; controle of elk criterium gehaald is.
- **Gates / gate-runner:** automatische controles (lint, test, build) en het hulpmiddel dat ze draait.
- **gitleaks:** zoektool voor geheimen in code. **allowlist:** lijst met toegestane commando's per project.
- **`.devloop`:** werkmap van de loop met status en logboeken.
- **Worktree / hoofdworktree:** aparte werkmap per taak / de gewone projectmap.
- **N en M:** maximaal aantal bouwers (N) en testers (M) tegelijk.
- **Poort (limiet-poort):** hulpmiddel dat een agentstart weigert als je abonnement bijna vol is.
- **Uitvoertokens / cache-lezen:** maat voor wat een agent schrijft / opnieuw inleest; samen bepalen ze het verbruik.
- **Size guideline:** advies aan Claude over hoeveel agents een zelfgeschreven workflow gebruikt; geen limiet.
- **DoR:** controle dat een taak klaar is om te bouwen. **WACHT_OP_CARLO:** de run stopt en wacht op jouw antwoord.
- **Impeccable:** de ontwerptool voor frontend. **SL-1:** de eerste proefslice in test-slice.
- **S-A / S-C:** aanpassingen aan Sentinel (zie besluit 7).

---
Niet gedaan: de docs zelf niet opnieuw gecontroleerd; alleen de aangeleverde feiten gebruikt. Risico: de aantallen in sectie 5 komen uit een lopende run en kunnen nog veranderen.
