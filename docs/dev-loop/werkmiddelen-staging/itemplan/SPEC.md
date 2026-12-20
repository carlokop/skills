# itemplan – bouwspecificatie

**Status:** Goedgekeurd (2026-12-17, Carlo), voor de bouw door Neo, test-first. Hoort bij [ADR-010](../../10-adr/ADR-010-itemplan-en-jira-als-bron.md) (Geaccepteerd). Rust op CHG-215 v0.9 (§7.1, §8, §9.1, §9.4, §11 en §13 punt 4) en op de proef OPEN-237.

Bouw alleen wat hier staat; §10 noemt wat buiten de scope valt.

## 1. Doel
Eén werkmiddel met drie opdrachten:

| Opdracht | Stap | Wie | Doel |
|---|---|---|---|
| `graaf` | ACT-02.11, ACT-02.54 (concepten); ACT-02.61, PRC-30 X10 (export) | Morpheus (alleen concepten), AGT-08 | sjabloon en graaf controleren; graafbestand maken of vergelijken |
| `vergelijk` | ACT-02.61; XP23 "huidige tekst accepteren" (vraag 18) | AGT-08 | concept tegen Jira-tekst, vingerafdrukken, lokale kopie schrijven; na akkoord de nieuwe lokale kopie |
| `brief` | ACT-37.17, XP23 | AGT-08 | vingerafdruk controleren en de taakbrief maken (bouwer of Trace) |

Het werkmiddel:
- schrijft nooit in Jira of git;
- start geen proces (geen `subprocess`, geen `os.system`, geen shell);
- gebruikt geen netwerk;
- voert geen inhoud uit.

## 2. Conventies
### Aanroep en tests
- Eén bestand `itemplan.py`, alleen de standaardbibliotheek. Aanroep: `python3 -I itemplan.py <opdracht> ...`.
- Tests in `test_itemplan.py` (unittest), te draaien met `python3 -I test_itemplan.py`. Ze werken in `tempfile.mkdtemp()`; vaste invoer staat in `fixtures/`.

### Uitvoer
JSON op stdout (`ensure_ascii=False, indent=2`), altijd met deze velden:
- `opdracht`;
- `uitkomst` (een woord in kleine letters, per opdracht);
- `uitslag` in hoofdletters, zoals bij de gate-runner: `GROEN` (exit 0), `ROOD` (exit 1) of `FOUT` (exit 2).

Ook een invoerfout geeft JSON: `{"opdracht": ..., "uitkomst": "invoerfout", "uitslag": "FOUT", "reden": "..."}`. Dat geldt ook voor:
- `-h` of `--help`, een onbekende optie en een ontbrekende opdracht. Er komt geen helptekst;
- elke onverwachte fout (exception). Dan is `reden` alleen het type van de fout, zonder traceback; uitslag `FOUT`, exit 2.

Op stdout komt nooit iets anders dan dit JSON-object.

### Exitcodes
| Code | Betekenis |
|---|---|
| 0 | geldig, gelijk of gemaakt |
| 1 | inhoudelijk negatief |
| 2 | invoerfout |

Dit sluit aan op `worktree-lifecycle` (1 geweigerd, 2 invoerfout).

### Bevinding
Overal dezelfde vorm: `{"soort": "...", "taken": ["<key of item-ID>", ...], "veld": "<veld of sectie>" | null, "detail": "..."}`.

### Lezen
De invoer komt uit Jira en is niet te vertrouwen. Regels:
- openen met `O_RDONLY|O_NONBLOCK|O_NOFOLLOW`; daarna `fstat`: alleen een gewoon bestand;
- strikt UTF-8;
- grenzen: een itembestand, carry-over of bevindingen hoogstens 128 KB (30.000 UTF-16-eenheden × 3 bytes plus marge); `graaf.json` en de hotspotlijst hoogstens 16 MB;
- hoogstens 500 items per graaf: concepten in de map, of `taken` plus `buiten_epic` in `graaf.json`. Meer is een invoerfout, ook bij `vergelijk`;
- hoogstens 1.000 ingangen (`verwachte_bestanden` plus `hotspots`, over alle planitems samen) per graaf. Meer is een invoerfout (exit 2), gemeld vóór de overlapcontrole (H-1);
- hoogstens 512 tekens per ingang in `verwachte_bestanden` en `hotspots`. Een langere ingang geeft `item_ongeldig`, en het item doet dan niet mee in de overlap (H-6, §4.3);
- een fout of een bestand boven de grens geeft exit 2.

### Schrijven
- `--uit`: met `O_CREAT|O_EXCL|O_NOFOLLOW`; een bestaand bestand wordt nooit overschreven.
- `--schrijf` en de lokale kopie: atomair, via een tijdelijk bestand in dezelfde map en daarna `os.replace`.
- `--schrijf` (graafbestand, O1 en H-2): alleen naar een bestand `*.md` waarvan het echte pad (na `realpath` van de map) onder `<root>/.worktrees/plan-<slice>/` ligt.
  - `<root>` is de map boven `.devloop` van `--concepten`: concepten staan in `<root>/.devloop/plan-<slice>/`. Ligt `--concepten` niet zo, dan mag `--schrijf` niet.
  - `<slice>` is het veld `slice` van de concepten.
  - Een `.worktrees/plan-<slice>/` van een ander project telt dus niet. Dat is de plan-werkmap van CHG-215 §7.1, en dezelfde grens als het Write-recht van Morpheus. Een ander doel, of een doel dat een symlink is, geeft een invoerfout.
- Een doel dat een symlink is, wordt geweigerd. Een map `goedgekeurd/` die een symlink is, ook. Het werkmiddel maakt alleen `goedgekeurd/` zelf aan, met `os.mkdir`; andere mappen moeten al bestaan.

### Namen in paden
Een naam komt pas in een pad als hij past:
- **item-ID:** `^[A-Z][A-Z0-9]*-[A-Z0-9]+$`, bijvoorbeeld `S03-004` of `S3-T2`;
- **Jira-key:** `^[A-Z][A-Z0-9]+-[0-9]+$`.

**Item-ID uit de titel:** `^(?P<id>[A-Z][A-Z0-9]*-[A-Z0-9]+) – \S`, met U+2013 als scheidingsteken, met spaties ervoor en erna. Een andere vorm betekent: geen item-ID in de titel.

### Constanten
`WAARSCHUWING_TEKENS = 20000` en `BLOKKADE_TEKENS = 30000` (§4.5). Carlo heeft ze goedgekeurd op 2026-12-17. Een wijziging gaat via een CHG.

## 3. Bestanden
### 3.1 Itemconcept (Loop 1; schrijver Morpheus)
Pad: `.devloop/plan-<slice>/<item-ID>.md`, één bestand per item.
- Regel 1 is `# <titel>`, regel 2 is leeg, de rest is de beschrijving precies zoals die naar Jira gaat.
- De titel is `<item-ID> – <naam>`.
- Alleen bestanden waarvan de naam past op `<item-ID>.md` tellen. Andere bestanden worden genegeerd.
- Een bestand `<slice>-EPIC.md` is het epic-item (§4.6), geen planitem: het telt niet in `taken_met_plan` en is geen knoop in de graaf.

### 3.2 `graaf.json` (export door AGT-12/AGT-32)
Pad: `.devloop/<epic>/graaf.json`, in de hoofdworktree, voor ACT-02.61 en ACT-30.11. De mapnaam `<epic>` is een Jira-key en is gelijk aan het veld `epic`; anders exit 2.
```json
{
  "epic": "PROJ-1",
  "taken": [
    {"key": "PROJ-12", "titel": "S03-004 – Factuur versturen", "statuscategorie": "new",
     "beschrijving": "<markdown uit Jira>", "geblokkeerd_door": ["PROJ-11", "PROJ-5"]}
  ],
  "buiten_epic": [
    {"key": "PROJ-5", "titel": "S02-003 – PDF-generator", "epic": "PROJ-0", "statuscategorie": "done"}
  ]
}
```
- `taken`: alle taken van het epic, zonder subtaken.
- `statuscategorie`: `new`, `indeterminate` of `done`.
- `buiten_epic`: elke taak buiten het epic waarnaar een koppeling "wordt geblokkeerd door" wijst, met haar epic, of `null` zonder epic.
- `epic_item` (optioneel, CHG-216 §12 punt 3): `{"key": "<epic>", "titel": "<slice>-EPIC – <doel>", "beschrijving": "<markdown uit Jira>"}`. Het epic zelf, niet een van de `taken`. `key` is gelijk aan `epic`; anders exit 2. Ontbreekt het veld, dan is er geen epic-item.
- Onbekende sleutels worden genegeerd, ook `commentaren`.
- Ontbreekt een sleutel uit het voorbeeld, of heeft hij een verkeerd type, dan is dat exit 2.

### 3.3 Export per taak (AGT-32 in M1)
Pad: `.devloop/<epic>/<taak>/item.md`, met de beschrijving letterlijk uit Jira (ACT-37.17).
- Een export is geen bron. Een nieuwe export vervangt hem.
- `epic` en `taak` (de key) komen uit het pad: de bovenliggende map en de map daarboven. Beide moeten Jira-keys zijn; anders exit 2.

**Epic (ACT-34.1):** het exportpad van het epic is `.devloop/<epic>/<epic>/item.md` (epic en taak zijn dezelfde key). Dat past op deze regels; `vergelijk --controleer` (§6.2 C) gebruikt het.

**Wat AGT-32 minimaal extra levert:** de sha256 uit het laatste commentaar op de taak met `vingerafdruk <64 hex>`, of `geen`. Hij zet die in zijn eindbericht van M1. AGT-08 geeft hem door als `--commentaar`. Meer is niet nodig.

