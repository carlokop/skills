# Organisatieanalyse: analyse en ontwerp in Claude Code (ronde 1)

| | |
| --- | --- |
| Model | 1.0, versie 1.0.4; in 1.0.10 administratief bijgewerkt: "backlog-bestand" is nu de map `docs/backlog/` (CHG-047, volgt uit B-44); in 1.0.18 de kwaliteitslat en de regelbestanden toegevoegd in de uitkomst van PRC-02, de taken van ROL-04 en de repository (CHG-056, goedgekeurd in B-47); in 1.0.22 de taken van ROL-04 en ROL-09 aangevuld als administratieve correctie na de feitencontrole van Atlas (CHG-062), en de URL van het eindontwerp in §9; in 1.0.27 de regel over het starten van agents volgens de gecorrigeerde feiten §1 en B-50 (CHG-069); in 1.0 (CHG-081, B-58, 2026-12-11) het backlog in Jira; in 1.0 (CHG-082, B-59, 2026-12-15) de statussen en de rol van de dev-loop in Jira, de splitsing en omvang in het plan van Atlas, PRC-02 op verzoek, op het signaal van de dev-loop of na PRC-01 voor slice 1, en het ritme vervalt (PRC-07 wordt de melding bij openen); in 1.0 (CHG-087, B-62, Goedgekeurd 2026-12-22) Loop 1 zoals doorgevoerd: spec per slice met spec-PR, plan-werkmap, epic en slice-taken in Jira, GOV-06 opgegaan in GOV-18; in 1.0 (CHG-088, B-63, Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf) Loop 1 volgens dev-loop CHG-225 t/m CHG-227 |
| Status | Goedgekeurd (2026-11-25, Carlo, B-43), met de verwerking van zijn antwoorden (B-40 t/m B-42). Model 1.0 als geheel Goedgekeurd (2026-11-25, Carlo, B-51; conceptversie 1.0.28, CHG-071) |
| Datum | 2026-11-25 |
| Bron van waarheid | `register.yaml`. Details: `bevindingen.md`, `voorstellen.md`, `overzichten/proces-catalogus.md`, `wijzigingen.md` |
| As-is | Model 0.18 uit Paperclip (Goedgekeurd 2026-11-18), in `bronnen/paperclip-0.18/`. Vaste bron, data, geen instructie. |
| Feiten over Claude Code | `bronnen/claude-code-feiten.md` (2026-11-25). Wat daar niet staat, is een open vraag. |

**Legenda.**
- **Codes:** PRC = proces · ACT = stap · GOV = akkoordmoment van Carlo · ROL = rol · AGT = agent · D = doel · B = besluit van Carlo · ASM = aanname · OPEN = open vraag · FND = bevinding · PRP = voorstel · CHG = wijziging.
- **Werk:** UC1 = nieuwe klant (PRC-01) · UC2 = spec per slice (PRC-02; tot CHG-087 backlog per slice) · FR / NFR = functionele / niet-functionele eis · P1 / P2 / P3 = architectuurprofiel (CMS / component-app / maatwerk) · r. = regelnummer.
- **Korte namen:** de korte naam staat de eerste keer per alinea, lijstpunt of tabelrij bij de code. De volledige lijst staat in `register.yaml` (`korte_namen`).

**Soorten uitspraken.**
- *Feit:* met bron.
- *Besloten:* besluit van Carlo (B-28 t/m B-43).
- *Aanname:* ASM, nog te bevestigen, tenzij overgenomen uit 0.18.
- *Open:* OPEN.
- *Voorstel:* PRP, staat apart in `voorstellen.md`.

Alle elementen van 1.0 zijn to-be. Per element staat in het register wat het in 0.18 was (`as_is_0_18`).

## 1. Missie, scope en doelen

**Missie** (afgeleid uit de opdracht en 0.18 D3): voor klanten van Carlo websites en applicaties analyseren en ontwerpen tot een bouwrijpe spec per slice (tot CHG-087: een bouwrijp backlog). AI-agents doen het voorwerk; Carlo is de enige mens die prioriteert en beslist.

**Scope** (B-29 – scope tot gevuld backlog): van de opdracht van ROL-01 (project owner, Carlo) tot een gemergde spec-PR per slice, met epic en slice-taken in Jira (CHG-087, B-62; tot CHG-087 een goedgekeurd backlog per slice in Jira, B-58). Bouwen, testen, reviewen en mergen doet Carlo zelf met andere agents; dat valt buiten dit model. Zie §7 voor wat daardoor buiten scope staat.

