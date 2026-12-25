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

**Vervolgmodus (ACT-39.22, XS17):** `vervolg: {start:'rood'|'bouw'|'controle'|'basis'|'review', vanaf_wp, red_sha, bestanden, per_ac, antwoorden:[{vraag,antwoord}]}`. `red_sha`, `bestanden` en `per_ac` komen uit `rood_stand` van de vorige uitkomst; zonder `per_ac` wordt er niet doorgebouwd op rood van een later werkpakket. `antwoorden` mag ook zonder `start`, bij de eerste run; hij bevat altijd alle eerdere antwoorden van de slice. Vanaf `bouw` zijn `red_sha` en `bestanden` verplicht. De preflight draait altijd; gate-proef en (vanaf `bouw`) de rode tests worden overgeslagen; `basis` en `review` slaan ook de eerste controle over. `basis` merget `origin/<basisbranch>` in de branch als die voorbij de basis is (conflict = fixronde).

## Stappen en uitkomsten

| Fase | Wat | Stopt met |
|---|---|---|
| Preflight | verzamelt alle problemen in `meldingen` in plaats van te stoppen bij het eerste, met `vragen` als er ook open productvragen zijn; args met patroon, spec op `origin/<basisbranch>`, schone werkmap, branch bestaat, elk pakket uit §11 van de spec met die versie in het manifest op HEAD van de slice-branch (ook bij een vervolgrun; een oude spec zonder §11 geeft alleen een regel in `meldingen`) (kiest geen gates; gate-runner controleert npm-scripts tegen de basis); meer dan 10 werkpakketten blokkeert; geen regelgrens (schatting alleen ter informatie) | `GEBLOKKEERD`, `WACHT_OP_CARLO` (open productvragen) |
| Rood | Trace: per AC een falende test, gecommit; die bestanden liggen vast | `GEBLOKKEERD` als een AC geen test heeft of de tests niet rood zijn |
| Bouw | Neo of Neo-diep volgens de aanpak, Impeccable bij UI, vaste tests alleen-lezen; Neo test tijdens de bouw gericht en draait `args.gates_snel` één keer aan het eind; een fixronde draait ze alleen als er iets gewijzigd is; beide melden `gates_uitslag` | `WACHT_OP_CARLO` bij een productvraag |
| Controle | gate-runner met `args.gates` (incl. de secrets-gate) en afzwakcontrole parallel; daarna AC-verificatie in groepen (samenhang uit de spec, hoogstens 3 Trace-agents tegelijk, sonnet, effort medium, geen eigen testrun; PASS/FAIL/ONZEKER, ONZEKER = FAIL) | na 2 fixrondes `GEBLOKKEERD` |
| PR en CI | slice-PR (draait zelf geen tests; krijgt de uitslagen van de AC-verificatie en de logmap mee), dan CI vóór de reviews: rood of hangend → één herhaling (falende checks opnieuw resp. herstart); flaky wordt gemeld; rood na herhaling = fixronde (binnen de 2), hangt na herstart = `GEBLOKKEERD`; `niet_gestart` (geen job begonnen, bijvoorbeeld betaling of limiet) = direct `GEBLOKKEERD` met de annotatie, zonder herhaling of fixronde; weigeren de rechten `gh run rerun`, dan staat dat in `meldingen` | `GEBLOKKEERD` (stap `ci`) |
| Review | eerst `@ck-sentinel code review`; pas bij approved zonder P0/P1 daarna `security review`, elk los (`parts=` in het eerste verzoek alleen boven 10 delen) | zie onder |
| Klaar | code en security approved op dezelfde head, CI groen | `KLAAR_VOOR_CARLO` |

**Retourstatussen:** `KLAAR_VOOR_CARLO`, `FIX_OF_HERREVIEW` (head weggelopen of CI niet groen), `WACHT_OP_CARLO` (productvraag), `GEBLOKKEERD` (met `stap` en `reden`), `REVIEW_ONVOLLEDIG` (met `reden`, `type`, `melding`; reden `limit`: vervolgrun vanaf de review, anders grijpt Carlo in).

