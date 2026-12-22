# Voorstel CHG-081: het backlog staat in Jira, met epics, taken en subtaken

| | |
| --- | --- |
| Status | Goedgekeurd (2026-12-11, Carlo, B-58; alle 13 antwoorden volgens het advies) en doorgevoerd in het model (CHG-081). De skills, agents en de dev-loop zijn niet gewijzigd; die volgen samen met de dev-loop (vraag 13; register `meta.openstaand_chg081`). Daarvoor: Concept, herzien na de controle door socrates-licht en de feitencontrole door atlas-licht, en na de nacontrole door socrates-licht (2026-12-11). |
| Aanleiding | Wensen van Carlo (ROL-01), samengevat door de hoofdsessie op 2026-12-11: (1) het backlog staat niet langer in de codebase (`docs/backlog/` met taak- en epicbestanden) maar in Jira; (2) in Jira komen nieuwe taken in de status To Do; (3) per taak staat welke subtaken er zijn, als subtaken in Jira, binnen epics (taken horen bij een epic, subtaken onder de taak); is de bedoeling onduidelijk, dan een vraag; (4) bij aanvang van een project vraagt de hoofdsessie Carlo naar het Jira-project, in elk geval vóór de backlog-items worden gemaakt; (5) de rest van de loop blijft zoals hij is. |
| Bron | `register.yaml` v1.0; `processen/PRC-01-nieuwe-klant.md` v1.0.9, `PRC-02-backlog-vullen.md` v1.0.19 (met CHG-073), `PRC-03-akkoordpoort.md` v1.0.10, `PRC-06-blokkade.md` v1.0.9, `PRC-07-ritme.md` v1.0.11; `communicatiemodel.md`, `ORGANISATIE.md`, `bevindingen.md`, `afbouwlijst-paperclip.md`, `overzichten/` (model 1.0); `bronnen/claude-code-feiten.md`; `agents/socrates/skills/backlog-regie/SKILL.md`, `regie/SKILL.md`; `agents/atlas/agents/atlas.md`, `agents/atlas/skills/architect-implementation-plan/SKILL.md`; `agents/devloop/` en `docs/dev-loop/loop1-wijzigingsvoorstel.md` (alleen voor de lijst "later geraakt"). Gelezen op 2026-12-11. |
| Rust op | model 1.0 (`register.yaml` versie 1.0; laatste doorgevoerde CHG-079). Voorstel CHG-080 (Concept) is nog open; overlap: zie "Overlap met CHG-080". |
| Datum | 2026-12-11 |

**Legenda.** CHG = wijziging · B = besluit van Carlo · PRC = proces · ACT = stap · G = beslispunt · GOV = akkoordmoment van Carlo · CAP = capability · GS = grill-moment · UC1 / UC2 = nieuwe klant (PRC-01) / backlog per slice (PRC-02) · ASM = aanname · OPEN = open vraag · FND = bevinding · PRP = voorstel voor agents en skills · K = kanaal (communicatiemodel) · ROL-01 Carlo · ROL-02 regie · AGT-03 Atlas · AGT-08 hoofdsessie · r. = regelnummer · doorloop = een doorloop van PRC-02 (backlog vullen per slice) · WP = werkpakket uit het implementatieplan van Atlas · Jira-typen: Epic, Task (taak), Sub-task (subtaak) · Jira-statussen: To Do, In Progress, Done.

## Lezing van de opdracht

- **UC1 en UC2.** UC1 is PRC-01 (nieuwe klant) en UC2 is PRC-02 (backlog per slice): dat staat in de kop van het register (r.5). Maar het backlog wordt **niet in PRC-01** voor het eerst gemaakt. Sinds B-35 stopt UC1 bij het voorlopige sliceplan en loopt ook slice 1 via UC2; het einde van PRC-01 start de eerste doorloop van PRC-02 (ASM-95). Maken en aanvullen gebeuren dus allebei in PRC-02 (ACT-02.11). PRC-01 wordt alleen geraakt door wens 4 (de vraag naar het Jira-project).
- **Ook geraakt, als gevolg:** PRC-07 (de dagstart telt open items, ACT-07.4 en G-07.2) en wat Atlas leest bij de toets vóór GOV-18 (akkoord backlog per slice). De stappen van PRC-03 en PRC-06 veranderen niet.
- **Wens 5** (ASM-127, nieuw, te bevestigen in vraag 1): de stappen tot en met het bouwcontract (GOV-06) en de vaste controles blijven gelijk, en ook de toets door Atlas en het akkoord van Carlo op het backlog als stappen. Alleen waar en in welke vorm de items staan verandert, met de stappen die dat nodig maakt (Jira-project vragen, in Jira zetten, controleren). De tekst van Atlas' skills verandert wel (wat hij leest en controleert, zie "Later geraakt").
- **Wat Carlo niet zegt:** wat een subtaak precies is en wie hem bepaalt; of één Jira-project per klant; wie het Jira-project aanmaakt; wanneer de items in Jira komen (vóór of na zijn akkoord); wat er gebeurt met lopende projecten zoals asp-facturen; of de uitbreidingslijst meegaat; en wat er gebeurt als Jira niet bereikbaar is. Die punten staan als vraag hieronder.

## Wat er nu staat

- **Backlog als bestanden** (B-37, B-44 antwoord 13 en 14): `docs/backlog/` met de statusmappen todo, in-progress en done. Per taak één bestand, per slice één epic-bestand (ASM-101, B-52). De map is de status; alleen Carlo of zijn bouwsessie verplaatst (ASM-100).
- **Taakbestand** (ASM-102, B-48, B-53): naam `<slice>-<nr>-<korte-titel>.md`; titel, slice, werkpakket met pad van het plan, paginabrief, paginatype, acceptatiecriteria, afhankelijkheden (taaknummers), "Opruimen vanaf" bij een opruimtaak, en "Lees eerst" met CLAUDE.md, AGENTS.md, het conventiebestand en CONSTRAINTS.md.
- **Indeling:** Atlas levert werkpakketten (B-30); elk is zo klein dat het in één sessie af kan (`architect-implementation-plan` r.159). De hoofdsessie maakt per werkpakket één of meer taken (r.150). Er zijn geen subtaken. ROL-02 "schrijft geen eisen of ontwerp" (register r.94); Atlas "maakt geen taken, issues of backlog-items" (register ROL-04, `atlas.md` r.43).
- **Volgorde in PRC-02 na GOV-06:** vaste controles (ACT-02.53) → taak- en epicbestanden in `todo/` (ACT-02.11) → backlog gereed (ACT-02.54) → toets door Atlas, die de bestanden leest (ASM-83) → GOV-18 → uitbreidingslijst en stand (ACT-02.17). De items staan dus al in `todo/` vóór het akkoord van Carlo.
- **Dagstart** (ACT-07.4, G-07.2, ASM-89): telt de taakbestanden van de lopende slice in `todo/` en `in-progress/`.
- **Blokkade (PRC-06):** de trigger is "een agent meldt de status geblokkeerd in zijn eindbericht" (`PRC-06` r.10); de lanes en ACT-06.1 en ACT-06.6 gaan over agents (r.15, r.30, r.32). Een blokkade van de hoofdsessie zelf, bijvoorbeeld een onbereikbaar Jira, valt er niet onder.
- **Feiten:** de koppeling van Claude Code met Jira staat niet in `claude-code-feiten.md`. Wel: Atlas heeft de tools Read, Grep, Glob, Write, Edit, Bash en Skill (`atlas.md` r.6), en plugin-agents negeren `mcpServers` in hun definitie (feiten §6). Afleiding: Atlas heeft geen Jira-tool (FND-107, nieuw). Hij heeft wel Bash; of hij daarmee Jira kan lezen (een CLI of de REST-API), is niet onderzocht (OPEN-55).

## Opties voor de volgorde (de kernkeuze, vraag 5)

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Concept, akkoord, dan Jira (advies) | De hoofdsessie schrijft de items als concept in één bestand per slice; Atlas toetst dat; na GOV-18 zet de hoofdsessie alles in Jira (To Do) en haalt het bestand weg. | To Do betekent altijd: goedgekeurd. De dev-loop pakt alleen To Do (Ready, `dev-loop-orchestration` r.15), dus nooit een item dat Carlo nog kan afkeuren. Atlas toetst en nacontroleert zoals nu uit een bestand. Faalt Jira, dan gaat niets verloren. | Kort een bestand in de repo. Eén extra stap na het akkoord (aanmaken en controleren). |
| B. Concept alleen in de opdracht | Zoals A, maar het concept staat alleen in de opdracht aan Atlas, niet in een bestand. | Niets van het backlog in de repo. | Langere opdrachten (meer tokens), ook bij elke toetsronde en de nacontrole. Na een gesloten sessie is het concept lastig terug te vinden. |
| C. Direct in Jira, met een voorstatus | De items komen vóór de toets in Jira in een status vóór To Do (bijvoorbeeld Backlog) en gaan na GOV-18 naar To Do. | Carlo ziet het concept in Jira. | Het Jira-project heeft een extra status nodig. Atlas heeft geen Jira-tool, dus de hoofdsessie schrijft het toch nog voor hem uit. Bij afkeuring moeten items in Jira worden aangepast of weggehaald. |
| D. Atlas krijgt leesrechten op Jira (geen advies) | Een Jira-tool in de tools-lijst van Atlas; hij leest de items zelf, in combinatie met C. | Geen tussenbestand en geen uitschrijven. | Een extra status vóór To Do blijft nodig, anders staat het concept al klaar voor de bouw. Of een Jira-tool kan bij een plugin-agent, is onbekend (OPEN-55; feiten §6); `atlas.md` verandert; Atlas krijgt toegang tot het Jira van de klant. |

## Advies

