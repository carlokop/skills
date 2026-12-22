# Voorstel CHG-080: het ritme vraagt, het start de volgende slice niet zelf

| | |
| --- | --- |
| Status | Achterhaald door B-59 (CHG-082, 2026-12-15): weekmoment en dagstart vervallen; PRC-02 start alleen op verzoek, op het signaal van de dev-loop of na PRC-01 (`voorstel-model-chg082.md`). In het dev-loop-model: vervalt door besluit 4b (ASM-209). Was: Concept (2026-12-09). Herzien na de controle en de nacontrole door socrates-licht, en kleiner gemaakt: Carlo's klacht is alleen "te veel vragen tijdens het bouwen". Het model, de skills en de agents veranderen pas na akkoord. |
| Aanleiding | Waarneming van Carlo (ROL-01) uit de proef in asp-facturen, 2026-12-09, letterlijk zoals getypt: "Ik heb gemerkt dat het maken van het lijstplan, dat gepaard gaat met een hoop vragen die aan mij gesteld worden. Ik heb het idee dat dit niet goed samengaat met het maken of het bouwen van de app. Het is waarschijnlijk handig om het weekmoment, om daar alleen een vraag aan mij te stellen om het slijsplan te maken. En dat we dat dan samen doen in plaats van dat dat volledig automatisch gaat. Want er gaan veel vragen gesteld worden." Volgens de hoofdsessie is met "lijstplan" en "slijsplan" het sliceplan bedoeld. Welk woord op welke plek stond, volgt de volgorde in de doorgave van de hoofdsessie. |
| Bron | `register.yaml` v1.0; `processen/PRC-07-ritme.md` v1.0 (conceptversie 1.0.11); `processen/PRC-02-backlog-vullen.md` v1.0 (met CHG-073); `communicatiemodel.md`, `bevindingen.md`, `ORGANISATIE.md`, `overzichten/` (model 1.0); `agents/socrates/skills/backlog-regie/SKILL.md` en `regie/SKILL.md`, gelezen op 2026-12-09. |
| Rust op | model 1.0 (`register.yaml` versie 1.0, laatste CHG-079) |
| Datum | 2026-12-09 |

**Legenda.** CHG = wijziging · B = besluit van Carlo · PRC = proces · ACT = stap · G = beslispunt · GOV = akkoordmoment van Carlo · ASM = aanname · OPEN = open vraag · FND = bevinding · PRP = voorstel voor agents en skills · K = kanaal (communicatiemodel) · ROL-01 Carlo · AGT-08 hoofdsessie · r. = regelnummer · doorloop = een doorloop van PRC-02 (de volgende slice voorbereiden).

## Lezing van de waarneming

- **"Sliceplan maken"** lees ik als de hele voorbereiding van de volgende slice (ontwerp per slice, bouwcontract, plan, backlog-items, en bij een nieuwe wens ook eisen en het bijgewerkte sliceplan). In het model is het sliceplan alleen het plan met de volgorde van de slices (GOV-17). Een variant "alleen vragen bij een nieuwe wens" leg ik niet voor: of iets een wens is, blijkt pas in PRC-02 (G-02.9), en ook een slice uit het plan geeft vragen (bouwcontract, backlog).
- **Wat Carlo niet zegt:** iets over de dagstart, het einde van PRC-01 (slice 1) of een eigen verzoek. Ook niet welke start in de proef de vragen bracht, en of de cron-taak in de proef vuurde.
- **B-56.** B-56 keurde de doorloop van de items in het sliceplan tot en met het backlog goed. "A5 uitgevoerd" en "er verandert niets aan skills, agents of model" zijn lezingen van de hoofdsessie (CHG-079); de tweede geldt voor die doorloop. Dit voorstel verandert de stappen van de doorloop niet, alleen wie hem start en wanneer. Na akkoord is die lezing deels achterhaald.

## Wat er nu staat

- **Weekmoment** (B-40, ASM-84, ACT-07.1): maandag 12:00; de hoofdsessie gaat de volgorde na en start PRC-02 als er geen doorloop loopt.
- **Dagstart** (B-41, B-42, ASM-89, ACT-07.4, G-07.2): bij elk openen; bij 10 of minder open taakbestanden start de hoofdsessie PRC-02. B-41 en B-42 waren Carlo's eigen keuzes van 2026-11-25, tegen het advies in.
- **Gemist weekmoment** (ASM-97, ACT-07.3, G-07.3; B-44 antwoord 10): de inhaalcheck vraagt of het alsnog moet; bij ja draait het weekmoment en start PRC-02. Bij nee blijft de datum staan, dus de vraag komt bij elk openen terug tot het volgende weekmoment (`backlog-regie` r.36).
- **Andere starts:** een verzoek van ROL-01, en het einde van PRC-01 voor slice 1 (ASM-95).
- Na de start stellen de agents hun vragen zodra ze die hebben (GOV-07, grill-momenten van een wens, GOV-10, GOV-17, GOV-06, GOV-18), dus midden in de tijd waarin Carlo bouwt.

## Opties

