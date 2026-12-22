# Voorstel CHG-221 – Keuze tussen Neo en Neo-diep per werkpakket in de slice-loop

Status: **Goedgekeurd (2026-12-22, Carlo)** op vraag 91-95 (B-215) · Versie: 1.0 · Datum: 2026-12-22 · Door: Socrates (AGT-02) · Model doorgevoerd op 2026-12-22 na de go van Carlo (register 0.18, PRC-39 1.4, 02-agents.md 1.18, overzichten, eindontwerp 0.19); skills en werkmiddel nog niet (doorvoerlijst, deel CHG-221)

**Akkoord (B-215, 2026-12-22, Carlo, in de sessie).** Alle vijf vragen volgens het advies: 91 ja (Atlas kiest per werkpakket `standaard` of `oordeel`); 92 alle drie (a gelijktijdige toegang, b externe koppelingen, c voortbouwende werkpakketten); 93 ja (fixrondes op Neo-diep); 94 ja (vangnet met Neo-diep); 95 ja (meting per werkpakket). Daarmee gelden in dit voorstel steeds de ja-tak en keuze a; de tekst hieronder is daarop bijgewerkt.

| | |
| --- | --- |
| Rust op | `docs/dev-loop/organisatie/`: `register.yaml` 0.17 (B-214), `processen/PRC-39-slice-build.md` 1.3, `eindontwerp.html` 0.17 (B-214), `overzichten/verantwoordelijkheden.md`, `voorstel-chg-219.md` 1.0, `voorstel-chg-220.md` 1.3, `voorstel-chg-222.md` (concept, tegelijk in behandeling). `docs/dev-loop/`: `09-pilot-en-bediening.md` §7 r.192-200 (modelgrens, goedgekeurd als P2-13 in `GOEDKEURING-PAKKET-2-bijlage.md` r.62; historisch sinds 2026-12-15), `04-gates-rapportage-veiligheid.md` §5 r.83, `02-agents.md` 1.17 r.216-227. `docs/dev-loop/werkmiddelen-staging/slice-build/`: `slice-build.js`, `test-slice-build.mjs`. `agents/neo/agents/`: `neo.md`, `neo-diep.md`. `agents/atlas/skills/`: `architect-implementation-plan` (r.143-159, r.213), `slice-spec` (r.39-41, r.66, r.79), `ontwerp-controle` (r.41-42, r.55). `agents/devloop/skills/risk-triggers` (r.22, r.28) |
| Aanleiding | Vraag van Carlo in de sessie (2026-12-21): wanneer wordt er gekozen tussen Neo, Neo-licht en Neo-diep? Besluit van Carlo in dezelfde sessie: Neo-diep blijft ("houd neo-diep aan, die is nodig voor kritische taken"); Neo-licht kan weg. Het vervolg voor Neo-licht staat in voorstel CHG-222 |
| Wijzigt | Bij de doorvoer: register (nieuwe CHG, ACT-, RACI-, GOV-, OPEN- en skillrijen; de modelgrens in GOV-46), PRC-39, eindontwerp en overzichten, verwijzingen in 02-agents, drie Atlas-skills, de skill risk-triggers en het werkmiddel slice-build (§4). Geen agentdefinitie |
| Controle | socrates-licht en atlas-licht op v0.1 tot en met v0.4 (2026-12-21); bevindingen verwerkt in v0.5 |

**Legenda.** Codes zoals in voorstel CHG-219 en CHG-220. **Neo** (AGT-30) = bouwer op Sonnet medium; **Neo-diep** (AGT-21) = bouwer op Opus high; **Neo-licht** (AGT-20) = bouwer op Haiku medium (kan weg, zie CHG-222). **Werkpakket** = één bouwstap uit de spec (`docs/slices/SL-n.md`, §3), afkomstig uit §7 van het implementatieplan. **Fixronde** = herstel na controle, conflict met main, rode CI of een review met P0/P1 (hoogstens 2 per run, `MAX_FIX`). **Modelgrens** = wat zonder los akkoord mag; daarboven beslist ROL-01 (product owner, nu Carlo) via GOV-46 (model boven grens goedkeuren). **Aanpak** = nieuw veld per werkpakket: `standaard` of `oordeel`. **[vN]** = vraag N in §6.

## 1. Feiten