- Optie A, met **epic = slice, taak = werkpakket, subtaken = de stappen die de hoofdsessie uit het werkpakket haalt** (vraag 2, keuze 1). De grens: een subtaak komt alleen uit "Klaar als", de bestanden en de tests van het werkpakket; de hoofdsessie bedenkt geen nieuw werk, en Atlas toetst met het laatste woord op technische punten (ASM-83). Zo blijven de stappen van Atlas in het proces gelijk (wens 5), is een taak precies één bouwsessie, en is overstappen naar keuze 2 later alleen een toevoeging aan zijn plan.
- Het Jira-project vragen bij de opdracht van een nieuw project (ACT-01.2 – opdracht vastleggen en doorgeven aan de analist), met een vangnet vlak vóór het maken van de items voor projecten die al lopen: G-02.15 (Jira-project bekend?) en ACT-02.59 (Jira-project vragen en vastleggen) (vraag 3, keuze 1).
- Is Jira niet bereikbaar, dan wacht de doorloop in PRC-02, met een melding bij elke opening en na twee mislukte pogingen een keuze voor Carlo: GOV-08 (escalatiebesluit van Carlo) via ACT-04.53 (vraag-escalatie met opties voorleggen) (vraag 8, keuze 1). PRC-06 (blokkade afhandelen) blijft dan ongewijzigd.
- Pas doorvoeren in de skills als ook de dev-loop Jira kan lezen (vraag 12 en 13). Anders vindt de bouw geen taken meer.

## Hoe de loop loopt na akkoord (advies op alle vragen)

1. **PRC-01, ACT-01.2:** bij het vastleggen van de opdracht vraagt de hoofdsessie Carlo naar de sleutel van het Jira-project (K4) en zet die in de stand. Socrates start meteen; hij wacht niet op het antwoord. De hoofdsessie kijkt of het project de typen Epic, Task en Sub-task en de statussen To Do, In Progress en Done kent (ASM-126); ontbreekt iets, dan vraagt ze het Carlo.
2. **PRC-02, tot en met de vaste controles (ACT-02.53, G-02.11):** ongewijzigd.
3. **G-02.15 (nieuw, Jira-project bekend?):** staat er een bruikbaar Jira-project in de stand? Nee: ACT-02.59 (nieuw, Jira-project vragen en vastleggen), de vraag aan Carlo, direct in de vragendialoog (K4), daarna opnieuw G-02.15. Na 2 pogingen die geen bruikbaar project opleveren (een teller van pogingen, geen vragenrondes; ASM-94) krijgt Carlo de opties (GOV-08 – escalatiebesluit van Carlo, via ACT-04.53 – vraag-escalatie met opties voorleggen): project aanpassen, ander project, doorloop stoppen. Na zijn besluit gaat de teller op 0. Antwoordt hij niet, dan wacht de doorloop en noemt de dagstart de vraag (zoals G-02.1). Jira niet bereikbaar: zie punt 8.
4. **ACT-02.11:** de hoofdsessie schrijft het concept in `docs/backlog-concept-<slice>.md` (ASM-128): één epic voor de slice, per werkpakket één taak met de gegevens van ASM-102, en per taak haar subtaken (of "geen" bij een werkpakket van één stap). Afhankelijkheden tussen taken staan als "wordt geblokkeerd door".
5. **ACT-02.54:** backlog gereed, op het concept (zelfde controles, plus: elk werkpakket heeft precies één taak, elke taak noemt haar subtaken of "geen").
6. **Toets door Atlas en GOV-18** (PRC-03): ongewijzigd als stappen; Atlas leest het concept.
7. **ACT-02.60 (nieuw):** na GOV-18 maakt de hoofdsessie via de Jira-koppeling het epic, de taken onder het epic, de subtaken onder elke taak en de koppelingen; alles in To Do. De sleutel van het epic komt in de stand (sectie Doorloop); de sleutels van taken en subtaken staan in Jira onder het epic.
8. **ACT-02.61 (nieuw, backlog in Jira controleren) en G-02.16 (nieuw, backlog compleet in Jira?):** de hoofdsessie vergelijkt Jira met het goedgekeurde concept. Alles goed: het conceptbestand gaat weg, verder met ACT-02.17. Iets ontbreekt of klopt niet: terug naar ACT-02.60 voor dat item; na 2 herstelrondes zonder volledig resultaat GOV-08 (escalatiebesluit van Carlo) via ACT-04.53 (vraag-escalatie met opties voorleggen). **Jira niet bereikbaar** (bij G-02.15, ACT-02.60 of ACT-02.61): de doorloop wacht; de stand noemt "wacht op Jira" met datum en aantal pogingen; het concept blijft staan; bij elke opening meldt de dagstart het en probeert de hoofdsessie de stap opnieuw; na 2 mislukte pogingen GOV-08 via ACT-04.53 (koppeling herstellen en opnieuw, blijven wachten, of stoppen). Na het besluit gaat de teller op 0; bij "blijven wachten" komt de keus pas na 2 nieuwe mislukte pogingen terug.
9. **Daarna** (buiten de scope, B-29): Carlo of zijn bouwsessie zet items op In Progress en Done (ASM-100). De dagstart telt de taken (niet de subtaken) van de lopende slice met status To Do of In Progress (ASM-89).

## Geraakte rijen

Na akkoord: eerst het register, daarna de procesbeschrijvingen en de weergaven (`bpmn-conventies`, stap 7). Elke gewijzigde rij in het register krijgt het veld `wijziging_chg081`. Nieuwe ID's (te reserveren in `vrije_ids` bij indiening, niet hergebruiken, ook bij afwijzing): CHG-081, B-58, ASM-126, ASM-127, ASM-128, OPEN-55, FND-107, ACT-02.59, ACT-02.60, ACT-02.61, G-02.15, G-02.16, kanaal K10. Daarna vrij: ASM-129, OPEN-56, FND-108, CHG-082, B-59.

