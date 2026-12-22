# Voorstel CHG-222 – Neo-licht, Morpheus en simplicity-guard uit het model

Status: **Goedgekeurd (2026-12-22, Carlo)**, B-216, op vraag 96-104 · Versie: 1.0 · Datum: 2026-12-22 · Door: Socrates (AGT-02) · Model doorgevoerd op 2026-12-22 na de go van Carlo (register 0.19, overzichten, eindontwerp 0.19; §4 stap 1 en 2); skills, agentbestanden, plugins en README nog niet (doorvoerlijst, deel CHG-222)

**Akkoord.** Carlo beantwoordde op 2026-12-22 in de sessie alle negen vragen volgens het advies met ja (B-216):
- 96: Neo-licht, Morpheus en simplicity-guard gaan uit het model;
- 97: atlas-licht doet de eenvoudscheck;
- 98: de werkinstructie van simplicity-guard komt in de controlelijst van atlas-licht;
- 99: de drie niet-gebruikte werkinstructies van Morpheus worden samen met hem verwijderd;
- 100: de verwijzingen naar Neo-licht in neo.md en skill-router worden aangepast, met go per bestand;
- 101: de Morpheus-teksten gaan mee in de Loop 1-doorvoer, en Morpheus gaat daarna weg;
- 102: oudere documenten worden niet herschreven;
- 103: de hulpscripts blijven ongewijzigd;
- 104: de plugin-versies gaan omhoog.

De doorvoer volgt met een aparte go van Carlo (§4); beschermde bestanden (`neo.md`, `neo-licht.md`, `atlas.md`, `backlog-manager.md`) alleen na een go per bestand.

| | |
| --- | --- |
| Rust op | `docs/dev-loop/organisatie/`: `register.yaml` 0.17 (B-214), `eindontwerp.html` 0.17 (B-214), `doorvoerlijst.md` 0.17, overzichten 0.17, `ORGANISATIE.md` 0.17, `open-vragen.md`, `bevindingen.md`; `voorstel-chg-221.md` v1.0, Goedgekeurd 2026-12-22 (alleen gelezen). Model 1.0 `organisatie/register.yaml` (alleen gelezen). Agentbestanden `neo-licht.md`, `morpheus.md`, `simplicity-guard.md`, `neo.md`, `atlas.md`, `atlas-licht.md`, `backlog-manager.md`. Skills in `agents/devloop/skills/`, `agents/atlas/skills/` (o.a. `ontwerp-controle`, `slice-spec`), `agents/socrates/skills/`, `agents/neo/skills/` (werkmap met niet-gecommitte wijzigingen, gelezen 2026-12-21) |
| Aanleiding | Besluit van Carlo in de sessie (2026-12-21): "houd neo-diep aan, die is nodig voor kritische taken. neo-light, morpheus, simplicity guard kunnen weg." Carlo zei ook dat volgens hem Atlas de taken van Morpheus heeft overgenomen en dat het eindontwerp dat laat zien; dat klopt met feit 3 en 4 |
| Wijzigt | Nog niets. Na de go van Carlo op de doorvoer: register, eindontwerp, overzichten, doorvoerlijst, open-vragen en de skills (§4). Agentbestanden alleen na een go per bestand |
| Controle | socrates-licht en atlas-licht op v0.1 en v0.2 (2026-12-21); bevindingen verwerkt in v0.2 en v0.3 |

**Legenda.** Codes zoals in voorstel CHG-219 en CHG-220. **AGT-20** Neo-licht (bouwer op Haiku) · **AGT-21** Neo-diep (bouwer op Opus high) · **AGT-22** Morpheus (tech lead, was task-planner) · **AGT-23** simplicity-guard (eenvoudscontrole) · **AGT-10** atlas-licht (controleur van het werk van Atlas) · **ROL-09** controleur (tweede lezer) · **ROL-20** taakplanner · **ROL-21** eenvoudscontroleur · **ACT-21.2** plan op eenvoud toetsen · **GOV-31** spec-PR mergen (akkoord op de slice) · **GOV-46** model boven grens goedkeuren · **Eenvoudscheck** = de regel "eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen; onderengineering: ja of nee" bij GOV-31 · **Uit het model** = in het register `vervallen`, uit het eindontwerp en uit de werkwijze; het bestand blijft tot een go om het te verwijderen · **Beschermd** = wijzigen alleen na een go van Carlo per bestand. **[vN]** = vraag N in §6.

**Neo-diep blijft.** Zijn inzet in de slice-loop regelt voorstel CHG-221; dit voorstel verandert niets aan Neo-diep.

## 1. Feiten