| # | Feit | Bron |
| --- | --- | --- |
| 1 | Neo stopt en vraagt de aanroeper hem opnieuw te starten als Neo-diep (Opus, high) bij: dezelfde fout na twee fixpogingen of onduidelijke oorzaak (race condition, flaky test); **authenticatie, autorisatie, RLS of tenant-isolatie**; een **databasemigratie met bestaande data**; **prestaties met echte metingen**. Puur mechanisch werk met voorbeeld en controlecommando kan naar Neo-licht (Haiku) | `neo.md` r.28-34 |
| 2 | Neo-diep: "Duur; gebruik niet voor standaardtaken" | `neo-diep.md` r.3 |
| 3 | slice-build start elk werkpakket (`neo-${wp.id}`) en elke fixronde (`neo-fix-${bron}`, bron controle, basis, ci of review) altijd als `neo:neo`. Er is geen keuzemoment. De uitkomst van Neo (schema BOUW: ok, commits, gates_snel, productvraag, opmerking) heeft geen veld voor een stop; een stop eindigt als `ok=false` en dus `GEBLOKKEERD` | `slice-build.js` r.35, r.102-109, r.151-153, r.220-258; PRC-39 1.3 XS8 |
| 4 | De preflight leest per werkpakket alleen id, titel en ui; daarna controleert het script in JS alleen het aantal (r.59). Een onbekende `vanaf_wp` geeft findIndex -1, dus `Math.max(0, …)` = 0: de run bouwt dan alle werkpakketten opnieuw | `slice-build.js` r.32, r.59, r.71 |
| 5 | De variantkeuze per taak (skill task-allocation) is met CHG-219 uit Loop 2 gehaald; PRC-39 kent geen vervanger. De verwijzing is losjes: de bronnen noemen het verval van de skill, niet de variantkeuze zelf | register 0.17 r.355; `voorstel-chg-219.md` r.431 |
| 6 | De spec heeft per werkpakket de kolommen WP, Titel, UI, Implementatieplan, Paginabrief; geen veld voor de aanpak of het model | `slice-spec/SKILL.md` r.39-41 |
| 7 | "Hoger model dan goedgekeurd" gaat nooit automatisch; GOV-46 is het akkoord van ROL-01 op een model boven de grens | `04-gates-rapportage-veiligheid.md` r.83; register 0.17 r.140, r.723 |
| 8 | **Goedgekeurde modelgrens** (P2-13, pakket 2): binnen de grens is Neo-diep voor (a) ronde 3, (b) "auth, autorisatie, RLS of tenant-isolatie, een migratie met bestaande data, prestatiewerk met echte metingen, en een hardnekkige fout na twee fixpogingen", (c) een stop van Neo. Boven de grens: "een duurder model of hogere effort dan in de tabel; Neo-diep om een andere reden dan hierboven; een extra Opus-aanroep buiten de standaardflow", en "ook een lager model of lagere effort voor een toetser die in de definitie beschermd is (Sentinel, Atlas, Trace) is een besluit van de gebruiker". CHG-219 liet GOV-46 ongemoeid | `09-pilot-en-bediening.md` r.192, r.199-200; `voorstel-chg-219.md` r.384 |
| 9 | Niet gemeten: er zijn geen gegevens over hoe vaak Neo op Sonnet medium bij standaardwerk iets bouwt dat Sentinel afkeurt. Te meten (OPEN-257). OPEN-240 en OPEN-245 meten iets anders (tijd, tokens, geheugen; de AC-verificatie) | register OPEN-240, OPEN-245 |
| 10 | De binnen-de-grens-gevallen van feit 8 hingen aan de taakbrief en de taakplanner (besluit 19a, 19b); beide bestaan niet meer in de slice-loop. Ronde 3 komt niet voor: na 2 fixrondes is de run `GEBLOKKEERD`. Daarmee vervallen ook "een extra herstelronde na ronde 3 (dat is al GOV-37)" (09 r.200) en "ook de extra ronde na GOV-37 (b) (B-203 C1)" (AGT-21) | `02-agents.md` r.222; `slice-build.js` r.15, r.159; `09-pilot-en-bediening.md` r.200; register 0.17 r.171 |
| 11 | Een Sentinel-bevinding heeft alleen prioriteit, titel, bestand en regel; geen werkpakket. Fixrondes zijn slicebreed. Alleen de eindstand van de run geeft iets terug over reviews (open P2/P3); de P0/P1 die een fixronde startten en de vroege uitgangen geven daar niets van terug. slice-build heeft ongeveer 22 uitgangen (r.22, 58-60, 76, 86, 95-96, 107-109, 220, 228-229, 236, 240-241, 247, 251, 255, 259, 263, plus `bijwerken` r.157-163 en `reviewRun` r.196-200). BOUW geeft per werkpakket de commits | `slice-build.js`; `test-slice-build.mjs` r.9 (laadt het script met `new Function`) |
| 12 | In slice-build commit Neo pas bij de oplevering: de prompt vraagt één commit (r.105) en noemt geen Jira-sleutel, dus geldt "commit na elke groene stap" uit neo.md r.63 (alleen met een Jira-sleutel) niet. Neo-diep stopt in de dev-loop bij niet-gecommitte wijzigingen "die niet van de loop zijn"; neo.md heeft daar een expliciete uitzondering, neo-diep.md niet. De preflight van een volgende run eist een schone werkmap | `slice-build.js` r.105, r.53; `neo-diep.md` r.43; `neo.md` r.57, r.63 |
| 13 | `S()` maakt elke sleutel van een schema verplicht. De tests herkennen een agent aan zijn label. Model en effort kunnen per aanroep worden gezet; neo-diep.md heeft al Opus high in de frontmatter | `slice-build.js` r.27, r.117; `test-slice-build.mjs` r.7, r.12; `neo-diep.md` r.4-5 |
| 14 | Per werkpakket heeft het implementatieplan de velden Klassen of modules, Afhankelijk van (met reden) en Klaar als. §5 (database) en §6 (foutafhandeling, concurrency, idempotentie) zijn elk één regel proza per slice, zonder items en zonder WP-ID; de WP-ID's ontstaan pas in §7. Per scherm met backendwerk is er een frontendpakket met mockdata en een backendpakket dat ervan afhangt; een backendpakket voor meer schermen hangt af van al hun frontendpakketten | `architect-implementation-plan/SKILL.md` r.143-147, r.149-159, r.161 |
| 15 | atlas-licht toetst met `ontwerp-controle` volledigheid en "oordeelt niet of een keuze de beste is" | `ontwerp-controle/SKILL.md` r.41-42, r.55 |
| 16 | De modelgrens staat inhoudelijk alleen in 09 §7 r.192-200, en 09 is historisch. 02-agents r.222 en r.227, register r.171 (AGT-21: "binnen de modelgrens van pakket 2") en r.799 (OPEN-207: "de grens zelf in pakket 2") verwijzen ernaar. GOV-46 heeft in het register (r.723), het eindontwerp (r.386) en verantwoordelijkheden.md (r.66) geen grens, alleen de criteria "binnen budget; nut". De regel over een lager model voor een beschermde toetser staat alleen in 09 §7 r.200 | `09-pilot-en-bediening.md` r.3, r.192-200; `02-agents.md` r.222, r.227; register 0.17 r.171, r.723, r.799; `eindontwerp.html` r.386; `verantwoordelijkheden.md` r.66 |
| 17 | Het register koppelt impeccable, stack-nextjs, stack-dotnet en verification-before-completion alleen aan AGT-30 en AGT-31, niet aan AGT-21. ponytail heeft AGT-21 al. Neo-diep moet bij frontendwerk Impeccable gebruiken | register 0.17 r.328, r.337, r.343-344, r.351; `neo-diep.md` r.45 |
| 18 | GOV-31 (merge van de spec-PR) heeft als criteria: alleen echte keuzes open, hoogstens 10 werkpakketten | register 0.17 r.714; `eindontwerp.html` r.380; `verantwoordelijkheden.md` r.60 |
| 19 | risk-triggers zegt: "Rework uses a heavier model, within the model limit" en noemt auth, RLS, schema en prestaties "reasons to choose Neo-diep (see `task-brief`)". task-brief vervalt volgens CHG-222 | `agents/devloop/skills/risk-triggers/SKILL.md` r.22, r.28 |