**Route per fout van Sentinel (XS19):** timeout, restart, invalid of incomplete zonder oorzaak → één nieuw verzoek (zelfde type en head); `too_big` → één nieuw verzoek met `parts=` uit de marker, nooit lager dan het eerder gevraagde; `limit` → `REVIEW_ONVOLLEDIG` (reden `limit`); `refusal`, `closed`, `tijd_op`, `infra`, onbekende fout of een tweede mislukking (ook tweede `too_big`, met de melding van Sentinel) → `REVIEW_ONVOLLEDIG` met die reden. Een P0/P1 gaat nooit door, ook niet bij approved: fixronde, dan opnieuw vanaf de codereview.

**Reviewdelen (B-212, geen maximum):** het script rekent `parts = ceil(regels / 300)`; de PR-agent geeft alleen de regels. Sentinel deelt per bestand en kwam op 330 tot 338 regels per deel, vandaar 300. Boven 10 delen (de standaard van Sentinel) gaat `parts=<n>` mee in het eerste verzoek. Het hoogste gevraagde aantal blijft gelden voor elk later verzoek in dezelfde run.

**Alle bevindingen:** Sentinel zet hoogstens 30 bevindingen inline en de rest in de reviewtekst; zijn marker telt ze alle. De reviewagent geeft `verwacht` en `verwacht_hoog` (P0 en P1) uit die telling. Klopt de lijst niet, dan haalt één leesagent (`bevindingen-<type>`) ze opnieuw uit de geplaatste review. Ontbreekt daarna nog een P0 of P1: `REVIEW_ONVOLLEDIG` (reden `bevindingen_onvolledig`); ontbreekt iets anders, dan staat het in `bevindingen_onvolledig`, bijvoorbeeld `["security: 3 van 38"]`. Sentinel laat bij een te lange review zelf bevindingen weg ("finding(s) not shown"); die blijven ontbreken.

**Afzwakcontrole:** `afzwak-feiten.py` (map `../afzwak-feiten/`) verzamelt feiten; de guard oordeelt over elk feit (`geen`, `aanvaard`, `afgezwakt`) en leest zelf de diff voor `extra`. Het script beslist:
- ontbreekt een feit, klopt het aantal niet of faalt het hulpmiddel: één nieuwe poging, daarna `GEBLOKKEERD`;
- `aanvaard` telt alleen met als bron `spec §9: …`, `spec §11: …` of `antwoord: <citaat>`; het citaat (minstens 10 tekens) moet letterlijk in `antwoord` van een item in `vervolg.antwoorden` staan. Anders is het een punt voor Carlo;
- een wijziging aan een vast testbestand kan niet `geen` zijn;
- `afgezwakt` en `herstelbaar` gaat naar de fixronde. Blijft alleen `mens` over, dan `WACHT_OP_CARLO` met alle punten in `vragen` en `afwijkingen`, zonder Neo-diep. Verder met `vervolg.start: 'controle'`.

Wat aanvaard is staat in `aanvaarde_afwijkingen`. De basis voor de feiten is `git merge-base origin/<basisbranch> HEAD`, zodat wijzigingen uit een merge van de basisbranch niet meetellen. `args.bin` (alleen voor de proef) wijst een andere map voor `afzwak-feiten.py` aan; de andere hulpmiddelen blijven `~/.config/devloop/bin`.

**Aanpak per werkpakket:** de spec geeft elk werkpakket `standaard` of `oordeel`. `standaard` bouwt Neo (`neo:neo`), `oordeel` Neo-diep (`neo:neo-diep`, Opus high); alle fixrondes draaien op Neo-diep. Ontbreekt de aanpak of is ze ongeldig, of is `vanaf_wp` geen werkpakket uit de spec, dan `GEBLOKKEERD` (stap `preflight`).

**Doorbouwen:** Trace legt per AC `groen_na` vast (het laatste werkpakket dat eraan bijdraagt). De bouwer meldt in `rood` elke test die nog rood is, met oorzaak `eigen` of `later_wp`. Levert hij `ok=false` met commits en is elk rood punt `later_wp` met een `groen_na` na het huidige werkpakket, dan gaat de bouw door. Elk ander `ok=false` en elk `eigen` punt (ook bij `ok=true`) is `GEBLOKKEERD`. Wat open bleef staat in `open_punten` met `bevestigd`. De controle na het laatste werkpakket eist alles groen.

