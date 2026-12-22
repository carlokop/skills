---
feature: sentinel-s1-s2-s7
type: code
ronde: 2 (herreview)
besluit: GOEDGEKEURD
bereik: e5098b331a1292118821e6441f5fef8409caec220e5e83136c4d1ca6747a9149..c565f9726f0ae1eb00ad4c56bebe307c30a29fcb4c48f00eb56ddd86ef8ec0ca (herstel: b1ab4dcef34ba089e42133c589533d276ef9d58fa5cbfe7d2da0aae6877fd1f1..c565f97)
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen GitHub-run; vitest, typecheck, lint en test:security lokaal zonder secrets geslaagd)
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles: []
---

# Review Sentinel S1, S2, S7 (branch feature/s1-s2-s7)

De kop hierboven geeft de stand na ronde 2. Ronde 1 (besluit OPMERKINGEN, hoogste P2) staat hieronder ongewijzigd, ronde 2 aan het eind.

# Ronde 1

## Besluit
**OPMERKINGEN.** Geen P0/P1. Eén P2 (de 5-minutengrens voor setup is geen echte grens, dus het tijdbudget van 171 min is niet gegarandeerd) en twee specvragen. Niets blokkeert technisch, maar de specvragen vragen eerst een besluit van de aanroeper.

## Gereviewd bereik
`e5098b331a1292118821e6441f5fef8409caec220e5e83136c4d1ca6747a9149..b1ab4dcef34ba089e42133c589533d276ef9d58fa5cbfe7d2da0aae6877fd1f1`. De basis kwam van de aanroeper. 3 commits: a1d923f (S1), aab3939 (S2), b1ab4dc (S7). 21 bestanden, +900/−91.

## Methode
- Codereview met de drie assen (Standards, Spec, Security), na elkaar door mij uitgevoerd. `code-review-and-quality` is als checklist gebruikt.
- Norm: ADR-007 "Voorstel voor Sentinel", punten S1, S2 en S7, plus de aanvullingen van Carlo. Consument: `review-poll.py`.
- Hulpcontroles:
  - secrets: gitleaks over 3 commits en een grep per commit;
  - dependencies: geen wijzigingen, `npm audit` als controle op de bestaande stand;
  - RLS: niet van toepassing (Sentinel is geen multi-tenant app met RLS);
  - design-drift: tegen ADR-007 en de ADR's in de Sentinel-repo.
- Eigen experimenten (alles in de scratchpad, de repo is niet gewijzigd):
  - fuzz op `planParts` (3000 gevallen) om weggevallen of dubbele hunks te vinden;
  - brute-force vergelijking van de indeling (15151 gevallen);
  - `splitPatch` op een echte `git diff` met spaties, ñ, een tab in de naam, rename, binair bestand, modewijziging, typechange en "No newline";
  - 23 mutaties op de nieuwe logica;
  - echte Sentinel-markers door `lees_marker`/`soort`/`controleer_verzoek` van review-poll gehaald.

## Samenvatting
- De indeling is correct. De fuzz vond geen weggevallen of dubbele hunk. De roundtrip op een echte diff is exact, en het aantal regels uit de patch is gelijk aan numstat (615 = 615).
- De markers sluiten aan op review-poll: uitkomst (met tellingen en parts), `too_big`, `restart` en skip worden goed geclassificeerd. Een vervalste marker in de samenvatting wordt geneutraliseerd door `sanitize`.
- De DB-migratie is veilig: een nullable `ADD COLUMN`, idempotent via `table_info`, en getest op een oude database. De parts-override zit achter dezelfde allowlist als elk ander commando. maxParts wordt getoetst op het werkelijke aantal delen K. Een time-out in een blok wordt een limitation en zet het verdict op `changes`. Alleen een setup-time-out is een jobfout.
- Prompt-injectie via `parts.json` voegt geen nieuwe vertrouwensgrens toe:
  - de samenvattingen komen van dezelfde PR-auteur;
  - ze zijn gemarkeerd als UNTRUSTED;
  - het verdict volgt uit de vereniging van alle bevindingen;
  - de integratiepass kan eerdere bevindingen dus niet wegnemen.
  Wel kan inhoud uit één deel via de samenvatting de integratiepass sturen (alleen informatief).
