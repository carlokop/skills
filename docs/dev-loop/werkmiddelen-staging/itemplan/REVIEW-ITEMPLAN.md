# Review itemplan (SPEC 2026-12-17, ADR-010)

Stand na herreview (ronde 4). De kop hieronder geldt. De koppen van eerdere rondes staan bij hun eigen sectie; ronde 1 staat ongewijzigd onder.

```yaml
task_id: itemplan (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus), herreview ronde 4 (alleen H-6)
besluit: GOEDGEKEURD
bereik: untracked bestanden op HEAD c41fa3677869da90806400749eb178e71120c50e; itemplan.py sha256 4e5bab9b41c6b0502d31032195bfbc100b0cca0d609d88b54311d063f8d43f5f, test_itemplan.py 69af48225f138dedd19ac275a30b8f04866153e055958ebef940b8cfd69f58ed, README.md 90c92e60a0d3d362cd940aade11b590dcc56fad2dbf88212f1439389d48e00fb; norm SPEC.md 1ca98098f6f5731cb28b70aed1abd0cb26ac0ae74cba4e4b9050f9b963824ec4 en ADR-010 144d117b5c4a2ea9058493805fc1775d1de9a815f2ebe279320f48fdee20924b (niet gecommit)
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 80/80 geslaagd
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit, rls-isolation-reviewer, design-drift: niet van toepassing"
  - "volledige run van het zwaarste toegestane geval niet afgewacht (schatting uit meting per paar, zie ronde 4)"
```

## Ronde 1 (oorspronkelijke review)

Kop van ronde 1:

```yaml
task_id: itemplan (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus)
besluit: OPMERKINGEN
bereik: untracked bestanden op HEAD c41fa3677869da90806400749eb178e71120c50e (itemplan.py, test_itemplan.py, README.md)
hoogste_ernst: P2
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 57/57 geslaagd
ontwerpvragen:
  - "O1: graaf --schrijf mag elk bestand overschrijven; Morpheus krijgt Bash voor 'graaf *' terwijl zijn Write beperkt is tot de plan-werkmap en .devloop/plan-<slice>/ (P2-3)"
  - "O2: een Jira-bewerking die het yaml-blok onleesbaar maakt (```yml of een losse omheining ervoor) maakt van een goedgekeurd planitem 'geen_plan' -> XP23 'geen plan' -> ACT-31.3, zonder vingerafdruk. Vangt XP5 dit af?"
specvragen:
  - "S1: §5 stap 3.1 'strip witruimte' tegenover §10 'geen tabs als witruimte': de code stript tabs en alle Unicode-witruimte (str.strip). Wat is bedoeld?"
  - "S2: --goedkeuren --items: moeten de niet-genoemde items ook 'gelijk' zijn, en welke uitkomst/exit hoort bij 'genoemde items geschreven, andere items ongelijk'?"
  - "S3: brief stap 3: mag een andere yaml-fout dan 'item' al vóór de vingerafdrukvergelijking 'item_ongeldig' geven?"
niet_uitgevoerde_controles:
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek)"
  - "rls-isolation-reviewer: niet van toepassing (geen multi-tenant code)"
  - "design-drift: niet van toepassing (geen klassen, tabellen, endpoints of pakketten); SPEC/ADR-toets zit in de Spec-as"
  - "echte race op goedgekeurd/ niet gedraaid (alleen code gelezen)"