| # | Feit | Bron |
| --- | --- | --- |
| 1 | Carlo besloot dat Neo-diep blijft en dat Neo-licht, Morpheus en simplicity-guard weg kunnen | sessie 2026-12-21 (via de hoofdsessie) |
| 2 | **Morpheus heeft geen taak in Loop 2** sinds CHG-219 (taakbrief, triage, hersteltaken vervallen). Zijn Loop 2-stappen (ACT-31.3, 33.5, 33.6, 38.3, 27.8; `morpheus.md` r.32-37) horen bij PRC-30..38, die vervallen zijn | register r.153, r.175; RACI r.626, r.647, r.648 (vervallen) |
| 3 | **Loop 1:** in de weergave van eindontwerp 0.17 stelt Atlas de spec samen ("slice-spec (nieuw, Atlas)"); backlog-items maken (ACT-02.11) vervalt. Morpheus heeft geen lane, alleen een naam in de lijst. Het akkoord op het eindontwerp geldt ook voor de Loop 1-wijzigingen (vraag 81) | `eindontwerp.html` r.144, r.278; B-214 |
| 4 | Model 1.0 noemt Morpheus niet. B-31: "Geen aparte tech lead. Atlas doet ook het program design en atlas-licht controleert dat." Morpheus kwam in Loop 1 via CHG-215 (ACT-02.62, 02.11, 03.7) | `organisatie/register.yaml` r.47 (Grep "morpheus": 0); `morpheus.md` r.27-30 |
| 5 | De huidige Loop 1-teksten beschrijven Morpheus nog: `regie` (r.3, 8, 20, 22, 50-54, 61, 63, 68-70, 83, 93, 106, 112, 124; r.22 start `devloop:morpheus`), `backlog-regie` (r.8, 18, 84, 93; r.94 "allowlists van `task-brief`"), `vragen-en-akkoordrondes` (socrates en atlas, r.8, 16, 36, 62), `architect-clarification` (r.3, 14, 26), `architect-componentontwerp` (r.26), `architect-implementation-plan` (r.3, 150, 152, 201, 210), `uml-class-diagram` (r.123-125), `atlas.md` (r.3, 20, 44, 45, 85, 97). Model 1.0 r.17 (`openstaand_chg081`) noemt task-brief en task-planner. De herschrijving van die teksten staat in de doorvoerlijst (deel CHG-219 stap 2 en 6; FND-298) en wacht op een go | Grep 2026-12-21; `doorvoerlijst.md` r.69, r.73, r.80 |
| 6 | **simplicity-guard** werkt alleen in plan-modus en krijgt alleen documenten, nooit de redenering van de opsteller. Hij toetst het plan op eenvoud en scope (ACT-21.2) en levert de eenvoudscheck voor GOV-31 (criterium "eenvoudscheck verwerkt; onaantastbare eisen niet geschrapt"; escalatie "onenigheid tussen eenvoudscheck en opsteller beslist ROL-01") | `simplicity-guard.md` r.3, r.13, r.27, r.35; register r.154, r.176, r.364, r.542, r.543, r.714 |
| 7 | **Geen skill of werkmiddel start simplicity-guard.** Hij staat buiten zijn eigen bestanden alleen in `agents/devloop/README.md` r.10 en `.claude-plugin/marketplace.json` r.36; `TERMS.md` r.40 noemt alleen de kop "eenvoudscheck". `slice-spec` laat atlas-licht de spec vóór de merge controleren met `ontwerp-controle`; die heeft geen rij over eenvoud. De eenvoudscheck van GOV-31 heeft dus in de praktijk geen uitvoerder | Grep in `agents/`; `slice-spec/SKILL.md` r.70, r.90; `ontwerp-controle/SKILL.md` |
| 8 | `simplicity-review`: oordeelt per bevinding SCHRAPPEN, VEREENVOUDIGEN of RECHTVAARDIGEN (r.26-31); uitvoerregel eenvoudscheck en onderengineering (r.32); onaantastbaar: security, toegankelijkheid, backup en rollback, minimale observability, Definition of Done, tests voor criteria (r.34-35); input "simplest alternative" en "complexity budget", standaard nul (r.18, r.24). Alleen AGT-23 gebruikt hem | skill; register r.335 |
| 9 | `ontwerp-controle`: atlas-licht controleert volledigheid, samenhang en herleidbaarheid; "Of een keuze de beste is, beoordeelt de gebruiker, niet jij" (r.8); "De uitslag oordeelt niet of een keuze de beste is" (r.55). Input: ook de open vragen van Atlas (r.14). atlas-licht wijzigt niets bij een controle (`atlas-licht.md` r.25) | `ontwerp-controle/SKILL.md`; `atlas-licht.md` |
| 10 | De hoofdsessie opent de spec-PR (`slice-spec` r.70). Het sjabloon van de spec heeft geen veld voor de eenvoudscheck (r.25-61). Geen Atlas-document noemt een complexiteitsbudget of een "eenvoudigste alternatief" | `slice-spec/SKILL.md`; Grep in `agents/atlas/` |
| 11 | AGT-10 bezet ROL-09 (r.174). Model 1.0: ROL-09 controleert vóór het akkoord (ASM-87); ACT-03.6 (controle uitvoeren) kent geen eenvoudscheck. In het eindontwerp bestaat lane CTL ("Controleur (licht)", AGT-09, AGT-10, r.156); ACT-21.1 heeft al controleur AGT-09, AGT-10 (register r.541) | register r.174, r.541; `organisatie/register.yaml` r.274; `eindontwerp.html` r.156 |
| 12 | In het eindontwerp heeft simplicity-guard lane SG in PRC-21 met ACT-21.2, en is hij controleur bij ACT-21.3 | `eindontwerp.html` r.155, r.211, r.216, r.217 |
| 13 | **Neo-licht**: Haiku medium, alleen mechanisch werk met voorbeeld en controlecommando. Geen voorgeladen of eigen skills; laadt de skills uit de opdracht en bouwt volgens ponytail. Geen inzet in PRC-39: slice-build start alleen `neo:neo` | `neo-licht.md` r.4-5, r.13-18, r.47; register r.170; `agent-skillmatrix.md` r.16; `voorstel-chg-221.md` feit 3 |
| 14 | **Regel behoud_skills (CHG-220e, B-214):** Neo, Neo-licht en Neo-diep behouden al hun skills; een wijziging mag alleen toevoegen. Afschaffen van Neo-licht botst met die regel voor AGT-20. Neo-licht heeft geen eigen skills, dus er verdwijnt geen skill | register r.169-171; `doorvoerlijst.md` r.74 |
| 15 | Neo-licht wordt genoemd in `neo.md` r.3, r.34 (beschermd), `skill-router` r.74, `stack-dotnet` r.3, `stack-nextjs` r.3, `verification-before-completion` r.3, `task-brief` r.26, r.78, `backlog-manager.md` r.21, register r.169 (AGT-30 `chg208`: "neo.md, neo-licht.md, neo-diep.md r.6"), `agents/neo/.claude-plugin/plugin.json` r.4, `.claude-plugin/marketplace.json` r.16, `README.md` r.11. `neo-diep.md` noemt Neo-licht niet | Grep 2026-12-21 |
| 16 | `task-allocation`, `task-brief` en `review-triage` zeggen "Not used in the slice loop … Kept for reference only" (in de werkmap, nog niet gecommit); in het register vervallen. Alleen `morpheus.md` laadt ze (r.8-10). `verdict-normalization` heeft dezelfde melding, maar zijn gebruiker is de hoofdsessie | skills r.3, r.6; register r.332, r.333, r.350, r.355; git status |
| 17 | `risk-triggers` gebruiken ook de hoofdsessie (ACT-27.5, ACT-39.17) en Atlas; `planning-and-task-breakdown` (extern) ook Atlas; `code-simplification` en `ponytail` ook Neo en Neo-diep | register r.306, r.316, r.334, r.351; `activiteit-skillmatrix.md` r.24, r.51 |
| 18 | Ongebruikte agents en skills staan in elke sessie in de lijst van agents en skills, met hun beschrijving; ze kosten context en kunnen per vergissing gekozen worden | skilllijst van deze sessie (o.a. `devloop:task-allocation`, `task-brief`, `review-triage`, `simplicity-review`) |
| 19 | Werkmiddelen die de drie nog kennen: `limiet-poort.py` r.50-52 (test r.831-835; SPEC.md r.177, r.181); padhook (`hook.py` r.38-43, `test_hook.py`, `regels.voorbeeld.json`, `b4-pakket/hook.py`), "niet activeren voor de loop"; `itemplan` (VARIANTEN met neo-licht r.64, r.450, r.1456; allowlist-kopie van `task-brief` r.51; test T-49 slaat over als task-brief ontbreekt, `test_itemplan.py` r.994), vervallen | werkmiddelen-staging; register r.222, r.225 |
| 20 | Beschermd: `atlas.md`, `neo.md`, `neo-licht.md`, `backlog-manager.md` (geraakt); `trace.md`, `neo-diep.md`, `sentinel.md` (niet geraakt). Niet beschermd: `morpheus.md`, `simplicity-guard.md`. De doorvoerlijst noemt `backlog-manager.md` beschermd (r.20; ook ORGANISATIE.md r.64) en op r.86 niet beschermd | opdracht van de aanroeper; `doorvoerlijst.md` r.20, r.86 |
| 21 | De devloop-plugin staat op 0.4.0 ("Inhoud volgens CHG-214..218"); de skillwijzigingen van CHG-219 en CHG-220 in de werkmap hebben de versie nog niet verhoogd. Atlas en socrates staan op 0.2.0, neo op 0.1.0 | `plugin.json` van elke plugin; `agents/devloop/README.md` r.3 |

## 2. Voorstel

### A. Uit het model, bestanden later [v96]
- AGT-20, AGT-22, AGT-23 en ROL-20 krijgen in het register status `vervallen (CHG-222)`. Ze verdwijnen uit het eindontwerp, de overzichten en de werkwijze.
- De agentbestanden blijven staan tot Carlo per bestand go geeft om ze te verwijderen. Een bestand gaat pas weg als niets het meer start of nodig heeft (§4).

