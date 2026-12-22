# Communicatiemodel: Socrates, Atlas en Carlo zonder Paperclip

| | |
| --- | --- |
| Model | 1.0, versie 1.0.19, ronde 3 (rollen- en skillmodel) Goedgekeurd (2026-11-25, Carlo, B-46, B-47, B-48); in 1.0.22 in §4 de rij voor de vraag van de hoofdsessie aan Atlas toegevoegd, die al in overdracht 24 stond (administratieve correctie, CHG-062); in 1.0.27 de vaste sessie Socrates–Atlas en de productvraag aan Carlo midden in de sessie (CHG-066, goedgekeurd in B-50; doorgevoerd in CHG-069), en de grondregel volgens de gecorrigeerde feiten §1; in 1.0.28 de rijen van §4 gesplitst (CHG-070). Model 1.0 Goedgekeurd (2026-11-25, Carlo, B-51). CHG-081 (B-58, 2026-12-11): het backlog in Jira, met kanaal K10, rij 27 en de rijen 14, 15, 17, 21 en 22, §3 tot en met §6. CHG-082 (B-59, 2026-12-15): K7 en rij 16 vervallen, K8, K10, rij 9, 14, 17, 22, nieuwe rij 28, §3, §5 en §6. CHG-087 (B-62, Goedgekeurd 2026-12-22): Loop 1 zoals doorgevoerd: K5, K10, rij 14, 15, 17, 20, 21, 22, 24, 28 (vervallen), nieuwe rij 29, §3, §4, §5 |
| Bron van waarheid | `register.yaml` (`raci`, `goedkeuringen_uitwerking`, ASM-104); procesbeschrijvingen in `processen/` |
| Feiten over Claude Code | alleen uit `bronnen/claude-code-feiten.md` (2026-11-25), aangeduid als "feiten §n". Wat daar niet staat, is een open vraag. |
| As-is | `bronnen/paperclip-0.18/paperclip-mapping.md` (de Paperclip-concepten per stap) |
| Datum | 2026-11-25 |

**Legenda.** K = kanaal (alleen in dit bestand) · ACT = stap · PRC = proces · GOV = akkoordmoment van Carlo · AGT-02 Socrates · AGT-03 Atlas · AGT-08 hoofdsessie · AGT-09 Socrates-licht · AGT-10 Atlas-licht · ROL-01 Carlo · B = besluit · ASM = aanname · OPEN = open vraag · FND = bevinding. **Label** per regel: feit (met bron), besloten (B), aanname (ASM) of open (OPEN).

**Grondregel (besloten, B-38; bevestigd in B-50).** Alle overdracht tussen agents loopt via de hoofdsessie. Agents starten elkaar niet, en er komen geen agent teams. Technisch kan een subagent wel subagents starten, maar bij Socrates, Atlas en hun lichte varianten is dat afgedwongen: `Agent` staat niet in hun `tools` (feiten §1, gecorrigeerd op 2026-11-25). Dat blijft zo. Socrates en Atlas praten met elkaar in één vaste sessie, waarin de hoofdsessie elk bericht letterlijk doorgeeft (B-50, ASM-124; §4).

## 1. Kanalen