**Rood_stand:** elke uitkomst na de stap Rood heeft `rood_stand: {red_sha, bestanden, per_ac}` voor de vervolgrun.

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

`node test-slice-build.mjs`: droogtest van de besturing met nepagents (happy path, afzwakken, ONZEKER, volgorde CI → codereview → securityreview, rode en flaky CI, hangende CI, fouten van Sentinel, too_big, geen 2000-regelstop, meer dan 10 werkpakketten, groepsgrootte hoogstens 3, vervolgmodus, agentType Neo/Neo-diep per pad incl. fixrondes ci, controle en basis, een geldige `vanaf_wp`, `diep_nodig` van Neo-diep zelf bij standaard en oordeel; CHG-226: `basisbranch`, `slice`, `key`, `gates` en `gates_snel` ontbreken of ongeldig, en de gates, key, basisbranch en slice-id letterlijk in de opdrachten; sneller A, B, C, E, G, H en I: elk een eigen blok onderaan de test). Dit bewijst de besturing, niet de prompts.

## Omgeving en volgorde van de controle

- De hoofdworktree heeft een `.devloop`-map (gate-runner eist hem; de gate-agent maakt hem aan, hij staat in `.gitignore`).
- De allowlist heet `allowlist-<projectnaam>.json` (gate-runner koppelt de naam aan het project); geef het pad mee in `args.allowlist`. De hoofdsessie leest er de gates uit en geeft ze mee als `args.gates` en `args.gates_snel`; zonder `gates_snel` en `gates_volledig` geen run.
- De secrets-poort komt uit `secret_scan` van de allowlist (in `args.gates`); geen `secret_scan` = geen secrets-gate (de hoofdsessie meldt dat vóór de run). Een commando buiten `exact` weigert gate-runner.
- **Gate-proef:** vóór rood en bouw draaien de gates één keer op de basis. INFRA of rood stopt de run daar (`stap: 'gate-proef'`), voordat een dure agent start.
- **Controle:** gates en guard draaien eerst; de AC-verificatie (Trace, Sonnet medium, per groep) pas als de gates GROEN zijn en de guard geen afzwakking meldt.
- **INFRA in de controle:** direct stoppen. Alleen een time-out krijgt één herhaling.

## Nog niet
- Het maximum van 3 Trace-agents per machine (vraag 88) geldt per run; bij twee slices tegelijk is het niet bewaakt.
- **Wachten:** review-poll en `gh pr checks --watch` draaien in de voorgrond met `timeout 590` (tooltimeout 600000 ms); bij exit 124 herhaalt de agent hetzelfde commando, bij CI hoogstens 3 keer (30 minuten). Elke herhaling van review-poll begint zonder geheugen: verdwijnt 👀 tussen twee aanroepen zonder uitkomst, dan komt dat als `geen_eyes` terug in plaats van `eyes_weg`, en na een nieuw verzoek pas als de tijd op is.
- `fout_soort` volgt de uitkomst van review-poll (`tijd_op` en `infra` gaan direct naar REVIEW_ONVOLLEDIG).

- **Review-poll:** de geïnstalleerde versie kent de startmarker en elk aantal delen (hoogstens 4 cijfers); `--max` begrenst alleen nog de tijd tot de startmarker.
- **Opruimen:** werkmap en lokale branch ruimt de hoofdsessie op (ACT-39.21, worktree-lifecycle); het script verwijdert niets.
- Groepsindeling van de ACs komt van de preflight (`ac_groepen`); zonder indeling is er één groep (dus geen parallelle verificatie). Duur en tokens per groep staan niet in het script (OPEN-245).
- Runtime-ondersteuning van agentType `neo:neo-diep` en alias `opus` in `agent()` is nooit tegen echte agents geprobeerd (ASM-292/293, OPEN-257); de droogtest gebruikt nepagents.
- Het script is nog nooit tegen echte agents, gate-runner of Sentinel gedraaid.