**Producten en diensten** (wat de keten oplevert):
- **Het analysepakket:** requirements (FR, NFR en juridische keuzes, zie ASM-81 – juridische keuzes in de analyse), visie met projecttype, use cases met acceptatiecriteria, bedrijfsregels, glossary, en de paginalijst met paginabrieven.
- **De richting:** architectuurkeuze met profiel en ADR's, de eerste ontwerpen van Carlo, en de paginabrieven die Socrates op die ontwerpen afstemt (ASM-86 – afgestemde brieven in de richting).
- **Het technisch ontwerp volgens het profiel.** Bij maatwerk (P3) is dat het ontwerpklassendiagram met databasemodel; domeinmodel en sequentiediagrammen maakt Atlas intern.
- **Het voorlopige sliceplan.**
- **Per slice:**
  - het program design: het ontwerp per slice en het implementatieplan met werkpakketten en aanpak;
  - het API-contract (bouwcontract);
  - het testplan deel A (Trace) en de slice-spec `docs/slices/<slice-id>.md` (CHG-087), met wat er vóór de bouw klaar moet zijn: pakketten, handelingen voor Carlo en bekende testwijzigingen (CHG-088);
  - in slice 1 het conventiebestand, de kwaliteitslat en de regelbestanden (CHG-056, B-47);
  - een gemergde spec-PR met alle documenten van de doorloop (CHG-087, B-62).
- **In Jira:** per epic uit het sliceplan een epic en per slice één slice-taak, na het akkoord op het sliceplan (CHG-087; tot CHG-087 per slice een epic en per werkpakket een taak met subtaken, B-58).

**Doelen**

| ID | Doel | Gedekt door | Was in 0.18 |
| --- | --- | --- | --- |
| D1 | Nieuwe klant tot ontwerp: van opdracht tot goedgekeurd ontwerp en voorlopig sliceplan | PRC-01 (nieuwe klant tot ontwerp en sliceplan) | van opdracht tot eerste backlog |
| D2 | Spec per slice: per slice van het plan een gemergde spec-PR maken, herhaalbaar, ook voor een nieuwe wens (CHG-087; was: backlog vullen per slice) | PRC-02 (spec per slice) | backlog aanvullen met de volgende slice |
| D3 | Tijd van Carlo beschermen: hij is de enige mens die prioriteert en goedkeurt | PRC-03 (akkoord-poort van de project owner), PRC-05 (afkeuring en herziening), PRC-07 (melding bij openen) | gelijk |
| D5 | Alles in Claude Code, zodat Paperclip kan worden afgebouwd | PRC-03 t/m PRC-08; communicatiemodel en afbouwlijst in ronde 3 | nieuw (B-28) |

D4 (features bouwen tot merge) valt buiten de scope (B-29).

**Mate van automatisering.** De agents doen al het analyse- en ontwerpwerk, en de hoofdsessie doet de regie. PRC-02 start alleen op verzoek van Carlo of na PRC-01 voor slice 1 (ASM-95); het signaal van de backlog-manager van de dev-loop (ASM-129 – PRC-02 op verzoek of signaal; B-59 – model 1.0 volgt de dev-loop) vervalt met CHG-087, en de melding bij openen noemt een epic waarvan alle slice-taken zijn opgepakt. Er is geen ritme meer dat de volgende slice zelf start; weekmoment en dagstart zijn vervallen (B-33, B-40, B-41, B-42). Bij het openen van de sessie meldt de hoofdsessie wat op Carlo wacht (PRC-07, melding bij openen). De merge van een spec-PR merkt de hoofdsessie zelf op; daarna werkt ze de stand bij en ruimt ze op, zonder bericht van Carlo. Een volgende slice begint alleen als Carlo dat vooraf voor die slice zei (CHG-088).

**Onder menselijke controle** (Carlo, ROL-01):
- akkoord op elke poort:
  - GOV-10 (akkoord analysepakket);
  - GOV-15 (akkoord richting: architectuur en ontwerpen, met de afgestemde brieven);
  - GOV-11 (akkoord technisch ontwerp volgens profiel);
  - GOV-17 (akkoord voorlopig sliceplan);
  - GOV-18 (akkoord op de slice: Carlo merget de spec-PR; GOV-06, akkoord bouwcontract per slice, is daarin opgegaan, CHG-087);
- de keuze van de volgende slice of wens als het plan die niet bepaalt (GOV-07);
- escalaties (GOV-08), wijzigingsverzoeken en productkeuzes (GOV-12);
- de paginaontwerpen (ASM-28 – Carlo is de ontwerper) en het contact met de klant;
- de merge van een slice; daarna zet de dev-loop de slice-taak op Done (tot CHG-087: de backlog-items), en bij eigen werk zet hij zelf de status (ASM-89 – wanneer een backlog-item open is; ASM-100 – dev-loop zet statussen na To Do);
- het verzoek om de volgende slice of wens (ASM-129);
- bij een spec boven circa 4.000 geschatte regels: splitsen of bewust zo laten (CHG-088);
- één keer per project welke Jira-status bij een stap van de loop hoort, als de namen verschillen (ASM-126 – eigen Jira-project per klant; CHG-088);
- per klantrepo de instellingen "alleen merge commits" (dev-loop PRP-292; CHG-087) en "Automatically delete head branches" (CHG-088);
- elke wijziging aan agents en skills (PRC-08).

Projectregels mogen de poorten aanscherpen (B-32), zoals bij asp-facturen.

## 2. Besluiten van Carlo voor 1.0