| Optie | Wat | Baten | Kosten |
| --- | --- | --- | --- |
| A. Alleen het weekmoment vraagt | Vraag 1 ja, vraag 2 keuze 3. | Volgt Carlo's woorden letterlijk. | De dagstart draait als Carlo opent om te bouwen; daar blijven de vragen komen. |
| B. Weekmoment vraagt, dagstart meldt (advies) | Vraag 1 ja, vraag 2 keuze 1. | Geen automatische start meer tijdens de bouw; één regel in de melding in plaats van vragen. | De slice is pas klaar als Carlo tijd maakt; het backlog kan leeglopen. Bij 10 of minder open taken ziet hij dat bij elk openen. |
| B2. Dagstart vraagt ook | Vraag 1 ja, vraag 2 keuze 2. | Carlo hoeft niet zelf te onthouden. | Bij elk openen een vraag zolang de slice bijna af is. |
| C. Voorwerk zonder vragen | Vraag 3 nee. | Kortere sessie met Carlo. | Het werk loopt tijdens de bouw, kost rekentijd ook als Carlo iets anders kiest, en valt vaak halverwege stil op een vraag. Bij een wens of een open volgorde kan niets vooraf. Vraagt nieuwe stappen en bewaarde vragen. |

## Advies

Optie B, met één vraag bij een gemist weekmoment die bij nee niet terugkomt tot de volgende maandag (vraag 4, keuze 1). De dagstart draait juist als Carlo komt bouwen; A lost het maar half op. C houdt de automatische start. B houdt de tijd van het weekmoment (B-40) en de drempel (B-42) als signaal.

## Hoe het ritme loopt na akkoord (advies op alle vragen)

- **Weekmoment:** volgorde nagaan, wachttijd melden, datum in de stand. Loopt er geen doorloop, dan de vraag "volgende slice nu samen voorbereiden?" (G-07.4). Ja: PRC-02 start. Nee of geen antwoord: er start niets. Een latere ja in dezelfde sessie is een verzoek van ROL-01.
- **Inhaalcheck:** loopt er geen doorloop, dan één vraag (G-07.3). Ja: ACT-07.1 zonder G-07.4, PRC-02 start. Nee of geen antwoord: de hoofdsessie zet de laatst voorbijgegane maandag 12:00 als datum van het laatste weekmoment in de stand; de vraag komt dan pas na de volgende maandag terug. Loopt er al een doorloop: alleen de melding, geen vraag, en dezelfde datum in de stand.
- **Dagstart:** tellen en melden. Bij 10 of minder open taakbestanden en geen doorloop zegt de melding dat de volgende slice klaar is om samen voor te bereiden. Boven de drempel of met een lopende doorloop zegt hij daar niets over. Geen start.
- **Geen nieuw gegeven in de stand.** Er is geen "volgende slice wacht"-regel nodig, want de dagstart meldt alleen op de drempel. Wat er al staat (lopende doorloop, datum van het laatste weekmoment) is genoeg.
- **Slice 1 (ASM-95):** blijft direct na GOV-17 starten; Carlo zit dan al in de sessie.

## Geraakte rijen

Na akkoord: eerst het register, daarna de procesbeschrijvingen en de weergaven (`bpmn-conventies`, stap 7). Elke gewijzigde ACT-, G- en ASM-rij in het register krijgt het veld `wijziging_chg080`. Nieuwe ID's (gereserveerd in `vrije_ids`): G-07.4, B-57, FND-106, OPEN-54.