## 2. Voorstel

### A. Veld `aanpak` per werkpakket [v91, v92]
- Atlas zet in §7 van het implementatieplan bij elk werkpakket verplicht **Aanpak**: `standaard` of `oordeel`, bij `oordeel` met de reden (welk punt hieronder, en in welk veld van het plan). De slice-spec neemt dat over in twee kolommen in §3 Werkpakketten: Aanpak (alleen het sleutelwoord) en Reden. Sjabloon: `| WP | Titel | UI | Aanpak | Reden | Implementatieplan | Paginabrief |`.
- **§5 en §6 per item.** Het sjabloon van §5 (database) en §6 (foutafhandeling en randgevallen) wordt een lijst van items. Atlas nummert eerst de werkpakketten in §7 en zet daarna bij elk item van §5 en §6 de WP-ID's die het bouwen (één of meer), of `slice` voor een item dat geen werkpakket bouwt (bijvoorbeeld een algemene regel). Een datamigratie, gelijktijdige toegang of een externe koppeling noemt altijd WP-ID's, nooit alleen `slice`.
- **Criterium**, toetsbaar uit het plan. `oordeel` als minstens één punt geldt:

  | # | Punt | Waar in het plan te zien | Modelgrens |
  | --- | --- | --- | --- |
  | 1 | authenticatie, autorisatie, RLS of tenant-isolatie | Klassen of modules, Klaar als | binnen (feit 8 b) |
  | 2 | een databasemigratie met bestaande data | een item in §5 met een datamigratie van bestaande rijen en het WP-ID van dit werkpakket | binnen |
  | 3 | prestaties met echte metingen | Klaar als noemt een gemeten grens | binnen |
  | 4 | gelijktijdigheid: gelijktijdige toegang tot dezelfde gegevens (concurrency, vergrendeling) | Klaar als, of een item in §6 met het WP-ID | boven [v92 a] |
  | 5 | foutafhandeling bij een extern systeem: het werkpakket roept een extern systeem aan of verwerkt een webhook, bestand of queue, en bepaalt zelf wat er bij time-out, fout of herhaling gebeurt | Klassen of modules, Klaar als, of een item in §6 met het WP-ID | boven [v92 b] |
  | 6 | samenkomen: Afhankelijk van noemt twee of meer werkpakketten; de frontendpakketten van de schermen die dit backendpakket bedient tellen niet mee | Afhankelijk van | boven [v92 c] |

  Anders `standaard`. Gewone invoervalidatie van de eigen API is `standaard`. Punt 6 telt de eigen frontendpakketten niet mee: anders is elk backendpakket voor meer schermen `oordeel` (feit 14). Punt 4-6 gelden alle drie (v92: alle drie).
- atlas-licht controleert met `ontwerp-controle`: elk werkpakket heeft een aanpak, `oordeel` heeft een reden, `oordeel` staat precies waar een punt geldt volgens de velden van het plan, elk item in §5 en §6 heeft WP-ID's of `slice` (nooit alleen `slice` bij een datamigratie, gelijktijdige toegang of externe koppeling), en elk genoemd WP-ID bestaat in §7.
- Atlas meldt de `oordeel`-werkpakketten niet als open vraag: het criterium laat geen keuze. Carlo ziet ze met reden in de kolom Aanpak van de spec in de spec-PR. De merge van de spec-PR (GOV-31) is ook het akkoord op de aanpak per werkpakket [v91].

### B. Welke Neo het script start [v91, v93]
| Moment | Nu | Voorstel |
| --- | --- | --- |
| werkpakket `standaard` | Neo (Sonnet medium) | Neo (Sonnet medium) |
| werkpakket `oordeel` | Neo (Sonnet medium) | Neo-diep (Opus high) |
| fixronde (controle, conflict met main, CI, review) | Neo (Sonnet medium) | Neo-diep (Opus high), altijd [v93] |

- **Preflight.** Het PRE-schema krijgt per werkpakket `aanpak` als tekst (geen enum); de prompt vraagt alleen het sleutelwoord uit de kolom Aanpak en een lege tekst als die ontbreekt (geen standaardwaarde). Het script controleert de waarde in JS naast de controle van r.59. Ontbreekt de waarde of is ze niet `standaard` of `oordeel`: `GEBLOKKEERD`. Gevolg: een bestaande spec zonder kolom Aanpak (zoals die van de proef) wordt na de doorvoer `GEBLOKKEERD`, ook bij een vervolgrun; zo'n spec krijgt de kolom via een nieuwe spec-PR.
- **Aanroep.** Neo-diep start met `agentType: 'neo:neo-diep', model: 'opus', effort: 'high'`, zoals r.117 model en effort zet. Model en effort zijn overbodig (de frontmatter heeft ze al, feit 13) maar maken de keuze zichtbaar in het script. De prompts van r.103 en r.152 zeggen "Je bent Neo."; voor Neo-diep wordt dat "Je bent Neo-diep.". Elke BOUW-prompt zegt dat `commits` de sha's zijn (nodig voor de meting, D). Labels: `neo-diep-${wp.id}` (werkpakket `oordeel`), `neo-diep-herstart-${wp.id}` (vangnet, C) en `neo-fix-${bron}` (fixronde, label ongewijzigd). Niet geverifieerd: of de runtime `agentType` `neo:neo-diep` en de alias `'opus'` ondersteunt; te testen bij de doorvoer.
- **Modelgrens [v92, v93].** Binnen de goedgekeurde grens (feit 8): punt 1-3. Boven de grens: punt 4-6 en elke fixronde op Neo-diep. Gelijktijdigheid valt alleen binnen de grens als hardnekkige fout na twee pogingen, niet vooraf. Met v92 en v93 (B-215) heeft ROL-01 de grens daarmee uitgebreid; GOV-46 per werkpakket of fixronde is niet nodig. De uitbreiding kost extra; hoeveel is vooraf niet te zeggen (zie Kosten).
- **Eén plek.** De volledige modelgrens komt als criteria van GOV-46 in het register (tekst in §3.1), met 09 §7 alleen als herkomst. 02-agents r.222 en r.227, AGT-21 (r.171) en OPEN-207 (r.799) verwijzen naar GOV-46. 09 blijft ongewijzigd (historisch). De nieuwe tekst noemt geen agents die CHG-222 uit het model haalt; dat vergt afstemming met CHG-222 (§4).
- **Skills van Neo-diep.** Bouwt Neo-diep een werkpakket met `oordeel`, dan gebruikt het dezelfde skills als Neo: bij UI Impeccable (verplicht), de stack-skill en verification-before-completion. Het register krijgt AGT-21 als gebruiker van die skills (feit 17).