| K | Kanaal | Wat het doet | Label |
| --- | --- | --- | --- |
| K1 | Agent starten | De hoofdsessie start een subagent (`socrates:socrates`, `atlas:atlas`, de lichte varianten) met een zelfstandige opdracht: doel, wat al goedgekeurd is, paden, stap van de keten | feit (feiten §1, §6); `regie` r.46 |
| K2 | Eindbericht | De subagent geeft één eindbericht terug: Resultaat, Bestanden, Open vragen, Verzoek aan de ander, Status | feit (de agentdefinities, Eindbericht); `regie` r.47 |
| K3 | Hervatten met SendMessage | De hoofdsessie hervat dezelfde subagent met zijn volledige geschiedenis, bijvoorbeeld met bevindingen of antwoorden | feit (feiten §2) |
| K4 | Vragendialoog | De hoofdsessie stelt Carlo vragen met AskUserQuestion, hoogstens 4 per dialoog. Dit werkt niet in een subagent | feit (feiten §1); `regie` r.49 |
| K5 | Bestand in de klantrepo | Documenten, de stand, de uitbreidingslijst, het contextverslag, de ontwerp-export. Sinds CHG-087 (B-62) schrijft elke doorloop in een plan-werkmap op een planbranch; de documenten komen met de spec-PR op main; stand en uitbreidingslijst staan in `<root>/.devloop/` en het contextverslag in `<werkmap>/.devloop/`, buiten git. Het concept van de backlog-items (B-58) vervalt. Bestanden in de repo blijven bewaard | feit (feiten §5); besloten (B-62) |
| K6 | Gesprek in de hoofdsessie | Carlo typt een opdracht, verzoek of antwoord; de hoofdsessie meldt wat op hem wacht | afleiding (feiten, afleiding 1: een vraag aan de gebruiker loopt altijd via de hoofdsessie); dat Carlo hier typt en hoe de skill `regie` hier geladen wordt, staat niet in de feiten (OPEN-45). Waarneming in deze sessie, geen bron: Carlo typt in de hoofdsessie, en `regie` is op zijn verzoek geladen met de Skill-tool |
| K7 | Cron-taak | Vervallen (B-59): de keten gebruikt geen geplande taken meer. Was: een geplande taak in de hoofdsessie (CronCreate) voor het weekmoment; vuurt alleen als Claude inactief is en de sessie open is, haalt niets in, komt terug bij `--resume` behalve als hij verlopen of al voorbij is | feit (feiten §4); vervallen (B-59) |
| K9 | Projectinstructies | `CLAUDE.md` in de root van de klantrepo wordt bij de start van elke sessie geladen, met zijn @-imports; `AGENTS.md` en `CONSTRAINTS.md` alleen via een import. Carlo koos dat `CLAUDE.md` niets importeert en de andere bestanden noemt met een leesmoment (B-47, vraag 32). De korte `CLAUDE.md` bereikt dus ook het voorwerk in die repo; de andere bestanden leest een sessie alleen als ze het leesmoment volgt (FND-105, ASM-117) | feit (feiten §8); dat subagents dezelfde `CLAUDE.md` krijgen, komt uit een samenvatting, en of het voor plugin-agents geldt, is niet gevonden (voorbehoud §8) |
| K8 | Sessie openen of hervatten | `--resume` of `--continue` herstelt de sessie; bij elke opening draait de melding bij openen (ACT-07.4; B-59; tot CHG-082 de dagstart, B-41) | feit (feiten §5); besloten (B-59) |
| K10 | Jira | Per klantproject epics en per slice één slice-taak, met koppelingen "wordt geblokkeerd door" en het pad naar de spec (B-62; tot CHG-087 het backlog met items, B-58). De backlog-manager (AGT-32) maakt en leest ze, gestart door de hoofdsessie (K1, K2); de hoofdsessie leest één keer terug. Carlo en de dev-loop werken er rechtstreeks in; in de dev-loop alleen de backlog-manager. De bouw valt buiten de scope (B-29). Statussen en wie ze zet: ASM-100, ASM-126 (B-59; zonder Tests sinds dev-loop B-211). Socrates, Atlas en de lichte varianten hebben geen Jira-tool (FND-107) | besloten (B-58, B-62); de koppeling is open (OPEN-55) |

Niet gebruikt: agent teams (experimenteel, feiten §3; B-38), lokale geplande taken (sinds B-59; K7 vervallen), geplande taken in de cloud (verse clone zonder lokale bestanden, feiten §4), berichten tussen sessies (feiten §4), hooks (niet nodig, PRP-076).

## 2. Overdrachten