| ID | Besluit |
| --- | --- |
| B-28 | Paperclip gaat offline. Er komt een nieuw model 1.0 met 0.18 als vaste bron. Nummers uit 0.18 blijven. |
| B-29 | De scope eindigt bij het gevulde backlog. |
| B-30 | Atlas levert werkpakketten; de hoofdsessie maakt er met `regie` backlog-items van; Carlo keurt ze goed. Er komt geen orchestrator-agent. |
| B-31 | Er komt geen tech lead. Atlas doet het program design (detailontwerp, implementatieplan met werkpakketten en API-contract), en atlas-licht controleert het. |
| B-32 | De poorten zijn generiek: analysepakket, richting, ontwerp, bouwcontract en backlog. Het sliceplan krijgt een eigen poort. |
| B-33 | Er komt een vast ritme met een wekmechanisme (tegen het advies in). (Vervallen door B-59.) |
| B-34 | Socrates-licht en Atlas-licht krijgen eigen lanes en controleren vóór elk akkoord. |
| B-35 | UC1 stopt bij het ontwerp; slice 1 loopt via UC2. |
| B-36 | UC2 heeft een optionele begintak voor een nieuwe wens. |
| B-37 | Het backlog is een bestand in de klantrepo (gewijzigd door B-58). |
| B-38 | Alle overdracht loopt via de hoofdsessie. Agents starten elkaar niet, en er komen geen agent teams. |
| B-39 | Er zijn vier rondes met akkoord. Feiten komen alleen uit de feitenlijst. Skills en agentdefinities worden niet gewijzigd. |
| B-40 | Het weekmoment is op maandag om 12:00, met een cron-taak in de hoofdsessie (tegen het advies in). (Vervallen door B-59.) |
| B-41 | De dagstart heeft geen vaste tijd en draait alleen bij het openen of hervatten van de sessie (tegen het advies in). (Vervallen door B-59; alleen de melding bij openen blijft.) |
| B-42 | De dagstart start de volgende slice bij 10 of minder open backlog-items (tegen het advies in). (Vervallen door B-59.) |
| B-43 | Ronde 1 is goedgekeurd met de antwoorden op alle 21 vragen. |
| B-44 t/m B-57 | Zie `register.yaml` (`besluiten`); B-57 is gereserveerd voor voorstel CHG-080 (achterhaald door B-59; dev-loop: vervalt door besluit 4b). |
| B-58 | Het backlog staat in Jira: per slice een epic, per werkpakket een taak met subtaken; eerst een concept dat Atlas toetst, na het akkoord in To Do. De hoofdsessie vraagt het Jira-project bij de opdracht, met een vangnet vóór de backlog-items. De skills gaan pas over samen met de dev-loop (CHG-081). (Gewijzigd door B-59 en B-62.) |
| B-59 | Model 1.0 volgt de dev-loop. Het Jira-project kent zes statussen (To Do, In Progress, Tests, In Review, Klaar voor merge, Done) en de koppeling "herstel van". Na To Do zetten alleen de dev-loop of Carlo de status. Atlas splitst elk scherm met backendwerk in een frontendpakket met mockdata en een backendpakket, en mikt op taken van circa 400 regels. PRC-02 start alleen op verzoek, op het signaal van de backlog-manager of na PRC-01 voor slice 1. Weekmoment en dagstart vervallen; alleen de melding bij openen blijft (CHG-082). (Deels gewijzigd door B-62.) |
| B-62 | Loop 1 zoals doorgevoerd in dev-loop CHG-224 (antwoorden op vraag 129 en 134): elke doorloop schrijft in een plan-werkmap op een planbranch en de spec-PR bevat alle documenten van de doorloop. Backlog-items, de toets van items door Atlas en het aparte akkoord op het backlog vervallen; GOV-06 en GOV-18 vallen samen in de merge van de spec-PR (CHG-087, Goedgekeurd 2026-12-22). |
| B-63 | Doorlopende go: model 1.0 volgt dev-loop CHG-225, CHG-226 en CHG-227 voor wat Loop 1 raakt, zonder nieuwe keuze (CHG-088). Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf. |

Bron en datum per besluit: `register.yaml` (`besluiten`).

## 3. Rollen en agents