- Bestandsnamen geven geen injectie:
  - git draait via `execFile`, zonder shell;
  - er worden alleen vaste bestandsnamen geschreven;
  - namen staan alleen in JSON of komen via `safePath` in de tekst;
  - gequote paden (tab, `"`) krijgen een cosmetisch pad `"b/..."`. Dezelfde quoting gold al voor `--name-only`.
- Een bestaande config met `maxFiles`/`jobTimeoutMs` is acceptabel:
  - `ci-deploy.sh` doet `git checkout --force` van de tag, dus `config/AGENTS.md` gaat mee met de code;
  - met een eigen afwijkende config faalt de start direct met "AGENTS.md: limits.maxFiles is unknown";
  - die melding staat in `docker logs`, en het deployscript toont die logs als de healthcheck faalt;
  - dat past bij het bestaande fail-closed-beleid voor limits. Optioneel: noem in de melding wat de sleutel vervangt.

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P2] De setup-deadline is geen grens: het tijdbudget kan uitlopen** (`src/review/job.ts:86`, `:103`, `:141`, `:166`)
- Probleem: `setupEnd` wordt alleen tussen de stappen gecontroleerd. Elke git-aanroep heeft zijn eigen time-out van 120 s (`checkout.ts:19`).
  - Tussen de controles op r.103 en r.141 zitten tot 5 git-aanroepen: `--is-ancestor`, 2× `--name-only`, `--numstat` en `diff`.
  - Tussen r.141 en r.166 zitten `log`, `log -p`, de dependencies-diff, `ls-tree` en een `git show` per norm-bestand.
  - Door de partial clone (`--filter=blob:none`) halen numstat, diff, `log -p` en `show` de blobs pas op dat moment over het netwerk op. Juist daar zit de traagheid.
- Impact: de setup kan ruim meer dan 5 min duren (theoretisch meer dan 20 min) voordat `inSetup()` gooit. Bij K=12 laat het budget van 5+10+13×12 = 171 min maar 9 min over tot de grens van 180 min in review-poll. Loopt het uit, dan krijgt review-poll `tijd_op` (GOV-37) terwijl Sentinel later toch nog een review plaatst.
- Trigger: een trage blob-fetch bij een grote PR.
- Aanbeveling: geef git-aanroepen tijdens de setup een time-out van `min(120 s, setupEnd − nu)`, bijvoorbeeld met een `timeoutMs` per aanroep, plus een test met een trage git en een setup-limiet onder 120 s.
- Status: sterk onderbouwd, niet gereproduceerd.

**[P3] De indeling maakt delen onder 200 regels met meerdere hunks, ook als een indeling binnen de grenzen bestaat** (`src/review/parts.ts:133`, de bewering in r.4-5)
- Probleem: de straf `UNDER_MIN` geldt ook voor delen die uit één hunk bestaan, en die mogen juist afwijken. De DP minimaliseert daardoor het totale tekort in plaats van de regel af te dwingen.
- Bewijs: hunks 75, 357, 75, 50, 346 worden ingedeeld als [75][357][125][346]. Het deel van 125 heeft 2 hunks. [75][357][75][396] voldoet wel aan de regel.
- De brute-force vond dit in 2536 van de 15151 willekeurige gevallen.
- Met `(s < minL && i - j > 1 ? …)` worden het 0 van de 15151. De bestaande tests heb ik daarmee niet gedraaid.
- Impact: geen inhoud valt weg en K blijft gelijk, maar de ADR-regel "afwijken alleen met één hunk" en de commentaarregel kloppen niet.
- Status: geverifieerd.

**[P3] Twee gedragingen zonder test (gevonden met mutaties)** (`src/review/job.ts:224`, `src/review/parts.ts:101`)
- Als de integratiepass de hele diff krijgt in plaats van alleen de gedeelde bestanden, blijven alle 238 tests groen.
- Ook als `atoms[0].items.unshift(...lead)` wordt verwijderd, blijven ze groen. Bestanden zonder gewijzigde regels die vooraan sorteren (binair, rename of modewijziging) vallen dan uit elk deel.
- De code is nu correct: de fuzz en de echte diff tonen dat.
- Aanbeveling: een test met een binair bestand dat als eerste sorteert, en een assertie op de inhoud van `diff.patch` in de integratiepass.
- De andere 21 mutaties werden door de tests gevangen: tests op de mock alleen zijn het niet.