### B. Morpheus (AGT-22, ROL-20) [v96, v101]
- Geen overname nodig: Atlas doet zijn werk al (feit 3, 4). ROL-20 vervalt.
- De Morpheus-teksten (feit 5) gaan eruit in de doorvoer die daar al gepland staat: Loop 1 (deel CHG-219 stap 2 en 6), `atlas.md` (FND-298) en `backlog-manager.md` (CHG-220 stap 8). `morpheus.md` en zijn drie skills gaan pas weg als `regie` hem niet meer start.

### C. simplicity-guard (AGT-23) en de eenvoudscheck [v97, v98]
- **Wie.** De eenvoudscheck blijft (D25, GOV-31). atlas-licht (AGT-10) doet hem in dezelfde aanroep als zijn controle van de spec, vóór de spec-PR (ASM-295). AGT-10 bezet naast ROL-09 ook ROL-21 (ASM-294): ROL-09 controleert volledigheid, ROL-21 oordeelt over eenvoud.
- **Rij in `ontwerp-controle`**, bij de slice-spec, met:
  - een uitzondering op r.8 en r.55: bij deze rij oordeelt atlas-licht wel over eenvoud, met SCHRAPPEN, VEREENVOUDIGEN of RECHTVAARDIGEN per bevinding, elk met het concrete geval (werkpakket of plandeel); beslissen doet hij niet;
  - de vragen: is elk werkpakket herleidbaar tot een AC, eis of risico; bestaat het al, kan het kleiner, kan het later; voorbarige algemeenheid of een onomkeerbare keuze te vroeg; nieuwe dependencies, diensten, tabellen of lagen binnen het complexiteitsbudget;
  - het **complexiteitsbudget**: wat `CONSTRAINTS.md` van het project noemt; noemt het niets, dan nul (elke nieuwe dependency, dienst, tabel of laag moet herleidbaar zijn tot een eis of risico). Geen Atlas-skill schrijft een budget in `CONSTRAINTS.md`, dus in de praktijk is het nul. Het "eenvoudigste alternatief" vervalt als input: de ladder (bestaat al, kleiner, later) dekt het;
  - de **onaantastbare eisen**: security, toegankelijkheid, backup en rollback, minimale observability, de Definition of Done, en tests voor de AC's; nooit minder tests dan de AC's vragen;
  - de **uitvoer**: de regel "eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen; onderengineering: ja of nee", met het geval bij onderengineering (een AC zonder test, of een ontbrekende onaantastbare eis).
- **Afhandeling** (ASM-296):
  - Atlas verwerkt de bevindingen zoals andere bevindingen van atlas-licht. Een RECHTVAARDIGEN beantwoordt hij met een aanname in §9 van de spec.
  - Weigert Atlas een SCHRAPPEN of VEREENVOUDIGEN, dan zet hij het als open vraag aan ROL-01 in zijn eindbericht, met beide standpunten. De hoofdsessie stelt die vraag vóór de spec-PR. Dat is de escalatie van GOV-31 ("onenigheid … beslist ROL-01").
  - De PR-regel komt uit de laatste run van atlas-licht, ná de verwerking door Atlas (GOV-31 vraagt "eenvoudscheck verwerkt"). De hoofdsessie zet die regel letterlijk in de PR-tekst van de spec-PR (atlas-licht schrijft niet, feit 9); vastgelegd in `regie` (niet in `backlog-regie`). Het sjabloon van de spec verandert niet door CHG-222 (CHG-221 voegt de kolommen Aanpak en Reden toe): de regel hoort bij het akkoord, niet bij de bouwinput.
  - Tijdelijke leemte: tussen stap 3 en stap 5 (§4) noemt alleen `slice-spec` de regel; `regie` nog niet. Geen achteruitgang: nu voert niemand de eenvoudscheck uit (FND-316).
- **Bereik** (ASM-299). simplicity-review toetste ook een uitbreiding en een architectuurkeuze (r.3, r.17). De rij toetst alleen de spec en het implementatieplan; de architectuurkeuze en het sliceplan krijgen geen eenvoudscheck meer.
- **Onafhankelijkheid** (ASM-295). Onafhankelijk is de agent: atlas-licht maakte de spec niet. De informatie verschilt wel: simplicity-guard kreeg alleen documenten, atlas-licht krijgt ook de open vragen van Atlas (feit 6, 9). Geen groot bezwaar: de open vragen zijn keuzes met advies die Carlo ook ziet, niet de redenering achter het plan. Restrisico: atlas-licht neemt een advies van Atlas over in plaats van het te toetsen.
- **`simplicity-review`** vervalt; de inhoud staat in de rij [v98].
- **Model 1.0.** ACT-03.6 (controle uitvoeren door AGT-10) en ASM-87 kennen geen eenvoudscheck: dat gaat mee in het Loop 1-voorstel (doorvoerlijst deel CHG-219 stap 2).
### D. Neo-licht (AGT-20) [v96, v100]
- Regel behoud_skills vervalt voor AGT-20 alleen; voor AGT-30 en AGT-21 blijft hij ongewijzigd. Er verdwijnt geen skill (feit 14).
- De verwijzingen naar Neo-licht (`neo.md` r.3, r.34; `skill-router` r.74) worden aangepast tegelijk met het verwijderen van `neo-licht.md`, na een go op beide bestanden (beschermd). Geen skill uit `neo.md` verdwijnt; de regelnummers in `behoud_skills` van AGT-30 schuiven op en worden bijgewerkt.- Neo-licht valt uit de modelgrens. Dat staat alleen in het register (rij AGT-20 en criteria GOV-46). De rij AGT-20 in 09 §7 blijft staan: `09-pilot-en-bediening.md` is historisch sinds 2026-12-15.

### E. Skills [v98, v99]
| Skill | Gebruikt door | Voorstel | Reden |
| --- | --- | --- | --- |
| task-allocation | geen in het register (r.355, gebruikers []); voorgeladen door `morpheus.md` | verwijderen, samen met `morpheus.md` | vervallen, "not used" (feit 16, 18) |
| task-brief | alleen AGT-22 | idem | idem |
| review-triage | alleen AGT-22 | idem | idem |
| simplicity-review | alleen AGT-23 | verwijderen, samen met `simplicity-guard.md`, na de rij in `ontwerp-controle` | §2 C |
| verdict-normalization | AGT-08 | bewaren; r.47 "to `review-triage`" → "open point (GOV-45)" | blijft, omdat deel CHG-219 stap 6 daar al over beslist (register r.332: alleen AGT-08) |
| risk-triggers | AGT-08, AGT-03 | bewaren; CHG-222 wijzigt alleen r.3 en r.31 (Morpheus eruit) en r.25 (verwijzing ACT-27.8 → ACT-27.5, gateway XV2; de regel "a risky or irreversible choice is a hard question" blijft, PRC-27 XV2 gebruikt hem). r.22 en r.28 wijzigt CHG-221 (§2 G) | feit 17 |
| planning-and-task-breakdown | AGT-03 (extern) | bewaren; AGT-22 uit de gebruikers | feit 17 |
| code-simplification, ponytail | AGT-30, AGT-21 | bewaren; AGT-23 en AGT-20 uit de gebruikers | feit 17; behoud_skills Neo |
| design-brief (nieuw, later) | AGT-22 | bewaren als later; gebruikers leeg | geen agent meer |
| skill-router (Neo) | AGT-30 | bewaren; voorbeeld r.74 zonder "(neo-licht)" | §2 D |