### Deel A. Backlog in Jira (vraag 1)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-58 (nieuw; register `besluiten`; `ORGANISATIE.md` §2) | — | "Het backlog van een klantproject staat in Jira, niet meer in `docs/backlog/`. Per slice een epic; per werkpakket een taak onder dat epic; per taak haar subtaken [deel B]. De keten maakt items alleen in To Do, pas na GOV-18 [deel D]; daarna verandert alleen ROL-01 of zijn bouwsessie de status. De status staat alleen in Jira. [Deel C:] De hoofdsessie vraagt ROL-01 naar het Jira-project bij de opdracht (ACT-01.2), met een vangnet vóór de backlog-items (G-02.15). [Deel E t/m H volgens de antwoorden.]" Wijzigt B-37 en B-44 antwoord 13 en 14; vult B-45, B-48, B-52 en B-53 aan. Korte naam "backlog in Jira". `ORGANISATIE.md` §2 stopt bij B-43; B-58 komt daarachter met de regel "B-44 t/m B-57: zie `register.yaml`", zodat het gat zichtbaar is (CHG-080 zet B-57 op dezelfde plek). |
| ASM-127 (nieuw; register `aannames`) | — | de lezing van wens 5 (zie "Lezing van de opdracht"); status "te bevestigen (vraag 1)"; korte naam "rest van de loop blijft" |
| B-37 (register r.48; `ORGANISATIE.md` r.87) | "Het backlog is een bestand in de klantrepo." | tekst blijft (historisch); erbij `gewijzigd_door: B-58`. `ORGANISATIE.md` r.87: "(gewijzigd door B-58)". |
| B-44 (register r.66) | antwoord 13 en 14: map `docs/backlog/` met statusmappen | tekst blijft; erbij `gewijzigd_door: B-58 (antwoord 13 en 14)` |
| B-45, B-52 (register r.65, r.58) | statusmappen; naam van het epic-bestand | teksten blijven; erbij `aangevuld_door: B-58` ("het epic is een Jira-epic; de mappen vervallen") |
| B-48 (register r.62) | "elk taakbestand in docs/backlog/ verwijst in zijn kop ook naar AGENTS.md, het conventiebestand en CONSTRAINTS.md, naast CLAUDE.md" | tekst blijft; erbij `aangevuld_door: B-58` ("de verwijzingen staan als 'Lees eerst' in de beschrijving van de taak in Jira") |
| ASM-100, ASM-101, ASM-102 (status; register r.629-631) | status "bevestigd (B-45, ...)" | status erbij: "gewijzigd door B-58 (CHG-081)"; de nieuwe teksten staan in deel A, B en E |
| B-53 (register r.57) | velden paginatype, "Opruimen vanaf", pad van het plan en "n.v.t." in het taakbestand | tekst blijft; erbij `aangevuld_door: B-58` ("de velden staan in de beschrijving van de taak in Jira; de controle bij backlog gereed gebeurt op het concept") |
| meta `scope` (register r.26) | "... tot een goedgekeurd backlog per slice in de klantrepo." | "... tot een goedgekeurd backlog per slice in Jira (B-58)." |
| systemen, repository (register r.140; `ORGANISATIE.md` r.136) | "... en het backlog in de map docs/backlog/ (B-37; plek en vorm B-44, OPEN-34)" | "... en, tot het in Jira staat, het concept van de backlog-items van de lopende slice (`docs/backlog-concept-<slice>.md`; B-58, ASM-128)" |
| systemen, Jira (nieuw; register `systemen`; `ORGANISATIE.md` §4 nieuwe rij) | — | naam "Jira"; gebruik "het backlog per klantproject: epics, taken, subtaken, koppelingen en status. De hoofdsessie maakt en leest items via een koppeling (K10); ROL-01 en zijn bouwsessie zetten de status"; situatie to-be; label "besloten (B-58); de koppeling is open (OPEN-55)"; aangemaakt_door ROL-01 (deel C); bron "B-58; wensen van ROL-01, 2026-12-11, doorgegeven door de hoofdsessie"; as_is_0_18 "epics en taken als issues in Paperclip" |
| ROL-02 (register r.94; `ORGANISATIE.md` r.102) | "zet de werkpakketten van Atlas om in backlog-items en houdt de map docs/backlog/ bij" | "zet de werkpakketten van Atlas om in backlog-items en zet die na GOV-18 in Jira (B-58)"; `ORGANISATIE.md`: "backlog-items maken en in Jira zetten". "Schrijft geen eisen of ontwerp" blijft; de grens voor subtaken staat in ASM-102 (deel B). |
| PRC-02 doel (register r.180; `PRC-02` r.10) | "en daarmee het backlog in de klantrepo vullen"; `PRC-02` r.10 "Daarmee het backlog in de klantrepo vullen." | "en daarmee het backlog in Jira vullen (B-58)"; `PRC-02` r.10 volgt |
| PRC-02 eindconditie (register r.184; `PRC-02` r.19; `proces-catalogus.md` r.16) | "GOV-18 goedgekeurd: backlog van de slice staat in de klantrepo" | "GOV-18 goedgekeurd: backlog van de slice staat in Jira en is gecontroleerd (G-02.16)"; `PRC-02` r.19 en de catalogus volgen |
| PRC-02 input (register r.188; `PRC-02` r.37) | "het huidige backlog in docs/backlog/" | "het huidige backlog in Jira; de sleutel van het Jira-project in de stand" |
| PRC-02 output (register r.189) | "backlog-items als bestanden in docs/backlog/todo/ (B-44)" | "backlog-items in Jira: per slice een epic, per werkpakket een taak met subtaken, status To Do (B-58)". `PRC-02` r.40 noemt geen plek ("... het implementatieplan en de backlog-items") en blijft. |
| PRC-02 risicos en open (register r.194, r.195; `PRC-02` §Aannames; `proces-catalogus.md` r.62) | FND-005 t/m FND-098; open OPEN-13, OPEN-34 | erbij FND-107 en OPEN-55 |
| PRC-03 risicos (register r.197; `PRC-03` r.198; `proces-catalogus.md` r.63) | FND-092, 093, 096, 098 | erbij FND-107 |
| PRC-07 open (register r.201; `proces-catalogus.md` r.67) | OPEN-31, 32, 38, 40, 41 | erbij OPEN-55 (de dagstart telt in Jira) |
| `PRC-02` r.29, systemen | "de klantrepo met het backlog in `docs/backlog/`: één bestand per taak of epic, in de statusmappen ... (B-37, B-44, ASM-100 t/m ASM-102)" | "de klantrepo met het concept van de lopende slice (tot het in Jira staat); Jira met het backlog (B-58, ASM-100 t/m ASM-102); de uitbreidingslijst (ASM-96)" |
| ASM-100 (register r.629; korte naam r.892) | "Alleen ROL-01 (of zijn bouwsessie) verplaatst een backlog-item naar docs/backlog/in-progress/ ...; de keten zet items alleen in todo en verplaatst niets daarna" | "Alleen ROL-01 (of zijn bouwsessie) zet een backlog-item in Jira op In Progress, als de bouw begint, en op Done; de keten maakt items alleen in To Do en verandert daarna niets (B-58)"; korte naam "Carlo zet items op In Progress" |
| ASM-89 (register r.615) | "Een backlog-item telt als open zolang zijn bestand niet in docs/backlog/done/ staat. Klaar zetten is het bestand naar done verplaatsen ... De dagstart telt de taakbestanden van de lopende slice in todo en in-progress ..." | "Een backlog-item telt als open zolang zijn status in Jira niet Done is. Klaar zetten is de status op Done zetten; dat doet ROL-01 (of zijn bouwsessie) na de merge. De dagstart telt de taken van de lopende slice met status To Do of In Progress [deel G] ..." De rest van de zin volgt CHG-080 of de huidige tekst. |
| ASM-117 (register r.648) | "Elk taakbestand verwijst er ook naar (B-48)." | "Elke taak in Jira verwijst er ook naar (B-48, B-58)." |
| ASM-118, regel 1 (register r.654) | "(1) alleen ROL-01 of zijn bouwsessie verplaatst een taak naar in-progress en done" | "(1) alleen ROL-01 of zijn bouwsessie zet een taak in Jira op In Progress en Done (B-58)" |
| OPEN-34 (register r.666) | status "beantwoord (B-44, vraag 13 en 14): map docs/backlog/ ..." | erbij: "vervangen door B-58: het backlog staat in Jira" |
| `ORGANISATIE.md` r.30 en r.41 | "tot een goedgekeurd backlog per slice in de klantrepo"; "de backlog-items in de klantrepo" | "... in Jira"; "de backlog-items in Jira" |
| `ORGANISATIE.md` r.165 en r.166 (§5) | "backlog-items als bestanden in `docs/backlog/` (B-37, B-44)" (naar klantrepo); "backlog-item op klaar (ASM-89)" | rij 165: naar "Jira", "backlog-items, na GOV-18 (B-58)"; rij 166 "backlog-item op klaar" verhuist naar een rij ROL-01 → Jira |
| `ORGANISATIE.md` r.203 | "(nu de map `docs/backlog/`, B-44)" | "(was de map `docs/backlog/`, B-44; sinds B-58 Jira)" |
| `communicatiemodel.md` K5 (r.23) | "Documenten, de stand, het backlog, de uitbreidingslijst, ..." | "Documenten, de stand, het concept van de backlog-items, de uitbreidingslijst, ..." |
| `communicatiemodel.md` K10 (nieuw, §1) | — | "Jira. De hoofdsessie maakt en leest items via een koppeling; ROL-01 en zijn bouwsessie werken er rechtstreeks in (de bouw valt buiten de scope). Socrates, Atlas en de lichte varianten hebben geen Jira-tool (FND-107); de keten gebruikt Jira alleen via de hoofdsessie". Label: open (OPEN-55) voor de koppeling van de hoofdsessie. |
| `communicatiemodel.md` §2 rij 14 (r.48) | "hoofdsessie → klantrepo · backlog-items · ACT-02.11 · K5: `docs/backlog/todo/` ... · de map is de status; alleen Carlo verplaatst (ASM-100)" | "hoofdsessie → klantrepo → Jira · backlog-items: concept, na GOV-18 in Jira · ACT-02.11, 02.60, 02.61 · K5 (concept), K10 (Jira) · epics en taken als issues met toewijzing · toewijzing; de status staat in Jira, alleen Carlo verandert hem (ASM-100)" |
| `communicatiemodel.md` §2 rij 21 en 22 (r.55, r.56) | rij 21 "klantrepo → Carlo · backlog klaar voor de bouw · K5"; rij 22 "Carlo → klantrepo · ... K5: bestand naar `in-progress/` of `done/`" | rij 21 "Jira → Carlo · backlog klaar voor de bouw · K10 (Carlo leest in Jira)"; rij 22 "Carlo → Jira · taak in uitvoering of klaar · K10 (Carlo of zijn bouwsessie zet de status: In Progress of Done; ASM-89, ASM-100, ASM-101)" |
| `communicatiemodel.md` §5 (r.90, r.91) | "Een taak heeft geen eigenaar-veld en geen workflow; de map is de status (B-44)."; "het backlog en de stand staan in bestanden" | "De status staat in Jira (B-58); toewijzing gebruikt de keten niet."; "het backlog staat in Jira, de stand in een bestand" |
| `communicatiemodel.md` §6 | — | nieuwe regel: "Of en hoe de hoofdsessie Jira kan bedienen via een koppeling, en of een plugin-agent een Jira-tool kan krijgen (OPEN-55)." |
| OPEN-55 (nieuw; register `open_vragen`) | — | "Kan de hoofdsessie van een klantproject via een koppeling (MCP-server, bijvoorbeeld de Atlassian-koppeling) in Jira epics, taken en subtaken aanmaken, koppelingen leggen en status lezen, en hoe stelt ROL-01 die in zonder sleutels in de repo? En kan een MCP-tool worden toegevoegd aan de tools-lijst van een plugin-agent zoals Atlas (feiten §6 noemt alleen dat `mcpServers` in de definitie wordt genegeerd), of kan Atlas Jira lezen via Bash (een CLI of de REST-API), en waar staat dan de sleutel? Niet in de feiten en niet onderzocht." wie: onderzoek (hoofdsessie). Waarneming van Socrates op 2026-12-11, geen bron: in de sessie van de skills-repo is een Atlassian-koppeling geladen; niet geprobeerd, en niet bekend voor een sessie van een klantproject. Korte naam "Jira-koppeling in de hoofdsessie?" |
| FND-107 (nieuw; `bevindingen.md`, register) | — | "Atlas heeft geen Jira-tool: zijn tools zijn Read, Grep, Glob, Write, Edit, Bash en Skill (`atlas.md` r.6), en plugin-agents negeren `mcpServers` in hun definitie (feiten §6). Label: afleiding. Of hij Jira via Bash kan lezen (een CLI of de REST-API), is niet onderzocht; dat zou ook een sleutel voor Jira bij Atlas vragen. Gevolg: de toets vóór GOV-18 en de nacontrole kijken niet in Jira. Of een Jira-tool of een route via Bash mogelijk is: OPEN-55." Maatregel: deel D. Korte naam "Atlas leest Jira niet". Processen: PRC-02, PRC-03. |
| `afbouwlijst-paperclip.md` A3 (r.19) | "open epics en taken naar `docs/backlog/`" | "open epics en taken naar Jira (B-58)" |
| `skills_niet_in_1_0`, dependency-management (register r.499; `capabilities-en-skills.md` r.121) | "afhankelijkheden staan in het taakbestand (ASM-102)" | "afhankelijkheden staan als koppeling in Jira (ASM-102, B-58)" (bij nee op vraag 7: "in de beschrijving van de taak in Jira") |

### Deel B. Epic, taak en subtaak (vraag 2, keuze 1)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-101 (register r.630; korte naam r.893) | "Elke slice krijgt één epic-bestand (doel van de slice en de lijst van zijn taken) ... Het epic-bestand heet <slice>-epic-<korte-titel>.md ... Het epic gaat naar done als al zijn taken in done staan; dat verplaatsen doet ROL-01 (of zijn bouwsessie). De dagstart telt alleen taakbestanden" | "Elke slice krijgt één epic in Jira, met als titel `<slice> <korte titel>` (bijvoorbeeld S01 Inloggen) en het doel van de slice in de beschrijving; de taken van de slice hangen eronder. Het epic gaat op Done als al zijn taken Done zijn; dat doet ROL-01 (of zijn bouwsessie). De dagstart telt alleen taken, geen epic en geen subtaken (B-58)"; korte naam "epic per slice" |
| ASM-102, indeling (register r.631) | "Een taakbestand heet <slice>-<nr>-<korte-titel>.md ... begint met: titel, slice, werkpakket ..." | eerste zin wordt: "Per werkpakket één taak in Jira, onder het epic van de slice. Per taak haar subtaken: de stappen die de hoofdsessie uit het werkpakket haalt, elk met een titel en één zin. Grens: een subtaak komt alleen uit 'Klaar als', de bestanden en de tests van het werkpakket; de hoofdsessie voegt geen werk, ontwerp of eis toe (ROL-02 schrijft geen ontwerp) en Atlas toetst de subtaken (ASM-83). Bij een werkpakket van één stap staat in de taak 'Subtaken: geen'." De rest: deel E. |
| ACT-02.11 (register r.248; `PRC-02` r.67) | output "per taak een bestand in docs/backlog/todo/ (ASM-102), met titel, slice, ... ; per slice een epic-bestand (ASM-101) (B-37, B-44)" | output "het concept van de backlog-items van de slice in `docs/backlog-concept-<slice>.md` (ASM-128) [deel D]: één epic (ASM-101), per werkpakket één taak met de gegevens van ASM-102, en per taak haar subtaken of 'geen' (B-58)". Naam blijft. |
| ACT-02.54 (register r.249; `PRC-02` r.68) | input "taak- en epicbestanden van de slice in docs/backlog/todo/"; output "elk taakbestand heeft de velden van ASM-102; ... het epic noemt alle taken; de slice is gedekt; ..." | input "het concept van de slice"; output "elke taak heeft de velden van ASM-102; elk werkpakket heeft precies één taak; elke taak noemt haar subtaken of 'geen'; elke paginataak ...; elke opruimtaak ...; het epic noemt alle taken; bij slice 1 ..." (de rest blijft) |
| CAP-13 (register r.418; `capabilities-en-skills.md` r.38) | "taakbestanden en een epic-bestand per slice in docs/backlog/todo/ (ASM-101, ASM-102); de uitbreidingslijst" | "het concept van epic, taken en subtaken per slice, en na GOV-18 dezelfde items in Jira (ASM-101, ASM-102, B-58); de uitbreidingslijst" |