**[P3] De restart-marker gebruikt de huidige head, niet de gereviewde** (`src/server.ts:53`)
- `getPull` bij het opstarten geeft de head van nu. Is er tijdens de job gepusht, dan negeert review-poll de marker stil: `soort` geeft None voor een andere sha. Zonder marker zou review-poll de melding juist als fout tellen.
- Zeldzaam, want de loop pusht niet terwijl hij wacht. Oplossing: het reviewed sha in de job opslaan (past bij S9).

**[P3] De verzoekregel accepteert meer of minder dan Sentinel**
- review-poll (`review-poll.py:228`) accepteert `parts=\d+`, dus ook `parts=13` en `parts=007`. Sentinel weigert die als ongeldig met een antwoord zonder marker, en review-poll telt dat als `fout` (zonder_marker), daarna nog één verzoek en dan GOV-37. Dat werkt, maar via de omweg.
- Omgekeerd accepteert Sentinel ook `code-review`, `codereview` en hoofdletters, terwijl review-poll alleen exact `@<slug> code review` accepteert. Dat is veilig, want de loop schrijft de regel zelf.
- Advies: maak in review-poll `parts=(?:[1-9]|1[0-2])` van het patroon.
- Beide geverifieerd door de echte functies te draaien.

**[P3] De limits worden niet getoetst aan de bovengrens van 180 min** (`src/config/agents.ts`)
- `maxParts`, `partTimeoutMs`, `rangeTimeoutMs` en `setupTimeoutMs` zijn vrije positieve gehele getallen, en `config/AGENTS.md` beheert de operator.
- Bijvoorbeeld `maxParts: 20` geeft een job van meer dan 180 min. Overweeg een opstartcontrole: 5 + 10 + (max(maxParts, 12) + 1) × 12 ≤ 180.

**[P3] Verouderde documentatie** (`docs/plan.md:27`)
- Er staat nog "timeout 15 min … diff limit 1 MB / 300 files".

## Ontwerpvragen
1. **Wachtrijmarge bij `parts=12`.** De job duurt tot 171 min. De bovengrens van review-poll is 180 min vanaf het eerste verzoek. Bij CONCURRENCY=1 is 9 min wachtrij genoeg om `tijd_op` te krijgen (ADR-007 ging uit van 147 min plus 33 min marge bij K=10). Opties:
   - accepteren (GOV-37 vangt het op);
   - de review-poll-grens laten afhangen van `parts`;
   - de override maximaal 10 maken;
   - `partTimeoutMs` verlagen bij K > 10.

## Specvragen
1. **`too_big` via de bytesgrens.** Volgens Carlo's aanvulling bevat de `too_big`-marker `lines=N;parts=K`. De twee too_big-paden via bytes (64 MB-buffer op `job.ts:138`, maxDiffBytes per deel op `job.ts:146`) zetten alleen `error=too_big;type;sha`. review-poll leest `lines`/`parts` niet, dus er is geen functionele impact.
   - Geldt de eis voor alle too_big-paden? `changed` is dan al bekend, en K ook in het geval per deel.
2. **S2-markers voor antwoorden van de webhook.** `decide.ts:44-45` (ongeldig commando, PR al dicht bij ontvangst) antwoordt met "Sentinel: …" zonder marker, omdat daar geen head-sha bekend is. ADR-007 S2 noemt `invalid` en `closed` als codes. In de job hebben ze de marker wel.
   - Is "geen marker, review-poll valt terug op zonder_marker = fout" zo bedoeld?

## Verificatie
| Controle | Uitslag |
|---|---|
| `npx vitest run` | geslaagd: 19 bestanden, 238 tests, exit 0 |
| `npm run typecheck` | geslaagd, exit 0 |
| `npm run lint` | geslaagd: 0 fouten, 20 warnings (`no-explicit-any`), exit 0 |
| `npm run test:security` | geslaagd: 9 bestanden, 113 tests, exit 0 |
| `tsc -p tsconfig.build.json --noEmit` (de CI-build zonder schrijven naar `dist/`) | geslaagd |
| `npm audit --omit=dev --audit-level=high` | 0 kwetsbaarheden. Geen dependencywijzigingen in het bereik |
| gitleaks over e5098b3..b1ab4dc (3 commits) en grep per commit | geen vondsten |
| fuzz `planParts` (3000) | 0 hunks weggevallen of dubbel; som van de regels klopt altijd |
| brute-force indeling (15151) | 2536 afwijkingen van de 200-regel (P3); 0 met de voorgestelde fix |
| mutatietest (23 mutaties) | 21 gevangen, 2 overleefd (P3) |
| markers door review-poll | uitkomst, too_big, restart en skip goed geclassificeerd |

