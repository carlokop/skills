# Voorstel CHG-215 – Plannen in Loop 1 met Morpheus (tech lead), een eenvoudiger Loop 2

Status: Goedgekeurd (2026-12-17, Carlo) · Versie: 0.9 · Datum: 2026-12-17 · Door: Socrates (AGT-02)
Bouwt op: [voorstel-chg-214.md](voorstel-chg-214.md) v0.11 (Goedgekeurd 2026-12-17). In model 1.0 wordt dit CHG-084 (= dev-loop CHG-215), zoals CHG-083 = CHG-210.

**Legenda:**
- **Agents** (dev-loop-ID's; voor model 1.0 zie ASM-137):
  - AGT-03 Atlas, AGT-08 hoofdsessie;
  - AGT-22 Morpheus (tech lead), tot nu toe task-planner;
  - AGT-31 Trace, AGT-32 backlog-manager;
  - AGT-30/20/21 Neo, Neo-licht, Neo-diep;
  - AGT-34 cloud-Sentinel.
- **Akkoorden en processen:**
  - ROL-01 Carlo; GOV akkoord van Carlo;
  - ACT-02.x en G-02.x: stap en beslispunt in PRC-02 van model 1.0 (Loop 1);
  - ACT-3x.x en XP: stap en beslispunt in de dev-loop (Loop 2);
  - PRC-30 X9..X11: beslispunt in PRC-30; XH1: beslispunt in PRC-25 (§9.0);
  - M1..M5: vast moment met één opdracht aan AGT-32 (§9.5); geen activiteit;
  - ASM aanname, OPEN open vraag.
- **Termen:**
  - item = backlog-item (taak) in Jira; item-ID = eigen nummer zoals `S03-004`, vooraan in de titel;
  - itemconcept = de tekst van een item vóór GOV-18, lokaal in `.devloop/plan-<slice>/` (buiten git);
  - vingerafdruk = sha256 van de goedgekeurde itemtekst zoals die uit Jira terugkomt (ASM-148);
  - graaf = volgorde en afhankelijkheden van taken en slices;
  - hotspot = vaak gedeeld bestand (ASM-139);
  - plan-werkmap = eigen werkmap van Loop 1; planbranch = branch van die werkmap met de plandocumenten van de slice;
  - basis-sha = commit waaruit plan, regels, Sentinel en worktrees lezen (ASM-229, ASM-151);
  - Loop 1-agents = Socrates, Atlas, Morpheus en Trace wanneer ze in Loop 1 werken;
  - testplan = de tabel van `testplan-economy`: deel A (rij per criterium: niveau, case-type) kan zonder code, deel B (actie per rij) niet;
  - `itemplan` = nieuw werkmiddel (§9.4).
- **Verwijzingen:** "CHG-215 vraag n" = vraag n in §14.

## 1. Aanleiding, besluiten en antwoorden
Wens van Carlo (2026-12-17, weergegeven door de hoofdsessie):
1. In Loop 1, bij het maken van de slices en backlog-items, al een graaf maken met de volgorde van de taken en de afhankelijkheden tussen taken en tussen slices.
2. Per backlog-item al in Loop 1: de klassen en methoden die gebouwd moeten worden, de definition of done, een testplan van Trace en het plan van de taakplanner, in het item zelf.
3. Loop 2 wordt eenvoudiger: meerdere agents bouwen tegelijk in de vaste volgorde; wat al in de planning gebeurde, vervalt (zoals de taakgraaf ACT-37.1/37.2, de taakbrief ACT-31.3 en het testplan na de bouw).
4. De controle na de bouw blijft.
5. Uitgangspunten blijven: werken vanuit de hoofdsessie, tot 5 agents tegelijk bouwen of testen.

Uitwerking van wens 3:
- ACT-37.2 vervalt;
- ACT-37.1 blijft, maar alleen als "graaf uit Jira lezen" (§9.1); in 0.9 wordt het ACT-30.11 (§9.0);
- ACT-31.3 blijft alleen voor taken zonder plan uit Loop 1.

Wens van Carlo bij 0.9 (2026-12-17, weergegeven door de hoofdsessie; akkoord op de richting: "ja, laat Socrates dit verwerken als versie 0.9"):
6. PRC-37 splitsen: het klaarzetten van de feature, de taakstroom, en limiet en hervatten.
7. Minder opdrachten aan de backlog-manager per taak, en één Trace-sessie voor testen en toetsen.

Het gedrag van de loop blijft gelijk. De uitwerking staat in §9.0 en §9.5-9.7.

Besluiten van Carlo (2026-12-17):
- **Tech lead**, letterlijk: "een tech lead die verantwoordelijk is voor de takenplanning en het maken van items uit het backlog, eventueel met communicatie over en weer met Atlas, in het bijzonder voor de eerste loop".
- **Naam:** Morpheus, functienaam "Tech lead", korte naam "Morpheus (tech lead)". Met deze naam nam Carlo het advies over om de taakplanner te hernoemen en uit te breiden.
- **Antwoorden op CHG-215 v0.6** (2026-12-17, letterlijk in §14):
  - ja op vragen 1, 6, 7, 8, 9, 11, 12, 13 en 14;
  - nee op vraag 2: Jira is de enige bron, met een vingerafdruk;
  - een afwijkend antwoord op vragen 3, 4, 5 en 10;
  - vraag 15 vervalt;
  - ja op vraag 16, en na opnieuw voorleggen met de gevolgen: "ja, blijft ja";
  - vraag 17: bij een mislukte proef een terugval op itembestanden;
  - vraag 18: een derde keuze "huidige tekst accepteren".

  De verwerking staat in §3a.

Uit het advies van de hoofdsessie, dus geen besluit van Carlo: de grens "geen nieuw publiek contract" (ASM-147; door vraag 14 nu bevestigd) en het model van Morpheus (ASM-264, aanname, wordt getoetst in de proef).

## 2. Kern
| # | Nu (model 1.0 + CHG-214 v0.11) | Straks (CHG-215) |
| --- | --- | --- |
| 1 | Atlas maakt werkpakketten; de hoofdsessie maakt de items (B-30, B-31) | Atlas: model met ontwerpklassediagram, contract, werkpakketten met inhoudelijke afhankelijkheden, sliceplan met afhankelijkheden tussen slices. **Morpheus**: per taak de klassen en methoden uit het klassediagram, bestanden, hotspots, taakplan, extra DoD en subtaken; per slice de graaf en de items (§4) |
| 2 | Overlap en volgorde in Loop 2 (ACT-37.1), Atlas bij twijfel (ACT-37.2) | Vastgelegd in Loop 1. Per taak staat in Jira "afhankelijk van … omdat …"; de koppelingen worden daarvan afgeleid en gecontroleerd. De graaf staat als markdown bij het sliceplan, ter naslag. Serie-hotspots lopen na elkaar; er is geen rangnummer (vragen 3, 12, 13) |
| 3 | Taakbrief per ronde in Loop 2 (ACT-31.3) | Taakplan in Loop 1 (ACT-02.62). In Loop 2 maakt `itemplan brief` de taakbrief uit het item in Jira, na een controle van de vingerafdruk (ACT-37.17). Morpheus schrijft alleen nog brieven voor taken zonder plan (vragen 2, 7) |
| 4 | Testplan helemaal na de bouw | Trace schrijft deel A in Loop 1 alleen in het item in Jira, zonder bestanden of tests. Deel B en de tests komen na de bouw (vraag 5) |
| 5 | Pakketten en afgeleide criteria goedgekeurd per taak bij de start | Goedgekeurd bij GOV-18, samen met een zwaarder bouwmodel (vraag 6) |
| 6 | Inhoud van een item alleen in Jira | Blijft alleen in Jira, nu met een vingerafdruk in het GOV-18-commentaar; de loop bouwt alleen als die klopt (vraag 2). Klopt hij niet, dan kiest Carlo ook "huidige tekst accepteren" (vraag 18). Mislukt de proef, dan een terugval op itembestanden (vraag 17) |
| 7 | Loop 1 schrijft in de repo en vraagt in een vraagdialoog | Tijdens de bouw draait Loop 1 in de loop-sessie (vraag 8) met vragen als bericht (vraag 9). Het plan gaat naar Jira. De plandocumenten staan op een planbranch, die met de feature mee naar de hoofdbranch gaat, zonder plan-PR (vragen 10 en 16) |
| 8 | Planwijziging zonder vaste route terug | Vaste ingang; de featurebranch neemt de bijgewerkte planbranch op; geraakte taken komen vrij zonder nieuwe vraag (vraag 11) |
| 9 | Controle na de bouw | Blijft helemaal (§9.3). Atlas toetst het werk van Morpheus vóór GOV-18 (PRC-03) |
| 10 | PRC-37 bevat het klaarzetten van de feature, de taakstroom, en limiet en hervatten | Drie delen zonder nieuw PRC-nummer: klaarzetten in PRC-30, taakstroom in PRC-37, limiet en hervatten in PRC-25 (§9.0) |
| 11 | Per taak ongeveer 8-10 opdrachten aan AGT-32 en twee starts van Trace | Vaste momenten: per taak 4 opdrachten, of 5 als de uitgestelde merge (M5) een eigen opdracht is; één Trace-sessie; AGT-32 houdt alle werkmiddelen (§9.5-9.7, vragen 19 en 20) |

## 3. Vorm: apart voorstel (CHG-215 vraag 1, ja)
**CHG-215 is een apart voorstel bovenop CHG-214.** Beide worden samen doorgevoerd en in één artifact getoond.
- Wat CHG-215 in Loop 2 wijzigt, staat als rij "na CHG-214 → straks" (§9).
- De rijen van CHG-214 zelf (§4.4, PRC-38) worden pas bij de doorvoer aangepast; CHG-214 blijft tot dan ongewijzigd.
- Valt CHG-214, dan schrijf ik de Loop 2-rijen om naar PRC-31..33 (0.13).

## 3a. Verwerking van de afwijkende antwoorden
| Vraag | Antwoord (kort) | Verwerking |
| --- | --- | --- |
| 2 | Nee: Jira is de enige bron | Er komen geen itembestanden in de repo. Het itemconcept staat tot GOV-18 lokaal in `.devloop/` en gaat daarna naar Jira. ACT-02.61 leest het item terug uit Jira, vergelijkt het met het concept, berekent de vingerafdruk en zet die in het GOV-18-commentaar (ASM-148). In Loop 2 exporteert AGT-32 het item. `itemplan brief` controleert de vingerafdruk; klopt die niet, dan wordt de taak geparkeerd (XP23, ACT-37.17). Conformiteit en design-drift toetsen aan de taakbrief en aan het ontwerp in de repo. De controle op de head-sha vervalt |
| 3 | Per taak in Jira omschrijven waar de taak van afhangt; graaf als markdown bij het sliceplan | In de beschrijving van elke taak staat "Afhankelijk van: <item-ID> – <reden>". Die tekst is leidend, want hij valt onder de vingerafdruk. De koppelingen "wordt geblokkeerd door" worden ervan afgeleid. `itemplan graaf` controleert of tekst en koppelingen gelijk zijn (ACT-02.61, PRC-30 X10). Het graafbestand bij het sliceplan maakt `itemplan graaf` uit de items; het is naslag en ACT-02.54 controleert dat het gelijk is aan de items (ASM-152). Er komt geen rangnummer |
| 4 | Klassen uit het ontwerpklassediagram overnemen; bij nieuwe klassen of methoden alleen de publieke | Morpheus neemt per taak de klassen en methoden over zoals ze in het ontwerpklassediagram van Atlas staan, met een verwijzing. Is er iets nieuws nodig, dan alleen de publieke methoden, en die gaan terug naar Atlas (vraag 14): Atlas zet ze in het diagram vóór GOV-18 (ASM-133). De DoD per item (alleen wat extra is, plus een verwijzing naar CONSTRAINTS.md) blijft een aanname voor de nacontrole |
| 5 | Trace schrijft geen bestanden, alleen een plan in het backlog in Jira | Trace levert deel A in zijn eindbericht. Het gaat mee in het itemconcept en daarna naar Jira. In Loop 1 schrijft hij geen bestanden en geen tests. Na de bouw doet hij deel B en schrijft hij de tests. De bouwer ziet deel A niet (ASM-135, 259) |
| 10 | "Dit kan in jira gezet worden" | Er komt geen plan-PR: het plan zelf staat in Jira. De plandocumenten in de repo (sliceplan met graafbestand, ontwerp, klassediagram, contract, implementatieplan, documenten van Socrates) gaan zo (ASM-151, vraag 16): AGT-12 commit en pusht ze op een planbranch. ACT-30.7 merget die in de nieuwe featurebranch, en met de feature-PR (GOV-42) komen ze op de hoofdbranch. Carlo heeft daar geen extra handeling voor. Nieuw daarin: de documenten komen pas met de feature op de hoofdbranch, en de securityreview van de feature-PR bekijkt ze mee. Dat is vraag 16 |
| 15 | Vervalt | Er is geen plan-PR meer. **Melding:** de plandocumenten die de bouwers lezen, komen via ACT-30.7 in de featurebranch zonder eigen review. Ze worden pas gereviewd in de feature-PR (vraag 16) |
| 16 | Ja; na opnieuw voorleggen met drie gevolgen: ja, blijft ja | ASM-151 blijft. ADR-007 wordt aangevuld: de open vraag van Sentinel over plandocumenten uit de planbranch (r.41) is een bekende melding, die de hoofdsessie niet naar Atlas stuurt (ACT-33.11). Risico's 13 en 14 en §9.3 zijn bijgewerkt |
| 17 | Terugval op itembestanden | Mislukt de proef OPEN-237, dan krijgt Carlo een melding en geldt voor het project de terugval (ASM-153). Morpheus schrijft de inhoud van elk item dan ook als bestand in de plan-werkmap; dat gaat mee op de planbranch. `itemplan brief` leest uit dat bestand op de basis-sha, niet uit Jira. Jira houdt een kopie om te lezen |
| 18 | Ja, een derde keuze | Klopt de vingerafdruk niet (XP23), dan kiest Carlo in het vragenoverzicht tussen planwijziging, stoppen en "huidige tekst accepteren". Hij ziet daarbij het verschil. Na zijn akkoord op die taak zet AGT-12 een nieuwe vingerafdruk (ASM-148) |

## 4. Morpheus (tech lead)
**Naamswijziging** (via deze CHG; de registerconventie krijgt `vorige_namen` ook op agent- en rolrijen, §13):
- dev-loop AGT-22 "task-planner" → "Morpheus", functienaam Tech lead, `vorige_namen: [task-planner]`;
- dev-loop ROL-20 "Taakplanner" → "Tech lead", `vorige_namen: [Taakplanner]`;
- model 1.0: nieuw AGT-11 Morpheus (= dev-loop AGT-22) en ROL-10 Tech lead (= dev-loop ROL-20).

**Taakverdeling** (CHG-215 vraag 14, ja)
| Atlas (ROL-04) | Morpheus (ROL-20, model 1.0 ROL-10) |
| --- | --- |
| domein- en klassemodel met ontwerpklassediagram, database (plan §5), componentontwerp, bouwcontract | per taak: klassen en methoden uit het ontwerpklassediagram, zoals ze daar staan, met verwijzing (vraag 4) |
| sliceplan met de kolom "hangt af van slice" (ACT-01.16, ACT-02.5; bij een slice uit een bestaand plan loopt hij de kolom na in ACT-02.9) | het graafbestand bij het sliceplan (markdown, met `itemplan graaf`) |
| werkpakketten met doel, AC, omvang (ASM-131), frontend vóór backend (ASM-130), Breaking changes en inhoudelijke afhankelijkheden | per taak: verwachte bestanden, hotspots, `gebruikt_door`, taakplan, extra DoD, subtaken (ACT-02.62, per werkpakket) |
| per werkpakket de klassen of modules, als naam met verwijzing | per slice: "afhankelijk van … omdat …" per taak (inhoudelijk van Atlas, plus gedeelde bestanden), "mag parallel met" met reden, de itemconcepten en het epicconcept (ACT-02.11, één run) |
| nieuwe klassen en publieke methoden die Morpheus nodig heeft, in het diagram opnemen | meldt ze aan Atlas, verzint ze niet zelf (ASM-147) |
| testplan van de feature (plan §8) | — |
| toetst het werk van Morpheus vóór GOV-18 (PRC-03, ASM-83) | verwerkt de bevindingen (ACT-03.7) |

**Overleg:** één sessie Morpheus–Atlas per slice, volgens `vragen-en-akkoordrondes` (PRC-04 van model 1.0), met een contextverslag in de plan-werkmap.
- De hoofdsessie bundelt de vragen.
- Atlas antwoordt met `architect-clarification`.
- Een antwoord dat het model wijzigt, gaat via G-02.17 naar ACT-02.9.

**In Loop 2:**
- ACT-31.3, alleen voor taken zonder plan;
- triage van P2/P3 en de hersteltaken;
- het risico van een vraag beoordelen.

**Model** (ASM-264, advies hoofdsessie): Sonnet met hoge inspanning. De proef meet:
- het aantal technische bevindingen van Atlas in PRC-03;
- het aantal conflicten op bestanden die geen hotspot zijn.

**Tools:** Write en Edit alleen in de plan-werkmap en in `.devloop/plan-<slice>/`, Bash alleen voor `itemplan graaf`. Nu heeft hij alleen Read, Grep en Glob.

**Skills:**
- `task-brief` (uitbreiden);
- `task-allocation` (nieuw);
- `risk-triggers`, `review-triage`;
- `vragen-en-akkoordrondes` (uitbreiden).

## 5. Wijziging van goedgekeurd werk
Het akkoord op CHG-215 vervangt deze besluiten en elementen. Bron: de wens, de besluiten en de antwoorden van Carlo (§1, §14).

| Besluit of element | Oud | Nieuw | Via |
| --- | --- | --- | --- |
| B-31 (model 1.0) | Geen aparte tech lead; Atlas doet ook het program design | Morpheus doet de uitwerking per taak en slice; Atlas houdt ontwerp, contract en werkpakketten (§4) | besluit Carlo (tech lead); vraag 14 (verdeling) |
| B-30 (model 1.0) | Hoofdsessie zet werkpakketten om in items; geen orchestrator-agent | Morpheus maakt de items; de hoofdsessie controleert. Er komt nog steeds geen orchestrator-agent | besluit Carlo (Morpheus maakt de items); controle door de hoofdsessie: advies, vraag 14 |
| OPEN-13, FND-018 (model 1.0) | Open: is een aparte agent naast Atlas nodig? | Beantwoord: Morpheus | besluit Carlo |
| B-58, ASM-101, ASM-102 (model 1.0) | Concept, items en subtaken door de hoofdsessie; velden per item | Door Morpheus; de velden worden aangevuld (§8); Jira blijft de enige bron, met een vingerafdruk; een epic per slice blijft | besluit Carlo (uitwerking door Morpheus); vraag 2 (nee) |
| ASM-83 (model 1.0) | Atlas toetst de items bij GOV-18 | Atlas toetst het werk van Morpheus in PRC-03, vóór GOV-18 | vraag 14 |
| B-200 C7, D23, ACT-21.1 (dev-loop); B-59 (model 1.0) | Loop 1 hoeft niet te veranderen | Loop 1 verandert volgens §7 | wens §1 |
| B-202, OPEN-220 (dev-loop); B-60 (model 1.0) | Vragen bij het voorbereiden van een slice in een vraagdialoog | Tijdens de bouw als bericht; de planning wacht | vraag 9 |
| B-29, `buiten_scope` AGT-07, ROL-07 (model 1.0) | Scope tot en met het gevulde backlog; Trace buiten scope | De scope verandert niet, maar Trace, Morpheus en de backlog-manager doen een planstap (ASM-137) | wens §1 (Trace); besluit Carlo (Morpheus); vragen 8 en 16 (backlog-manager) |
| B-200 C26, B-203 C6; ROL-28, CAP-83 (dev-loop) | Geen testplan vóór de bouw | Deel A in Loop 1, alleen in Jira; deel B na de bouw | vraag 5 |
| ASM-229; ADR-008 besluit 2 | Featurebranch van main; basis-sha bij het oppakken | Featurebranch van `origin/<basis>` na een fetch, met de planbranch erin gemerged; de basis-sha is die merge-commit. Na een planwijziging wordt de basis verzet (ACT-30.12) | vragen 11, 16 |
| ADR-008 besluit 1 en 7 | Patronen per project; alleen push van taak- en featurebranches | Ook de planbranch past in het patroon (in de pilot met een nummer) en mag gepusht worden | vraag 16 |
| ADR-008 besluit 3 | De loop werkt in de hoofdworktree (ASM-230) | Loop 1 schrijft nooit in de hoofdworktree | vraag 8 |
| ADR-008 besluit 4.3, 4.4 | Main alleen vóór de feature-PR in de featurebranch, uitgecheckt | ACT-30.12 merget de bijgewerkte planbranch zonder checkout in de featurebranch, volgens besluit 4.3 | vraag 11 |
| ADR-007 besluit 1 en r.41 | Code review op de taak-PR en security review op de feature-PR; een wijziging in ontwerpdocumenten geeft een open vraag | Aangevuld. De plandocumenten zitten in de feature-PR en vallen onder de securityreview; ze komen zonder eigen review in de featurebranch. De open vraag over plandocumenten uit de planbranch is een bekende melding: de hoofdsessie stuurt die niet naar Atlas (ACT-33.11) | vraag 16 |
| ADR-009 (CHG-214, Atlas) | — | Dekt ook: plan-werkmap en weigerregels, planbranch, ACT-30.12, `origin` na een fetch, `PLAN-<slice>`, de vaste momenten van AGT-32 (§9.5) | doorvoer |
| ADR-010 (nieuw, Atlas) | — | Jira enige bron met vingerafdruk; afhankelijkheden als tekst leidend, koppelingen afgeleid; geen rangnummer; serie-hotspots; ACT-37.2 vervalt; `itemplan`; grens met Morpheus | doorvoer |
| ASM-128 (model 1.0) | Concept in `docs/backlog-concept-<slice>.md`, na G-02.16 weg | Concept in `.devloop/plan-<slice>/` (buiten git), na G-02.16 weg | vraag 2 |
| ASM-129, ASM-33, G-02.8 (model 1.0) | Eén doorloop; items na GOV-18 in To Do | Ongewijzigd, met daarbij: hoogstens één plan-werkmap; een planwijziging komt bovenaan de uitbreidingslijst | vragen 8, 11 |
| ASM-80 (model 1.0) | Stand van de keten in bestanden in de klantrepo | Op de planbranch, of in `.devloop/` wanneer er geen plan-werkmap is | vragen 8, 16 |
| ACT-01.16, ACT-02.16 (model 1.0) | Sliceplan met afhankelijkheden; ontwerp-export in de klantrepo | Vaste kolom "hangt af van slice" en een graafbestand; de export staat in de plan-werkmap (ASM-149) | vragen 3, 16 |
| ROL-02 (beide modellen) | Hoofdsessie maakt de items | Morpheus maakt ze; de hoofdsessie controleert (ACT-02.54, 02.61) | besluit Carlo; controle door de hoofdsessie: advies, vraag 14 |
| ROL-04 | Ontwerp en plan met bestanden per werkpakket | Werkpakketten met inhoudelijke afhankelijkheden; houdt het klassediagram bij; toetst Morpheus | vragen 4, 14 |
| ROL-20, AGT-22 | Taakplanner, alleen Loop 2 | Morpheus (tech lead), vooral in Loop 1 (§4) | besluit Carlo |
| ROL-30, AGT-32 | Alleen Loop 2 | Ook in Loop 1: plan-werkmap, planbranch en items in Jira (model 1.0: ROL-11, AGT-12) | vragen 8, 16 |
| CAP-12 (model 1.0), CAP-61 (dev-loop) | Implementatieplanning met bestanden; taakbrief en DoR | Werkpakketten met afhankelijkheden; de uitwerking per taak gaat naar CAP-40; taakbrief alleen voor taken zonder plan | vragen 7, 14 |
| PRC-03, PRC-07 (model 1.0), `communicatiemodel.md`, `ORGANISATIE.md` | Controle vóór de vragen; melding bij openen | Morpheus verwerkt de bevindingen van Atlas (ACT-03.7); de melding noemt wachtende Loop 1-vragen | vraag 14 (ACT-03.7); vraag 9 (melding) |
| Skill `ontwerp-controle` | Implementatieplan met bestanden per werkpakket | Werkpakketten met afhankelijkheden; kolom "hangt af van slice"; graafbestand | doorvoer |
| PRC-30 (register; beschrijving v1.2, goedgekeurd) | "Taken oppakken in Jira"; uitkomst: route naar PRC-31..34, wachten, of "niets te doen" | "Feature oppakken en klaarzetten", korte naam "feature oppakken en klaarzetten". Erbij: basis toetsen, taakgraaf lezen, basis verzetten en vrijgeven na een planwijziging (ACT-30.10..30.13, X9..X11, §9.0). Uitkomst erbij: geldige taakgraaf en start van PRC-37, of epic geparkeerd | wens Carlo 0.9 |
| PRC-25 (register; geen beschrijving) | "Orkestratie toelating en hervatten"; doel "Hervatten, pauzeren en stoppen (toelating: PRC-30, PRC-35)" | "Hervatten, pauzeren en limiet", korte naam "hervatten, pauze en limiet"; doel "Hervatten na een onderbreking, pauzeren voor de limiet en stoppen". Eerste procesbeschrijving (zoals PRC-27 in CHG-214), met ACT-25.1, 25.2, 25.7..25.10, XH1, de werkregels voor limiet-poort en sessielock, en "Onderbreking en dataverlies" (§9.0) | wens Carlo 0.9 |

## 6. Bron van de inhoud en van de graaf
| Gegeven | Eigenaar | Leidend | Kopie of afgeleid |
| --- | --- | --- | --- |
| Model, ontwerpklassediagram, contract, werkpakketten, omvang, testplan van de feature | Atlas | plandocumenten op de planbranch, en daarna in de featurebranch en de hoofdbranch | — |
| Klassen en methoden per taak, verwachte bestanden, hotspots, taakplan, extra DoD, subtaken, "afhankelijk van … omdat …" | Morpheus | de beschrijving van het item in Jira, met de vingerafdruk in het GOV-18-commentaar (vraag 2); bij een mislukte proef het itembestand op de planbranch (vraag 17, ASM-153) | concept in `.devloop/` tot GOV-18; de taakbrief per ronde (ACT-37.17) |
| Testplan deel A | Trace | het item in Jira (vraag 5) | idem |
| Koppelingen "wordt geblokkeerd door" | AGT-12/AGT-32 | afgeleid van de tekst "afhankelijk van" (vraag 3) | `itemplan graaf` controleert of ze gelijk zijn |
| Graafbestand bij het sliceplan (markdown) | Morpheus, met `itemplan graaf` | naslag (vraag 3) | gemaakt uit de items; ACT-02.54 controleert dat het gelijk is |
| Afhankelijkheid tussen slices | Atlas | sliceplan; daarna een koppeling tussen epics | — |
| Volgorde | — | koppelingen en werkregel 6 van PRC-37 | geen rangnummer |

## 7. Loop 1 (model 1.0, PRC-02)
### 7.1 Bestanden, werkmap en planbranch (CHG-215 vragen 2, 10, 16 en 17)
1. **Werkmap maken** (ACT-02.66, AGT-12) na G-02.8 "nee".
   - Dit gebeurt na `git fetch`, zonder poortblok, database of `.env`. Er is hoogstens één plan-werkmap tegelijk.
   - Staat er nog een planbranch die niet op de hoofdbranch staat, dan start de werkmap vanaf de nieuwste daarvan (ASM-151). Anders start hij vanaf `origin/<basis>`.
   - De werkmap heet `.worktrees/plan-<slice>` en staat op de planbranch `plan-<slice>`.
   - Bij een planwijziging exporteert AGT-12 eerst de bestaande items van het epic uit Jira naar `.devloop/plan-<slice>/`. Die export is het uitgangspunt van het concept (§7.4).
2. **Schrijven:**
   - **In de plan-werkmap:** de plandocumenten van Socrates, Atlas en Morpheus, de contextverslagen, het graafbestand, de uitbreidingslijst, de stand van de keten en de ontwerp-export van Carlo (ASM-149). Bij de terugval van vraag 17 komen daar ook de itembestanden (ASM-153).
   - **In `.devloop/plan-<slice>/`, buiten git:** de itemconcepten en het epicconcept.
   - Agents krijgen het absolute pad.
   - In de hoofdworktree schrijft Loop 1 niets; daar gelden weigerregels op `docs/**` en de regelbestanden (ASM-142).
   - Een verzoek dat binnenkomt terwijl er al een doorloop loopt, komt eerst op de uitbreidingslijst in `.devloop/`.
3. **Planbranch vastleggen** (ACT-02.64, AGT-12) direct na GOV-18, vóór de items in Jira komen. Zo bestaat de planbranch al als de loop het epic oppakt.
   - Commit en push van de plandocumenten. Er komt geen pull request, en Carlo hoeft niets te doen.
   - ACT-30.7 merget de planbranch in de featurebranch van de slice. Met de feature-PR (GOV-42) gaan de plandocumenten naar de hoofdbranch (ASM-151).
   - De branchnaam volgt het patroon van de push-hook.
4. **Items in Jira** (ACT-02.60, AGT-12), in planvolgorde, met:
   - de volledige tekst uit het concept, het item-ID in de titel, en per taak "afhankelijk van" in de beschrijving, ook naar een taak in een andere slice;
   - de afgeleide koppelingen, ook tussen epics;
   - de naam van de planbranch op het epic.
5. **Terugleescontrole en vingerafdruk** (ACT-02.61): AGT-12 exporteert alle items van het epic uit Jira, en AGT-08 vergelijkt ze met `itemplan vergelijk` met het concept.
   - Gelijk: AGT-12 zet per item in het GOV-18-commentaar "AC, pakketten en model goedgekeurd <datum> (GOV-18); vingerafdruk <sha256>" (ASM-148).
   - Een verschil gaat terug naar ACT-02.60 voor herstel (G-02.16).
   - G-02.16 controleert ook dat de planbranch gepusht is.
6. **Opruimen** (ACT-02.67, AGT-12) na G-02.16. De werkmap en het concept in `.devloop/` gaan weg. De planbranch blijft staan tot de feature op de hoofdbranch staat (ACT-34.9).
   - Een doorloop zonder backlog (GOV-07 "niets", GOV-08 "stoppen", ASM-150): ACT-02.64 commit en pusht de goedgekeurde documenten, daarna volgt ACT-02.67. De volgende doorloop start vanaf die planbranch, en de documenten gaan mee met de eerstvolgende feature. Volgt er geen doorloop meer, dan noemt de melding bij openen (PRC-07) de open planbranch, en kiest Carlo in het vragenoverzicht: wachten op de volgende slice (standaard), zelf mergen, of verwijderen.
   - Een doorloop die op Carlo wacht, houdt zijn werkmap.
7. **Na het vastleggen** schrijft Loop 1 niets meer in de repo. De afsluiting (ACT-02.17) staat in `.devloop/`.

### 7.2 Loop 1 tijdens de bouw (CHG-215 vragen 8 en 9, ja)
- **Sessie:** Loop 1 draait in de loop-sessie. Elke start van een Loop 1-agent gaat door de limiet-poort, onder de key `PLAN-<slice>` (ook in ACT-25.9).
- **Aantal:** zolang er gebouwd of getest wordt, hoogstens 2 Loop 1-agents tegelijk, dus samen tot 7 agents. Staat de loop stil, dan tot 5 Loop 1-agents. In de zachte stand tellen ze mee voor "één agent tegelijk"; voor N en M niet.
- **Schrijven:** alleen AGT-12/AGT-32 schrijft in Jira en git-refs (ASM-242).
- **Vragen:** vragen van Loop 1 (GOV-06, GOV-17, GOV-18, grill-rondes, PRC-04-vragen aan Carlo) komen als bericht. De planning van die slice wacht (ASM-145). De melding bij openen (PRC-07) en het vragenoverzicht (PRC-38) noemen wachtende Loop 1-vragen.
- **Werkmappen:** ACT-25.1 en ACT-35.8 slaan `plan-*` over.

### 7.3 Stappen
| ID | Stap | Wie (model 1.0) | Nu | Straks |
| --- | --- | --- | --- | --- |
| ACT-01.16 (PRC-01) | Voorlopig sliceplan opstellen | AGT-03 | slices met afhankelijkheden | vaste kolom "hangt af van slice" |
| G-02.8 | Loopt er al een doorloop? | ROL-02 | nee → ACT-02.1 | nee → ACT-02.66, dan ACT-02.1; ja → bovenaan de uitbreidingslijst (`.devloop/`) |
| **ACT-02.66** (nieuw) | Plan-werkmap maken | AGT-12 | — | §7.1 punt 1 |
| ACT-02.5 | Sliceplan bijwerken (wens) | AGT-03 | slices, volgorde | erbij: kolom "hangt af van slice" |
| ACT-02.16 | Pagina's ontwerpen | ROL-01 | export in de klantrepo | export in de plan-werkmap (ASM-149) |
| ACT-02.9 | Implementatieplan opstellen | AGT-03 | werkpakketten met bestanden, afhankelijkheden, AC; klassen per laag | werkpakketten met inhoudelijke afhankelijkheden en klassen per werkpakket; het ontwerpklassediagram is volledig voor de slice (ASM-133); kolom "hangt af van slice" nagelopen |
| G-02.15 | Jira-project bekend? | AGT-08 | ja → ACT-02.11 | ja → ACT-02.62 |
| **ACT-02.62** (nieuw) | Taken uitwerken | AGT-11 Morpheus, per werkpakket (aantal §7.2) | — | per taak: klassen en methoden uit het klassediagram zoals daar; verwachte bestanden; hotspots; `gebruikt_door`; `database` (verwijzing naar plan §5); taakplan; extra DoD; subtaken (ASM-133, 134, 139). Vragen aan Atlas in de sessie. Een nieuwe klasse of methode, of een taak die te groot is → ACT-02.9 (Atlas neemt hem op in het diagram) |
| **ACT-02.63** (nieuw) | Testplan deel A opstellen | AGT-07 Trace, één run per slice na alle ACT-02.62 | — | per criterium niveau en case-type, in zijn eindbericht; geen bestanden of tests (ASM-135) |
| ACT-02.11 | Backlog-items maken | **AGT-11 Morpheus**, één run per slice (was AGT-08) | concept in `docs/backlog-concept-<slice>.md` | itemconcepten en epicconcept in `.devloop/plan-<slice>/`, met "afhankelijk van … omdat …" en deel A letterlijk; bij de terugval van vraag 17 ook als itembestand in de plan-werkmap (ASM-153); graafbestand bij het sliceplan (`itemplan graaf`); AGT-08 werkt de uitbreidingslijst bij |
| ACT-02.54 | Backlog gereed controleren | AGT-08 | velden, één taak per werkpakket, subtaken, paginataken | erbij, met `itemplan` op de concepten van het hele epic (ook bij een planwijziging): graaf geldig en gelijk aan het graafbestand; elke sectie aanwezig; elk item onder de tekengrens van Jira; machineleesbaar; binnen de allowlists van `task-brief`; elk criterium heeft een testrij; pakketten, afgeleide criteria en model boven de grens gemarkeerd voor GOV-18 |
| **G-02.17** (nieuw) | Backlog gereed? | AGT-08 | — | ja → PRC-03; velden, concept of graaf → ACT-02.11; taakplan of hotspots → ACT-02.62 (geraakte taken); item boven de tekengrens van Jira → ACT-02.62 (verwijzingen naar het model in plaats van overgenomen tekst), en blijft het te groot, dan ACT-02.9 (taak opsplitsen); testplan → ACT-02.63; contract, model of te groot → ACT-02.9 (ASM-144). Na 2 rondes zonder resultaat → GOV-08 via ACT-04.53 |
| PRC-03 vóór GOV-18 | Controle | AGT-03 (tweede lezer, ASM-83) | Atlas toetst de items | Atlas toetst de concepten tegen model, klassediagram, contract en werkpakketten; Morpheus verwerkt (ACT-03.7) met de routes van G-02.17 |
| GOV-18 | Akkoord backlog per slice | ROL-01 | vragen | erbij: pakketten, afgeleide criteria en model boven de grens (ASM-136), als bericht tijdens de bouw. Afgekeurd (PRC-05): routes van G-02.17 |
| **ACT-02.64** (nieuw) | Planbranch vastleggen | AGT-12 | — | §7.1 punt 3; direct na GOV-18, vóór ACT-02.60 |
| ACT-02.60 | Backlog-items in Jira zetten | **AGT-12** (was AGT-08) | epic, taken, subtaken, koppelingen | §7.1 punt 4 |
| ACT-02.61 | Backlog in Jira controleren | AGT-08 | items, velden, koppelingen | §7.1 punt 5, over het hele epic: terugleescontrole, vingerafdruk, en tekst "afhankelijk van" gelijk aan de koppelingen (`itemplan graaf`) |
| G-02.16 | Backlog compleet in Jira? | ROL-02 | ja → concept weg, ACT-02.17 | ook: planbranch gepusht. ja → ACT-02.67, ACT-02.17; bij een planwijziging daarna naar Loop 2 (ACT-30.12 of ACT-30.13) |
| ACT-02.65 | — | — | — | **vervallen** (geen plan-PR, vraag 10); nummer niet hergebruiken |
| **ACT-02.67** (nieuw) | Plan-werkmap opruimen | AGT-12 | — | §7.1 punt 6 |
| ACT-02.17 | Uitbreidingslijst en stand bijwerken | AGT-08 | in de repo | de uitbreidingslijst al op de planbranch; de afsluiting in `.devloop/` |

### 7.4 Ingang planwijziging (CHG-215 vraag 11, ja)
- **Trigger:** Carlo kiest in het vragenoverzicht (PRC-38) "planwijziging via Loop 1" voor een geparkeerde taak of een geparkeerd epic. Redenen kunnen zijn:
  - een ongeldige graaf (PRC-30 X10) of een vingerafdruk die niet klopt (XP23; daar zijn ook de keuzes "huidige tekst accepteren" en stoppen, vraag 18);
  - een planbranch die ontbreekt of een conflict geeft bij ACT-30.7;
  - een grote afwijking (XP13);
  - een signatuur die een ander epic gebruikt (ACT-32.4);
  - een taak die niet in één sessie past (ACT-37.12);
  - een planafwijking (GOV-38).
- **G-02.8:** loopt er al een doorloop, dan komt de planwijziging bovenaan de lijst en start ze direct daarna.
- **Stappen:**
  - ACT-02.66 (vanaf de planbranch van het epic), met de export van de bestaande items van het epic uit Jira naar `.devloop/plan-<slice>/` als uitgangspunt van het concept;
  - ACT-02.9 alleen als model, contract of werkpakketten veranderen, met eerst de vragen van GOV-06 (ASM-144);
  - ACT-02.62 alleen voor geraakte taken;
  - ACT-02.63 alleen als criteria veranderen;
  - ACT-02.11, ACT-02.54 (over het hele epic), G-02.17, PRC-03;
  - GOV-18 alleen voor de geraakte items;
  - ACT-02.64 (ook in een volgende open planbranch, ASM-151), ACT-02.60 (bijwerken), ACT-02.61 (over het hele epic, nieuwe vingerafdrukken voor de geraakte items), G-02.16, ACT-02.67.
- **Wat er verandert:**
  - alleen taken in To Do, geparkeerd of gestopt;
  - nieuwe taken;
  - een geraakt item dat al gemerged is, wordt een nieuwe taak "wijziging van <key>".
- **Bij nee op vraag 8 of 16:** de planwijziging wacht tot de loop stilstaat. Carlo antwoordde op beide ja, dus deze route geldt niet.
- **Daarna in Loop 2:**
  - Staan er nieuwe commits op de planbranch, dan volgt ACT-30.12 (basis verzetten). Anders direct ACT-30.13.
  - Daarna ACT-30.11 (§9.1, ASM-260).

### 7.5 Diagram (alleen het geraakte deel)
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G06{{"GOV-06 Akkoord bouwcontract per slice"}}
    G18{{"GOV-18 Akkoord backlog per slice (bericht)"}}
    G08{{"GOV-08 Escalatie"}}
  end
  subgraph atlas["AGT-03 Atlas"]
    A116["ACT-01.16 / ACT-02.5 Sliceplan (hangt af van slice)"]
    A9["ACT-02.9 Implementatieplan en klassediagram"]
    P03["PRC-03 Toets van het werk van Morpheus"]
  end
  subgraph mor["AGT-11 Morpheus, tech lead"]
    A62["ACT-02.62 Taken uitwerken (per werkpakket)"]
    A11["ACT-02.11 Itemconcepten, afhankelijkheden en graafbestand (één run per slice)"]
    A37["ACT-03.7 Bevindingen verwerken"]
  end
  subgraph trace["AGT-07 Trace (één run per slice, geen bestanden)"]
    A63["ACT-02.63 Testplan deel A opstellen"]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    G8{"G-02.8 loopt er al een doorloop?"}
    A53["ACT-02.53 Vaste controles uitvoeren"]
    G11{"G-02.11 slagen de vaste controles?"}
    G15{"G-02.15 Jira-project bekend?"}
    A54["ACT-02.54 Backlog gereed controleren (itemplan)"]
    G17{"G-02.17 backlog gereed?"}
    A61["ACT-02.61 Terugleescontrole en vingerafdruk (itemplan)"]
    G16{"G-02.16 backlog compleet in Jira?"}
    A17["ACT-02.17 Afsluiten in .devloop/"]
  end
  subgraph bm["AGT-12 Backlog-manager"]
    A66["ACT-02.66 Plan-werkmap maken (planbranch)"]
    A60["ACT-02.60 Backlog-items in Jira zetten"]
    A64["ACT-02.64 Planbranch vastleggen (geen PR)"]
    A67["ACT-02.67 Plan-werkmap opruimen"]
  end
  S(["Verzoek, signaal ACT-30.8 of planwijziging (PRC-38)"]) --> G8
  G8 -->|"nee"| A66
  G8 -.->|"ja: bovenaan de uitbreidingslijst"| E0(["Wacht op de lopende doorloop"])
  A66 -.->|"ACT-02.1 tot en met bouwcontract (ongewijzigd); sliceplan uit ACT-01.16 of ACT-02.5"| A116
  A116 -.-> A9
  A9 --> G06 --> A53 --> G11
  G11 -->|"ja"| G15
  G11 -.->|"werkpakket faalt"| A9
  G15 -->|"ja"| A62
  A62 <-.->|"sessie per slice, vragen gebundeld"| A9
  A62 -->|"alle werkpakketten klaar"| A63 --> A11 --> A54 --> G17
  A62 -.->|"nieuwe klasse of methode, of te groot"| A9
  G17 -->|"ja"| P03
  G17 -.->|"velden, concept of graaf"| A11
  G17 -.->|"taakplan of hotspots"| A62
  G17 -.->|"testplan"| A63
  G17 -.->|"contract, model of te groot"| A9
  G17 -->|"2 rondes zonder resultaat"| G08
  P03 -->|"geen bevindingen"| G18
  P03 -.->|"bevindingen"| A37
  A37 -.->|"routes zoals G-02.17"| G17
  G18 -->|"akkoord"| A64 --> A60 --> A61 --> G16
  G18 -.->|"afgekeurd: routes zoals G-02.17"| G17
  G16 -.->|"nee: herstel"| A60
  G16 -->|"ja, ook planbranch gepusht"| A67 --> A17 --> E(["Backlog gereed in Jira; planbranch klaar voor ACT-30.7"])
  A67 -->|"planwijziging"| E2(["Loop 2: ACT-30.12 of ACT-30.13 (PRC-30)"])
```
De afkeuring bij GOV-18 en de bevindingen van PRC-03 staan als één pijl; de routes per soort staan in §7.3. Na een terugroute naar ACT-02.9 volgt ACT-02.53. Veranderen het model, de database, het componentontwerp of de werkpakketten, dan volgen ook de vragen van GOV-06 (ASM-144).

## 8. Backlog-item in Jira (modelinhoud)
Het item in Jira is de enige bron (vraag 2). Bij de terugval van vraag 17 is het itembestand op de planbranch de bron, en is Jira een kopie (ASM-153). Ontwerp en taakplan zijn machineleesbaar, zodat `itemplan` ze kan controleren en overnemen. Het formaat is een eis voor de doorvoer (§13).

| Sectie | Eigenaar | Inhoud |
| --- | --- | --- |
| Kop | Morpheus | item-ID in de titel; velden van ASM-102 (slice, werkpakket met pad, paginabrief en paginatype, AC-ID's, opruimen vanaf, lees eerst) |
| Afhankelijk van | Atlas (inhoudelijk), Morpheus (gedeelde bestanden) | per voorganger: "Afhankelijk van: <item-ID> – <reden>"; "mag parallel met" met reden; nooit parallel bij een serie-hotspot (vraag 3) |
| Ontwerp | Morpheus, uit het ontwerpklassediagram | klassen en methoden zoals in het diagram, met verwijzing; nieuwe alleen met publieke methoden, eerst door Atlas opgenomen (vraag 4); `gebruikt_door`; verwachte bestanden; hotspots; `database` (verwijzing naar plan §5); contract |
| Taakplan | Morpheus | velden van `task-brief` zonder rondegegevens en zonder omvang; doel, criteria (afgeleide gemarkeerd), buiten scope, open vragen (leeg) |
| DoD | Morpheus | alleen wat extra is, plus een verwijzing naar CONSTRAINTS.md (aanname, ASM-133) |
| Testplan deel A | Trace | per criterium: AC-id, niveau, case-type (vraag 5) |
| Subtaken | Morpheus | lijst of "geen" |

Niet in het item: rondegegevens. De goedkeuring en de vingerafdruk staan in het GOV-18-commentaar (ACT-02.61).

## 9. Loop 2 (op de tekst van CHG-214)
### 9.0 Indeling: PRC-37 in drie delen (wens Carlo bij 0.9)
PRC-37 bevat nu drie soorten werk. Ze worden gesplitst zonder nieuw PRC-nummer. Routes en uitgangen blijven gelijk.

| Deel | Proces | Inhoud |
| --- | --- | --- |
| A. Feature klaarzetten | PRC-30, hernoemd "Feature oppakken en klaarzetten" | ACT-30.1..30.9 (ongewijzigd), ACT-30.10..30.13, X9..X11 |
| B. Parallelle taakstroom | PRC-37 | ACT-37.3..37.13, ACT-37.17; XP3..XP19, XP20, XP23; de stappen van PRC-31..33 in de baan; de integratiegates (ACT-37.11, XP16) |
| C. Limiet en hervatten | PRC-25, hernoemd "Hervatten, pauzeren en limiet"; eerste procesbeschrijving | ACT-25.1, 25.2, 25.7, 25.8 (bestaand), ACT-25.9, 25.10, XH1; werkregels 8 (limiet-poort) en 11 (sessielock), uitzondering 5 (limiet) en "Onderbreking en dataverlies" uit PRC-37. De werkregels van PRC-37 worden niet hernummerd: 8 en 11 blijven staan als "verplaatst naar PRC-25" |

**ID's** (`bpmn-conventies`: een ACT-ID is proces.volgnummer; een ID wordt nooit hergebruikt). Een verplaatste stap krijgt een nieuw ID in zijn proces. Het oude ID komt als `was` in het register en wordt niet hergebruikt. PRC-30 X5 wordt niet gebruikt (onbekende herkomst).

| Oud | Nieuw | Naam |
| --- | --- | --- |
| ACT-37.15 | ACT-30.10 | Basis van de featurebranch toetsen |
| XP0 | PRC-30 X9 | Basis groen? |
| ACT-37.1 | ACT-30.11 | Taakgraaf uit Jira lezen |
| XP22 (CHG-215) | PRC-30 X10 | Graaf geldig? |
| ACT-37.18 (CHG-215) | ACT-30.12 | Basis van de featurebranch verzetten |
| XP24 (CHG-215) | PRC-30 X11 | Integratie na het verzetten groen? |
| ACT-37.19 (CHG-215) | ACT-30.13 | Vrijgeven na planwijziging |
| ACT-37.16 | ACT-25.9 | Labels na een onderbreking gelijktrekken |
| ACT-37.14 | ACT-25.10 | Pauzeren voor de limiet en hervatten |
| XP21 | PRC-25 XH1 | Weeklimiet met reset na meer dan 24 uur? |

**XP20 blijft in PRC-37.** Het is een poort in de taakstroom: bij "zacht" wacht de stap en gaat hij terug naar ACT-37.3. XP6 doet hetzelfde voor de test en blijft ook in PRC-37. Alleen de uitkomst "hard" roept PRC-25 aan (ACT-25.10).

**Koppelingen tussen de delen:**
- PRC-30 → PRC-37: ACT-30.7 → X4 → ACT-30.10 → X9 → ACT-30.11 → X10 "ja" → ACT-37.3.
- X4 na ACT-30.7: "ja" → ACT-30.8 (parallel) en ACT-30.10; "nee" → ACT-30.10. Dit dicht een gat in CHG-214: daar staat alleen "ACT-30.7: daarna ACT-37.15", en X4 "nee" ging naar ACT-30.5.
- ACT-30.5 (CHG-214):
  - regel 6: "andere taken → PRC-37 vanaf ACT-37.1" wordt "→ ACT-30.11, daarna PRC-37";
  - nieuw, zodat een onderbroken klaarzetstap wordt hervat: "featurebranch-sha gelijk aan de basis-sha en geen basisuitslag → ACT-30.10"; "`vrijgave open` en de head van de planbranch staat niet in de featurebranch → ACT-30.12".
- PRC-37 → PRC-30:
  - een nieuwe herstel- of antwoordtaak (ACT-33.7, ACT-34.4, ACT-38.4) en een vrijgave (ACT-38.5) gaan naar ACT-30.11;
  - ACT-30.12 roept ACT-37.11 (gates op de featurebranch) aan, met vervolg X11 in plaats van XP16;
  - XP16 groen terwijl "vrijgave open" staat → ACT-30.13.
- PRC-37 → PRC-25: XP20 en XP6 "hard" en `LIMIET-HARD` (werkregel 8) → ACT-25.10; ACT-37.8 draait vóór stilstand ACT-25.9.
- PRC-25 ↔ PRC-30: ACT-30.5 begint altijd met ACT-25.9, zoals in CHG-214 met ACT-37.16. Een nieuwe sessie: ACT-25.1 → ACT-30.5. Dezelfde sessie (`autoContinueAtUsageLimit`, de geplande taak van ACT-25.10): direct ACT-30.5.
- XH1: "nee" → geplande hervatting (ACT-30.5, dat begint met ACT-25.9); "ja" → ACT-25.7.

**Verwijzingen elders**, bij de doorvoer vervangen volgens de tabel:
- CHG-214: §2a punt 7, §3, §4.1 (rijen PRC-37, ACT-37.1..37.16, ASM-244, ASM-252, ASM-253), §4.2 (ACT-25.1, 25.7, 30.5, 30.6, 30.7), §5 punt 8, §6 punt 7 ("hervatten (ACT-37.16)" → ACT-25.9);
- CHG-214 §4.4: de rijen "limiet hard", "tweede loop-sessie" en "weigering zonder code" krijgen proces PRC-25; "basis rood" (nu bij PRC-34) krijgt PRC-30;
- PRC-27 r.96: "PRC-37 werkregel 8" → "PRC-25 werkregel 8";
- PRC-38: r.24 ("gaan naar PRC-37") en het diagram r.137 → ACT-30.11; ACT-38.4 (vervolg ACT-30.11); de vervolgtabel (ACT-37.1 → ACT-30.11; XP0 en ACT-37.15 → PRC-30 X9 en ACT-30.10);
- de beschrijving van PRC-37:
  - eindconditie r.11 (ACT-37.14 → ACT-25.10), start, relaties;
  - werkregels 1, 3, 4 (de gate-runner bij ACT-37.15 → ACT-30.10), 8 en 11;
  - uitzondering 1 (overlap: ACT-37.1 → ACT-30.11, zonder Atlas bij twijfel; XP1 en XP2 vervallen);
  - onderbreking en dataverlies, de tabellen en het diagram.

### 9.1 Wat vervalt, krimpt of erbij komt
| ID | Na CHG-214 | Straks |
| --- | --- | --- |
| ACT-30.7 | Featurebranch van main; basis-sha in het epic | featurebranch van `origin/<basis>` na een fetch, en de planbranch van het epic erin gemerged; de basis-sha is die merge-commit (ASM-151). Ontbreekt de planbranch of geeft de merge een conflict, dan wordt het epic geparkeerd met een harde vraag. Keuzes in PRC-38: opnieuw (AGT-12 pusht de planbranch opnieuw, of een conflict wordt opgelost zoals bij ACT-34.10), planwijziging via Loop 1, of stoppen |
| ACT-30.10 (was ACT-37.15) | Basis van de featurebranch toetsen (PRC-37) | ongewijzigd, nu in PRC-30; vervolg X9 (was XP0, ongewijzigd: groen → ACT-30.11) |
| **ACT-30.11** (was ACT-37.1) | Taakgraaf bepalen, met oordeel van Atlas | **Taakgraaf uit Jira lezen**, in PRC-30. AGT-32 exporteert de koppelingen, de beschrijvingen en de statussen naar `.devloop/<epic>/graaf.json`; AGT-08 leest Jira niet zelf. Daarna wordt `wacht-op-voorganger` gezet of weggehaald. Er komt geen nieuwe afhankelijkheid bij, behalve bij een herstel- of antwoordtaak: een koppeling naar haar brontaak zolang die niet gemerged is (ASM-257). Start ook na ACT-38.5 en ACT-30.13. Vervolg X10 |
| ACT-37.2, XP1, XP2 | Atlas beoordeelt overlap bij twijfel | **vervallen** (vraag 12); nummers niet hergebruiken |
| **PRC-30 X10** (nieuw) | — | Graaf geldig volgens `itemplan graaf`: geen kring, voorgangers bestaan, de tekst "afhankelijk van" gelijk aan de koppelingen (ASM-261)? ja → ACT-37.3 (PRC-37); nee → epic naar ACT-37.7, reden "graaf ongeldig" |
| PRC-38 en CHG-214 §4.4 | rijen over XP2 | Wordt: "graaf ongeldig (PRC-30 X10)", met de keuzes planwijziging (§7.4) of stoppen; "vingerafdruk klopt niet (XP23)", met de keuzes planwijziging, stoppen of "huidige tekst accepteren" (vraag 18: Carlo ziet het verschil; na zijn akkoord op die taak zet AGT-12 een nieuwe vingerafdruk in een commentaar en volgt de vrijgave via ACT-38.5). Erbij: "planbranch ontbreekt of conflict (ACT-30.7)", met de keuzes van ACT-30.7; een open planbranch zonder feature (§7.1 punt 6); wachtende Loop 1-vragen (GOV-49); "basis verzetten twee keer mislukt", met de keuzes opnieuw of feature stoppen |
| ACT-31.3 | Elke bouwronde | **alleen voor een taak zonder plan uit Loop 1** (herstel- of antwoordtaak, item van vóór CHG-215), door Morpheus (vraag 7) |
| **XP23** (nieuw) | — | Item met plan en geldige bron? Plan en vingerafdruk klopt (bij de terugval van vraag 17: het itembestand staat op de basis-sha) → ACT-37.17. Plan maar vingerafdruk ontbreekt of klopt niet (bij de terugval: itembestand ontbreekt) → ACT-37.7 met een harde vraag, zonder terugval; in PRC-38 de drie keuzes van vraag 18. Geen plan → ACT-31.3. In PRC-37 gaan de pijlen naar ACT-31.3 voortaan naar XP23: XP4 bouwronde, PRC-27 "aanbevolen keuze" na XP5, XP8 nee, XP9 rood. XP7 "aanbevolen keuze" blijft naar ACT-31.5 gaan |
| **ACT-37.17** (nieuw) | — | **Taakbrief uit het item maken** (AGT-08 met `itemplan brief`, geen agent). AGT-32 exporteert de beschrijving van het item naar `.devloop/<epic>/<taak>/item.md`, in de opdracht van M1 (§9.5). `itemplan brief` berekent de vingerafdruk, vergelijkt die met de laatste geldige vingerafdruk (GOV-18-commentaar, of een nieuwe na vraag 18) en maakt dan de taakbrief. Bij de terugval van vraag 17 leest het in plaats daarvan het itembestand op de basis-sha (ASM-153). De taakbrief is letterlijk, zonder deel A voor de bouwer (ASM-259). Erbij: task_id, feature, ronde, carry-over, vanaf ronde 2 de bevindingen en de variant (ACT-31.10, "derde ronde Neo-diep"), en de goedkeuring (ASM-256). Vervolg XP5 |
| XP5 | Taakbrief bouwbaar? | erbij: afgeleide criteria, pakketten of een model boven de grens zonder goedkeuring in het GOV-18-commentaar → harde vraag (PRC-27, ACT-27.8) |
| ACT-31.4 (Ready-poort, "Vraag via vragenstroom") | Carlo keurt per taak goed | alleen nog voor taken zonder plan (vraag 6) |
| ACT-32.2 | Testplan na de bouw (A en B), tests | deel A uit de taakbrief van Trace (ACT-37.17); deel B na het lezen van de code; daarna tests schrijven en draaien (ASM-258). In dezelfde Trace-sessie als ACT-32.4 (§9.6) |
| ACT-32.4 | Toetsen aan taakbrief en plan | toetst aan de taakbrief (uit het item met een geldige vingerafdruk) en aan de plandocumenten op de basis-sha (klassediagram, plan). Erbij: klassen, hotspots en extra DoD. Een geraakte hotspot buiten het veld is een afwijking. DoD-punten die een gate zijn, toetst de gate-runner. Een afwijking in een signatuur met `gebruikt_door` noemt de opvolgers; gebruikt een ander epic die signatuur, dan is het een planwijziging van dat epic (ASM-262). Dezelfde Trace als ACT-32.2, hervat met SendMessage (§9.6) |
| ACT-31.7, 32.1, 32.6, 32.7, 33.9, 33.10, 33.13, 33.15, 33.17, 33.19, 37.4, 37.5, 37.10, 37.11 (deel AGT-32) | elk een eigen opdracht aan AGT-32 | gebundeld in de vaste momenten M1..M5 (§9.5); de stappen zelf veranderen niet |
| OPEN-234 (CHG-214) | 15 proefpunten; 16 en 17 vervallen | erbij punt 18: SendMessage hervat een afgeronde Trace met haar context, ook na een compactie van AGT-08, na `autoContinueAtUsageLimit` en na een wachttijd in zacht; de teller van de limiet-poort klopt daarbij (§9.6) |
| ACT-32.5, XP13 | aanvaardbaar, code terug, grote afwijking | "aanvaardbaar" alleen als geen opvolger op de signatuur steunt; anders code terug, of een grote afwijking → ACT-37.7 en planwijziging |
| Design-drift (PRC-33, PRC-34) | toetst aan het plan in de repo | ongewijzigd: toetst aan het ontwerp op de basis-sha. Het item in Jira hoort niet bij de norm. Een open vraag van Sentinel over plandocumenten uit de planbranch (ADR-007 r.41) is een bekende melding: ACT-33.11 stuurt die niet naar Atlas (vraag 16) |
| **ACT-30.12** (nieuw, PRC-30) | — | **Basis van de featurebranch verzetten** (AGT-32, na een planwijziging met nieuwe commits op de planbranch; stappen hieronder). Uitkomsten: gemerged en gepusht → ACT-37.11; conflict, eerste keer → oplossen zoals bij ACT-34.10/34.2, daarna ACT-37.11; tweede mislukking (§13) → epic naar ACT-37.7 met de keuzes opnieuw of feature stoppen. AGT-32 zet het merkteken "vrijgave open" op het epic |
| **PRC-30 X11** (nieuw) | — | Integratie na het verzetten groen? groen → ACT-30.13; rood of storing → de route van XP16 (hersteltaak of parkeren), en het merkteken blijft staan |
| XP16 | groen → ACT-33.13 | erbij: groen terwijl "vrijgave open" staat → ACT-30.13 in plaats van ACT-33.13, ook na een storing. Er wordt nooit gebouwd op een rode basis |
| **ACT-30.13** (nieuw, PRC-30) | — | **Vrijgeven na planwijziging** (AGT-32, op grond van GOV-18, zonder nieuwe vraag): nieuwe taken In Progress met label `devloop` (zoals ACT-30.6); geraakte geparkeerde taken vrij via ACT-38.5; merkteken weg. Vervolg ACT-30.11 |
| ACT-35.2 | Onafhankelijkheid via koppelingen en verwachte bestanden | input erbij: koppeling tussen epics en de serie-hotspots van beide epics; ACT-35.3 blijft bij twijfel |
| ACT-25.1, ACT-35.8 | Werkmappen controleren | `plan-*` overslaan |
| ACT-25.9 (was ACT-37.16), werkregel 8 (nu in PRC-25) | Labels gelijktrekken; elke agentstart door de poort | key `PLAN-<slice>` (zonder labels) voor Loop 1-starts; werkregel 8 zonder "Atlas bij ACT-37.2" en met de Loop 1-starts |
| PRC-31 | pijlen naar ACT-31.3 van ACT-31.2, ACT-31.4, X10, X3 en GOV-37 | nieuw **X14** (zelfde vraag als XP23) vóór ACT-31.3 |

**Stappen van ACT-30.12** (ASM-260):
1. Wachten op de uitslag van de vorige ACT-37.11. Er mag geen featureworktree uitgecheckt staan (ADR-008 besluit 4.3); anders wachten zoals bij XP15. Taak-merges wachten tot het einde.
2. AGT-32 doet `git fetch` en merget `origin/plan-<slice>` zonder checkout in de featurebranch (`taak-merge` met een remote-ref als bron).
3. Bij een conflict maakt AGT-32 een featureworktree, Neo herhaalt de merge en lost het conflict op, en AGT-32 pusht en geeft de worktree vrij. Er komt geen hersteltaak-PR.
4. De integratieworktree wordt verzet, er wordt opnieuw geïnstalleerd, ACT-37.11 draait, en de uitslag gaat naar PRC-30 X11.
5. De nieuwe basis-sha gaat pas na een gelukte push op het epic.
6. Tot ACT-30.13 staat "vrijgave open" op het epic. Geen taak start op de nieuwe basis zolang de integratie niet groen is. De enige uitzondering is de hersteltaak van de integratiegates (ACT-34.4): die moet juist op de rode basis starten om hem te herstellen.

### 9.2 Diagrammen (alleen het geraakte deel)
**9.2a PRC-30 Feature oppakken en klaarzetten (deel A)**
```mermaid
flowchart TB
  subgraph hs["AGT-08 Hoofdsessie"]
    A3010["ACT-30.10 Basis van de featurebranch toetsen (installatie, gate-runner)"]
    X9{"X9 basis groen?"}
    A3011["ACT-30.11 Taakgraaf uit Jira lezen"]
    X10{"X10 graaf geldig? (itemplan graaf)"}
    X11{"X11 integratie na verzetten groen?"}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A307["ACT-30.7 Featurebranch maken en planbranch mergen"]
    X4{"X4 laatste epic in To Do?"}
    A3012["ACT-30.12 Basis van de featurebranch verzetten (planbranch)"]
    A3013["ACT-30.13 Vrijgeven na planwijziging"]
  end
  subgraph neo["AGT-30 Neo (alleen bij een conflict)"]
    MC["Mergeconflict met de planbranch oplossen (zoals ACT-34.10)"]
  end
  S0(["Epic op In Progress (ACT-30.6)"]) --> A307
  A307 -->|"planbranch gemerged"| X4
  A307 -->|"planbranch ontbreekt of conflict: epic"| AP(["ACT-37.7 Parkeren (PRC-37)"])
  X4 -->|"ja: ook ACT-30.8 (Loop 1)"| A3010
  X4 -->|"nee"| A3010
  A3010 --> X9
  X9 -->|"groen"| A3011
  X9 -.->|"storing, eerste keer"| A3010
  X9 -->|"rood, exit 2 of tweede storing: epic"| AP
  S2(["Herstel- of antwoordtaak (ACT-33.7, 34.4, 38.4), vrijgave (ACT-38.5), ACT-30.5 regel 6"]) --> A3011
  A3011 --> X10
  X10 -->|"ja"| E37(["PRC-37 ACT-37.3 Plek en volgende taak kiezen"])
  X10 -->|"nee: graaf ongeldig, epic"| AP
  S3(["Planwijziging klaar in Jira (G-02.16 ja)"]) -->|"nieuwe commits op de planbranch"| A3012
  S3 -->|"alleen items gewijzigd"| A3013
  A3012 -->|"gemerged en gepusht"| G11(["ACT-37.11 Gates op de featurebranch (PRC-37)"])
  A3012 -.->|"conflict, eerste keer"| MC --> G11
  A3012 -->|"tweede mislukking: epic"| AP
  G11 --> X11
  X11 -->|"groen"| A3013 --> A3011
  X11 -.->|"rood of storing: route XP16; groen daarna → ACT-30.13"| R16(["PRC-37 XP16 (vrijgave open)"])
  R16 -.->|"groen"| A3013
```
"Rood of storing" volgt de route van XP16 (hersteltaak of parkeren); in het diagram is dat één knoop. ACT-30.11 en ACT-30.10 staan in de baan van AGT-08; het Jira- en worktreewerk erin doet AGT-32 (§10).

**9.2b PRC-37 Parallelle taakstroom (deel B), met de vaste momenten**
```mermaid
flowchart TB
  subgraph hs["AGT-08 Hoofdsessie"]
    A3["ACT-37.3 Plek en volgende taak kiezen"]
    XP3{"XP3 vrije taak, bouwplek en poortblok?"}
    XP20{"XP20 stand limiet-poort"}
    XP23{"XP23 item met plan en geldige bron?"}
    A17["ACT-37.17 Taakbrief uit het item maken (itemplan brief)"]
    XP5{"XP5 taakbrief bouwbaar?"}
    XP9{"XP9 gates groen? (ACT-31.6)"}
    A13["ACT-37.13 Volgende test kiezen (tellers uit de laatste opdracht)"]
    XP6{"XP6 vrije taak, testplek en stand poort?"}
    A9["ACT-37.9 Volgende reviewverzoek kiezen"]
    X14r{"XP14 uitkomst review"}
    G11["ACT-37.11 Installatie en gates op de featurebranch"]
  end
  subgraph bm["AGT-32 Backlog-manager: één opdracht per moment"]
    M1["M1 Start: ACT-37.4 en export van het item"]
    XP4{"XP4 startstap"}
    M2["M2 Na de bouw: ACT-31.7, ACT-37.5, ACT-32.1 als XP6 ja"]
    M3["M3 Na de toets: in-test weg, ACT-32.7, ACT-32.6, ACT-33.15 als ACT-37.9 deze taak koos"]
    M4["M4 Na de review: (M5 vooraan als die wacht), ACT-33.17, 33.9, 33.19; ACT-33.10, 37.10, integratieworktree als de vorige integratie een uitslag heeft; volgend verzoek"]
    M5["M5 Na de integratie: uitslag, ACT-33.13 of ACT-34.4; met de uitgestelde merge van de eerste wachtende taak"]
    AP["ACT-37.7 Taak parkeren"]
  end
  subgraph tp["AGT-22 Morpheus (tech lead)"]
    A313["ACT-31.3 Taakbrief schrijven (alleen taken zonder plan)"]
  end
  subgraph neo["AGT-30, AGT-20 of AGT-21 (tot N tegelijk)"]
    A315["ACT-31.5 Bouwen met TDD en committen"]
  end
  subgraph trace["AGT-31 Trace (tot M tegelijk): één sessie per taak"]
    A322["ACT-32.2 Testplan deel B, tests schrijven en draaien"]
    XP11{"XP11 uitkomst test"}
    A324["ACT-32.4 Taak aan het plan toetsen (hervat met SendMessage)"]
    XP12{"XP12 conform het plan?"}
  end
  S0(["PRC-30 X10 ja, of ACT-30.5 per taak"]) --> A3 --> XP3
  XP3 -->|"ja"| XP20
  XP3 -->|"nee"| A8(["ACT-37.8 Voltooiing vaststellen"])
  XP20 -->|"normaal, of zacht zonder lopende agent"| M1 --> XP4
  XP20 -.->|"zacht met lopende agent: wachten"| A3
  XP20 -->|"hard"| P25(["PRC-25 ACT-25.10 Pauzeren voor de limiet"])
  XP4 -->|"bouwronde"| XP23
  R(["XP8 nee, XP9 rood, PRC-27 aanbevolen keuze: eigen opdracht voor de export"]) -.-> XP23
  XP23 -->|"plan en vingerafdruk klopt"| A17 --> XP5
  XP23 -->|"geen plan"| A313 --> XP5
  XP23 -->|"bron ongeldig: harde vraag"| AP
  XP5 -->|"ja"| A315
  A315 -.->|"XP7 nee"| XP9
  XP9 -->|"groen"| A13 --> XP6
  XP6 -->|"ja"| M2
  XP6 -.->|"nee of zacht: M2 zonder ACT-32.1; ACT-32.1 later in de opdracht die een testplek vrijmaakt"| M2
  XP6 -->|"hard"| P25
  M2 -->|"met ACT-32.1"| A322 --> XP11
  XP11 -->|"geslaagd: AGT-08 legt test-r(n).json vast; dezelfde Trace"| A324 --> XP12
  XP11 -.->|"gezakt: ACT-37.6"| A3
  XP12 -->|"ja, of XP13 aanvaardbaar"| A9 --> M3
  XP12 -.->|"nee: in-test weg (eigen opdracht), ACT-32.5"| AT(["AGT-03 ACT-32.5, XP13"])
  M3 --> R33(["PRC-33 Review (AGT-34, review-poll)"]) --> X14r
  X14r -->|"review-geslaagd"| M4
  M4 -->|"vorige integratie heeft een uitslag en geen featureworktree uit: gemerged"| G11
  M4 -.->|"anders: merge wacht (XP15); volgend reviewverzoek loopt wel"| M5
  G11 --> M5
  M5 -.->|"meegenomen vooraan in de volgende M4"| M4
  M5 -->|"eigen opdracht met de uitgestelde merge"| G11
  M5 -.->|"opvolgers vrij"| A3
  M5 --> A8
  XP4 -.-> O(["Overige uitgangen: zoals CHG-214"])
  XP5 -.-> O
  XP9 -.-> O
  X14r -.-> O
```
De overige uitgangen van XP4, XP5, XP7, XP9, XP11, XP13, XP14 en XP15 blijven zoals in CHG-214; het diagram toont alleen de momenten. Stopt een reeks bij een stap die niet lukt, dan volgt AGT-08 de route van die stap (§9.5).

**9.2c PRC-25 Hervatten, pauzeren en limiet (deel C)**
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    B(["Bericht in de sessie"])
  end
  subgraph hs["AGT-08 Hoofdsessie (AGT-32 voor labels en commentaar)"]
    A251["ACT-25.1 Stand lezen (alleen in een nieuwe sessie; sessielock)"]
    A259["ACT-25.9 Labels na een onderbreking gelijktrekken"]
    A2510["ACT-25.10 Pauzeren voor de limiet en hervatten"]
    XH1{"XH1 weeklimiet met reset na meer dan 24 uur?"}
    A257["ACT-25.7 Stap afronden, stand bewaren"]
  end
  S1(["Nieuwe sessie"]) --> A251 --> S5
  S2(["Zelfde sessie: autoContinueAtUsageLimit of geplande taak"]) --> S5
  S5(["PRC-30 ACT-30.5 start (elke keer, ook zonder onderbreking)"]) --> A259
  S3(["PRC-37 ACT-37.8 vóór stilstand"]) -.-> A259
  A259 -->|"daarna de regels van ACT-30.5"| E305(["PRC-30 ACT-30.5 Feature en stap bepalen"])
  A259 -.->|"na ACT-37.8"| E378(["PRC-37 XP17"])
  S4(["LIMIET-HARD: PRC-37 XP20, XP6 of werkregel 8"]) --> A2510 --> XH1
  A2510 -.-> B
  XH1 -->|"nee: geplande taak op resets_at + 1 min"| S2
  XH1 -->|"ja: melden en pauzeren"| A257
```

### 9.3 Wat blijft (controle na de bouw)
De controles na de bouw blijven ongewijzigd, behalve dat testen en toetsen in één Trace-sessie lopen (§9.6):
- basisgates (ACT-30.10) en de gate-runner per taak (ACT-31.6);
- tests per criterium (ACT-32.2);
- conformiteit (ACT-32.4), met Atlas bij een afwijking (ACT-32.5);
- review door cloud-Sentinel met securityreview (PRC-33). De feature-PR bevat nu ook de plandocumenten. De open vraag die Sentinel daarover geeft, is een bekende melding en gaat niet naar Atlas (ADR-007 aangevuld, vraag 16);
- integratiegates na elke merge (ACT-37.11);
- eindcontrole van de feature (PRC-34);
- frontend-akkoord (GOV-48).

Ook ongewijzigd: N en M (tot 5), de limiet-poort, één schrijver, parkeren en het vragenoverzicht.

### 9.4 Werkmiddel `itemplan` (modelniveau)
- **`itemplan graaf`** controleert de graaf. Een fout is:
  - een kring;
  - een voorganger die niet in het epic staat en niet Done is (koppelingen tussen epics zijn uitgezonderd);
  - een verschil tussen de tekst "afhankelijk van" en de koppelingen;
  - een gedeeld bestand zonder afhankelijkheid of reden;
  - twee taken op dezelfde serie-hotspot zonder afhankelijkheid.

  Het meldt koppelingen tussen slices op taakniveau en maakt het graafbestand (Mermaid in markdown). Bij taken zonder plan controleert het alleen kring en voorganger. Gebruikt door Morpheus (ACT-02.11), door AGT-08 (ACT-02.54, ACT-02.61) en in PRC-30 X10.
- **`itemplan brief`** controleert de vingerafdruk en maakt de taakbrief uit de export van het item (ACT-37.17).
- **`itemplan vergelijk`** vergelijkt het item uit Jira met het concept en berekent de vingerafdruk (ACT-02.61).
- Het schrijft niet in Jira of git. De technische eisen staan in §13.

### 9.5 Vaste momenten voor AGT-32 (0.9)
**Nu** (CHG-214 met CHG-215 tot 0.8): op het geslaagde pad heeft een taak 17 losse stappen van AGT-32 (ACT-37.4, export voor ACT-37.17, 31.7, 37.5, 32.1, 32.7, `in-test` weg na 32.4, 32.6, 33.15, 33.17, 33.9, 33.19, 33.10, 37.10, 37.11 integratieworktree, 37.11 uitslag, 33.13), zonder vaste bundeling. Volgens de hoofdsessie zijn dat ongeveer 8-10 opdrachten per taak.

**Straks:** AGT-08 geeft AGT-32 per moment één opdracht met een vaste reeks. Werkregel 1 (één schrijver, ASM-242) blijft: één AGT-32, op de voorgrond, nooit twee tegelijk.

| Moment | Stappen in één opdracht, in deze volgorde | Voorwaarde voor een stap |
| --- | --- | --- |
| M1 Start van een ronde | ACT-37.4 (taakworktree, `in-bouw`, naam en sha in Jira); export van het item voor ACT-37.17 | Een herhaalronde zonder ACT-37.4 (XP8 nee, XP9 rood, PRC-27 aanbevolen keuze na XP5) krijgt de export als eigen opdracht |
| M2 Na de bouw | ACT-31.7 (Tests), ACT-37.5 (`in-bouw` weg); ACT-32.1 (`in-test`, worktree controleren) | ACT-32.1 alleen als XP6 voor deze taak "ja" is; AGT-08 beslist dat vóór de opdracht. Is XP6 "nee", dan gaat ACT-32.1 mee met de opdracht die een testplek vrijmaakt (M3, of `in-test` weg bij XP12 "nee"); anders volgt M2 opnieuw (idempotent) |
| M3 Na de toets | `in-test` weg (einde ACT-32.4), ACT-32.7 (In Review), ACT-32.6 (push, taak-PR); ACT-33.15 (reviewverzoek); ACT-32.1 voor de volgende taak in Tests | ACT-33.15 alleen als ACT-37.9 deze taak vooraf koos, er geen ander verzoek open is (X15) en de poort niet hard is. ACT-32.1 zoals bij M2 |
| M4 Na de review | eerst M5 als die wacht; dan ACT-33.17, ACT-33.9, ACT-33.19 (uitkomst, `review-geslaagd`); ACT-33.10 (taak-merge); ACT-37.10 (opruimen); ACT-37.11, deel AGT-32 (integratieworktree verzetten); ACT-33.15 voor de volgende taak in de reviewrij | ACT-33.10 alleen als de laatste ACT-37.11 op de featurebranch een uitslag heeft (ook die van ACT-30.12) en er geen featureworktree uitstaat (XP15). Anders slaat de reeks ACT-33.10, ACT-37.10 en ACT-37.11 over; die wachten op M5. ACT-33.15 voor de volgende taak loopt in beide gevallen, zodat de reviewrij doorgaat; de voorwaarde is dezelfde als bij M3 |
| M5 Na de integratie | uitslag van ACT-37.11 in Jira; ACT-33.13 (opvolgers vrij) of ACT-34.4 (hersteltaak); daarna de uitgestelde merge: ACT-33.10, ACT-37.10 en het deel van AGT-32 in ACT-37.11, voor de eerste wachtende taak volgens werkregel 6 | Gaat vooraan mee in M4 als er een review afloopt voordat M5 een eigen opdracht krijgt. Hoogstens één merge per integratie-uitslag. De voorwaarde voor ACT-33.10 is dezelfde als in M4; ze geldt ook voor stap 1 van ACT-30.12 |

Regels:
1. **Stoppen bij de eerste afwijking.** De reeks stopt bij de eerste stap met een andere uitkomst dan "gelukt". AGT-32 meldt die stap en de uitkomst, en AGT-08 volgt de route van die stap (bijvoorbeeld XP15, XP19). Elke stap blijft idempotent; een half afgemaakte reeks maakt ACT-25.9 of de volgende opdracht af (ASM-267).
2. **Tellers.** Elke opdracht geeft de tellers terug (`in-bouw` en `in-test` in het project). AGT-08 gebruikt ze in ACT-37.3 en ACT-37.13, samen met `limiet-poort stand`. Werkregel 3 blijft: de tellers komen uit Jira.
3. **Afwijkende paden** houden een eigen opdracht: ACT-37.6, ACT-37.7, ACT-37.12, ACT-36.7, en `in-test` weg bij XP12 "nee" (zodat de testplek vrijkomt vóór ACT-32.5, zoals nu).
4. **Stand hard:** AGT-32 maakt alleen een reeks af die al liep, en legt de pauze vast (ASM-250).

**Telling per taak** op het geslaagde pad: M1, M2, M3 en M4, plus één M5 per merge. M5 gaat mee in een latere M4, of draagt zelf de volgende merge. Dat zijn 4 opdrachten per taak, of 5 als de uitgestelde merge (M5) een eigen opdracht is. Er komt geen opdracht bij als een merge moet wachten, want die gaat mee in M5. Het verwachte effect is een aanname (ASM-265).

### 9.6 Trace in één sessie
- ACT-32.2 en ACT-32.4 lopen in één Trace-sessie. `in-test` blijft tot het einde van ACT-32.4, zoals nu.
- Na XP11 "geslaagd" schrijft AGT-08 de agent_id, de uitkomst en de head-sha in `.devloop/<epic>/<taak>/test-r<n>.json`. Daarna hervat AGT-08 dezelfde Trace met SendMessage voor ACT-32.4.
- SendMessage gaat door de limiet-poort. Een weigering volgt werkregel 8 (`LIMIET-HARD` → ACT-25.10; `SESSIELOCK` → melden en stoppen; zonder code als zacht, met één nieuwe poging).
- Een nieuwe Trace voor ACT-32.4 start alleen als de agent niet te hervatten is: de agent is weg, of het is een nieuwe sessie.
- ACT-32.7 (In Review) schuift naar M3, na ACT-32.4 (CHG-215 vraag 20). Bij nee op vraag 20 komt er een eigen opdracht voor ACT-32.7 tussen de twee delen: één opdracht extra per taak.
- **Onderbreking tussen ACT-32.2 en ACT-32.4:** de taak blijft in Tests. ACT-25.9 haalt `in-test` weg en ACT-37.13 kiest de taak opnieuw.
  - Staat er een `test-r<n>.json` met dezelfde head-sha, dan draait eerst ACT-32.1 opnieuw, na XP6 (testplek, poort, `in-test`). Daarna volgt direct ACT-32.4: eerst SendMessage aan die agent_id, en lukt dat niet, dan een nieuwe Trace alleen voor ACT-32.4.
  - Anders (andere head-sha of geen bestand) volgt ACT-32.2 opnieuw.
  - De onderbroken ronde telt niet mee voor "tests 3" en "Trace-uitval 3" (ASM-266).

### 9.7 Werkmiddelen blijven bij AGT-32 (conflict met de wens)
De wens was dat AGT-08 de werkmiddelen met korte JSON-uitvoer zelf draait (`worktree-lifecycle`, `taak-merge`). Dat botst met:
- voor beide werkmiddelen: ROL-02 (register 0.13, B-200, CHG-213): "Jira-, branch- en PR-werk ligt bij ROL-30"; en CHG-214 werkregel 1 en ASM-242: alleen AGT-32 draait `taak-merge` en `worktree-lifecycle`, behalve `installeer`;
- voor `taak-merge`: ROL-30, "taken samenvoegen in de featurebranch (taak-merge)". ADR-008 besluit 4.3 noemt het werkmiddel, maar niet wie het draait;
- voor `worktree-lifecycle` en het branchwerk: ROL-30 (branches en worktrees maken en opruimen) en ADR-008 besluit 2, 4.4 en 8 (AGT-32 maakt de featurebranch, merget main en ruimt op).

Geen botsing met de toestemmingsregels van stap 6: die gelden voor de hele loop-sessie (`python3 -I ~/.config/devloop/bin/{taak-merge,review-poll,worktree-lifecycle,gate-runner}.py`) en sluiten AGT-08 niet uit. AGT-08 draait er nu al `installeer`, de gate-runner en de review-poll mee.

Het levert ook geen opdracht minder op: elk moment van §9.5 heeft Jira-werk, dus AGT-32 blijft per moment nodig. Daarom het alternatief: AGT-32 houdt alle werkmiddelen en al het Jira- en GitHub-werk, en de winst komt uit de bundeling (CHG-215 vraag 19). Bij nee draait AGT-08 `worktree-lifecycle` en `taak-merge` zelf. Dan wijzigen ROL-02, ROL-30, ASM-242 en ADR-008 besluit 2, 4.4 en 8, met een toets van Atlas (ADR-009).

## 10. RACI
| Stap | R | A | Besluit | Controle | C | I | Skills |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ACT-01.16, ACT-02.5 | AGT-03 | ROL-04 | ROL-01 (GOV-17) | AGT-10 | — | AGT-08 | `architect-vertical-slices` (uitbreiden: kolom) |
| ACT-02.9 | AGT-03 | ROL-04 | ROL-01 (GOV-06 bij een voorwaarde, ASM-144) | AGT-10 | AGT-11 | AGT-08 | `architect-implementation-plan`, `architect-componentontwerp`, `uml-class-diagram` (uitbreiden), `architect-clarification` (uitbreiden: sessie met Morpheus) |
| ACT-02.62, 02.11, ACT-03.7 | AGT-11 | ROL-10 | ROL-01 (GOV-18) | AGT-08 (ACT-02.54), AGT-03 (PRC-03) | AGT-03 | AGT-08 | `task-allocation` (nieuw), `task-brief` (uitbreiden), `risk-triggers`, `vragen-en-akkoordrondes` (uitbreiden) |
| ACT-02.63 (nieuw) | AGT-07 | ROL-07 | ROL-01 (GOV-18) | AGT-08 (elk criterium een rij) | — | AGT-08 | `testplan-economy` (uitbreiden: deel A, alleen eindbericht) |
| ACT-02.66, 02.60, 02.64, 02.67 | AGT-12 | ROL-11 | ROL-01 (GOV-18) | AGT-08 (ACT-02.61) | — | ROL-01 | `jira-taakstroom` (uitbreiden); werkmiddelen `worktree-lifecycle`, `taak-merge` (uitbreiden) |
| ACT-02.54, 02.61, 02.17 | AGT-08 | ROL-02 | ROL-01 (GOV-18) | — | — | ROL-01 | `backlog-regie`, `regie` (uitbreiden) |
| ACT-30.7 | AGT-32 | ROL-30 | — | ACT-30.10 (basisgates) | — | — | `jira-taakstroom` (uitbreiden) |
| ACT-30.10 (was ACT-37.15) | AGT-32 (integratieworktree); AGT-08 (installatie en gate-runner, achtergrond) | ROL-02 | — | gate-runner (X9) | — | — | `dev-loop-orchestration` |
| ACT-30.11 (was ACT-37.1) | AGT-08 (`itemplan graaf`); AGT-32 (export, labels) | ROL-02 | — | `itemplan graaf` (X10) | — | — | `dev-loop-orchestration` (uitbreiden) |
| ACT-30.12 (was ACT-37.18) | AGT-32; bij een conflict AGT-30 | ROL-30 | — | ACT-37.11 (X11) | — | ROL-01 (bij parkeren) | `jira-taakstroom`, `dev-loop-orchestration` (uitbreiden) |
| ACT-30.13 (was ACT-37.19) | AGT-32 | ROL-30 | ROL-01 (GOV-18) | AGT-08 (ACT-30.11) | — | — | `jira-taakstroom` (uitbreiden) |
| ACT-25.9 (was ACT-37.16) | AGT-08 (`limiet-poort stand`); AGT-32 (labels) | ROL-02 | — | `limiet-poort` | — | — | `dev-loop-orchestration` (uitbreiden) |
| ACT-25.10 (was ACT-37.14) | AGT-08; AGT-32 (label en commentaar) | ROL-02 | — (de limiet-poort beslist de stand) | `limiet-poort` | — | ROL-01 (bericht) | `dev-loop-orchestration` (uitbreiden) |
| ACT-37.17 | AGT-08 (`itemplan brief`); AGT-32 (export) | ROL-02 | — | vingerafdruk, allowlists | — | AGT-30 | `dev-loop-orchestration` (uitbreiden) |
| ACT-31.3 | AGT-22 Morpheus | ROL-20 Tech lead | ROL-02 | AGT-08 | AGT-03 | AGT-30 | `task-brief` (uitbreiden) |
| ACT-32.2 | AGT-31 | ROL-28 | ROL-28 | testcode in de review | — | AGT-08 | `testplan-economy` (uitbreiden: deel B) |
| ACT-32.4 | AGT-31 (dezelfde sessie als ACT-32.2) | ROL-28 | ROL-28 alleen "conform"; een afwijking gaat naar ACT-32.5 | AGT-03 | — | AGT-08 | `conformity-check`, `design-drift` (uitbreiden) |
| ACT-32.5 | AGT-03 | ROL-04 | ROL-04 | — | — | AGT-08 | `conformity-check` |

De momenten M1..M5 (§9.5) zijn geen activiteiten; de RACI van elke stap erin blijft gelijk.

- **Rollen in model 1.0** (ASM-137):
  - ROL-10 Tech lead = dev-loop ROL-20;
  - ROL-11 Backlog- en integratiebeheer = dev-loop ROL-30, met dezelfde beperkingen: wijzigt geen code, merget niet naar main, oordeelt niet;
  - ROL-07 Tester = dev-loop ROL-28. Het besluit over deel A ligt bij ROL-01 (GOV-18).
- **Capabilities in model 1.0:**
  - CAP-40 Taakuitwerking en graaf;
  - CAP-41 Testplan deel A;
  - CAP-42 Plan-werkmap en planbranch;
  - CAP-13 (ACT-02.60).
- **Capabilities in de dev-loop:** CAP-61 (ACT-37.17, 31.3), CAP-83 (nieuwe omschrijving), CAP-60 (ACT-30.7, 30.10..30.13, ACT-25.9, 25.10).

## 11. Aannames en open vragen
Model 1.0:
- **ASM-132** (vraag 3): per taak staat in de beschrijving "Afhankelijk van: <item-ID> – <reden>", ook als de voorganger in een andere slice zit. Atlas levert de inhoudelijke afhankelijkheden, Morpheus de afhankelijkheden door gedeelde bestanden. Tussen slices: het sliceplan en een koppeling tussen epics. Er is geen rangnummer.
- **ASM-133** (vraag 4): Morpheus neemt per taak de klassen en methoden over zoals ze in het ontwerpklassediagram staan, met een verwijzing. Bron per profiel:
  - P3: `model/<naam>.json`; de frontend uit het componentontwerp.
  - P2: route handlers in het OpenAPI-bouwcontract (GOV-06); server actions en gedeelde hooks in het componentontwerp (ACT-02.9, akkoord met ontwerp en contract).
  - P1: templates en blokken.

  Nieuwe klassen of methoden alleen met de publieke methoden; Atlas neemt ze op in het diagram vóór GOV-18. `database` verwijst naar plan §5.
  **Aanname zonder antwoord van Carlo:** de DoD per item bevat alleen wat extra is, plus een verwijzing naar CONSTRAINTS.md.
- **ASM-134** (eigen aanname): het taakplan bevat de velden van `task-brief`, zonder rondegegevens en zonder `omvang` (eigenaar Atlas, ASM-131), en is machineleesbaar.
- **ASM-135** (vraag 5): Trace maakt deel A in één run per slice, na alle ACT-02.62, en levert het alleen in zijn eindbericht. Het gaat via het concept naar Jira. Trace schrijft geen bestanden en geen tests in Loop 1.
- **ASM-136** (vraag 6): GOV-18 dekt ook pakketten, afgeleide criteria en een model boven de grens. Het GOV-18-commentaar legt ze vast.
- **ASM-137**: B-29 krijgt een aanvulling met drie agents in Loop 1 (§10). Per agent een andere bron:
  - Morpheus (AGT-11, ROL-10): besluit Carlo;
  - Trace (AGT-07, ROL-07): de wens;
  - backlog-manager (AGT-12, ROL-11): volgt uit vragen 8 en 16.

  De RACI-rijen staan in het register van model 1.0; ACT-21.1 in de dev-loop verwijst ernaar.
- **ASM-138** (uitgangspunt, al goedgekeurd in D2, B-58, B-59 en ASM-129): items per slice; alleen de kolom "hangt af van slice" is nieuw.
- **ASM-139** (vragen 12 en 13): het veld `hotspots` is verplicht. Twee soorten:
  - serie-hotspots lopen altijd na elkaar: migraties en schema, pakket- en lockbestanden, en het API-contract met de gegenereerde client;
  - registratiebestanden mogen tegelijk worden gewijzigd; een conflict lost de bouwer op.

  Een hotspot buiten het veld is een afwijking. De lijst staat machineleesbaar in de stack-skill, met aanvullingen in het conventiebestand (§13).
- **ASM-140:** vervallen (vraag 2 nee); niet hergebruiken.
- **ASM-141** (vraag 8): §7.2.
- **ASM-142** (vragen 8 en 16): §7.1, met weigerregels op `docs/**`, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, `GLOSSARY.md` en `.claude/rules/**` in de hoofdworktree.
- **ASM-143** (eigen aanname): één eigenaar per gegeven (§6).
- **ASM-144** (vraag 11): na een terugroute naar ACT-02.9 volgt altijd ACT-02.53.
  - Verandert het model, de database, het componentontwerp of een werkpakket, dan volgen eerst de vragen van GOV-06 over de gewijzigde keuzes.
  - Een werkpakket is veranderd als het erbij komt, eraf gaat, wordt gesplitst, of als zijn AC of zijn deel van het contract verandert.
  - ACT-02.62 draait dan alleen voor de geraakte taken, ACT-02.63 alleen bij gewijzigde criteria.
- **ASM-145** (vraag 9): Loop 1-vragen tijdens de bouw zijn een bericht; de planning van die slice wacht.
- **ASM-146** (vraag 11): de ingang staat in §7.4.
- **ASM-147** (advies hoofdsessie; vraag 14 ja): taakverdeling en grens volgens §4.
- **ASM-148** (vraag 2 nee): Jira is de enige bron.
  - Na het aanmaken leest ACT-02.61 elk item terug, vergelijkt het met het concept (`itemplan vergelijk`), en berekent de vingerafdruk over de teruggelezen, genormaliseerde tekst.
  - De vingerafdruk komt in het GOV-18-commentaar. Hoe die wordt bewaard en beveiligd, staat in §13.
  - `itemplan brief` bouwt alleen als de vingerafdruk van de huidige tekst gelijk is aan de laatste geldige.
  - Klopt hij niet, dan wordt de taak geparkeerd met een harde vraag. Carlo kiest in PRC-38 (vraag 18):
    - planwijziging;
    - stoppen;
    - "huidige tekst accepteren": hij ziet het verschil tussen de goedgekeurde en de huidige tekst, en na zijn akkoord op die taak zet AGT-12 een nieuwe vingerafdruk in een commentaar ("tekst geaccepteerd <datum>; vingerafdruk <sha256>"), en de vrijgave loopt via ACT-38.5.
  - Eerst moet een proef aantonen dat de tekst ongewijzigd terugkomt (OPEN-237). Mislukt die, dan geldt ASM-153.
- **ASM-153** (vraag 17): terugval op itembestanden als de proef OPEN-237 mislukt.
  - AGT-08 meldt de mislukte proef aan Carlo. Daarna geldt voor het project de terugval; dat staat in `.devloop/jira.json`.
  - Morpheus schrijft elk item dan ook als itembestand in de plan-werkmap (ACT-02.11). Het gaat mee op de planbranch (ACT-02.64) en zo via ACT-30.7 in de featurebranch.
  - `itemplan brief` leest uit het itembestand op de basis-sha, niet uit Jira. Jira houdt een volledige kopie om te lezen.
  - ACT-02.61 vergelijkt dan Jira met het itembestand. Een vingerafdruk is niet nodig; een latere bewerking in Jira heeft geen invloed op de bouw.
  - Na een geslaagde proef op een later moment kan Carlo terug naar Jira als bron. Dat is een besluit in het vragenoverzicht.
- **ASM-149** (vraag 16): de ontwerp-export van Carlo (ACT-02.16) staat in de plan-werkmap.
- **ASM-150** (vraag 16): eindigt een doorloop zonder backlog, dan worden de goedgekeurde documenten op de planbranch gecommit en gepusht (ACT-02.64), en daarna opgeruimd (ACT-02.67). De volgende doorloop start vanaf die planbranch, en de documenten gaan mee met de eerstvolgende feature. Volgt er geen doorloop meer, dan wordt de open planbranch gemeld en kiest Carlo (§7.1 punt 6).
- **ASM-151** (vraag 16): planbranches en de weg naar de hoofdbranch.
  - Per slice is er een planbranch. Bestaat er al een planbranch die nog niet op de hoofdbranch staat, dan start de volgende daarvan: zo bouwt de planning van slice N+1 op de documenten van slice N.
  - ACT-30.7 merget de planbranch in de nieuwe featurebranch; de basis-sha is die merge-commit.
  - De plandocumenten gaan met de feature-PR (GOV-42) naar de hoofdbranch en worden in de securityreview van de feature-PR bekeken. Tot dan staan ze zonder eigen review in de featurebranch.
  - Na de merge van de feature verwijdert ACT-34.9 de planbranch.
  - Komt er een planwijziging op planbranch N terwijl planbranch N+1 al bestaat, dan merget AGT-12 bij ACT-02.64 de wijziging ook in planbranch N+1. Bij een conflict lost de eigenaar van het document het op.
- **ASM-152** (vraag 3; eigen invulling, niet door Carlo gevraagd): de tekst "afhankelijk van" in de beschrijving is leidend, want die valt onder de vingerafdruk.
  - AGT-12 leidt de koppelingen ervan af (ACT-02.60).
  - `itemplan graaf` controleert of ze gelijk zijn (ACT-02.61, PRC-30 X10).
  - Het graafbestand bij het sliceplan is naslag, gemaakt uit de items; ACT-02.54 controleert dat het gelijk is.

Dev-loop:
- **ASM-256** (vragen 2 en 7): ACT-37.17 is mechanisch, met `itemplan brief` op de export van het item. Eerst controleert hij de vingerafdruk (ASM-148). De goedkeuring komt uit het GOV-18-commentaar; ontbreekt die, dan volgt een harde vraag (XP5, ACT-27.8).
- **ASM-257** (vraag 12): ACT-37.2 vervalt. Onvoorziene overlap wordt een mergeconflict:
  - de bouwer lost het op (ACT-33.12);
  - bij het tweede conflict wordt de taak geparkeerd (CHG-214 vraag 36);
  - de integratiegates draaien na elke merge.

  ACT-30.11 zet alleen een koppeling naar de brontaak van een herstel- of antwoordtaak.
- **ASM-258** (vraag 5): deel B gebeurt na de bouw; overslaan (SKIP) alleen na de bouw.
- **ASM-259** (vraag 5): de bouwer krijgt deel A niet; Trace krijgt het wel.
- **ASM-260** (vraag 11): de planwijziging in Loop 2 verloopt zo:
  - de geraakte taken en de taken uit `gebruikt_door` worden geparkeerd, ook als ze in To Do staan;
  - Loop 1 werkt het uit volgens §7.4;
  - zijn er nieuwe commits op de planbranch, dan volgt ACT-30.12 met "vrijgave open";
  - is de integratie groen (PRC-30 X11, of later XP16), dan volgt ACT-30.13 zonder nieuwe vraag; nooit op een rode basis;
  - zijn alleen items gewijzigd, dan volgt direct ACT-30.13;
  - de enige taak die op een rode basis mag starten, is de hersteltaak van de integratiegates (ACT-34.4);
  - daarna ACT-30.11 en PRC-30 X10.
- **ASM-261** (eigen aanname): de geldigheid staat in §9.4. AGT-32 schrijft `graaf.json`. Een omgekeerde koppeling vangt ACT-02.61 één keer af.
- **ASM-262** (vraag 11): een signatuur met `gebruikt_door` is een contract tussen taken. Gebruikt een ander epic die signatuur, dan is een afwijking een planwijziging van dat epic.
- **ASM-263** (eigen aanname): planning tegen de basis, voordat de voorgangers bestaan. Daarom:
  - `voorbeeld` alleen als het al bestaat, anders `neo`;
  - `omvang` blijft een signaal;
  - extra bestanden zijn "ontdekt werk", behalve een hotspot of een publieke signatuur;
  - de carry-over gaat letterlijk mee.
- **ASM-264** (advies hoofdsessie): Morpheus draait op Sonnet met hoge inspanning; dit wordt getoetst in de proef (§4).
- **ASM-265** (eigen aanname, niet gemeten): het verwachte effect van §9.5 en §9.6.
  - Per taak 4 opdrachten aan AGT-32, of 5 als de uitgestelde merge (M5) een eigen opdracht is, in plaats van ongeveer 8-10; en één Trace-start minder.
  - Nu duurt een item ongeveer 1,5 uur, en de items lopen na elkaar (opgave Carlo).
  - Hoeveel tijd de bundeling scheelt, is onbekend. De proef meet het (§13 punt 6).
- **ASM-266** (vraag 20): Trace doet ACT-32.2 en ACT-32.4 in één sessie; de taak blijft op Tests tot het einde van ACT-32.4. Bij een onderbreking daartussen volgt direct ACT-32.4 als `test-r<n>.json` dezelfde head-sha heeft: eerst SendMessage, anders een nieuwe Trace alleen voor ACT-32.4. De onderbroken ronde telt niet mee voor "tests 3" en "Trace-uitval 3" (§9.6).
- **ASM-267** (eigen aanname): een opdracht van een vast moment stopt bij de eerste stap die niet lukt. AGT-08 volgt dan de route van die stap. Een half afgemaakte reeks wordt afgemaakt zoals elke schrijfreeks (ASM-242, ACT-25.9).
- **OPEN-237** (proef, voorwaarde bij vraag 2): komt de tekst uit Jira ongewijzigd en stabiel terug? Twee keer lezen moet dezelfde vingerafdruk geven. Geldt de grens van 32.767 tekens? Een item boven de grens krijgt de route van G-02.17. Tot de proef dat aantoont, start geen bouw op een item met plan. Mislukt de proef, dan geldt de terugval van vraag 17 (ASM-153).

## 12. Risico's
| # | Risico | Maatregel |
| --- | --- | --- |
| 1 | Plan veroudert | Per slice vlak voor de bouw; carry-over; afwijking met opvolgers (ASM-262); planwijziging alleen voor geraakte items |
| 2 | Te veel detail per taak | Klassen uit het diagram (ASM-133); XP7 blijft |
| 3 | Loop 1 kost meer: Morpheus per werkpakket en per slice, Trace per slice, PRC-03 en GOV-18 groter | Runs verhuizen uit Loop 2; tot 2 Loop 1-agents tijdens de bouw; GOV-18 als korte vragen |
| 4 | Dubbele tests | Deel B na de bouw |
| 5 | Iemand bewerkt een item in Jira na GOV-18 | De vingerafdruk klopt niet → parkeren met harde vraag (XP23) |
| 6 | Jira normaliseert de tekst anders bij een later lezen, waardoor de vingerafdruk ten onrechte niet klopt | Vingerafdruk over de teruggelezen, genormaliseerde tekst (ASM-148); proef OPEN-237. Mislukt de proef, dan de terugval op itembestanden (vraag 17, ASM-153). Een onterechte afwijking lost Carlo op met "huidige tekst accepteren" (vraag 18) |
| 7 | Pakketversies verouderen | ACT-31.11 installeert precies die versies; review en dependency-audit blijven |
| 8 | Ongeldige graaf, of tekst en koppelingen wijken af | PRC-30 X10 |
| 9 | Vaste conflicten | Serie-hotspots in serie (ASM-139) |
| 10 | Plannen vóór de voorgangers bestaan | ASM-263 |
| 11 | Loop 1 stopt de lopende loop (ASM-230) | Plan-werkmap en weigerregels (ASM-142) |
| 12 | Taken zonder plan | XP23 "geen plan" → ACT-31.3 |
| 13 | Plandocumenten komen zonder eigen review in de featurebranch, en de bouwers lezen ze. Sentinel geeft bij gewijzigde ontwerpdocumenten een open vraag | Atlas toetst als tweede lezer (PRC-03), Carlo keurt goed (GOV-18), en de securityreview van de feature-PR bekijkt ze mee. De open vraag over plandocumenten uit de planbranch is een bekende melding en gaat niet naar Atlas (ADR-007 r.41 aangevuld, ACT-33.11). Carlo bevestigde dit met kennis van de gevolgen (vraag 16) |
| 14 | De feature-PR wordt groter door de plandocumenten (documentatie telt mee, ASM-131) en komt sneller boven de reviewgrens van 4000 regels. Documenten van slice N kunnen pas met de feature-PR van slice N+1 op main komen (doorloop zonder backlog, of een planwijziging na de merge) | De review in delen vangt dit op (ASM-255, tot 12 delen); boven de grens de bestaande route voor te grote PR's (CHG-214 vragen 34, 52 en 53); in de proef meten. Een open planbranch zonder feature wordt gemeld (§7.1 punt 6). Carlo bevestigde dit met kennis van de gevolgen (vraag 16) |
| 15 | Morpheus maakt toch een nieuw contract | Grens (ASM-147); PRC-03; ACT-32.4 |
| 16 | Conflict bij het verzetten van de basis of bij ACT-30.7 | Oplossen zoals ACT-34.10; de tweede mislukking parkeert met keuzes; nooit bouwen op een rode basis |
| 17 | Een keten van planbranches die niet op de hoofdbranch komen (feature gestopt) | De volgende planbranch start van de nieuwste open planbranch (ASM-151). Wordt een feature gestopt, dan beslist Carlo in het vragenoverzicht of de plandocumenten blijven |
| 18 | Lokale basis loopt achter | Altijd vanaf `origin` na een fetch |
| 19 | Een gebundelde opdracht van AGT-32 duurt langer, en AGT-08 staat dan langer stil (AGT-32 draait op de voorgrond) | Minder opstarten per taak; de proef meet de tijd per opdracht (§13 punt 6) |
| 20 | Een reeks stopt halverwege, of een stap na een afwijking wordt toch uitgevoerd | Stoppen bij de eerste afwijking en de route van die stap (ASM-267); idempotente stappen (ASM-242) |
| 21 | De context van Trace groeit doordat testen en toetsen in één sessie lopen | Hervatten mag mislukken: dan een nieuwe Trace voor ACT-32.4, zoals nu (§9.6) |

## 13. Doorvoer (na akkoord op CHG-214 en CHG-215)
1. **Model 1.0 (CHG-084, B-61):**
   - register:
     - besluiten B-29, B-30, B-31, B-58, B-59, B-60; OPEN-13 (beantwoord), FND-018;
     - `buiten_scope` (AGT-07, ROL-07); nieuw AGT-11, AGT-12, ROL-10, ROL-11, CAP-40..42;
     - ACT-01.16, ACT-02.5, 02.9, 02.11, 02.16, 02.17, 02.54, 02.60, 02.61; nieuw ACT-02.62..02.64, 02.66, 02.67 en G-02.17; ACT-02.65 gereserveerd en vervallen;
     - G-02.8, 02.15, 02.16; GOV-18;
     - ASM-33, 80, 83, 101, 102, 128, 129; nieuw ASM-132..153 (ASM-140 vervallen);
     - RACI, CAP-12, skills, `korte_namen`, `vrije_ids`;
   - `processen/PRC-01`, `PRC-02`, `PRC-03`, `PRC-04`, `PRC-05`, `PRC-07`;
   - `communicatiemodel.md`, `ORGANISATIE.md`, `bevindingen.md`, overzichten, `wijzigingen.md`.
2. **Dev-loop (CHG-215, B-207):**
   - register: AGT-22 en ROL-20 hernoemd; D23, ACT-21.1, B-202, OPEN-220, ROL-02, 04, 28, 30; CAP-61, 83; ASM-229; PRC-25 en PRC-30 (naam, doel); `korte_namen`;
   - processen:
     - PRC-37 op de tekst van CHG-214 (§9.1), zonder de delen A en C (§9.0);
     - PRC-30 hernoemd, met ACT-30.7, ACT-30.10..30.13 en X9..X11 (§9.0, §9.1);
     - PRC-31 (X14, ACT-31.3, 31.4);
     - PRC-32 (ACT-32.2, 32.4 in één sessie, 32.5, XP13);
     - PRC-33 en PRC-34 (design-drift ongewijzigd, ter controle);
     - PRC-35 (ACT-35.2, 35.8);
     - PRC-25 hernoemd; eerste procesbeschrijving `processen/PRC-25-<slug>.md` met ACT-25.1, 25.2, 25.7..25.10, XH1, de werkregels voor limiet-poort en sessielock en "Onderbreking en dataverlies" (§9.0);
     - PRC-38 en CHG-214 §4.4, met de verwijzingen van §9.0;
   - nieuw: ACT-37.17, ACT-30.10..30.13, ACT-25.9, 25.10, PRC-30 X9..X11, PRC-25 XH1, XP23, ASM-256..267, OPEN-237; verplaatste stappen met `was` (§9.0);
   - ADR-008 (besluiten 1, 2, 3, 4.3, 4.4, 7); ADR-009 (aanvullen); ADR-010 (nieuw, Atlas). ADR-007 ongewijzigd (§5).
3. **Registerconventie:** `vorige_namen` ook op agent- en rolrijen (`bpmn-conventies`).
4. **Werkmiddelen.** Dit zijn eisen; ze worden uitgewerkt bij de bouw, met toestemmingsregels, sha256 in de allowlist en een Sentinel-review.
   - **`itemplan`:** opdrachten `graaf`, `vergelijk` en `brief`:
     - invoerformaten (concepten in `.devloop/`, exports van AGT-32, `graaf.json`), opties, exitcodes, een kopblok voor de gate-runner, YAML-parser, tests, levensloop;
     - de normalisatie van de Jira-tekst en de vingerafdruk (sha256), met een lokale kopie in `.devloop/<epic>/`. Wijkt het commentaar in Jira af van de lokale kopie, dan volgt een melding en wordt de taak geparkeerd;
     - de nieuwe vingerafdruk na "huidige tekst accepteren" (vraag 18), met de weergave van het verschil voor Carlo;
     - de terugval (ASM-153): de bron instellen in `.devloop/jira.json`, het itembestand lezen met `git show <basis-sha>:<pad>`, en Jira vergelijken met het bestand;
     - de koppeling item-ID ↔ Jira-key via de titel;
     - hotspots als glob, getoetst op het pad na tussenstappen;
     - deel A weglaten in de brief voor de bouwer.
   - **Itemsjabloon:** YAML in een codeblok (dat doorstaat de omzetting beter), met aanhalingstekens; criteria als lijst met `afgeleid`; velden `werkpakket`, `hotspots`, `database` en `contract` (ook bij P1); "Afhankelijk van: <item-ID> – <reden>", ook naar een taak in een andere slice; een controle op de tekengrens van Jira (32.767).
   - **`worktree-lifecycle`:** plan-werkmap vanaf de nieuwste open planbranch of `origin/<basis>` na `git fetch`; featurebranch vanaf `origin` (nu gebruikt hij de lokale ref en weigert hij `--van main`); zonder poortblok, database of `.env`; opruimen.
   - **`taak-merge`:** een remote-ref als bron (ACT-30.7 met de planbranch, ACT-30.12).
   - **`limiet-poort`:**
     - key `PLAN-<slice>`;
     - telling in de zachte stand;
     - hoogstens 2 tijdens bouw of test;
     - de oude naam task-planner vervangen (soort en subagent_type).
   - **Toestemmingen:** weigerregels in de hoofdworktree (ASM-142); voor AGT-32 `git fetch` en de push van de planbranch; de oude naam vervangen.
   - **Branchnaam van de planbranch:** volgens het push-hookpatroon, in de pilot met een nummer.
   - **Hotspotlijst:** machineleesbaar in `stack-dotnet` en `stack-nextjs`, met de twee soorten (ASM-139):
     - serie: `global.json`, `nuget.config`, `*.csproj`, `Directory.Packages.props`;
     - registratie: de configbestanden.
   - **"Tweede mislukking" bij ACT-30.12:** een tweede conflict, Neo gestopt, of een push die twee keer mislukt.
   - **Merkteken "vrijgave open":** zetten (ACT-30.12), lezen (PRC-30 X11, XP16), weghalen (ACT-30.13).
   - **Uitbreidingslijst** bij G-02.8 "ja": eerst in `.devloop/`, de volgende ACT-02.66 neemt hem over.
5. **Skills en agents** (doorvoerlijst, akkoord Carlo):
   - nieuw: `task-allocation`;
   - uitbreiden:
     - `task-brief`: Loop 1-modus; `voorbeeld` alleen als het op de basis bestaat; in Loop 2 alleen taken zonder plan; geen grens van één pagina;
     - `testplan-economy`: deel A in het eindbericht, deel B na de bouw;
     - `conformity-check` en `design-drift`;
     - `jira-taakstroom`: export voor `itemplan`, koppelingen uit de tekst, koppeling tussen epics, planbranch op het epic, commentaar met vingerafdruk; r.45 achterhaald door CHG-214 §2a.1;
     - `architect-implementation-plan`: werkpakketten met afhankelijkheden, het klassediagram volledig per slice, toets op de concepten;
     - `architect-vertical-slices`, `architect-componentontwerp`, `architect-clarification`;
     - `uml-class-diagram`: filter per werkpakket;
     - `ontwerp-controle`;
     - `vragen-en-akkoordrondes` (beide plugins);
     - `backlog-regie`, `regie`, `dev-loop-orchestration` (ook: de vaste momenten van §9.5 en Trace hervatten met SendMessage, §9.6), `question-pack`, `status-report`, `stack-dotnet`, `stack-nextjs`;
   - agents:
     - `task-planner.md` wordt `morpheus.md`: Sonnet, high (ASM-264); Write en Edit voor de plan-werkmap en `.devloop/plan-<slice>/`; Bash voor `itemplan graaf`;
     - `atlas.md` (beschermd, apart akkoord);
     - Trace (ook Loop 1; ACT-32.4 in dezelfde sessie als ACT-32.2) en de backlog-manager (ook Loop 1; één opdracht per moment, stoppen bij de eerste afwijking, tellers teruggeven).
6. **Proef:**
   - OPEN-237 (voorwaarde bij vraag 2);
   - OPEN-234 punt 18 (Trace hervatten met SendMessage, §9.6);
   - de meetpunten van ASM-264;
   - de omvang van de feature-PR met de plandocumenten (risico 14);
   - **uitgangswaarde voor de doorlooptijd** (ASM-265): de proef met 2 bouwers legt per taak de tijd per fase vast (bouwen, testen, review, merge, gates), plus het aantal opdrachten aan AGT-32, de tijd per opdracht en het aantal Trace-starts. AGT-08 schrijft dat in `.devloop/`. Vergelijkingspunt: nu ongeveer 1,5 uur per item, na elkaar.
7. Daarna: eindontwerp en artifact, en `bpmn-modelcontrole` op beide registers.

## 14. Vragen aan Carlo en antwoorden
De naam en de rol van de tech lead zijn beslist: Morpheus, de taakplanner hernoemd en uitgebreid. Bij elke vraag staat het antwoord van Carlo.

Herkomst van de vragen:
- 19 vragen in totaal (1 tot en met 20, zonder 15), alle beantwoord; het akkoord op het hele voorstel volgt apart.
- Vragen 1-15 zijn gesteld op v0.6. Vraag 15 vervalt.
- Vraag 16 komt voort uit het antwoord op vraag 10; die is twee keer voorgelegd.
- Vragen 17 en 18 komen voort uit het antwoord op vraag 2.
- Vragen 19 en 20 komen uit 0.9 (§9.5-9.7).

Drie aannames zijn niet aan Carlo gevraagd en worden in het bericht aan hem genoemd:
- de DoD per item bevat alleen wat extra is (ASM-133);
- de bouwer ziet deel A niet (ASM-259);
- een opdracht van een vast moment stopt bij de eerste stap die niet lukt (ASM-267).

Ook in het bericht: XP20 (de poort voor de tokenlimiet in de taakstroom) blijft in PRC-37 (§9.0).

1. Het gaat om de vorm. Ik maak dit een apart voorstel CHG-215 bovenop CHG-214, en we voeren beide samen door. Advies: ja, want je 52 antwoorden op CHG-214 blijven dan staan. Bij nee verwerk ik het in CHG-214 als versie 0.12; je antwoorden blijven gelden, maar dan volgt een nieuwe controle op het hele voorstel. **Antwoord Carlo 2026-12-17: ja.**
2. Het gaat om de bron van de inhoud van een backlog-item. De volledige inhoud staat in het item in Jira, maar de bouw leest die uit een bestand in de repo dat bij jouw akkoord op het backlog is vastgelegd. Advies: ja. Bij nee is Jira de enige bron: in het akkoordcommentaar komt een vingerafdruk van de goedgekeurde tekst, de loop bouwt alleen als die nog klopt, een proef moet eerst aantonen dat de tekst ongewijzigd terugkomt, en de pull request met het plan bevat dan geen itembestanden. **Antwoord Carlo 2026-12-17: nee** (bij-nee gekozen; uitgewerkt in §3a en ASM-148).
3. Het gaat om de volgorde van taken. Die volgt uit de koppelingen "wordt geblokkeerd door" in Jira, tussen taken en tussen slices, plus de vaste regel van de loop; er komt geen apart rangnummer. De graaf staat wel als plaatje in het plan, ter naslag. Advies: ja, want Jira is al het geheugen van de loop. Bij nee zet Morpheus een rangnummer in elk item, en kiest de loop bij gelijke kansen op dat nummer in plaats van op de volgorde in Jira. **Antwoord Carlo 2026-12-17, letterlijk: "In jira moet per taak omschreven zijn waar een taak van afhankelijk is. Er mag in het sliceplan in de codebase een graaf gemaakt worden in een markdown file"** (uitgewerkt in §3a en ASM-152; geen rangnummer).
4. Het gaat om wat er per taak staat. Per taak staan alleen de nieuwe of gewijzigde publieke klassen en methoden uit het model van Atlas, en alleen de punten van de definition of done die bovenop de algemene lijst komen. Interne hulpfuncties kiest de bouwer. Advies: ja. Bij nee staan ook de interne methoden en de hele definition of done in elk item; elke afwijking gaat dan naar Atlas en de taak wacht vaker. **Antwoord Carlo 2026-12-17, letterlijk: "Bekijk wat er in het ontwerpklassediagram staan en neem die over. als er nieuwe klasse of methoden nodig zijn alleen de publieke methoden."** (uitgewerkt in §3a en ASM-133; de DoD blijft een aanname).
5. Het gaat om het testplan. Trace schrijft in Loop 1, in één keer per slice, per criterium de testrij (niveau en soort geval); de bouwer krijgt die rijen niet te zien, zoals nu. Na de bouw kiest Trace per rij of hij een bestaande test uitbreidt, een nieuwe schrijft of overslaat, en schrijft hij de tests. Advies: ja, want die keuze vraagt de code. Bij nee kiest Trace die acties al in Loop 1 op basis van de bestaande code, en loopt hij ze na de bouw na; overslaan mag dan nog steeds pas na de bouw. **Antwoord Carlo 2026-12-17, letterlijk: "Het is niet de bedoeling dat trace al bestanden schrijft alleen een plan in het backlog waarbij we schrijven in jira"** (uitgewerkt in §3a en ASM-135).
6. Het gaat om jouw goedkeuring van pakketten, afgeleide criteria en een zwaarder bouwmodel. Je keurt die voortaan goed bij het akkoord op het backlog van de slice, niet meer per taak bij de start van de bouw. Advies: ja, want dan wacht er in Loop 2 geen taak op jou. Bij nee blijft die vraag per taak in Loop 2, en wacht die taak tot je antwoordt. **Antwoord Carlo 2026-12-17: ja.**
7. Het gaat om de taakbrief in Loop 2. De hoofdsessie maakt die met een vast hulpmiddel uit het plan in de repo, ook in een herhaalronde, met de bevindingen erbij. Alleen voor hersteltaken, antwoordtaken en items van vóór deze wijziging, die geen plan uit Loop 1 hebben, schrijft Morpheus nog een brief. Advies: ja. Bij nee schrijft Morpheus in elke ronde een nieuwe brief op basis van het plan uit Loop 1, zoals de taakplanner nu doet. **Antwoord Carlo 2026-12-17: ja.** (Na vraag 2 komt het plan uit Jira, met een controle van de vingerafdruk.)
8. Het gaat om de planning van een volgende slice terwijl de loop bouwt. Die draait in de sessie van de loop, met hoogstens 2 planningsagents tegelijk (Socrates, Atlas, Morpheus of Trace) zolang er gebouwd of getest wordt, dus samen met de bouwers en testers tot 7 agents, en tot 5 planningsagents als de loop stilstaat. De limietbescherming geldt ook voor hen, en alleen de backlog-manager schrijft in Jira. Advies: ja. Bij nee draait de planning alleen als de loop stilstaat of gepauzeerd is, en vervalt vraag 9. Deze vraag vervalt bij nee op vraag 10. Alleen te stellen bij ja op vraag 10. **Antwoord Carlo 2026-12-17: ja.**
9. Het gaat om vragen uit de planning terwijl de loop bouwt, zoals je akkoord op het bouwcontract of het backlog. Die komen als bericht in de sessie, de bouw loopt door, en alleen de planning van die slice wacht op je antwoord. Advies: ja, want dan zet een planningsvraag de bouw niet stil. Bij nee wacht de planning van een volgende slice tot de loop stilstaat, en stelt de hoofdsessie de vragen dan in een vraagdialoog. Alleen te stellen bij ja op vraag 10 en vraag 8. **Antwoord Carlo 2026-12-17: ja.**
10. Het gaat om hoe het plan van een slice in de repo komt. De planning schrijft in een eigen werkmap, ook je ontwerp-export komt daar. De plandocumenten staan als pull request klaar wanneer je de akkoordvragen krijgt, met de link in de sessie, zodat je in één moment akkoord geeft en merget. Dat is één extra merge per slice, en de loop pakt de slice pas na die merge op. Stopt een planning zonder backlog, dan merge je alleen wat al was goedgekeurd. Advies: ja, want zo raakt de planning de werkmap van de lopende bouw niet. Bij nee plant de hoofdsessie een volgende slice alleen als de loop stilstaat (dan vervallen vragen 8, 9 en 15), schrijft ze direct in de repo, en zet jij de plandocumenten zelf op de hoofdbranch. **Antwoord Carlo 2026-12-17, letterlijk: "Dit kan in jira gezet worden"** (geen plan-PR; het plan staat in Jira; de plandocumenten in de repo volgen vraag 16; de eigen werkmap blijft, zodat vragen 8 en 9 blijven gelden).
11. Het gaat om een planwijziging tijdens de bouw. De planning past alleen taken aan die nog niet gestart, geparkeerd of gestopt zijn, maakt voor al gebouwd werk een nieuwe taak, en je keurt alleen de geraakte items goed. Verandert daarbij het ontwerp, dan krijg je eerst de vragen over het gewijzigde ontwerp. Daarna neemt de lopende feature het nieuwe plan over en komen de taken vrij zonder nieuwe vraag, maar alleen als de controles op de bijgewerkte feature groen zijn. Wijkt een taak af van iets waar een andere feature op steunt, dan wordt die andere feature via dezelfde route aangepast. Bij nee op vraag 8 of 10 wacht de planwijziging tot de loop stilstaat. Advies: ja. Bij nee stopt de feature bij een planwijziging en maakt de planning een nieuwe slice voor de rest van het werk. **Antwoord Carlo 2026-12-17: ja.**
12. Het gaat om de overlapcontrole van Atlas tijdens de bouw. Die vervalt, omdat Atlas en Morpheus vooraf vastleggen welke taken na elkaar moeten. Overlap die niemand voorzag, wordt een conflict bij het samenvoegen dat de bouwer oplost; bij het tweede conflict wordt de taak geparkeerd. Advies: ja. Bij nee blijft de overlapcontrole van Atlas bij twijfel, zoals in CHG-214. **Antwoord Carlo 2026-12-17: ja.**
13. Het gaat om taken die hetzelfde vaak gedeelde bestand raken. Alleen bestanden waarbij een gelijktijdige wijziging echt misgaat, lopen altijd na elkaar: databasemigraties, pakketbestanden en het API-contract. Registratiebestanden (opstartcode, menu, vertalingen, mock-handlers) mogen tegelijk; een conflict daarin lost de bouwer op, zoals nu. Advies: ja, anders lopen bijna alle backendtaken van een slice na elkaar en duurt een slice veel langer. Bij nee lopen alle genoemde gedeelde bestanden na elkaar: minder conflicten, maar weinig parallel bouwen aan de backend. **Antwoord Carlo 2026-12-17: ja.**
14. Het gaat om de taakverdeling tussen Atlas en Morpheus. Atlas maakt het ontwerp en de werkpakketten met hun inhoudelijke volgorde; Morpheus maakt daaruit per taak het plan, de volgorde van de taken en de backlog-items, en overlegt met Atlas in één sessie per slice; Atlas controleert het resultaat voordat jij het ziet. Morpheus bedenkt zelf geen nieuwe klasse, endpoint, tabel of pakket; dat gaat terug naar Atlas. Advies: ja. Bij nee mag Morpheus kleine nieuwe klassen zelf toevoegen; Atlas toetst die vóór jouw akkoord en neemt ze op in het model. Een endpoint, tabel of pakket blijft bij Atlas. **Antwoord Carlo 2026-12-17: ja.**
15. Het gaat om een review van de pull request met het plan. **Vervalt**: er is geen plan-PR meer (antwoord op vraag 10). Zie vraag 16 voor de review van de plandocumenten.
16. (nieuw, volgt uit vraag 10) Het gaat om hoe de plandocumenten in de repo komen, zoals het sliceplan met de graaf, het ontwerp en het klassediagram, nu het plan zelf in Jira staat. De planning legt ze vast op een eigen planbranch. De loop neemt die mee in de featurebranch van de slice, zodat ze met de feature-PR die jij toch al merget op de hoofdbranch komen. Je hebt er geen extra pull request of merge voor. Je ziet de documenten wel in de feature-PR, en Sentinel bekijkt ze mee in de securityreview van die PR; tot dan lezen de bouwers ze zonder eigen review, na de toets van Atlas en jouw akkoord. Advies: ja, want dat geeft geen extra handwerk. Bij nee plant de hoofdsessie een volgende slice alleen als de loop stilstaat, schrijft ze direct in de repo, en zet jij de plandocumenten zelf op de hoofdbranch; je ja op vragen 8 en 9 geldt dan niet meer. **Antwoord Carlo 2026-12-17: ja.**
    Opnieuw voorgelegd met de gevolgen, letterlijk: "Het gaat om je ja op vraag 16: de plandocumenten komen via een planbranch mee in de feature-PR. In de vraag stonden drie gevolgen niet. (1) Een feature-PR die ontwerpdocumenten wijzigt, geeft bij Sentinel volgens de regels een open vraag. De loop zou die melding als bekend behandelen en niet naar Atlas sturen. (2) De feature-PR wordt groter en komt sneller boven de reviewgrens van 4000 regels. (3) Documenten van slice N kunnen pas met de feature-PR van slice N+1 op main komen." **Antwoord Carlo 2026-12-17: ja, blijft ja** (verwerkt in §5 ADR-007, risico's 13 en 14, §9.3).
17. (nieuw, volgt uit vraag 2) Het gaat om de proef die moet aantonen dat Jira de tekst van een item ongewijzigd teruggeeft. Dat is nodig, omdat je bij vraag 2 Jira als enige bron koos. Mislukt de proef, dan kan de loop niet bouwen. Advies: terugval op itembestanden. De inhoud van elk item komt dan ook als bestand in de repo, op de planbranch, en de bouw leest uit dat bestand; je krijgt een melding. Andere keuze: lukt de proef niet, dan bouwt de loop niet en krijg je een vraag hoe verder. **Antwoord Carlo 2026-12-17: terugval itembestand** (verwerkt in ASM-153).
18. (nieuw, volgt uit vraag 2) Het gaat om een vingerafdruk die niet meer klopt, bijvoorbeeld omdat iemand na je akkoord iets in de Jira-taak heeft aangepast. Nu kun je dan alleen kiezen tussen een planwijziging (opnieuw door Loop 1, met je akkoord op het backlog) of stoppen. Komt er een derde keuze bij: de huidige tekst accepteren, met een nieuwe vingerafdruk na jouw akkoord op die taak? Advies: ja. Bij nee blijven alleen planwijziging en stoppen. **Antwoord Carlo 2026-12-17: ja, derde keuze** (verwerkt in XP23, PRC-38 en ASM-148).
19. (nieuw in 0.9) Blijft de backlog-manager de werkmiddelen voor worktrees en merges draaien, nu zijn aantal opdrachten door het bundelen per moment naar schatting toch daalt tot ongeveer vier à vijf per taak? Advies: ja, want als de hoofdsessie ze zelf draait, wijzigt dat de goedgekeurde taakverdeling en scheelt het geen opdracht. Bij nee draait de hoofdsessie ze zelf, en worden de taakverdeling, de regel van één schrijver en de afspraken over branches aangepast na een toets van Atlas. **Antwoord Carlo 2026-12-17: ja** (de backlog-manager houdt de werkmiddelen, §9.7).
20. (nieuw in 0.9) Mag een taak in Jira op Tests blijven staan tot Trace in dezelfde sessie ook de toets aan het plan heeft gedaan, zodat hij daarna in één opdracht naar In Review gaat? Advies: ja. Bij nee zet de backlog-manager de taak tussen test en toets op In Review, en dat kost één opdracht extra per taak. **Antwoord Carlo 2026-12-17: ja** (de taak blijft op Tests tot Trace ook de toets deed, §9.6, ASM-266).

## 15. Wat het artifact moet tonen
- **Loop 1 (PRC-02):**
  - banen voor Atlas, Morpheus (AGT-11), Trace (AGT-07, geen bestanden), de hoofdsessie, de backlog-manager (AGT-12) en Carlo;
  - het sliceplan uit ACT-01.16 of ACT-02.5, met het graafbestand;
  - ACT-02.62 per werkpakket; ACT-02.11 één run per slice; ACT-02.63 één run per slice;
  - PRC-03 met de toets van Atlas en ACT-03.7 bij Morpheus;
  - GOV-18, daarna ACT-02.60 (items in Jira), ACT-02.61 (terugleescontrole en vingerafdruk), G-02.16, ACT-02.64 (planbranch, geen PR), ACT-02.67;
  - G-02.17 met de routes en GOV-08;
  - de ingang voor een planwijziging.
- **Kaart Morpheus:**
  - taakverdeling met het klassediagram als bron (vraag 4);
  - de grens (advies, vraag 14 ja);
  - de naamswijziging;
  - het model (aanname, proef).
- **Backlog-item in Jira:**
  - secties met eigenaar;
  - "Afhankelijk van: <item-ID> – <reden>";
  - vingerafdruk in het GOV-18-commentaar;
  - geen deel A voor de bouwer.
- **Graaf:** de tekst in Jira is leidend, de koppelingen zijn afgeleid, het graafbestand is naslag. Serie-hotspots in serie, registratiebestanden parallel. Geen rangnummer.
- **Planbranch:** de keten van planbranches; ACT-30.7 merget de planbranch in de featurebranch; met de feature-PR naar de hoofdbranch.
- **Loop 2, drie processen (§9.0):**
  - PRC-30 "Feature oppakken en klaarzetten": ACT-30.7 met de planbranch; ACT-30.10 en X9; ACT-30.11 en X10; ACT-30.12 merget de planbranch, met X11 en ACT-30.13; "vrijgave open";
  - PRC-37 "Parallelle taakstroom": XP23 met de vingerafdruk (drie uitkomsten); ACT-37.17 met export en controle; de vaste momenten M1..M5 van AGT-32; Trace in één sessie; XP20 met "hard" naar PRC-25;
  - PRC-25 "Hervatten, pauzeren en limiet": ACT-25.1, ACT-25.9, ACT-25.10, XH1, ACT-25.7;
  - X14 in PRC-31 vóór ACT-31.3;
  - de oude ID's bij de verplaatste stappen.
- **Loop 1 tijdens de bouw:** tot 2 planningsagents (samen tot 7), `PLAN-<slice>`, vragen als bericht.
- **Controle na de bouw:** "blijft"; de feature-PR bevat ook de plandocumenten.
- **Weg ten opzichte van v0.6:**
  - itembestanden, plan-PR, ACT-02.65 en de controle op de head-sha;
  - de review van de plan-PR (vraag 15).
- **Varianten en randgevallen:**
  - ASM-150: einde zonder backlog; de planbranch blijft, en volgt er geen doorloop meer, dan een melding en een keuze voor Carlo;
  - ASM-153: terugval op itembestanden als de proef mislukt (vraag 17);
  - vraag 18: "huidige tekst accepteren" als derde keuze bij een vingerafdruk die niet klopt;
  - ACT-30.7: "planbranch ontbreekt of conflict", met keuzes in PRC-38;
  - de hersteltaak van de integratiegates is de enige taak die op een rode basis start;
  - een item boven de tekengrens van Jira: de route van G-02.17.
- **Volgorde in Loop 1:** GOV-18, dan ACT-02.64 (planbranch pushen), dan pas ACT-02.60 en ACT-02.61.
- **Antwoorden van Carlo:** per vraag, met de herkomst (19 vragen, 1-20 zonder 15; vraag 15 vervallen; vraag 16 twee keer voorgelegd; 19 en 20 open).

## 16. Gereserveerde ID's
Niet hergebruiken.
- **Dev-loop:** CHG-215, B-207, ACT-37.17, XP23, PRC-31 X14, ACT-30.10..30.13, PRC-30 X9..X11, ACT-25.9, 25.10, PRC-25 XH1, ASM-256..267, OPEN-237, ADR-010 (Atlas), werkmiddel `itemplan`, skill `task-allocation`, CHG-215 vragen 1-20 (15 vervallen).
- **Model 1.0:** CHG-084, B-61, AGT-11, AGT-12, ROL-10, ROL-11, CAP-40..42, ACT-02.62..02.67 (02.65 vervallen), G-02.17, ASM-132..153 (140 vervallen).
- **Vervallen bij de doorvoer, niet hergebruiken:** ACT-37.2, XP1, XP2.
- **Verplaatst in 0.9, oude ID niet hergebruiken** (§9.0): ACT-37.1, 37.14, 37.15, 37.16, 37.18, 37.19, XP0, XP21, XP22, XP24. PRC-30 X5 niet gebruiken.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-17 | Eerste uitwerking van de wens van Carlo | Socrates (AGT-02) |
| 0.2 | 2026-12-17 | Technische toets Atlas op v0.1 | Socrates (AGT-02) |
| 0.3 | 2026-12-17 | Besluit Carlo: tech lead Morpheus; tweede toets Atlas; controle socrates-licht; model en techniek gescheiden | Socrates (AGT-02) |
| 0.4 | 2026-12-17 | Bron van besluiten gecorrigeerd; nacontrole socrates-licht en derde toets Atlas | Socrates (AGT-02) |
| 0.5 | 2026-12-17 | Vierde toets Atlas (ACT-37.18, XP24, "vrijgave open", head-sha) en korte controle socrates-licht (vraag 15, bronnen per agent) | Socrates (AGT-02) |
| 0.6 | 2026-12-17 | Alleen tekst: voorwaarden bij vragen 8 en 9, rij ADR-007, bronnen in §5 | Socrates (AGT-02) |
| 0.7 | 2026-12-17 | **Antwoorden Carlo (2026-12-17) verwerkt.** Ja op vragen 1, 6, 7, 8, 9, 11, 12, 13, 14. **Vraag 2 nee:** Jira enige bron met vingerafdruk; itembestanden, plan-PR, ACT-02.65 en de head-sha-controle vervallen; concept in `.devloop/`; ACT-02.61 terugleescontrole en vingerafdruk; XP23 en ACT-37.17 met vingerafdruk; design-drift blijft op de repo; ASM-140 vervallen, ASM-148 is nu de regel. **Vraag 3:** "afhankelijk van … omdat …" per taak leidend, koppelingen afgeleid, graafbestand bij het sliceplan als naslag (ASM-152). **Vraag 4:** klassen uit het ontwerpklassediagram, nieuwe alleen publiek (ASM-133); DoD blijft aanname. **Vraag 5:** Trace alleen een plan in Jira (ASM-135). **Vraag 10:** geen plan-PR; planbranch per slice, ACT-30.7 merget hem in de featurebranch, documenten met de feature-PR naar de hoofdbranch (ASM-151); ACT-37.18 merget de planbranch; nieuwe vraag 16. **Vraag 15:** vervalt. §3a toegevoegd; §5 aangepast (ADR-007 ongewijzigd, ADR-008, ASM-128, ASM-80) | Socrates (AGT-02) |
| 0.8 | 2026-12-17 | **Antwoorden Carlo:** vraag 16 opnieuw voorgelegd met de gevolgen, "ja, blijft ja" (ADR-007 r.41 aangevuld, risico's 13 en 14, §9.3); vraag 17 terugval op itembestanden (ASM-153); vraag 18 derde keuze "huidige tekst accepteren" (XP23, PRC-38, ASM-148). **Nacontrole socrates-licht op v0.7:** export van de bestaande items bij een planwijziging; ACT-02.54 en ACT-02.61 over het hele epic; ASM-152 als eigen invulling gemarkeerd; lokale kopie van de vingerafdruk naar §13; ACT-02.64 vóór ACT-02.60 en G-02.16 controleert de planbranch; "afhankelijk van" ook naar een andere slice; route voor een planbranch zonder feature; keuzes bij ACT-30.7 in PRC-38; nee op vraag 16 in §7.4; route voor een item boven de tekengrens; hersteltaak uitgezonderd bij een rode basis. Herkomst van de 17 vragen. Status: Ter goedkeuring | Socrates (AGT-02) |
| 0.9 | 2026-12-17 | **Wens Carlo (indeling en efficiëntie, gedrag gelijk):** PRC-37 gesplitst zonder nieuw PRC-nummer (§9.0): klaarzetten naar PRC-30 "Feature oppakken en klaarzetten" (ACT-30.10..30.13, X9..X11), limiet en hervatten naar PRC-25 "Hervatten, pauzeren en limiet", met een eerste beschrijving (ACT-25.9, 25.10, XH1); XP20 blijft in PRC-37; nieuwe ID's met `was`; verwijzingen, RACI en diagrammen bijgewerkt. Vaste momenten M1..M5 voor AGT-32 (§9.5); Trace in één sessie (§9.6); werkmiddelen blijven bij AGT-32 wegens botsing met ROL-02/ROL-30, ADR-008 en ASM-242 (§9.7). ASM-265..267, risico's 19-21, proef met uitgangswaarde voor de doorlooptijd (§13 punt 6). Nieuwe vragen 19 en 20. **Toets Atlas en controle socrates-licht op 0.9 verwerkt (blijft 0.9):** weigering bij het hervatten van Trace volgt werkregel 8; `test-r<n>.json`, zodat een onderbroken toets niet opnieuw test (ASM-266); M4 met M5 vooraan, uitgestelde merge in M5 (hoogstens één per uitslag), voorwaarde voor ACT-33.10 zonder "vrijgave open"; telling 4 tot 5 per taak; ACT-32.1 na XP6 nee; ACT-30.5 begint weer altijd met ACT-25.9 en krijgt twee hervatregels; X4-uitgangen; verwijzingen in PRC-27, PRC-38, CHG-214 §6 en PRC-37 werkregel 4, uitzondering 1 en eindconditie; werkregels niet hernummeren; grond voor `taak-merge` (ROL-30, ASM-242); OPEN-234 punt 18; RACI per stap; diagram §9.2b met ACT-37.9 vóór M3, wachten bij XP15 en overige uitgangen; tellingen in §14 en §15; vragen 19 en 20 in één zin. **Nacontrole socrates-licht:** RACI ACT-32.4 en 32.5 gesplitst; ACT-33.15 loopt in M4 ook als de merge wacht; ACT-32.1 opnieuw vóór ACT-32.4 na een onderbreking; telling "4, of 5"; volledige mergevoorwaarde in §9.2b; vraag 19 grammaticaal. **Antwoorden Carlo (2026-12-17):** ja op vragen 19 en 20; in vraag 19 staat nu "vier à vijf", zoals gesteld | Socrates (AGT-02) |
| 0.9 | 2026-12-17 | Akkoord van Carlo op het hele voorstel ("ja, akkoord"), status Goedgekeurd; inhoud ongewijzigd. Doorvoer samen met CHG-214, te beginnen met de proef | Socrates (AGT-02) |
