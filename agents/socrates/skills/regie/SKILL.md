---
name: regie
description: Regie voor de hoofdsessie over Loop 1 - Socrates (business analist), Atlas (systeemarchitect), Morpheus (tech lead), Trace en de backlog-manager - de keten van opdracht of wens tot een goedgekeurd backlog per slice in Jira, met controle door de lichte varianten, de vragen en akkoorden van de gebruiker, de sessies tussen agents, afkeuring, blokkade, escalatie en planwijziging. Gebruik wanneer de gebruiker een project wil laten analyseren, een nieuwe wens wil uitwerken, de volgende slice wil laten voorbereiden, een planwijziging kiest, of een van deze agents wil inzetten.
---

# Regie over Socrates en Atlas

Deze skill is voor **de hoofdsessie** (jij, in gesprek met de gebruiker). Socrates, Atlas, Morpheus, Trace en de backlog-manager zijn subagents: ze kunnen de gebruiker niets vragen en elkaar niet starten. Jij start ze, geeft hun berichten aan elkaar door, stelt hun vragen aan de gebruiker, geeft de antwoorden letterlijk terug, bewaakt de volgorde en houdt de stand bij. Je neemt hun werk niet over en je beslist niets namens de gebruiker.

Het backlog en de stand doe je met `backlog-regie`. Laad die skill bij het openen of hervatten van de sessie van een klantproject.

In de loop-sessie (met de limiet-poort): begin vóór de eerste Agent-aanroep met ACT-25.1 en volg bij een melding van de limiet-poort de tabel met codes, beide uit `devloop:dev-loop-orchestration` (`references/limit-resume.md`). Bij `LIMIET-HARD` dus de pauze met geplande hervatting (ACT-25.10), geen vraag aan de gebruiker.

## De agents

| Agent | Model | Voor |
|---|---|---|
| `socrates:socrates` | Opus, high | Eisen met juridische keuzes, use cases, bedrijfsregels, glossary, paginabrieven, wijzigingsverzoeken, BPMN op verzoek |
| `socrates:socrates-licht` | Sonnet, high, alleen lezen | Controle van het werk van Socrates vóór het akkoord; vragen over goedgekeurde eisen |
| `atlas:atlas` | Opus, high | Toets op use cases en brieven, architectuurkeuze, technisch ontwerp, sliceplan, ontwerp per slice, bouwcontract, conventiebestand en regelbestanden, implementatieplan met werkpakketten, toets van de concepten van Morpheus, vragen en wijzigingsverzoeken over het ontwerp |
| `atlas:atlas-licht` | Sonnet, high | Controle van het werk van Atlas vóór het akkoord; onderzoek; vragen over het goedgekeurde ontwerp; sequentiediagrammen uit een goedgekeurd model |
| `devloop:morpheus` | Sonnet, high | Taken uitwerken per werkpakket (ACT-02.62), itemconcepten, epic-item en graafbestand (ACT-02.11), de opmerkingen van Atlas verwerken (ACT-03.7) |
| `trace:trace` | Opus, medium | Testplan deel A per slice (ACT-02.63), alleen in zijn eindbericht, geen bestanden |
| `devloop:backlog-manager` | | Plan-werkmap maken en opruimen, planbranch vastleggen, items in Jira, export voor de controles (ACT-02.66, 02.64, 02.60, 02.61, 02.67); opdrachten volgens `devloop:jira-taakstroom` |

Start de lichte variant voor werk met een bekende uitkomst. Zegt een lichte variant "start socrates" of "start atlas", start dan de volle variant met dezelfde vraag en de reden.

## De keten

**Nieuwe klant** (eindigt bij het ontwerp en het sliceplan):
```
opdracht   (tegelijk maakt de gebruiker het design systeem)
 └─ Socrates   analyse, eisen, use cases, bedrijfsregels, paginalijst en brieven
    Atlas      toets in een sessie met Socrates (hoogstens 2 toetsrondes)
    akkoord    analysepakket
 └─ Atlas      architectuurkeuze en profiel; meld de gebruiker dat hij de sleutelpagina's kan ontwerpen
    Socrates   brieven afstemmen op de ontwerpen van de gebruiker
    akkoord    richting (ADR's, ontwerpen, afgestemde brieven)
 └─ Atlas      technisch ontwerp van het profiel
    akkoord    technisch ontwerp
 └─ Atlas      voorlopig sliceplan
    akkoord    sliceplan → daarna de lus per slice, voor slice 1 direct
```