Alles draaide met `env -i` (alleen PATH en een lege HOME), dus zonder secrets.

## Beperkingen
- Geen GitHub-CI-run gezien: de branch is niet via een PR bekeken en er is niets op GitHub gedaan. De CI-stappen zijn lokaal nagedaan, behalve `docker build` en CodeQL.
- Geen echte Claude-run en geen echte productiedatabase: de migratie is alleen beoordeeld met de test op een oude-schema-database en door de code te lezen.
- De setup-overschrijding (P2) is afgeleid uit de code, niet gemeten.

# Herreview ronde 2

## Besluit
**GOEDGEKEURD.** Bereik van het herstel: `b1ab4dc..c565f97`, 1 commit, met waar nodig het geheel `e5098b3..c565f97` erbij. Geen P0, P1 of P2 meer open. De drie open punten zijn P3 (ontbrekende tests) en blokkeren niet.

Goedgekeurde commits: a1d923f (S1 outcome marker), aab3939 (S2 error/skip markers), b1ab4dc (S7 review in parts), c565f97 (fix: setup deadline, parts rule, restart sha, limit checks).

Buiten deze review gelaten, omdat het al besloten is: specvraag 2 (antwoorden van de webhook zonder marker blijven zo, besluit van de hoofdsessie), de aanpassing van de verzoekregel in review-poll (staat op een aparte lijst) en de wachtrijmarge van 9 min (Carlo heeft al gekozen voor 12 delen met dat risico).

## Ronde-1-bevindingen opnieuw beoordeeld
| Ronde 1 | Status | Onderbouwing |
|---|---|---|
| P2 setup-deadline | opgelost | `Git.deadline = setupEnd` (`job.ts:102`). Elke aanroep krijgt `min(120 s, resterende tijd)`. Is de deadline al voorbij, dan gooit de aanroep meteen een `TimeoutError`. Een fout die na de deadline optreedt, wordt ook een `TimeoutError`. Na de laatste `inSetup()` (r.169) volgen geen git-aanroepen meer, dus de deadline raakt geen latere fase. Mutaties op de deadline-toewijzing, `Math.min` en de controle in de catch worden gevangen. |
| P3 regel 200-400 | opgelost | `UNDER_MIN = 1e6` (meerdere hunks), `UNDER_SINGLE = 8` (één hunk). Mijn brute-force met meerdere bestanden (15151 gevallen) geeft nu 0 schendingen van de ADR-regel "afwijken alleen met één hunk" (was 2536). Fuzz (3000 gevallen): 0 hunks weggevallen of dubbel. Echte diff: roundtrip exact. Zie de kanttekening hieronder. |
| P3 twee ontbrekende tests | opgelost | Er is een test voor een binair bestand dat als eerste sorteert, en een test op de inhoud van `diff.patch` en `parts.json` in de integratiepass. |
| P3 restart-sha | opgelost | `head_sha` wordt via `onHead` opgeslagen direct na `getPull`. Bij een herstart gaat de marker mee met de opgeslagen sha. Zonder sha gaat platte tekst uit en wordt `getPull` niet meer aangeroepen. |
| P3 limits tegen 180 min | opgelost | Bij het laden geldt `maxParts ≤ 12` en `setup + range + 13 × part ≤ 180 min`. De standaardwaarden geven 171 min en worden geaccepteerd. |
| Specvraag 1 too_big via bytes | opgelost | Beide paden geven nu `lines`/`parts`: de 64 MB-buffer met `neededParts(changed)` en een deel boven maxDiffBytes met de werkelijke K. Getest (`lines=2;parts=1`, `lines=900;parts=3`). |
| P3 docs/plan.md | opgelost | |

