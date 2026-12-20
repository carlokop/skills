---
feature: itemplan CHG-216 §12 punt 3 (werkmiddel-eisen) + CHG-218 taken_met_plan
type: code
besluit: OPMERKINGEN
bereik: "uncommitted diff docs/dev-loop/werkmiddelen-staging/itemplan t.o.v. HEAD 0a8b18b1868f2f646d074a2454a273c0b6e02fe2; plus 8149901577b43e24310a0a088ec296c4963c9016..9282f3ed6416c597cebbc19d85c96e62d4606dea (alleen itemplan)"
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen CI voor werkmiddelen-staging; tests zelf gedraaid)
ontwerpvragen:
  - "OV-1: epic met yaml, zonder commentaar en zonder kopie -> vingerafdruk_ontbreekt i.p.v. oud_epic (afwijking van ASM-272-tekst)"
  - "OV-2: volledigheid voorgangersrijen alleen in conceptmodus"
  - "OV-3: item-ID's op -EPIC gereserveerd, alleen in conceptmodus afgedwongen"
specvragen:
  - "SV-1: AC-dekking via letterlijke tekstgelijkheid van criteria"
niet_uitgevoerde_controles:
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek, geen nieuwe imports)"
  - "rls-isolation-reviewer: niet van toepassing (geen multi-tenant code)"
  - "design-drift: niet van toepassing (geen klassen, tabellen, endpoints of pakketten); eisen getoetst in de Spec-as"
---

# Review itemplan CHG-216 (Sentinel)

**Besluit: OPMERKINGEN.** Geen P0/P1. De vijf eisen zijn gebouwd. Drie eigen keuzes van de bouwer (a, b, c) zijn verdedigbaar, maar wijken af van de tekst van het goedgekeurde voorstel of zijn niet vastgelegd. Atlas of Carlo moet ze bevestigen voordat dit geïnstalleerd wordt (SPEC §11.5).

## Gereviewd bereik
- Niet gecommit: `git diff -- docs/dev-loop/werkmiddelen-staging/itemplan` t.o.v. HEAD `0a8b18b1868f2f646d074a2454a273c0b6e02fe2` (5 bestanden, +699/-35).
- Gecommit: `9282f3ed6416c597cebbc19d85c96e62d4606dea` (`taken_met_plan`), alleen het itemplan-deel. `doorvoer-fase4.md` uit dezelfde commit valt buiten de review.
- Het bereik is opgegeven door de aanroeper. Commit 0ce647c raakt alleen de README (status), niet de code.

## Methode
Codereview. De assen Standards, Spec en Security heb ik zelf na elkaar uitgevoerd, met `code-review-and-quality` als leidraad. Daarnaast:
- 10 mutaties op een kopie in de scratchpad;
- een eigen probe tegen `graaf --export`;
- secretscan met gitleaks (werkbestanden en commit 9282f3e) en een patroon-grep;
- controle van de imports.

Bronnen:
- CHG-216 §4 r.66/77, §6, ASM-272 r.284 en §12.3 r.333-343;
- ADR-010;
- SPEC §3-§6 en §9;
- de skills `task-allocation`, `task-brief`, `jira-taakstroom` en `backlog-regie` (alleen hoe zij `itemplan` aanroepen).

## Samenvatting
1. Eisen 1-5 zijn aanwezig. Alle eigen mutaties op de nieuwe regels worden door de tests gevangen, behalve het geval van keuze (a).
2. De validatie aan de vertrouwensgrens volgt het bestaande patroon:
   - `lees` met `O_NOFOLLOW` en alleen gewone bestanden;
   - groottegrenzen 128 KB en 16 MB, en hoogstens 2.000 AC's;
   - beperkte yaml;
   - een item-ID komt pas in een pad na `EPIC_ID.fullmatch`;
   - `goedgekeurd/` als symlink wordt geweigerd;
   - `vergelijk --controleer` schrijft niets.
