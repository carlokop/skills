# slice-build

**Status: concept voor de proef (stap 7 van de planning), niet geïnstalleerd en nog nooit gedraaid.** Bron: `../../organisatie/advies-ultracode-slices.md`. Het is een Workflow-script (ultracode); `slice-build.js` hoort uiteindelijk in `.claude/workflows/` van het klantproject.

Bouwt één slice uit `docs/slices/<slice-id>.md` (spec-PR gemerged op de basisbranch) tot een slice-PR met code- en securityreview en groene CI. Carlo merget.

## Aanroep

`Workflow` met `scriptPath` en `args` (object, of dezelfde inhoud als JSON-tekst; onleesbaar = `GEBLOKKEERD`): `{"slice":"1","key":"<Jira-sleutel van de slice-taak>","basisbranch":"main","repo":"carlokop/test","werkmap":"/home/carlo/Development/test-devloop/.worktrees/<key>-feature","hoofdworktree":"/home/carlo/Development/test-devloop","basis":"<sha>","allowlist":"~/.config/devloop/allowlist-test-devloop.json","gates":["lint=npm run lint","typecheck=npm run typecheck","suite=npm test","build=npm run build","secret_scan=gitleaks git --redact --no-banner ."],"gates_snel":["lint=npm run lint","typecheck=npm run typecheck","suite=npm test","build=npm run build"]}`.

**Verplichte args (CHG-226), gecontroleerd vóór elke agent; alle fouten samen geven één `GEBLOKKEERD` (stap `preflight`, elke fout een regel in `meldingen`):**
- `slice`: de slice-id uit het sliceplan, zonder voorvoegsel (`F2`, `1`, `4a`); patroon `[A-Za-z0-9][A-Za-z0-9._-]{0,39}` zonder `..` (SLICE van worktree-lifecycle). Specpad `docs/slices/<slice-id>.md`, branch `slice/<slice-id>`, gate-logs `.devloop/<slice-id>-gates`.
- `key`: de Jira-sleutel van de slice-taak (FC-6 voor F2); volledige match op `[A-Z][A-Z0-9]+-[0-9]+`, hoogstens 32 tekens. Gaat als `--key` naar gate-runner en review-poll.
- `basisbranch`: de standaardbranch van origin (main of master), door de hoofdsessie bepaald; patroon `[A-Za-z0-9][A-Za-z0-9._/-]*`, hoogstens 100 tekens, geen `..`, niet eindigend op `/`, `.lock` of `.` (`geldige_naam` van worktree-lifecycle). Geen standaardwaarde. `basis` is de sha.
- `gates`: de volledige gates als `label=commando`, letterlijk uit de allowlist (`gates_volledig`, anders `gates_snel`, plus `secret_scan=<waarde van secret_scan>` als die sleutel bestaat). `gates_snel`: `gates_snel` uit de allowlist, anders `gates` zonder de secrets-gate. `repo`, `werkmap`, `hoofdworktree`, `basis` (sha) en `allowlist` hebben ook een patroon: paden absoluut of `~/`, alleen letters, cijfers en `._/-`. Beide gate-lijsten niet leeg; geen `'` in een gate (ze staan tussen enkele aanhalingstekens in de opdracht). Optioneel `zonder_ci:true` als het project geen CI heeft. Hervatten na een productvraag: antwoord in de spec of aannames zetten, dan `resumeFromRunId`.

**Eigen werkmap (PRP-250):** `werkmap` is de slice-werkmap (`.worktrees/<key>-feature`), `hoofdworktree` (verplicht) krijgt de `.devloop`-map met de gate-logs en gaat naar review-poll. De branch `slice/<slice-id>` bestaat al op de basis; de preflight maakt niets aan en fetcht niet (de hoofdsessie deed dat).

**Vervolgmodus (ACT-39.22, XS17):** `vervolg: {start:'rood'|'bouw'|'controle'|'basis'|'review', vanaf_wp, red_sha, bestanden, antwoorden:[{vraag,antwoord}]}`. `antwoorden` mag ook zonder `start`, bij de eerste run; hij bevat altijd alle eerdere antwoorden van de slice. Vanaf `bouw` zijn `red_sha` en `bestanden` verplicht. De preflight draait altijd; gate-proef en (vanaf `bouw`) de rode tests worden overgeslagen; `basis` en `review` slaan ook de eerste controle over. `basis` merget `origin/<basisbranch>` in de branch als die voorbij de basis is (conflict = fixronde).

## Stappen en uitkomsten