**Kanttekening bij de regel:** de strikte regel wordt nu altijd gehaald zodra een indeling binnen de regel met hetzelfde aantal delen bestaat. Een deel van één hunk onder 200 regels blijft mogelijk als dat goedkoper is dan een bestand op een hunkgrens knippen (8 per ontbrekende regel tegen 300 per knip in een bestand; bijvoorbeeld 170 regels is 240 < 300). Dat is binnen de ADR-regel. De straf van 8 per regel is wel nodig: alleen `i - j > 1` zou de bestaande test 250,100+150 breken, omdat dan [350][150] met 0 straf wint. Dat de waarde 1e6 nodig is, wordt niet getest: de suite blijft groen met 1000. 1e6 is wel de veilige keuze. Geen bevinding.

## Aandachtspunten van de aanroeper
- **Migratie `head_sha`:**
  - vanaf de originele database (zonder `parts` en zonder `head_sha`) zelf nagedaan met een losse database: beide kolommen worden toegevoegd, de lopende job komt terug met `parts: null, headSha: null`, en een tweede start werkt;
  - vanaf een database met alleen `parts` is er een test (`queue.test.ts`, "adds head_sha…");
  - beide kolommen zijn nullable `ADD COLUMN`s die per kolom alleen worden toegevoegd als ze ontbreken.
- **Kan een gewone gitfout via `Git.ok()`/`normFiles` nu de job breken?** Nee. `Git.git` gooit alleen een `TimeoutError` als de deadline echt voorbij is (de controle vooraf en de controle in de catch gebruiken allebei `Date.now() >= deadline`). `ok()` en `normFiles` gooien alleen die `TimeoutError` door. Andere fouten geven nog steeds `false` of worden overgeslagen. Bewijs: maakt een mutatie elke fout in `normFiles` fataal, dan falen 23 tests.
- **Aangepaste bestaande tests:**
  - "ends an oversized diff" is strenger geworden;
  - de startup-test in `server.test.ts` toetst nu twee jobs en ook dat `getPull` niet meer wordt aangeroepen (de weggehaalde `waitFor` hoort bij het oude asynchrone pad);
  - in de testbestanden van parts, queue en config zijn alleen tests toegevoegd;
  - het oude gedrag is nergens losgelaten.

## Nieuwe bevindingen (alle P3, niet blokkerend)
**[P3] Drie nieuwe paden zonder test (mutaties overleefden)**
- `Git.ok()` met `catch (e) { throw e; }`, dus elke gitfout fataal: de suite blijft groen. Er is geen test dat `ok()` bij een gewone fout vóór de deadline `false` geeft (`checkout.ts`, `ok`). In de job-test geeft `--is-ancestor` altijd succes.
- `normFiles` dat een `TimeoutError` inslikt: de suite blijft groen. De impact is klein, want `inSetup()` op r.169 vangt de deadline direct daarna.
- De koppeling `onHead: (id, sha) => store.setHead(id, sha)` in `server.ts` weghalen: de suite blijft groen, omdat `server.test.ts` `runJob` mockt. Ontbreekt de koppeling, dan zijn restart-meldingen altijd zonder marker. review-poll ziet dat als fout zonder marker, dus het gedrag gaat achteruit maar breekt niet.
- Aanbeveling: drie kleine tests.

De controle vooraf `left <= 0` in `Git.git` is overbodig (met een negatieve time-out gooit Node `ERR_OUT_OF_RANGE`, en de catch maakt daar een `TimeoutError` van). Dat is onschuldig.

## Verificatie ronde 2 (HEAD c565f97, werkboom schoon)
| Controle | Uitslag |
|---|---|
| `npx vitest run` | geslaagd: 250 tests, exit 0 |
| `npm run typecheck` | geslaagd, exit 0 |
| `npm run lint` | geslaagd: 0 fouten, 20 warnings (zelfde aantal als in ronde 1), exit 0 |
| `npm run test:security` | geslaagd: 115 tests, exit 0 |
| gitleaks b1ab4dc..c565f97 | geen vondsten |
| dependencies | ongewijzigd in c565f97 |
| brute-force indeling (15151) / fuzz (3000) / echte diff | 0 schendingen / 0 hunks weggevallen of dubbel / roundtrip exact |
| migratie vanaf de originele database (losse database) | geslaagd |
| mutaties (17) | 13 gevangen; 4 overleefd (3 als P3 hierboven, 1 overbodige guard) |

Alles draaide met `env -i`, dus zonder secrets.

## Beperkingen ronde 2
Geen GitHub-CI, geen `docker build`, geen echte Claude-run en geen productiedatabase. De migratie is getest op een losse database.