### Deel A. Weekmoment vraagt (vraag 1 ja)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-57 (nieuw; register; `ORGANISATIE.md` §2 achteraan, na B-43) | — | "Het weekmoment start PRC-02 niet meer zelf; als er geen doorloop loopt, vraagt het ROL-01 of hij de volgende slice nu samen wil voorbereiden, en PRC-02 start alleen bij ja. Een latere ja in dezelfde sessie is een verzoek. [Deel B:] De dagstart start niets; bij 10 of minder open taakbestanden en geen doorloop meldt hij dat de volgende slice klaar is. [Deel C:] Bij een gemist weekmoment is de vraag van de inhaalcheck die ene vraag; bij nee komt ze niet terug tot na de volgende maandag. Slice 1 blijft direct na GOV-17 starten (ASM-95)." Wijzigt B-41 en B-42, vult B-44 antwoord 10 aan. |
| PRC-07 doel, weekmoment (register r.201) | "Weekmoment: de volgorde van de slices en wensen nagaan (GOV-07 als het plan die niet bepaalt) en PRC-02 starten als er geen doorloop loopt." | "Weekmoment: de volgorde van de slices en wensen nagaan (GOV-07 als het plan die niet bepaalt) en, als er geen doorloop loopt, ROL-01 vragen of hij de volgende slice nu samen wil voorbereiden (G-07.4); PRC-02 start alleen bij ja." |
| PRC-07 doel, weekmoment (`PRC-07` r.7) | "**Weekmoment:** de volgorde van de slices en wensen nagaan, en PRC-02 (backlog vullen per slice) starten als er geen doorloop loopt, ongeacht de drempel." | "**Weekmoment:** de volgorde van de slices en wensen nagaan, en als er geen doorloop loopt Carlo vragen of hij de volgende slice nu samen wil voorbereiden (G-07.4); PRC-02 (backlog vullen per slice) start alleen bij ja, ongeacht de drempel." |
| PRC-07 einde (register r.201) | "PRC-02 gestart, of niets nodig; melding aan ROL-01 van wat op hem wacht" | "PRC-02 gestart na ja van ROL-01, of niets gestart; melding aan ROL-01 van wat op hem wacht" |
| PRC-07 einde (`PRC-07` r.22) | "**Einde:** PRC-02 is gestart (G-02.8 bewaakt dat er hoogstens één doorloop is), of er is niets nodig. De melding aan Carlo is gedaan." | "**Einde:** PRC-02 is gestart na ja van Carlo (G-02.8 bewaakt dat er hoogstens één doorloop is), of er is niets gestart. De melding aan Carlo is gedaan." |
| PRC-07 output (`PRC-07` r.34) | "een gestarte doorloop van PRC-02, of niets" | "een gestarte doorloop van PRC-02 na ja van Carlo, of niets" |
| ACT-07.1 (register r.295; `PRC-07` r.46) | input "cron-taak maandag 12:00 (B-40) [PRC-07: of de keuze van Carlo bij G-07.3], sliceplan, uitbreidingslijst, stand"; output "... PRC-02 gestart (G-02.8 bewaakt één doorloop); datum van het weekmoment in de stand (ASM-80)"; vervolg "PRC-02; einde, of na G-07.3 verder met ACT-07.4" | input "cron-taak maandag 12:00 (B-40), of ja van Carlo bij G-07.3; sliceplan, uitbreidingslijst, stand"; output "... als er geen doorloop loopt (G-02.8): de vraag aan ROL-01 of hij de volgende slice nu samen wil voorbereiden (G-07.4); na ja bij G-07.3 geen nieuwe vraag maar direct PRC-02; datum van het weekmoment in de stand (ASM-80)"; vervolg "G-07.4; na ja bij G-07.3 direct PRC-02 (G-02.8), daarna ACT-07.4" |
| G-07.4 (nieuw; register `beslissingen`, `PRC-07` §Beslissingen) | — | vraag "Wil ROL-01 de volgende slice nu samen voorbereiden?" (alleen als er geen doorloop loopt); uitkomsten "ja → PRC-02 (G-02.8) · nee of geen antwoord → einde. Een latere ja in dezelfde sessie is een verzoek van ROL-01"; beslisser ROL-01; bron B-57; korte naam "volgende slice nu samen?" |
| RACI ACT-07.1 (register r.593; `overzichten/verantwoordelijkheden.md` r.139) | besl "ROL-01 (GOV-07, als het plan de volgorde niet bepaalt)" | besl "ROL-01 (G-07.4; GOV-07, als het plan de volgorde niet bepaalt)" |
| ASM-84, weekmoment (register r.610) | "volgorde nagaan en PRC-02 starten als er geen doorloop loopt, ongeacht de drempel" | "volgorde nagaan en, als er geen doorloop loopt, ROL-01 vragen of hij de volgende slice nu samen wil voorbereiden; PRC-02 start alleen bij ja, ongeacht de drempel (B-57)" |
| ASM-93, weekmoment (register r.620) | "het weekmoment start een slice ongeacht het aantal (B-40, ASM-84). Het backlog kan dan per weekmoment met één slice groeien" | "het weekmoment vraagt ROL-01 ongeacht het aantal (B-40, ASM-84, B-57). Zegt hij ja, dan kan het backlog per weekmoment met één slice groeien" |
| ASM-95, bron (register r.622) | "zonder deze start begint slice 1 pas bij de volgende opening, het weekmoment of een verzoek" | "zonder deze start begint slice 1 pas na een ja op het weekmoment of een verzoek (B-57)". De tekst van ASM-95 blijft. |
| PRC-02 aanleiding en afhankelijkheden (register r.181, r.193) | "Weekmoment of dagstart van PRC-07 dat een doorloop nodig vindt, een verzoek van ROL-01, of het einde van PRC-01 (slice 1)"; "start uit PRC-07 of op verzoek" | "Ja van ROL-01 op de vraag van het weekmoment of de inhaalcheck (G-07.4, G-07.3), een verzoek van ROL-01, of het einde van PRC-01 (slice 1)"; "start uit PRC-07 na ja van ROL-01, of op verzoek" |
| PRC-02 (`PRC-02` r.14, r.111, r.163, r.225) | r.14 "het weekmoment van PRC-07 ..., maandag 12:00 (B-40)"; r.111 "Het weekmoment kan daardoor een slice toevoegen terwijl er meer dan 10 items open staan"; r.163 "Weekmoment, dagstart, verzoek of einde PRC-01"; r.225 "start bij het weekmoment of de dagstart (PRC-07), een verzoek van Carlo (K6) of het einde van PRC-01" | r.14 "ja van Carlo op de vraag van het weekmoment van PRC-07, maandag 12:00, of van de inhaalcheck (B-40, B-57)"; r.111 "Zegt Carlo op het weekmoment ja, dan kan er een slice bijkomen terwijl er meer dan 10 items open staan"; r.163 "Ja op weekmoment of inhaalcheck, verzoek of einde PRC-01"; r.225 "start na ja op het weekmoment of de inhaalcheck (PRC-07), een verzoek van Carlo (K6) of het einde van PRC-01" |
| OPEN-54 (nieuw; register `open_vragen`; `communicatiemodel.md` §6) | — | "Kan de hoofdsessie in een beurt die een cron-taak start de vragendialoog (AskUserQuestion) gebruiken? Niet in de feiten. Tot het antwoord er is, stelt het weekmoment de vraag van G-07.4 als melding in de sessie (K6) en typt Carlo zijn antwoord." wie: onderzoek (hoofdsessie). §6 krijgt één regel: "Of de vragendialoog werkt in een beurt die een cron-taak start (OPEN-54)." |
| `communicatiemodel.md` §2 rij 16 (r.50) | stappen "ACT-07.1" | stappen "ACT-07.1, G-07.4" |
| `communicatiemodel.md` §2 rij 25 (nieuw) | — | "hoofdsessie → Carlo · vraag van het weekmoment: volgende slice nu samen voorbereiden? · ACT-07.1 (G-07.4) · K4, of K6 zolang OPEN-54 open is · in 0.18 startte de routine zelf · de automatische start". Label: open (OPEN-54). |
| `communicatiemodel.md` §5 r.89 | "Het weekmoment van 1.0 gaat de volgorde na en start PRC-02 (ACT-07.1, goedgekeurd in ronde 2)." | "Het weekmoment van 1.0 gaat de volgorde na en vraagt Carlo of hij de volgende slice nu samen wil voorbereiden (ACT-07.1, G-07.4, B-57)." |
| `bevindingen.md` r.56 (PRC-02) en r.61 (PRC-07) | r.56 "ritme start de doorloop (B-33)"; r.61 "dit proces is de automatisering" | r.56 "ritme vraagt Carlo om de doorloop te starten (B-33, B-57)"; r.61 "dit proces vraagt Carlo om de volgende slice te starten (B-57)" |
| `ORGANISATIE.md` r.54-56 | "Het ritme (PRC-07) start de volgende slice zonder dat Carlo erom vraagt (B-33 – vast ritme met wekmechanisme). Dat gebeurt op twee momenten: het weekmoment ...; de dagstart, zodra Carlo de sessie opent, bij 10 of minder open items ..." | "Het ritme (PRC-07) vraagt Carlo of hij de volgende slice nu samen wil voorbereiden (B-33 – vast ritme met wekmechanisme; B-57): op het weekmoment ...; de dagstart meldt bij 10 of minder open items dat de volgende slice klaar is ..." (het dagstart-deel alleen bij vraag 2 keuze 1) |
| `ORGANISATIE.md` r.179 | "PRC-07 (ritme: weekmoment en dagstart) start PRC-02." | "PRC-07 (ritme: weekmoment en dagstart) start PRC-02 na ja van Carlo (B-57)." |
| `overzichten/proces-catalogus.md` r.16, r.21, r.34, r.36 | r.16 PRC-02 start "Weekmoment of dagstart van PRC-07, verzoek van Carlo, of einde van PRC-01 (slice 1)"; r.21 PRC-07 einde "PRC-02 gestart of niets nodig; melding aan Carlo"; PRC-07 3 beslispunten; totaal 35 | r.16 "Ja van Carlo op het weekmoment of de inhaalcheck van PRC-07, verzoek van Carlo, of einde van PRC-01 (slice 1)"; r.21 "PRC-02 gestart na ja van Carlo, of niets; melding aan Carlo"; 4 beslispunten; totaal 36 |
| `overzichten/verantwoordelijkheden.md` r.150 | "... en G-07.3 (gemist weekmoment alsnog)." | "... G-07.3 (gemist weekmoment: nu samen?) en G-07.4 (volgende slice nu samen?)." |
| `overzichten/namen-stappen-en-beslispunten.md` | — | nieuwe rij G-07.4 "volgende slice nu samen?" |