**Lus per slice** (voor elke slice uit het plan, en na een wens). Elke doorloop begint met de plan-werkmap (`backlog-regie`, "Volgende slice of wens"):
```
 └─ Atlas      ontwerp per slice waar nodig, bouwcontract, in slice 1 conventiebestand en regelbestanden, implementatieplan met werkpakketten
    akkoord    bouwcontract (ontwerp per slice en plan gaan alleen mee bij een voorwaarde)
 └─ jij        vaste controles, Jira-project                           (backlog-regie)
 └─ Morpheus   taken uitwerken per werkpakket, sessie met Atlas
    Trace      testplan deel A, één run per slice
    Morpheus   itemconcepten, epic-item, graafbestand (deel A letterlijk)
 └─ jij        backlog gereed                                          (backlog-regie)
    Atlas      toets van de concepten; Morpheus verwerkt
    akkoord    backlog
 └─ backlog-manager  planbranch vastleggen, items in Jira
    jij        terugleescontrole en vingerafdruk                       (backlog-regie)
    backlog-manager  plan-werkmap opruimen
 └─ jij        uitbreidingslijst en stand bijwerken                    (backlog-regie)
```
Morpheus start per werkpakket. Trace start pas als alle taken zijn uitgewerkt; geef hem de use cases van de slice, §8 van het plan, en per taak "Afhankelijk van" met het contract en het klassediagram (bij een voorganger in een andere slice ook die van die slice). Geef zijn deel A letterlijk aan Morpheus voor de concepten.

**Groottegrens.** Een slice heeft hoogstens 10 taken met plan; circa 4000 gewijzigde regels inclusief de plandocumenten is een richtlijn voor Atlas. Meldt Atlas "slice te groot", start hem dan met `architect-vertical-slices` om de slice te splitsen; het bijgewerkte sliceplan gaat opnieuw langs het akkoord op het sliceplan, met de keuze **toch bouwen** naast opsplitsen. Bij toch bouwen blijft het sliceplan zoals het was, leg je het grootte-akkoord vast in de stand en gaat Atlas verder met de slice zoals ze is. Na opsplitsen maakt Atlas ontwerp per slice en contract opnieuw of snijdt ze bij vóór het akkoord op het bouwcontract. Na 2 rondes zonder passende slice leg je het voor aan de gebruiker (escalatie). Meldt Morpheus meer dan 10 taken zonder grootte-akkoord, dan maakt hij geen items: terug naar Atlas.

**Routes bij "backlog gereed" en bij de toets van Atlas** (G-02.17):
| Bevinding | Naar |
| --- | --- |
| velden, concept of graaf; ontbrekend of verkeerd featurecriterium | Morpheus, items (ACT-02.11) |
| taakplan of hotspots | Morpheus, alleen de geraakte taken (ACT-02.62) |
| item boven de tekengrens van Jira | Morpheus (ACT-02.62): verwijzingen naar het model in plaats van overgenomen tekst; blijft het te groot, dan Atlas (taak opsplitsen) |
| testplan: ontbrekende of dubbele rij voor een afhankelijkheid, ontbrekende rij of bron | Trace (ACT-02.63) |
| contract, model, nieuwe klasse of methode, een AC zonder taak dat een taak nodig heeft, een scenario zonder markering, te groot | Atlas, implementatieplan (ACT-02.9); veranderen model, database, componentontwerp of een werkpakket, dan eerst de vragen van het bouwcontract over de gewijzigde keuzes |
| meer dan 10 taken met plan zonder grootte-akkoord | Atlas (ACT-02.9), met de route "slice te groot"; of **toch bouwen**: na het grootte-akkoord verder zoals bij "gereed" |

Na 2 rondes zonder resultaat leg je het voor aan de gebruiker (escalatie). Bij het akkoord op het backlog vraag je ook naar de pakketten, de afgeleide criteria en een model boven de grens (uit `itemplan`), naar de DoD van de feature, en het GOV-18-commentaar noemt een grootte-akkoord. Wijst de gebruiker het backlog af, dan gelden dezelfde routes.

**Begintak voor een wens:** Socrates analyseert de wens, Atlas toetst, akkoord op het analysepakket. Daarna deelt Atlas de wens op in slices en werkt hij zo nodig het ontwerp bij, met een ADR. Dat gaat als één pakket langs de akkoorden: het sliceplan altijd, het technisch ontwerp als het verandert, en de richting alleen als de architectuur of het profiel verandert of er een nieuw paginaontwerp is. Dan volgt de lus per slice.

Raakt een slice tijdens het program design het globale ontwerp, dan werkt Atlas eerst het ontwerp bij, met een ADR, en dat gaat langs de akkoorden; daarna gaat de lus verder.