```

### Besluit (ronde 1)
**OPMERKINGEN.** Geen P0/P1. De kern is in orde: normalisatie en vingerafdruk volgen SPEC §5 letterlijk (T-01 geeft de proefwaarde), elk item-ID gaat pas na de regex een pad in, lezen is `O_NOFOLLOW`/`O_NONBLOCK`/`fstat`/strikt UTF-8 met grenzen, `--uit` is `O_EXCL`, geen proces of netwerk. Vóór installatie horen drie P2's opgelost (of bewust geaccepteerd door Carlo) en twee ontwerpvragen beantwoord.

### Gereviewd bereik
Untracked, niet gecommit: `docs/dev-loop/werkmiddelen-staging/itemplan/{itemplan.py (1246 r.), test_itemplan.py (1104 r.), README.md (33 r.)}` op HEAD `c41fa3677869da90806400749eb178e71120c50e` (branch `feature/backlog-in-jira-chg081`). SPEC.md en fixtures zijn al gecommit en gelden als norm. Bereik door de aanroeper opgegeven.

### Methode
Codereview met security-as. Assen zelf na elkaar (geen subagents): Standards (vorm van gate-runner, taak-merge, worktree-lifecycle, review-poll), Spec (SPEC §2-§9, ADR-010), Security. `code-review-and-quality` gebruikt, met 29 mutaties op een kopie in de scratchpad. Daarnaast: fuzz van yaml-veldtypen, CLI-reproducties, tijdmetingen op vijandige invoer. Hulpcontroles: secrets (gitleaks, map), dependencies (n.v.t.), RLS (n.v.t.), design-drift (n.v.t.), aanvalsvlak (nieuw werkmiddel op Jira-invoer; ADR-010 "Risico's" dekt het niet volledig, zie O1/O2).

### Samenvatting
- Jira-invoer met een lijst als waarde van `stack`, `ui_impact` of `developer_variant` laat `graaf` en `brief` crashen: exit 1, lege stdout (P2-1).
- `vergelijk --goedkeuren --items` schrijft lokale kopieën en meldt tegelijk `afwijking`/exit 1 (P2-2).
- `graaf --schrijf` overschrijft elk schrijfbaar bestand; dat geeft Morpheus via zijn Bash-regel meer schrijfbereik dan zijn Write-recht (P2-3).

### Blokkerende bevindingen (P0/P1)
Geen.

### Niet-blokkerende bevindingen (P2/P3)

**[P2-1] Crash op lijstwaarde in keuzeveld: `itemplan.py:396-398` (`kies`), bereikbaar via `itemplan.py:1157` en `:1173`**
- Probleem: `y[k] not in toegestaan` met `toegestaan` een set; bij `stack: []`, een lijst strings of een lijst maps geeft dat `TypeError: unhashable type: 'list'`. `run()` vangt alleen `Invoerfout` en `RecursionError`.
- Bewijs (geverifieerd): fuzz over alle sleutels geeft de crash alleen bij `stack`, `ui_impact` en `developer_variant`, in de modi concept en brief. CLI: `brief` op een `item.md` zonder `item:` en met `stack: []` gaf `exit=1`, 0 bytes stdout, traceback op stderr. Dat pad (stap 3, `item_ongeldig`-tak) vraagt geen goedkeuring; een Jira-schrijver kan het dus uitlokken.
- Impact: schendt SPEC §2 (altijd JSON, invoerfout = exit 2). AGT-08 krijgt geen `uitkomst` en exit 1 lijkt op ROOD. Fail-closed: er wordt niets geschreven.
- Aanbeveling: `isinstance(y[k], str) and y[k] in toegestaan`. Daarnaast in `run()` een laatste `except Exception` die JSON met `FOUT`/exit 2 geeft (zonder traceback in de uitvoer).
- Regressietest: in T-13 de gevallen `stack: []` en `ui_impact:` met `  - "a"`, verwacht `item_ongeldig` met `veld`.

**[P2-2] `--goedkeuren --items` schrijft bij ROOD: `itemplan.py:1019-1045`**
- Probleem: met `--items` hangt de schrijfvoorwaarde alleen af van de genoemde items, maar `ok = alles and not fouten` eist dat álle items gelijk zijn.
- Bewijs (geverifieerd): S3-T2 gelijk, S3-T3 ongelijk zonder kopie, `--items S3-T2`: exit 1, `afwijking`/`ROOD`, `opgeslagen: true` voor S3-T2 en `goedgekeurd/S3-T2.md` bestaat.
- Impact: toestand gewijzigd terwijl de uitslag "negatief" zegt. Laat AGT-08 op ROOD het GOV-18-commentaar weg, dan wijkt de kopie af van het commentaar, en `brief` parkeert later met `commentaar_wijkt_af` en een melding (onterecht parkeren, geen bouw op gewijzigde tekst).
- Aanbeveling: kies via S2. Of (a) bij `--items` alleen de genoemde items laten tellen voor de uitkomst, of (b) niets schrijven zolang `alles` onwaar is. Zorg in elk geval dat schrijven en GROEN samenvallen.
- Regressietest: het geval hierboven; verwacht ofwel GROEN met schrijven, ofwel ROOD zonder bestand.

**[P2-3] `graaf --schrijf` zonder grens op het doel: `itemplan.py:840-842`, `:133-152`; ontwerpvraag O1**
- Probleem: elk bestaand gewoon bestand wordt via `os.replace` vervangen door het graafbestand. SPEC §3.6 zegt "in de plan-werkmap" maar dwingt niets af. Morpheus krijgt Bash voor `itemplan.py graaf *`, terwijl zijn Write/Edit beperkt is tot de plan-werkmap en `.devloop/plan-<slice>/` (voorstel-chg-215.md r.881).
- Bewijs (geverifieerd): `graaf --concepten <geldig> --schrijf <tmp>/buiten/geheim.txt` gaf exit 0, en de inhoud werd `# Graaf S03 …`.
- Categorie: te ruime rechten (least privilege), integriteit/beschikbaarheid. Geen code-uitvoering: de inhoud is vast; `slice` staat alleen na `# Graaf ` op regel 1.
- Voorwaarden: een fout pad van Morpheus (bijvoorbeeld het sliceplan in plaats van het graafbestand) of een prompt-injectie via Jira- of repotekst. Geen toestemmingsvraag.
- Impact: elk door de gebruiker schrijfbaar bestand kan worden vervangen, ook buiten de repo: `.devloop/<epic>/goedgekeurd/*.md` (alle taken geparkeerd), `~/.config/devloop/bin/*`, niet-gecommit werk.
- Aanbeveling (keuze van Carlo/Atlas): alleen een nieuw bestand schrijven, of alleen een bestaand bestand vervangen dat al met `# Graaf ` begint en op `.md` eindigt; eventueel ook eisen dat het doel onder een map `plan-*` ligt.

**[P3-1] `-h`/`--help` geeft exit 0 zonder JSON: `itemplan.py:1192-1213`**
argparse print de help en doet `sys.exit(0)` (geverifieerd: `SystemExit 0`). Exit 0 betekent volgens SPEC "geldig". Oplossing: `add_help=False` op de parser en de subparsers.