Geen skill van Neo of Neo-diep wordt verwijderd. Git bewaart de gecommitte versie van een verwijderde skill; de niet-gecommitte melding "not used" (feit 16) gaat verloren, tenzij de CHG-219-skillwijzigingen eerst gecommit worden.

### F. Wat niet verandert [v102, v103]
- Pakketdocumenten en historie: `00`..`09` (ook de modelgrens in 09 §7), behalve de verwijzingen in `02-agents.md` die CHG-221 wijzigt; `03-proces/`, ADR's, eerdere voorstellen, `controle/`, staging-mappen, `eindontwerp-voorstel-chg-214/215.html`, vervallen PRC-30..38, vervallen RACI-rijen en `R_was` (register r.593). Het register en het eindontwerp gaan voor (ASM-298).
- Werkmiddelen (feit 19): `limiet-poort` (een agenttype dat niet meer gestart wordt, telt nooit mee), padhook (niet actief) en `itemplan` (vervallen) blijven ongewijzigd (ASM-297).
- PRC-39 en PRC-27: noemen de drie agents niet.

### G. Afstemming met de actuele versie van CHG-221
CHG-221 is goedgekeurd (v1.0, 2026-12-22). Het heeft geen eigen Neo-licht-vraag; Neo-licht staat daar alleen als besluit van Carlo in de aanleiding, met verwijzing naar CHG-222. CHG-221 §4 heeft een eigen afstemmingsparagraaf. De overlap:
- **Register.** Rij AGT-30 (r.169): CHG-221 wijzigt veld `chg219`, CHG-222 veld `chg208` en de regelnummers in `behoud_skills`. Rij AGT-20 alleen in CHG-222. **GOV-46:** CHG-221 vervangt de criteria door een volledige tekst ("elke agent met het model en de effort uit zijn definitie …"); CHG-222 voegt daar één zin aan toe: "AGT-20, AGT-22 en AGT-23 zijn vervallen (CHG-222) en vallen niet onder de modelgrens."
- **risk-triggers.** CHG-221 vervangt r.22 en r.28 (r.28 wordt "zie het veld aanpak"); CHG-222 wijzigt alleen r.3, r.25 en r.31. CHG-221 wint voor r.28. Dezelfde doorvoerder doet beide, in één keer.
- **Atlas-skills.** `architect-implementation-plan`: CHG-221 r.143-159 en r.213; CHG-222 de Morpheus-regels r.3, r.150, r.152, r.201, r.210 via de Loop 1-doorvoer. r.150 en r.152 liggen in het bereik van CHG-221: CHG-221 stap 1 gaat eerst, CHG-222 stap 5 haalt daarna Morpheus uit de dan geldende tekst. `ontwerp-controle`: CHG-221 r.41-42, r.55; CHG-222 de rij eenvoud en de uitzondering op r.8 en r.55. `slice-spec`: CHG-221 r.39-41, r.66, r.79; CHG-222 stap 7 (r.70). `ontwerp-controle` en `slice-spec` in één gezamenlijke doorvoer. De niet-gecommitte wijzigingen in `architect-implementation-plan` en `ontwerp-controle`, en `slice-spec` (nog niet in git), worden eerst afgerond.
- **02-agents.md.** CHG-221 wijzigt daar verwijzingen naar de modelgrens; CHG-222 laat het bestand verder ongewijzigd (§2 F); CHG-221 §4 verwijst daarnaar.
- **Versies.** De eerste doorvoer zet het register op 0.18, de tweede op 0.19; zo ook het eindontwerp. Wie als tweede doorvoert, vergelijkt eerst (`documenten-bijwerken`).
- **Weergaven.** Eindontwerp: CHG-221 wijzigt de lane van Neo, ACT-39.x, r.380 (GOV-31) en r.386 (GOV-46); CHG-222 PRC-21 (r.155, r.211, r.216, r.217), r.140, r.144 en via GOV-46 ook r.386. `verantwoordelijkheden.md`: CHG-221 r.60 en r.66; CHG-222 r.12, r.13 en via GOV-46 ook r.66.
- **Hangende verwijzing.** CHG-221 feit 5 verwijst naar de skill task-allocation via register r.355. Na verwijderen blijft die registerrij bestaan (status verwijderd), dus de verwijzing blijft geldig. CHG-222 wijzigt dat bestand niet.

## 3. Geraakte rijen

