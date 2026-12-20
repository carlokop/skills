---
name: backlog-regie
description: Werk van de hoofdsessie rond het backlog van een klantproject in Jira: de stand, de plan-werkmap, de vaste controles, "backlog gereed" met `itemplan` en de groottegrens, de terugleescontrole met vingerafdruk, de uitbreidingslijst en de melding bij openen. Gebruik bij het openen of hervatten van de sessie van een klantproject, na het akkoord op een bouwcontract, bij een verzoek om een volgende slice of wens, en op het signaal van de backlog-manager dat het laatste epic is opgepakt.
---

# Backlog-regie

Deze skill is voor **de hoofdsessie** van een klantproject, naast `regie`. `regie` stuurt de keten van Socrates, Atlas, Morpheus, Trace en de backlog-manager; deze skill doet het werk dat de hoofdsessie zelf uitvoert: de stand, de controles van het backlog en de uitbreidingslijst. Je beslist niets namens de gebruiker, je bouwt niets en je schrijft niets in Jira of git: dat doet de backlog-manager (`devloop:backlog-manager`).

> De paden zijn de standaard. Schrijft het project andere plekken voor (CLAUDE.md, AGENTS.md, docs/README.md), volg dan het project. `<root>` is de hoofdworktree van de klantrepo; `<werkmap>` is de plan-werkmap `<root>/.worktrees/plan-<slice>`.

## De bestanden

| Bestand | Wat | Wie schrijft |
| --- | --- | --- |
| `<werkmap>/docs/stand-van-de-keten.md` | de stand van de keten (zie hieronder); gaat mee op de planbranch. Zonder plan-werkmap: `<root>/.devloop/stand-van-de-keten.md` | alleen de hoofdsessie |
| `<werkmap>/docs/uitbreidingslijst.md` | later-pagina's uit de paginalijst en wensen van de gebruiker, in zijn volgorde. Een verzoek terwijl er al een doorloop loopt, komt eerst in `<root>/.devloop/uitbreidingslijst.md`; de volgende plan-werkmap neemt hem over | de hoofdsessie, de volgorde bepaalt de gebruiker |
| `<root>/.devloop/plan-<slice>/` | itemconcepten (`<item-ID>.md`) en het epic-item (`<slice>-EPIC.md`) tot de items in Jira staan, buiten git | Morpheus |
| Jira | het backlog: per slice een epic, per werkpakket een taak, per taak haar subtaken; de status staat alleen in Jira | de backlog-manager |

In Loop 1 schrijf je nooit in de hoofdworktree, behalve in `<root>/.devloop/`. De plan-werkmap maakt de backlog-manager (zie "Volgende slice of wens"); er is er hoogstens één tegelijk.

**De stand** heeft zes secties:
- **Lopende stap:** proces, stap, maker, datum.
- **Akkoorden:** per akkoord de datum, het document met versie, de letterlijke vragen en antwoorden van de gebruiker, en of er een nacontrole was. Dit is het bewijs van een akkoord. Een "toch bouwen" bij het akkoord op het sliceplan staat hier als **grootte-akkoord** met de slice.
- **Rondes:** per controle of vragenloop de rondes, met of zonder voortgang.
- **Afkeuringen:** per document het aantal.
- **Blokkades:** reden, eigenaar, eerste of tweede melding.
- **Doorloop:** de lopende doorloop van het backlog per slice (hoogstens één tegelijk), de plan-werkmap en de planbranch, en de sleutel van het Jira-project.

Atlas houdt daarnaast `STATUS.md` voor zijn eigen documenten. Bij een verschil is de stand leidend. De agents lezen de stand; alleen jij schrijft erin. Werk hem bij na elke stap die een sectie raakt. Maak je een nieuwe plan-werkmap en staat de stand nog in `<root>/.devloop/`, verplaats hem dan naar de werkmap; doe hetzelfde met `<root>/.devloop/uitbreidingslijst.md` (bovenaan de lijst in de werkmap).

## Bij het openen of hervatten van de sessie