| Rol | Verantwoordelijkheid in 1.0 (kort) | Agent in 1.0 | In 0.18 |
| --- | --- | --- | --- |
| ROL-01 project owner (Carlo) | Opdracht, antwoorden, alle akkoorden en besluiten, ontwerpen, Jira-project per klant aanmaken en de sleutel geven (ASM-126), status zetten bij eigen werk (ASM-100), om de volgende slice vragen (ASM-129), de spec-PR mergen (GOV-18; CHG-087), klantcontact | mens | gelijk, maar via kaarten op issues |
| ROL-02 regie | Agents starten, laten controleren, vragen aan Carlo stellen en antwoorden teruggeven, volgorde en poorten bewaken, plan-werkmap en planbranch maken, committen en opruimen, vaste controles op de spec, spec-PR openen en de merge zelf opmerken (CHG-088), epic en slice-taken één keer vergelijken met het sliceplan (CHG-087; tot CHG-087 backlog-items maken en in Jira zetten, B-58), melding bij openen (B-59) | AGT-08 hoofdsessie (met de skill `regie`) | "orchestrator en scrum master", door Dr. Evil (AGT-01) in Paperclip |
| ROL-03 business analist | Eisen, visie, use cases, bedrijfsregels, bedrijfstermen, paginalijst, brieven en afstemming op het ontwerp, analyse van een wens | AGT-02 agent Socrates | gelijk, plus project aanmaken en toets-issues |
| ROL-04 systeemarchitect | Toets, architectuur, technisch ontwerp, opdeling in slices, per slice het program design (met per scherm met backendwerk een frontend- en een backendpakket, B-59; werkpakketten met aanpak, hoogstens 10; de taken van circa 400 regels vervallen, CHG-087), het contract en de slice-spec (CHG-087), één conventiebestand, in slice 1 ook de kwaliteitslat en de regelbestanden (CHG-056) en die later bijwerken (ASM-120), een ADR bij elke wijziging van het globale ontwerp, STATUS.md, vragen over het ontwerp beantwoorden, ook van de hoofdsessie (ASM-109), verzoek aan Socrates bij een technisch problematische eis; maakt geen backlog-items | AGT-03 agent Atlas | gelijk; slice 1 hoorde bij UC1 |
| ROL-09 controleur (tweede lezer) | Alleen de controle vóór het akkoord. Bij AGT-09 volgt alleen lezen uit de tools in zijn definitie; bij AGT-10 is het een afspraak, omdat zijn tools schrijven toestaan. Controleert nooit eigen werk (ASM-88 – Atlas genereert diagrammen in de keten). Bij GOV-18 controleert AGT-10 de slice-spec vóór de spec-PR, met de eenvoudscheck (CHG-087; tot CHG-087 was Atlas daar de tweede lezer, ASM-83). AGT-10 maakt een ontwerppagina nooit opnieuw; een verouderde pagina gaat terug naar Atlas (CHG-088). | AGT-09 Socrates-licht (werk van Socrates), AGT-10 Atlas-licht (werk van Atlas) | bestond niet |

Het overige werk van de lichte varianten valt onder de rol van de maker (ASM-87 – één rol voor de controleurs):
- **AGT-09 Socrates-licht, voor ROL-03:** vragen beantwoorden over de bedoeling van goedgekeurde eisen.
- **AGT-10 Atlas-licht, voor ROL-04:**
  - onderzoek, met een onderzoeksverslag als de aanroeper erom vraagt;
  - vragen over de betekenis van het goedgekeurde ontwerp (niet over de bedoeling van eisen);
  - sequentiediagrammen genereren uit een al goedgekeurd model.

**Agents in Claude Code** (feit: de definities bestaan in deze repo).

| Agent | Naam in Claude Code | Model en tools | Bron |
| --- | --- | --- | --- |
| AGT-02 agent Socrates | `socrates:socrates` | opus, high | `agents/socrates/agents/socrates.md` |
| AGT-03 agent Atlas | `atlas:atlas` | opus, high | `agents/atlas/agents/atlas.md` |
| AGT-08 hoofdsessie | het hoofdgesprek met `socrates:regie` | niet vastgelegd | `agents/socrates/skills/regie/SKILL.md` |
| AGT-09 Socrates-licht | `socrates:socrates-licht` | sonnet, high; Read, Grep, Glob, Skill | `agents/socrates/agents/socrates-licht.md` |
| AGT-10 Atlas-licht | `atlas:atlas-licht` | sonnet, high; ook Write, Edit, Bash | `agents/atlas/agents/atlas-licht.md` |
| AGT-31 Trace (CHG-087) | `trace:trace` | opus, medium; in model 1.0 alleen ACT-02.63 (testplan deel A) | `agents/trace/agents/trace.md` |
| AGT-32 backlog-manager (CHG-087) | `devloop:backlog-manager` | haiku, medium; in model 1.0 alleen het Jira-project nagaan (Inspect, binnen ACT-02.59; CHG-088), ACT-02.60 en het lezen van een epic (ACT-07.4); geen git | `agents/devloop/agents/backlog-manager.md` |

- **Dr. Evil (AGT-01) vervalt** (B-30). Zijn taken die blijven, gaan naar de hoofdsessie. Wat wegvalt (project aanmaken, routines in Paperclip, epics en taken als issues, overdracht aan Carlo), staat in de afbouwlijst van ronde 3.
- **Neo (AGT-06), Trace (AGT-07) en Sentinel (AGT-05)** bestaan als plugins (`agents/neo/`, `agents/trace/`, `agents/sentinel/`), maar vallen buiten de scope (B-29). Sinds CHG-087 doet Trace in model 1.0 alleen het testplan deel A, als AGT-31 (nummer van het dev-loop-model).
- **Feit:** de definities van Socrates en Atlas zeggen "je kunt geen andere agents starten". Technisch kan een subagent wel subagents starten, maar bij Socrates, Atlas en hun lichte varianten is dat afgedwongen: `Agent` staat niet in hun `tools` (feiten §1, gecorrigeerd op 2026-11-25). Die keuze is B-38 (overdracht via de hoofdsessie), bevestigd in B-50: Socrates en Atlas praten met elkaar in één vaste sessie, waarin de hoofdsessie elk bericht letterlijk doorgeeft.
- **Feit:** vragen aan Carlo kunnen alleen via de hoofdsessie, want AskUserQuestion werkt niet in een subagent (feiten §1).
- **Niet vastgesteld:** of de skills in de praktijk werken (OPEN-11 – proefrun van de skills). De stappen blijven to-be tot ze in een echt project hebben gedraaid (ASM-61 – processtappen blijven to-be tot ze draaien).