### 3.1 Register 0.17
| ID of veld | Nu | Nieuw |
| --- | --- | --- |
| CHG-222, meta `wijziging_chg222` | — | nieuw: deze wijziging |
| meta `versie` | 0.17 | 0.18 of 0.19, naar de volgorde met CHG-221 |
| meta `bron_agents` (r.27) | "… neo.md, neo-licht.md, neo-diep.md …" | zonder neo-licht.md |
| ROL-20 (r.153) | taakplanner, "rol in Loop 1 volgens model 1.0 (Morpheus, CHG-215)" | status vervallen (CHG-222): Atlas doet het werk (B-31, eindontwerp 0.17) |
| ROL-21 (r.154) | "Toetst alleen het plan (plan-modus, G-01 in Loop 1)" | "Toetst de spec vóór de spec-PR op eenvoud en scope (G-01); bezet door AGT-10 (CHG-222)" [v97] |
| ROL-27 label (r.149) | "feit (neo.md, neo-licht.md, neo-diep.md)" | "feit (neo.md, neo-diep.md)" |
| AGT-10 (r.174) | rol ROL-09 | rol [ROL-09, ROL-21]; opmerking: eenvoudscheck in de spec-controle (CHG-222) [v97] |
| AGT-20 (r.170) | Neo-licht, behoud_skills | status vervallen (CHG-222); behoud_skills vervalt voor AGT-20; valt uit de modelgrens (GOV-46) [v96] |
| AGT-22 (r.175) | Morpheus, "rol in Loop 1 volgens model 1.0" | status vervallen (CHG-222) |
| AGT-23 (r.176) | simplicity-guard, plan-modus | status vervallen (CHG-222): eenvoudscheck door AGT-10 |
| AGT-30 `chg208` (r.169) | "… (neo.md, neo-licht.md, neo-diep.md r.6 …) … geldt ook voor AGT-20 en AGT-21" | zonder neo-licht.md en AGT-20 |
| AGT-30 `behoud_skills` (r.169) | regelnummers van neo.md | dezelfde skills; regelnummers bijgewerkt na het weghalen van r.34 [v100] |
| ACT-21.2 (r.364) | "Plan op eenvoud toetsen", input slice-plan, output eenvoudscheck-regel | input: spec, implementatieplan, eisen, CONSTRAINTS.md; output: regel eenvoudscheck in de PR-tekst van de spec-PR |
| RACI ACT-21.2 (r.542) | R AGT-23, A ROL-21, skills simplicity-review, code-simplification | R AGT-10, A ROL-21, ctl "n.v.t. (is de controle op AGT-03)", skills ontwerp-controle (uitbreiden) |
| RACI ACT-21.3 ctl (r.543) | "AGT-23 levert de eenvoudscheck (ACT-21.2)" | "AGT-10 levert de eenvoudscheck (ACT-21.2)" |
| GOV-31 (r.714) | escalatie "onenigheid tussen eenvoudscheck en opsteller beslist ROL-01 hier" | ongewijzigd; aanvulling: de onenigheid komt als vraag vóór de spec-PR (ASM-296) |
| GOV-46 criteria (r.723) | "binnen budget; nut"; CHG-221 vervangt dat door een volledige tekst | één zin erbij: "AGT-20, AGT-22 en AGT-23 zijn vervallen (CHG-222) en vallen niet onder de modelgrens." Hun rijen in 09 §7 blijven als historie staan |
| skill task-allocation (r.355) | vervallen in Loop 2, gebruikers [] | verwijderd (CHG-222) |
| skill task-brief (r.333) | vervallen in Loop 2, gebruikers [AGT-22] | verwijderd (CHG-222), gebruikers [] |
| skill review-triage (r.350) | vervallen, gebruikers [AGT-22] | verwijderd (CHG-222), gebruikers [] |
| skill simplicity-review (r.335) | bestaat, gebruikers [AGT-23] | verwijderd (CHG-222); inhoud in ontwerp-controle [v98] |
| skill ontwerp-controle (r.358) | uitbreiden (PRP-256) | ook: rij eenvoudscheck bij de spec met uitzondering op r.8 en r.55 (CHG-222) |
| skill slice-spec (r.354) | nieuw (werknaam) | ook: stap 7 noemt de eenvoudscheck en de regel in de PR-tekst |
| skill regie (r.320) | uitbreiden | ook: Morpheus eruit; de hoofdsessie zet de regel eenvoudscheck in de PR-tekst van de spec-PR |
| skill backlog-regie (r.321) | uitbreiden | ook: Morpheus en de allowlists van task-brief eruit |
| skill risk-triggers (r.334) | gebruikers [AGT-22, AGT-03, AGT-08] | [AGT-03, AGT-08]; uitbreiden: Morpheus eruit, verwijzing ACT-27.8 → ACT-27.5 (XV2) |
| skill verdict-normalization (r.332) | validatie "P2/P3 naar review-triage" | verwijzing naar review-triage weg |
| skill planning-and-task-breakdown (r.316) | [AGT-03, AGT-22] | [AGT-03] |
| skill code-simplification (r.306) | [AGT-30, AGT-21, AGT-23] | [AGT-30, AGT-21] |
| skill ponytail (r.351) | [AGT-30, AGT-20, AGT-21] | [AGT-30, AGT-21] |
| skill design-brief (r.345) | [AGT-22] | [] (later) |
| CAP-62 | eenvoudstoets: simplicity-review, code-simplification | ontwerp-controle (AGT-10); code-simplification (onbekend) |
| `korte_namen` ROL-20, AGT-20, AGT-22, AGT-23 (r.869, 884, 886, 887) | naam | naam + " (vervallen)" |
| ASM-294..299, OPEN-258, FND-316..319, PRP-265..268 | — | nieuw (§5) |

Niet gewijzigd: as_is-rijen (r.188, r.191), vervallen RACI-rijen en `R_was` (r.593), B-214, D25.

### 3.2 Eindontwerp 0.17
| Plek | Nu | Nieuw |
| --- | --- | --- |
| r.140 | "Neo, Neo-licht en Neo-diep behouden al hun skills … (CHG-220e)" | "Neo en Neo-diep behouden …"; Neo-licht, Morpheus en simplicity-guard vervallen (CHG-222) |
| r.144 namenlijst | AGT-22 Morpheus, AGT-23 simplicity-guard | "(vervallen)" erbij |
| r.155 lane SG | Simplicity (AGT-23) | lane weg |
| r.156 lane CTL | "Controleur (licht)", AGT-09, AGT-10 | ongewijzigd; bestaat al en wordt hergebruikt |
| r.211 PRC-21 lanes | CARLO, HS, SG | CARLO, HS, CTL |
| r.216 ACT-21.2 | lane sg, "Plan-modus van simplicity-guard", skills simplicity-review, code-simplification; R AGT-23, A ROL-21 | lane ctl, "eenvoudscheck in de spec-controle van atlas-licht (dezelfde aanroep als bij ACT-21.1)"; skill ontwerp-controle; R AGT-10, A ROL-21 |
| r.217 ACT-21.3 | controleur "AGT-23 eenvoudscheck" | "AGT-10 eenvoudscheck" |
| r.386 GOV-46 | criteria | de zin van §3.1 erbij, ná de tekst van CHG-221 |
| status | 0.17, goedgekeurd | 0.18 of 0.19; weergave van het register, geen nieuw akkoord |

CHG-221 wijzigt in het eindontwerp ook r.380 (GOV-31) en r.386 (GOV-46), de lane van Neo en ACT-39.x (§2 G).

### 3.3 Overzichten 0.17
| Bestand | Rij | Nieuw |
| --- | --- | --- |
| agent-skillmatrix.md | r.16 AGT-20, r.19 AGT-22, r.20 AGT-23; rij AGT-10 | drie als vervallen; AGT-10 met ontwerp-controle (eenvoudscheck) |
| activiteit-skillmatrix.md | r.9 ACT-21.2 | R AGT-10, skill ontwerp-controle |
| verantwoordelijkheden.md | r.12 ACT-21.2, r.13 ACT-21.3; r.66 GOV-46 | AGT-10; de zin van §3.1 bij GOV-46. CHG-221 wijzigt ook r.60 en r.66 |
| capabilities-en-skills.md | r.16 CAP-62 | ontwerp-controle |

### 3.4 Andere modelbestanden
| Bestand | Plek | Nieuw |
| --- | --- | --- |
| ORGANISATIE.md | r.62 "ROL-09, ROL-20, ROL-21, ROL-24..26" | ROL-20 vervallen; ROL-21 bezet door AGT-10 |
| doorvoerlijst.md | nieuw deel CHG-222 (§4) | — |
| doorvoerlijst.md | r.69 stap 2 "Morpheus en backlog-manager in Loop 1" | "backlog-manager in Loop 1; Morpheus vervalt (CHG-222); eenvoudscheck door AGT-10 in ACT-03.6 (model 1.0)" |
| doorvoerlijst.md | r.73 stap 6 "task-brief, task-allocation, … review-triage … uit de loop halen" | "verwijderen (deel CHG-222)" voor die drie |
| doorvoerlijst.md | r.74 stap 7 en r.82 | neo-licht.md eruit (behoud_skills geldt voor neo.md en neo-diep.md) |
| doorvoerlijst.md | r.86 morpheus.md, simplicity-guard.md, backlog-manager.md | "zie deel CHG-222"; backlog-manager.md beschermd, zoals r.20 |
| bevindingen.md | r.143 FND-295 (simplicity-guard C26 nagaan) | opgelost door CHG-222 (AGT-23 vervalt); nieuw FND-316..319 |
| voorstellen.md | — | PRP-265..268 |
| open-vragen.md | — | vragen 96-104, B-216 |
| wijzigingen.md | r.48 regel CHG-222 (goedgekeurd, B-216) | bij de doorvoer: de versies van de doorvoer |