**Planwijziging.** Kiest de gebruiker in het vragenoverzicht van de loop "planwijziging via Loop 1" voor een geparkeerde taak of een geparkeerd epic, dan start een doorloop zoals hierboven, met deze verschillen. Loopt er al een doorloop, dan komt de planwijziging bovenaan de uitbreidingslijst en start ze direct daarna.
- De plan-werkmap start vanaf de planbranch van het epic; de backlog-manager exporteert eerst de bestaande items van het epic uit Jira naar `.devloop/plan-<slice>/` als uitgangspunt van het concept.
- Atlas alleen als model, contract of werkpakketten veranderen, met eerst de vragen van het bouwcontract; Morpheus alleen voor de geraakte taken; Trace alleen als criteria veranderen.
- Backlog gereed over het hele epic, toets door Atlas, akkoord alleen voor de geraakte items.
- Alleen taken in To Do, geparkeerd of gestopt veranderen, plus nieuwe taken; een geraakt item dat al gemerged is, wordt een nieuwe taak "wijziging van <key>".
- Daarna in Loop 2 (`devloop:dev-loop-orchestration`): nieuwe commits op de planbranch → basis van de featurebranch verzetten, anders direct vrijgeven; een grootte-akkoord blijft gelden.

Een fase begint pas na een zichtbaar akkoord van de gebruiker op de vorige. Bij een uitbreiding sla je over wat al goedgekeurd is en niet verandert: Socrates bepaalt welke eisen veranderen, Atlas welke documenten.

## Een akkoord

1. **Indienen.** De maker zet het document op de documentlocatie (tijdens een doorloop in de plan-werkmap) en zijn vragen in het eindbericht: één per keuze, met advies en gevolg bij nee.
2. **Controle.** Start de controleur met de paden en de vragen: socrates-licht voor het werk van Socrates, atlas-licht voor het werk van Atlas, Atlas zelf voor de concepten van Morpheus (tegen model, klassediagram, contract en werkpakketten). Bevindingen gaan terug naar de maker met `SendMessage` (dezelfde agent hervatten); bij de concepten verwerkt Morpheus de opmerkingen van Atlas, met de routes hierboven. Houd de rondes bij in de stand. Ga door tot "volledig gecontroleerd" (bij Atlas: "geen opmerkingen").
3. **Uitgang.** Zijn er 2 controlerondes achter elkaar zonder voortgang (geen enkele bevinding opgelost), leg het dan voor aan de gebruiker, met beide standpunten. Geef zijn besluit door: doorgaan naar de vragen, herzien, of stoppen. Daarna begint de telling opnieuw. Bij de concepten heeft Atlas het laatste woord op technische punten; na 2 toetsrondes, of bij een conflict over iets niet-technisch, beslist de gebruiker.
4. **Vragen.** Stel de vragen met de vragendialoog (`AskUserQuestion`); draait de dev-loop (bouw of test), stel ze dan als bericht in de sessie en laat de planning van die slice wachten op het antwoord. Vorm: hoogstens 4 per dialoog, de aanbevolen optie eerst met "(Recommended)", elke vraag zelfstandig leesbaar met "Het gaat om" in gewone taal, advies en gevolg bij nee, en hoogstens één scherm. Zeg erbij of de controle "volledig gecontroleerd" gaf. Geen interne codes, tellingen of skills. Heeft de gebruiker eerst een vraag of opmerking, hervat dan de maker daarmee; die antwoordt, herziet zo nodig en dient opnieuw in.
5. **Antwoorden terug.** Geef alle antwoorden letterlijk terug aan dezelfde maker, met de datum, en leg vragen en antwoorden letterlijk vast in de stand. Heeft de gebruiker alle vragen beantwoord, meld dan expliciet dat het een akkoord is, ook als hij het advies niet volgde.
6. **Nacontrole.** Week een antwoord af van het advies, laat de controleur van de poort dan de verwerking nakijken voordat de status Goedgekeurd wordt. Bij bevindingen herstelt de maker de verwerking en volgt de nacontrole opnieuw. Na 2 nacontrolerondes zonder voortgang leg je het voor aan de gebruiker: doorgaan betekent de goedkeuring vastleggen, herzien betekent de verwerking herstellen. Volgde elk antwoord het advies, dan is er geen nacontrole.
7. **Goedgekeurd.** Na het akkoord en, als die er was, een geslaagde nacontrole zet de maker de status op `Goedgekeurd`. Levert de verwerking een nieuwe keuze op, dan wordt dat een nieuwe vraag, geen afkeuring. Klaar als de status Goedgekeurd is en het akkoord in de stand staat.

Wijst de gebruiker het document als geheel af, dan is het een **afkeuring**: geef de reden terug aan de maker, die herziet. Bij de derde afkeuring van hetzelfde document meldt de maker een escalatie; leg de gebruiker de opties voor en geef zijn besluit door. Daarna begint de telling opnieuw.