### Deel B. Dagstart meldt alleen (vraag 2, keuze 1)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-41, B-42 (register r.52-53; `ORGANISATIE.md` r.91-92) | B-41 "... en zo nodig de volgende slice starten."; B-42 "De dagstart start de volgende slice als de lopende slice nog 10 of minder open backlog-items heeft." | teksten blijven (historisch); erbij `gewijzigd_door: B-57` (B-41: "start niets meer"; B-42: "de drempel 10 blijft, als signaal in de melding"). `ORGANISATIE.md` r.91-92: "(gewijzigd door B-57)". |
| PRC-07 doel, dagstart (register r.201) | "Dagstart: de flowcheck (open backlog-items tellen, ASM-89) die PRC-02 start bij de drempel, en een melding aan ROL-01 van wat op hem wacht" | "Dagstart: de flowcheck (open backlog-items tellen, ASM-89) en een melding aan ROL-01 van wat op hem wacht; bij de drempel en geen doorloop noemt de melding dat de volgende slice klaar is om samen voor te bereiden" |
| PRC-07 doel, dagstart (`PRC-07` r.8) | "**Dagstart:** de taakbestanden tellen die niet in `docs/backlog/done/` staan, PRC-02 starten bij 10 of minder, en ROL-01 (project owner) melden wat op hem wacht." | "**Dagstart:** de taakbestanden tellen die niet in `docs/backlog/done/` staan, en ROL-01 (project owner) melden wat op hem wacht; bij 10 of minder en geen doorloop ook dat de volgende slice klaar is om samen voor te bereiden." |
| `PRC-07` §Trigger B r.20 | "... meldt een gemist weekmoment (Carlo beslist of het alsnog gebeurt, B-44) en doet de dagstart (B-41)." | "... meldt een gemist weekmoment (Carlo beslist, B-44) en doet de dagstart (B-41), die niets start (B-57)." |
| ACT-07.4 (register r.298; `PRC-07` r.49) | output "aantal taakbestanden ... ; melding van wat op ROL-01 wacht: open vragen, akkoorden, escalaties, blokkades" | output "aantal taakbestanden ... ; melding van wat op ROL-01 wacht: open vragen, akkoorden, escalaties, blokkades, en na G-07.2 ja dat de volgende slice klaar is om samen voor te bereiden" |
| G-07.2 (register r.334; `PRC-07` r.57) | uitkomsten "ja → PRC-02 (G-02.8) · nee → einde" | uitkomsten "ja → loopt er geen doorloop, dan noemt de melding dat de volgende slice klaar is om samen voor te bereiden; geen start · nee → einde". Vraag en korte naam blijven. |
| ASM-84, dagstart en samenvallen (register r.610) | "flowcheck (start PRC-02 bij de drempel van ASM-89) ... Komen weekmoment en dagstart samen, dan start alleen de eerste een doorloop; de tweede ziet een lopende doorloop (G-02.8, ASM-33)" | "flowcheck (noemt bij de drempel van ASM-89 en geen doorloop in de melding dat de volgende slice klaar is) ... Komen weekmoment en dagstart samen, dan kan alleen het weekmoment een doorloop starten (G-02.8, ASM-33)" |
| ASM-89, laatste zin (register r.615) | "... en start PRC-02 bij 10 of minder (B-42)" | "... en noemt bij 10 of minder en geen doorloop in de melding dat de volgende slice klaar is om voor te bereiden (B-42, B-57)" |
| ASM-93, dagstart (register r.620) | "de dagstart start pas bij 10 of minder open items (B-42)" | "de dagstart start niets; bij 10 of minder meldt hij het (B-42, B-57)" |
| `PRC-02` r.15 en r.95 | r.15 "de dagstart bij het openen van de sessie, bij 10 of minder taakbestanden die niet in done staan (B-41, B-42, ASM-89)"; r.95 "Komen weekmoment en dagstart samen, dan start alleen de eerste een doorloop (ASM-84)." | beide vervallen |
| `PRC-07` §Uitzonderingen r.60 | "Weekmoment en dagstart tegelijk: alleen de eerste start een doorloop. ..." | "Weekmoment en dagstart tegelijk: alleen het weekmoment kan een doorloop starten (G-02.8, ASM-33, ASM-84)." |
| `communicatiemodel.md` K8 (r.27) en §2 rij 17 (r.51) | K8 "bij elke opening draait de dagstart (B-41)"; rij 17 "dagstart" | K8 "... (B-41); die start niets (B-57)"; rij 17 "dagstart, zonder start van PRC-02" |