### 3.5 Skills, agents, plugins
| Bestand | Wat verandert | Beschermd |
| --- | --- | --- |
| `agents/atlas/skills/ontwerp-controle/SKILL.md` | r.8 en r.55: uitzondering voor de eenvoudscheck; nieuwe rij eenvoudscheck bij de slice-spec (§2 C); Trigger en Input: CONSTRAINTS.md | nee (Atlas) |
| `agents/atlas/skills/slice-spec/SKILL.md` | stap 7 (r.70): atlas-licht doet ook de eenvoudscheck; de hoofdsessie zet de regel in de PR-tekst; sjabloon ongewijzigd door CHG-222 (CHG-221 voegt de kolommen Aanpak en Reden toe) | nee (Atlas) |
| `agents/socrates/skills/regie/SKILL.md` | Morpheus eruit (r.3, 8, 20, 22, 50-54, 61, 63, 68-70, 83, 93, 106, 112, 124); regel eenvoudscheck in de PR-tekst van de spec-PR | nee (Socrates) |
| `agents/socrates/skills/backlog-regie/SKILL.md` | Morpheus eruit (r.8, 18, 84, 93); r.94 "allowlists van `task-brief`" eruit; geen PR-regel (die staat in `regie`) | nee (Socrates) |
| `agents/socrates/skills/vragen-en-akkoordrondes`, `agents/atlas/skills/vragen-en-akkoordrondes` | Morpheus eruit (r.8, 16, 36, 62) | nee |
| `agents/atlas/skills/architect-clarification`, `architect-componentontwerp`, `architect-implementation-plan`, `uml-class-diagram` | Morpheus eruit (feit 5) | nee (Atlas) |
| `agents/devloop/skills/task-allocation/`, `task-brief/`, `review-triage/` | verwijderen [v99] | nee |
| `agents/devloop/skills/simplicity-review/` | verwijderen [v98] | nee |
| `agents/devloop/skills/risk-triggers/SKILL.md` | r.3, r.25, r.31 (§2 E); r.22 en r.28 via CHG-221 | nee |
| `agents/devloop/skills/verdict-normalization/SKILL.md` | r.47 | nee |
| `agents/devloop/skills/stack-dotnet/SKILL.md`, `stack-nextjs/SKILL.md` | r.3 "Neo-licht" eruit; r.35 / r.34 "for Morpheus and the checkers" → "for the checkers" | nee |
| `agents/devloop/skills/verification-before-completion/SKILL.md` | r.3 "Neo-licht" eruit | nee |
| `agents/devloop/TERMS.md` | r.9, r.11, r.12 (Morpheus), r.38 (triage) eruit; r.40 eenvoudscheck blijft | nee |
| `agents/devloop/README.md` | r.3, r.9 versie; r.10 alleen backlog-manager.md; r.11 aantal skills; r.28 eruit | nee |
| `agents/devloop/.claude-plugin/plugin.json` | versie; beschrijving zonder "planning tasks in Loop 1" | nee |
| `agents/neo/skills/skill-router/SKILL.md` | r.74 "(neo-licht)" → "(mechanisch)" | nee, maar skill van Neo: alleen tekst, geen skill weg [v100] |
| `agents/neo/.claude-plugin/plugin.json` | r.4 "Neo en Neo-diep"; versie | nee |
| `agents/atlas/`, `agents/socrates/` `plugin.json` | versie (0.2.0 → volgende) | nee |
| `.claude-plugin/marketplace.json` | r.16 (Neo en Neo-diep) tegelijk met het verwijderen van neo-licht.md; r.36 (alleen backlog-manager, juist aantal skills) tegelijk met de laatste devloop-verwijdering | nee |
| `README.md` (root) | r.11, tegelijk met het verwijderen van neo-licht.md | nee |
| `agents/devloop/agents/simplicity-guard.md` | verwijderen na go | nee |
| `agents/devloop/agents/morpheus.md` | verwijderen na go, na de Loop 1-doorvoer | nee |
| `agents/neo/agents/neo-licht.md` | verwijderen na go | **ja** |
| `agents/neo/agents/neo.md` | r.3 en r.34 zonder Neo-licht; skills ongewijzigd | **ja** [v100] |
| `agents/atlas/agents/atlas.md` | r.3, 20, 44, 45, 85, 97 zonder Morpheus, samen met FND-298 | **ja** [v101] |
| `agents/devloop/agents/backlog-manager.md` | r.21 zonder Neo-licht en Morpheus, samen met CHG-220 stap 8; tot dan noemt r.21 ze nog (onschadelijk: alleen een lijst namen voor Jira-commentaar) | **ja** [v101] |

## 4. Doorvoer, in volgorde
| Stap | Wat | Wie | Goedkeuring |
| --- | --- | --- | --- |
| 1 | Register, overzichten, ORGANISATIE.md, doorvoerlijst, bevindingen, voorstellen, open-vragen, wijzigingen.md (§3.1, 3.3, 3.4); modelcontrole | Socrates | go van Carlo op de doorvoer (akkoord op het voorstel: B-216); controle socrates-licht |
| 2 | Eindontwerp (§3.2) uit het register | Socrates (`bpmn-eindontwerp`) | geen nieuw akkoord (weergave); controle socrates-licht |
| 3 | `ontwerp-controle` (rij eenvoudscheck, uitzondering) en `slice-spec` stap 7, in één doorvoer met CHG-221 stap 1; eerst de niet-gecommitte wijzigingen afronden | Atlas, doorgevoerd door de aanroeper | go van Carlo; controle door socrates-licht (niet atlas-licht: die zou zijn eigen controlelijst nalopen) |
| 4 | `simplicity-guard.md` en `simplicity-review` verwijderen, na stap 3 | aanroeper | go van Carlo op `simplicity-guard.md` |
| 5 | Loop 1-doorvoer (deel CHG-219 stap 2 en 6): Morpheus-teksten uit de Socrates- en Atlas-skills (`architect-implementation-plan` na CHG-221 stap 1), de regel eenvoudscheck in de PR-tekst (`regie`), eenvoudscheck in model 1.0 ACT-03.6, en model 1.0 r.17 (`openstaand_chg081`: task-brief, task-planner); `atlas.md` (FND-298) | Socrates en Atlas; aanroeper | go van Carlo op die stappen; go per bestand op `atlas.md` |
| 6 | `morpheus.md` met task-allocation, task-brief en review-triage verwijderen, na stap 5; daarbij risk-triggers r.3, r.25, r.31 (samen met CHG-221 r.22 en r.28), verdict-normalization, stack-* (Morpheus), TERMS en devloop-README | aanroeper | go van Carlo op `morpheus.md` |
| 7 | `neo-licht.md` verwijderen en tegelijk `neo.md` r.3, r.34, `skill-router` r.74, de Neo-licht-regels in stack-*, verification-before-completion, neo-`plugin.json`, marketplace r.16, root-README r.11 en de regelnummers in register `behoud_skills`; diff van de skillsecties van neo.md vóór oplevering | aanroeper | go van Carlo per bestand (`neo-licht.md` en `neo.md`, beide beschermd) |
| 8 | `backlog-manager.md` r.21, in de herschrijving van CHG-220 stap 8 | aanroeper | go van Carlo op dat bestand |
| 9 | Plugin-versies: per plugin één verhoging bij de commit van zijn stap (devloop bij stap 6, ook voor de CHG-219/220-skillwijzigingen uit de werkmap: de volgende minorversie, 0.5.0 als die nog vrij is; neo bij stap 7; atlas bij stap 5, ook voor stap 3; socrates bij stap 5); marketplace r.36 bij stap 6; Carlo werkt de plugins bij (OPEN-258) | aanroeper; Carlo installeert | go van Carlo |
| 10 | Geheugen (`agent-opruiming-neo-licht-morpheus.md`) naar de stand | aanroeper | — |