3. Geen regressie voor items die al goedgekeurd zijn:
   - in de exportmodus is er geen controle op de rijen;
   - in `brief` wordt alleen getoetst wat er staat;
   - `tekst_koppeling` is alleen versoepeld;
   - in de uitvoer komt de sleutel `epic_item` erbij, wat het formaat aanvult en niets breekt.

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P3] Keuze (a) niet door een test vastgelegd: `test_itemplan.py:1610-1615`** (geverifieerd).
- Bewijs: ik heb `vergelijk_c` gemuteerd naar de letterlijke ASM-272-regel (yaml, `geen`, geen kopie geeft `oud_epic`, exit 0). De suite bleef groen: alleen de 2 fouten die er in de scratch-omgeving al waren.
- Oorzaak: T-66 test `vingerafdruk_ontbreekt` alleen met een aanwezige kopie.
- Aanbeveling: voeg in T-66 het geval "yaml, `geen`, geen kopie" toe met verwachte uitkomst `vingerafdruk_ontbreekt`, exit 1.

**[P3] `Taken` in het epic-item accepteert in de exportmodus ook taken buiten het epic: `itemplan.py:1200`** (geverifieerd met een probe).
- Oorzaak: `bekend` wordt opgebouwd uit `item_van`, en dat bevat ook `buiten_epic`.
- Gevolg: een featurecriterium met `Taken: S2-007` (een taak uit een ander epic) geeft `geldig`. SPEC §4.6 zegt "in de exportmodus een taak van het epic".
- Aanbeveling: bouw `bekend` alleen uit de taken in `taken`.

**[P3] Een planitem met `Afhankelijk van: <slice>-EPIC – …` geeft in de conceptmodus alleen de waarschuwing `extern`: `itemplan.py` (lus over `an["afh"]` in `graaf_concepten`)** (geverifieerd door de code te lezen).
- In de exportmodus volgt wel `voorganger_onbekend`, dus de fout wordt pas in ACT-02.61 gevangen in plaats van in ACT-02.54.
- Aanbeveling: maak een afhankelijkheid van het epic-item een `item_ongeldig`.

## Ontwerpvragen (aan Atlas of Carlo; niet door Sentinel te beslissen)

**OV-1, keuze (a).** Een epic met yaml, zonder vingerafdruk-commentaar en zonder kopie, geeft `vingerafdruk_ontbreekt` (exit 1, naar PRC-38). De letterlijke tekst van ASM-272 en de rij X8 (r.115) toetsen alleen op commentaar en kopie, en zouden `oud_epic` (exit 0) geven.
- **Oordeel: verdedigbaar.**
  - Het yaml-blok bewijst het CHG-216-formaat.
  - De keuze is strenger (fail-closed).
  - Het herstel werkt: `vergelijk --accepteer` op `.devloop/<epic>/<epic>/item.md` schrijft `goedgekeurd/<slice>-EPIC.md` (zo gelezen in `vergelijk_b`), waarna X8 `gelijk` geeft.
  - Als je het yaml-blok weghaalt, krijg je de uitzondering niet terug: met een commentaar of een kopie volgt `afwijking`.