| # | Van → naar | Wat | Stappen | Kanaal | Vervangt in Paperclip | Wat wegvalt |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Carlo → hoofdsessie | opdracht voor een nieuwe klant | ACT-01.1 | K6 | opdracht-issue en project aanmaken (0.18 M-14) | het Paperclip-project en de issue-ID's; de klantrepo is het project (ASM-79) |
| 2 | Carlo → klantrepo | design systeem en ontwerpen | ACT-01.52, 01.28, 02.16 | K5: `docs/design/`, per aanlevering een map met de datum (B-44, OPEN-35) | export als bijlage op het issue (0.18 M-11) | revisies van de bijlage; de git-geschiedenis neemt dat over |
| 3 | hoofdsessie → Socrates of Atlas | opdracht voor een stap | ACT-01.2, 01.8 en elke start in PRC-01 en PRC-02 | K1 | issue met toewijzing en `parentId` | wekken bij toewijzing; issuestatus; de heartbeat |
| 4 | Socrates of Atlas → hoofdsessie | resultaat, vragen, verzoek of status | einde van elke stap | K2, met de documenten in K5 | document op het issue, comment en issuestatus | documentrevisies op het issue (git neemt het over); de status `in_review` |
| 5 | hoofdsessie → controleur → hoofdsessie → maker | controle vóór het akkoord en bevindingen | ACT-03.5 t/m 03.7, 03.12, 03.14 | K1 voor de controleur, K2 terug, K3 naar de maker | geen: 0.18 had geen controleur (B-34 nieuw) | — |
| 6 | Socrates → Atlas → Socrates | toets van use cases en brieven, als vaste sessie Socrates–Atlas met lopend contextverslag (B-50, ASM-124); een productkeuze midden in de sessie gaat K2 → K4 → K3 naar Carlo (ASM-123) | ACT-01.23, 02.13 (GS3, GS11) | K2 (verzoek aan de ander), K1 per toetsronde, K3 binnen een ronde | toets-issue met `blockedByIssueIds` (0.18 PRP-041) | automatisch wekken als de blocker klaar is; de hoofdsessie hervat Socrates zelf |
| 7 | maker → Carlo → maker | akkoord op een document of pakket | PRC-03 | K2 (open vragen), K4 (dialoog), K3 (antwoorden letterlijk terug), K5 (status en stand) | goedkeuringskaart `request_item_verdicts` per document, gebonden aan de revisie | de kaart als object; het oordeel gebonden aan een revisie (stale bij een nieuwe revisie); bewijs volgt uit de stand (ASM-104, FND-093) |
| 8 | agent → agent | vraag of grill-sessie tussen agents; tussen Socrates en Atlas als vaste sessie met lopend contextverslag (B-50, ASM-124); een productkeuze midden in de sessie gaat K2 → K4 → K3 naar Carlo (ASM-123) | PRC-04 | K2 → K1 of K3 (ontvanger) → K2 → K3 (vrager) | vraag-issue met comments per ronde en een blocker | rondes zichtbaar op het issue; nu in de stand (ASM-104) en het contextverslag |
| 9 | agent → Carlo → agent | vraag of grill-sessie met Carlo | PRC-04 met Carlo als ontvanger (ASM-94) | K2 → K4 → K3 | vragenkaart `ask_user_questions` op het eigen issue | een open vraag die blijft staan als de sessie dicht is; nu noemt de melding bij openen open vragen (ACT-07.4) |
| 10 | vrager → ontvanger | contextverslag en bevestiging | ACT-04.55, 04.56 | K5 (`contextverslag.md` op de documentlocatie), bevestiging via K3 of K4 | document `contextverslag` op het issue (0.18 M-16) | — |
| 11 | Carlo → maker | afkeuring met reden | PRC-05 | K4 → K3; telling in K5 | afgewezen kaart of comment | — |
| 12 | agent → hoofdsessie | blokkade | ACT-06.1 | K2 (status geblokkeerd) | status `blocked` met `blockedByIssueIds` | automatisch wekken bij oplossing; de hoofdsessie hervat de agent (ACT-06.6, K3) |
| 13 | hoofdsessie → Carlo | escalatie met opties | ACT-03.10, 04.53, 05.4, 06.5 (GOV-08) | K4 | escalatie-issue aan Dr. Evil en een interactie | — |
| 14 | hoofdsessie → backlog-manager → Jira → hoofdsessie | epic en slice-taken, na GOV-17 (B-62; tot CHG-087: backlog-items, concept en na GOV-18 in Jira, B-58) | ACT-02.60, 02.61 | K1 (opdracht Create), K10 (Jira), K2 (sleutels, parents, koppelingen); de hoofdsessie leest één keer terug | epics en taken als issues met toewijzing | toewijzing door de keten; de status staat in Jira; na To Do verandert alleen Carlo of de dev-loop hem (ASM-100) |
| 15 | hoofdsessie → Atlas-licht → hoofdsessie → Atlas | controle van de slice-spec met de eenvoudscheck, vóór de spec-PR (B-62; tot CHG-087: toets van de backlog-items door Atlas) | ACT-03.5, 03.6 bij GOV-18 | K1 (AGT-10 leest spec, implementatieplan, open vragen en `CONSTRAINTS.md` in de plan-werkmap, K5), K2, K3 naar Atlas met de bevindingen | `review`-stage op het epic (0.18 M-10) | — |
| 16 | cron → hoofdsessie (vervallen, B-59) | weekmoment, maandag 12:00 | ACT-07.1 (vervallen) | K7 (vervallen) | routine *Weekmoment klaarzetten* van Dr. Evil | draaien zonder open sessie (FND-013); het weekmoment-issue met afname, top 5, retro, focusdoel en limieten |
| 17 | opening → hoofdsessie | melding bij openen (tot CHG-082: dagstart) | ACT-07.4 | K8; K10 voor een doorloop die op Jira wacht (B-59) en voor het epic dat de backlog-manager leest (B-62) | routine *Dagstart* en het herinneringsbericht als comment | een dagelijkse herinnering als Carlo de sessie niet opent (B-41) |
| 18 | hoofdsessie → Carlo | wat op hem wacht | ACT-07.4 | K6 (melding in de sessie) | herinneringsbericht op het weekmoment-issue | een bericht buiten de sessie |
| 19 | Carlo → hoofdsessie | verzoek om een slice of wens | aanleiding PRC-02 | K6 | comment of issue voor Dr. Evil | — |
| 20 | hoofdsessie → klantrepo | uitbreidingslijst | ACT-01.29, 02.17 | K5 (ASM-96; sinds CHG-087 `<root>/.devloop/uitbreidingslijst.md`, buiten git) | issue per uitbreiding met status `backlog` (0.18 M-12) | prioriteit als veld; de volgorde staat in het bestand |
| 21 | hoofdsessie → GitHub → Carlo | spec-PR met alle documenten van de doorloop; de merge door Carlo is GOV-18 (B-62; tot CHG-087: backlog klaar voor de bouw in Jira) | ACT-02.64, 02.69, GOV-18 | commit en push van de planbranch, spec-PR met PR-tekst (ter akkoord, al goedgekeurd, ter informatie, eenvoudscheck-regel); Carlo merget op GitHub | comment "gereed voor bouw" op het epic (0.18 PRC-10) | — |
| 22 | dev-loop of Carlo → Jira (buiten de scope) | status na To Do | na de keten | K10: de dev-loop zet In Progress, In Review, Klaar voor merge en Done (zonder Tests en labels sinds dev-loop B-211); Carlo de status bij eigen werk (ASM-89, ASM-100, ASM-101; B-59, B-62) | merge-melding als comment; Dr. Evil zet `done` | een agent die na de merge opruimt |
| 23 | Atlas → hoofdsessie → Atlas | ontwerppagina publiceren als Artifact (optioneel) | ACT-01.13, 01.24, 01.59, 01.60, 02.8 (CAP-39); ACT-02.6 en 02.7 bij een gewijzigd document | **Open (OPEN-47).** Volgens de instructies (geen feiten over Claude Code): Atlas zet de HTML in K5 en meldt het pad in K2; de hoofdsessie publiceert als Carlo dat wil of het project het voorschrijft (`regie` r.56); de URL gaat terug naar Atlas via K3, en Atlas zet hem in `STATUS.md` (atlas.md r.46, r.75; `architect-api-contracts` r.46). Hoe het publiceren technisch gaat, staat niet in de feiten | document op het issue | — |
| 24 | hoofdsessie → Atlas → hoofdsessie (ASM-109, bevestigd in B-46) | vraag over de werkpakketten tijdens de vaste controles (tot CHG-087: tijdens het maken van de backlog-items, ACT-02.11) | ACT-02.53 met PRC-04 | K1 of K3 → K2 | vraag van Dr. Evil aan Atlas over de opdeling (0.18 TL-08) | — |
| 27 | hoofdsessie → Carlo | vraag naar het Jira-project (B-58, ASM-126); nummer 27 omdat voorstel CHG-080 (achterhaald door B-59; dev-loop: vervalt door besluit 4b) rij 25 en 26 gebruikte | ACT-01.2, ACT-02.59 | K4 | Paperclip-project aanmaken (0.18 M-14) | — |
| 28 | dev-loop → hoofdsessie (vervallen, CHG-087) | signaal: laatste epic uit To Do opgepakt (ASM-129; B-59). Vervalt (dev-loop B-213 vraag 80); de melding bij openen noemt een epic waarvan alle slice-taken zijn opgepakt (ACT-07.4, rij 17) | was: aanleiding PRC-02 (ACT-30.8, dev-loop) | geen kanaal: dezelfde hoofdsessie (AGT-08) draait de dev-loop en de keten (aanname, CHG-082) | — (nieuw) | — |
| 29 | hoofdsessie → Trace → hoofdsessie → Atlas | testplan deel A per slice (B-62) | ACT-02.63, daarna ACT-02.68 | K1 (Trace leest criteria, use cases, bouwcontract en klassediagram, K5), K2 (deel A alleen in het eindbericht), K1 of K3 naar Atlas (letterlijk) | — (nieuw) | — |