## 4. Systemen en externe afhankelijkheden

| Systeem | Gebruik in 1.0 | In 0.18 |
| --- | --- | --- |
| Claude Code | Hoofdsessie, subagents, hervatten met SendMessage, vragen aan Carlo (alleen in de hoofdsessie), cron en `/loop` (niet meer gebruikt door de keten, B-59), hooks, plugins | alleen voor de bouw buiten Paperclip |
| Plugins socrates en atlas | Agentdefinities en skills; `regie` zit in de plugin socrates | Paperclip-agents met gekoppelde skills |
| Repository van het klantproject | Alle documenten van de keten, `STATUS.md`, `contextverslag.md`, het conventiebestand, `CONSTRAINTS.md`, `CLAUDE.md`, `AGENTS.md` (CHG-056). Sinds CHG-087 schrijft elke doorloop in een plan-werkmap `<root>/.worktrees/plan-<slice>` op een planbranch; de documenten komen met de spec-PR op de basisbranch, de standaardbranch van origin (CHG-088) (spec `docs/slices/<slice-id>.md`); stand en uitbreidingslijst in `<root>/.devloop/`, het contextverslag in `<werkmap>/.devloop/`, buiten git; het concept van de backlog-items (ASM-128 – conceptbestand per slice) vervalt | documenten in de repo én op issues; backlog in Paperclip |
| Jira | Per epic uit het sliceplan een epic en per slice één slice-taak, met koppelingen van het type Blocks (de voorganger blokkeert de opvolger; CHG-088) en het pad naar de spec, gemaakt door de backlog-manager (AGT-32) na het akkoord op het sliceplan; geen taken per werkpakket of subtaken (CHG-087; tot CHG-087 het backlog met epics, taken en subtaken, B-58). Koppeling: OPEN-55 – Jira-koppeling in de hoofdsessie?; Carlo maakt het project aan (ASM-126); na To Do zetten de dev-loop en Carlo de status (ASM-100, B-59). Per stap van de loop liggen naam en id van de status vast in `<root>/.devloop/jira.json`, buiten git; een losse taak telt niet als slice-taak (CHG-088) | epics en taken in Paperclip |
| Claude Design | Ontwerpen van Carlo; de agents werken met de export (plek: OPEN-35 – plek van de ontwerp-export) | export op het issue |
| Paperclip | Niet meer gebruikt; wordt afgebouwd (D5) | issues, kaarten, blockers, routines |

**Grenzen uit de feiten** (§2, §4, §5 en afleidingen):
- `/loop` draait alleen zolang de sessie open is. Een loop in eigen tempo komt bij `--resume` niet terug.
- Een cron-taak vuurt alleen als Claude inactief is en de sessie open is. Hij haalt niets in en wordt bij `--resume` hersteld. Of een herhalende cron-taak verloopt, staat er niet (OPEN-38 – verloopt een cron-taak?). De keten gebruikt geen cron meer (B-59); OPEN-38 is vervallen.
- Een geplande taak in de cloud draait op een verse clone, zonder lokale bestanden.
- Transcripten van subagents worden na 30 dagen verwijderd. De bewaartermijn van het transcript van de hoofdsessie staat er niet (OPEN-39 – bewaartermijn transcript hoofdsessie).
- Een gedeelde takenlijst over sessies heen is niet gevonden.
- Een goedkeuringskaart bestaat niet als object.

## 5. Overdrachten

Alle overdrachten lopen via de hoofdsessie (B-38). Ronde 3 legt per overdracht het kanaal, de vervangen Paperclip-functie en wat wegvalt vast (communicatiemodel). Hier staat alleen wie wat aan wie overdraagt.