**[P3-2] Kwadratische rekentijd op Jira-invoer: `itemplan.py:722-737` en `:945-947`**
`graaf_controles` toetst elk paar items × elk paar ingangen. `wacht_op` bouwt per pijl opnieuw `{t["key"] for t in taken}`. Gemeten in export: 100 items × 20 globs 2,4 s; 300 × 20 21,8 s bij een `graaf.json` van 226 KB. De grens is 16 MB en de beschrijving in `graaf.json` heeft geen eigen grens, dus de rekentijd is praktisch onbegrensd. Gevolg: de loop hangt (DoS door een Jira-schrijver), zonder fout op de inhoud. Neo noemde de overlap, de `wacht_op`-set niet. Oplossing: de set één keer bouwen; items met `te_groot` overslaan in de overlap, of het aantal ingangen per item begrenzen; een timeout bij de aanroeper.

**[P3-3] Testgaten: 10 van 29 mutaties blijven groen, 9 daarvan wezenlijk: `test_itemplan.py`**
Groen bleven:
1. de extra toets "yaml-item == item-ID" bij `--goedkeuren` weg (Neo-keuze 4; T-18 raakt alleen een ongeldig ID);
2. bij `--items` hoeven de genoemde items niet gelijk te zijn;
3. de toets "`--items` staat in concept en Jira" weg;
4. de sluitende omheining ongestript (keuze 2);
5. een kortere sluitende omheining sluit ook;
6. `yaml_gelijk` weg uit `gelijk` (alleen beslissend bij witruimte op de omheiningsregels);
7. `pad(a, b)` in één richting (fail-safe: alleen extra bevindingen);
8. twee keer `Afhankelijk van: geen` toegestaan;
9. `--vingerafdruk` in hoofdletters niet geaccepteerd.

Ook groen: `O_EXCL` → `O_TRUNC`, maar daar beschermt de `lexists`-toets ervóór (geen gat).

Rood en dus gedekt: c≠l, h≠l, `goedgekeurd_anders`, tekengrens (`rstrip`, `>`), `titel_gelijk`, `O_NOFOLLOW`, symlinkweigering, "Mag parallel met" in beide richtingen, de lege regel na het yaml-blok, de serie, volledig toetsen in `brief`, de epic-mapnaam, `epic: null` met `done`, `wacht_op`, uitlijning, de regex in `--accepteer`, de 128 KB-grens en een ontbrekende kopie. Per groene mutatie één test.

**[P3-4] goedgekeurd/: controle los van gebruik: `itemplan.py:155-167`, `:1037-1043`, `:1065-1066`**
`islink(goedgekeurd)` wordt getoetst, en daarna gaan `mkstemp` en `os.replace` opnieuw via het pad. Een wissel naar een symlink tussendoor laat `<item-ID>.md` (genormaliseerde Jira-tekst) elders landen. Een symlink hoger in het pad (`.devloop`, `<epic>`) wordt niet gezien (bekend volgens Neo). Misbruik vraagt schrijfrecht op `.devloop/<epic>/`, en daarmee kan de kopie ook rechtstreeks vervalst worden. De meerwaarde voor een aanvaller is dus klein. Accepteren, of de map openen met `O_DIRECTORY|O_NOFOLLOW` en schrijven met `dir_fd`.

**[P3-5] Volgorde in `brief` stap 3: `itemplan.py:1153-1159` (specvraag S3)**
`item_id_uit` geeft `item_ongeldig` bij elke yaml-fout, vóór de vergelijking van de vingerafdrukken. Een tekst die na de goedkeuring is gewijzigd en een kapotte yaml heeft, gaat zo naar `item_ongeldig` in plaats van naar `vingerafdruk_klopt_niet` (XP23). Beide zijn fail-closed; alleen de route verschilt.

### Beoordeling van Neo's keuzes
| # | Keuze | Oordeel |
|---|---|---|
| 1 | `niet_in_concept`/`ontbreekt_in_jira` als lijsten item-ID's | in lijn met SPEC |
| 2 | sluitende omheining gestript | veilig: `yaml_gelijk` vergelijkt ruw, en `brief` parseert met dezelfde regel. Niet getest (P3-3) |
| 3 | `--items`: genoemde items gelijk; andere met kopie gelijk, anders `goedgekeurd_anders` | de controle op kopieën is goed; de uitkomst is inconsistent (P2-2, S2) |
| 4 | yaml-item == item-ID bij `--goedkeuren` | goede aanvulling: anders zoekt `brief` een andere kopie. Niet getest (P3-3) |
| 5 | padvorm letterlijk `.devloop/<epic>[/<taak>]/…` | in lijn met §3.2/§3.3 |
| 6 | concept zonder yaml = `item_ongeldig`, export zonder yaml = geen plan | strenger bij concepten; veilig |
| 7 | geen concepten = exit 2 | fail-closed; aanvaardbaar |
| 8 | concept zonder `# titel`: graaf bevinding, vergelijk exit 2 | aanvaardbaar (lokaal bestand van Morpheus) |
| 9 | `wacht_op`/`gov18` altijd aanwezig | aanvaardbaar |
| 10 | vingerafdruk `null` bij `geen_plan`/`item_ongeldig` (brief) | SPEC staat `null` toe |
| 11 | dubbele item-ID's | `vergelijk` schrijft dan niet; `graaf` meldt `titel`. Een dubbel tussen `taken` en `buiten_epic` wordt niet gemeld (`sleutel_van` kiest de taak); klein |
| 12 | `voorbeeld` niet getoetst bij `--variant neo-licht` | klein restgat; alleen AGT-08 kiest de variant |
| 13 | `rstrip` na CRLF-normalisatie; allowlist als kopie | telt hoogstens één eenheid per regel te weinig; de marge tot 32.000 vangt dat. T-49 draaide en is gelijk |