## 3. De stand van de keten (ASM-104, bevestigd in B-46)

Eén bestand, `<root>/.devloop/stand-van-de-keten.md`, buiten git (sinds CHG-087; was `docs/stand-van-de-keten.md`), tenzij de projectregels een andere plek noemen. Alleen de hoofdsessie schrijft erin (K5). De agents lezen het. Atlas houdt daarnaast `STATUS.md` voor zijn eigen documenten (atlas.md r.75); daarin staan ook de datum van akkoorden en de goedkeuring van eisen, use cases en bedrijfsregels zoals de hoofdsessie die meldt. De datum van een akkoord staat dan in twee bestanden. **Bij een verschil is de stand leidend** (ASM-104, vraag 3).

| Sectie | Inhoud | Wie leest het |
| --- | --- | --- |
| Lopende stap | proces, stap, maker, datum | de hoofdsessie bij een hervatte of nieuwe sessie |
| Akkoorden | per GOV: datum, document en versie, de letterlijke vragen en antwoorden, nacontrole ja of nee | iedereen; dit is het bewijs in plaats van de kaart (FND-093) |
| Rondes | per controle of vragenloop: rondes, met of zonder voortgang (ASM-90) | de hoofdsessie en de vrager |
| Afkeuringen | per document het aantal (PRC-05) | de maker |
| Blokkades | reden, eigenaar, eerste of tweede melding (ASM-92) | de hoofdsessie |
| Doorloop | lopende doorloop van PRC-02 (ASM-33), met plan-werkmap en planbranch (CHG-087); sinds B-58 de sleutel van het epic van de slice en, als Jira niet bereikbaar is, "wacht op Jira" met datum en aantal pogingen (tot CHG-082 ook de datum van het laatste weekmoment) | de melding bij openen (ACT-07.4); de hoofdsessie |
| Project (B-58) | sleutel van het Jira-project (ASM-126) | de hoofdsessie bij ACT-02.59, 02.60, 02.61 en 07.4 (tot CHG-087 ook ACT-02.11) |