Bij keuze 2: ASM-102 zegt "de subtaken die Atlas per werkpakket in het plan noemt"; erbij ACT-02.9 output "per werkpakket zijn subtaken" (register r.246, `PRC-02` r.64) en de skillrij `architect-implementation-plan`. Dan moeten ook de grensregels veranderen dat Atlas geen taken maakt: register ROL-04 ("Maakt geen taken, issues of backlog-items (r.43)"), `atlas.md` r.43, `architect-implementation-plan` r.93, r.170, r.193 en r.199. Bij keuze 3: ASM-101 wordt "per werkpakket een epic"; de telling van de dagstart moet dan per slice over meer epics; vervolgvoorstel nodig.

### Deel C. Het Jira-project vragen (vraag 3, keuze 1, en vraag 4)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ACT-01.2 (register r.210; `PRC-01` r.55) | input "opdracht"; output "stand van de keten aangemaakt in de klantrepo (ASM-80); Socrates gestart met een zelfstandige opdracht" | input "opdracht; antwoord van ROL-01 over het Jira-project"; output "... ; ROL-01 gevraagd naar de sleutel van het Jira-project (K4), met het antwoord in de stand en het project nagelopen (ASM-126); Socrates wacht er niet op (B-58)". Naam blijft. |
| RACI ACT-01.2 (register r.514; `verantwoordelijkheden.md`) | C "—"; cap [CAP-01, CAP-37]; skills "regie (bestaat, ...)" | C "ROL-01 (Jira-project, B-58)"; cap erbij CAP-36; skills erbij "backlog-regie (uitbreiden)" |
| `activiteit-skillmatrix.md` r.17 | ACT-01.2: CAP-01, 37; `regie` b | CAP-01, 36, 37; `regie` b, `backlog-regie` b (uitbreiden) |
| `PRC-01` §Systemen (r.29) | "Claude Code, de klantrepo, en Claude Design (export)." | erbij: "Jira (alleen de projectsleutel, B-58)" |
| G-02.11 (register r.317; `PRC-02` r.89) | uitkomst "ja → ACT-02.11" | "ja → G-02.15" |
| G-02.15 (nieuw; register `beslissingen`; `PRC-02` §Beslissingen) | — | vraag "Staat er een bruikbaar Jira-project van dit klantproject in de stand (sleutel bekend, typen en statussen volgens ASM-126)?"; uitkomsten "ja → ACT-02.11 · nee → ACT-02.59 · Jira niet bereikbaar → de doorloop wacht [deel F]"; afwijkend "de grens telt pogingen, geen vragenrondes: een poging is een antwoord van ROL-01 op ACT-02.59 dat geen bruikbaar project oplevert (geen sleutel, of een project zonder de typen en statussen van ASM-126). Met ROL-01 telt niemand vragenrondes (ASM-94); deze teller staat daar los van. Na 2 zulke pogingen: opties aan ROL-01 (GOV-08 – escalatiebesluit van Carlo, via ACT-04.53 – vraag-escalatie met opties voorleggen): project aanpassen, ander project of doorloop stoppen. Bij elk besluit gaat de teller op 0, zoals na elk escalatiebesluit (ACT-03.11, ACT-04.54). Antwoordt ROL-01 niet, dan wacht de doorloop en noemt de dagstart de vraag (zoals G-02.1)"; beslisser ROL-02; bron B-58; korte naam "Jira-project bekend?" |
| ACT-02.59 (nieuw; register `activiteiten`; `PRC-02` §Activiteiten) | — | naam "Jira-project vragen en vastleggen"; uitvoerder AGT-08, rol ROL-02; input "stand zonder (bruikbaar) Jira-project"; output "vraag aan ROL-01, direct in de vragendialoog (K4), zoals de keuze van de volgende slice (ACT-02.2, GOV-07): geen PRC-04, geen contextverslag; sleutel in de stand, project nagelopen (ASM-126); een antwoord zonder bruikbaar project telt als poging (G-02.15)"; vervolg G-02.15; nieuw_in "CHG-081"; was_0_18 "Paperclip-project aanmaken (Dr. Evil)" |
| ASM-126 (nieuw; register `aannames`) | — | "ROL-01 maakt per klantproject een eigen Jira-project aan en geeft de hoofdsessie de sleutel. Het project kent de typen Epic, Task en Sub-task en de statussen To Do, In Progress en Done. De hoofdsessie kijkt dat na als ze de sleutel vastlegt; ontbreekt iets, dan vraagt ze ROL-01 opnieuw, direct via K4. Na 2 pogingen die geen bruikbaar project opleveren, krijgt ROL-01 opties (G-02.15); dat is een teller van pogingen, geen telling van vragenrondes (ASM-94). De sleutel staat in de stand (ASM-104); sleutels voor de koppeling staan nooit in de repo"; status "te bevestigen (vraag 4)"; korte naam "eigen Jira-project per klant" |
| ASM-104 (register r.634) | "... verder de rondes, afkeuringen, blokkades, de lopende doorloop en de datum van het laatste weekmoment" | erbij: "de sleutel van het Jira-project, en bij de doorloop de sleutel van het epic van de slice en, als Jira niet bereikbaar is, 'wacht op Jira' met datum en aantal pogingen (B-58)" |
| `communicatiemodel.md` §3 | zes secties | nieuwe rij "Project · sleutel van het Jira-project (ASM-126) · de hoofdsessie bij ACT-02.11, 02.60, 02.61 en 07.4"; rij Doorloop erbij "sleutel van het epic; 'wacht op Jira' met datum en pogingen" |
| `communicatiemodel.md` §2 rij 27 (nieuw; nummer 27, omdat CHG-080 rij 25 en 26 gebruikt) | — | "hoofdsessie → Carlo · vraag naar het Jira-project · ACT-01.2, ACT-02.59 · K4 · Paperclip-project aanmaken (0.18 M-14) · —". Label: besloten (B-58). |
| ROL-01 (register r.85; `ORGANISATIE.md` r.101) | "... Zet een backlog-item op klaar als het gebouwd en gemerged is (ASM-89). ..." | erbij: "Maakt per klantproject het Jira-project aan en geeft de sleutel (ASM-126)." "op klaar" blijft (nu in Jira). |

Bij vraag 3 keuze 2: ACT-01.2, de RACI-rij, `activiteit-skillmatrix.md` r.17 en `PRC-01` r.29 vervallen uit dit deel. Bij keuze 3: G-02.15 en ACT-02.59 vervallen; een lopend project zonder sleutel loopt vast bij ACT-02.60. Bij nee op vraag 4: ASM-126 en ROL-01 volgen de gekozen variant (één project met een label per klant, of de hoofdsessie maakt het project aan).

### Deel D. Concept, akkoord, dan Jira (vraag 5, keuze 1)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-128 (nieuw; register `aannames`) | — | "Het concept van de backlog-items van een slice staat tot het aanmaken in Jira in `docs/backlog-concept-<slice>.md` (tenzij de projectregels een andere plek noemen). Na de geslaagde controle in Jira (G-02.16) haalt de hoofdsessie het weg; de git-geschiedenis bewaart het als het was vastgelegd"; status "te bevestigen (vraag 5)"; korte naam "conceptbestand per slice" |
| ACT-02.60 (nieuw) | — | naam "Backlog-items in Jira zetten"; uitvoerder AGT-08, rol ROL-02; input "goedgekeurd concept (GOV-18), sleutel van het Jira-project"; output "in Jira (K10): het epic van de slice (bestaat het al, dan dat), de taken eronder, de subtaken onder elke taak, de koppelingen [deel E]; alles in To Do; de sleutel van het epic in de stand, sectie Doorloop (ASM-104)"; vervolg ACT-02.61; nieuw_in "CHG-081"; was_0_18 "taken op het backlog zetten (Dr. Evil, Paperclip)" |
| ACT-02.61 (nieuw) | — | naam "Backlog in Jira controleren"; uitvoerder AGT-08, rol ROL-02; input "goedgekeurd concept, de items in Jira"; output "elk item van het concept staat in Jira, bij het juiste epic of de juiste taak, met zijn velden en koppelingen, in To Do [deel F]"; vervolg G-02.16 |
| G-02.16 (nieuw) | — | vraag "Staat het goedgekeurde backlog volledig en juist in Jira?"; uitkomsten "ja → conceptbestand weg, daarna ACT-02.17 · nee → ACT-02.60 voor de ontbrekende of foute items · Jira niet bereikbaar → de doorloop wacht [deel F]; het concept blijft staan"; afwijkend "na 2 herstelrondes achter elkaar zonder volledig resultaat → GOV-08 (via ACT-04.53), zoals G-02.11"; beslisser ROL-02; bron B-58; korte naam "backlog compleet in Jira?" |
| GOV-18, uitwerking (register r.399; `verantwoordelijkheden.md` r.169) | informatie "de taakbestanden en het epic in docs/backlog/todo/, met de uitkomst van de toets door AGT-03"; bij_goedkeuring "de hoofdsessie legt het akkoord vast in de stand en sluit de doorloop af (ACT-02.17)" | informatie "het concept van epic, taken en subtaken van de slice (`docs/backlog-concept-<slice>.md`), met de uitkomst van de toets door AGT-03"; bij_goedkeuring "de hoofdsessie zet de items in Jira (ACT-02.60), controleert ze (ACT-02.61, G-02.16), legt het akkoord vast in de stand en sluit de doorloop af (ACT-02.17)" |
| GOV-18 in `PRC-02` (r.91) | "akkoord → ACT-02.17" | "akkoord → ACT-02.60" |
| `communicatiemodel.md` §2 rij 15 (r.49) en §4 (r.82) | "K1 (Atlas leest K5)"; "Atlas leest de taak- en epicbestanden in K5" | "K1 (Atlas leest het concept in K5; hij heeft geen Jira-tool, FND-107)"; "Atlas leest het concept in K5" |
| RACI (nieuw) ACT-02.59, 02.60, 02.61 (register `raci`; `verantwoordelijkheden.md` §1) | — | ACT-02.59: R AGT-08, A ROL-02, besl ROL-01 (sleutel), ctl —, C —, I —, cap [CAP-13, CAP-36], skills backlog-regie (uitbreiden). ACT-02.60: R AGT-08, A ROL-02, besl —, ctl "— (mechanisch, na GOV-18; ACT-02.61)", I ROL-01, cap [CAP-13], skills backlog-regie (uitbreiden). ACT-02.61: R AGT-08, A ROL-02, besl ROL-02 (G-02.16), ctl "— (ASM-110)", I —, cap [CAP-14], skills backlog-regie (uitbreiden). |
| `activiteit-skillmatrix.md` (nieuwe rijen) | — | ACT-02.59 (CAP-13, 36), ACT-02.60 (CAP-13), ACT-02.61 (CAP-14), elk `backlog-regie` b (uitbreiden) |
| CAP-14 (register r.419) | "vaste controles na GOV-06 en 'backlog gereed'" | erbij: "en de controle van het backlog in Jira na GOV-18 (ACT-02.61)" |
| ASM-110 (register r.640) | "de vaste controles na GOV-06 (mechanisch), de uitbreidingslijst ..., de stand en het ritme" | erbij: "en de controle van het backlog in Jira (mechanisch, ACT-02.61)" (bij ja op vraag 9) |