Bij vraag 2 keuze 2 (alleen mogelijk bij ja op vraag 1): G-07.2 ja en geen doorloop → G-07.4; B-41, B-42, ASM-84, ASM-89 en ASM-93 noemen dan de vraag in plaats van de melding; r.60 wordt "loopt er al een doorloop, dan stellen weekmoment en dagstart de vraag niet". Bij keuze 3 vervalt deel B.

### Deel C. Gemist weekmoment: één vraag, niet herhaald (vraag 4, keuze 1)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-44 (register r.66) | "... vraag 10 (nee: de inhaalcheck meldt alleen, ROL-01 beslist) ..." | tekst blijft (historisch); erbij `aangevuld_door: B-57` ("één vraag; bij nee niet herhaald tot na de volgende maandag") |
| ACT-07.3 (register r.297; `PRC-07` r.48) | output "melding aan ROL-01 dat het weekmoment is gemist, met de vraag of het alsnog moet (ASM-97)"; `PRC-07` r.48 "(ASM-97 – gemist weekmoment alleen melden)" | output "melding aan ROL-01 dat het weekmoment is gemist; loopt er geen doorloop, dan met in één vraag of hij de volgende slice nu samen wil voorbereiden (G-07.3); loopt er wel een, dan geen vraag en de datum van de laatst voorbijgegane maandag 12:00 in de stand (ASM-97 – gemist weekmoment: één vraag)" |
| G-07.3 (register r.335; `PRC-07` r.56) | vraag "Wil ROL-01 het gemiste weekmoment alsnog?"; uitkomsten "ja → ACT-07.1, daarna ACT-07.4 · nee of geen antwoord → ACT-07.4" | vraag "Het weekmoment is gemist: wil ROL-01 de volgende slice nu samen voorbereiden?" (alleen als er geen doorloop loopt); uitkomsten "ja → ACT-07.1 zonder G-07.4, PRC-02 start, daarna ACT-07.4 · nee of geen antwoord → de laatst voorbijgegane maandag 12:00 als datum van het laatste weekmoment in de stand, daarna ACT-07.4" |
| ASM-97 (register r.624; korte naam r.849; `PRC-07` r.134) | tekst "De inhaalcheck meldt alleen dat een weekmoment is gemist; ROL-01 beslist of het alsnog wordt uitgevoerd (G-07.3). Een gemist weekmoment wordt niet automatisch ingehaald"; korte naam "gemist weekmoment alleen melden" | tekst "De inhaalcheck meldt dat een weekmoment is gemist en vraagt ROL-01, als er geen doorloop loopt, in één vraag of hij de volgende slice nu samen voorbereidt (G-07.3, B-57). Bij nee of geen antwoord, en bij een lopende doorloop, zet de hoofdsessie de laatst voorbijgegane maandag 12:00 als datum van het laatste weekmoment in de stand; de vraag komt dan pas na de volgende maandag terug. Een gemist weekmoment wordt niet automatisch ingehaald"; korte naam "gemist weekmoment: één vraag" |
| ASM-104 (register) | "... de lopende doorloop en de datum van het laatste weekmoment" | erbij: "(bij een gemist weekmoment dat niet werd uitgevoerd: de laatst voorbijgegane maandag 12:00, ASM-97)" |
| `PRC-07` §Uitzonderingen r.61 | "... Bij de volgende opening meldt ACT-07.3 het, en Carlo beslist of het alsnog gebeurt (B-44, antwoord 10)." | "... Bij de volgende opening meldt ACT-07.3 het met één vraag; bij nee komt die pas na de volgende maandag terug (B-44, antwoord 10; B-57)." |
| `communicatiemodel.md` §2 rij 26 (nieuw) | — | "hoofdsessie → Carlo · vraag van de inhaalcheck: weekmoment gemist, volgende slice nu samen voorbereiden? · ACT-07.3 (G-07.3) · K4 (in een sessie die Carlo opent of hervat) · routine Weekmoment klaarzetten haalde niets in · —". Label: feit (feiten §1, K4). |
| korte naam G-07.3 (register r.888; `overzichten/namen-stappen-en-beslispunten.md` r.51; `verantwoordelijkheden.md` r.141 volgt) | "gemist weekmoment alsnog?" | "gemist weekmoment: nu samen?" (naamswijziging in dit CHG) |
| `overzichten/namen-stappen-en-beslispunten.md` r.25 | "Antwoord 10 (B-44): de inhaalcheck meldt alleen." | "Antwoord 10 (B-44): de inhaalcheck meldt alleen; sinds B-57 met één vraag." |

