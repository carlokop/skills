# Voorstel CHG-225 – Jira-gaten en planbranch na de Loop 1-doorvoer

Status: **Goedgekeurd (2026-12-22, Carlo)** · Versie: 1.0 · Datum: 2026-12-22 · Door: Socrates (AGT-02) · Besluit B-219: vraag 153-158 alle ja volgens het advies; vraag 157 is de go op `backlog-manager.md`

| | |
| --- | --- |
| Rust op | `docs/dev-loop/organisatie/register.yaml` 0.22 (OPEN-267..270), `voorstel-chg-224.md` v1.0 (B-218; §9 voor de vrije ID's), `open-vragen.md`, `eindontwerp.html` 0.22. Skills en agentbestanden op commit 6cce511 (gelezen 2026-12-22): `agents/devloop/skills/jira-taakstroom/SKILL.md`, `agents/devloop/agents/backlog-manager.md`, `agents/devloop/TERMS.md`, `agents/socrates/skills/backlog-regie/SKILL.md`, `agents/socrates/skills/regie/SKILL.md`. Werkmiddel `docs/dev-loop/werkmiddelen-staging/worktree-lifecycle/worktree-lifecycle.py`. Model 1.0 `organisatie/register.yaml` (alleen gelezen) |
| Aanleiding | Opdracht van Carlo (2026-12-22, via de hoofdsessie): een klein eigen voorstel voor de drie Jira-gaten uit de doorvoer van CHG-224 (OPEN-267, OPEN-268, OPEN-269), met OPEN-270 als vierde punt |
| Wijzigt | De bestanden van §3 (vijf skill- en agentbestanden, twee `plugin.json`, het dev-loop-model met `eindontwerp.html`, en model 1.0 met een eigen kleine wijziging CHG-088, vraag 158). Geboekt in register 0.23 en de logboeken; doorvoer per stap in `doorvoerlijst.md`, deel CHG-225 |
| Controle | v0.1: socrates-licht en atlas-licht (2026-12-22); verwerkt in v0.2 (historie). v0.2: drie kleine punten van atlas-licht, verwerkt in v1.0 zonder nieuwe keuze |

**Legenda.** **AGT-08** hoofdsessie · **AGT-32** backlog-manager · **ROL-01** Carlo · **Create** = opdracht in `jira-taakstroom` die na het akkoord op het sliceplan het epic en de slice-taken maakt · **Inspect** = nieuwe opdracht die een Jira-project nagaat en de projecttabel vult (dit voorstel) · **Status** = opdracht die de status van een slice-taak zet · **projecttabel** = `.devloop/jira.json`, per machine en developer, buiten git · **planbranch** = branch van een plan-werkmap (Loop 1) · **r.N** = regel in het huidige bestand · **[vN]** = vraag N in §8.

## 1. Feiten

| # | Feit | Bron |
| --- | --- | --- |
| 1 | `jira-taakstroom` leest de projecttabel "at the start of every order". "First time (file missing)": cloud-id en account-id ophalen, "take one issue and get its transitions", elk doel aan een status koppelen, het bestand schrijven, dan `git check-ignore`. In een leeg project is er geen issue | `jira-taakstroom` r.45-52 |
| 2 | Create maakt het eerste epic en de slice-taken van een nieuw project. Bij een leeg project bestaat de projecttabel dan nog niet, dus Create start "First time" en loopt vast op feit 1 | `jira-taakstroom` r.25, r.46; OPEN-267 |
| 3 | `backlog-regie` laat de backlog-manager het project "inspect" bij een nieuw of onbruikbaar project ("types, statuses and links per `devloop:jira-taakstroom`"); `jira-taakstroom` heeft geen opdracht Inspect (alleen Create, Read, Assign, Status, Done), en `backlog-manager.md` r.18 noemt er ook geen | `backlog-regie` r.66; `jira-taakstroom` r.23-29; `backlog-manager.md` r.18 |
| 4 | Create noemt titel, parent, koppelingen en pad, maar geen issuetype voor epic of slice-taak; de projecttabel heeft geen veld voor issuetypes; de toolslijst heeft geen tool om de issuetypes van een project te lezen | `jira-taakstroom` r.25, r.43, r.47-50; OPEN-268 |
| 5 | Model 1.0 ASM-126 noemt nog de typen Epic, Task en Sub-task en de status Tests; G-02.15 vraagt "typen en statussen volgens ASM-126". Sinds dev-loop B-211 bestaat Tests niet meer en sinds CHG-087 zijn er geen subtaken | `organisatie/register.yaml` ASM-126, G-02.15; `jira-taakstroom` r.17, r.19 |
| 6 | "niets te doen" staat als vast signaal van de backlog-manager in `TERMS.md` r.37 en in zijn eindbericht (`backlog-manager.md` r.42). Geen skill en geen stap leest het. Het kwam uit PRC-30 (vervallen); het signaal "laatste epic" is vervallen (B-213 vraag 80) en vervangen door de melding bij openen als alle slice-taken van een epic zijn opgepakt | Grep `agents/` (2026-12-22); PRC-30 r.7, r.10; OPEN-269; `voorstel-chg-224.md` feit 5 |
| 7 | Bij "niets" zonder goedgekeurde documenten ruimt de hoofdsessie de werkmap op; de lokale planbranch blijft staan. `worktree-lifecycle opruim` weigert `--branch-verwijderen` op een plan-werkmap, en een latere `maak-plan` met dezelfde branchnaam zonder `origin/<p>` weigert met `bestaat_lokaal`. Na een gewone spec-PR blijft de lokale planbranch ook staan | `backlog-regie` r.49; `regie` r.101; `worktree-lifecycle.py` r.669, r.879-880; OPEN-270 |
| 8 | De mapnaam is `plan-<slice>` (nieuw project `plan-SL-1`, wens `plan-<wens>`); de branchnaam volgt het patroon van het project. Een tweede doorloop voor dezelfde slice of wens krijgt dus dezelfde naam | `backlog-regie` r.47 |
| 9 | `git branch -d` toetst tegen HEAD (of de upstream); een planbranch heeft geen upstream en de hoofdworktree kan achterlopen op `origin/<basis>`, dus `-d` kan een al gemergde branch weigeren. Per klantrepo moeten alleen merge commits aanstaan (PRP-292): een gemergde planbranch is dan een voorganger van `origin/<basis>` | `worktree-lifecycle.py` r.959 (opruim gebruikt `-d`); PRP-292; git-documentatie (niet nagelezen in deze sessie) |
| 10 | Bestaat `origin/<p>` nog en is de lokale branch weg, dan start `maak-plan` de werkmap vanaf die oude `origin/<p>`, niet vanaf `origin/<basis>` | `worktree-lifecycle.py` r.656-660 |
| 11 | Een issue in To Do krijgt bij "get transitions" meestal geen overgang naar To Do zelf. Een nieuw Jira-project heeft standaard alleen To Do, In Progress en Done; In Review en Klaar voor merge ontbreken dan | toets atlas-licht (2026-12-22); niet zelf nagegaan in Jira |
| 12 | De melding bij openen kijkt alleen naar planbranches op origin die niet op main staan | `backlog-regie` r.37 |
| 13 | De Loop 1-weergave van het eindontwerp noemt "OPEN-267..269" als open werk | `eindontwerp.html` r.216 |

## 2. Voorstel

### A. Leeg Jira-project: Inspect, en statussen uit de eerste slice-taak (OPEN-267) [v153, v157]
1. **Nieuwe opdracht Inspect** in `jira-taakstroom` (de "inspect" uit `backlog-regie` r.66): project zoeken op sleutel; cloud-id en account-id; de issuetypes van het project (zie B); het koppeltype "wordt geblokkeerd door" (Blocks); de statussen van het project, als de koppeling die zonder issue kan lezen (ASM-322); deel 1 van de projecttabel schrijven. Uitkomst: bruikbaar, of wat ontbreekt. Ontbreekt een van de vijf statussen (To Do, In Progress, In Review, Klaar voor merge, Done), dan meldt Inspect dat vooraf; de hoofdsessie vraagt de gebruiker ze aan de workflow toe te voegen vóór de eerste bouwrun. Create wacht daar niet op.
2. **Projecttabel in twee delen.** Deel 1: project, cloud-id, account-id, `issuetype` (B). Deel 2: alleen de **status-id's** van de vijf statussen, geen overgangs-id's. Deel 2 vult de backlog-manager als onderdeel van Create, uit de eerste slice-taak die hij net maakte: To Do uit de status van dat issue, de andere uit `to.id` van zijn overgangen; ontbrekende statussen meldt hij (zie punt 1). Heeft het project al issues en is deel 2 er nog niet, dan vult Inspect deel 2 zo uit een bestaand issue. Een status zonder overgang vanuit To Do (de workflow staat die wissel vanuit To Do niet toe) is niet vooraf te bepalen: het id blijft leeg, de backlog-manager meldt de status als "niet vooraf te bepalen" en vult het id aan bij de eerste wissel naar die status (punt 4).
3. **Volgorde in Create** (r.25): eerst zoeken, dan alleen maken wat ontbreekt; dan deel 2 vullen uit de eerste net gemaakte slice-taak; dan teruglezen (sleutels, parents, koppelingen, status To Do).
4. **Status (en Done):** bij elke wissel leest de backlog-manager de overgangen van dat issue en kiest die met `to.id` gelijk aan de status-id uit deel 2. Is dat id nog leeg (punt 2), dan kiest hij de overgang naar de status met die naam en vult hij het id in deel 2 aan. Geen zo'n overgang: stoppen en melden. Read en Assign hebben alleen deel 1 en de status-id's nodig.
5. **Volgorde in `backlog-regie`** ("Na het akkoord op het sliceplan: Jira"): sleutel in de stand, Inspect, dan Create. Het teruglezen in Create (punt 3) is de enige leesronde: de hoofdsessie vergelijkt die uitkomst één keer met het sliceplan, zonder tweede leesronde in Jira. Inspect is de nagang uit G-02.15.
6. `backlog-manager.md` r.3 en r.18 noemen Inspect bij de vaste momenten van Loop 1 (beschermd bestand, [v157]).

### B. Issuetype voor epic en slice-taak (OPEN-268) [v154]
1. De projecttabel krijgt `"issuetype": {"epic": {"naam": "<naam>", "id": "<id>"}, "slicetaak": {"naam": "<naam>", "id": "<id>"}}`, gevuld door Inspect.
2. Keuze bij Inspect: **epic** = het type op epic-niveau; **slice-taak** = het type op het gewone niveau (geen subtaak) met de naam Task of Taak, niet Story of Bug. Is er voor een van beide niet precies één treffer, dan stopt de backlog-manager en vraagt de hoofdsessie het de gebruiker.
3. Create geeft het type mee met de naam uit de projecttabel (de Atlassian-tool neemt waarschijnlijk een typenaam, ASM-320); het id dient om bij het teruglezen te controleren dat het juiste type is gemaakt.
4. De toolslijst (r.43) krijgt de tool om de issuetypes van een project te lezen.

### C. Signaal "niets te doen" (OPEN-269) [v155, v157]
Schrappen: de rij in `TERMS.md` r.37 en "signals verbatim (`niets te doen`)" in `backlog-manager.md` r.42 ([v157]). De hoofdsessie ziet uit Read van een epic zelf of er nog werk is; de melding bij openen noemt een epic waarvan alle slice-taken zijn opgepakt (al zo in `backlog-regie`). Geen nieuwe lezer.

### D. Planbranch na het opruimen (OPEN-270) [v156]
1. **Lokaal, na elk opruimen van een plan-werkmap** (na de merge van de spec-PR, na de PR met alleen goedgekeurde documenten, en bij "niets" zonder goedgekeurde documenten): `git fetch origin`; dan `git merge-base --is-ancestor <planbranch> origin/<basis>`. Uitkomst 0 (ja): `git branch -D <planbranch>`. Uitkomst 1 (nee): de hoofdsessie vraagt de gebruiker of de branch met niet-gemergd werk weg mag; bij nee blijft hij staan en noemt de melding bij openen hem (zie punt 4). Elke andere uitkomst is een fout, geen "nee": stoppen en melden.
2. `-D` en niet `-d`, omdat `-d` tegen de hoofdworktree toetst (feit 9); de controle tegen `origin/<basis>` vervangt die toets.
3. **Remote.** Blijft `origin/<p>` na de merge staan, dan start een volgende `maak-plan` voor dezelfde slice vanaf die oude branch (feit 10). Daarom zet de gebruiker per klantrepo op GitHub "Automatically delete head branches" aan, naast "alleen merge commits" (PRP-292); dan verdwijnt de remote planbranch bij de merge (ASM-323). Staat de instelling uit en is `origin/<p>` er nog, dan meldt de hoofdsessie dat vóór `maak-plan` en kiest de gebruiker (zoals bij een open planbranch). Een planbranch die nooit gepusht is, heeft geen remote.
4. **Plekken:** `backlog-regie` r.49 (punt 4) en §2 "Planbranch en opruimen" (punt 1 met de uitkomsten 0, 1 en fout); `backlog-regie` r.37: de melding bij openen noemt ook een lokale planbranch die de gebruiker liet staan en een gemergde planbranch die nog op origin staat; `regie` r.101 ("the tool never deletes a planbranch" → wie hem dan verwijdert). Het werkmiddel verandert niet.

### E. Wat bewust niet verandert
- `worktree-lifecycle` (geen go op het werkmiddel nodig).
- Loop 2-teksten met oude begrippen (`TERMS.md` r.46 noemt nog Tests en labels; FND-331, B-218 vraag 145).
- OPEN-255 (v2-endpoint) blijft apart.

## 3. Geraakte rijen (pas na akkoord)

| Plek | Wat | Vraag |
| --- | --- | --- |
| `agents/devloop/skills/jira-taakstroom/SKILL.md` r.3, r.23-29 | beschrijving en opdracht Inspect (§2 A.1) | [v153] |
| idem r.25 | Create: zoeken, maken met de typenaam uit de tabel, deel 2 vullen uit de eerste net gemaakte slice-taak, teruglezen met type en status (§2 A.3, B.3) | [v153], [v154] |
| idem r.28, r.29, r.32 | Status en Done: overgang per wissel opzoeken via `to.id` (§2 A.4) | [v153] |
| idem r.43 | tool voor issuetypes (en voor projectstatussen als die er is) | [v153], [v154] |
| idem r.45-52 | projecttabel: deel 1 met `issuetype` (naam en id), deel 2 alleen status-id's; "First time" vervangen door Inspect | [v153], [v154] |
| `agents/devloop/TERMS.md` | r.37 weg | [v155] |
| `agents/devloop/agents/backlog-manager.md` (beschermd) | r.3 en r.18 Inspect; r.42 zonder signaal | [v157] |
| `agents/socrates/skills/backlog-regie/SKILL.md` | r.37 melding bij openen (lokale planbranch die bleef staan, remote die na de merge bleef staan); r.49 punt 4 en §2 "Planbranch en opruimen" (D.1 met de uitkomsten 0, 1 en fout); r.66-68: Inspect vóór Create | [v153], [v156] |
| `agents/socrates/skills/regie/SKILL.md` | r.101 "Opruimen": planbranch verwijderen volgens `backlog-regie` | [v156] |
| `agents/devloop/.claude-plugin/plugin.json`, `agents/socrates/.claude-plugin/plugin.json` | devloop 0.6.0 → 0.6.1, socrates 0.4.0 → 0.4.1 (één verhoging per commit, B-217 vraag 127) | [v158] |
| Dev-loop register 0.22 → 0.23 | meta; B-219; OPEN-267..270 beantwoord; skillrijen `jira-taakstroom`, `backlog-regie`, `regie`; AGT-32; ASM-319..323; korte namen | — |
| `eindontwerp.html` (dev-loop) r.216 | "OPEN-267..269" weg uit het open werk (na de doorvoer) | — |
| `voorstellen.md`, `open-vragen.md`, `wijzigingen.md`, `doorvoerlijst.md` | PRP-293..296 aangenomen; H153-H158; regel CHG-225; deel CHG-225 | — |
| Model 1.0 (`organisatie/`) | eigen kleine wijziging (CHG-088): ACT-02.59, ACT-02.60, ACT-02.67, G-02.15, ASM-126 (typen zonder Sub-task, statussen zonder Tests, issuetype met naam en id) | [v158] |

## 4. Doorvoer, in volgorde (elke stap na een go van Carlo)

| Stap | Wat | Wie |
| --- | --- | --- |
| 1 | Register 0.23 en logboeken; één commit | Socrates; commit aanroeper |
| 2 | Commit devloop: `jira-taakstroom`, `TERMS.md`, `backlog-manager.md` (alleen met go [v157]), `plugin.json` 0.6.1 | aanroeper; controle socrates-licht |
| 3 | Commit socrates: `backlog-regie`, `regie`, `plugin.json` 0.4.1 | Socrates; commit aanroeper; controle socrates-licht |
| 4 | Model 1.0 CHG-088 | Socrates |
| 5 | Plugins bijwerken in de installatie; per klantrepo "Automatically delete head branches" aan | Carlo |
| 6 | Proef in een leeg Jira-project: Inspect, Create, teruglezen, Status op één slice-taak | hoofdsessie, met Carlo |
| 7 | Eindontwerp r.216 bijwerken (geen nieuw akkoord, alleen weergave) | Socrates |

## 5. Test en terugdraaien
1. YAML-frontmatter van elk gewijzigd `SKILL.md` en agentbestand en `json.load` op elk `plugin.json`.
2. `grep -i "niets te doen"` in `agents/`: geen treffer.
3. De proef van stap 6 (§4). **Geslaagd:** projecttabel met deel 1 (met `issuetype`, naam en id) en deel 2 (status-id's), epic en slice-taken met het juiste type en status To Do, ontbrekende statussen gemeld, een statuswissel werkt. **Bij falen:** terugdraaien met `git revert` van commit 3 en 2 (in die volgorde); de oude werkwijze is dan weer een handmatig eerste issue.
4. Na een opgeruimde plan-werkmap: `git branch --list '<plan-prefix>*'` toont de branch niet meer; na een merge ook `git ls-remote --heads origin <planbranch>` niet.

## 6. Risico's

| Risico | Gevolg | Maatregel |
| --- | --- | --- |
| De Atlassian-koppeling heeft geen tool voor issuetypes of neemt geen typenaam (ASM-320) | Inspect of Create kan het type niet zetten | bij Inspect stoppen en melden; de proef van stap 6 bevestigt het |
| Een nieuw project mist In Review en Klaar voor merge (feit 11) | Status kan die wissels niet doen | Inspect of Create meldt het vooraf; de gebruiker voegt ze toe vóór de eerste bouwrun |
| `git branch -D` wordt door de auto mode-controle geweigerd | de branch blijft staan | melden; de gebruiker verwijdert hem of geeft toestemming |
| Squash-merge ondanks PRP-292 | `is-ancestor` geeft 1; de hoofdsessie vraagt onnodig | vraag aan de gebruiker, geen verlies |
| "Automatically delete head branches" staat uit | een volgende ronde voor dezelfde slice start vanaf de oude remote branch (feit 10) | melding vóór `maak-plan`; de gebruiker kiest (D.3) |

## 7. Aannames, open vragen, voorstellen

| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-319 | aanname | Create heeft de status-id's niet nodig om te maken: een nieuw issue start in de beginstatus van het project, en het teruglezen controleert dat die To Do is | bevestigd (B-219 vraag 153) |
| ASM-320 | aanname | De Atlassian-koppeling heeft een tool om de issuetypes van een project te lezen, en de tool om een issue te maken neemt een typenaam; niet nagegaan in deze sessie | te bevestigen bij de proef (§4 stap 6) |
| ASM-321 | aanname | Een planbranch die een voorganger is van `origin/<basis>` heeft geen werk dat niet op main staat; `git branch -D` verliest dan niets | bevestigd (B-219 vraag 156) |
| ASM-322 | aanname | De koppeling kan de statussen van een project lezen zonder issue; anders meldt Create de ontbrekende statussen direct na het vullen van deel 2 | te bevestigen bij de proef (§4 stap 6) |
| ASM-323 | aanname | Met "Automatically delete head branches" verwijdert GitHub de remote planbranch na de merge van een PR | bevestigd (B-219 vraag 156); of het ook geldt bij een merge via de terminal: §10 |
| OPEN-267 | open | Leeg Jira-project: Create vóór de projecttabel | beantwoord (B-219 vraag 153, 157): PRP-293 |
| OPEN-268 | open | Issuetype voor epic en slice-taak | beantwoord (B-219 vraag 154): PRP-294 |
| OPEN-269 | open | Signaal "niets te doen" zonder lezer | beantwoord (B-219 vraag 155, 157): PRP-295 |
| OPEN-270 | open | Lokale planbranch blijft staan | beantwoord (B-219 vraag 156): PRP-296 |
| PRP-293 | voorstel | Inspect, projecttabel in twee delen (deel 2 alleen status-id's, gevuld in Create), overgang per wissel via `to.id` (§2 A) | aangenomen (B-219 vraag 153, 157) |
| PRP-294 | voorstel | Issuetype met naam en id in de projecttabel; epic = epic-niveau, slice-taak = Task of Taak op het gewone niveau (§2 B) | aangenomen (B-219 vraag 154) |
| PRP-295 | voorstel | Signaal "niets te doen" schrappen (§2 C) | aangenomen (B-219 vraag 155, 157) |
| PRP-296 | voorstel | Lokale planbranch verwijderen na elk opruimen als hij op main staat; remote via de GitHub-instelling (§2 D) | aangenomen (B-219 vraag 156) |

## 8. Vragen aan Carlo
Samen het akkoord op dit voorstel; vraag 157 is de go op één beschermd agentbestand. Verdeling: ronde 1: 153, 154, 155, 156; ronde 2: 157, 158. **Beantwoord 2026-12-22 (B-219):** alle zes ja volgens het advies; geen nacontrole nodig.

153. Het gaat om een nieuw, leeg Jira-project: de backlog-manager legt eerst vast wat zonder issue te lezen is (project, account, issuetypes), maakt dan het epic en de slice-taken, leest daarna uit de eerste slice-taak welke statussen er zijn, en zoekt bij elke statuswissel op dat moment de juiste overgang op; ontbreken In Review of Klaar voor merge (een nieuw project heeft ze meestal niet), dan vraagt hij jou ze toe te voegen vóór de eerste bouw. Advies: ja; zo lukt de eerste keer zonder handwerk. Bij nee maak je in elk nieuw project eerst zelf één issue en de statussen aan, en blijft de werkwijze van nu.
154. Het gaat om het soort Jira-issue: een epic wordt het epic-type van het project en een slice-taak het gewone type Taak (Task), geen Story of subtaak; de backlog-manager legt naam en nummer per project vast en vraagt het jou als er niet precies één past. Advies: ja; "taak" past bij de slice-taak uit je eerdere besluit. Bij nee noem je het type dat je wilt (bijvoorbeeld Story); de rest blijft gelijk.
155. Het gaat om het vaste bericht "niets te doen" van de backlog-manager: niemand leest het nog, dus het gaat weg uit de woordenlijst en uit zijn agentbestand. Advies: ja; de melding bij openen noemt al een epic waarvan alles is opgepakt. Bij nee krijgt het een lezer in de melding bij openen.
156. Het gaat om de branch van een afgeronde ronde van Loop 1: de hoofdsessie verwijdert hem lokaal na het opruimen als al zijn werk op main staat (anders vraagt ze het jou), en jij zet per klantrepo op GitHub aan dat een gemergde branch vanzelf verdwijnt. Advies: ja; anders kan een latere ronde voor dezelfde slice niet starten, of start hij op een oude versie. Bij nee blijven de branches staan en haal je ze zelf weg voordat die slice opnieuw kan.
157. Het gaat om het beschermde bestand van de backlog-manager: de nieuwe opdracht om een project na te gaan komt erin, en "niets te doen" gaat eruit. Advies: ja. Bij nee geeft de hoofdsessie die opdracht los mee en blijft het bericht in het bestand staan.
158. Het gaat om de doorvoer: per plugin één vastlegging (devloop 0.6.1, socrates 0.4.1), daarna een proef in een leeg Jira-project, en model 1.0 volgt met een eigen kleine wijziging (Jira-typen en statussen, opruimen van de branch). Advies: ja. Bij nee zeg je welke volgorde; zonder die wijziging noemt model 1.0 nog subtaken en de status Tests.

## 9. Gereserveerde ID's
CHG-225; B-219 (besluit op vraag 153-158); ASM-319..323; PRP-293..296; vragen 153-158. Gebruikt: OPEN-267..270 (bestonden al). Geen nieuwe OPEN of FND. Daarna vrij: B-220 niet hergebruiken (vervallen, `voorstel-chg-224.md` §9), dus B-221, ASM-324, OPEN-271, FND-341, PRP-297, vraag 159. Model 1.0 (vraag 158): CHG-088, B-63 (register model 1.0 `vrije_ids`).

## 10. Niet gecontroleerd
- Of de Atlassian-koppeling een tool heeft om issuetypes en projectstatussen te lezen, en of de tool voor een nieuw issue een typenaam neemt (ASM-320, ASM-322).
- Welke overgangen een issue in To Do teruggeeft, en welke statussen een nieuw team- of company-managed project heeft (feit 11 komt uit de toets van atlas-licht).
- Of de auto mode-controle `git branch -D` op een planbranch toestaat.
- Of "Automatically delete head branches" ook geldt als Carlo via de terminal merget (ASM-323).
- Of lopende klantprojecten al een projecttabel hebben met overgangs-id's en zonder `issuetype`; dan vult de eerste Inspect die aan (niet nagegaan).
- `bpmn-modelcontrole` is niet als aparte controle gedraaid.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-22 | Opgesteld na de opdracht van Carlo (OPEN-267..270) | Socrates (AGT-02) |
| 0.2 | 2026-12-22 | Controle socrates-licht en atlas-licht verwerkt. atlas-licht: slice-taak = Task of Taak op het gewone niveau, epic = epic-niveau, anders vragen (B.2); `issuetype` met naam en id, Create met de naam (B.1, B.3, ASM-320); volgorde in Create: maken, deel 2 vullen, teruglezen (A.3); deel 2 alleen status-id's, overgang per wissel via `to.id`, ontbrekende statussen vooraf melden (A.1, A.2, A.4, feit 11, ASM-322); `is-ancestor` met uitkomst 0, 1 of fout (D.1); remote planbranch en "Automatically delete head branches" (D.3, feit 10, ASM-323, vraag 156); `backlog-regie` r.37 in §3 (feit 12). socrates-licht: PRP-293 ook vraag 157; wie en wanneer deel 2 vult (A.2); §3 gesplitst per regelblok van `jira-taakstroom`; feit 9 "moeten aanstaan"; `eindontwerp.html` r.216 in §3 en §4 (feit 13); telling van de geraakte bestanden in de kop. Vraag 153, 154 en 156 herschreven | Socrates (AGT-02) |
| 1.0 | 2026-12-22 | Goedgekeurd door Carlo (B-219): vraag 153-158 alle ja volgens het advies, met de go op `backlog-manager.md` (157). Vooraf drie kleine punten van atlas-licht verwerkt, zonder nieuwe keuze: een status zonder overgang vanuit To Do is "niet vooraf te bepalen" en krijgt zijn id bij de eerste wissel (A.2, A.4); ASM-319 "om te maken"; het teruglezen in A.3 en A.5 is één leesronde (A.5). §7 met de stand na het besluit | Socrates (AGT-02) |