Bij keuze 2: geen conceptbestand en geen ASM-128; ACT-02.11 levert het concept in de opdracht aan Atlas (K1); als Jira niet bereikbaar is, staat het concept alleen in de stand of het transcript. Bij keuze 3: ACT-02.11 maakt de items direct in Jira in een voorstatus, ACT-02.60 zet ze op To Do; de hoofdsessie schrijft ze voor Atlas uit (K1 of K5). Keuze 4 (D in de tabel "Opties") wordt alleen genoemd; bij die keuze volgt een vervolgvoorstel.

### Deel E. Inhoud en afhankelijkheden (vraag 6 en 7)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-102, inhoud (register r.631; korte naam r.894) | "... begint met: titel, slice, werkpakket (ID, naam en pad van het implementatieplan), paginabrief, paginatype, acceptatiecriteria, afhankelijkheden, en bij een opruimtaak 'Opruimen vanaf' ... De status staat alleen in de map ... De kop verwijst ook naar CLAUDE.md, AGENTS.md, het conventiebestand en CONSTRAINTS.md (B-48)" | "De titel van een taak begint met slice en nummer (`S01-003 Inlogpagina`). De beschrijving noemt: werkpakket (ID, naam en pad van het implementatieplan), paginabrief, paginatype ('n.v.t.' bij een taak zonder pagina), acceptatiecriteria, bij een opruimtaak 'Opruimen vanaf', en 'Lees eerst: CLAUDE.md, AGENTS.md, <conventiebestand>, CONSTRAINTS.md' (B-48). Afhankelijkheden tussen taken zijn Jira-koppelingen 'wordt geblokkeerd door' [vraag 7]. De status staat alleen in Jira. Het plan van Atlas is de bron voor de inhoud; nummer en titel geeft de hoofdsessie (B-58)"; korte naam "naam en inhoud van een Jira-taak" |
| `PRC-02` aannames (r.373 t/m 375) | "ASM-100: Carlo zet items in in-progress"; "ASM-101: epic-bestand per slice"; "ASM-102: naam en inhoud van een taakbestand" | volgen de nieuwe korte namen; erbij "B-58 (CHG-081)" |

Bij nee op vraag 7: de zin over koppelingen wordt "Afhankelijkheden staan als taaknummers in de beschrijving".

### Deel F. Jira niet bereikbaar en controle (vraag 8, keuze 1, en vraag 9)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| `PRC-02` §Uitzonderingen (nieuw punt) | — | "**Jira niet bereikbaar** (G-02.15, ACT-02.60, ACT-02.61): de doorloop wacht, zoals bij een open vraag (G-02.1). De hoofdsessie zet 'wacht op Jira' met datum en aantal pogingen in de stand (ASM-104); het goedgekeurde concept blijft staan. Bij elke opening of hervatting noemt de dagstart het en probeert de hoofdsessie de wachtende stap opnieuw. Na 2 mislukte pogingen legt ze ROL-01 de opties voor (GOV-08 via ACT-04.53): koppeling herstellen en opnieuw, blijven wachten, of stoppen. Na elk besluit gaat de teller van mislukte pogingen op 0 (zoals ACT-03.11 en ACT-04.54); bij "blijven wachten" komt de keus dus pas na 2 nieuwe mislukte pogingen terug. Er is geen terugval op `docs/backlog/` (B-58). PRC-06 wordt niet aangeroepen: dat gaat over een agent die geblokkeerd meldt (`PRC-06` r.10)." |
| `PRC-02` §Uitzonderingen (nieuw punt) | — | "**Herstel in Jira** (G-02.16): na 2 herstelrondes achter elkaar zonder volledig resultaat GOV-08 via ACT-04.53." |
| ACT-07.4, output (register r.298; `PRC-07` r.49) | "melding van wat op ROL-01 wacht: open vragen, akkoorden, escalaties, blokkades" | erbij: "en een doorloop die op Jira wacht (ASM-104)" |

Bij vraag 8 keuze 2 (PRC-06 uitbreiden): in plaats van de eerste rij hierboven worden geraakt: `PRC-06` r.10 trigger ("of de hoofdsessie loopt vast op een extern systeem, zoals Jira"), r.15 lanes (AGT-08 ook als geblokkeerde), r.23 "Aangeroepen door" (ook PRC-02), ACT-06.1 (register en `PRC-06` r.30: uitvoerder ook AGT-08, die de blokkade in de stand zet zonder eindbericht), ACT-06.4 (r.31: oplossen of eigenaar toewijzen, ook als de hoofdsessie zelf de geblokkeerde is), ACT-06.6 (r.32: "geblokkeerde stap hervatten", ook van de hoofdsessie zelf), ACT-06.7 (r.34: "agent hervat met het besluit" wordt "stap hervat met het besluit"), PRC-06 in register r.200 (start, doel), ROL-02 en de RACI van ACT-06.1, 06.4, 06.6 en 06.7; G-02.15 en G-02.16 krijgen "Jira niet bereikbaar → PRC-06". Bij keuze 3 (terugval op bestanden): een extra uitzondering met tijdelijk `docs/backlog/todo/` en een extra stap om later over te zetten. Bij nee op vraag 9: ACT-02.61 en G-02.16 vervallen; ACT-02.60 → ACT-02.17.

### Deel G. Dagstart telt in Jira (vraag 10)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ACT-07.4, input en telling (register r.298; `PRC-07` r.49) | input "taakbestanden in docs/backlog/todo/ en docs/backlog/in-progress/, stand"; output "aantal taakbestanden van de lopende slice die niet in done staan (ASM-89, ASM-101); ..." | input "taken van de lopende slice in Jira (K10), stand"; output "aantal taken van de lopende slice met status To Do of In Progress, zonder epic en subtaken (ASM-89, ASM-101); is Jira niet bereikbaar, dan meldt de dagstart dat de telling niet lukte en volgt er niets op de drempel; ..." (de rest volgt CHG-080 of de huidige tekst) |
| G-07.2, vraag (register r.334; `PRC-07` r.57) | "Heeft de lopende slice 10 of minder taakbestanden in docs/backlog/todo/ en docs/backlog/in-progress/?" | "Heeft de lopende slice 10 of minder taken in Jira met status To Do of In Progress?" (de uitkomsten volgen CHG-080 of de huidige tekst) |
| `PRC-02` r.15 (trigger dagstart) | "de dagstart bij het openen van de sessie, bij 10 of minder taakbestanden die niet in done staan (B-41, B-42, ASM-89)" | "... bij 10 of minder open taken in Jira (B-41, B-42, ASM-89)". Vervalt als CHG-080 deel B eerst wordt doorgevoerd (dat schrapt r.15). |
| `PRC-07` r.8, r.29, r.32, r.119, r.133, r.135 | "de taakbestanden tellen die niet in `docs/backlog/done/` staan"; "het backlog in `docs/backlog/` (statusmappen ...)"; input "het backlog in `docs/backlog/`"; diagram "leest de taakbestanden in docs/backlog/todo/ en in-progress/"; "ASM-89 ... (taakbestand niet in done, B-44)"; "ASM-101: epic-bestand per slice; de dagstart telt alleen taakbestanden" | "de taken van de lopende slice in Jira tellen die niet Done zijn"; "Jira met het backlog (B-58)"; "het backlog in Jira"; "leest de open taken van de lopende slice in Jira (K10)"; "(status niet Done, B-58)"; "ASM-101: epic per slice; de dagstart telt alleen taken" |
| `communicatiemodel.md` §2 rij 17 (r.51) | stappen "ACT-07.2 t/m 07.4", kanaal "K8" | kanaal "K8; voor de telling K10" |

Bij nee op vraag 10: tellen ook de subtaken; de drempel van B-42 vraagt dan een nieuwe keuze (vervolgvraag).