Bekende beperkingen: symlink hoger in het pad (P3-4), aanvaardbaar. Kwadratische overlap: P3-2.

### Ontwerpvragen
- **O1** (P2-3): grens op het doel van `--schrijf`. Opties: de code beperken (zie aanbeveling), of de toestemming voor Morpheus versmallen tot een vaste vorm van het commando.
- **O2**: degraderen naar `geen_plan`. Geverifieerd: met ```` ```yml ```` in plaats van ```` ```yaml ````, of met een losse regel ```` ```text ```` vóór het blok, geeft `item_id_uit` `geen_plan` voor het sjabloon. Volgens SPEC §6.3 volgt dan XP23 "geen plan" → ACT-31.3, waar Morpheus een brief uit de Jira-tekst schrijft, zonder vingerafdruk. `graaf --export` (X10) ziet de taak ook als taak zonder plan. Vangt XP5 dit niet af, dan omzeilt één Jira-bewerking GOV-18 (P1-niveau). Opties: (a) `brief` krijgt de titel (via de export of een optie) en geeft `item_ongeldig` als de titel een item-ID heeft maar er geen yaml is; (b) de lokale kopie ook per Jira-key vastleggen, zodat `brief` bij `geen_plan` ziet dat er een goedgekeurde kopie is; (c) bevestigen dat XP5 dit al dekt. Beslissing bij Carlo/Atlas.

### Specvragen
S1-S3 staan in de kop. Bij S1 geldt: de huidige code stript ook NBSP en tabs aan begin en eind van een regel. Een wijziging daarin verandert de vingerafdruk niet.

### Verificatie
- `python3 -I test_itemplan.py`: geslaagd, 57 tests OK (T-49 gedraaid, niet overgeslagen). Twee `ResourceWarning`s komen uit `gate-runner.py:133` (buiten het bereik).
- Mutaties: 29 gedraaid op een kopie, 19 rood, 10 groen, waarvan 9 wezenlijk (P3-3).
- Vijandige normalisatie (130 KB: open `__`/`*`, tabelscheidingen, backticks, omheiningen): elk ≤ 0,06 s; de regexen zijn gelijk aan SPEC §5 en lineair.
- Secrets: gitleaks (`--no-git`, map, ~249 KB) vond niets; de patroonzoektocht ook niet.
- Geen `subprocess`, `os.system` of `os.popen` in de bron; imports alleen uit de standaardbibliotheek. Geen netwerk.
- Lone surrogates in `graaf.json` worden geweigerd (`lees_json`), en in yaml-strings ook.

### Beperkingen
Geen echte race gedraaid op `goedgekeurd/` (P3-4 rust op code lezen). XP5 en ACT-31.3 alleen in de documenten gelezen, niet getoetst (O2). Het gedrag van de Claude Code-toestemmingsregel voor `graaf *` is niet getest.

## Herreview (ronde 2)

### Kop van ronde 2

```yaml
task_id: itemplan (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus), herreview
besluit: GOEDGEKEURD
bereik: untracked bestanden op HEAD c41fa3677869da90806400749eb178e71120c50e; itemplan.py sha256 4ab65120795c5675b3d8f0ad1732ab92c5941d904fa1775c7be620013b0f2423, test_itemplan.py 4305c43a263e4fff6d34b9ea888cde9a73264e9255a64131aa551bea18102c55, README.md 6108bbf7f78585e309e52745380699398dd2fd29631bf0b25f15312526093148; norm SPEC.md ff6c87fd1578dc5d0ba65e28a4d9c26fd8205324e98216ea641d39c600f4c816 en ADR-010 84f393711d6588d5c1e173ce405bdddff0485e9869a197afe0fded2d73870e54 (beide gewijzigd, niet gecommit)
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 73/73 geslaagd
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek)"
  - "rls-isolation-reviewer: niet van toepassing (geen multi-tenant code)"
  - "design-drift: niet van toepassing (geen klassen, tabellen, endpoints of pakketten)"
  - "echte race op goedgekeurd/ en op de plan-werkmap niet gedraaid (P3-4 geaccepteerd in ADR-010)"