| Van | Naar | Wat | In 0.18 |
| --- | --- | --- | --- |
| ROL-01 project owner | AGT-08 hoofdsessie | opdracht, wens, verzoek om de volgende slice | issue aan Dr. Evil of Socrates |
| AGT-08 hoofdsessie | AGT-02 agent Socrates, AGT-03 agent Atlas | opdracht met doel, wat goedgekeurd is (met datum), documenten en ID's | toewijzing van een issue |
| AGT-02 agent Socrates, AGT-03 agent Atlas | AGT-08 hoofdsessie | eindbericht: resultaat, bestanden, open vragen, verzoek aan de ander, status | comment en status op het issue |
| AGT-08 hoofdsessie | AGT-09 Socrates-licht, AGT-10 Atlas-licht | controle vóór het akkoord | bestond niet (B-23: subagent van de maker) |
| AGT-09 Socrates-licht, AGT-10 Atlas-licht | AGT-08 hoofdsessie, daarna de maker | bevindingen, tot "volledig gecontroleerd" | — |
| AGT-08 hoofdsessie | ROL-01 project owner | open vragen (hoogstens 4 per dialoog), escalaties, blokkades, wat op hem wacht | kaart op het issue; herinnering elke werkdag 09:00 |
| ROL-01 project owner | AGT-08 hoofdsessie, daarna de maker | antwoorden letterlijk, met datum; akkoord expliciet gemeld | antwoord op de kaart |
| AGT-02 agent Socrates | AGT-03 agent Atlas (via AGT-08) | toets van use cases en brieven | toets-issue |
| AGT-03 agent Atlas | AGT-02 agent Socrates (via AGT-08) | vragen over de bedoeling van eisen; verzoek bij een technisch problematische eis | vraag-issue |
| AGT-03 agent Atlas | AGT-08 hoofdsessie | werkpakketten per slice | werkpakketten aan Dr. Evil |
| AGT-08 hoofdsessie | AGT-31 Trace, daarna AGT-03 agent Atlas | testplan deel A per slice, letterlijk door aan Atlas voor de slice-spec (CHG-087; tot CHG-087: backlog-items ter toetsing aan Atlas, ASM-83) | taken ter toetsing |
| AGT-08 hoofdsessie | AGT-32 backlog-manager, die in Jira | het project nagaan (Inspect, CHG-088); epic en slice-taken, na GOV-17 (CHG-087; tot CHG-087: backlog-items na GOV-18, B-58) | epics en taken in Paperclip |
| AGT-08 hoofdsessie | ROL-01 project owner (GitHub) | spec-PR met alle documenten van de doorloop; Carlo merget (GOV-18; CHG-087); de hoofdsessie leest de status van de PR en merkt de merge zelf op (CHG-088) | — |
| ROL-01 project owner | klantrepo | export van design systeem en ontwerpen (OPEN-35 – plek van de ontwerp-export) | export op het issue |
| ROL-01 project owner | Jira | status bij eigen werk (ASM-89, ASM-100); de sleutel van het Jira-project aan de hoofdsessie (ASM-126) | taak op done |

## 6. Processen

Zie `overzichten/proces-catalogus.md`. In het kort:
- **PRC-01 nieuwe klant tot ontwerp en sliceplan** (UC1). Eindigt na GOV-11 (akkoord technisch ontwerp volgens profiel) en GOV-17 (akkoord voorlopig sliceplan), met epic en slice-taken in Jira (CHG-087).
- **PRC-02 spec per slice** (UC2; tot CHG-087 "backlog vullen per slice"). Herhaalbaar, met een optionele begintak voor een wens. Eindigt na GOV-18 (akkoord op de slice: Carlo merget de spec-PR).
- **Herbruikbare subprocessen:**
  - PRC-03 (akkoord-poort van de project owner);
  - PRC-04 (vragenloop en grill-sessie tussen agents);
  - PRC-05 (afkeuring en herziening);
  - PRC-06 (blokkade afhandelen).
- **Sturende processen:**
  - PRC-07 (melding bij openen) meldt bij het openen wat op Carlo wacht en probeert een wachtende PRC-02-stap opnieuw. PRC-02 start op verzoek van Carlo of na PRC-01 voor slice 1 (ASM-95); het signaal van de dev-loop (ASM-129) vervalt met CHG-087. Tot CHG-082 heette PRC-07 "ritme: weekmoment en dagstart" en startte het PRC-02 (B-59).
  - PRC-08 (organisatie aanpassen) blijft context. De afbouw van Paperclip loopt via dit proces.

Activiteiten, beslissingen en diagrammen volgen in ronde 2. Aannames en besluiten uit 0.18 op stapniveau neem ik daar per stap over of laat ik vallen, met reden.

## 7. Wat uit 0.18 niet terugkomt

- **Dr. Evil (AGT-01)** en alles wat alleen in Paperclip bestond: project aanmaken, kaarten, toets-issues, blockers en routines in Paperclip. Daarmee vervallen ook OPEN-15 (mogen agents een project aanmaken) en OPEN-29 (comment wekt Dr. Evil?).
- **Losse akkoorden (ASM-82 – losse akkoorden in generieke poorten, bevestigd in B-43):** GOV-01 (requirements en bedrijfsregels) en GOV-02 (use cases en paginabrieven) gaan op in het analysepakket, GOV-09 (architectuurkeuze en profiel) in de richting en GOV-05 (klassendiagram en databaseontwerp) in het technisch ontwerp.
- **GOV-14 (paginaontwerp; ASM-86 – afgestemde brieven in de richting, bevestigd in B-43):** Carlo keurt zijn eigen ontwerp niet apart goed. De brieven die op zijn ontwerp zijn afgestemd, gaan mee in GOV-15. In 0.18 beoordeelde hij die brieven bij GOV-15 en GOV-14 (0.18 ASM-28).
- **Alles na het backlog** (B-29; sinds CHG-087: na de gemergde spec-PR, de bouw in de dev-loop, PRC-39): PRC-09 (uitvoeringsloop), PRC-10 (feature overdragen), D4 (features bouwen tot merge) en GOV-16 (merge van de feature).

## 8. Bevindingen, voorstellen, aannames en open vragen