### Deel H. Uitbreidingslijst, lopende projecten en doorvoeren (vraag 11, 12, 13)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-96 (register r.623) | "Plek: docs/uitbreidingslijst.md (B-52)" | ongewijzigd bij ja op vraag 11; erbij `bevestigd_in: B-58` ("de uitbreidingslijst is geen backlog en blijft een bestand") |
| B-58, overgang (vraag 12 en 13) | — | in B-58: "Lopende projecten zetten hun open items (todo en in-progress) één keer over naar Jira, met hun status, pas als de dev-loop Jira kan lezen; daarna gaat `docs/backlog/` weg. Afgeronde items gaan niet mee; de git-geschiedenis bewaart ze. De skills gaan pas over op Jira samen met de dev-loop." |
| `ORGANISATIE.md` §10 | — | nieuwe regel: "**CHG-081:** het backlog in Jira (B-58); doorvoeren in de skills samen met de aanpassing van de dev-loop." |
| skillrij `backlog-regie` (register r.488; `capabilities-en-skills.md` r.92) | status "bestaat"; input "... docs/backlog/, de stand"; output "taak- en epicbestanden in docs/backlog/todo/ (ASM-101, ASM-102) ..."; validatie "elk werkpakket is gedekt door taakbestanden met de velden van ASM-102; ...; niets verplaatst naar in-progress of done (ASM-100); ..."; ondersteunt "ACT-01.29, 02.1, 02.11, 02.17, 02.53, 02.54, 07.1 t/m 07.4" | status "uitbreiden" met reden "het backlog staat in Jira (B-58); de skill kent alleen bestanden"; input "... het Jira-project (sleutel in de stand), de stand"; output "het concept van epic, taken en subtaken; na GOV-18 dezelfde items in Jira in To Do, met de controle (ACT-02.60, 02.61); ..."; validatie "elk werkpakket heeft precies één taak; elke subtaak komt uit het werkpakket (ASM-102); elke taak noemt haar subtaken of 'geen'; ...; de keten verandert in Jira geen status na To Do (ASM-100); ..."; ondersteunt erbij "ACT-01.2 (Jira-project vragen), 02.59, 02.60, 02.61" |
| `overzichten/agent-skillmatrix.md` r.119 en r.121 (AGT-08) | r.119 `backlog-regie` "ja (ACT-01.29, 02.1, 02.11, 02.17, 02.53, 02.54, PRC-07)", niet te valideren; r.121 "Ontbrekend: geen (`backlog-regie` bestaat sinds fase 1, PRP-077) ..." | r.119 erbij "ACT-01.2, 02.59, 02.60, 02.61"; nog te valideren "Jira-koppeling (OPEN-55)"; r.121 "Ontbrekend: de Jira-stappen in `backlog-regie` (status uitbreiden, B-58); ..." |
| korte namen (register `korte_namen`; `namen-stappen-en-beslispunten.md`) | — | B-58 "backlog in Jira"; ASM-126 "eigen Jira-project per klant"; ASM-127 "rest van de loop blijft"; ASM-128 "conceptbestand per slice"; OPEN-55 "Jira-koppeling in de hoofdsessie?"; FND-107 "Atlas leest Jira niet"; ACT-02.59 "Jira-project vragen en vastleggen"; ACT-02.60 "Backlog-items in Jira zetten"; ACT-02.61 "Backlog in Jira controleren"; G-02.15 "Jira-project bekend?"; G-02.16 "backlog compleet in Jira?"; gewijzigd: ASM-100, ASM-101, ASM-102 (zie deel A, B, E); CHG-081 "voorstel: backlog in Jira" |
| `proces-catalogus.md` r.29, r.36 | PRC-02: 20 stappen, 12 beslispunten; totaal 85 en 35 | PRC-02: 23 stappen, 14 beslispunten; totaal 88 en 37 (met CHG-080: 38) |

## Bij indiening (administratief, door de aanroeper; buiten dit bestand)

Zoals bij CHG-080: één regel CHG-081 "voorstel" in `wijzigingen.md`; in `register.yaml` meta `status_model` een zin over voorstel CHG-081 (Concept) en in `vrije_ids` de reservering van de nieuwe ID's hierboven. `laatste_conceptversie` blijft 1.0.28 tot het doorvoeren; dan volgt de versieregel. Deze regels heb ik niet geschreven: de opdracht verbood wijzigingen aan het register.

## Tussendiagrammen (weergave, na akkoord; advies op alle vragen)

PRC-01, alleen het begin (de rest blijft):

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    A1["ACT-01.1 Opdracht geven"]
    A52["ACT-01.52 Design systeem maken en aanleveren"]
    J(["Sleutel van het Jira-project (K4)"])
  end
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    A2["ACT-01.2 Opdracht vastleggen en doorgeven aan de analist; Jira-project vragen, in de stand zetten en nalopen (ASM-126)"]
  end
  subgraph soc["AGT-02 Socrates (ROL-03)"]
    A3["ACT-01.3 Plan, bedrijf en domein onderzoeken (GS1)"]
  end
  S(["Opdracht nieuwe klant"]) --> A1 --> G7{"G-01.7 opdracht en design systeem tegelijk starten"}
  G7 --> A2
  G7 --> A52
  A2 -- vraag --> J
  J -. antwoord, wanneer Carlo het geeft .-> A2
  A2 -- zonder te wachten op de sleutel --> A3
```

PRC-02, vanaf de vaste controles (wat ervoor staat blijft):

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    JQ(["Sleutel van het Jira-project (K4)"])
    GOV18{{"GOV-18 Akkoord backlog per slice (PRC-03)"}}
    GOV08{{"GOV-08 Escalatiebesluit (via ACT-04.53)"}}
  end
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    G11{"G-02.11 slagen de vaste controles?"}
    G15{"G-02.15 Jira-project bekend?"}
    A59["ACT-02.59 Jira-project vragen en vastleggen"]
    A11["ACT-02.11 Backlog-items maken uit de werkpakketten (concept: epic, taken, subtaken)"]
    A54["ACT-02.54 Backlog gereed controleren (concept)"]
    A60["ACT-02.60 Backlog-items in Jira zetten (To Do)"]
    A61["ACT-02.61 Backlog in Jira controleren"]
    G16{"G-02.16 backlog compleet in Jira?"}
    W(["Doorloop wacht op Jira; melding bij elke opening, daarna opnieuw"])
    A17["ACT-02.17 Uitbreidingslijst en stand bijwerken"]
  end
  subgraph atl["AGT-03 Atlas (ROL-04)"]
    T["Toets van het concept (ACT-03.6 in PRC-03)"]
  end
  G11 -- ja --> G15
  G15 -- ja --> A11
  G15 -- nee --> A59 --> JQ --> G15
  G15 -. tweede keer nee .-> GOV08
  G15 -. Jira niet bereikbaar .-> W
  A11 --> A54 --> T --> GOV18
  GOV18 -. afgekeurd: PRC-05 .-> A11
  GOV18 -- akkoord --> A60 --> A61 --> G16
  G16 -- ja, concept weg --> A17 --> E(["Backlog gereed in Jira"])
  G16 -. nee: ontbrekend of fout item .-> A60
  G16 -. na 2 herstelrondes .-> GOV08
  G16 -. Jira niet bereikbaar, concept blijft .-> W
  A60 -. Jira niet bereikbaar .-> W
  W -. na 2 mislukte pogingen .-> GOV08
```

**Interactiediagrammen.** PRC-01 (r.182-188): in de tak `par G-01.7` na `H->>S: ACT-01.2 ...` komt `H->>C: ACT-01.2 welk Jira-project hoort bij dit project? (K4)` en `C-->>H: ACT-01.2 sleutel`, met `Note over H: Document: sleutel van het Jira-project in de stand (docs/stand-van-de-keten.md)`. PRC-02 (r.333-353): na de vaste controles `opt G-02.15 geen bruikbaar Jira-project` met `H->>C: ACT-02.59 welk Jira-project? (K4)` en na de tweede keer de opties (GOV-08); de documentnotitie van ACT-02.11 wordt "concept van epic, taken en subtaken (docs/backlog-concept-<slice>.md)"; bij GOV-18 "leest het concept" in plaats van "leest taak- en epicbestanden"; na `C-->>H: GOV-18 akkoord` komen `Note over H: ACT-02.60 items in Jira zetten, To Do (K10)` en `Note over H: ACT-02.61 Jira tegen het concept controleren (G-02.16), na 2 herstelrondes GOV-08; daarna het concept weg`, een `opt Jira niet bereikbaar` met "wacht op Jira in de stand, melding bij de dagstart", en dan ACT-02.17. PRC-07 (r.119): "leest de open taken van de lopende slice in Jira (K10) en de stand"; de melding (r.120) noemt ook een doorloop die op Jira wacht.

## Overlap met CHG-080 (Concept)

Niet opgelost; wie als tweede wordt doorgevoerd, past zijn rij toe op de tekst van de eerste.
- **Zelfde rijen:** ACT-07.4 (CHG-080 deel B wijzigt de output; hier de input, de telling en de melding over een wachtende doorloop); G-07.2 (CHG-080 de uitkomsten, hier de vraag); ASM-89 (CHG-080 de laatste zin, hier de eerste zinnen); `PRC-07` r.8 (beide herschrijven dezelfde zin: CHG-080 het starten, hier het tellen); `PRC-02` r.15 (CHG-080 schrapt hem, hier verandert de telling; bij akkoord op beide vervalt de rij hier); `communicatiemodel.md` §2 rij 17 (CHG-080 "dagstart, zonder start van PRC-02"; hier K10 voor de telling); de skillrij `backlog-regie` (beide voegen output en validatie toe); `vrije_ids` (CHG-080 reserveert B-57, G-07.4, FND-106, OPEN-54; hier B-58 en verder).
- **Zelfde bestanden, andere rijen:** `communicatiemodel.md` (CHG-080 K8, rij 16, 25, 26 en §5 r.89; hier K5, K10, rij 14, 15, 21, 22, 27, §3, §4, §5 r.90-91, §6); `PRC-02` (CHG-080 r.14, 95, 111, 163, 225; hier r.10, 19, 29, 37, 67, 68, 89, 91, de uitzonderingen, de diagrammen na G-02.11 en de aannames); `ORGANISATIE.md` §2 en §10; de tellingen in `proces-catalogus.md`; `eindontwerp.html`.
- **Samenhang:** de melding van CHG-080 ("volgende slice klaar") rust op de telling; die telling komt na dit voorstel uit Jira. Kan Jira niet worden gelezen, dan meldt de dagstart dat (deel G) en volgt er geen melding of vraag op de drempel.
- **Buiten dit model:** `docs/dev-loop/loop1-wijzigingsvoorstel.md` (voorstel van de dev-loop, niet doorgevoerd) wil een map `docs/backlog/draft/` en laat het weekmoment vervallen; met dit voorstel wordt "draft" een status of het concept in Jira. Niet uitgewerkt.

## Niet geraakt