```

### Besluit
**GOEDGEKEURD.** Dit geldt voor de bestanden met de sha256 uit de kop. Elke wijziging daarna vraagt een nieuwe review (SPEC §11.5).

- Alle P2's en P3-1 zijn opgelost en met tests gedekt.
- O1, O2, S1, S2 en S3 zijn beantwoord in SPEC en ADR-010.
- Er blijven drie P3-restpunten (H-1 tot en met H-3) en twee kleine opmerkingen (H-4, H-5). Geen daarvan blokkeert.
- Voorwaarde vóór installatie: P3-4 is in ADR-010 als geaccepteerd risico opgenomen door de hoofdsessie en Atlas. Carlo moet dat als eigenaar bevestigen; een securityrisico accepteert Sentinel niet.

### Bereik en methode
- Het bereik is dezelfde set untracked bestanden op HEAD `c41fa3677869da90806400749eb178e71120c50e`.
- Ik heb `itemplan.py` vergeleken met de versie uit ronde 1 en de diff per onderdeel bekeken (`kies`, overlap-index, `plan_doel`, `MAX_ITEMS`, alles-of-niets, O2 in `brief`, `add_help=False`, vangnet).
- Ik heb de nieuwe tests (klasse `Herstel`, T-53 tot en met T-57) gelezen, net als de wijzigingen in SPEC (§2, §5, §6.2, §6.3, §8, §9, §10, Wijzigingshistorie) en in ADR-010 (risico P3-4, punt 3 "Mee te nemen").
- De bewijsgevallen uit ronde 1 heb ik opnieuw gedraaid.
- Ik heb 15 nieuwe mutaties op de herstelcode gedraaid, plus tijdmetingen.
- gitleaks: opnieuw, geen vondsten.

### Eerdere bevindingen
| Bevinding | Status | Bewijs |
|---|---|---|
| P2-1 crash op een lijstwaarde | **opgelost** | `kies` toetst eerst `isinstance(str)`. Het vangnet in `run()` geeft JSON met `FOUT` en exit 2, met alleen het type van de fout. Mijn bewijsgeval (`brief`, zonder `item:`, met `stack: []`) geeft nu exit 1 en `item_ongeldig`. De mutaties op de str-toets en het vangnet worden allebei rood. |
| P2-2 schrijven bij ROOD | **opgelost** (S2: alles of niets) | `voorwaarde = alles`. Mijn bewijsgeval geeft exit 1, `afwijking` en geen map `goedgekeurd/`. De mutatie wordt rood. |
| P2-3 / O1 `--schrijf` overal | **opgelost**, met restpunt H-2 | `plan_doel`: alleen `*.md`, geen symlink, de echte map onder `.worktrees/plan-<slice>/`. Schrijven gaat via het opgeloste pad en `os.replace`. Mijn bewijsgeval (`buiten/geheim.txt`) geeft exit 2, en het bestand blijft ongewijzigd. De mutaties op `.md`, `realpath` en slice worden rood. |
| P3-1 `--help` exit 0 | **opgelost** | `add_help=False` overal; exit 2 met JSON (T-53). |
| P3-2 kwadratische rekentijd | **deels opgelost**, restpunt H-1 | `wacht_op` gebruikt nu één set. De overlap gebruikt een index op het letterlijke voorvoegsel, en er geldt een grens van 500 items. |
| P3-3 testgaten | **opgelost** | Voor elke groene mutatie uit ronde 1 is er nu een test (`test_P33_*`, `test_P22_*`). |
| P3-4 TOCTOU `goedgekeurd/` | **geaccepteerd risico** (ADR-010 "Risico's") | Carlo moet dit als eigenaar bevestigen (zie het besluit). |
| P3-5 / S3 vroege `item_ongeldig` | **opgelost** in SPEC (§6.3 stap 3) | T-56 dekt het. |
| O2 degraderen naar `geen_plan` | **opgelost**, met restpunt H-3 | `brief --titel` is verplicht. `geen_plan` volgt alleen bij `--commentaar geen` én als er geen kopie is voor het item-ID uit de titel; anders `afwijking`. De mutaties op beide voorwaarden worden rood. T-55 dekt ```` ```yml ```` en een losse omheining. |
| S1 witruimte | **opgelost** in SPEC: tab en NBSP tellen als witruimte | Het gedrag van de code verandert niet; T-56 dekt het. |

### O2 zonder controle in `graaf --export`: geen gat
Een planitem met een kapot yaml-blok ziet `graaf --export` als een taak zonder plan. Dan worden `tekst_koppeling`, `gedeeld_bestand` en `serie_hotspot` voor die taak overgeslagen. `kring`, `voorganger_onbekend` en `wacht_op` blijven werken, want die rusten op de koppelingen.

Dit is geen gat, om twee redenen:
- `brief` is de poort per taak en geeft `afwijking`, dus er wordt niets gebouwd op die tekst.
- Vóór GOV-18 vangt `vergelijk` (ACT-02.61) het verschil af: het concept heeft wel yaml.

Wat de export mist, zijn alleen waarschuwingen over volgorde voor een taak die toch geparkeerd wordt. Een waarschuwing in de export ("titel met item-ID zonder yaml-blok") zou het eerder zichtbaar maken. Dat is optioneel. Let op: een hersteltaak waarvan de titel met een item-ID begint, zou die waarschuwing dan onterecht krijgen.

### Restpunten (P3, niet blokkerend)

**[H-1, P3] Rekentijd nog kwadratisch bij globs zonder letterlijk voorvoegsel: `itemplan.py:728-745`**
- De index helpt alleen als ingangen een letterlijk voorvoegsel hebben. Ingangen zonder `/` of met `*` in het eerste segment komen allemaal onder de sleutel `()` en worden elk met elk vergeleken.
- Gemeten in de export:

| Items | Globs per item | Vorm | Tijd | Grootte `graaf.json` |
|---|---|---|---|---|
| 100 | 20 | `*N_M.cs` | 6,4 s | 56 KB |
| 200 | 20 | `*N_M.cs` | 27,9 s | 115 KB |
| 500 | 20 | `*N_M.cs` | 176 s | 291 KB |
| 500 | 20 | `src/*/mN/fM.cs` | 157 s | 359 KB |
| 500 | 20 of 60 | `src/mN/fM/*.cs` (met voorvoegsel) | 0,1-0,3 s | — |