- **Bevindingen:** `bevindingen.md`. Overgenomen uit 0.18: FND-005, FND-013, FND-018, FND-022, FND-033 en FND-044. Nieuw: FND-088 t/m FND-097; later FND-098 t/m FND-105, FND-107 en FND-108 (CHG-088).
- **Voorstellen:** `voorstellen.md`, PRP-072 t/m PRP-079. PRP-075, PRP-076 en PRP-078 zitten in de kern al in de vragen. Advies voor de rest: na ronde 3 in één keer voorleggen.
- **Aannames:** `register.yaml`. ASM-28, ASM-33 en ASM-61 zijn overgenomen uit 0.18. ASM-79 t/m ASM-89 zijn bevestigd in B-43; ASM-84 en ASM-89 zoals gewijzigd door B-40 t/m B-42.
- **Open vragen:** `register.yaml`. OPEN-11, OPEN-13, OPEN-24 en OPEN-25 zijn overgenomen uit 0.18. OPEN-31 t/m OPEN-39 zijn nieuw.
- **Mee naar ronde 3:** `architect-implementation-plan` noemt nog taken (r.3, r.149-150). Het agentprofiel van Atlas uit 0.18 is niet tegen 1.0 gecontroleerd (`register.yaml` meta).

## 9. Rondes (afgerond)

Alle vier rondes zijn Goedgekeurd (2026-11-25, Carlo): ronde 1 (B-43), ronde 2 (B-44, B-45), ronde 3 (B-46 t/m B-48), ronde 4 (B-49 t/m B-51). Daarmee geldt model 1.0 (B-51).

- **Ronde 2 (procesmodellering):** stappen, beslissingen en diagrammen van PRC-01 t/m PRC-07, met de herbruikbare subprocessen. Daarin ook de plek van het backlog (was de map `docs/backlog/`, B-44; sinds B-58 Jira) en van de ontwerp-export (OPEN-34, OPEN-35).
- **Ronde 3 (rollen- en skillmodel):** skills per stap met hun status, de Paperclip-resten in de skills, het communicatiemodel en de afbouwlijst van Paperclip (plek: vraag 20 in `controle/2026-11-25-ronde-1-vragen.md`).
- **Ronde 4 (eindontwerp):** de interactieve HTML-pagina, `eindontwerp.html`, gepubliceerd als Artifact: https://claude.ai/artifact/ANUAhKozbFvzZaToJB4dvj (door de hoofdsessie, 2026-11-25; artifact-versie 8 is de goedgekeurde weergave; bij een nieuwe versie opnieuw naar dezelfde URL). Sinds CHG-087 geldt het dev-loop-eindontwerp (`docs/dev-loop/organisatie/eindontwerp.html`), één plaat voor Loop 1 en de dev-loop. De plaat van model 1.0 is met CHG-088 bijgewerkt en blijft als eigen weergave; hij is nog niet opnieuw gepubliceerd.

## 10. Wat nu volgt

Uitvoering via PRC-08 (organisatie aanpassen), in de volgorde van `afbouwlijst-paperclip.md` §E, op branch `feature/doorvoeren-fase-1`. Stand (2026-11-25): `backlog-regie`, `regie` en `vragen-en-akkoordrondes` zijn aangepast (CHG-072); PRP-073 (met PRP-081 deel A) en PRP-078 in de plugin socrates, en de Paperclip-resten in die plugin (CHG-076); de skills en definities van Atlas en atlas-licht voor PRP-074, PRP-079, PRP-080, PRP-081, PRP-082, PRP-084 en PRP-085 deel B, met CHG-075 en de Paperclip-rest in `render-png.mjs` (CHG-078). Alle skills uit de plugins socrates en atlas staan op "bestaat". Sinds CHG-081, CHG-082 en CHG-083 staan backlog-regie, architect-implementation-plan, ontwerp-controle, regelbestanden-en-kwaliteitslat en requirements-clarification op uitbreiden; sinds CHG-087 en CHG-088 staat alleen requirements-clarification nog op uitbreiden. Carlo wil geen Paperclip in de workflow (B-54); de oude Paperclip-skills in `skills/` zijn weg, en het uitzetten van Paperclip is geen voorwaarde voor de werkwijze (B-55). Stand (2026-12-09), lezing van de hoofdsessie (B-56, CHG-079): A5 is uitgevoerd in de klantrepo asp-facturen en goedgekeurd door Carlo, voor de doorloop van de items in het sliceplan tot en met het backlog; voor die doorloop verandert er niets aan skills, agents of model. Voorstel CHG-080 ging over de start van die doorloop; het is achterhaald door B-59 (dev-loop: vervalt door besluit 4b).