- **Keerzijde:** een epic van vóór CHG-216 met een ```` ```yaml ````-codeblok in de beschrijving geldt niet als oud. `graaf --export` geeft dan `titel` en X8 geeft `item_ongeldig`. Ook dat is fail-closed.
- **Opties:**
  1. de keuze bevestigen, en ASM-272 en de aanvulling op ADR-010 (§12 punt 4) laten zeggen "zonder yaml-blok, zonder commentaar en zonder kopie";
  2. de code terugzetten naar de letterlijke ASM-272-regel.

**OV-2, keuze (b).** Precies één rij per afhankelijkheid wordt alleen in de conceptmodus (ACT-02.54) volledig afgedwongen. In `brief` en in `graaf --export` niet: een dubbele of onbekende rij is daar wel een fout.
- **Oordeel: verdedigbaar.**
  - Een nieuw item haalt ACT-02.54 vóór GOV-18.
  - De vingerafdruk bindt daarna de tekst.
  - Een plan-wijziging gaat opnieuw door `graaf --concepten`.
  - Oude goedgekeurde items blijven bouwbaar.
- CHG-216 §12.3 zegt "precies één rij ..., anders `item_ongeldig`", zonder onderscheid naar modus.
- **Opties:** bevestigen en vastleggen in de aanvulling op ADR-010, of overal volledig afdwingen. Dat laatste breekt items van vóór CHG-216 in `brief`.

**OV-3, keuze (c).** Item-ID's die op `-EPIC` eindigen zijn gereserveerd.
- Dat wordt alleen in de conceptmodus afgedwongen, in `graaf_concepten`: `items.pop`.
- In de exportmodus wordt een taak met de titel `X-EPIC – …` als gewoon planitem behandeld. `vergelijk` (A) vangt wel de dubbele titel naast `epic_item`.
- **Oordeel: verdedigbaar.** `task-brief` r.31 schrijft item-ID `<slice>-<nnn>` voor, dus een botsing kan in de praktijk niet voorkomen.
- **Optie:** de reservering in de aanvulling op ADR-010 en in SPEC §2 vastleggen.

Algemeen: SPEC §3.1, §4.4, §4.6 en §6 zijn gewijzigd door de bouwer ("Neo"), terwijl CHG-216 §12.3 een "toets Atlas" vraagt. De aanvulling op ADR-010 (§12 punt 4) bestaat nog niet. Een nieuw aanvalsvlak is er niet: lokaal werkmiddel, geen netwerk, geen proces. Een threat model is dus niet nodig.

## Specvragen

**SV-1, AC-dekking (`--acs`).**
- Een AC geldt als gedekt als de tekst, met witruimte samengevoegd, gelijk is aan de tekst van een criterium van een planitem. Of als het AC de `Bron` is van een featurecriterium.
- CHG-216 (r.77: "staat bij een taak") legt die koppelregel niet vast.
- `task-brief` eist niet dat de criteria van een item de AC-tekst van de use case letterlijk overnemen. `backlog-regie` vraagt in `acs.json` wel de letterlijke tekst.
- Gevolg: als Morpheus een criterium anders formuleert, volgt een onterechte `ac_niet_gedekt` en een extra ronde naar ACT-02.11. Dat is fail-closed, dus geen securityrisico.
- **Vraag:** is letterlijk overnemen de bedoelde regel? Leg die dan vast in `task-brief`. Of hoort er een koppeling op ID te komen, bijvoorbeeld een veld `bron` per criterium?

## Verificatie
- `cd docs/dev-loop/werkmiddelen-staging/itemplan && python3 -m pytest -q`: **106 passed**, 173 subtests passed (zelf gedraaid in de repo, zonder secrets).
- Mutaties op een kopie in de scratchpad. Daar faalden vooraf 2 tests (T-39, T-47), die het pad van de gate-runner nodig hebben. Alle onderstaande mutaties waren rood, op M4 na:
  - M1 besluit 5;
  - M2 altijd volledig;
  - M3 oud epic zonder controle op de kopie;
  - M5 dubbele rij;
  - M6 Taken onbekend;
  - M7 dekking via tekst;
  - M8 onbekende yaml-sleutel;
  - M9 controle van het slice;
  - M10 EPIC_ID;
  - M4 (de letterlijke ASM-272-regel) bleef groen, zie de P3 hierboven.
- Probe `graaf --export` met `Taken` naar een `buiten_epic`-taak: `geldig`, exit 0 (bevestigt de P3).
- Secrets: gitleaks 8 op de werkbestanden en op commit 9282f3e vond geen lekken. De patroon-grep gaf geen vondsten.
- Dependencies: geen nieuwe imports, alleen de standaardbibliotheek.

## Beperkingen
- `doorvoer-fase4.md` (in 9282f3e) en de skills zijn niet gereviewd. Van de skills is alleen gelezen hoe ze `itemplan` aanroepen.
- De sjablonen voor het epic en de voorgangersrijen zijn niet door Jira heen en terug geproefd (OPEN-238).
- Het geaccepteerde restrisico van ADR-010 blijft: symlinks in mappen hoger in het pad (P3-4).