- Het aantal ingangen per item is niet begrensd. Een Jira-schrijver kan `graaf` dus minuten tot uren laten draaien (DoS, geen fout op de inhoud). Realistische plannen met weinig globs hebben hier geen last van.
- Aanbeveling: een grens op het aantal ingangen per item (bijvoorbeeld 50, anders `item_ongeldig`), of items met `te_groot` overslaan in de overlap. Daarnaast een timeout bij de aanroeper.

**[H-2, P3] O1-grens geldt voor elke `.worktrees/plan-<slice>/`, niet alleen die van dit project: `itemplan.py:798-807`**
- `plan_doel` aanvaardt het paar `.worktrees`/`plan-<slice>` op elke diepte, en `slice` komt uit de concepten van Morpheus.
- Geverifieerd: `--schrijf <tmp>/anderproject/.worktrees/plan-S03/README.md` gaf exit 0 en overschreef de README van dat andere project.
- Dat is veel kleiner dan in ronde 1: alleen `*.md`, alleen in plan-werkmappen, en die staan op een planbranch in git. Het is wel ruimer dan SPEC §2 zegt ("dezelfde grens als het Write-recht van Morpheus").
- Aanbeveling: eis `<root>/.worktrees/plan-<slice>/`, met `<root>` de map boven `.devloop` van `--concepten`. Concepten staan in `<root>/.devloop/plan-<slice>/`.

**[H-3, P3] Rest van O2: `itemplan.py:1194-1197`**
- `geen_plan` blijft mogelijk als een Jira-schrijver drie dingen doet: het GOV-18-commentaar verwijdert (dan wordt c `geen`), de titel zo wijzigt dat er geen item-ID meer in staat of een ID zonder kopie, en het yaml-blok breekt.
- Dat vraagt het recht om commentaar te verwijderen en drie zichtbare wijzigingen.
- Aanbeveling: opnemen als restrisico in ADR-010 "Risico's", of de kopie ook per Jira-key vastleggen.

**[H-4, P3] `brief` toetst `--titel` niet tegen `item` als er wel een plan is**
Bij een plan wordt `--titel` alleen in de tak `geen_plan` gebruikt. Een goedgekeurde tekst die letterlijk op een andere taak wordt gezet, met een vervalst commentaar, geeft voor die andere key een brief met hetzelfde goedgekeurde plan. De impact is laag, want de inhoud is goedgekeurd. Een gelijkheidstoets (item-ID in de titel gelijk aan `item`, anders `item_ongeldig`) kost één regel.

**[H-5, P3, documentatie] Tabel in "Wijzigingshistorie" van SPEC.md**
De rij bevat een opsomming over meerdere regels. Daardoor breekt de markdowntabel bij weergave. Zet de opsomming onder de tabel of in één cel met `;`.

### Mutaties (ronde 2)
15 mutaties gedraaid, 12 rood. Groen bleven:
- `islink` weg in `plan_doel`: `schrijf_vervang` weigert de symlink ook (dubbele bescherming, geen gat).
- Schrijven via het oorspronkelijke pad in plaats van het opgeloste pad: dat raakt alleen een race (P3-4) en is niet te testen zonder race.
- `letterlijk_voor` geeft ook bij een ingang zonder `/` een voorvoegsel: dat is een testgat. Er is geen test met een bestandsnaampatroon (`Program.cs` of `*.csproj`) in het ene item tegenover `src/a/Program.cs` in het andere. De code zelf klopt: het patroon krijgt `()` en wordt met alles vergeleken.

### Verificatie (ronde 2)
- `python3 -I test_itemplan.py`: geslaagd, 73 tests OK, T-49 gedraaid.
- De bewijsgevallen uit ronde 1 opnieuw gedraaid:
  - P2-1: exit 1 `item_ongeldig`;
  - P2-2: exit 1, niets geschreven;
  - P2-3: exit 2, het bestand blijft ongewijzigd;
  - `--help`: exit 2 met JSON.
- gitleaks (map, ~287 KB): geen vondsten.
- Geen `subprocess`, `os.system`, `os.popen` of `shell=True` in de bron.

### Beperkingen (ronde 2)
- Geen echte race gedraaid op `goedgekeurd/` en de plan-werkmap.
- XP23 en de route `afwijking` heb ik alleen in SPEC gelezen.
- README.md vermeldt de herreview nog niet (SPEC §11.2); dat is aan de hoofdsessie.

## Herreview (ronde 3)

### Kop van ronde 3

```yaml
task_id: itemplan (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus), herreview ronde 3
besluit: GOEDGEKEURD
bereik: untracked bestanden op HEAD c41fa3677869da90806400749eb178e71120c50e; itemplan.py sha256 7be0bb644b392eba6740566cbbb0c62753b3564815a6f94f32fe1f7b1d209336, test_itemplan.py 32a8dcf61b56afa126971f172abfad1e5319a0633d4abf0d370f6f71d931b5b0; README.md 2a017a88259ecfdb70e338a828a974361bfb290349d5ce22684d673e4c88a7d0; norm SPEC.md 8b2dc37d053e4c64926b2e6a398839f10e15445aa86982a9847286a35573ed0c en ADR-010 51f3566c7c9f89adbc83a18ba2af3f3406f04d4c87f46287e208a53a1397578f (niet gecommit)
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 78/78 geslaagd
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit, rls-isolation-reviewer, design-drift: niet van toepassing"
  - "echte race op goedgekeurd/ en de plan-werkmap niet gedraaid (P3-4, door Carlo geaccepteerd)"
```