| Fase | Wat | Stopt met |
|---|---|---|
| Preflight | verzamelt alle problemen in `meldingen` in plaats van te stoppen bij het eerste, met `vragen` als er ook open productvragen zijn; args met patroon, spec op `origin/<basisbranch>`, schone werkmap, branch bestaat, elk pakket uit §11 van de spec met die versie in het manifest op HEAD van de slice-branch (ook bij een vervolgrun; een oude spec zonder §11 geeft alleen een regel in `meldingen`) (kiest geen gates; gate-runner controleert npm-scripts tegen de basis); meer dan 10 werkpakketten blokkeert; geen regelgrens (schatting alleen ter informatie) | `GEBLOKKEERD`, `WACHT_OP_CARLO` (open productvragen) |
| Rood | Trace: per AC een falende test, gecommit; die bestanden liggen vast | `GEBLOKKEERD` als een AC geen test heeft of de tests niet rood zijn |
| Bouw | Neo of Neo-diep volgens de aanpak, Impeccable bij UI, vaste tests alleen-lezen; Neo en de fixrondes draaien `args.gates_snel` en melden `gates_uitslag` | `WACHT_OP_CARLO` bij een productvraag |
| Controle | gate-runner met `args.gates` (incl. de secrets-gate) en afzwakcontrole parallel; daarna AC-verificatie in groepen (samenhang uit de spec, hoogstens 3 Trace-agents tegelijk, sonnet, effort medium, geen eigen testrun; PASS/FAIL/ONZEKER, ONZEKER = FAIL) | na 2 fixrondes `GEBLOKKEERD` |
| PR en CI | slice-PR, dan CI vóór de reviews: rood of hangend → één herhaling (falende checks opnieuw resp. herstart); flaky wordt gemeld; rood na herhaling = fixronde (binnen de 2), hangt na herstart = `GEBLOKKEERD` | `GEBLOKKEERD` (stap `ci`) |
| Review | eerst `@ck-sentinel code review`; pas bij approved zonder P0/P1 daarna `security review`, elk los (geen `parts` in het eerste verzoek) | zie onder |
| Klaar | code en security approved op dezelfde head, CI groen | `KLAAR_VOOR_CARLO` |

**Retourstatussen:** `KLAAR_VOOR_CARLO`, `FIX_OF_HERREVIEW` (head weggelopen of CI niet groen), `WACHT_OP_CARLO` (productvraag), `GEBLOKKEERD` (met `stap` en `reden`), `REVIEW_ONVOLLEDIG` (met `reden`, `type`, `melding`; reden `limit`: vervolgrun vanaf de review, anders grijpt Carlo in).

**Route per fout van Sentinel (XS19):** timeout, restart, invalid of incomplete zonder oorzaak → één nieuw verzoek (zelfde type en head); `too_big` → één nieuw verzoek met `parts=` uit de marker; `limit` → `REVIEW_ONVOLLEDIG` (reden `limit`); `refusal`, `closed`, `tijd_op`, `infra`, onbekende fout of een tweede mislukking (ook tweede `too_big`, met de melding van Sentinel) → `REVIEW_ONVOLLEDIG` met die reden. Een P0/P1 gaat nooit door, ook niet bij approved: fixronde, dan opnieuw vanaf de codereview.

**Aanpak per werkpakket:** de spec geeft elk werkpakket `standaard` of `oordeel`. `standaard` bouwt Neo (`neo:neo`), `oordeel` Neo-diep (`neo:neo-diep`, Opus high); alle fixrondes draaien op Neo-diep. Ontbreekt de aanpak of is ze ongeldig, of is `vanaf_wp` geen werkpakket uit de spec, dan `GEBLOKKEERD` (stap `preflight`).

**Vangnet:** meldt Neo bij een `standaard`-werkpakket `diep_nodig` (met `diep_reden`), dan start het script dat werkpakket één keer opnieuw met Neo-diep, op de werkboom van de loop (commits én niet-gecommitte wijzigingen). Dit gaat vóór `productvraag` en `ok`. Meldt Neo-diep zelf `diep_nodig` (ook bij `ok=true`, ook bij een `oordeel`-werkpakket), dan `GEBLOKKEERD` (stap `bouw <wp>`, XS8) en volgt geen tweede herstart. Vraagt Neo-diep alsnog een productvraag of stopt hij, dan `WACHT_OP_CARLO` of `GEBLOKKEERD` zoals gewoonlijk; de werkmap kan dan vuil zijn en de preflight van een vervolgrun weigert dat. De hoofdsessie legt dat aan Carlo voor (GOV-37); zonder zijn akkoord commit of stasht ze niets.

**Meldingen en meting:** elke uitkomst, ook een vroege uitgang, heeft `meldingen` (lijst regels) en het veld `meting`: `werkpakketten` (per werkpakket `id`, `aanpak`, `bouwers` (Neo en/of Neo-diep), `commits`) en `fixrondes` (per ronde `bron`, de P0/P1-bevindingen van de review met `bestand`, en `commits`). De hoofdsessie koppelt een bevinding via het bestand aan een werkpakket (OPEN-257) en voegt `meting` over runs en vervolgruns samen. Crasht een run zonder return, dan is er geen `meting` van die run.

De fixrondes van controle en review delen één teller van 2. Infrastructuurfouten van gate-runner tellen niet, maar een tweede in dezelfde run blokkeert.

## Eisen aan de omgeving