Bij vraag 4 keuze 2: één vraag, maar bij nee blijft de datum staan (geen rij voor ASM-104, r.61 zonder "pas na de volgende maandag"). Bij keuze 3 vervalt deel C, behalve rij 26 met de vraag "alsnog?"; na ja daarop volgt G-07.4.

### Deel D. Administratief, volgt uit vraag 1

| Plek | Nu | Voorstel |
| --- | --- | --- |
| FND-106 (nieuw; `bevindingen.md`, register) | — | "Automatische start van de volgende slice brengt vragen tijdens de bouw." Bron: waarneming van ROL-01, 2026-12-09. Stand na akkoord: "maatregel B-57; verwachting van Socrates: opgelost, nog niet waargenomen". Korte naam "automatische start stoort de bouw". |
| `bevindingen.md` FND-013 stand (r.18) | "... maar kleiner door B-40 en B-41 ..." | erbij: "Verwachting van Socrates, niet waargenomen: na B-57 kost een gemist weekmoment alleen een vraag die later komt." |
| OPEN-31, 38, 40, 41 | open, met de stand van 2026-12-09 | blijven open; erbij `gevolg_chg080`: "verwachting van Socrates, niet waargenomen: na B-57 kost een gemiste of late cron-taak alleen een vraag die later of niet komt" |
| skillrij `backlog-regie` (register r.488) | output "... telling voor de dagstart; melding aan ROL-01 van wat wacht ..."; validatie "... geen keuze namens ROL-01" | output erbij "de vraag van het weekmoment en de inhaalcheck (G-07.3, G-07.4)"; validatie erbij "PRC-02 start alleen na ja van ROL-01, een verzoek of het einde van PRC-01 (B-57)" |
| korte naam B-57 | — | "ritme vraagt, start niet zelf" |