### Besluit
**GOEDGEKEURD.** Dit geldt voor `itemplan.py` (sha256 `7be0bb644b392eba6740566cbbb0c62753b3564815a6f94f32fe1f7b1d209336`) en `test_itemplan.py` (sha256 `32a8dcf61b56afa126971f172abfad1e5319a0633d4abf0d370f6f71d931b5b0`), met README.md `2a017a88…a7d0`. Er is geen P0/P1. H-1, H-2, H-4, H-5 en het testgat zijn opgelost, en er zijn geen regressies.

Twee punten, geen van beide blokkerend:
1. **H-6 (P3):** H-1 is opgelost voor het aantal ingangen, niet voor de lengte van één ingang. Carlo koos "eerst herstellen" voor H-1. De hoofdsessie beslist of H-6 vóór de installatie meegaat. De oplossing is één regel; daarna volgt een korte herreview, want de sha verandert.
2. **H-3:** ADR-010 noemt H-3 "aanvaard als restrisico", maar zegt niet wie dat besloot. Carlo vroeg alleen naar P3-4, H-1, H-2 en H-4. Laat Carlo H-3 als eigenaar bevestigen (zoals P3-4); Sentinel accepteert geen securityrisico.

### Bereik en methode
- Diff van `itemplan.py` tegen de versie uit ronde 2.
- Diff van `test_itemplan.py` tegen ronde 2.
- SPEC §2, §4.3, §6.1, §8, T-58 tot en met T-60 en de Wijzigingshistorie gelezen; ADR-010 "Risico's" gelezen.
- Tests gedraaid, meetgevallen H-1 en H-2 herhaald, 9 mutaties op de nieuwe code.

### Restpunten uit ronde 2
| Punt | Status | Bewijs |
|---|---|---|
| H-1 rekentijd | **opgelost voor het aantal**, variant H-6 open | 50 ingangen per item (bevinding `te_veel_ingangen`; het item doet niet mee in de overlap) en 1.000 per graaf (exit 2 vóór de overlap). Gemeten: 500×20 en 500×50 zonder voorvoegsel, en 500×20 `src/*/…`: exit 2 in 0,04-0,08 s. De zwaarste toegestane vorm, 20×50 = 1.000 zonder voorvoegsel: 1,6 s, exit 1. 500×2: 1,9 s. |
| H-2 schrijfgrens | **opgelost** | `<root>/.worktrees/plan-<slice>/`, met `<root>` de map boven `.devloop` van `--concepten` (`realpath` en `commonpath`). `anderproject/.worktrees/plan-S03/README.md` geeft nu exit 2 en blijft ongewijzigd (T-54, T-59). Een slice met `/` of `..` kan niet ontsnappen: `commonpath` vergelijkt per segment, en het doel is een `realpath` zonder `..`. Een plan-werkmap die een symlink is, wordt geweigerd (fail-closed). |
| H-3 rest van O2 | restrisico in ADR-010 | Bevestiging van Carlo nodig (zie het besluit). |
| H-4 titel tegen item | **opgelost** | `brief` geeft `item_ongeldig` met `veld: "titel"` als het item-ID uit `--titel` ontbreekt of afwijkt. Die toets staat vóór de vingerafdruk en het schrijven (T-60). De mutatie wordt rood. |
| H-5 tabel | **opgelost** | De Wijzigingshistorie heeft één regel per rij. |
| Testgat bestandsnaampatroon | **opgelost** | `Program.cs` en `*.csproj` tegenover `src/a/…` geven `gedeeld_bestand`. |

### Aangepaste bestaande tests (beoordeeld: niet afgezwakt)
- **T-29 en T-54:** de concepten staan nu onder `.devloop/plan-S03`. Dat is nodig, omdat H-2 `<root>` afleidt uit `--concepten`. T-54 heeft er twee gevallen bij: een ander project, en concepten buiten `.devloop` (beide exit 2).
- **T-59 (nieuw):** schrijven onder `p/.worktrees/plan-S03/` mag; een ander project en concepten buiten `.devloop` niet.
- **Gesplitste performancetest:** `test_P32_snel_bij_300_items_en_50_items_met_20_globs`.
  - Van 300×20 naar 300×3 (keten van 300) en 50×20.
  - Terecht: 300×20 = 6.000 ingangen is nu een invoerfout, en zou de test dus niets meer meten.
  - De grens zelf is in T-58 getest.
- **T-58 met `assertIn(code, (0, 1))`:** aanvaardbaar.
  - De test meet rekentijd (onder 5 s) en dat er geen invoerfout is. Patronen als `*1_1.cs` en `*11_1.cs` overlappen echt, dus ROOD is juist.
  - De invoerfout bij 1.001 ingangen en `te_veel_ingangen` bij 51 worden exact getoetst.

### Mutaties (ronde 3)
9 gedraaid, 8 rood:
- titeltoets H-4;
- `>` naar `>=` per item en per graaf;
- het uitsluiten van een `te_veel`-item uit de overlap (concept);
- de totaalgrens in de export;
- de `.devloop`-eis, `commonpath` en de slice in de grens.

Groen bleef het uitsluiten van een `te_veel`-item uit de overlap in de **export**. Dat is een klein testgat; de code klopt.

### Nieuw restpunt