- **PRC-01 behalve ACT-01.2:** stappen, akkoorden en het einde (start van PRC-02 voor slice 1, ASM-95).
- **PRC-02 tot en met G-02.11:** begintak, program design, bouwcontract, GOV-06, vaste controles (ACT-02.53), G-02.1 t/m G-02.14, ACT-02.17.
- **PRC-03:** de stappen en de toets door Atlas met zijn laatste woord (ASM-83); alleen wat hij leest verandert (deel D). Opmerking, geen wijziging: ACT-03.6 (register r.254) verwijst voor de toets naar `architect-implementation-plan` r.194, maar de toets staat nu op r.196; dat kan bij het doorvoeren mee.
- **PRC-04, PRC-05; PRC-06 bij vraag 8 keuze 1.** GOV-08 wordt vanuit PRC-02 bereikt via ACT-04.53, zoals al bij G-02.11; de processen van GOV-08 (register r.389) veranderen niet.
- **B-30, ASM-83, ASM-109, ASM-110 (behalve deel D):** dezelfde inhoud. B-48 krijgt alleen `aangevuld_door` (deel A).
- **Historisch, blijft staan:** register `was_0_18`-velden, `voorstellen.md` PRP-077 en PRP-080 (goedgekeurde tekst), `controle/`, `bronnen/`, de wijzigingshistorie in de procesbeschrijvingen.
- **Zonder wijziging:** `overzichten/agent-skillmatrix.md` buiten r.119 en r.121 (deel H).

## Later geraakt: agents en skills (alleen genoemd)

Na akkoord maakt de aanroeper een formeel voorstel (een nieuw PRP), met Carlo's akkoord vóór er iets verandert. De stappen van Atlas in het proces blijven; de tekst van zijn skills verandert wel.
- **`backlog-regie`:** beschrijving (r.3), tabel De bestanden (r.17), de stand (r.20-26: projectsleutel, sleutel van het epic, "wacht op Jira"), Bij het openen (opnieuw proberen van een wachtende stap), Dagstart (r.43), Backlog-items maken (r.95-115, met de grens voor subtaken), Backlog gereed (r.117-125), nieuwe secties voor Jira-project, in Jira zetten en controleren, Afsluiten (r.128), Grenzen (r.132).
- **`regie`:** de keten (r.44-47) met de nieuwe stappen; r.59 (controle van de backlog-items: Atlas leest het concept).
- **`architect-implementation-plan`:** r.150 ("De hoofdsessie deelt ze op in taken" → één taak per werkpakket); r.196 en r.197 (toets en nacontrole lezen het concept en lopen de subtaken na). Bij vraag 2 keuze 2 ook sectie 7 (subtaken per werkpakket) en de grensregels r.93, r.170, r.193 en r.199.
- **`atlas.md`:** r.44 (Taken toetsen, met subtaken); bij vraag 2 keuze 2 ook r.43.
- **`regelbestanden-en-kwaliteitslat`:** r.34 (werkregel 1: status in Jira in plaats van de mappen); en AGENTS.md van lopende klantprojecten (asp-facturen).
- **Instelling:** de Jira-koppeling in de sessie van elk klantproject (OPEN-55); geen skill.

## Later geraakt: de dev-loop (buiten scope, niet uitgewerkt)

- `dev-loop-orchestration` r.15 (alleen items in `docs/backlog/todo/` = Ready → Jira To Do), r.91 (rework-taak in het backlog), r.94 (ontdekt werk als voorstel in `docs/backlog/proposals/`).
- `pr-lifecycle` r.16 (traceerlink met backlog-id → Jira-sleutel), r.20 (voorstel in `docs/backlog/proposals/`).
- `task-brief` en de agent `task-planner` (tools Read, Grep, Glob: geen Jira-tool, net als Atlas; hoe komt de taak met subtaken in de brief).
- `status-report` r.27 ("backlog bijna leeg" uit Jira).
- De bouwsessie zet de status in Jira (In Progress, Done; ASM-100), en het epic op Done.
- Bouwen per taak of per subtaak.
- Het model van de dev-loop in `docs/dev-loop/organisatie/` en `loop1-wijzigingsvoorstel.md` (draft, backlog-bewaking).

## Weergaven na akkoord

`processen/PRC-01-nieuwe-klant.md`, `PRC-02-backlog-vullen.md`, `PRC-07-ritme.md` (rijen, diagrammen, wijzigingshistorie); bij vraag 8 keuze 2 ook `PRC-06-blokkade.md`; de kop "K1 t/m K9" boven de interactiediagrammen wordt "K1 t/m K10" in `PRC-01` r.171, `PRC-02` r.215, `PRC-03` r.143, `PRC-04` r.140, `PRC-05` r.80, `PRC-06` r.75 en `PRC-07` r.97; `communicatiemodel.md`; `bevindingen.md`; `ORGANISATIE.md`; `afbouwlijst-paperclip.md`; `overzichten/proces-catalogus.md` (ook r.62, r.63, r.67), `capabilities-en-skills.md`, `activiteit-skillmatrix.md`, `agent-skillmatrix.md` (r.119, r.121), `verantwoordelijkheden.md`, `namen-stappen-en-beslispunten.md`; `eindontwerp.html` (diagrammen, namen, procesgegevens, RACI, invoer en uitvoer, kanalen en overdrachten van PRC-01, PRC-02 en PRC-07).

## Vragen aan Carlo

Vraag 1 t/m 13 samen vormen het akkoord op dit voorstel. Bij een nee volgt de variant die bij de vraag staat.

1. Komt het backlog voortaan in Jira in plaats van in de map `docs/backlog/` van de klantrepo, met nieuwe items in de status To Do?
   - Het gaat om: je wens. De mappen todo, in-progress en done verdwijnen; de status staat alleen in Jira, en zoals nu zet alleen jij (of je bouwsessie) een item op In Progress of Done. De stappen tot en met je akkoord op het bouwcontract blijven, en ook de toets door Atlas en je akkoord op het backlog; er komen alleen stappen bij om het project te vragen, de items in Jira te zetten en ze te controleren. Baat: één plek voor de status, ook buiten de repo te zien. Kosten: de hoofdsessie heeft een werkende Jira-koppeling nodig (nog niet vastgesteld), en elk item kost een aanroep naar Jira. Atlas heeft geen Jira-tool; vraag 5 regelt hoe hij toch toetst.
   - Advies: ja.
   - Bij nee: het voorstel vervalt; alles blijft in `docs/backlog/`.
2. Hoe verdelen we het werk over epics, taken en subtaken?
   - Het gaat om: Atlas levert per slice werkpakketten, elk klein genoeg voor één bouwsessie. Nu maakt de hoofdsessie daar één of meer taken van, plus één epic per slice. Jira heeft drie lagen. De hoofdsessie mag geen ontwerp maken; Atlas maakt geen taken.
   - Keuzes: (1) epic = slice, taak = werkpakket, subtaken = de stappen die de hoofdsessie uit het werkpakket haalt, alleen uit "klaar als", de bestanden en de tests, zonder nieuw werk; Atlas toetst ze (advies). Atlas' plan blijft gelijk, een bouwsessie pakt één taak, en overstappen naar keuze 2 is later alleen een toevoeging. Kosten: een fout in de opdeling vangt pas de toets van Atlas, soms met een extra ronde; een werkpakket van één stap krijgt geen subtaak. (2) als 1, maar Atlas noemt de subtaken zelf in zijn plan: technisch het sterkst, maar Atlas' stap en zijn regel "geen taken" veranderen, en zijn plan wordt langer (meer tokens per slice). (3) epic = werkpakket, taak = taak zoals nu: je ziet per werkpakket de voortgang en het blijft dicht bij de huidige taakbestanden, maar het geeft veel kleine epics en de slice is in Jira niet meer als geheel te zien.
3. Wanneer vraagt de hoofdsessie naar het Jira-project?
   - Het gaat om: zonder project kan niets in Jira. Bij een nieuw project zit je bij de opdracht in de sessie; bij een project dat al loopt (zoals asp-facturen) is die opdracht voorbij.
   - Keuzes: (1) bij de opdracht van een nieuw project, met een vangnet vlak vóór het maken van de backlog-items als de sleutel ontbreekt (advies): vroeg gevraagd en lopende projecten gedekt; één vraag extra bij de opdracht, en Socrates wacht er niet op. (2) alleen vlak vóór de backlog-items: één plek, ook voor lopende projecten, maar de vraag komt aan het eind van een lange doorloop, en een probleem met het project merk je pas dan. (3) alleen bij de opdracht: één vraag en geen extra stap in de backlog-loop, maar lopende projecten krijgen de vraag nooit en lopen vast.
4. Maak jij per klantproject een eigen Jira-project aan, en geef je de hoofdsessie alleen de sleutel?
   - Het gaat om: wie het project maakt en of klanten gescheiden blijven. De hoofdsessie zet de sleutel in de stand en kijkt of het project epics, taken en subtaken kent en de statussen To Do, In Progress en Done; ontbreekt iets, dan vraagt ze het je direct opnieuw. Levert dat twee keer geen bruikbaar project op, dan krijg je de keus: aanpassen, ander project of stoppen. Een project per klant houdt klanten gescheiden; het kost je een paar minuten per klant.
   - Advies: ja.
   - Bij nee: (a) één Jira-project voor alle klanten met een label per klant: minder projecten, maar een fout label mengt klanten en het tellen loopt via een filter; of (b) de hoofdsessie maakt het project: dan heeft de koppeling beheerrechten in Jira nodig.
5. Zet de hoofdsessie de items pas in Jira na jouw akkoord op het backlog, met tot dan een tijdelijk conceptbestand per slice in de klantrepo (`docs/backlog-concept-S01.md`)?
   - Het gaat om: Atlas toetst de items vóór je akkoord, maar heeft geen Jira-tool. In de dev-loop betekent To Do: klaar om te bouwen. Staan items vóór je akkoord al in To Do, dan kan de bouw ze oppakken terwijl jij ze nog afkeurt.
   - Keuzes: (1) concept in één bestand per slice; Atlas toetst dat; na je akkoord zet de hoofdsessie alles in Jira en haalt het bestand weg (advies): To Do is altijd goedgekeurd en bij een storing van Jira gaat niets verloren; kosten: kort een bestand in de repo en een extra stap na je akkoord. (2) concept alleen in de opdracht aan Atlas: niets in de repo, maar langere opdrachten (meer tokens) en na een gesloten sessie is het concept lastig terug te vinden. (3) direct in Jira in een status vóór To Do: je ziet het concept in Jira, maar je project heeft een extra status nodig en de hoofdsessie schrijft het toch nog voor Atlas uit. (4) Atlas krijgt leesrechten op Jira (geen advies): geen tussenbestand, maar je project heeft dan net als bij 3 een extra status vóór To Do nodig (anders staat het concept al klaar voor de bouw), het is onbekend of het technisch kan, Atlas' definitie verandert en hij krijgt toegang tot het Jira van de klant.