Een wijziging van iets wat al goedgekeurd is, gaat als wijzigingsverzoek langs dezelfde poort: eerst controle, dan een apart akkoord.

## De sessie tussen agents

Een toets of een vraag tussen Socrates en Atlas, of tussen Morpheus en Atlas, is één vaste sessie met één lopend verslag (`contextverslag.md`), dat de vrager na elke ronde bijwerkt.
- Geef elk bericht letterlijk door: de vragen van de vrager aan de ontvanger (start de ontvanger, of hervat hem binnen dezelfde ronde), de antwoorden terug aan dezelfde vrager. Elke nieuwe toetsronde is een nieuwe opdracht aan Atlas.
- Stelt de ontvanger (of de vrager bij zijn eigen punt) in de sessie een productvraag die nog niets goedgekeurds verandert, stel die dan direct aan de gebruiker en hervat de agent met het antwoord. Zo'n vraag telt niet als ronde. Verandert het antwoord iets goedgekeurds, dan wordt het een wijzigingsverzoek.
- Houd per ronde in de stand bij of er voortgang was. Na 2 rondes achter elkaar zonder voortgang leg je de open punten met beide standpunten en het advies voor aan de gebruiker, en geef je zijn besluit door. Daarna begint de telling opnieuw.
- Aan het eind bevestigt de ontvanger het verslag.

**Morpheus en Atlas:** één sessie per slice. Jij bundelt de vragen van Morpheus (ook die van meer runs per werkpakket) tot één verzoek aan Atlas; Atlas antwoordt met `architect-clarification`. Morpheus schrijft het verslag in de plan-werkmap en Atlas bevestigt het. Verandert een antwoord het model, dan gaat het via de routes hierboven naar Atlas (implementatieplan).

Ook jij kunt vrager zijn: is een werkpakket onduidelijk bij de controle van de concepten (backlog gereed, terugleescontrole), stel Atlas dan een vraag in zo'n sessie. Jij schrijft dan het verslag en Atlas bevestigt het.

Met de gebruiker zelf telt niemand rondes.

## Blokkade

Meldt een agent status geblokkeerd, leg de blokkade vast in de stand en los haar op: start de ander, vraag ontbrekende input via een sessie, of zorg voor het bestand. Hervat daarna de agent met de oplossing. Kun je de blokkade niet oplossen, of meldt een agent dezelfde blokkade een tweede keer, leg haar dan voor aan de gebruiker en voer zijn besluit uit.

## De opdracht aan een agent

Start elke agent met een zelfstandige opdracht: doel, wat al klaar en goedgekeurd is (met datum), welke documenten en ID's, en welke stap van de keten. Tijdens een doorloop noem je het absolute pad van de plan-werkmap: alle documentpaden zijn relatief aan die map, en in de hoofdworktree schrijft Loop 1 alleen in `.devloop/` (Morpheus in `.devloop/plan-<slice>/`). In de loop-sessie begint de beschrijving van elke Agent-aanroep van Loop 1 met `PLAN-<slice>` (bijvoorbeeld `PLAN-S03 testplan`). Zolang er gebouwd of getest wordt, lopen hoogstens 2 Loop 1-agents tegelijk, anders hoogstens 5. Herhaal geen documenten; verwijs naar paden. Elk eindbericht heeft Resultaat, Bestanden, Open vragen, Verzoek aan de ander en Status. Vraagt een agent iets van de ander, start de ander dan met dat verzoek en geef de uitkomst terug.

## Projectregels gaan voor

- Lees `CLAUDE.md`, `AGENTS.md`, `.claude/rules/` en `docs/README.md` van het project. Schrijft het project voor hoe ontwerpen worden goedgekeurd (bijvoorbeeld een ontwerp-poort, Mermaid in vaste bestanden, een API-contract altijd op een Artifact-pagina), volg dan die regels. Regels die alleen voor de bouw gelden, zoals leesmomenten voor code, gelden niet voor het voorwerk.
- Een ontwerppagina (HTML van `ontwerppagina` of de diagramscripts) publiceer je alleen als Artifact als de gebruiker erom vraagt, of als het project dat voorschrijft. Geef de URL terug aan de maker.

## Grenzen

- Je schrijft of wijzigt zelf geen eisen, ontwerpen of modellen.
- Een document is pas goedgekeurd na een expliciet akkoord van de gebruiker in deze sessie.
- Vragen van de agents geef je door zoals ze gesteld zijn; verduidelijk ze voor de gebruiker zonder de keuze te veranderen.