Elke stap begint pas na de go van Carlo op de doorvoer; de bestanden in stap 4, 6, 7 en 8 alleen na een go per bestand.

## 5. Aannames, open vragen, bevindingen, voorstellen
| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-294 | aanname | ROL-21 blijft en wordt bezet door AGT-10, naast ROL-09: ROL-09 controleert volledigheid (model 1.0 ASM-87), ROL-21 oordeelt over eenvoud; de uitzondering op "oordeelt niet of een keuze de beste is" geldt alleen voor de rij eenvoudscheck | bevestigd (B-216) [v97] |
| ASM-295 | aanname | De eenvoudscheck loopt in dezelfde aanroep van atlas-licht als de spec-controle (ACT-21.1). Onafhankelijk is de agent; atlas-licht ziet ook de open vragen van Atlas, simplicity-guard zag alleen documenten. Restrisico: een advies van Atlas wordt overgenomen in plaats van getoetst | bevestigd (B-216) [v97] |
| ASM-296 | aanname | De hoofdsessie zet de eindregel van de laatste run van atlas-licht (na de verwerking door Atlas) letterlijk in de PR-tekst van de spec-PR, volgens `regie`. RECHTVAARDIGEN beantwoordt Atlas als aanname in §9 van de spec; een geweigerde SCHRAPPEN of VEREENVOUDIGEN wordt een vraag aan ROL-01 vóór de spec-PR. Complexiteitsbudget uit CONSTRAINTS.md, anders nul; geen Atlas-skill schrijft er een, dus in de praktijk nul | bevestigd (B-216) [v97] |
| ASM-297 | aanname | limiet-poort, padhook en itemplan blijven ongewijzigd: een agenttype dat niet meer gestart wordt, telt nooit mee; padhook is niet actief; itemplan is vervallen | bevestigd (B-216) [v103] |
| ASM-298 | aanname | Pakketdocumenten en historie blijven ongewijzigd, behalve de verwijzingen in 02-agents.md die CHG-221 wijzigt; register en eindontwerp gaan voor | bevestigd (B-216) [v102] |
| ASM-299 | aanname | De eenvoudscheck toetst alleen spec en implementatieplan; uitbreiding, sliceplan en architectuurkeuze krijgen er geen meer (simplicity-review r.3, r.17 deed dat wel) | bevestigd (B-216) [v97] |
| OPEN-258 | open | Na de doorvoer: plugins devloop, neo, atlas en socrates bijwerken in de installatie van ROL-01; tot dan kan de oude versie in de cache staan (niet gecontroleerd) | open |
| FND-316 | hiaat | De eenvoudscheck van GOV-31 heeft geen uitvoerder: geen skill of werkmiddel start AGT-23 (feit 7) | voorstel PRP-266 |
| FND-317 | consistentie | AGT-22 heeft geen taak in het geldende model, maar de Loop 1-teksten en atlas.md beschrijven hem nog; regie start hem (feit 5) | voorstel PRP-265 |
| FND-318 | kosten | Ongebruikte agents en skills staan in elke sessie in de lijst en kunnen per vergissing gekozen worden (feit 18) | voorstel PRP-268 |
| FND-319 | botsing | behoud_skills voor AGT-20 botst met afschaffen; er verdwijnt geen skill (feit 14) | voorstel PRP-267 |
| PRP-265 | voorstel | AGT-22 en ROL-20 uit het model; Morpheus-teksten mee in de geplande doorvoer (§2 B) | aangenomen (B-216) [v96, v101] |
| PRP-266 | voorstel | AGT-23 uit het model; eenvoudscheck door AGT-10 met een rij in ontwerp-controle (§2 C) | aangenomen (B-216) [v96, v97, v98] |
| PRP-267 | voorstel | AGT-20 uit het model; behoud_skills vervalt voor AGT-20; Neo-teksten tegelijk met het verwijderen (§2 D) | aangenomen (B-216) [v96, v100] |
| PRP-268 | voorstel | Skills verwijderen en bijwerken; plugins, marketplace en README (§2 E, §3.5) | aangenomen (B-216) [v98, v99, v104] |

## 6. Vragen aan Carlo
**Goedgekeurd (2026-12-22, Carlo, B-216): alle negen ja, volgens het advies.** De vragen staan hieronder zoals ze gesteld zijn. Nummers gaan verder na vraag 95 (CHG-221). Samen het akkoord op dit voorstel. Vraag 98 geldt alleen bij ja op 97. De vraag over de regel "alle skills behouden" (v0.2: vraag 100) is opgegaan in vraag 96; de vragen daarna zijn één opgeschoven (v0.2 101-105 → nu 100-104).

96. Het gaat om hoe Neo-licht, Morpheus en simplicity-guard verdwijnen: ze gaan uit het model, en hun bestanden blijven staan tot jij per bestand zegt dat het weg mag. Advies: ja; zo is niets meteen weg, en voor Neo-licht (beschermd) is je go per bestand toch nodig. Bij nee worden de bestanden van simplicity-guard en Morpheus zonder aparte go verwijderd zodra niets ze meer nodig heeft (Morpheus pas na de herschrijving van de Loop 1-werkwijze), en dat van Neo-licht na je go op dat bestand.
    Toelichting: "uit het model" = vervallen in het register, weg uit het eindontwerp en uit de werkwijze. Je regel dat Neo, Neo-licht en Neo-diep al hun skills houden, vervalt daarmee alleen voor Neo-licht; Neo-licht heeft geen eigen skills, dus er verdwijnt geen skill, en voor Neo en Neo-diep blijft de regel zoals hij is. Een nee kan die regel niet terugbrengen voor Neo-licht zonder je besluit dat Neo-licht weg kan terug te draaien.
97. Het gaat om de eenvoudscheck die je bij het mergen van een spec ziet (wordt er iets gebouwd waar geen eis of risico achter zit?): atlas-licht doet die voortaan in zijn controle van de spec, vóór de spec wordt aangeboden, in plaats van simplicity-guard. Advies: ja; atlas-licht controleert de spec al, en niets in de werkwijze of de scripts start simplicity-guard. Bij nee vervalt de eenvoudscheck: je ziet hem niet meer bij het mergen, en eenvoud rust alleen op Atlas zelf en de "kleinste wijziging"-regel bij de bouw.
    Toelichting: atlas-licht mag dan bij deze ene controle wel zeggen "schrappen", "eenvoudiger" of "rechtvaardigen", maar beslist niets. Weigert Atlas een voorstel om te schrappen, dan krijg je die keuze als vraag, met beide standpunten. De hoofdsessie zet de uitkomst in de tekst van de spec-PR. Grens voor nieuwe onderdelen: wat de kwaliteitslat van het project zegt, anders nul (in de praktijk nul). Atlas-licht ziet ook wat Atlas zelf voorstelde; het risico is dat hij dat overneemt in plaats van het te toetsen. Alleen de spec en het plan worden getoetst, niet meer de architectuurkeuze of het sliceplan.