6. Neemt elke taak in Jira dezelfde gegevens over als het taakbestand nu?
   - Het gaat om: wat een bouwsessie in de taak leest. De titel begint met slice en nummer (bijvoorbeeld "S01-003 Inlogpagina"); de beschrijving noemt het werkpakket met het pad van het plan, paginabrief, paginatype, acceptatiecriteria, "Opruimen vanaf" bij een opruimtaak, en "Lees eerst" met CLAUDE.md, AGENTS.md, het conventiebestand en CONSTRAINTS.md. Het epic heeft het doel van de slice. Het plan van Atlas blijft de bron voor de inhoud; Jira voor de status. Baten: de bouw vindt alles in de taak, Atlas toetst dezelfde gegevens als nu, en het nummer maakt de taak herkenbaar naast de Jira-sleutel. Kosten: langere beschrijvingen; verandert het plan later, dan moet de taak mee; een pad in Jira klopt niet meer als een bestand verhuist.
   - Advies: ja.
   - Bij nee: je zegt welke gegevens weg of erbij moeten; dat wordt een nieuwe vraag.
7. Leggen we afhankelijkheden tussen taken vast als Jira-koppeling ("wordt geblokkeerd door")?
   - Het gaat om: nu staat bij elke taak in tekst van welke taken ze afhangt. Een koppeling ziet de bouw en Jira zelf, bijvoorbeeld op het bord. Kosten: een extra aanroep per afhankelijkheid, en de controle loopt de koppelingen na.
   - Advies: ja.
   - Bij nee: de afhankelijkheden staan als tekst in de beschrijving; goedkoper, maar Jira toont niet welke taak wacht.
8. Wat gebeurt er als Jira niet bereikbaar is?
   - Het gaat om: faalt de koppeling of Jira, dan kan het goedgekeurde backlog er niet in. Het gewone blokkadeproces is gemaakt voor een agent die vastloopt, niet voor de hoofdsessie zelf.
   - Keuzes: (1) de doorloop wacht, zoals bij een open vraag aan jou; het concept blijft staan, de dagstart meldt het bij elke opening en de hoofdsessie probeert het opnieuw; na twee mislukte pogingen krijg je de keus: koppeling herstellen en opnieuw, wachten of stoppen; kies je wachten, dan komt de keus pas na twee nieuwe mislukte pogingen terug (advies). Er verandert geen bestaand proces; kosten: de doorloop en de bouw van die slice staan stil tot Jira werkt. (2) het blokkadeproces uitbreiden zodat ook de hoofdsessie geblokkeerd kan raken: één vaste route voor alle blokkades, maar een goedgekeurd proces verandert op meer plekken, voor een geval dat alleen hier speelt. (3) tijdelijk terugvallen op `docs/backlog/todo/` en later overzetten: de bouw kan door, maar je hebt dan twee plekken met elk een deel van het backlog en een extra werkwijze om te onderhouden.
9. Controleert de hoofdsessie na het aanmaken of alles goed in Jira staat, zonder tweede lezer?
   - Het gaat om: elk goedgekeurd item in Jira, bij het juiste epic, met zijn subtaken en koppelingen, in To Do. Het is een mechanische vergelijking met het goedgekeurde concept, zoals nu de controle "backlog gereed". Ontbreekt iets, dan maakt ze het opnieuw; lukt dat twee keer niet, dan krijg je de keus. Kosten: een paar leesaanroepen naar Jira. Baat: een half gelukte aanmaak valt op.
   - Advies: ja.
   - Bij nee: een ontbrekend item merkt pas de bouw.
10. Telt de dagstart voortaan de open taken van de lopende slice in Jira (To Do en In Progress), zonder subtaken en epic?
    - Het gaat om: de dagstart telt nu bestanden in todo en in-progress; die mappen verdwijnen. Subtaken meetellen raakt de drempel van 10 veel eerder. Baat: de drempel van 10 houdt dezelfde betekenis als nu (taken, niet stappen), en de telling volgt de status die jij en je bouwsessie in Jira zetten. Kosten: bij elke opening een leesaanroep naar Jira (iets trager, een paar tokens); is Jira niet bereikbaar, dan meldt de dagstart dat het tellen niet lukte. Het voorstel over het ritme (nog open) verandert wat de dagstart na de telling doet; dit verandert alleen waar hij telt.
    - Advies: ja.
    - Bij nee: subtaken tellen mee en de drempel van 10 moet opnieuw worden gekozen.
11. Blijft de uitbreidingslijst (later-pagina's en je wensen) een bestand in de klantrepo?
    - Het gaat om: de lijst is geen backlog. Er staan wensen op zonder eisen, ontwerp of werkpakketten; in Jira zouden ze eruitzien als werk dat klaarligt. Kosten van het bestand: je volgorde zie je alleen in de repo.
    - Advies: ja.
    - Bij nee: de wensen komen in Jira in een eigen status; dat wordt een vervolgvoorstel.
12. Zetten we in lopende projecten (zoals asp-facturen) de open items één keer over naar Jira, pas als de dev-loop Jira kan lezen, en halen we daarna `docs/backlog/` weg?
    - Het gaat om: de dev-loop pakt nu taken uit `docs/backlog/todo/`. Zet je eerder over, dan vindt de bouw in die projecten niets meer tot de dev-loop is aangepast. Afgeronde items gaan niet mee; de git-geschiedenis bewaart ze. Baat: daarna werkt elk project op dezelfde manier en is er één plek voor het backlog, zonder dat de bouw stilvalt. Kosten: het overzetten kost één keer werk van de hoofdsessie, met jouw akkoord per project, en tot de dev-loop klaar is blijven lopende projecten op bestanden.
    - Advies: ja.
    - Bij nee: (a) meteen overzetten, met een stilstaande bouw tot de dev-loop is aangepast; of (b) lopende projecten blijven op bestanden, en dan bestaan twee werkwijzen naast elkaar.
13. Voeren we deze wijziging pas door in de skills als ook de dev-loop Jira kan lezen?
    - Het gaat om: na je akkoord past de hoofdsessie de skill voor het backlog aan (een apart voorstel). Gaat dat eerder dan de dev-loop, dan komt het backlog van een nieuw project in Jira terwijl de bouw nog in `docs/backlog/` zoekt. Het model kan wel direct na je akkoord worden bijgewerkt. Baat van ja: er is nooit een moment waarop het backlog in Jira staat en de bouw het niet kan vinden. Kosten van ja: je kunt Jira pas gebruiken als ook de dev-loop klaar is; tot dan blijft alles op bestanden.
    - Advies: ja.
    - Bij nee: de nieuwe werkwijze geldt direct na het doorvoeren; nieuwe projecten kunnen pas gebouwd worden als de dev-loop is aangepast.

## Koppeltabel (alleen voor de controle, niet voor Carlo)

| Vraag | Element |
| --- | --- |
| 1 | deel A: B-58, ASM-127, B-37, B-44, B-45, B-48, B-52, B-53, status van ASM-100 t/m 102, meta scope, systemen (repository, Jira), ROL-02, PRC-02 doel, eindconditie, input, output, risicos en open, PRC-03 risicos, PRC-07 open, `PRC-02` r.10, r.19, r.29, r.37, ASM-100, ASM-89 (eerste zinnen), ASM-117, ASM-118, OPEN-34, `ORGANISATIE.md` r.30, r.41, r.87, r.136, r.165, r.166, r.203, §2, §4, communicatiemodel K5, K10, rij 14, 21, 22, §5, §6, OPEN-55, FND-107, afbouwlijst A3, dependency-management, `proces-catalogus.md` r.62, r.63, r.67. Nee: geen rij; alle andere vragen vervallen. |
| 2 | keuze 1: deel B (ASM-101, ASM-102 indeling met de grens, ACT-02.11, ACT-02.54, CAP-13). Keuze 2 en 3: varianten onder deel B. |
| 3 | keuze 1: deel C behalve ASM-126 en ROL-01 (ACT-01.2, RACI ACT-01.2, `activiteit-skillmatrix.md` r.17, `PRC-01` r.29, G-02.11, G-02.15, ACT-02.59, ASM-104, communicatiemodel §3, rij 27). Keuze 2 en 3: varianten onder deel C. |
| 4 | ASM-126; ROL-01; systemen Jira (`aangemaakt_door`); de grens van twee vragen bij G-02.15. Nee: varianten onder deel C. |
| 5 | keuze 1: deel D (ASM-128, ACT-02.60, ACT-02.61, G-02.16, GOV-18 uitwerking en `PRC-02` r.91, communicatiemodel rij 15 en §4, RACI en `activiteit-skillmatrix.md` van de drie nieuwe stappen, CAP-14); het conceptbestand in deel A (repository), B (ACT-02.11) en E. Keuze 2, 3 en 4: varianten onder deel D. |
| 6 | deel E (ASM-102 inhoud, `PRC-02` r.373-375). |
| 7 | de koppelingen in ASM-102, ACT-02.60, ACT-02.61, dependency-management. Nee: variant onder deel E. |
| 8 | keuze 1: deel F (uitzondering "Jira niet bereikbaar" in `PRC-02`, ACT-07.4 melding, "wacht op Jira" in ASM-104 en communicatiemodel §3); de uitgang "Jira niet bereikbaar" bij G-02.15 en G-02.16. Keuze 2 en 3: varianten onder deel F. |
| 9 | ACT-02.61, G-02.16 met de grens van 2 herstelrondes, ASM-110, CAP-14; uitzondering "Herstel in Jira". Nee: variant onder deel F. |
| 10 | deel G (ACT-07.4 telling, G-07.2, `PRC-02` r.15, `PRC-07` r.8, r.29, r.32, r.119, r.133, r.135, communicatiemodel rij 17, ASM-89 telling, ASM-101 laatste zin). |
| 11 | ASM-96 (`bevestigd_in`). |
| 12 | B-58 (overgang, eerste deel). |
| 13 | B-58 (overgang, laatste zin); `ORGANISATIE.md` §10; skillrij `backlog-regie` (status uitbreiden); `agent-skillmatrix.md` r.119, r.121. |