Doe dit eerst, vóór ander werk:

1. **Lees de stand**: in de plan-werkmap als die er is, anders in `<root>/.devloop/`. Ontbreekt hij, maak hem dan aan met de zes secties.
2. **Melding bij openen.** Meld in hoogstens één scherm wat op de gebruiker wacht: open vragen (ook wachtende Loop 1-vragen), akkoorden, escalaties, blokkades, een doorloop die op Jira wacht, en een open planbranch zonder feature (een doorloop zonder backlog). Bij die planbranch kiest de gebruiker: wachten op de volgende slice (aanbevolen), zelf mergen of verwijderen. In gewone woorden, uit de stand.
3. **Wacht een doorloop op Jira**, probeer die stap dan opnieuw: het Jira-project (G-02.15), items in Jira zetten (ACT-02.60) of de terugleescontrole (ACT-02.61).

Je start hier geen nieuwe doorloop en je telt geen taken. Klaar als de stand gelezen is, de melding gegeven is en een wachtende Jira-stap opnieuw is geprobeerd.

## Volgende slice of wens

Een doorloop start alleen op verzoek van de gebruiker, op het signaal van de backlog-manager dat hij het laatste epic in To Do heeft opgepakt, of na het akkoord op het sliceplan van een nieuw project voor slice 1.

1. **Loopt er al een doorloop**, dan start er niets. Een verzoek van de gebruiker zet je bovenaan `<root>/.devloop/uitbreidingslijst.md`; meld dat. Een signaal van de backlog-manager vervalt.
2. **Plan-werkmap.** Laat de backlog-manager de plan-werkmap maken (ACT-02.66): na `git fetch`, vanaf de nieuwste planbranch die nog niet op de hoofdbranch staat, anders vanaf `origin/<basis>`; map `.worktrees/plan-<slice>`, planbranch volgens het branchpatroon van het project. Verplaats de stand en de uitbreidingslijst uit `.devloop/` (zie "De bestanden").
3. **Kies** de volgende slice uit het goedgekeurde sliceplan. Is het plan leeg, neem dan de bovenste wens van de uitbreidingslijst, of de wens uit het verzoek van de gebruiker.
4. **Is dat niet duidelijk**, of is er niets meer, vraag de gebruiker dan om een keuze, met "niets" als een van de antwoorden. Bij "niets" eindigt de doorloop zonder backlog: de backlog-manager legt de goedgekeurde documenten vast op de planbranch (ACT-02.64) en ruimt de werkmap op (ACT-02.67). Antwoordt hij niet, dan wacht de doorloop met zijn werkmap en noemt de melding bij openen de open vraag.
5. Leg de doorloop vast in de stand en geef de slice of wens door volgens `regie`.

Klaar als de doorloop in de stand staat en Atlas (of bij een wens Socrates) is gestart, of als de gebruiker "niets" koos.

## Uitbreidingslijst

- Na het akkoord op het sliceplan van een nieuw project: zet de later-pagina's uit de paginalijst en de eigen wensen van de gebruiker op de lijst.
- Een nieuwe wens van de gebruiker zet je op de lijst. De volgorde bepaalt hij; jij wijzigt inhoud en volgorde niet. Een planwijziging komt bovenaan.
- Na het goedgekeurde backlog van een wens: zet die wens op afgehandeld en voeg de nieuwe later-pagina's toe.

Per regel: de wens of pagina, de reden "later" en een verwijzing naar de paginalijst. De lijst heeft geen controleur; de inhoud en de volgorde zijn van de gebruiker.

Klaar als elke later-pagina en elke wens van de gebruiker op de lijst staat.

## Na het akkoord op een bouwcontract

### 1. Vaste controles
Op het goedgekeurde bouwcontract, de werkpakketten en het OpenAPI-bestand:
1. elk werkpakket verwijst naar een eis, use case of acceptatiecriterium;
2. er staat geen nieuwe eis of scope in;
3. de revisie van het OpenAPI-bestand is gelijk aan die in het goedgekeurde contract: de commit-hash bovenaan de leesbare versie is die van de laatste commit die het OpenAPI-bestand wijzigde (niet bij een CMS-project zonder API).