**[H-6, P3] Rekentijd bij één lange glob-ingang: `itemplan.py:596-614` (`seg_past`), via `graaf_controles`**
- De lengte van een ingang is niet begrensd (`pad_ok` toetst alleen de vorm). `seg_past` is O(lengte patroon × lengte pad).
- Gemeten in de export, met twee items en één ingang elk (`"*" + "a"*k + "b"` tegenover `"a"*n`):
  - k=2.000, n=4.000: 0,5 s;
  - k=5.000, n=10.000: 3,1 s;
  - k=10.000, n=20.000: 12,4 s per paar.
- Met 500 items en elk één zo'n ingang (binnen 1.000 ingangen en binnen de 32.767 tekens van Jira per beschrijving) ligt de rekentijd op dagen.
- Gevolg: alleen DoS. De Bash-time-out van de aanroeper breekt de stap af, en die faalt dan zonder JSON. Er wordt niets geschreven.
- Daarom klopt ADR-010 "Risico's" niet helemaal: daar staat dat het restrisico van H-1 vervalt.
- Aanbeveling: in `pad_ok` (of alleen voor `verwachte_bestanden` en `hotspots`) een maximale lengte van bijvoorbeeld 512 tekens, anders `item_ongeldig`. Met 1.000 ingangen blijft de rekentijd dan begrensd.

### Verificatie (ronde 3)
- `python3 -I test_itemplan.py`: geslaagd, 78 tests OK (3,5 s), T-49 gedraaid.
- Meetgevallen H-1 en H-2: zie de tabel.
- Mutaties: 9 gedraaid, 8 rood.
- Broncontrole uit ronde 2 is ongewijzigd: geen proces en geen shell. In de diff staan geen nieuwe imports.

### Beperkingen (ronde 3)
- Alleen de diff tegen ronde 2 is gereviewd. Ongewijzigde code is niet opnieuw doorgelopen.
- README.md is alleen op de hash vastgelegd, niet inhoudelijk gelezen.

## Herreview (ronde 4)

### Besluit
**GOEDGEKEURD.** Dit geldt voor `itemplan.py` (sha256 `4e5bab9b41c6b0502d31032195bfbc100b0cca0d609d88b54311d063f8d43f5f`), `test_itemplan.py` (`69af48225f138dedd19ac275a30b8f04866153e055958ebef940b8cfd69f58ed`) en `README.md` (`90c92e60a0d3d362cd940aade11b590dcc56fad2dbf88212f1439389d48e00fb`). Er is geen P0/P1. H-6 is opgelost voor de gemeten gevallen. Er blijft één P3 (H-7). Carlo heeft H-3 als eigenaar geaccepteerd (ADR-010).

### Diff (tegen ronde 3)
- Nieuw: `MAX_INGANG_LENGTE = 512` en `ingang_ok` = `pad_ok` plus de lengte. Dit geldt voor `verwachte_bestanden` en `hotspots`, in alle modi, ook in de export.
- Elke fout in die twee velden zet `te_veel`. Het item doet dan niet mee in de overlap, en `item_ongeldig` maakt de uitslag ROOD.
- Geen andere wijzigingen.
- Twee nieuwe tests:
  - 513 tegenover 512 tekens, in beide velden;
  - het gat uit ronde 3: een item met `te_veel` in de export doet niet mee in de overlap.
- Geen bestaande test is aangepast. 80 tests OK.

### H-6-meting herhaald
- De gevallen uit ronde 3 (k=10.000 tegenover n=20.000, en 100 KB): nu 0,01-0,02 s, exit 1 met `item_ongeldig`. Eerst duurde één paar 12,4 s.
- Een paar op de grens (512 tekens): 0,01 s.

### [H-7, P3] Zwaarste toegestane invoer duurt nog minuten
- Waar: `seg_past` (`itemplan.py:596-614`) via `graaf_controles`.
- De drie grenzen samen begrenzen de rekentijd, maar niet "ruim onder 5 s", zoals ADR-010 (Risico's, H-1/H-6) stelt. Met 20 items × 50 ingangen van ~255-512 tekens zonder voorvoegsel (10 items met patronen `"*" + "a"*250 + "b…"`, 10 items met paden `"a"*500…`) kost één paar 5,4 ms in beide richtingen.
- Patronen tegenover paden zijn 250.000 paren: alleen dat deel is al ~23 min. De volle run heb ik na 7 minuten afgebroken.
- De invoer is ~500 KB en blijft binnen elke grens.
- Gevolg: alleen DoS, door een Jira-schrijver met opzet. De Bash-time-out van de aanroeper (hoogstens 10 min) breekt de stap af, en er wordt niets geschreven.
- Aanbeveling:
  1. Pas de zin in ADR-010 aan. De rekentijd is begrensd, maar loopt bij opzettelijk vijandige invoer op tot tientallen minuten; de time-out van de aanroeper vangt dat op.
  2. Of, en dat is sluitend: geef `graaf_controles` een werkbudget, bijvoorbeeld een teller op de stappen van `seg_past` met een maximum van een paar miljoen. Boven dat maximum volgt een invoerfout (exit 2). Dat zijn een paar regels en een test, met daarna een korte herreview.
- Realistische plannen (korte paden, weinig globs) raken dit niet.

### Verificatie (ronde 4)
- `python3 -I test_itemplan.py`: geslaagd, 80 tests OK (3,3 s).
- Diff gelezen: alleen H-6.
- Metingen: zie hierboven.