## 4. Vragenlopen

| Vragenloop | Route | Telling | Waar het verslag staat |
| --- | --- | --- | --- |
| Socrates of Atlas met Carlo (GS1, GS2, GS4, GS9, GS10, GS14) | K2 → K4 → K3 | geen (ASM-48, ASM-75, ASM-94) | `contextverslag.md`; de laatste vraag is "Klopt dit contextverslag?" (geen akkoord) |
| Sessie tussen Socrates en Atlas (B-50): de toets (GS3, GS11) en vragen tussen hen (PRC-04) | K2 → K1 of K3 → K2 → K3. Bij de toets een nieuwe opdracht per toetsronde (K1); binnen een toetsronde gaan de antwoorden van Socrates K2 → K3 terug naar dezelfde Atlas. De hoofdsessie geeft elk bericht letterlijk door. Een productkeuze midden in de sessie: K2 → K4 → K3 naar Carlo en terug (ASM-123) | toetsrondes hoogstens 2, daarna Carlo (`vragen-en-akkoordrondes` werkwijze 8); bij vragen rondes zonder voortgang, na 2 escalatie; in de stand. Een vraag aan Carlo telt niet als ronde | één lopend `contextverslag.md`, na elke ronde bijgewerkt door de vrager (bij de toets Atlas) en aan het eind bevestigd door de ontvanger (ASM-124, ASM-58) |
| Vraag van de hoofdsessie aan Atlas over de werkpakketten (ASM-109; overdracht 24) | K1 of K3 → K2; de hoofdsessie heeft geen eindbericht nodig (ACT-04.2) | rondes zonder voortgang, na 2 escalatie; in de stand | `contextverslag.md` (tijdens een doorloop in `<werkmap>/.devloop/`, CHG-087), door de hoofdsessie; Atlas bevestigt (ACT-04.55, 04.56) |
| Vraag aan een lichte variant | K1 → K2; zegt hij "start socrates" of "start atlas", dan K1 naar de volle variant | geen | geen; het antwoord staat in het eindbericht |
| Controle vóór het akkoord | K1 → K2 → K3 (maker) | controlerondes zonder voortgang, na 2 escalatie (ASM-90) | in de stand |
| Controle van de slice-spec door Atlas-licht met de eenvoudscheck (GOV-18; tot CHG-087: toets van de backlog-items door Atlas, ASM-83, vervallen) | K1 → K2 → K3 (Atlas verwerkt, ACT-03.7); na elke wijziging van de spec opnieuw ACT-02.64, 02.53 en de controle | controlerondes zonder voortgang, na 2 escalatie (ASM-90); een geweigerde SCHRAPPEN of VEREENVOUDIGEN is een vraag aan Carlo vóór de spec-PR (G-03.3) | in de stand |