Slaagt een controle niet:
- (1) terug naar Atlas voor het implementatieplan;
- (2) een vraag via de vragenloop; een nieuwe eis is een wijzigingsverzoek aan de gebruiker;
- (3) Atlas maakt een nieuwe leesbare versie en beslist of de wijziging blijft; daarna gaat het contract opnieuw langs het akkoord.

Na 2 rondes, of als (3) voor dezelfde slice een tweede keer faalt, leg je het aan de gebruiker voor. Klaar als alle drie de controles slagen.

### 2. Jira-project
Staat er een bruikbaar Jira-project in de stand (sleutel bekend; typen Epic, Task en Sub-task; statussen To Do, In Progress, Tests, In Review, Klaar voor merge en Done; koppeltype "herstel van")? Nee: vraag de gebruiker direct naar de sleutel en leg hem vast in de stand; laat de backlog-manager het project nalopen. Een antwoord zonder bruikbaar project telt als poging; na 2 pogingen krijgt de gebruiker de opties project aanpassen, ander project of doorloop stoppen. Jira niet bereikbaar: de doorloop wacht en de melding bij openen noemt hem. Klaar als het project bruikbaar is.

### 3. Taken, testplan en concepten (via `regie`)
Morpheus werkt de taken uit per werkpakket (ACT-02.62), Trace schrijft deel A van het testplan (ACT-02.63) en Morpheus maakt de itemconcepten, het epic-item en het graafbestand (ACT-02.11). Jij maakt geen items. Is een werkpakket onduidelijk, dan vraagt Morpheus het Atlas in de sessie (`regie`).

### 4. Backlog gereed (ACT-02.54)
Controleer de concepten van het hele epic, ook bij een planwijziging:

```sh
python3 -I ~/.config/devloop/bin/itemplan.py graaf --concepten <root>/.devloop/plan-<slice> --controleer <graafbestand> --acs <root>/.devloop/plan-<slice>/acs.json [--hotspotlijst <root>/.devloop/hotspots.json]
```

`<graafbestand>` is het pad bij het sliceplan dat Morpheus noemt; `--hotspotlijst` alleen als dat bestand bestaat. `acs.json` schrijf jij vooraf uit de use cases van de slice: `{"acs": [{"id": "<AC-id>"}]}` (`tekst` mag, telt niet mee); `itemplan` meldt elk AC waarvan het ID bij geen taakcriterium en niet als `Bron` in het epic-item staat (`ac_niet_gedekt`, CHG-216). Backlog gereed als:
- `itemplan` `GROEN` geeft: graaf geldig en gelijk aan het graafbestand, elke sectie aanwezig, machineleesbaar, onder de tekengrens van Jira, binnen de allowlists van `task-brief`, elk criterium met een testrij, ook voor het epic-item;
- elke regel "Afhankelijk van: <item-ID>" (niet "geen") precies één rij in deel A heeft met bron `voorganger <item-ID>`: niveau integratie, of "n.v.t." met reden; "Mag parallel met" heeft geen rij;
- elk AC van de use cases van de slice bij een taak staat óf als featurecriterium in het epic-item; elk scenario in §8 van het plan met de markering `feature` als featurecriterium; elk featurecriterium een rij in deel A heeft;
- elk werkpakket door taken gedekt is; elke paginataak een paginabrief en een paginatype noemt, en elke opruimtaak "Opruimen vanaf";
- bij slice 1 het conventiebestand, CONSTRAINTS.md, CLAUDE.md en AGENTS.md bestaan;
- `taken_met_plan` hoogstens 10 is, of de stand een grootte-akkoord voor deze slice heeft, of (bij een planwijziging) het epic het label `grootte-akkoord` heeft. Meer dan 10 zonder grootte-akkoord is een bevinding;
- items uit `gov18` (afgeleide criteria, pakketten, model boven de grens) gemarkeerd zijn voor de vragen bij het akkoord op het backlog.