### Tussendiagram PRC-07 (weergave, na akkoord; advies op alle vragen)

```mermaid
flowchart TB
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    A1["ACT-07.1 Weekmoment uitvoeren"]
    A1i["ACT-07.1 Weekmoment uitvoeren, na ja bij G-07.3, zonder G-07.4"]
    A2["ACT-07.2 Cron-taak controleren en zo nodig opnieuw aanzetten"]
    G1{"G-07.1 weekmoment gemist?"}
    A3["ACT-07.3 Gemist weekmoment melden"]
    A4["ACT-07.4 Dagstart uitvoeren"]
    G2{"G-07.2 10 of minder open items?"}
  end
  subgraph carlo["ROL-01 Carlo"]
    G3{"G-07.3 gemist weekmoment, nu samen?"}
    G4{"G-07.4 volgende slice nu samen?"}
    M(["Melding, wat op jou wacht"])
    O(["Sessie geopend of hervat"])
  end
  SA(["Cron, maandag 12.00"]) --> A1
  A1 -- geen doorloop --> G4
  A1 -- doorloop loopt --> E1(["Geen vraag"])
  G4 -- ja --> P1(["Start PRC-02 (G-02.8)"])
  G4 -- nee of geen antwoord --> E2(["Niets gestart"])
  O --> A2 --> G1
  G1 -- ja --> A3
  A3 -- geen doorloop --> G3
  A3 -- doorloop loopt, datum in de stand --> A4
  G3 -- ja --> A1i --> P2(["Start PRC-02 (G-02.8)"])
  A1i --> A4
  G3 -- nee, datum in de stand --> A4
  G1 -- nee --> A4
  A4 --> M
  A4 --> G2
  G2 -- ja en geen doorloop --> M2(["In de melding, volgende slice klaar om samen voor te bereiden"])
  G2 -- nee --> E(["Niets nodig"])
```

Interactiediagram PRC-07 (r.99-125): in de tak "weekmoment" wordt "volgorde nagaan en PRC-02 starten (G-02.8)" "volgorde nagaan", gevolgd door `opt geen doorloop` met `H->>C: G-07.4 volgende slice nu samen voorbereiden? (K4 of K6, OPEN-54)` en `C-->>H: ja of nee`, en bij ja "PRC-02 starten". In de tak "dagstart" wordt de vraag van ACT-07.3 "weekmoment gemist, volgende slice nu samen voorbereiden? (K4)", met bij ja "ACT-07.1 zonder G-07.4, PRC-02 starten" en bij nee "datum in de stand"; `opt G-07.2` wordt "in de melding, volgende slice klaar", zonder start. De zin "Bij de melding van ACT-07.1 en de vraag van ACT-07.3 staat geen kanaal" vervalt voor de twee vragen (rij 25 en 26).

## Niet geraakt

- **B-40, B-33, ASM-85, CAP-38, ACT-07.2:** tijd en cron-taak van het weekmoment blijven.
- **ASM-95:** tekst blijft (alleen de bron verandert).
- **Verzoek van ROL-01:** blijft een start van PRC-02.
- **GOV-06, 07, 10, 11, 15, 17, 18, G-02.1, G-02.8, ASM-33, ASM-98, ASM-110, CAP-20, CAP-37:** dezelfde stappen, vragen en gegevens; alleen het moment verandert. Bij ja op G-07.4 en een onduidelijke volgorde volgt GOV-07 in dezelfde sessie.
- **Zonder treffer of zonder wijziging:** register r.16, r.18, r.20 (geen treffer); register r.98, r.196, r.493-500 en `afbouwlijst-paperclip.md` r.39 (geschiedenis van 0.18 en de afbouw); `communicatiemodel.md` §3 (de stand krijgt geen nieuw gegeven); `overzichten/activiteit-skillmatrix.md` en `capabilities-en-skills.md`.

## Later geraakt: agents en skills (alleen genoemd)

Na akkoord maakt de aanroeper een formeel voorstel (een nieuw PRP), met Carlo's akkoord vóór er iets verandert.
- **`backlog-regie`:** beschrijving (r.3), "Bij het openen" stap 3 inhaalcheck (r.36) en "Klaar als" (r.39), "Dagstart" stap 2 en "Klaar als" (r.44, r.47), "Weekmoment" wie het uitvoert (r.51), stap 3 en de regel over samenvallen (r.54, r.59), "Volgende slice of wens" (start pas na ja of een verzoek, r.61-68).
- **`regie`:** r.10 verwijst alleen naar `backlog-regie`; naar verwachting geen wijziging.
- **Agentdefinities:** naar verwachting geen wijziging; zij starten de doorloop niet.

## Weergaven na akkoord