- Sentinel met S-A tot S-E uitgerold.
- GitHub-CI in het project (stap 5), anders `zonder_ci`.
- `gh` en `git push` moeten in workflow-agents mogen: in de proef werden ze door auto mode geweigerd. Zo niet, dan stopt de PR-stap met `GEBLOKKEERD`.
- Gate-runner draait in de slice-werkmap met logs in de hoofdworktree, review-poll met de hoofdworktree. Dat is met een eigen werkmap nog niet geprobeerd.

## Wat niet gebouwd is

Geen meting van duur en tokens in het script (Workflow kent geen klok; lees ze uit de Workflow-uitvoer), geen browsercheck buiten wat Trace kan, geen parallelle slices, geen Jira.

## Test

`node test-slice-build.mjs`: droogtest van de besturing met nepagents (happy path, afzwakken, ONZEKER, volgorde CI → codereview → securityreview, rode en flaky CI, hangende CI, fouten van Sentinel, too_big, geen 2000-regelstop, meer dan 10 werkpakketten, groepsgrootte hoogstens 3, vervolgmodus, agentType Neo/Neo-diep per pad incl. fixrondes ci, controle en basis, een geldige `vanaf_wp`, `diep_nodig` van Neo-diep zelf bij standaard en oordeel; CHG-226: `basisbranch`, `slice`, `key`, `gates` en `gates_snel` ontbreken of ongeldig, en de gates, key, basisbranch en slice-id letterlijk in de opdrachten). Dit bewijst de besturing, niet de prompts.

## Omgeving en volgorde van de controle

- De hoofdworktree heeft een `.devloop`-map (gate-runner eist hem; de gate-agent maakt hem aan, hij staat in `.gitignore`).
- De allowlist heet `allowlist-<projectnaam>.json` (gate-runner koppelt de naam aan het project); geef het pad mee in `args.allowlist`. De hoofdsessie leest er de gates uit en geeft ze mee als `args.gates` en `args.gates_snel`; zonder `gates_snel` en `gates_volledig` geen run.
- De secrets-poort komt uit `secret_scan` van de allowlist (in `args.gates`); geen `secret_scan` = geen secrets-gate (de hoofdsessie meldt dat vóór de run). Een commando buiten `exact` weigert gate-runner.
- **Gate-proef:** vóór rood en bouw draaien de gates één keer op de basis. INFRA of rood stopt de run daar (`stap: 'gate-proef'`), voordat een dure agent start.
- **Controle:** gates en guard draaien eerst; de AC-verificatie (Trace, Sonnet medium, per groep) pas als de gates GROEN zijn en de guard geen afzwakking meldt.
- **INFRA in de controle:** direct stoppen. Alleen een time-out krijgt één herhaling.

## Nog niet
- Het maximum van 3 Trace-agents per machine (vraag 88) geldt per run; bij twee slices tegelijk is het niet bewaakt.
- CI-wachten en review-poll met uren `--max` in één agent-Bash zijn niet geprobeerd (Bash-limiet); het model wil een werkmiddel met merkteken.
- `fout_soort` volgt de uitkomst van review-poll (`tijd_op` en `infra` gaan direct naar REVIEW_ONVOLLEDIG); een `too_big` met meer dan 12 delen gaat naar REVIEW_ONVOLLEDIG vóór het nieuwe verzoek.

- **Review-poll (aparte doorvoerstap, PRP-257, PRP-260):** is in staging aangepast (startmarker, geen grens 1..12) maar nog niet geïnstalleerd; Sentinel zet de startmarker nog niet. Tussenoplossing: de prompt geeft `--max` mee (seconden: 180 min rij + setup + verwachte duur voor 2× de schatting K + 15 min), met een prompt-instructie om na de startmarker de verwachte duur + 15 min te wachten. Na installatie van review-poll en de Sentinel-wijziging: `--max` en de 12-delen-escalatie uit dit script halen. Was TODO: eigen takken in review-poll voor "na de startmarker de verwachte duur + 15 min" en "van verzoek tot startmarker hoogstens 180 min", dan `--max` hier weghalen. Bekende beperking: een `too_big` met meer dan 12 delen kan tot die wijziging niet opnieuw worden aangevraagd (review-poll herkent het commentaar niet) en eindigt dan in `REVIEW_ONVOLLEDIG`. Sentinel (MAX_PARTS_HARD 24, maxParts op de NAS) hoort bij dezelfde doorvoer.
- **Opruimen:** werkmap en lokale branch ruimt de hoofdsessie op (ACT-39.21, worktree-lifecycle); het script verwijdert niets.
- Groepsindeling van de ACs komt van de preflight (`ac_groepen`); zonder indeling is er één groep (dus geen parallelle verificatie). Duur en tokens per groep staan niet in het script (OPEN-245).
- Runtime-ondersteuning van agentType `neo:neo-diep` en alias `opus` in `agent()` is nooit tegen echte agents geprobeerd (ASM-292/293, OPEN-257); de droogtest gebruikt nepagents.
- Het script is nog nooit tegen echte agents, gate-runner of Sentinel gedraaid.