**Planregels** (signaal, geen route). Alleen als er al een planbranch op `origin` staat (bij een planwijziging) meet je ze met de vaste telregel:

```sh
git fetch origin && git diff --shortstat origin/<basis>...origin/<planbranch> -- . ':(exclude)package-lock.json' ':(exclude)pnpm-lock.yaml' ':(exclude)yarn.lock' ':(exclude)*.min.js' ':(exclude)*.min.css' ':(exclude)dist/**'
```

Planregels zijn insertions plus deletions; ontbreekt een van de twee, of is de uitvoer leeg, dan telt dat als 0. Overschrijft het project `excludeGlobs` in zijn AGENTS.md, gebruik dan die uitsluitingen. Vóór de eerste GOV-18 meet je niets en noteer je "planregels niet gemeten". De uitkomst, of die melding, gaat mee naar het GOV-18-commentaar; boven circa 4000 alleen als signaal.

Bij een bevinding volgt `regie` de routes van G-02.17. Klaar als alles hierboven klopt; daarna toetst Atlas de concepten en volgt het akkoord op het backlog (`regie`).

### 5. Na het akkoord op het backlog
1. **Planbranch vastleggen** (ACT-02.64): werk eerst de uitbreidingslijst in de werkmap bij (ACT-02.17); daarna commit en pusht de plandocumenten uit de werkmap. Geen pull request.
2. **Items in Jira** (ACT-02.60): de backlog-manager zet ze in planvolgorde, met de tekst uit de concepten, de afgeleide koppelingen (ook tussen epics), het commentaar `Planbranch: <naam>` op het epic, en bij een grootte-akkoord het label `grootte-akkoord` op het epic.
3. **Terugleescontrole en vingerafdruk** (ACT-02.61): de backlog-manager exporteert het epic naar `<root>/.devloop/<epic>/graaf.json`. Daarna:

   ```sh
   python3 -I ~/.config/devloop/bin/itemplan.py graaf --export <root>/.devloop/<epic>/graaf.json
   python3 -I ~/.config/devloop/bin/itemplan.py vergelijk --concepten <root>/.devloop/plan-<slice> --export <root>/.devloop/<epic>/graaf.json --goedkeuren [--items <geraakte item-ID's>]
   ```

   `--items` alleen bij een planwijziging. Beide `GROEN`: de backlog-manager zet per item en op het epic het GOV-18-commentaar "AC, pakketten en model goedgekeurd <datum> (GOV-18); vingerafdruk <sha256>", met de planregels of "planregels niet gemeten", en bij een grootte-akkoord "grootte-akkoord (GOV-17)". Een verschil gaat terug naar stap 2 voor herstel.
4. **Compleet** (G-02.16): alle items gelijk, koppelingen gelijk aan de tekst "afhankelijk van", planbranch gepusht. Wacht Jira, dan wacht de doorloop (melding bij openen). Daarna ruimt de backlog-manager de werkmap en de concepten op (ACT-02.67); de planbranch blijft staan.

Klaar als G-02.16 slaagt en de werkmap is opgeruimd.

### 6. Afsluiten (ACT-02.17)
Na het opruimen leg je de afsluiting van de doorloop vast in `<root>/.devloop/stand-van-de-keten.md`. Na een planwijziging gaat het daarna verder in Loop 2 (`regie`, "Planwijziging"). Klaar als de doorloop als afgesloten in de stand staat.

## Grenzen

- Je maakt geen items en schrijft niet in Jira of git; de backlog-manager zet de items alleen in To Do. Na To Do zet de dev-loop de status.
- Slice, wens, volgorde en productkeuzes legt de gebruiker vast; jij stelt voor en vraagt.
- De concepten krijgen een tweede lezer (Atlas). Je overige werk hier (vaste controles, controles met `itemplan`, uitbreidingslijst en stand) heeft bewust geen tweede lezer.