### C. Vangnet bij een stop van Neo [v94]
- Meldt Neo bij een `standaard`-werkpakket dat het Neo-diep nodig heeft (neo.md r.29), dan start het script dat werkpakket één keer opnieuw als Neo-diep. Dat valt binnen de grens (feit 8, punt c).
- Wat het vraagt:
  - het BOUW-schema krijgt `diep_nodig` (boolean) en `diep_reden` (tekst). Omdat `S()` elke sleutel verplicht maakt, vult elke BOUW-aanroep ze (werkpakket, fixronde, Neo-diep zelf): `false` en `""` als het niet nodig is;
  - het script kijkt eerst naar `diep_nodig`, dan naar `productvraag`, dan naar `ok` (nu r.107-109);
  - de prompt van het werkpakket vraagt Neo `diep_nodig` met de reden te zetten in plaats van alleen te stoppen (neo.md verandert niet);
  - de prompt van de herstart zegt Neo-diep dat de werkboom van de loop is (de commits én de niet-gecommitte wijzigingen van Neo in de slice-werkmap), geeft `diep_reden` mee en vraagt verder te gaan op die stand (ASM-293). Zonder die zin stopt Neo-diep op de niet-gecommitte wijzigingen (feit 12). Of Neo-diep die zin zo leest, wordt bij de doorvoer getest.
- Gevolg: de eerste poging is deels verspild (tokens en tijd). Zet Neo-diep zelf `diep_nodig` of stopt het, dan geldt XS8 zoals nu (productvraag of `GEBLOKKEERD`). De werkmap is dan vuil en de preflight van een vervolgrun weigert dat (r.53); dat geldt nu al bij een stop van Neo. De hoofdsessie legt het dan als escalatie (GOV-37) aan Carlo voor met het advies het halve werk als `wip`-commit op de slice-branch te bewaren, zodat het zichtbaar blijft in de geschiedenis (een stash raakt makkelijk uit beeld); zonder zijn akkoord commit of stasht ze niets. De README noemt het bij het vangnet.
- Bij een fixronde is het vangnet niet nodig: die draait al op Neo-diep [v93].

### D. Meting [v95]
In de eerste echte slice per werkpakket vastleggen (keuze a, v95):
- **Eén wrapper.** De body van slice-build komt in één functie; het script geeft `{ ...uitkomst, meting }` terug, met `meting` als gedeeld object dat de run onderweg vult. Zo krijgt elke uitgang (feit 11) de meting zonder elke return aan te passen. Bij een uitgang vóór de preflight klaar is (r.22, r.58) is `meting.werkpakketten` leeg. Een crash of een harde limiet zonder return levert geen meting. Er komt geen uitvoerschema; de README beschrijft het veld;
- `meting` bevat per werkpakket: id, aanpak, bouwer(s) (Neo, Neo-diep, of Neo en daarna Neo-diep na het vangnet) en de commits uit BOUW. Na het vangnet zijn dat in de praktijk alleen de commits van Neo-diep (Neo commit pas bij de oplevering, feit 12); gaf de eerste poging toch commits, dan horen ze erbij. Per fixronde: de bron (controle, basis, ci, review) en de P0/P1-bevindingen van Sentinel met bestand;
- de preflight controleert `vanaf_wp`: is het geen id van een werkpakket uit de spec, dan `GEBLOKKEERD` (feit 4);
- de hoofdsessie voegt de `meting` van alle runs van dezelfde slice samen op werkpakket-id, ook van vervolgruns met `vanaf_wp`: een werkpakket dat in meer runs werd gebouwd krijgt alle commits en elke bouwer;
- de hoofdsessie koppelt een Sentinel-bevinding aan een werkpakket via het bestand: `git show --name-only` op de commits van dat werkpakket. Een bestand van meer werkpakketten telt bij elk ("gedeeld"); een bestand dat alleen in een fixronde ontstond telt als "onbekend". Bevindingen van de controle (gates, AC-verificatie) telt ze per slice, met de bron.

De hoofdsessie legt de meting vast bij OPEN-257; OPEN-240 en OPEN-245 verwijzen ernaar. Toets van ASM-292: een P0/P1 van Sentinel bij een `standaard`-werkpakket die onder een punt van het criterium valt, weerlegt de aanname (criterium of toepassing te smal); ROL-01 oordeelt. Niet te meten: of `oordeel` te vaak is gekozen (Neo-diep waar Neo had volstaan), en fouten die Sentinel niet vindt.

### Kosten
Opus high is duurder dan Sonnet medium. De extra kosten hangen af van het aantal werkpakketten met `oordeel`, het aantal fixrondes (hoogstens 2 per run) en, met vangnet, het aantal stops van Neo. Getallen zijn er niet, ook geen indicatie vooraf. Tijd en tokens per run meet OPEN-240; de verdeling over Neo en Neo-diep meet geen van beide.