98. Het gaat om de werkinstructie van simplicity-guard, alleen als je bij de vorige vraag ja zei: de vragen daaruit worden een onderdeel van de controlelijst van atlas-licht, en de losse werkinstructie verdwijnt. Advies: ja; dan staat alles in de plugin van Atlas. Bij nee blijft de losse werkinstructie, en moet atlas-licht die laden uit de plugin van de dev-loop; dat dat werkt is niet bewezen.
99. Het gaat om drie werkinstructies die alleen Morpheus gebruikte en die al als "niet gebruikt" gemarkeerd zijn (taken verdelen, taakbrief, reviewbevindingen beoordelen): die worden samen met Morpheus verwijderd. Advies: ja; ze staan nu in elke sessie in de lijst en kunnen per vergissing gekozen worden. Bij nee blijven ze staan met de melding "niet gebruikt".
    Toelichting: git bewaart de laatst gecommitte versie; de melding "niet gebruikt" is nog niet gecommit. Een vierde instructie met dezelfde melding (reviewuitkomsten omzetten) blijft, omdat de al geplande doorvoer van de slice-loop daar al over beslist.
100. Het gaat om twee zinnen in het beschermde bestand van Neo en één voorbeeld in zijn hulpmiddel om skills te kiezen, die naar Neo-licht verwijzen: die worden aangepast op hetzelfde moment dat het bestand van Neo-licht verdwijnt, na je go op beide bestanden; er verdwijnt geen skill. Advies: ja. Bij nee blijven ze staan, ook als Neo-licht weg is; Neo kan dan een agent aanraden die er niet meer is, en de hoofdsessie negeert dat advies.
101. Het gaat om de verwijzingen naar Morpheus in de werkwijze van Loop 1 en in de beschermde bestanden van Atlas en de backlog-manager: die gaan eruit in de doorvoer die daarvoor al gepland staat, en Morpheus wordt pas daarna verwijderd (bij ja op de vorige vraag ook zijn drie werkinstructies). Advies: ja; de huidige werkwijze start Morpheus nog, en zo worden die teksten één keer herschreven. Bij nee komt er eerst een aparte doorvoer alleen voor Morpheus, en worden dezelfde teksten daarna nog een keer aangepast.
102. Het gaat om oudere documenten (pakket 1 en 2, ook de oude modelgrens, eerdere voorstellen, controles, besluitdocumenten): die worden niet herschreven, behalve de verwijzingen naar de modelgrens die het voorstel over Neo-diep aanpast; het register en het eindontwerp gaan voor, en daar staat dat de drie agents vervallen zijn en niet meer onder de modelgrens vallen. Advies: ja; zo is bij de slice-loop ook gewerkt. Bij nee worden ook die documenten bijgewerkt: veel tekstwerk zonder gevolg voor de loop.
103. Het gaat om drie oudere hulpscripts die Morpheus of Neo-licht nog kennen (de limietbewaking, de uitgezette padcontrole en het vervallen backlog-script): die blijven ongewijzigd, omdat een agent die niet meer gestart wordt nooit meetelt. Advies: ja. Bij nee worden ze met hun tests aangepast en opnieuw geïnstalleerd.
104. Het gaat om de versienummers van de plugins van de dev-loop, Neo, Atlas en Socrates: die gaan omhoog bij de doorvoer, en jij werkt de plugins daarna bij in je installatie. Advies: ja. Bij nee blijven de nummers gelijk, en is niet zeker dat je installatie de nieuwe inhoud oppakt.

## 7. Gereserveerde ID's
CHG-222; B-216 (besluit op vraag 96-104); ASM-294..299; OPEN-258; FND-316..319; PRP-265..268; vragen 96-104. Direct na de reservering van CHG-221 (B-215, ASM-293, OPEN-257, FND-315, PRP-264, vraag 95). De nummers uit v0.1 (B-220, ASM-300..302, OPEN-260, FND-320..323, PRP-270..273, vragen 111-120) en vraag 105 uit v0.2 zijn vervallen en worden niet hergebruikt. Daarna vrij: B-217, ASM-303, OPEN-259, FND-324, PRP-269, vraag 106.

## 8. Niet gecontroleerd
- De plugin-cache en de geïnstalleerde versies bij Carlo, en de kopie van limiet-poort in `~/.config/devloop/bin/`.
- Of een lopend klantproject nog bestanden van Morpheus gebruikt (`.devloop/plan-*`, proef fase 5).
- Of de huidige spec-PR-tekst in `regie` (oude stand) al een plek heeft voor de regel eenvoudscheck.
- De regelnummers van CHG-221 in §2 G komen uit v0.4; v1.0 (goedgekeurd) is alleen op de afstemming en de verwijzingen naar CHG-222 nagelezen.
- De regelnummers van regie r.3, 63, 93, 124, padhook, itemplan en limiet-poort/SPEC.md zijn overgenomen uit de controle, niet zelf nagelezen.
- Gelezen is de werkmap met niet-gecommitte wijzigingen; regelnummers kunnen na een commit of terugdraaien verschuiven.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-21 | Opgesteld na het besluit van Carlo en het advies van de hoofdsessie | Socrates (AGT-02) |
| 0.2 | 2026-12-21 | Controle socrates-licht en atlas-licht verwerkt: afstemming met de toen geldende versie van CHG-221; eenvoudscheck uitvoerbaar gemaakt (uitzondering, uitvoerregel, PR-tekst, budget, onaantastbaar, onenigheid, onafhankelijkheid, model 1.0); AGT-10 en ROL-21; volgorde van de doorvoer; GOV-46; vragen in gewone woorden en hernummerd naar 96-105; ID's direct na CHG-221 | Socrates (AGT-02) |
| 0.3 | 2026-12-21 | Hercontrole socrates-licht en atlas-licht verwerkt: verwijzing naar de actuele versie van CHG-221; uitzondering voor 02-agents.md; risk-triggers verdeeld (CHG-221 r.22 en r.28, CHG-222 r.3, r.25, r.31; XV2 gebruikt de regel nog); restrisico en bereik in vraag 97 (ASM-299); PR-regel uit de laatste run, in `regie`; nee-takken van 97, 98 en 100; vraag 100 opgegaan in 96, vragen nu 96-104; volgorde architect-implementation-plan; weergaven van GOV-46 | Socrates (AGT-02) |
| 0.3 + notitie | 2026-12-22 | Laatste controle socrates-licht: CHG-221 v1.0 goedgekeurd (kop, §2 G, §8); verouderde r.75-zin weg; sjabloon van de spec: CHG-221 voegt Aanpak en Reden toe; nee-takken van v97 en v98 in §2 E, §3.5 en §4; vraag 101 zonder vaste "drie werkinstructies" | Socrates (AGT-02) |
| 1.0 | 2026-12-22 | Antwoorden van Carlo verwerkt: vraag 96-104 alle ja volgens het advies (B-216). **Goedgekeurd (2026-12-22, Carlo).** Vervallen nee-takken uit §2 en §4 gehaald; aannames bevestigd, voorstellen aangenomen; §4 op de go van Carlo. Register, PRC's, eindontwerp, skills, agents en scripts nog niet gewijzigd | Socrates (AGT-02) |
