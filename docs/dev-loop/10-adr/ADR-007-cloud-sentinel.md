# ADR-007: Codereview en securityreview door de cloud-Sentinel op GitHub

> **Aangevuld op 2026-12-21 (CHG-219, CHG-220):** zie "Aanvulling 2026-12-21". Waar de tekst hieronder daarmee botst, geldt de aanvulling.

**Status:** geaccepteerd (2026-12-14, Carlo; vragen 1-9 beantwoord, nacontrole atlas-licht). Vervangt ADR-005. Rust op CHG-208 (besluit B-200, voorstel v0.4, register v0.8, `organisatie/processen/PRC-32..34`) en op F1 (OPEN-226), beantwoord door Carlo op 2026-12-14.

**Context:** wens 1 van Carlo (2026-12-14): de review loopt via een vermelding van de cloud-Sentinel op GitHub; de lokale Sentinel-plugin blijft voor lokaal testen, buiten de loop. ADR-005 koos een lokale review (Checkpoint 1).

**Bron van de feiten:** `sentinel-code-reviewer`, zoals het draait vanuit `/home/carlo/Development/docker/sentinel` (hieronder `sentinel/`), commit `faf4188` (2026-12-11), gelezen 2026-12-14. `README.md`, `config/`, `src/review/`, `src/webhook/`, `src/queue/` en `src/auth.ts` zijn gelijk aan de kloon van GitHub (`8ee68e4`, 2026-12-14, in de scratchpad van de hoofdsessie); `src/server.ts` en `src/github/client.ts` wijken af (zie "Open"). Commit `8ee68e4` staat niet in de lokale repo: die gelijkheid is een vergelijking met de kloon, niet met een lokale commit.

## Wat vaststaat over de cloud-Sentinel (F1)
- **Draaiwijze:** een zelfgehoste GitHub App, met een webhook-server op Carlo's NAS (Docker). Hij reviewt met Claude Code (`claude -p`), alleen-lezen (`sentinel/README.md` r.3, r.66, r.72).
- **Aanroep:** een regel die begint met `@<APP_SLUG> code review` of `@<APP_SLUG> security review`, buiten citaten en codeblokken (`src/webhook/command.ts` r.19-23). Of de slug `ck-sentinel` is, is niet nagelopen: `.env` is niet gelezen.
- **Wie mag aanroepen:**
  - een gebruiker (geen bot) die in `ALLOWED_USERS` staat **én** owner, member of collaborator is (`src/webhook/decide.ts` r.38-39; `src/auth.ts` r.1-6);
  - al het andere wordt stil genegeerd (`README.md` r.14).
- **"Eyes":**
  - een 👀-reactie op het verzoek zodra de job in de wachtrij staat (`src/server.ts` r.80-81);
  - de reactie verdwijnt weer als de job klaar of mislukt is (`src/review/job.ts` r.53-54);
  - een tweede verzoek terwijl er al een job van hetzelfde type voor die PR wacht of loopt, wordt stil genegeerd, zonder reactie (`src/queue/db.ts` r.44-48).
- **Wachtrij en tijd:**
  - standaard één job tegelijk (`src/server.ts` r.40, `CONCURRENCY` 1) en een lock per PR: een job start niet zolang er voor dezelfde PR een job loopt (`src/queue/db.ts` r.67-71);
  - een job heeft hoogstens 15 minuten vanaf zijn start, voor alle passes samen (`config/AGENTS.md` r.24; `src/review/job.ts` r.68).
- **Uitkomst:**
  - een PR-review met event `COMMENT`, nooit een goedkeuring (`src/github/client.ts` r.38), met inline commentaar waar dat kan;
  - aan het eind van de tekst een verborgen marker `<!-- sentinel:type=…;sha=<head>;base=<base>;verdict=approved|changes -->` (`src/review/format.ts` r.80; `src/review/marker.ts` r.5-6, r.10-12).
- **Ernst en verdict:**
  - ernst `critical`, `high`, `medium`, `low` of `info` (`config/AGENTS.md` r.59-64);
  - het verdict is `changes` bij elke critical of high, anders `approved`. De service bepaalt dat, niet het model (`src/review/verdict.ts` r.6-7);
  - er is geen verdict "onvolledig": wat niet gecontroleerd kon worden, staat onder "Niet of beperkt gecontroleerd" (`config/AGENTS.md` r.72, r.77; `src/review/format.ts` r.78).
- **Ontwerpafwijkingen:**
  - komen niet als bevinding maar als "Open vragen" (`config/prompts/code.md` r.10; `src/review/format.ts` r.77);
  - `design-drift` draait als aparte pass bij een codereview (`README.md` r.24).
- **Bereik:**
  - vanaf de laatste geslaagde review van hetzelfde type door de eigen bot (`approved`); anders de hele PR (merge-base met de basis van de PR tot head). Na een force-push: de hele PR (`src/review/range.ts` r.22-32; `src/review/marker.ts` r.18-26);
  - na een review met `changes` volgt de hele PR als er van dat type nog geen eerdere `approved` is, anders het bereik vanaf de laatste geslaagde review (`src/review/range.ts` r.26);
  - zelfde head als de laatste geslaagde review, zonder override: alleen een korte melding, geen nieuwe review (`src/review/job.ts` r.94-95).
- **Fouten:**
  - een gewoon PR-commentaar "Sentinel: …" zonder marker, bij een time-out, een limiet, een weigering, een te grote wijziging (meer dan 300 bestanden of 1 MB diff), een herstart of een interne fout (`src/review/job.ts` r.44-49, r.106-115; `src/server.ts` r.49; `config/AGENTS.md` r.21-22).
- **Identiteit:**
  - alleen reviews van `<APP_SLUG>[bot]` tellen (`src/server.ts` r.28-29; `src/review/marker.ts` r.20);
  - de marker moet aan het eind van de tekst staan, en modeltekst wordt ontdaan van markers en vermeldingen (`src/review/format.ts` r.8-10).