`processen/PRC-07-ritme.md` en `processen/PRC-02-backlog-vullen.md` (rijen, diagrammen, wijzigingshistorie); `communicatiemodel.md`; `bevindingen.md`; `ORGANISATIE.md`; `overzichten/proces-catalogus.md`, `verantwoordelijkheden.md`, `namen-stappen-en-beslispunten.md`; `eindontwerp.html` (diagrammen, namen, procesgegevens, RACI, invoer en uitvoer, kanalen en overdrachten van PRC-07 en PRC-02).

## Vragen aan Carlo

Vraag 1 t/m 4 samen vormen het akkoord op dit voorstel.

1. Stelt het weekmoment op maandag voortaan alleen de vraag of je de volgende slice nu samen wilt voorbereiden (ontwerp, bouwcontract en backlog)?
   - Het gaat om: nu begint de hoofdsessie dan zelf, en komen de vragen terwijl jij bouwt. Met de vraag beantwoord je ze samen, op een moment dat jij kiest; de slice is wel pas klaar als jij tijd maakt. Loopt er al een voorbereiding, dan komt de vraag niet. Een latere ja telt als jouw verzoek. Slice 1 van een nieuw project begint nog steeds direct na je akkoord op het plan, omdat je dan al in de sessie zit.
   - Advies: ja.
   - Bij nee: het weekmoment begint zelf, zoals nu: de slice komt vanzelf, maar de vragen tijdens het bouwen blijven. Vraag 3 en 4 vervallen dan.
2. Wat doet de dagstart als de lopende slice nog 10 of minder open taken heeft?
   - Het gaat om: op 25 november koos je zelf, tegen het advies in, dat de dagstart bij het openen dan zelf begint. Je opent de sessie meestal om te bouwen, dus juist dan komen de vragen.
   - Keuzes: (1) alleen melden dat de volgende slice klaar is (advies): één regel, maar de slice wacht op jou; (2) dezelfde vraag als het weekmoment, alleen bij ja op vraag 1: niets vergeten, maar bij elk openen een vraag; (3) zelf beginnen, zoals nu: de vragen tijdens het bouwen blijven.
3. Blijft al het werk aan de volgende slice liggen tot jij ja zegt?
   - Het gaat om: Atlas kan alvast ontwerp, bouwcontract en plan maken en zijn vragen bewaren; jouw sessie wordt dan korter. Maar dat werk loopt terwijl jij bouwt, kost rekentijd ook als je daarna iets anders kiest, en valt vaak halverwege toch stil op een vraag.
   - Advies: ja.
   - Bij nee: een vervolgvoorstel voor dat voorwerk.
4. Hoe gaat het bij een gemist weekmoment?
   - Het gaat om: was de sessie maandag 12:00 dicht, dan vraagt de hoofdsessie bij het openen nu "alsnog?", en bij nee bij elk openen opnieuw. Met de vraag uit vraag 1 erbij worden het twee vragen. Loopt er al een voorbereiding, dan meldt ze het alleen.
   - Keuzes: (1) één vraag, "wil je de volgende slice nu samen voorbereiden?", die bij nee pas na de volgende maandag terugkomt (advies): kort, maar die week vraagt niemand het meer; (2) dezelfde vraag, bij nee bij elk openen opnieuw: niets vergeten, maar steeds een vraag als je komt bouwen; (3) twee vragen na elkaar, zoals nu: meer keuze, meer vragen.

## Koppeltabel (alleen voor de controle, niet voor Carlo)

| Vraag | Element |
| --- | --- |
| 1 | ja: deel A en D; B-57; PRC-07 doel (weekmoment), einde, output; ACT-07.1 (met het pad na ja bij G-07.3, knoop A1i); G-07.4; OPEN-54; RACI ACT-07.1; ASM-84 (weekmoment); ASM-93; ASM-95 (bron); PRC-02 aanleiding, afhankelijkheden, r.14, r.111, r.163, r.225; communicatiemodel rij 16, rij 25, §5, §6; bevindingen r.56, r.61, r.18; FND-106; OPEN-31, 38, 40, 41; skillrij `backlog-regie`; ORGANISATIE r.54-56, r.179, B-57; proces-catalogus r.16, r.21, r.34, r.36; verantwoordelijkheden r.139, r.150; namen G-07.4; diagrammen PRC-07. Nee: geen rij; vraag 3 en 4 vervallen. |
| 2 | keuze 1: deel B; B-41, B-42 (register en ORGANISATIE r.91-92); PRC-07 doel (dagstart), r.20, r.60; ACT-07.4; G-07.2 (uitkomsten); ASM-84 (dagstart, samenvallen); ASM-89; ASM-93; PRC-02 r.15, r.95; communicatiemodel K8, rij 17. Keuze 2: variant onder deel B. Keuze 3: deel B vervalt. |
| 3 | optie C; geen rij bij ja |
| 4 | keuze 1: deel C; B-44; ACT-07.3; G-07.3 (vraag, uitkomsten, korte naam); ASM-97 (tekst, korte naam); ASM-104; PRC-07 r.48, r.56, r.61, r.134; communicatiemodel rij 26; verantwoordelijkheden r.141; namen r.25, r.51; ACT-07.1 (pad na ja bij G-07.3). Keuze 2 en 3: varianten onder deel C. |