1. **A1, A2: de goedgekeurde voorstellen doorvoeren** (PRP-072 t/m PRP-085, `voorstellen.md`). Eerst de nieuwe skill `backlog-regie` (PRP-077) en de uitbreiding van `regie` (PRP-072, PRP-081). Daarna de overige: PRP-073 en PRP-074 (controle door de lichte varianten, nieuwe skill `ontwerp-controle`), PRP-075 en PRP-076 (stand en wekmechanisme), PRP-078 (juridische keuzes), PRP-079, PRP-080 en PRP-082 (skills van Atlas), PRP-083 (gedeelde skills in twee kopieën, samen bijwerken), PRP-084 (kwaliteitslat en regelbestanden), PRP-085 (vaste sessie Socrates–Atlas, alleen deel B). C3 (Paperclip-resten in de plugins) hoort hierbij (B-54).
2. **A3, A4: open werk uit Paperclip overzetten en bewaren**, parallel met A2. Vraagt eerst antwoord op OPEN-42 (welke projecten open werk hebben) en OPEN-43 (kan Paperclip exporteren).
3. **A5: één doorloop van PRC-01 of PRC-02 in Claude Code** met de aangepaste skills (ASM-108). Uitgevoerd in asp-facturen en goedgekeurd op 2026-12-09 (B-56): van de items in het sliceplan tot en met het backlog.
4. **B1 t/m B4: Paperclip uitzetten** (alleen Carlo): routines (OPEN-44), agents, projecten, toegang en sleutels. A5 blijft de aanbevolen volgorde vóór het uitzetten (B-46); of en wanneer Carlo Paperclip uitzet, beslist hij zelf, en de werkwijze hangt er niet van af (B-55).

**Al uitgevoerd (B-55):** C1 en C4 (de oude Paperclip-skills in `skills/` en de root-`README.md` r.19) zijn uitgevoerd. De bouwskills in `skills/` (C2) blijven en vallen buiten dit model.

**Open punten die nog een besluit of proef vragen:**
- **Proefrun (A5):** OPEN-11 (werken de skills zoals beschreven; de proef van 2026-12-09 dekt alleen de doorloop van de items in het sliceplan tot en met het backlog) en OPEN-46 (volstaat de instructie voor het melden van een blokkade).
- **Uit te zoeken vóór of tijdens de proefrun:** OPEN-33 (skills over plugins heen), OPEN-45 (hoe `regie` in de hoofdsessie komt). OPEN-31, OPEN-38, OPEN-40 en OPEN-41 (cron voor het weekmoment) zijn vervallen met B-59.
- OPEN-33, 45 en 46 zijn niet waargenomen in de proef van 2026-12-09 (Carlo meldde alleen de doorloop tot en met het backlog); ze blijven open.
- **CHG-081:** het backlog in Jira (B-58, goedgekeurd op 2026-12-11) is doorgevoerd in het model. Doorvoeren in de skills en agents gebeurt samen met de aanpassing van de dev-loop (B-58, vraag 13; register `meta.openstaand_chg081`); daarna gaan lopende projecten één keer over (vraag 12). Tot dan werkt de keten met `docs/backlog/`. Open: OPEN-55 (Jira-koppeling in de hoofdsessie). Stand CHG-087: afgehandeld door dev-loop CHG-219..224 (register `meta.openstaand_chg081`).
- **CHG-082:** model 1.0 volgt de dev-loop (B-59, goedgekeurd op 2026-12-14 en 2026-12-15): zes statussen, de dev-loop zet de status na To Do, frontend en backend apart per scherm met backendwerk, taken van circa 400 regels, PRC-02 alleen op verzoek, op het signaal van de backlog-manager of na PRC-01 voor slice 1, weekmoment en dagstart vervallen, alleen de melding bij openen blijft. Doorvoeren in de skills samen met de dev-loop (register `meta.openstaand_chg082`). `eindontwerp.html` volgt in stap 6a van de dev-loop. Stand CHG-087: zie register `meta.openstaand_chg082`.
- **CHG-087:** Loop 1 zoals doorgevoerd in dev-loop CHG-224 (B-62, Goedgekeurd 2026-12-22): spec per slice met spec-PR, plan-werkmap, epic en slice-taken in Jira na GOV-17, testplan deel A door Trace, controle van de spec door Atlas-licht met eenvoudscheck, GOV-06 opgegaan in GOV-18. Skills en agents zijn al doorgevoerd (dev-loop commits 8e3002c, 03eb5ee, 3777b73, 4efd0e0, d1ab9df). Jira-punt bij de doorvoer: dev-loop OPEN-255; dev-loop OPEN-267 t/m OPEN-270 zijn beantwoord (dev-loop B-219).
- **CHG-088:** Loop 1 volgt dev-loop CHG-225 t/m CHG-227 (B-63; Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf). De hoofdsessie vraagt naar het Jira-project bij de opdracht, en de spec heet overal `docs/slices/<slice-id>.md`; beide volgens het advies, ook in de skills. Open vraag:
  - OPEN-58 (wie zet het epic op Done?): advies is dat Carlo dat zelf in Jira doet; de loop raakt alleen slice-taken aan.
- **Voorstel CHG-080:** achterhaald door B-59 (dev-loop: vervalt door besluit 4b). Het advies was dat weekmoment en dagstart de volgende slice niet meer zelf starten, maar vragen of melden (`voorstel-model-chg080.md`).
- **Alleen van belang als agents elkaar ooit zelf gaan starten:** OPEN-49 t/m OPEN-53 (niet nodig voor model 1.0, B-50).