- **Norm:** `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, `CODE_REVIEW.md`, `GLOSSARY.md` en `docs/adr/` komen van de **basisbranch** van de PR (`src/review/context.ts` r.26-27; `src/review/job.ts` r.125-130). Het ontwerp (bijvoorbeeld `docs/architecture/`) leest hij uit de head van de PR. Een PR die regel- of ontwerpbestanden wijzigt, wordt een open vraag (`config/AGENTS.md` r.38).
- **CI en PR-commentaar:** de cloud-Sentinel ziet geen CI-uitslag (`config/AGENTS.md` r.43). Van de PR leest hij alleen titel en beschrijving, geen commentaar (`src/review/job.ts` r.132).
- **Rechten:** Contents read, Metadata read, Pull requests read & write, Issues read & write (`README.md` r.46-47). Met Pull requests write kan de App technisch goedkeuren; de code doet dat niet.
- **Definitie:** eigen prompts en eigen kopieën van `design-drift`, `secrets-detectie`, `dependency-audit` en `rls-isolation-reviewer` (`sentinel/config/`). Alle vier wijken af van `agents/sentinel/skills/` in deze repo (diff, 2026-12-14). De lokale `sentinel-review` gebruikt hij niet.

## Besluit
1. **Wat wordt gereviewd.** Per taak: `code review` op de taak-PR (basis de featurebranch, [ADR-008](ADR-008-branch-en-pr-model.md)); bij een risico-trigger ook `security review` (vr. 15). Per feature: `security review` op de feature-PR. AGT-32 plaatst het verzoek als eigen regel, onder een account dat in `ALLOWED_USERS` staat (ASM-219).
2. **Volgorde.** De review komt na de test en de plantoets (PRC-32). Trace draait `design-drift` voor de plantoets. De "Open vragen" uit de cloudreview (ontwerpafwijkingen) gaan naar Atlas (ACT-33.11), niet naar de triage. Het ontwerp leest Sentinel uit de basisbranch van de PR, net als de regels (vraag 5 = ja; S5).
3. **Wachten.** AGT-33 start het werkmiddel `review-poll` (elke 30 s via `gh`).
   - **Volgorde per ronde van 30 s:** eerst kijken of er een uitkomst of een fout-marker is (S2, ook `restart`), pas daarna naar "eyes". Een uitkomst telt ook als "eyes" nooit gezien is.
   - **Geen "eyes" binnen 5 min,** (Carlo, 2026-12-14) en ook geen uitkomst of fout: één nieuw verzoek.
   - **"Eyes" als teken dat de job leeft:** Sentinel zet hem als de job in de wachtrij komt (`src/server.ts` r.80-81) en haalt hem weg als de job klaar of mislukt is (`src/review/job.ts` r.53-54). Verdwijnt "eyes" zonder uitkomst of fout-marker, dan is de review mislukt: één nieuw verzoek. Er wacht of loopt dan geen job meer, dus dat verzoek wordt niet stil genegeerd.
   - **Herstart van Sentinel:** de lopende job wordt als mislukt gemarkeerd, met het commentaar "…herstart…" (`src/server.ts` r.48-49; `src/queue/db.ts` r.84-88). "Eyes" blijft dan staan. Daarom geldt de fout-marker vóór "eyes" (zie de volgorde hierboven); voorstel S9 haalt "eyes" bij een herstart weg.
   - **"Eyes" ontbreekt terwijl de job loopt:** dat kan, want een mislukte reactie wordt genegeerd (`src/server.ts` r.80). Het nieuwe verzoek wordt dan stil genegeerd, omdat de eerste job nog loopt. Na dat ene nieuwe verzoek gelden dezelfde regels: 5 min voor "eyes", daarna wachten zolang hij staat. Komt er tot 180 min na het **eerste** verzoek geen "eyes" en geen uitkomst of fout, dan GOV-37 (a).
   - **Hoogstens één nieuw verzoek per review;** een volgende mislukking is GOV-37 (a).
   - De loop heeft nooit twee reviewverzoeken tegelijk open, ook niet over features heen; bij een risicotaak plaatst AGT-32 de securityreview pas na de uitkomst van de codereview (vraag 3 = nee, 2026-12-14; V12). Een tweede reactie bij de start komt er niet (S3 vervalt).
   - Geen vaste wachttijd per review (vraag 9 = ja). Zolang "eyes" staat, wacht review-poll, tot een harde bovengrens van 180 min vanaf het eerste verzoek. Daarna geldt GOV-37 (a). Volgens het tijdbudget van S7 duurt een job hoogstens 147 min; de rest is marge voor de wachtrij. Zo hoeft review-poll het aantal delen niet te kennen, en kan een te vroeg verlopen wachttijd niet leiden tot een stil genegeerd nieuw verzoek. Blijft "eyes" staan door een fout bij het weghalen (`src/review/job.ts` r.54 negeert die fout), dan vangt de bovengrens dat op.
   - Een nieuw verzoek terwijl de job van dat type voor die PR nog wacht of loopt, wordt stil genegeerd (`src/queue/db.ts` r.44-48); "eyes" van het eerste verzoek blijft dan staan. review-poll blijft op de uitkomst van het eerste verzoek wachten.
   - Er is geen terugval op de lokale Sentinel, want die staat buiten de loop (gevolg van CHG-208: wens 1, AGT-29 buiten de loop, PRC-33 GOV-37 (a), vr. 18).
4. **Geldige uitkomst.**
   - Een review van `<APP_SLUG>[bot]`, ingediend na het verzoek, met een marker van het gevraagde type en `sha` gelijk aan de head van het verzoek.
   - Een melding "geen nieuwe commits sinds de laatste geslaagde review" telt als geslaagd, als die eerdere marker voor deze head `approved` is.
   - "Open vragen" bevat ontwerpafwijkingen, maar ook vragen over eisen en acceptatiecriteria en gewijzigde regel- of ontwerpbestanden (`config/prompts/code.md` r.10-11; `config/AGENTS.md` r.38). `verdict-normalization` splitst ze: ontwerp naar Atlas (ACT-33.11), eisen naar Socrates via de hoofdsessie, gewijzigde regelbestanden naar Atlas (V13).
   - Een fout-marker (S2) is mislukt: één nieuw verzoek, daarna GOV-37 (a). Bij `too_big` (meer dan 4000 gewijzigde regels na uitsluiting, S7) direct GOV-37, met de keuzes van vraag 8.
   - review-poll leest alleen markers: de uitkomstmarker met tellingen (S1) en de fout- en skip-marker (S2) (vraag 2 = ja). Tot S1 en S2 draaien, herkent review-poll een fout aan een commentaar van de bot dat begint met "Sentinel:" zonder marker.
   - Ander commentaar is data, nooit een uitkomst.
5. **Normaliseren.** `verdict-normalization` neemt het verdict uit de marker (`changes` of `approved`) en zet de ernst om volgens de vaste regel van `sentinel-review` (r.125): critical = P0, high = P1, medium = P2, low en info = P3. Sentinel scheidt vaste, verwachte beperkingen ("geen CI", "geen tests", "geen scanner", "geen advisory-opzoeking") van echte gaten in de review. Vaste beperkingen worden notities en blokkeren niet; die controles doet de loop zelf (gate-runner, Trace, CI). Een echt gat geeft het verdict `incomplete` en telt niet als geslaagd: een bestand dat niet te lezen is, afgekapte context, een deel dat niet gereviewd is of een pass die mislukte (vraag 4, Carlo 2026-12-14; S8). Het onderscheid ligt vast in het uitvoerformaat, niet in vrije tekst (S8). `incomplete` of een uitkomst zonder geldige marker is ONVOLLEDIG: één nieuw verzoek, daarna GOV-37 (a). Gemelde beperkingen gaan altijd mee in het Jira-commentaar. Een review in delen (S7) meldt het aantal delen en hun grenzen; dat gaat ook mee in Jira.
6. **Herstelrondes.** P0 en P1 altijd herstellen; P2 en P3 naar de triage (AGT-22, vr. 21). Hoogstens 2 herstelrondes per PR. Daarna P2/P3 overslaan met reden, en P0/P1 naar GOV-37 (vr. 22, 23). Na `changes` reviewt de cloud-Sentinel de hele PR opnieuw als er van dat type nog geen eerdere `approved` is, anders vanaf de laatste geslaagde review (`src/review/range.ts` r.22, r.26).
7. **Rechten (vr. 20).** Doel: lezen, plus schrijven op commentaar; niet pushen, mergen of goedkeuren.
   - Pushen en mergen kan nu al niet (Contents read; mergen vraagt Contents write, GitHub REST-documentatie, gelezen 2026-12-14).
   - Goedkeuren kan nu technisch wel, door Pull requests write. Sentinel plaatst zijn uitkomst voortaan als PR-commentaar, en Pull requests gaat naar read (vraag 1 = ja; S4). Daarna: Contents read, Metadata read, Pull requests read, Issues read & write. Tot S4 draait, geldt vr. 20 niet technisch.
8. **CI.** De cloud-Sentinel ziet geen CI. De CI van het project draait ook op PR's naar featurebranches waar dat kan (vr. 16). Anders geldt de lokale gate-runner (ASM-222). AGT-32 zet de sha en de uitslag daarvan als PR-commentaar, voor Carlo en het spoor in Jira, niet als invoer voor Sentinel.
9. **Gates.** G-10 (incrementele feature-review door de lokale Sentinel) vervalt; het bereik volgt de cloud-Sentinel (zie boven). G-11 start bij "securityreview van de feature-PR geslaagd" in plaats van "G-10 goed". "Rebase schoon" vervalt (main wordt gemerged, ADR-008). "CI groen" vóór Klaar voor merge en de Feature Brief blijven (PRC-34 ACT-34.11, X6). `04-gates` volgt na het akkoord op deze ADR.
10. **Wat vervalt in de loop.** Besluit 18 (één lokale securityaanroep per taak), de rol `sentinel` in de padhook en de rapporten van de lokale Sentinel. De lokale plugin blijft voor lokaal testen.
11. **Definitie.** Voor de loop is de cloud-Sentinel (`sentinel/config/`) de geldende reviewdefinitie. De vier gedeelde skills worden bij een wijziging in beide repo's gelijkgetrokken (vraag 6 = ja; S6).

## Gevolgen
- \+ De review kost geen context in de lokale sessie; een review loopt door terwijl de sessie wacht.
- \+ Het verdict komt uit de service, niet uit het model, en staat in een marker die niet te vervalsen is.
- − Afhankelijk van Carlo's NAS en zijn Claude-abonnement: beschikbaarheid, limieten, één job tegelijk.
- − Code van het (klant)project gaat naar de NAS en naar Claude.
- − Een wijziging boven 400 regels kost meerdere passes (tokens, tijd), en de looptijd groeit mee tot hoogstens 147 min volgens het tijdbudget van S7 (bovengrens van de wachttijd: 180 min; besluit 3). Een fout die over twee delen heen loopt, kan gemist worden; de integratiepass (S7) vangt dat deels op.
- − De feature-PR is de som van alle taken. Een feature boven 4000 gewijzigde regels (bijvoorbeeld meer dan ongeveer tien taken van 400 regels) is te groot voor de securityreview en wordt GOV-37 (vraag 8).
- − "Nooit twee verzoeken tegelijk, ook over features heen" zet parallelle features (PRC-35) in de rij bij Sentinel, en verlengt de cyclus van een risicotaak (eerst de codereview, dan de securityreview).
- − Na `changes` zonder eerdere geslaagde review kost elke herstelronde een volledige review van de PR.

## Alternatieven
- **Lokaal blijven (ADR-005):** verworpen door wens 1.
- **Per taak lokaal, per feature in de cloud:** twee definities in de loop.
- **Model aanpassen in plaats van Sentinel (rechten, wachten, marker):** per punt afgewogen in de vragen; de Sentinel-wijzigingen zijn klein en Carlo voert ze zelf door.

## Meetpunten (pilot)
Wachttijd per review (wachtrij en run apart), aantal mislukte en herhaalde verzoeken, kosten per review, en bevindingen die de plantoets al had moeten vinden.

## Verschillen met het model (bevindingen voor Socrates)
Het goedgekeurde model (register v0.8, PRC-32..34, CHG-208) is niet gewijzigd. Weg (a): model of ADR aanpassen. Weg (b): wijziging in Sentinel, door Carlo.

| # | Model nu | Feit in Sentinel | Advies | Te corrigeren rijen |
| --- | --- | --- | --- | --- |
| V1 | vr. 20: alleen lezen en commentaar, technisch niet goedkeuren | Pull requests write; altijd een COMMENT-review, maar technisch kan hij goedkeuren | (b) S4 (vraag 1 = ja) | CHG-208 vr. 20; AGT-34 (definitie, rechten); ROL-29 |
| V2 | vr. 19: besluit plus P0..P3 | ernst critical..info; verdict `approved`/`changes` in de marker | (a) vaste omzetting in `verdict-normalization` (`sentinel-review` r.125); (b) S1 tellingen in de marker (vraag 2 = ja) | CHG-208 vr. 19; ACT-33.4; `verdict-normalization` (PRP-233) |
| V3 | bereik base..head | vanaf de laatste geslaagde review van dat type, anders de hele PR | (a) tekst; in de stromen van de loop gelijk | §3 en PRP-237; ACT-33.1 |
| V4 | "eyes" binnen 2 min, uitkomst binnen 15 min vanaf het verzoek | 👀 bij wachtrij, weg na afloop; één job tegelijk, lock per PR; 15 min vanaf de start | (a) "eyes" binnen 5 min (Carlo, 2026-12-14); nooit twee verzoeken tegelijk (vraag 3 = nee, S3 vervalt); de wachttijd valt onder V14 | ACT-33.2; ASM-211; vr. 18 |
| V5 | ONVOLLEDIG = onleesbaar | geen verdict "onvolledig"; beperkingen apart; fout = "Sentinel: …" zonder marker | (b) S8: geen vaste meldingen meer, een echte beperking geeft verdict `incomplete`; (b) S2; (a) ONVOLLEDIG = `incomplete` of geen geldige marker (vraag 4, Carlo's keuze) | ACT-33.4; PRC-33 X0 |
| V6 | ASM-222: Sentinel meldt "CI ontbreekt" op basis van het gate-runner-commentaar | ziet geen CI en leest geen PR-commentaar | (a) commentaar blijft als spoor, niet als invoer | ASM-222 |
| V7 | `@ck-sentinel` door AGT-32 | regel die begint met `@<APP_SLUG>`; plaatser in `ALLOWED_USERS` en owner/member/collaborator; bots genegeerd | (a) ACT-32.6 en ASM-219 aanvullen; slug en account nalopen | ACT-32.6; ASM-211; ASM-219; AGT-34 |
| V8 | ASM-229: plan uit de basis | ontwerp uit de head van de PR, regels uit de basis | (b) S5 (vraag 5 = ja) | — |
| V9 | één definitie (aanname) | eigen prompts en vier afwijkende skillkopieën | (a) cloud-definitie geldt; (b) S6 (vraag 6 = ja) | AGT-34 (definitie); ROL-29 |
| V10 | geen grootte-grens | boven 300 bestanden of 1 MB: "te groot" | (b) S7: review in delen van 200-400 regels, met melding; boven het maximum aantal delen GOV-37 (vraag 7, Carlo's antwoord) | PRC-33, PRC-34; ACT-33.2 |
| V11 | ACT-33.11: ontwerpafwijking als bevinding | als "Open vragen" | (a) invoer ACT-33.11 is die sectie; (b) S1 telling | ACT-33.4, ACT-33.11 |
| V12 | ACT-32.6: code- en securityreview samen bij een risicotaak | lock per PR: ze lopen na elkaar; de tweede overschrijdt 15 min vanaf het verzoek; een nieuw verzoek wordt stil genegeerd (`src/queue/db.ts` r.44-48), dus GOV-37 (a) | (a) securityreview pas na de uitkomst van de codereview; nooit twee verzoeken tegelijk (vraag 3 = nee) | ACT-32.6; ACT-33.2; PRC-35 (twee features delen één Sentinel) |
| V13 | "Open vragen" = ontwerpafwijking | bevat ook vragen over eisen en acceptatiecriteria, en gewijzigde regelbestanden (`config/prompts/code.md` r.11; `config/AGENTS.md` r.38) | (a) `verdict-normalization` splitst vóór ACT-33.11: ontwerp naar Atlas, eisen naar Socrates, regelbestanden naar Atlas | ACT-33.4; ACT-33.11 |
| V14 | vr. 18: vaste wachttijd 15 min | de duur groeit met het aantal delen (S7) | (a) wachten zolang "eyes" staat, met een bovengrens van 180 min (besluit 3; vraag 9 = ja). De 15 min uit vr. 18 vervalt, de grens voor "eyes" wordt 5 min (Carlo, 2026-12-14) | ACT-33.2; vr. 18; werkmiddel `review-poll` (PRP-230) |
| V15 | geen grootte per taak | Carlo: een codereview is idealiter niet meer dan 400 regels (2026-12-14) | (a) Atlas mikt in het plan op werkpakketten waarvan de taak-PR hoogstens circa 400 gewijzigde regels heeft; geen harde grens | model 1.0: `architect-implementation-plan` (eigen CHG, zoals PRP-239) |

## Open
- **Draaiende versie:**
  - lokaal `faf4188` gebruikt in `src/github/client.ts` r.33 `o.paginate`;
  - de GitHub-versie (`8ee68e4`) zegt dat `@octokit/app` geen paginate-plugin meelevert, en pagineert daarom zelf;
  - **A** `getInstallationOctokit` geeft een `@octokit/core`-instantie zonder `paginate` (`node_modules/@octokit/app/dist-node/index.js` r.2). Dan faalt elke review bij het lezen van eerdere reviews. Niet uitgevoerd, niet getest;
  - ook ontbreekt lokaal de rate limit die de kloon van GitHub in `src/server.ts` heeft (vergelijking met de kloon; niet bevestigd tegen een lokale commit);
  - eerst bijwerken naar de GitHub-versie (voorstel S0).
- **Slug:** is `APP_SLUG` gelijk aan `ck-sentinel`? Na te lopen door Carlo.
- **ASM-219:** het account van de loop staat in `ALLOWED_USERS` en is collaborator. Na te lopen.

## Antwoorden van Carlo (2026-12-14)
1. Ja: de uitkomst wordt gewoon PR-commentaar en Pull requests gaat naar read (S4).
2. Ja: een marker met tellingen per ernst, plus een fout- en skip-marker (S1, S2).
3. Nee: geen tweede reactie bij de start (S3 vervalt). De loop vraagt nooit twee reviews tegelijk aan; bij een risicotaak komt de securityreview pas na de uitkomst van de codereview (besluit 3).
4. Na navraag: "Sentinel laat vaste meldingen weg". De vaste melding "geen CI, geen tests" vervalt; een echte beperking blokkeert (S8; besluit 5).
5. Ja: Sentinel leest het ontwerp van de basisbranch (S5).
6. Ja: de cloud-Sentinel is de geldende definitie; de vier controles worden gelijkgetrokken (S6).
7. Letterlijk: "Een code review is idealiter niet meer dan 400 loc. Bij een grotere review moet sentinel de codebase indelen in kleinere stukken 200-400loc en iteratief meerdere reviews doen. Dit dient gemeld te worden." Uitgewerkt als S7. Vervolgantwoorden (2026-12-14, volgens het advies):
   - "de codebase indelen" betekent: de wijziging (diff) indelen; de rest van de code is context;
   - één samengevoegde review met één marker, met bovenaan "in K delen gereviewd" en de grenzen per deel; niet één review per deel;
   - een samenhangreview (integratiepass) na de delen, alleen als er meer dan één deel is.
10. Na de antwoorden (2026-12-14), letterlijk: "👀 zouden binnen 5 minuten moeten verschijnen. waarschijnlijk zelfs binnen paar seconden". Besluit: de grens voor het verschijnen van 👀 is 5 min in plaats van 2 min (besluit 3, ook na het nieuwe verzoek; V4, V14).

Antwoord 3, 4 en 7 weken af van het advies; de vervolgantwoorden volgden het advies. atlas-licht doet een nacontrole vóór de status "geaccepteerd".

## Vragen 8 en 9 (beantwoord)
8. Beantwoord door Carlo op 2026-12-14, volgens het advies: een review gaat in hoogstens 10 delen (tot 4000 gewijzigde regels na uitsluiting). Een grotere wijziging legt de loop aan hem voor (GOV-37). Hij kiest dan uit:
   - **opsplitsen:** Atlas en de loop delen de feature in twee feature-PR's;
   - **eenmalige override:** een verzoek met een hoger maximum aantal delen. Dat vraagt een optie in het commando (S7);
   - **doorgaan zonder deze review:** het risico is voor Carlo.
9. Beantwoord door Carlo op 2026-12-14, volgens het advies: de loop wacht zolang Sentinel laat zien dat hij bezig is (👀), met hoogstens 3 uur vanaf het verzoek; daarna escalatie (GOV-37 (a)). Verdwijnt 👀 zonder uitkomst, dan stuurt de loop één nieuw verzoek (besluit 3). De vaste 15 minuten uit vr. 18 vervallen; de grens voor het verschijnen van 👀 wordt 5 minuten (zie 10).


## Aanvulling 2026-12-15

- **Taal.** Carlo heeft de Sentinel-repo naar het Engels vertaald (commit `e01b3af`) en besloot: alle communicatie van Sentinel mag in het Engels (PR-commentaar, reviews, meldingen). De loop vat de uitkomst in het Nederlands samen in Jira; alles wat Carlo verder leest blijft Nederlands. De Nederlandse meldingen en regelnummers van de Sentinel-code in deze ADR zijn van vóór `e01b3af`; het voorvoegsel `Sentinel:` is gebleven. De skill `secrets-detectie` heet in de cloud-Sentinel nu `secrets-detection` (raakt S6).
- **Stand S0-S9 op `e01b3af`:** geen van de wijzigingen is nog doorgevoerd (S0 `src/github/client.ts` r.20 ongewijzigd; marker alleen `approved|changes`; geen fout- of skip-marker; geen delen).
- **Tot S2 draait** herkent `review-poll` de Engelse melding "Sentinel: no new commits since the last passing <type>-review" als skip (besluit 4) en elk ander `Sentinel:`-bericht zonder marker als fout.
- **Restrisico vervalsen (review van `review-poll`, 2026-12-15).** Wie schrijfrechten heeft, kan een commentaar van de bot bewerken. `review-poll` negeert daarom bewerkte commentaren (`updated_at` ≠ `created_at`). Voor PR-reviews (alleen vóór S4) is dat via REST niet te zien; dat restrisico vervalt met S4. "Niet te vervalsen" bij Gevolgen geldt met die kanttekening. **Geaccepteerd door Carlo (eigenaar) op 2026-12-15, tot S4 draait.**

- **S6 uitgevoerd (2026-12-15).** De vier reviewskills in `config/skills` volgen de lokale bron (gelijkheidsrapport `organisatie/controle/2026-12-15-s6-reviewskills.md`, onafhankelijk getoetst door socrates-licht). Besluiten van Carlo op de zes vragen:
  - 1-3 volgens advies: vaste meldingen blijven in `limitations` tot S8; een bekende kwetsbaarheid uit eigen kennis blokkeert in de cloud niet (hoogstens `medium`, advisorycontrole via CI of Dependabot); "opvallende versiesprong" en "ongebruikt nieuw package" gaan naar de lokale `dependency-audit` bij doorvoerstap 14.
  - 4: **S10 (nieuw)**: de bestandspatronen van `rls-isolation-reviewer` (`src/config/skills.ts`) uitbreiden met controllers, handlers, use cases, webhooks, import en export, actor en autorisatie, en schema- of entiteitsbestanden; de controle draait ook bij een codereview. Met test.
  - 5: nee. De loop zet de DoD niet in de PR-beschrijving; de toets aan de Definition of Done blijft bij Trace en de conformiteitstoets van Atlas. De DoD-stap in `design-drift` draait in de cloud alleen als het taakitem in de repo staat.
  - 6: **S5 uitgebreid**: naast `docs/architecture/` ook `.claude/rules/` uit de basisbranch naar de norm kopiëren. Daarna kan de omweg via de oude kant van de diff uit `design-drift` en `rls-isolation-reviewer`.

## Aanvulling 2026-12-21

Op de go van Carlo voor de doorvoer van deel CHG-219 stap 3 en deel CHG-220 stap 7 (`organisatie/doorvoerlijst.md`). Rust op besluiten van Carlo: CHG-219 (B-210), CHG-220 (B-211) en CHG-220b (B-212, B-213), verwerkt in `organisatie/processen/PRC-39-slice-build.md` 1.3 en `register.yaml` 0.17. De tekst hierboven is niet herschreven; deze aanvulling gaat voor waar ze botst. Het branch- en PR-model staat in [ADR-011](ADR-011-slice-branch-en-slice-pr.md).

**Feiten (Sentinel-repo `carlokop/sentinel-code-reviewer`, gelezen 2026-12-21):**
- v0.1.5 (PR #7, merge `bb549d5`): een lock per PR en per soort review (`src/queue/db.ts`, `claim()`); `CONCURRENCY` uit de omgeving, zonder waarde 1 (`src/server.ts` r.42); `incomplete` bij een time-out van een deel; delen naast elkaar (`partConcurrency` 3).
- v0.1.6 (PR #8, merge `160c20c`, commit `1ba2c9c`): na het plannen van de delen zet Sentinel per review een startmarker `<!-- sentinel:start=1;type=…;sha=…;parts=K;budget=M -->`, met `budget` de verwachte duur in minuten (`src/review/marker.ts` r.35-37, `src/review/job.ts` r.212-213). `MAX_PARTS_HARD` (24) en de startcontrole van 180 min zijn weg; `parts=<n>` accepteert elk geheel getal vanaf 1. `maxParts` in `config/AGENTS.md` (standaard 10) blijft de standaardgrens: daarboven `too_big` met het benodigde aantal delen.
- Welke versie de NAS draait, is niet bevestigd (OPEN-242).
- De geïnstalleerde `review-poll` (`~/.config/devloop/bin`) is gelijk aan de versie in staging (sha256 gelijk) en kent de startmarker; de grens 1..12 voor delen is weg.

**Wat er verandert:**
1. **Wat wordt gereviewd en door wie (besluit 1 en 3).** Per slice een codereview en daarna een securityreview op de slice-PR naar main (PRC-39, ACT-39.14). De review-agents van slice-build (AGT-35 `review-code`, `review-security`) plaatsen het verzoek en wachten met `review-poll`. Taak-PR, feature-PR, AGT-32 en AGT-33 vervallen hier.
2. **Gelijktijdigheid (r.20, r.80, V4).** "Eén job tegelijk, lock per PR" wordt: `CONCURRENCY` 5 met een lock per PR en per soort review (v0.1.5). Carlo zet 5 op de NAS; de eerste echte slice-run met reviews is de proef, en blijkt de tokenlimiet de grens, dan verlaagt hij de waarde (vraag 63; OPEN-243). Wat boven 5 komt, wacht in de rij van Sentinel.
3. **Verzoeken tegelijk en volgorde (r.56, r.84, V12).** "Nooit twee verzoeken tegelijk open, ook niet over features heen" vervalt. Er kunnen tot 5 reviews tegelijk lopen over alle slices en developers; er is geen aparte reviewgrens en geen limiet per slice (vraag 55, 63). Binnen één slice bewaakt de workflow de volgorde, niet Sentinel (vraag 68, omgedraaid):
   - de codereview pas na gecontroleerd herstel (gates, afzwakcontrole en criteriacontrole groen) en groene CI op de slice-PR (vraag 64, 70);
   - de securityreview pas na een codereview met `approved` en zonder P0/P1, niet bij `incomplete`, `too_big` of een fout (vraag 64, 68);
   - na een fixronde: nieuwe head, eerst weer de CI en de codereview;
   - Sentinel voert elke aanvraag los uit, ook een securityreview zonder codereview ervoor. Er is geen gecombineerd verzoek.
4. **Duur van een job (r.57, r.82).** "Hoogstens 147 min" wordt: per job hoogstens 5 min setup + 10 min range bij security + (ceil(K/3) + 1 als K > 1) × 12 min, dus 75 min bij 10 delen en 123 min bij 24 delen (FND-304). Het echte aantal delen K kan tot ongeveer 2 keer de schatting ceil(regels/400) zijn.
5. **Wachten (besluit 3, r.54, r.57; PRP-257).** De vaste bovengrens van 180 min vanaf het eerste verzoek wordt:
   - na de startmarker wacht `review-poll` de verwachte duur uit de marker plus 15 min (vraag 75, 87);
   - van verzoek tot startmarker hoogstens 180 min (rijgrens, vraag 85);
   - de grens van 5 min voor 👀 blijft;
   - een verzoek achter een zeer grote review kan de rijgrens voorbijlopen en gaat dan naar GOV-37; dat is gewenst.
6. **Delen en grootte (r.64, r.83, V10, vraag 8, S7).** Er is geen maximum aantal delen en geen regelgrens (vraag 65); "`maxParts` 10 tegen 12" en "boven 4000 regels direct GOV-37 met de keuzes van vraag 8" vervallen. Het eerste verzoek gaat zonder `parts`. Bij `too_big` volgt één nieuw verzoek met de delen uit de marker (`parts=K`), zonder vaste grens; een tweede `too_big` gaat naar GOV-37 met de melding wat Sentinel tegenhield: het aantal delen, of de grootte van één deel (`maxDiffBytes`, waar `parts=` niet helpt) (XS13, XS19; vraag 74). `maxParts` op de NAS verhogen of weghalen is een instelling van Carlo.
7. **Route bij een mislukte review (besluit 4, besluit 5; XS19).**
   - Tijdelijk: `timeout`, `restart`, `internal`, `invalid` (onbruikbaar modelresultaat of API-fout), verdict `incomplete`, een herstartbericht zonder marker, geen 👀 binnen 5 min, of 👀 weg: één nieuw verzoek voor dezelfde review en head; een tweede keer GOV-37 (vraag 73). Na `restart` volgt een nieuw verzoek voor dezelfde soort review.
   - `limit`: de run stopt zonder escalatie (`REVIEW_ONVOLLEDIG`, limit); de hoofdsessie start een vervolgrun vanaf de review zodra de limiet-poort normaal is; die telt niet mee in de 3 vervolgrondes (vraag 83).
   - `refusal`, `closed` of een onbekende modelalias: direct GOV-37, zonder nieuw verzoek (vraag 84).
   - `too_big`: zie punt 6.
8. **Normaliseren en herstelrondes (besluit 5 en 6).** `verdict-normalization` is uit de loop: de review-agent en `review-poll` leveren verdict, head, P0-P3 en vragen (CHG-219 §9). Een P0 of P1 gaat nooit door, ook niet bij `approved`: een fixronde, hoogstens 2 per run samen met controle, conflict met main en rode CI (vraag 16, 71). P2 en P3 herstelt de run niet; ze gaan als open punt met advies naar GOV-45. Geen triage door AGT-22 (vraag 20).
9. **Jira en de PR-tekst (besluit 5).** "Gemelde beperkingen en het aantal delen gaan mee in Jira" vervalt. In Jira staan alleen de status en per statuswissel één korte regel met link (CHG-220 vraag 42, 57). De PR-tekst bevat geen reviewuitkomsten (Sentinel behandelt dat als beïnvloeding). Uitkomst, beperkingen en delen staan in de marker en het commentaar van Sentinel op de PR, en lokaal in `.devloop/` (CHG-220 §3.3).
10. **Wie mag aanroepen (OPEN-252).** Elke developer wiens slice-run reviewverzoeken plaatst, moet in `ALLOWED_USERS` staan én owner, member of collaborator van de repo zijn; anders negeert Sentinel het verzoek stil. Alle reviews draaien op Carlo's abonnement en NAS (vraag 59).
11. **"Open vragen" splitsen (r.63, V13, r.112).** `verdict-normalization` splitst niet meer. De hoofdsessie bundelt de vragen bij het verwerken van de uitkomst (ACT-39.17): ontwerpvragen gaan naar Atlas (ACT-39.18); vragen over eisen gaan via de vragenstroom (PRC-27) of als open punt naar GOV-45. Voor vragen over gewijzigde regelbestanden heeft PRC-39 geen eigen route: zie "Open" hieronder.

**Gevolgen van deze aanvulling:**
- \+ Grote reviews blokkeren andere slices niet meer; reviews van verschillende slices lopen naast elkaar.
- − Alle reviews komen op Carlo's abonnement: de tokenlimiet is de echte grens (FND-305; proef OPEN-243).
- − Een zeer grote slice kost veel tokens en tijd en kan op de rijgrens of de limiet lopen; de eerste echte slice noteert grootte, delen, duur en tokens (OPEN-240, OPEN-243).

**Open:**
- **Gewijzigde regelbestanden** (`config/AGENTS.md` r.38 maakt van een PR die regel- of ontwerpbestanden wijzigt een open vraag): V13 stuurde die naar Atlas, maar PRC-39 heeft er geen eigen route voor; volgens ACT-39.17 komen ze nu alleen in de gewone bundel vragen naar de mens (GOV-45). Advies van Atlas voor het model (Socrates, besluit van Carlo): behandel ze in ACT-39.17 als ontwerpvraag naar Atlas (ACT-39.18).
- OPEN-242: welke Sentinel-versie de NAS draait (v0.1.5 als voorwaarde vóór de eerste echte slice-run; v0.1.6 voor de startmarker).
- OPEN-243: `CONCURRENCY` 5 op de NAS en de proef.
- OPEN-252: `ALLOWED_USERS` en repo-rechten per developer.
- `maxParts` op de NAS (instelling van Carlo).

## Voorstel voor Sentinel (wijzigingslijst voor Carlo)
Map: `/home/carlo/Development/docker/sentinel`. Carlo voert de wijzigingen door; Atlas schrijft daar niets.

- **S0** `src/github/client.ts` en `src/server.ts`: bijwerken naar de versie op GitHub (zelf pagineren, rate limit). Waarom: `o.paginate` bestaat waarschijnlijk niet, en dan faalt elke review.
- **S1** `src/review/marker.ts` r.5-6 (`formatMarker`), r.10-12 (`parseMarker`: de regex accepteert nu alleen `approved|changes`), `src/types.ts` r.19 (`Verdict`), `src/review/format.ts`:
  - verdict `approved|changes|incomplete`;
  - extra velden `critical=n;high=n;medium=n;low=n;info=n;questions=n;gaps=n;parts=n`;
  - `parseMarker` blijft de oude vorm accepteren.
  - Waarom: mechanisch lezen; `incomplete` uit S8 moet in de marker passen.
- **S2** `src/review/job.ts` (catch r.44-49; de melding "geen nieuwe commits" r.94-95) en `src/server.ts` (herstartmelding r.49): een eindmarker `<!-- sentinel:error=<timeout|limit|refusal|too_big|restart|closed|invalid|internal>;type=…;sha=… -->` of `<!-- sentinel:skip=no-new-commits;type=…;sha=… -->`. Waarom: een fout of een overgeslagen review direct herkennen; `too_big` gaat zonder nieuw verzoek naar Carlo.
- **S3** vervalt (vraag 3 = nee).
- **S4** Uitkomst als PR-commentaar, Pull requests naar read:
  - `src/github/client.ts`: `createReview` wordt een PR-commentaar; `listReviews` leest de PR-commentaren van de bot;
  - `src/review/job.ts` r.91 en r.166;
  - `src/review/format.ts`: bevindingen als `bestand:regel` met een link, geen inline commentaar;
  - `README.md` r.46: Pull requests: Read.
  - Waarom: de App kan niet meer goedkeuren (vr. 20).
- **S5** `src/review/context.ts` r.26-27: `docs/architecture` toevoegen aan `NORM_DIRS`, of de lijst instelbaar maken in `config/AGENTS.md`. Waarom: het ontwerp uit de basis, zoals de regels.
- **S6** `config/skills/*`: de inhoud gelijktrekken met `agents/sentinel/skills/` van de skills-repo, met bron en datum bovenaan. De uitvoerregels van S8 (`notes` en `gaps`) blijven in de cloudversie. Waarom: één inhoud voor de vier gedeelde controles.
- **S7 Review in delen van 200-400 regels** (antwoord 7 en de vervolgantwoorden):
  - **Meten** (`src/review/job.ts` r.99-110): gewijzigde regels per bestand met `git diff --numstat <bereik> -- . <excludeGlobs>`, dus mét de bestaande uitsluitingen (lockfiles, `dist/**`, `*.min.*`). Manifesten en lockfiles blijven apart in `dependencies.patch` voor `dependency-audit`. Totaal N tot en met 400: één review zoals nu.
  - **Indelen** (nieuw `src/review/parts.ts`):
    - K = ⌈N / 400⌉ delen, elk 200-400 regels; voor N > 400 kan dat altijd (bijvoorbeeld 401 → 201 + 200), en geen deel komt onder 200;
    - bestanden op pad gesorteerd en per map gegroepeerd;
    - een testbestand gaat in het deel van het bestand dat het test;
    - een map die niet past, wordt verdeeld op bestandsgrens;
    - een bestand boven 400 regels wordt gesplitst op hunkgrens;
    - afwijken van 200-400 mag alleen met één hunk.
  - **Passes per deel:**
    - een basispass met de diff van dat deel;
    - alle delen krijgen `files.txt` (alle bestanden), `pr.md`, `norm/` en de hele head in `repo/`;
    - `design-drift` en `rls-isolation-reviewer` per deel, als hun paden passen;
    - `secrets-detectie` en `dependency-audit` één keer over het hele bereik.
  - **Integratiepass** bij K > 1: met de samenvattingen en bevindingen van alle delen en de bestanden die in meer delen worden gebruikt.
  - **Samenvoegen:** `mergePasses` (`src/review/verdict.ts`) over alle passes, tot één uitkomst en één marker met `parts=K`.
  - **Melding:** bovenaan de review "Deze wijziging (N regels in M bestanden) is in K delen gereviewd", per deel de mappen, bestanden en regels, en `delen: K` in de voetregel.
  - **Grenzen en tijd:**
    - `src/config/agents.ts` r.8-11, r.22-25, r.29 (`NUMERIC_LIMITS` en standaardwaarden) en `config/AGENTS.md` r.21-24: `maxFiles` en `maxDiffBytes` per review vervallen;
    - in de plaats komen `partLines: 400`, `minPartLines: 200`, `maxParts: 10` (vraag 8), `partTimeoutMs: 720000` (12 min per deel, met zijn skills; ook voor de integratiepass), `rangeTimeoutMs: 600000` (10 min voor `secrets-detectie` en `dependency-audit` samen) en `setupTimeoutMs: 300000` (5 min voor checkout en context);
    - `maxDiffBytes` blijft als vangnet per deel;
    - `src/review/job.ts` r.68: in plaats van één deadline voor de hele job krijgt elk blok zijn eigen deadline;
    - de langste job is 5 + 10 + 10 × 12 + 12 = 147 min; de bovengrens van review-poll (180 min) laat 33 min marge voor de wachtrij;
    - is een deel van 12 min te krap voor de basispass plus `design-drift` en `rls-isolation-reviewer`, dan wordt het deel een `gap` (`part_not_reviewed`); de waarden worden in de pilot bijgesteld, binnen de 180 min;
    - `tooBig` (r.106-115) wordt de fout-marker `too_big` bij N > 4000 (meer dan `maxParts` delen).
  - **Override:** optie `parts=<n>` in het commando (`src/webhook/command.ts` r.19-43), alleen voor gebruikers in `ALLOWED_USERS`, voor de eenmalige keuze van vraag 8.
  - **`config/prompts/security.md` r.35 en `config/AGENTS.md` r.46:** de regel "meer dan ~40 bestanden of 2000 regels: beperk je …" vervalt; de delen zijn al begrensd.
  - **Risico's:**
    - samenhang: fouten tussen delen ziet alleen de integratiepass;
    - tokens: ongeveer K + 1 runs plus skills;
    - tijd: tot 5 + 10 + (K + 1) × 12 min; review-poll wacht zolang "eyes" staat, tot 180 min (besluit 3; vraag 9 = ja).
- **S8 Vaste beperkingen en echte gaten gescheiden** (antwoord 4):
  - **Uitvoerformaat** (`src/claude/adapter.ts` r.29-31, r.83-89; `src/types.ts` r.21-25 `PassOutput`): `limitations: string[]` wordt twee velden.
    - `notes: string[]`: vaste beperkingen van de omgeving, informatief.
    - `gaps: {kind, what}[]`, met `kind` als enum: `unreadable_file`, `truncated_context`, `part_not_reviewed`, `pass_failed`.
    - Het JSON-schema dwingt de enum af, zodat het model geen vaste beperking als gat kan opgeven.
    - "Meer bevindingen dan het maximum" (r.86) wordt een notitie.
  - **Service** (`src/review/limitations.ts` r.14-17): afgekapte context (r.14) wordt een `gap` (`truncated_context`). Uitgesloten gebouwde bestanden (r.16) en skills die niet van toepassing zijn (r.17) worden `notes`. Een deel dat niet gereviewd is (S7) wordt een `gap` (`part_not_reviewed`).
  - **Verdict** (`src/review/verdict.ts` r.6-7 en `mergePasses`): `notes` en `gaps` apart samenvoegen. Het verdict is `changes` bij critical of high; anders `incomplete` bij minstens één gap; anders `approved`. `incomplete` telt in `latestPassing` niet als geslaagd (`src/review/marker.ts` r.24).
  - **Weergave** (`src/review/format.ts` r.78): twee secties, "Niet gereviewd (blokkeert)" voor `gaps` en "Notities" voor `notes`.
  - **Instructies, alle plekken die nu vaste beperkingen in `limitations` laten zetten:**
    - `config/AGENTS.md`: r.43 (geen CI), r.44 (Spec-as zonder eisen), r.46 (40 bestanden of 2000 regels), r.72 (`limitations`), r.77 (besluit en onvolledig), r.81 (zelfcontrole);
    - `config/prompts/code.md` r.20 (tests niet draaien);
    - `config/prompts/security.md` r.35;
    - `config/skills/dependency-audit/SKILL.md` r.34 (geen advisory-opzoeking);
    - `config/skills/secrets-detectie/SKILL.md` r.18 (geen scanner);
    - `config/skills/rls-isolation-reviewer/SKILL.md` r.21 (geen migraties of tests);
    - `config/skills/design-drift/SKILL.md` r.21 ("niet te toetsen").
    - Al deze meldingen worden `notes`. Een `gap` mag alleen met een `kind` uit de enum.
  - **Waarom:** een geslaagde review betekent "alles in het bereik bekeken". Alleen een echt gat blokkeert, en dat onderscheid hangt niet af van vrije tekst.
- **S9 "Eyes" weghalen bij een herstart** (netheid): `src/server.ts` r.48-49 en `src/queue/db.ts` r.84-88 (`failRunning` geeft `reactionId` al terug via de job): bij het opstarten `gh.unreact` voor elke job die bij de herstart mislukte, en een fout-marker `restart` (S2) achter het commentaar. Waarom: "eyes" zegt dan altijd de waarheid; review-poll hoeft niet op de volgorde te leunen.