### 3.4 Lokale kopie
Pad: `.devloop/<epic>/goedgekeurd/<item-ID>.md`, in de hoofdworktree, naast `graaf.json`. ACT-02.67 ruimt alleen `.worktrees/plan-<slice>` en `.devloop/plan-<slice>/` op, deze map dus niet.
- **Inhoud:** de genormaliseerde beschrijving (§5) in UTF-8. De vingerafdruk is de sha256 van precies die bytes.
- **Waar de map vandaan komt:**
  - `vergelijk` (A) leidt haar af uit `--export` (dezelfde map);
  - `vergelijk --accepteer` en `brief` leiden haar af uit het pad van `item.md` (twee mappen hoger, `.devloop/<epic>/`).

  Er is geen optie voor.
- **Epic-item:** de kopie heet `goedgekeurd/<slice>-EPIC.md`, met dezelfde regels (vingerafdruk over de hele beschrijving).
- **Overschrijven:** alleen door `vergelijk --goedkeuren` en `vergelijk --accepteer`. Het is een toestandsbestand.

### 3.5 Hotspotlijst (serie)
- **Ingebouwd** (ASM-139, CHG-215 §13): `global.json`, `nuget.config`, `*.csproj`, `Directory.Packages.props`, `packages.lock.json`, `package.json`, `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `**/Migrations/**`, `**/migrations/**`.
- **Aanvulling per project** (optioneel): `--hotspotlijst PAD`, JSON `{"serie": ["glob", ...]}`. Dat is bijvoorbeeld het contract met de gegenereerde client, of een schema. Het projectbestand vult de ingebouwde lijst aan; het vervangt haar niet.
- Ontbreekt de sleutel `serie`, dan komt er niets bij. Dat is geen fout.
- Registratiebestanden worden niet gebruikt. Daarvoor geldt de regel voor gedeelde bestanden (§6.1).

### 3.6 Graafbestand (naslag bij het sliceplan)
Het pad geeft de aanroeper op, in de plan-werkmap (§2 "Schrijven"). De inhoud is deterministisch:
````
# Graaf <slice>

Gemaakt met `itemplan graaf` uit de itemconcepten. Naslag; de bron is Jira (ADR-010).

```mermaid
flowchart TD
  S02_004["S02-004 (andere slice)"]
  S03_001["S03-001"]
  S03_004["S03-004"]
  S02_004 --> S03_004
  S03_001 --> S03_004
```
````
- `<slice>` is het veld `slice`. Alle concepten moeten hetzelfde `slice` hebben; anders volgt de bevinding `item_ongeldig`, veld `slice`.
- Knoop-id: het item-ID, met elk teken buiten `[A-Za-z0-9]` vervangen door `_`.
- Eerst de knopen, gesorteerd op item-ID; daarna de pijlen voorganger → opvolger, gesorteerd op (voorganger, opvolger).
- Een voorganger buiten de concepten krijgt het label `(andere slice)`.
- Het bestand eindigt op één `\n`.

## 4. Itemsjabloon
De titel staat niet in de beschrijving. Tussen twee regels "Afhankelijk van" of "Mag parallel met" staat een lege regel, zodat Jira ze niet samenvoegt.

````
Afhankelijk van: S03-001 – de PDF-generator moet bestaan voordat de mail hem kan meesturen.

Afhankelijk van: S02-004 – gebruikt `IMailKanaal` uit slice 2.

Mag parallel met: S03-003 – beide wijzigen `src/Program.cs` (registratie); conflict lost de bouwer op.

```yaml
item: "S03-004"
slice: "S03"
werkpakket: "WP-3.2"
werkpakket_pad: "docs/architecture/implementation-plans/slice-03.md#wp-32"
stack: "dotnet"
ui_impact: "none"
developer_variant: "neo"
variant_reden: "gewone servicelogica"
risico_triggers:
  - "2"
skills_required:
  - "test-driven-development"
  - "verification-before-completion"
  - "ponytail:ponytail"
  - "stack-dotnet"
verwachte_bestanden:
  - "src/Facturen/FactuurVerzender.cs"
  - "db/migrations/20261220_factuur_mail.sql"
hotspots:
  - "db/migrations/2026*_factuur_mail.sql"
gebruikt_door:
  - "S03-006"
database: "plan §5, tabel factuur_verzending (nieuw)"
contract: "contract.yaml#/paths/~1api~1facturen~1{id}~1verstuur"
controlecommando:
  - "dotnet build -warnaserror"
  - "dotnet test"
lees_eerst:
  - "docs/architecture/model/klassediagram.md#facturen"
criteria:
  - id: "AC-1"
    tekst: "Een verstuurde factuur krijgt status 'verzonden' en een tijdstempel"
    afgeleid: false
  - id: "AC-2"
    tekst: "Bij een ongeldig e-mailadres volgt 422 met code `FACTUUR_ADRES`"
    afgeleid: true
```

## Doel
Een factuur per e-mail versturen. De status wordt bijgehouden.

## Klassen en methoden
| Klasse | Methode | Zichtbaarheid | Bron |
| --- | --- | --- | --- |
| `FactuurVerzender` | `Task<Result> VerstuurAsync(Guid factuurId, CancellationToken ct)` | public | klassediagram#facturen |

## Taakplan
1. Test eerst: `VerstuurAsync_zet_status_verzonden`.

## Buiten scope
PDF maken.

## Open vragen

## Extra DoD
Algemeen: zie `CONSTRAINTS.md`. Extra:
- [ ] Geen e-mailadres in de log.

## Subtaken
geen

## Testplan deel A
| AC-id | niveau | case-type |
| --- | --- | --- |
| AC-1 | unit | happy |
| AC-2 | integratie | fout, grens |
| voorganger S03-001 | integratie | happy |
| voorganger S02-004 | n.v.t. | alleen gedeeld bestand, geen gebruik van de code |
````
Dit voorbeeld is ook de vaste invoer voor T-11 en T-39. Het staat als `fixtures/sjabloon-S03-004.md` (alleen de beschrijving).

### 4.1 Regels "Afhankelijk van" en "Mag parallel met"
- **Vorm:** een regel buiten codeblokken die, na de witruimte vooraan, begint met `Afhankelijk van: ` of `Mag parallel met: `, gevolgd door `<item-ID> – <reden>`.
  - Het scheidingsteken is ` – ` (U+2013).
  - De reden is niet leeg.
  - Per regel staat één item-ID.
- **"geen":** een planitem heeft minstens één regel `Afhankelijk van:`. Zonder voorganger is dat precies één regel `Afhankelijk van: geen`, en dan geen andere regel `Afhankelijk van:`.
- **Fouten:** een verwijzing naar zichzelf, en hetzelfde item-ID twee keer.
- **"Mag parallel met" naar een onbekend item-ID:** geen bevinding. De regel wordt genegeerd; hij heft alleen `gedeeld_bestand` op tussen twee bestaande items.
- **Taak zonder plan:** een item zonder ```` ```yaml ````-blok. Voor zo'n taak gelden de regels hierboven niet.

### 4.2 YAML-vorm (beperkt)
- Precies één omheind blok met infostring `yaml`.
- Toegestane regels:
  - `sleutel: "string"`;
  - `sleutel: true` of `sleutel: false`;
  - `sleutel: []`;
  - `sleutel:` gevolgd door lijstregels: `  - "string"`, of `  - sleutel: <scalar>` met vervolgregels `    sleutel: <scalar>` (een lijst van maps).
- Een sleutel past op `[a-z_]+`.
- Een string is een JSON-stringliteral (`json.loads`), zonder stuurtekens.
- Lege regels mogen.
- **Fout:**
  - commentaar, ankers en flowstijl (behalve `[]`);
  - enkele aanhalingstekens, getallen en tabs;
  - andere inspringing;
  - een dubbele sleutel.

### 4.3 Velden
| Veld | Type | Verplicht | Controle |
|---|---|---|---|
| `item` | string | ja | item-ID; gelijk aan de bestandsnaam (concept) of het item-ID in de titel (export) |
| `slice` | string | ja | niet leeg |
| `werkpakket`, `werkpakket_pad` | string | ja | het pad is een pad |
| `stack` | string | ja | `dotnet`, `nextjs` of `overig` |
| `ui_impact` | string | ja | `none`, `minor` of `major` |
| `developer_variant`, `variant_reden` | string | ja | `neo-licht`, `neo` of `neo-diep`; de reden is niet leeg |
| `voorbeeld` | string | bij `neo-licht` | niet leeg |
| `risico_triggers` | lijst string | ja (mag `[]`) | elk `"1"`..`"6"` (de zes van `risk-triggers`); niet dubbel |
| `skills_required` | lijst string | ja | binnen de allowlist van `task-brief` |
| `verwachte_bestanden` | lijst string | ja, niet leeg | pad |
| `hotspots` | lijst glob | ja (mag `[]`, ASM-139) | pad; globtekens mogen |
| `gebruikt_door` | lijst item-ID | ja (mag `[]`) | item-ID |
| `database`, `contract` | string | ja, ook bij P1 | niet leeg; `"geen"` mag |
| `controlecommando` | lijst string | ja, niet leeg | elk past op `^[A-Za-z0-9_./:=,@+ -]+$` |
| `pakketten` | lijst string | nee | `naam@versie` |
| `paginabrief`, `paginatype` | string | als `ui_impact` ≠ `none` en er geen `markering` is | niet leeg |
| `opruimen_vanaf` | string | nee | niet leeg |
| `markering` | string | nee | alleen `"na akkoord frontend"` |
| `model_boven_grens` | bool | nee (standaard `false`) | markering voor GOV-18 (ASM-136) |
| `lees_eerst` | lijst string | ja (mag `[]`) | pad |
| `criteria` | lijst maps `id`, `tekst`, `afgeleid` | ja, niet leeg | `^AC-[0-9]+$` en uniek; tekst niet leeg; `afgeleid` is een bool |

- **Pad:** relatief, zonder `..`-segment, niet beginnend met `/` of `~`, en zonder `\`.
- **Hoogstens 50 ingangen per item (H-1):** `verwachte_bestanden` en `hotspots` samen. Daarboven volgt de bevinding `te_veel_ingangen`, met `veld` = `verwachte_bestanden`. Zo'n item doet niet mee in `gedeeld_bestand` en `serie_hotspot`. Dit geldt ook in de exportmodus.
- **Hoogstens 512 tekens per ingang (H-6)** in `verwachte_bestanden` en `hotspots`. Een langere ingang geeft `item_ongeldig`, met `veld` = het veld van die ingang. Het item doet dan niet mee in `gedeeld_bestand` en `serie_hotspot`. Dit geldt ook in de exportmodus.
- **Hoogstens 1.000 ingangen per graaf (H-1),** over alle planitems samen. Meer is een invoerfout (exit 2, §2). Die wordt vóór de overlapcontrole gemeld, zodat de rekentijd begrensd blijft.
- **Onbekende sleutel:** een bevinding.
- **Allowlist `skills_required`:** een kopie van `agents/devloop/skills/task-brief/SKILL.md`, sectie "Allowlist for `skills_required`". T-49 controleert dat de kopie gelijk is.
- **Exportmodus** (`graaf --export`): daar zijn alleen `item`, `verwachte_bestanden` en `hotspots` verplicht, en alleen de regels van §4.1 en §4.2 gelden. Ontbreekt een van die drie velden, of klopt de vorm niet, dan volgt de bevinding `item_ongeldig` met `veld`. Andere velden worden daar niet getoetst; een bewerkt item hoort bij XP23 (per taak), niet bij X10 (het hele epic).

### 4.4 Secties
Elke kop staat precies één keer als regel `## <kop>`, buiten codeblokken:
- `Doel`
- `Klassen en methoden`
- `Taakplan`
- `Buiten scope`
- `Open vragen`
- `Extra DoD`
- `Subtaken`
- `Testplan deel A`

Een sectie loopt tot de volgende `## `-kop, of tot het einde.

**Testplan deel A** is een tabel met de kolommen `AC-id | niveau | case-type`:
- elk criterium heeft minstens één rij;
- een rij voor een onbekende AC is een bevinding;
- `niveau` is `unit`, `integratie` of `e2e`;
- `case-type` is een kommalijst uit `happy`, `grens` en `fout`.

**Voorgangersrij (CHG-216):** een rij met AC-id `voorganger <item-ID>` hoort bij een regel "Afhankelijk van: <item-ID>" (ASM-157).
- Het item-ID moet in een regel "Afhankelijk van" staan. Staat het er niet (ook als het alleen in "Mag parallel met" staat), dan is het een bevinding: "Mag parallel met" krijgt geen rij.
- `niveau` is `integratie`, met een `case-type` zoals hierboven; of `n.v.t.`, met de reden in de kolom `case-type` (niet leeg).
- Per afhankelijkheid hoogstens één rij (twee rijen is een bevinding). Een voorgangersrij telt niet als rij voor een criterium en is geen "onbekende AC".
- **Volledigheid:** in de conceptmodus (Loop 1, ACT-02.54) heeft elke afhankelijkheid precies één rij; een ontbrekende rij is een bevinding. In `brief` (Loop 2) wordt alleen getoetst wat er staat: een item van vóór CHG-216 zonder voorgangersrijen blijft bouwbaar (eigen keuze; de vingerafdruk is dan al goedgekeurd).
- Alle bevindingen zijn `item_ongeldig` met `veld` = `Testplan deel A`.

### 4.5 Tekengrens
- **Wat telt:** UTF-16-eenheden (`len(t.encode("utf-16-le")) // 2`) van de beschrijving, na het weghalen van regeleinden aan het eind (`rstrip("\n")`). Bij een concept telt de beschrijving zonder de titelregel en de lege regel erna.
- **Waarschuwing** `tekengrens` vanaf `WAARSCHUWING_TEKENS`.
- **Bevinding** `te_groot` boven `BLOKKADE_TEKENS`, met de route G-02.17.

### 4.6 Epic-item (CHG-216 §4 en §5)
Pad `.devloop/plan-<slice>/<slice>-EPIC.md`: regel 1 `# <slice>-EPIC – <doel>`, regel 2 leeg, dan de beschrijving. Het item-ID `<slice>-EPIC` is de bestandsnaam en het item-ID uit de titel. Het epic-item heeft geen sjabloon van §4.1 tot §4.4: er zijn geen regels "Afhankelijk van" en geen secties van §4.4.
- **Yaml** (§4.2): precies de sleutels `item` (gelijk aan het item-ID) en `soort` (gelijk aan `"epic"`). Een andere sleutel is een bevinding.
- **Sectie** `## DoD van de feature`: precies één keer, met een tabel `ID | Bron | Criterium | Taken | niveau | case-type | scenario`. Mag leeg zijn (alleen de kop en de scheidingsregel).
  - `ID`: `<slice>-F<n>`, uniek.
  - `Bron`: niet leeg: een AC-ID of `<UC-NN> §8 S<n>`.
  - `Criterium` en `scenario`: niet leeg.
  - `Taken`: een niet-lege kommalijst van item-ID's. In de conceptmodus moet elk item-ID een concept zijn, in de exportmodus een taak in `taken` (niet in `buiten_epic`).
  - `niveau` en `case-type`: zoals bij Testplan deel A.
- **Tekengrens:** zoals §4.5.
- Bevindingen: `item_ongeldig`, `te_groot`, en de waarschuwing `tekengrens`. In de exportmodus doet een beschrijving zonder yaml-blok niet mee (een epic van vóór CHG-216, ASM-272).

## 5. Normalisatie en vingerafdruk
`normaliseer(tekst) -> str` is één functie voor `vergelijk`, `brief` en de lokale kopie.

1. `\r\n` en `\r` worden `\n`. Daarna gaat het per regel, met een toestand "in codeblok".
2. **Omheining.** Een regel die na het strippen begint met ```` ``` ```` of `~~~`, opent een blok; de gestripte vorm wordt bewaard.
   - Een regel die na het strippen alleen uit hetzelfde teken bestaat, minstens even lang, sluit het blok.
   - Regels binnen het blok blijven ongewijzigd: ze worden niet gestript en lege regels blijven staan.
3. **Buiten een blok:**
   1. Strip de witruimte vooraan en achteraan. Witruimte is alles wat `str.strip()` weghaalt, dus ook tab en NBSP (S1). Een regel die dan leeg is, vervalt.
   2. Een scheidingsregel van een tabel (`^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?$`) wordt `| --- | --- |`, met evenveel cellen. De uitlijning `:---`, `---:` of `:---:` blijft staan.
   3. Begint de regel anders met `* ` of `+ `, dan wordt dat `- `.
   4. Daarna, alleen in de stukken buiten inline code (gesplitst op `` (`[^`]*`) ``):
      - `(?<![\w_])__(?=\S)([^_\n]+?)(?<=\S)__(?![\w_])` → `**\1**`;
      - daarna `(?<![\w*])\*(?![\s*])([^*\n]+?)(?<![\s*])\*(?![\w*])` → `_\1_`.

      Deze patronen zijn lineair: ze kennen geen geneste herhaling. `__a_b__` blijft daarom staan. Wordt het dan toch een afwijking, dan valt die naar de veilige kant.
4. Voeg de regels samen met `\n` en zet er een `\n` achter. Een lege tekst geeft `""`.

**Niet gelijkgetrokken** (ADR-010 besluit 3):
- HTML-entiteiten;
- `*` en `_` midden in een woord;
- alles binnen codeblokken en inline code;
- de volgorde van regels.

**Vingerafdruk:** `sha256(normaliseer(beschrijving).encode("utf-8")).hexdigest()`. Alleen de beschrijving telt.

**YAML gelijk:** de ruwe regels van het yaml-blok, met de omheining, na stap 1. Ze zijn byte-gelijk tussen concept en Jira.

## 6. Opdrachten
### 6.1 `graaf`
`graaf (--concepten DIR | --export PAD) [--hotspotlijst PAD] [--schrijf PAD | --controleer PAD] [--acs PAD]`

`--schrijf`, `--controleer` en `--acs` mogen alleen samen met `--concepten`.

**Epic-item (§4.6).** In de conceptmodus wordt `<slice>-EPIC.md` gelezen en getoetst; het slice-deel moet gelijk zijn aan het veld `slice` van de planitems (anders `item_ongeldig`, veld `slice`), en de titel moet beginnen met `<slice>-EPIC – ` (anders `titel`). In de exportmodus gelden voor `epic_item` (§3.2) alleen de titel (`<slice>-EPIC – `) en §4.6; een controle van het slice-deel is er niet. `Taken` wordt getoetst tegen de item-ID's in de titels van `taken`. Het epic-item is geen knoop, geen pijl en geen taak met plan, en mag geen voorganger zijn: een regel `Afhankelijk van: <slice>-EPIC` is een bevinding (conceptmodus). Een ontbrekend epic-item is geen bevinding (oude epics).

**AC-dekking (`--acs`, ACT-02.54).** Het bestand is JSON `{"acs": [{"id": "<AC-ID>", "tekst": "<criterium>"}]}` (hoogstens 2.000, uniek niet-leeg id; `tekst` is optioneel en telt niet mee; anders exit 2), gemaakt door AGT-08 uit de use cases van de slice. Een AC is gedekt als zijn `id` gelijk is aan het `id` van een criterium van een planitem, of aan de `Bron` van een featurecriterium van het epic-item (SV-1, besluit hoofdsessie). Anders volgt `ac_niet_gedekt`, `veld` = `criteria`, met het id in `detail`. Een `Bron` die geen scenario (`<UC-NN> §8 S<n>`) is en niet in het bestand staat, geeft `item_ongeldig` (veld `DoD van de feature`). Dat elk scenario met `feature` een featurecriterium heeft, toetst `itemplan` niet (het plan staat niet in de invoer).

**Knopen en pijlen**
- **Concepten:** de knopen zijn de planitems. De pijlen komen uit de regels "Afhankelijk van".
- **Export:** de knopen zijn de taken (key). Een planitem krijgt zijn item-ID uit de titel (§2), en dat moet gelijk zijn aan `item`. De pijlen zijn de koppelingen `geblokkeerd_door`. Daarbij komen bij planitems de tekstverwijzingen, vertaald naar een key via de titels in `taken` en `buiten_epic`.

**Bevindingen**
| Soort | Regel | Modus |
|---|---|---|
| `kring` | een kring in de pijlen; `taken` zijn de knopen van één kring | beide |
| `voorganger_onbekend` | (a) een koppeling naar een key die niet in `taken` of `buiten_epic` staat; (b) een tekstverwijzing naar een item-ID dat in geen enkele titel staat; (c) een voorganger in `buiten_epic` met `epic: null` die niet `done` is | export |
| `tekst_koppeling` | bij een planitem verschillen de voorgangers uit de tekst (als keys) van `geblokkeerd_door`; `detail` noemt wat ontbreekt en wat te veel is. **Een extra koppeling naar een taak zonder item-ID in de titel** (bijvoorbeeld een hersteltaak, ASM-257, ADR-010 besluit 5) is geen bevinding: ze telt in `wacht_op` en in de kringcontrole. Een ontbrekende koppeling, of een extra koppeling naar een taak met item-ID in de titel, blijft een bevinding | export |
| `ac_niet_gedekt` | met `--acs`: een AC van de use cases staat niet bij een taak en niet als featurecriterium (§6.1 "AC-dekking") | concepten |
| `te_veel_ingangen` | meer dan 50 ingangen in `verwachte_bestanden` plus `hotspots` (§4.3); het item doet niet mee in de twee regels hieronder. Meer dan 1.000 ingangen per graaf is geen bevinding maar een invoerfout (exit 2), vóór de overlapcontrole | beide |
| `gedeeld_bestand` | twee planitems overlappen in `verwachte_bestanden` ∪ `hotspots`, zonder pad in de graaf (in een van beide richtingen, ook via andere taken) en zonder regel "Mag parallel met" tussen beide (in een van beide items). Overlap: de tekst is gelijk, of de ene ingang past als glob op de andere als pad (§7) | beide |
| `serie_hotspot` | twee planitems raken dezelfde serie-glob (§3.5) zonder pad in de graaf; "Mag parallel met" telt hier niet. Raken: een ingang uit `verwachte_bestanden` of `hotspots` past, gelezen als pad, op de glob | beide |
| `item_ongeldig` | schending van §4; in de exportmodus de beperkte toets van §4.3 | beide |
| `te_groot` | §4.5 | beide |
| `titel` | een planitem zonder item-ID in de titel (export), een item-ID dat niet gelijk is aan `item`, of een dubbel item-ID | beide |
| `graafbestand_anders` | het bestand van `--controleer` is niet byte-gelijk aan wat `--schrijf` zou schrijven | concepten |

**Niet dubbel melden.** Een verwijzing die (a) of (b) geeft, telt niet mee in `tekst_koppeling`. Een tekstverwijzing naar een taak in `buiten_epic` met een epic, waarvoor de koppeling bestaat, geeft geen bevinding; ze komt alleen in `tussen_slices`.

**Taken zonder plan** (export): alleen `kring` en `voorganger_onbekend` (a) en (c).

**Waarschuwingen** (in de vorm van een bevinding):
- `tekengrens`;
- `extern`: in de conceptmodus een voorganger buiten de concepten. Die wordt pas bij de export (ACT-02.61) gecontroleerd.

**Uitvoer**
```json
{"opdracht": "graaf", "bron": "concepten|export", "uitkomst": "geldig|ongeldig", "uitslag": "GROEN|ROOD",
 "fouten": [<bevinding>], "waarschuwingen": [<bevinding>],
 "tussen_slices": [{"taak": "...", "voorganger": "...", "epic": "...|null"}],
 "wacht_op": {"PROJ-12": ["PROJ-11"]},
 "gov18": [{"item": "S03-004", "afgeleid": ["AC-2"], "pakketten": [], "model_boven_grens": false}],
 "graafbestand": "geschreven|gelijk|anders|null", "taken_met_plan": 3,
 "epic_item": {"item": "S03-EPIC", "criteria": ["S03-F1"]}}
```
- `taken_met_plan` (beide modi, CHG-218): het aantal items (concepten) of taken (export) met een yaml-blok; ACT-02.54 en PRC-30 X12 vergelijken het met de grens van 10.
- `wacht_op` (alleen export): per taak de voorgangers die niet `done` zijn (ACT-30.11).
- `epic_item`: `null` zonder (leesbaar) epic-item; anders het item-ID en de ID's van de featurecriteria. Het telt niet mee in `taken_met_plan`.
- `gov18` (alleen concepten): items met afgeleide criteria, met `pakketten`, of met `model_boven_grens`.

**Exit:** 0 bij `geldig`, 1 bij `ongeldig`, 2 bij een invoerfout. `--schrijf` schrijft alleen bij `geldig`.

### 6.2 `vergelijk`
Drie vormen:
- (A) `vergelijk --concepten DIR --export PAD [--goedkeuren [--items ID,ID,...]]` (ACT-02.61);
- (B) `vergelijk --accepteer ITEM.md --vingerafdruk SHA` (XP23, na het akkoord van Carlo op "huidige tekst accepteren");
- (C) `vergelijk --controleer ITEM.md --commentaar SHA|geen` (PRC-34 X8, DoD van de feature geldig?).

**(A) Concept tegen Jira**
- **Koppelen:** het item-ID van een concept komt uit de bestandsnaam, dat van een taak uit de titel. Het epic-item (`<slice>-EPIC.md`) wordt gekoppeld aan `epic_item` van `graaf.json` (§3.2) en volgt verder alle regels van een item, ook `--goedkeuren` (kopie `goedgekeurd/<slice>-EPIC.md`). Een epic-concept zonder `epic_item` staat in `ontbreekt_in_jira`; een `epic_item` met een item-ID in de titel zonder concept in `niet_in_concept`.
  - Een taak met een item-ID in de titel, maar zonder concept, staat in `niet_in_concept`.
  - Een concept zonder taak staat in `ontbreekt_in_jira`.
  - Taken zonder item-ID in de titel worden overgeslagen.
- **Per item:**
  - `titel_gelijk`: de concepttitel is gelijk aan de Jira-titel (na strip);
  - `yaml_gelijk`: zie §5;
  - `gelijk`: normaliseer(concept) is gelijk aan normaliseer(Jira), en `titel_gelijk` en `yaml_gelijk` zijn waar;
  - `verschil`: `difflib.unified_diff(c.splitlines(), j.splitlines(), "concept", "jira", lineterm="", n=1)` op de genormaliseerde teksten;
  - `vingerafdruk`: die van de Jira-tekst.
- **`--goedkeuren`** (na GOV-18):
  - Schrijft per item `goedgekeurd/<item-ID>.md` (§3.4) met normaliseer(Jira).
  - **Alles of niets (S2).** Er wordt alleen geschreven als de uitkomst `gelijk` is (`GROEN`, exit 0): alle items `gelijk`, `niet_in_concept` en `ontbreekt_in_jira` leeg, en geen bevinding. Dat geldt ook met `--items`. Bij `afwijking` wordt niets geschreven, en `opgeslagen` is overal `false`.
  - Met `--items` schrijft het alleen voor die items: de geraakte items bij een planwijziging. Voor elk ander item met een bestaande kopie moet die kopie gelijk zijn aan normaliseer(Jira). Anders volgt de bevinding `goedgekeurd_anders`, met een `verschil` in `detail`.
  - Zonder `--items` geldt het voor alle items.

**(B) Accepteren**
- `ITEM.md` heeft het pad van §3.3; anders exit 2.
- Zonder yaml-blok: de uitkomst is `geen_plan`.
- Lees `item` en toets het tegen de item-ID-regex vóór elk pad. Mislukt dat, dan is de uitkomst `item_ongeldig` en wordt er geen pad gemaakt.
- Bereken de vingerafdruk van `ITEM.md`.
- Gelijk aan `--vingerafdruk` (dat is de waarde die Carlo zag en die AGT-32 in het commentaar zette): schrijf `goedgekeurd/<item-ID>.md`; de uitkomst is `opgeslagen`.
- Anders: de uitkomst is `afwijking`, en er wordt niets geschreven.

**(C) Controleren (X8)**
- `ITEM.md` heeft het pad `.devloop/<epic>/<epic>/item.md` (§3.3, taak en epic gelijk); anders exit 2. `--commentaar` is 64 hex-tekens of `geen`.
- Zonder yaml-blok (een epic van vóór CHG-216): is `--commentaar` `geen` **en** staat er in `goedgekeurd/` geen bestand `<slice>-EPIC.md`, dan is de uitkomst `oud_epic` (exit 0; ACT-34.3 werkt zoals nu, ASM-272). Anders `afwijking` (exit 1).
- Met yaml-blok: het item-ID moet op `<slice>-EPIC` passen, anders `item_ongeldig`. Daarna als bij `brief` (§6.3 stap 4), in deze volgorde: `vingerafdruk_ontbreekt` (`--commentaar` is `geen`), `lokaal_ontbreekt`, `commentaar_wijkt_af`, `vingerafdruk_klopt_niet` (met `verschil` en `vingerafdruk_huidig`). Een epic met yaml-blok maar zonder commentaar en zonder kopie is dus **niet** een oud epic (eigen keuze: het yaml-blok bewijst het formaat van CHG-216; de zaak gaat dan naar PRC-38).
- Dan de toets van §4.6 (zonder controle van `Taken` tegen items) → `item_ongeldig`; anders `gelijk`.
- Uitvoer: `{"opdracht": "vergelijk", "uitkomst": "...", "uitslag": ..., "item": "...|null", "vingerafdruk": "<h>|null", "fouten": [<bevinding>]}`, met `verschil` en `vingerafdruk_huidig` bij `vingerafdruk_klopt_niet`.
- Exit: 0 bij `gelijk` en `oud_epic`; 1 bij elke andere uitkomst; 2 bij een invoerfout.

**Uitvoer (A)**
```json
{"opdracht": "vergelijk", "uitkomst": "gelijk|afwijking", "uitslag": "GROEN|ROOD",
 "items": [{"item": "S3-T2", "key": "PROJ-12", "titel_gelijk": true, "yaml_gelijk": true, "gelijk": false,
            "verschil": ["--- concept", "..."], "vingerafdruk": "<sha256>", "opgeslagen": false}],
 "niet_in_concept": [], "ontbreekt_in_jira": [], "fouten": [<bevinding>]}
```

**Uitvoer (B):** `{"opdracht": "vergelijk", "uitkomst": "opgeslagen|afwijking|geen_plan|item_ongeldig", "uitslag": ..., "item": "...", "vingerafdruk": "<huidig>"}`.

**Exit:** 0 bij `gelijk` en `opgeslagen`, 1 bij `afwijking`, `geen_plan` en `item_ongeldig`, 2 bij een invoerfout.

### 6.3 `brief`
`brief --item .devloop/<epic>/<taak>/item.md --titel T --commentaar SHA|geen --ronde N --voor bouwer|trace --uit PAD [--variant V --variant-reden T] [--carry-over PAD] [--bevindingen PAD]`

Gelezen worden alleen: `--item`, `goedgekeurd/<item-ID>.md` (§3.4), `--carry-over` en `--bevindingen`. `--titel` is de Jira-titel; AGT-32 meldt die in M1 samen met de sha (§3.3).

**Volgorde.** Het werkmiddel stopt bij de eerste negatieve uitkomst (exit 1) en schrijft dan niets.
1. Haal `epic` en `taak` uit het pad (§3.3) en lees het item.
2. Geen yaml-blok (O2, fail-closed):
   - `geen_plan` alleen als **beide** gelden:
     - `--commentaar` is `geen`;
     - er is geen `goedgekeurd/<item-ID>.md`, met het item-ID uit `--titel` (§2). Een titel zonder item-ID telt als "geen kopie". Het item-ID wordt eerst tegen de regex getoetst.

     Daarna volgt XP23 "geen plan" → ACT-31.3.
   - Anders → `afwijking`: een goedgekeurd planitem heeft geen leesbaar yaml-blok meer. Exit 1; XP23 parkeert met een harde vraag.
3. Lees de yaml. Een `item_ongeldig` volgt bij (er wordt dan geen pad gemaakt):
   - elke yaml-fout (§4.2);
   - een `item` dat niet op de item-ID-regex past (S3; veilig, want er wordt niets gemaakt);
   - een item-ID uit `--titel` dat ontbreekt of niet gelijk is aan `item`. Dan is `veld` gelijk aan `titel` (H-4).
4. Vergelijk de vingerafdrukken:
   - h = de vingerafdruk van het item;
   - c = `--commentaar`;
   - l = de sha256 van `goedgekeurd/<item-ID>.md`.

   | Situatie | Uitkomst |
   |---|---|
   | c = `geen` | `vingerafdruk_ontbreekt` |
   | l ontbreekt | `lokaal_ontbreekt` |
   | c ≠ l | `commentaar_wijkt_af` (melding, §13) |
   | h ≠ l | `vingerafdruk_klopt_niet`, met `verschil` en `vingerafdruk_huidig` |

   `verschil` is een unified diff `goedgekeurd` tegen `jira` op de genormaliseerde regels, `n=1`.
5. Toets het item volledig volgens §4 → `item_ongeldig`, met de bevindingen.
6. Schrijf de taakbrief (§6.4) → `gemaakt`.

**Regels voor de opties**
- `--variant` en `--variant-reden` komen altijd samen. Ze overschrijven `developer_variant` en `variant_reden`, bijvoorbeeld bij de derde ronde met Neo-diep (ACT-31.10).
- `--bevindingen` is verplicht vanaf `--ronde 2` en verboden bij ronde 1.

**Uitkomsten:** `gemaakt`, `geen_plan`, `afwijking`, `item_ongeldig`, `vingerafdruk_ontbreekt`, `lokaal_ontbreekt`, `commentaar_wijkt_af` en `vingerafdruk_klopt_niet`.

**Uitvoer:** `{"opdracht": "brief", "uitkomst": "...", "uitslag": ..., "item": "...|null", "taak": "...", "vingerafdruk": "<h>|null", "uit": "PAD|null", "fouten": [<bevinding>], "verschil": [...], "vingerafdruk_huidig": "..."}`. `verschil` en `vingerafdruk_huidig` staan er alleen bij `vingerafdruk_klopt_niet`.

**Exit:** 0 bij `gemaakt`, 1 bij een andere uitkomst, 2 bij een invoerfout. Een bestaand `--uit` is ook een invoerfout.

### 6.4 Vorm van de taakbrief
**Kopblok.** Het begint op regel 1 met `---` en sluit met `---`, zodat de gate-runner (`commando_uit_brief`) het leest. Elke string staat als `json.dumps(waarde, ensure_ascii=False)`, een lijst als regels `  - <json>`, en een lege lijst als `[]`.

Volgorde van de velden:
`task_id`, `item`, `feature`, `ronde` (een getal), `werkpakket`, `werkpakket_pad`, `stack`, `ui_impact`, `developer_variant`, `variant_reden`, `voorbeeld`\*, `risico_triggers`, `skills_required`, `verwachte_bestanden`, `hotspots`, `gebruikt_door`, `database`, `contract`, `controlecommando`, `pakketten`\*, `paginabrief`\*, `paginatype`\*, `opruimen_vanaf`\*, `markering`\*, `lees_eerst`, `goedkeuring_gebruiker`, `vingerafdruk`.

\* alleen als het in het item staat. Er komt geen `omvang` (ASM-134).

`goedkeuring_gebruiker` is altijd `"GOV-18 of tekst geaccepteerd; vingerafdruk <h>"`. Een brief bestaat alleen als c = l = h, en een commentaar met een vingerafdruk ontstaat alleen bij GOV-18 of na "huidige tekst accepteren". Daarmee is XP5 "zonder goedkeuring" voor een item met plan altijd afgedekt.

**Verwacht kopblok voor het voorbeeld van §4** (T-39; taak `PROJ-12`, epic `PROJ-1`, ronde 1; `<h>` is de vingerafdruk):
```
---
task_id: "PROJ-12"
item: "S03-004"
feature: "PROJ-1"
ronde: 1
werkpakket: "WP-3.2"
werkpakket_pad: "docs/architecture/implementation-plans/slice-03.md#wp-32"
stack: "dotnet"
ui_impact: "none"
developer_variant: "neo"
variant_reden: "gewone servicelogica"
risico_triggers:
  - "2"
skills_required:
  - "test-driven-development"
  - "verification-before-completion"
  - "ponytail:ponytail"
  - "stack-dotnet"
verwachte_bestanden:
  - "src/Facturen/FactuurVerzender.cs"
  - "db/migrations/20261220_factuur_mail.sql"
hotspots:
  - "db/migrations/2026*_factuur_mail.sql"
gebruikt_door:
  - "S03-006"
database: "plan §5, tabel factuur_verzending (nieuw)"
contract: "contract.yaml#/paths/~1api~1facturen~1{id}~1verstuur"
controlecommando:
  - "dotnet build -warnaserror"
  - "dotnet test"
lees_eerst:
  - "docs/architecture/model/klassediagram.md#facturen"
goedkeuring_gebruiker: "GOV-18 of tekst geaccepteerd; vingerafdruk <h>"
vingerafdruk: "<h>"
---
```

**Na het kopblok** komen de delen hieronder. Tussen twee delen staat precies één lege regel. Binnen een deel staat ook één lege regel tussen de kop en de inhoud, behalve bij `## Criteria`.
1. `## Criteria`, direct gevolgd door één regel per criterium: `- AC-1: <tekst>`. Bij `afgeleid: true` wordt dat `- AC-2 (afgeleid): <tekst>`.
2. De beschrijving, letterlijk: ruw en niet genormaliseerd, na `\r\n` → `\n`. Weggelaten worden:
   - de regels van het yaml-blok, inclusief de omheining, plus één lege regel direct erna als die er staat;
   - bij `--voor bouwer` ook de regels vanaf `## Testplan deel A` tot de volgende `## `-kop of het einde (ASM-259). Bij `--voor trace` blijft die sectie staan.

   Daarna worden lege regels aan het begin en eind weggehaald.
3. `## Carry-over`, met de inhoud van `--carry-over` (regeleinden aan het eind weggehaald), of `geen`.
4. Alleen vanaf ronde 2: `## Bevindingen vorige ronde`, met de inhoud van `--bevindingen` (regeleinden aan het eind weggehaald).
5. `## Ontdekt werk` als laatste regel. Het bestand eindigt op één `\n`.

Dus: `---`-blok, lege regel, `## Criteria` met de criteria, lege regel, de beschrijving, lege regel, `## Carry-over`, lege regel, de inhoud, lege regel, en zo verder.

**Bestandsnamen**, gekozen door de aanroeper: `task-brief-r<n>.md` voor de bouwer en `task-brief-trace-r<n>.md` voor Trace. Per lezer volgt één aanroep.

## 7. Globs
- Paden worden vergeleken als POSIX-paden, hoofdlettergevoelig, nadat een `./` vooraan is weggehaald.
- **Tekens:**
  - `*` = nul of meer tekens, behalve `/`;
  - `?` = één teken, behalve `/`;
  - een segment dat precies `**` is = nul of meer hele segmenten;
  - elk ander teken is letterlijk; `[...]` wordt niet ondersteund.
- **Patroon zonder `/`:** het toetst op de bestandsnaam, net als in `.gitignore`.
- **Ingang met globtekens:** een ingang uit een item met globtekens wordt als pad gelezen. Zo past `db/migrations/2026*_x.sql` op `**/migrations/**`.

## 8. Invoerfouten (exit 2)
- `--concepten` en `--export` samen, of geen van beide;
- `--schrijf` samen met `--controleer`, of een van beide samen met `--export`;
- `--items` zonder `--goedkeuren`;
- `--acs` samen met `--export`;
- vorm (A), (B) en (C) van `vergelijk` door elkaar; `--controleer` zonder `--commentaar`, of `--commentaar` zonder `--controleer`;
- `--controleer` op een pad dat niet past op `.devloop/<epic>/<epic>/item.md`; een `--acs`-bestand dat niet past op §6.1;
- `epic_item` in `graaf.json` dat geen object is, of waarvan `key` of `titel` of `beschrijving` ontbreekt, of `key` niet gelijk is aan `epic`;
- `--variant` zonder `--variant-reden`, of omgekeerd;
- `--ronde` kleiner dan 1;
- `--commentaar` die geen 64 hex-tekens is en ook geen `geen`;
- `--vingerafdruk` die geen 64 hex-tekens is;
- een pad dat niet past op §3.2 of §3.3;
- een symlink als invoer, als doel of als `goedgekeurd/`;
- `--schrijf` buiten `.worktrees/plan-<slice>/`, of naar een bestand dat niet op `.md` eindigt;
- meer dan 500 items, of meer dan 1.000 ingangen per graaf;
- `brief` zonder `--titel`;
- `-h`, `--help` of een onbekende optie.

## 9. Testgevallen (eerst schrijven)
**Vaste invoer:**
- `fixtures/proef237-item.md`: het origineel uit de proef;
- `fixtures/proef237-terug1.md`: de tekst uit Jira, zonder regeleinde aan het eind en met een regel van alleen spaties;
- `fixtures/sjabloon-S03-004.md`: het voorbeeld van §4.

Andere invoer bouwen de tests zelf in een tijdelijke map.

**Normalisatie en vingerafdruk**
- **T-01:** de vingerafdruk van `proef237-terug1.md` is `9f910b9fd337fd666828ed791044ac234c2fbc772e69a8fad1459c5ce4f71a2f`.
- **T-02:** twee keer lezen geeft dezelfde vingerafdruk. Ook gelijk: met een `\n` extra aan het eind, met `\r\n` in plaats van `\n`, en met spaties aan het eind van regels **buiten** codeblokken. Een spatie aan het eind van een regel **binnen** het yaml-blok verandert de vingerafdruk wel.
- **T-03:** normaliseer(item) en normaliseer(terug1) verschillen op precies één regel (zie T-32). De cosmetische wijzigingen geven geen verschil.
- **T-04:** het yaml-blok van item en terug1 is byte-gelijk.
- **T-05:** een extra spatie in het yaml-blok geeft `yaml_gelijk: false` en een andere vingerafdruk.
- **T-06:** nadruk:
  - `a*b*c` blijft;
  - `*x*` wordt `_x_`;
  - `**x**` blijft;
  - `__x__` wordt `**x**`;
  - `__a_b__` blijft;
  - binnen `` `*x*` `` verandert niets.
- **T-07:** tabellen en lijsten:
  - `|:---|---:|` wordt `| :--- | ---: |`;
  - `+ a` en `* a` worden `- a`;
  - `***` blijft.
- **T-08:** `&amp;` tegenover `&` geeft een andere vingerafdruk.
- **T-09:** **een extra commentaar verandert de vingerafdruk niet.** Neem `graaf.json` met bij de taak een extra sleutel `commentaren: ["Reviewuitkomst: …"]`; dat verandert `vergelijk.items[].vingerafdruk` niet. Een `brief` met een andere `--commentaar` geeft dezelfde h in `vingerafdruk`.
- **T-10:** een regel van 64 KB met afwisselend `*a ` en `__b ` wordt binnen 1 s genormaliseerd.

**Sjabloon** (`graaf --concepten`)
- **T-11:** `sjabloon-S03-004.md` als concept, met S03-001 ook als (geldig) concept en S02-004 niet. Verwacht: `geldig`, exit 0, en de waarschuwing `extern` voor S02-004. "Mag parallel met: S03-003" (geen concept) geeft niets.
- **T-12:** elke ontbrekende of dubbele sectie van §4.4 geeft `item_ongeldig`, met `veld` = de sectie.
- **T-13:** elk van de volgende geeft een bevinding met `veld`:
  - enkele aanhalingstekens, een getal, `# x`, `["a"]`, een tab;
  - een dubbele sleutel, een onbekende sleutel;
  - twee yaml-blokken;
  - `"a\nb"`.
- **T-14:** elke regel van §4.3 apart. Daaronder:
  - `neo-licht` zonder `voorbeeld`;
  - `ui_impact: "minor"` zonder `paginabrief`;
  - `"7"` in `risico_triggers`;
  - een skill buiten de allowlist;
  - `controlecommando` met `;` of `$(`;
  - een pad met `..`.
- **T-15:** deel A. Een bevinding bij: een AC zonder rij, een rij voor `AC-9`, niveau `systeem`, case-type `rand`. `fout, grens` mag.
- **T-16:** de tekengrens, met de waarde van `BLOKKADE_TEKENS` uit de module:
  - 19.999 eenheden: niets;
  - 20.000: een waarschuwing;
  - 30.000: een waarschuwing, geen bevinding;
  - 30.000 gevolgd door `\n\n`: nog steeds geen bevinding (het regeleinde aan het eind telt niet);
  - 30.001: `te_groot`;
  - een emoji buiten het BMP telt als 2.
- **T-17:** "Afhankelijk van". Een bevinding bij:
  - geen regel;
  - `geen` samen met een ID;
  - een lege reden;
  - een verwijzing naar zichzelf;
  - twee ID's op één regel;
  - ` - ` als scheidingsteken.
- **T-18:** het item-ID:
  - een concept `../x.md`, of een naam die niet op de regex past, wordt genegeerd;
  - `item: "../S1-1"` geeft `item_ongeldig`, en er ontstaat geen bestand buiten de map. Dat geldt voor `graaf --schrijf`, `vergelijk --goedkeuren`, `vergelijk --accepteer` en `brief`.

**Graaf**
- **T-19:** een kring A→B→C→A geeft `kring` met de drie knopen, in beide modi.
- **T-20:** export:
  - een koppeling naar een onbekende key geeft `voorganger_onbekend`;
  - een voorganger in `buiten_epic` met een epic geeft geen bevinding, wel `tussen_slices`;
  - `epic: null` en niet `done` geeft een bevinding; met `done` niet.
- **T-21:** export. Een tekstverwijzing zonder koppeling, een koppeling zonder tekst, en een omgekeerde koppeling (ASM-261) geven elk `tekst_koppeling`.
- **T-22:** niet dubbel melden:
  - een tekstverwijzing naar een item-ID dat nergens staat, geeft alleen `voorganger_onbekend`;
  - een koppeling naar een onbekende key geeft alleen `voorganger_onbekend`;
  - een tekstverwijzing naar een taak in een ander epic, met de koppeling, geeft geen bevinding en één ingang in `tussen_slices`.
- **T-23:** een taak zonder plan met een koppeling naar haar brontaak (ASM-257) geeft geen `tekst_koppeling`. Een kring via die taak geeft wel `kring`.
- **T-24:** `gedeeld_bestand`:
  - een gelijk pad zonder pad in de graaf en zonder reden geeft een bevinding;
  - de glob `src/Facturen/*.cs` tegenover het pad `src/Facturen/A.cs` ook;
  - met een pad via een derde taak: geen bevinding;
  - met "Mag parallel met" in één van de twee: geen bevinding.
- **T-25:** `serie_hotspot`:
  - twee items met een bestand onder `db/migrations/`, zonder `--hotspotlijst`, met "Mag parallel met": toch de bevinding;
  - met een pad: geen bevinding;
  - `--hotspotlijst` met `{"serie": ["api/contract.yaml"]}` voegt die toe;
  - `{}` voegt niets toe en is geen fout.
- **T-26:** globs:
  - `src/**/*.cs` past op `src/a.cs` en op `src/a/b/c.cs`, en niet op `srcx/a.cs`;
  - `*.csproj` past op `a/b/X.csproj`;
  - `db/migrations/2026*_x.sql`, gelezen als pad, past op `**/migrations/**`.
- **T-27:** concepten. Een voorganger buiten de concepten geeft de waarschuwing `extern` en geen bevinding.
- **T-28:** `wacht_op` noemt alleen voorgangers die niet `done` zijn. `gov18` noemt afgeleide criteria, pakketten en `model_boven_grens`.
- **T-29:** het graafbestand:
  - `--schrijf` en daarna `--controleer` geeft `gelijk`;
  - één teken anders geeft `graafbestand_anders`, exit 1;
  - de uitkomst is gelijk bij een andere volgorde van de bestanden;
  - bij `ongeldig` wordt niets geschreven;
  - een symlink als doel geeft exit 2.
- **T-30:** de titel:
  - `S03-004 – x` geeft het item-ID;
  - bij `S03-004 - x` (koppelteken) en `S03-004: x` heeft een planitem geen item-ID, en volgt `titel`;
  - een item-ID dat niet gelijk is aan `item` geeft `titel`;
  - een dubbel item-ID ook.
- **T-31:** de beperkte toets in de exportmodus:
  - een planitem zonder `hotspots` geeft `item_ongeldig`, `veld: "hotspots"`;
  - zonder `stack` of `## Doel` volgt geen bevinding.

**Vergelijk**
- **T-32:** het concept is `# S3-T2 – Factuur versturen per e-mail`, een lege regel en `proef237-item.md`. De export heeft een taak met dezelfde titel en als beschrijving `proef237-terug1.md`. Verwacht: `afwijking`, exit 1, `yaml_gelijk` en `titel_gelijk` zijn `true`, en `verschil` is letterlijk:
  ```
  --- concept
  +++ jira
  @@ -33,2 +33,2 @@
   > Opmerking: regels die beginnen met `>` blijven een citaat.
  -Pad met underscores: snake_case_naam en **dubbel** en 2*3*4 en <tag> & &amp;.
  +Pad met underscores: snake_case_naam en **dubbel** en 2_3_4 en <tag> & &.
  ```
- **T-33:** met terug1 als concept: `gelijk`, exit 0. Met `--goedkeuren` wordt `goedgekeurd/S3-T2.md` geschreven, en de sha256 van dat bestand is gelijk aan `vingerafdruk`.
- **T-34:** is één item ongelijk, dan wordt niets geschreven. `niet_in_concept` en `ontbreekt_in_jira` worden gevuld.
- **T-35:** met `--items S3-T2` en een kopie van een ander item die afwijkt van Jira volgt `goedgekeurd_anders`, en wordt niets geschreven. Ook bij S3-T2 gelijk en S3-T3 ongelijk zonder kopie geldt met `--items S3-T2`: `afwijking`, exit 1, nergens `opgeslagen: true`, en geen bestand (S2).
- **T-36:** een andere titel geeft `titel_gelijk: false`.
- **T-37:** `--accepteer`:
  - met de juiste sha volgt `opgeslagen`, en daarna gaat `brief` met die sha als `--commentaar` door;
  - met een andere sha volgt `afwijking`, en wordt niets geschreven.
- **T-38:** padveiligheid:
  - `goedgekeurd/` als symlink geeft exit 2, en er wordt niets geschreven;
  - `goedgekeurd/S3-T2.md` als symlink ook;
  - `graaf.json` in een map die niet gelijk is aan `epic` geeft exit 2;
  - `vergelijk --accepteer` met `item: "../S1-1"` geeft `item_ongeldig`, exit 1. Er wordt niets geschreven, ook niet buiten `.devloop/<epic>/goedgekeurd/`;
  - `vergelijk --accepteer` op een pad dat niet past op §3.3 geeft exit 2;
  - is `goedgekeurd/` een symlink, dan geeft `--accepteer` exit 2.

**Brief**
- **T-39:** het geslaagde pad, met `sjabloon-S03-004.md` als `.devloop/PROJ-1/PROJ-12/item.md` en h = c = l:
  - de uitkomst is `gemaakt`;
  - het kopblok is byte-gelijk aan §6.4, met `<h>` ingevuld;
  - `commando_uit_brief` uit `../gate-runner/gate-runner.py` (via `importlib`) geeft `["dotnet build -warnaserror", "dotnet test"]`.
- **T-40:** `--voor bouwer` bevat geen `## Testplan deel A` en geen regel `| AC-1 | unit | happy |`; `--voor trace` wel. Verder zijn de twee gelijk.
- **T-41:** de brief voor de bouwer bij T-39 is byte-gelijk aan `kop + "\n## Criteria\n- AC-1: Een verstuurde factuur krijgt status 'verzonden' en een tijdstempel\n- AC-2 (afgeleid): Bij een ongeldig e-mailadres volgt 422 met code `FACTUUR_ADRES`\n\n" + b + "\n\n## Carry-over\n\ngeen\n\n## Ontdekt werk\n"`. Daarin:
  - `kop` is het kopblok van §6.4, inclusief de `\n` na de afsluitende `---`;
  - `b` is `sjabloon-S03-004.md` zonder de regels van het yaml-blok en de lege regel erna, en zonder de regels vanaf `## Testplan deel A`, met de lege regels aan begin en eind weggehaald.

  De beschrijving blijft ruw: er wordt niets genormaliseerd.
- **T-42:** XP23. Elk van `vingerafdruk_ontbreekt`, `lokaal_ontbreekt`, `commentaar_wijkt_af` en `vingerafdruk_klopt_niet` geeft exit 1 en geen `--uit`. Bij de laatste:
  - `verschil` toont de gewijzigde regel;
  - `vingerafdruk_huidig` is gelijk aan de vingerafdruk uit `vergelijk --accepteer`.
- **T-43:** "huidige tekst accepteren" van begin tot eind:
  1. `brief` geeft `vingerafdruk_klopt_niet`;
  2. `vergelijk --accepteer` met `vingerafdruk_huidig` slaat de kopie op;
  3. `brief` met die waarde als `--commentaar` geeft `gemaakt`.
- **T-44:** `geen_plan` bij een beschrijving zonder yaml-blok.
- **T-45:** rondes en variant:
  - `--ronde 2` zonder `--bevindingen` en `--ronde 1` met `--bevindingen` geven exit 2;
  - `--variant neo-diep --variant-reden "derde ronde Neo-diep"` staat zo in het kopblok.
- **T-46:** een bestaand `--uit` geeft exit 2. Een symlink als `--uit` of als `--item` ook. Er wordt niets overschreven.
- **T-47:** een `variant_reden` met `"`, `\` of `---` geeft een geldig kopblok, en de gate-runner leest nog steeds alleen `controlecommando`.
- **T-48:** een `--item` die niet past op `.devloop/<Jira-key>/<Jira-key>/item.md` geeft exit 2.

**Algemeen**
- **T-49:** de allowlist van `skills_required` is gelijk aan de sectie in `agents/devloop/skills/task-brief/SKILL.md`. Alleen in deze repo; ontbreekt het bestand, dan wordt de test overgeslagen met een melding.
- **T-50:** invoergrenzen, telkens exit 2 en JSON met `uitkomst: "invoerfout"` en `uitslag: "FOUT"`:
  - een FIFO als invoer blokkeert niet;
  - een item van meer dan 128 KB;
  - een `graaf.json` van meer dan 16 MB;
  - ongeldige UTF-8;
  - een `graaf.json` zonder `taken`.
- **T-51:** geen shell en geen proces:
  - in alle tests zijn `subprocess.Popen`, `subprocess.run`, `os.system`, `os.popen` en `os.exec*` vervangen door een functie die faalt;
  - een broncontrole vindt in `itemplan.py` geen `subprocess`, `os.system`, `os.popen` en `shell=True`.
- **T-52:** in elke opdracht hoort exit 0 bij `GROEN`, 1 bij `ROOD` en 2 bij `FOUT`.
- **T-53:** altijd JSON:
  - `-h`, `--help`, een onbekende optie en geen opdracht geven elk exit 2, met alleen JSON op stdout (`invoerfout`, `FOUT`);
  - een opgewekte onverwachte fout (gepatcht) geeft exit 2, `FOUT`, en geen traceback op stdout.
- **T-54:** `graaf --schrijf` (O1):
  - naar `<tmp>/buiten/geheim.txt` en naar `<tmp>/.worktrees/plan-S03/x.txt`: exit 2, en het bestand is ongewijzigd;
  - naar `<tmp>/.worktrees/plan-S04/graaf.md` bij slice S03: exit 2;
  - naar `<tmp>/.worktrees/plan-S03/docs/graaf-S03.md`: geschreven;
  - een symlink op die plek: exit 2;
  - na het schrijven staan er geen tijdelijke bestanden in de map.
- **T-55:** O2 in `brief`, met het sjabloon waarvan ```` ```yaml ```` is veranderd in ```` ```yml ````:
  - met `--commentaar <sha>`: `afwijking`, exit 1;
  - met `--commentaar geen` en `goedgekeurd/S03-004.md` aanwezig (titel `S03-004 – x`): `afwijking`;
  - met `--commentaar geen`, geen kopie en een titel zonder item-ID: `geen_plan`;
  - een titel `../S1-1 – x`: geen pad buiten de map; `geen_plan` of `afwijking` volgens de regel, nooit een bestand.
- **T-56:** S1 en S3:
  - een regel met een tab of NBSP vooraan, buiten codeblokken, geeft dezelfde vingerafdruk als zonder; binnen het yaml-blok niet;
  - `brief` met een yaml-fout in een ander veld dan `item` geeft `item_ongeldig` vóór de vergelijking van de vingerafdruk.
- **T-57:** 501 concepten, of 501 taken in `graaf.json`, geven exit 2 bij `graaf` en bij `vergelijk`.
- **T-58:** H-1. Een item met 51 ingangen (`verwachte_bestanden` plus `hotspots`) geeft `te_veel_ingangen` en geen `gedeeld_bestand` of `serie_hotspot` voor dat item. Met 50 ingangen volgt geen bevinding. Een graaf met samen 1.000 ingangen zonder letterlijk voorvoegsel (bijv. 20 items × 50 × `*N_M.cs`) is in beide modi ruim binnen 5 s klaar. Met 1.001 ingangen volgt exit 2 (invoerfout), vóór de overlapcontrole.
- **T-59:** H-2. Met `--concepten <tmp>/p/.devloop/plan-S03`:
  - `--schrijf <tmp>/anderproject/.worktrees/plan-S03/README.md` geeft exit 2, en het bestand blijft ongewijzigd;
  - `--schrijf <tmp>/p/.worktrees/plan-S03/docs/graaf-S03.md` wordt geschreven;
  - met `--concepten` buiten een map `.devloop` geeft elk `--schrijf` exit 2.
- **T-60:** H-4. `brief` met een geldig plan (`item: "S03-004"`) en `--titel "S03-005 – x"` of `--titel "x"` geeft `item_ongeldig` met `veld: "titel"`, exit 1, en geen `--uit`. Met `--titel "S03-004 – x"` volgt `gemaakt`.
- **T-61:** H-6. Een ingang van 513 tekens in `hotspots` (of in `verwachte_bestanden`) geeft `item_ongeldig` met het juiste `veld`, en geen `gedeeld_bestand` of `serie_hotspot` voor dat item, in beide modi. 512 tekens mag. Een ingang van 100 KB geeft `item_ongeldig` zonder dat hij met globs wordt vergeleken: `graaf --export` is ruim binnen 5 s klaar.

**CHG-216 (werkmiddel-eisen, §12 punt 3)**
- **T-62:** epic-item, concepten. Een geldig `S1-EPIC.md` naast twee items: `geldig`; `taken_met_plan` is 2; `epic_item` noemt `S1-EPIC` en `S1-F1`; het graafbestand heeft geen knoop voor het epic. Zonder epic-item is de uitkomst gelijk en `epic_item` is `null`.
- **T-63:** epic-item, fouten (`item_ongeldig`, tenzij anders): een yaml-blok zonder `item`/`soort`, `soort: "taak"`, een onbekende sleutel, een ontbrekende of dubbele sectie `DoD van de feature`, een verkeerde kolomkop, een ID buiten `<slice>-F<n>`, een dubbel ID, een lege Bron, een onbekend item-ID in Taken, een ongeldig niveau of case-type, een leeg scenario; een titel zonder `S1-EPIC – ` geeft `titel`; een ander slice dan de items geeft `item_ongeldig` met veld `slice`; boven `BLOKKADE_TEKENS` `te_groot`; een lege tabel is geldig. Een planitem met `Afhankelijk van: <slice>-EPIC` geeft `item_ongeldig` (veld `Afhankelijk van`): het epic-item is geen voorganger.
- **T-64:** epic-item en `vergelijk` (A): epic-concept en `epic_item` gelijk: `gelijk`; met `--goedkeuren` ontstaat `goedgekeurd/S1-EPIC.md` met de vingerafdruk; een epic-concept zonder `epic_item` staat in `ontbreekt_in_jira`; een afwijkende tekst geeft `afwijking`.
- **T-65:** epic-item, export: een geldig `epic_item` geeft `geldig`, `epic_item` in de uitvoer en geen effect op `taken_met_plan`; een fout in het yaml-blok geeft `item_ongeldig`; een `epic_item` zonder yaml-blok doet niet mee (ASM-272); een `key` die niet gelijk is aan `epic`, of een ontbrekend veld, geeft exit 2.
- **T-66:** `vergelijk --controleer`: (1) kopie, commentaar en tekst gelijk: `gelijk`, exit 0; (2) zonder yaml, `geen` en geen kopie: `oud_epic`, exit 0; (3) zonder yaml met commentaar of met een kopie: `afwijking`; (4) met yaml en `geen`: `vingerafdruk_ontbreekt`; geen kopie: `lokaal_ontbreekt`; een ander commentaar: `commentaar_wijkt_af`; een gewijzigde tekst: `vingerafdruk_klopt_niet` met `verschil` en `vingerafdruk_huidig`; (5) een ongeldige DoD-tabel bij gelijke vingerafdrukken: `item_ongeldig`; (6) een item-ID dat geen `<slice>-EPIC` is: `item_ongeldig`; (7) een pad dat niet `<epic>/<epic>/item.md` is, een symlink, `goedgekeurd/` als symlink en een ongeldig commentaar: exit 2. Er wordt niets geschreven. Met yaml-blok, `geen` en zonder kopie: `vingerafdruk_ontbreekt`, niet `oud_epic`.
- **T-67:** `--acs`: alle AC's gedekt (via het id van een taakcriterium of via Bron; de tekst telt niet mee): `geldig`; een AC zonder taak en zonder Bron: `ac_niet_gedekt`, exit 1; een Bron die niet in het bestand staat en geen scenario is: `item_ongeldig`; een scenario als Bron mag; ongeldig bestand, dubbel id of meer dan 2.000 AC's: exit 2; `--acs` met `--export`: exit 2.
- **T-68:** voorgangersrijen: een afhankelijkheid zonder rij, een dubbele rij, een rij voor een item dat niet in "Afhankelijk van" staat (ook als het in "Mag parallel met" staat), niveau `unit` of `e2e`, en `n.v.t.` zonder reden geven elk `item_ongeldig`, veld `Testplan deel A`; `integratie` met case-type, en `n.v.t.` met reden, zijn geldig; een voorgangersrij is geen onbekende AC. In `brief` geeft een ontbrekende rij geen bevinding, een dubbele of onbekende rij wel.
- **T-69:** `graaf --export`, extra koppeling: een koppeling van een planitem naar een taak zonder item-ID in de titel geeft geen `tekst_koppeling`, wel een ingang in `wacht_op` (niet `done`) en een `kring` als de hersteltaak zelf terug wijst; een extra koppeling naar een taak met item-ID in de titel, en een ontbrekende koppeling, blijven `tekst_koppeling`.

## 10. Niet bouwen
- Geen Jira- of netwerktoegang, geen git, geen processen, geen `omvang`.
- Geen terugval op itembestanden (ASM-153). Die vervalt zolang OPEN-237 geldt (ADR-010 besluit 8).
- Niet opnieuw exporteren bij XP23 (ADR-010 "Risico's").
- Geen NFC en geen andere markdownregels dan in §5. Tab en NBSP aan begin en eind van een regel tellen wel als witruimte (S1).
- Geen volledige YAML en geen `[...]` in globs.
- Geen toets van de inhoud van het ontwerp (dat doet Atlas in PRC-03) en geen controle op een hotspot buiten het veld (dat is ACT-32.4).
- Geen registratielijst (§3.5) en geen geschiedenis van de lokale kopie.

## 11. Levensloop
1. Neo bouwt in `werkmiddelen-staging/itemplan/` de bestanden `itemplan.py`, `test_itemplan.py` en `README.md`, in de vorm van de andere werkmiddelen. Hij werkt test-first, met de tests van §9.
2. Sentinel doet een review en een herreview (§13 punt 4). De uitslag komt in `README.md`.
3. Carlo installeert het werkmiddel in `~/.config/devloop/bin/itemplan.py`, met de sha256 in het register. Daarvoor doet de hoofdsessie de doorvoer:
   - de kopieerregel in `stap6-toestemmingen/README.md`;
   - de toestemming `python3 -I ~/.config/devloop/bin/itemplan.py` in `instellingen-loop.json`.
4. Morpheus krijgt alleen Bash voor `python3 -I ~/.config/devloop/bin/itemplan.py graaf *` (CHG-215 §13 punt 5).
5. Wijzigen gaat alleen via een CHG met een nieuwe review.

## Wijzigingshistorie
| Datum | Wijziging | Door |
|---|---|---|
| 2026-12-17 | Na Sentinel-review (REVIEW-ITEMPLAN.md, ronde 1): altijd JSON, ook bij `-h` en een onverwachte fout; `--goedkeuren --items` alles of niets (S2); `--schrijf` begrensd tot de plan-werkmap en atomair (O1); `afwijking` in plaats van `geen_plan` bij een vingerafdruk-commentaar of een lokale kopie, met `--titel` in `brief` (O2); hoogstens 500 items; tab en NBSP als witruimte (S1); vroege `item_ongeldig` (S3); T-53 tot T-57 | Atlas |
| 2026-12-17 | Na Sentinel-herreview (ronde 2): hoogstens 50 ingangen per item en 1.000 per graaf (H-1, besluit hoofdsessie); hoogstens 512 tekens per ingang (H-6, ronde 3); T-61; `--schrijf` alleen onder `<root>/.worktrees/plan-<slice>/` van dit project (H-2); in `brief` moet het item-ID uit `--titel` gelijk zijn aan `item` (H-4); tabel hersteld (H-5); T-58 tot T-60 | Atlas |
| 2026-12-20 | CHG-216 §12 punt 3: epic-item (§3.1, §3.2, §3.4, §4.6, `epic_item`, kopie `<slice>-EPIC.md`), `vergelijk --controleer` (X8, ASM-272), `graaf --acs`, voorgangersrijen in Testplan deel A (§4.4) en de extra koppeling naar een taak zonder item-ID (ADR-010 besluit 5); T-62 tot T-69 | Neo |