## 3. Geraakte rijen

### 3.1 Register 0.17
| ID | Nu | Nieuw |
| --- | --- | --- |
| CHG-221 | — | nieuw: deze wijziging |
| ACT-39.5 output | "AC-id's, werkpakketten, stack, gates, schatting, productvragen; branch-controle" | "… werkpakketten met aanpak (`standaard` of `oordeel`) …"; aanpak ontbreekt of ongeldig, of `vanaf_wp` onbekend → GEBLOKKEERD [v91, v95] |
| RACI ACT-39.8 R | AGT-30 | AGT-30 bij `standaard`, AGT-21 bij `oordeel` [v91]; na `diep_nodig` één keer AGT-21 [v94] |
| RACI ACT-39.12 R | AGT-30 | AGT-21 [v93] |
| RACI ACT-39.16 (chg220b) | "fixronde door AGT-30 (ACT-39.12)" | "fixronde door AGT-21 (ACT-39.12)" [v93] |
| ACT-39.22 (conflict): de ACT-definitie (r.532) en de RACI-rij (r.711) | conflict AGT-30 | conflict AGT-21 (gaat via de fixronde) [v93], op beide plekken |
| AGT-30 chg219 (r.169) | "in slice-build gestart met agentType neo:neo per werkpakket (ACT-39.8), in fixrondes (ACT-39.12) en bij een conflict met main (ACT-39.22) …" | "… per werkpakket met `standaard` (ACT-39.8) [v91]; fixrondes en conflict door AGT-21 [v93] …" |
| AGT-21 opmerking (r.171) | "inzet bij risicotaken en in ronde 3 (vraag 19a, 19b) … ook de extra ronde na GOV-37 (b) (B-203 C1); binnen de modelgrens van pakket 2" | ronde 3 en de extra ronde na GOV-37 (b) vervallen (feit 10); nieuw: "in PRC-39: werkpakketten met `oordeel` [v91], alle fixrondes [v93], vangnet na een stop van Neo [v94]; binnen de modelgrens van GOV-46 (CHG-221)" |
| GOV-31 criteria (chg219, r.714) | "alleen echte keuzes open, hoogstens 10 werkpakketten …" | ook: de merge is het akkoord op de aanpak per werkpakket [v91] |
| GOV-46 criteria (r.723) | "binnen budget; nut" | zie de volledige tekst hieronder [v92, v93, v94] |
| OPEN-207 (r.799) | "… de grens zelf in pakket 2" | notitie: "sinds CHG-221 staat de grens in de criteria van GOV-46" |
| skill impeccable (r.328), stack-nextjs (r.344), stack-dotnet (r.343), verification-before-completion (r.337) | gebruikers [AGT-30, AGT-31] | gebruikers [AGT-30, AGT-21, AGT-31] [v91, v93] |
| skill architect-implementation-plan | uitbreiden (PRP-256) | ook: §5 en §6 als items met WP-ID's of `slice` (r.143-147), veld Aanpak met reden in §7 (r.149-159), het criterium van §2 A, en in de kwaliteitscriteria (r.213) "elk werkpakket heeft een aanpak, `oordeel` met reden; elk item in §5 en §6 heeft WP-ID's of `slice`, nooit alleen `slice` bij een datamigratie, gelijktijdige toegang of externe koppeling; elk genoemd WP-ID bestaat in §7" |
| skill slice-spec | nieuw (werknaam); de skill bestaat al | ook: kolommen Aanpak en Reden in sjabloon §3 (r.40-41, letterlijk zoals §2 A), werkwijze 3 (r.66) en kwaliteitscriteria (r.79) |
| skill ontwerp-controle | uitbreiden (PRP-256) | ook in de rij implementatieplan (r.41): elk item in §5 en §6 heeft WP-ID's of `slice` (nooit alleen `slice` bij een datamigratie, gelijktijdige toegang of externe koppeling) en elk genoemd WP-ID bestaat in §7; elk werkpakket een aanpak, `oordeel` met reden en precies waar een punt van het criterium geldt; in de rij slice-spec (r.42): kolom Aanpak gelijk aan het plan |
| skill risk-triggers | r.22 "Rework uses a heavier model, within the model limit"; r.28 "Tenant isolation, RLS, detailed authorisation, schema change and performance work are no separate trigger. They are reasons to choose Neo-diep (see `task-brief`). …" | r.22 [v93]: "In the slice loop every fix round runs on Neo-diep; the model limit is in register GOV-46." r.28 [v91]: "Tenant isolation, RLS, detailed authorisation, a migration with existing data and performance work with real measurements are no separate trigger. They make a work package `oordeel` (built by Neo-diep), with the other points of the criterion in `architect-implementation-plan`." De rest van r.28 (geen trigger, uitbreiden is Carlo's besluit) blijft. Deze formulering gaat voor de schrapping van de task-brief-verwijzing door CHG-222 |
| werkmiddel slice-build | — | aanpak en `vanaf_wp` controleren, Neo-diep bij `oordeel` en fixrondes, vangnet, wrapper met `meting` in elke uitkomst |
| OPEN-240, OPEN-245 | meetpunten eerste echte slice | verwijzing naar OPEN-257 |
| ASM-292, ASM-293, OPEN-257, FND-314, FND-315, PRP-262..264 | — | nieuw (§5) |

**Nieuwe criteria van GOV-46** (herkomst: 09 §7, P2-13; CHG-221):
- *Binnen de grens, geen akkoord nodig:* elke agent met het model en de effort uit zijn definitie, en wat ROL-01 al apart goedkeurde (B-210 vraag 17: de AC-verificatie van Trace op Sonnet medium). De hoofdsessie (AGT-08) heeft geen definitie; Carlo kiest haar model zelf (09 r.187), dus zij valt bewust buiten deze regel. Neo-diep (AGT-21, Opus high) voor: authenticatie, autorisatie, RLS of tenant-isolatie; een migratie met bestaande data; prestatiewerk met echte metingen; een hardnekkige fout na twee fixpogingen; een stop van Neo, in PRC-39 via het vangnet [v94]; gelijktijdige toegang tot dezelfde gegevens, foutafhandeling bij een extern systeem en werkpakketten die op twee of meer andere voortbouwen (punt 4-6 van §2 A) [v92]; elke fixronde [v93].
- *Boven de grens, ROL-01 beslist:* een duurder model of hogere effort dan hierboven; Neo-diep om een andere reden; een extra Opus-aanroep buiten de standaardflow; een lager model of lagere effort voor een toetser die in zijn definitie beschermd is (Sentinel, Atlas, Trace).
- *Criteria voor het akkoord:* binnen budget; nut.

Ronde 3 en de extra ronde na ronde 3 staan er niet meer in (feit 10). Bij de doorvoer laat Socrates de [vN]-markeringen weg: het register krijgt alleen de besloten stand (B-215).

### 3.2 PRC-39 1.3
| Element | Nu | Nieuw |
| --- | --- | --- |
| ACT-39.5 | output zonder aanpak | output met aanpak per werkpakket [v91] |
| XS5 | geen regel voor de aanpak | aanpak ontbreekt of ongeldig → GEBLOKKEERD [v91]; `vanaf_wp` onbekend → GEBLOKKEERD [v95] |
| ACT-39.8 | R AGT-30 | AGT-30 of AGT-21 volgens de aanpak [v91] |
| XS8 | "productvraag … → WACHT_OP_CARLO; fout → GEBLOKKEERD" | eerst: `diep_nodig` bij AGT-30 → één keer ACT-39.8 met AGT-21 [v94]; dan productvraag en fout zoals nu |
| ACT-39.12 | R AGT-30 | AGT-21 [v93] |
| ACT-39.22 | conflict AGT-30 | conflict AGT-21 [v93] |
| Diagram, lane "Neo (AGT-30)" | één lane | "Neo of Neo-diep (AGT-30, AGT-21)" [v91, v93, v94] |
| Legenda | noemt AGT-21 niet | AGT-21 Neo-diep erbij [v91, v93, v94] |

### 3.3 Eindontwerp 0.17 en overzichten
- Eindontwerp: de lane van Neo [v91, v93, v94], ACT-39.8 [v91], 39.12 en 39.22 [v93], XS5 [v91, v95] en XS8 [v94] zoals in §3.2; ACT-02.9 "Werkpakketten" (r.296): Atlas zet Aanpak en Reden [v91]; in de weergave van Loop 1 bij "slice-spec samenstellen": aanpak per werkpakket [v91]; GOV-31 (r.380) [v91] en GOV-46 (r.386) [v92, v93, v94].
- `overzichten/verantwoordelijkheden.md`: r.38, r.42, r.43 en r.78 (de RACI van ACT-39.8, 39.12, 39.22 en AGT-21 zoals in §3.1), GOV-31 (r.60) en GOV-46 (r.66).
- `overzichten/activiteit-skillmatrix.md` r.42, r.46, r.58 en `overzichten/agent-skillmatrix.md` (AGT-21, AGT-30): de skills en bouwers zoals in §3.1.
- Weergave van de criteria: in de kolommen van GOV-31 en GOV-46 een korte weergave met verwijzing naar het register (bijvoorbeeld GOV-46: "modelgrens: zie register GOV-46; budget, nut"), niet de volledige tekst.

## 4. Doorvoer, in volgorde
CHG-221 rust op CHG-219 en CHG-220; hun doorvoer loopt deels nog (`docs/dev-loop/organisatie/doorvoerlijst.md`). Voer CHG-221 door na die stappen, of gebundeld ermee.

**Afstemming met CHG-222.** Beide voorstellen verhogen het register vanaf 0.17 en het eindontwerp vanaf 0.17: de eerste doorvoer maakt 0.18, de tweede 0.19, en de tweede doorvoerder vergelijkt eerst met de stand na de eerste. Beide raken `ontwerp-controle`, AGT-30 (r.169) en risk-triggers, in verschillende velden of regels; voor risk-triggers r.28 gaat de formulering van CHG-221 voor. Afstemmingspunten die CHG-222 in zijn eigen voorstel regelt: zijn §F laat `00`..`09` ongewijzigd, maar CHG-221 wijzigt verwijzingen in 02-agents (stap 2; 02-agents is niet als historisch gemarkeerd); en CHG-222 zegt dat het sjabloon van slice-spec niet verandert, terwijl CHG-221 de kolommen Aanpak en Reden toevoegt. Neo-licht en de andere agents die CHG-222 afschaft, regelt CHG-222.

| Stap | Bestand | Beschermd | Wie |
| --- | --- | --- | --- |
| 1 | `agents/atlas/skills/architect-implementation-plan` (sjabloon §5-§7, criterium, kwaliteitscriteria), `slice-spec` (sjabloon §3, werkwijze 3, kwaliteitscriteria), `ontwerp-controle` (rijen implementatieplan en slice-spec); `agents/devloop/skills/risk-triggers` r.22 en r.28 (in afstemming met CHG-222). Let op: `architect-implementation-plan` en `ontwerp-controle` hebben al niet-gecommitte wijzigingen in de werkboom (PRP-256), en `slice-spec` staat nog niet in git; die eerst afronden. socrates-licht controleert de wijziging van `ontwerp-controle` | nee (skills) | Atlas (Atlas-skills), na go; risk-triggers: dezelfde doorvoerder als CHG-222 |
| 2 | `docs/dev-loop/02-agents.md` r.222 (AGT-21 "Inzet in de loop") en r.227 ("Neo stopt: herplan met Neo-diep … binnen de modelgrens", het oude mechanisme van de variantwissel): beide verwijzen naar de criteria van GOV-46 in het register, zonder eigen lijst; r.227 noemt voor de slice-loop het vangnet. r.226 en r.230 (variant uit de taakbrief, bij ronde 3 altijd Neo-diep) krijgen de regel "in de slice-loop: aanpak per werkpakket, zie PRC-39 en CHG-221". `09-pilot-en-bediening.md` blijft ongewijzigd (historisch) | nee | Socrates, na go |
| 3 | `docs/dev-loop/organisatie/processen/PRC-39-slice-build.md` (1.3 → 1.4) | nee | Socrates, na go |
| 4 | `docs/dev-loop/organisatie/`: `register.yaml` (0.17 → 0.18 of 0.19, zie afstemming; ook slice-spec van "nieuw (werknaam)" naar de bestaande skill), overzichten (ook `verantwoordelijkheden.md` r.60 en r.66), `doorvoerlijst.md`, `voorstellen.md` (PRP-262..264), `bevindingen.md` (FND-314, FND-315), `open-vragen.md` (vragen 91-95, ASM-292, ASM-293, OPEN-257), `wijzigingen.md`. In GOV-46 alleen de besloten stand (B-215), zonder [vN] | nee | Socrates, na go |
| 5 | `docs/dev-loop/organisatie/eindontwerp.html` (ook r.380 en r.386) | nee | Socrates (`bpmn-eindontwerp`) |
| 6 | `docs/dev-loop/werkmiddelen-staging/slice-build/slice-build.js` (wrapper met `meting`, controles op aanpak en `vanaf_wp`, Neo-diep, vangnet); `test-slice-build.mjs` (de fake op r.7 houdt ook `o.agentType` bij; de fixture `ok()` r.12-26 krijgt `aanpak: 'standaard'` per werkpakket; tests op label: `oordeel` → `neo-diep-<wp>`, fixrondes op Neo-diep, vangnet met `neo-diep-herstart-<wp>`, `diep_nodig` vóór productvraag, ontbrekende en ongeldige aanpak, onbekende `vanaf_wp`, `meting` ook bij een vroege uitgang); `README.md` (veld `meting`; vuile werkmap na een stop in het vangnet). Let op: deze drie bestanden hebben al niet-gecommitte wijzigingen; die eerst afronden en committen na go van Carlo. Daarna opnieuw kopiëren naar `~/.claude/workflows/slice-build.js` en de sha256 van beide vergelijken | nee | hoofdsessie, met review |

**Beschermde bestanden: geen nodig.** `neo.md`, `neo-diep.md`, `atlas.md` en `sentinel.md` veranderen niet: model en effort staan op de aanroep in slice-build.js, het stopsignaal (C) zit in de prompt en het schema. `backlog-manager.md` wordt niet geraakt.

## 5. Aannames, open vragen, bevindingen, voorstellen
| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-292 | aanname | Het criterium van §2 A vangt het werk dat Neo-diep nodig heeft. Weerlegd als een P0/P1 van Sentinel bij een `standaard`-werkpakket onder een punt van het criterium valt (meting per werkpakket, OPEN-257). Of `oordeel` te vaak is gekozen, toetst de meting niet | open, te meten (OPEN-257) |
| ASM-293 | aanname | Bij het vangnet gaat Neo-diep verder op de stand van de slice-werkmap na de eerste poging (commits én niet-gecommitte wijzigingen van Neo), zonder terugdraaien; de prompt zegt dat die werkboom van de loop is en geeft `diep_reden` mee. neo-diep.md heeft geen expliciete uitzondering (feit 12): te testen bij de doorvoer | open, te testen bij de doorvoer |
| OPEN-257 | open | Meetpunt eerste echte slice: per werkpakket aanpak, bouwer(s), commits en de P0/P1 van Sentinel (via de bestanden van die commits); per fixronde de bron; samengevoegd over alle runs van de slice (hoofdsessie meet, ROL-01 oordeelt) | open (B-215, vraag 95) |
| FND-314 | hiaat | De slice-loop kiest nooit Neo-diep: geen keuzemoment, en een stop van Neo wordt `GEBLOKKEERD` (feit 3, 5) | voorstel PRP-262, PRP-263 |
| FND-315 | hiaat | De uitkomst van slice-build laat geen meting per werkpakket toe: bevindingen zonder werkpakket, fixrondes slicebreed, P0/P1 en vroege uitgangen zonder meetgegevens (feit 11) | voorstel PRP-264 |
| PRP-262 | voorstel | Veld `aanpak` (Atlas-skills), §5 en §6 per item, de keuze van Neo of Neo-diep in slice-build en de modelgrens in GOV-46 (§2 A, B; §3.1) | goedgekeurd (B-215, vraag 91, 92, 93); nog niet doorgevoerd |
| PRP-263 | voorstel | Vangnet `diep_nodig` (§2 C) | goedgekeurd (B-215, vraag 94); nog niet doorgevoerd |
| PRP-264 | voorstel | Wrapper met `meting` per werkpakket en per fixronde in elke uitkomst van slice-build, controle op `vanaf_wp` (§2 D) | goedgekeurd (B-215, vraag 95); nog niet doorgevoerd |

## 6. Vragen aan Carlo
**Beantwoord op 2026-12-22 (B-215), alle vijf volgens het advies; zie "Akkoord" bovenaan.** De vragen staan hieronder zoals ze gesteld zijn; de takken "bij nee" zijn vervallen.

91. Het gaat om wie kiest tussen Neo en Neo-diep: Atlas zet bij elk werkpakket verplicht "standaard" of "oordeel" met de reden, volgens een vaste regel (oordeel bij inloggen of rechten, scheiding tussen klanten, migraties met bestaande data, prestaties met echte metingen, en wat je bij vraag 92 kiest). Advies: ja. Bij nee bouwt Neo (Sonnet medium) elk werkpakket, vervalt vraag 92, en komt Neo-diep er alleen bij in fixrondes (herstel na een afkeuring van controle of review) en in het vangnet (herstart als Neo een werkpakket niet af krijgt), als je vraag 93 en 94 met ja beantwoordt. Toelichting: je ziet de keuze in de spec (het document met de slice dat jij merget), en die merge geldt ook voor de keuze.
92. Het gaat om wat Neo-diep (Opus high) vooraf mag bouwen zonder dat je per werkpakket akkoord geeft: nu mag dat alleen bij inloggen of rechten, scheiding tussen klanten, migraties en prestaties. Erbij komen: (a) gelijktijdige toegang tot dezelfde gegevens, (b) een koppeling met een extern systeem, webhook, bestand of queue waarbij het werkpakket zelf bepaalt wat er bij time-out, fout of herhaling gebeurt, en (c) een werkpakket dat op twee of meer andere voortbouwt (de schermpakketten met voorbeeldgegevens van de schermen die het bedient tellen niet mee); dat kost extra, zonder indicatie vooraf. Antwoord: alle drie, alleen de letters die je noemt, of geen. Advies: alle drie. Bij geen: alleen de vier bestaande soorten zijn "oordeel".
93. Het gaat om fixrondes (na de controles, een conflict met main, een rode CI of een ernstige reviewbevinding, hoogstens 2 per run): die draaien altijd op Neo-diep (Opus high), ook bij eenvoudig herstel; dat valt boven je grens en kost extra zonder indicatie vooraf. Advies: ja, want een fixronde volgt op iets wat al één keer misging. Bij nee herstelt Neo (Sonnet medium) zoals nu, en blokkeert een stop van Neo in een fixronde de run.
94. Het gaat om een vangnet: meldt Neo bij een "standaard"-werkpakket (bij nee op vraag 91: bij elk werkpakket) dat het Neo-diep nodig heeft, dan start de run het één keer opnieuw met Neo-diep, verder vanaf wat Neo al deed (ook wat nog niet in git staat). Advies: ja; de eerste poging is deels verspild, maar de run loopt niet vast. Bij nee blokkeert de run bij een stop van Neo; is vraag 91 ja, dan kan het werkpakket via een nieuwe spec-PR naar "oordeel"; is vraag 91 nee, dan is die uitweg er niet en blijft Neo-diep alleen in de fixrondes, als je vraag 93 met ja beantwoordt. Toelichting: stopt ook Neo-diep, dan vraagt de hoofdsessie jou of het halve werk als tussencommit bewaard blijft.
95. Het gaat om de meting in de eerste echte slice: per werkpakket vastleggen welke aanpak (zonder aanpak als vraag 91 nee is) en welke Neo het had, en welke ernstige Sentinel-bevindingen erbij horen, gekoppeld via de gewijzigde bestanden, ook als de run vroeg stopt of in delen loopt; per fixronde de oorzaak. Advies: ja; alleen zo is te zien of een "standaard"-werkpakket een ernstige bevinding kreeg die de regel had moeten vangen (niet of Neo-diep te vaak werd ingezet). Bij nee meet de run alleen aantallen per slice, en is de regel pas over meerdere slices ruw te toetsen.

## 7. Gereserveerde ID's
CHG-221; B-215 (besluit op vraag 91-95); ASM-292, ASM-293; OPEN-257; FND-314, FND-315; PRP-262..264; vragen 91-95. CHG-222 gebruikt daarna B-216, ASM-294..299, OPEN-258, FND-316..319, PRP-265..268 en vraag 96-104. Nummers die CHG-222 eerder gebruikte zijn vervallen en worden niet hergebruikt (ASM-300..302, FND-320..323, vraag 105). Daarna vrij, gelijk aan CHG-222 §7: CHG-223, B-217, ASM-303, OPEN-259, FND-324, PRP-269; vraag 106.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-21 | Opgesteld na de vraag van Carlo en het advies van de hoofdsessie | Socrates (AGT-02) |
| 0.2 | 2026-12-21 | Controle socrates-licht en atlas-licht verwerkt (criterium toetsbaar, meting per werkpakket, vangnet en schema uitgewerkt, doorvoer aangevuld). Besluiten van Carlo verwerkt: Neo-licht kan weg (vraag vervallen); de eis over Opus-effort geschrapt, met alles wat daarop rustte. Vragen 91-95 | Socrates (AGT-02) |
| 0.3 | 2026-12-21 | Hercontrole socrates-licht en atlas-licht verwerkt: vragen 91, 92 en 94 herschreven, volgorde van de vragen; WP-ID in §5 en §6 van het plan, punt 6 zonder eigen frontendpakketten; meting in elke uitkomst en over runs samengevoegd; modelgrens op één plek (register GOV-46; 09 is historisch); skill- en GOV-31-rijen erbij; Neo-licht-rijen weg (vervolg in CHG-222) | Socrates (AGT-02) |
| 0.4 | 2026-12-21 | Derde controle verwerkt: volledige criteriatekst van GOV-46 (zonder ronde 3, met de regel voor beschermde toetsers), AGT-21, OPEN-207 en 02-agents r.227 erbij; §5 en §6 van het plan als items met WP-ID's of `slice`; wrapper voor de meting, controle op `vanaf_wp`; weergaven van GOV-31 en GOV-46 in eindontwerp en overzicht; risk-triggers; afstemming met CHG-222; vragen 91, 92, 94 en 95 aangescherpt | Socrates (AGT-02) |
| 0.5 | 2026-12-21 | Vierde controle verwerkt: GOV-46 zonder de bijzin over goedkeuring op de aanroep (wel B-210 vraag 17; hoofdsessie bewust buiten de regel); extra ronde na ronde 3 vervallen; kolommen Aanpak en Reden; prompts, tests en commits als sha's; vuile werkmap na een stop in het vangnet via GOV-37; meer weergaven en verwijzingen (02-agents r.226, r.230; ACT-39.22 op twee plekken; risk-triggers in het Engels); afstemmingspunten met CHG-222 §F; vragen 91 en 92 in gewone woorden, 92 met antwoordopties | Socrates (AGT-02) |
| 1.0 | 2026-12-22 | Goedgekeurd door Carlo op vraag 91-95, alle volgens het advies (B-215); takken "bij ja" en "bij nee" vervangen door de besloten stand; ID's in §7 doorgeteld na CHG-222. Nog niet doorgevoerd | Socrates (AGT-02) |