## 5. Wat wegvalt, samengevat

- **Wekken zonder sessie.** Paperclip wekte agents bij een toewijzing, een comment of een opgeloste blocker, ook als niemand ingelogd was. In Claude Code gebeurt niets zonder open sessie (feiten, afleiding 3). Er is geen weekmoment of cron meer (B-59); alles in de keten hangt aan een open sessie (K8) of een verzoek van Carlo. FND-013 is vervallen.
- **De goedkeuringskaart.** Een akkoord is nu een antwoord in de vragendialoog, vastgelegd in de stand en als status in het document (feiten, afleiding 2). Er is geen object dat bij een nieuwe revisie vervalt.
- **Het bord en de limieten.** Kolommen, WIP-limieten en het budget van `delivery-management` vallen weg; de flowlimiet vervalt (ASM-93).
- **Het weekmoment-issue.** Afname, top 5, retro, focusdoel en limieten vallen weg. Het weekmoment vervalt ook in 1.0 (B-59); tot CHG-082 ging het de volgorde na en startte het PRC-02 (ACT-07.1).
- **Toewijzing en statussen.** De status staat in Jira (B-58); toewijzing gebruikt de keten niet. Tot CHG-081 was de map de status (B-44).
- **Gedeelde takenlijst.** Een lijst over sessies en agents heen is er in Claude Code niet (feiten §5); epics en slice-taken staan in Jira (B-58, B-62), de stand in een bestand.

## 6. Wat niet in de feiten staat

- Hoe een gewone achtergrond-subagent de hoofdsessie meldt dat hij klaar is (OPEN-32).
- Hoe de skill `regie` in de hoofdsessie komt, en dat Carlo daar typt (OPEN-45).
- Hoe de hoofdsessie een ontwerppagina als Artifact publiceert, en hoe de URL bij Atlas komt (OPEN-47; overdracht 23).
- Of plugin-agents zoals Socrates en Atlas de `CLAUDE.md` van de klantrepo krijgen, en of `omitClaudeMd` bij hen werkt (feiten §8, voorbehoud; FND-105).
- Of een agent skills uit een andere plugin kan gebruiken (OPEN-33).
- Of memory de stand kan bewaren (OPEN-36); daarom staat de stand in een bestand.
- Of en hoe de hoofdsessie Jira kan bedienen via een koppeling, en of een plugin-agent een Jira-tool kan krijgen of Jira via Bash kan lezen (OPEN-55; FND-107).
- Hoe lang het transcript van de hoofdsessie blijft (OPEN-39). De vragen over cron (OPEN-38, OPEN-40, OPEN-41) zijn vervallen met B-59.
