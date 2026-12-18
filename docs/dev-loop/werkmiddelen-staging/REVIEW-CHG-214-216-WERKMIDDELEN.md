# Review: wijzigingen worktree-lifecycle, taak-merge, review-poll, gate-runner (CHG-214/215/216/217)

**Laatste stand: herreview ronde 3 (onderaan), besluit GOEDGEKEURD, hoogste ernst P3 (R3-1, niet blokkerend), geen open vragen.** Hieronder eerst ronde 1, dan ronde 2 en 3.

## Ronde 1

```yaml
feature: CHG-214-216-werkmiddelen
type: code
besluit: OPMERKINGEN
bereik: "uncommitted wijzigingen t.o.v. HEAD 6c864d8d1a593c5bf5072bf548388548f9481df3 (branch feature/backlog-in-jira-chg081), 12 bestanden"
hoogste_ernst: P2
ci: "ontbreekt en gemeld (staging, geen workflow); suites zelf gedraaid"
ontwerpvragen:
  - "O1: geen controle tegen opruim/verzet onder een lopende gate of installatie (A11 geschrapt)"
specvragen:
  - "S1: brief zonder veld pakketten geeft FOUT, itemplan laat het veld weg als het item geen pakketten heeft"
  - "S2: opruim van een geregistreerde worktree zonder map geeft GEWEIGERD ontbreekt; blok en omgevingsbestand blijven bezet"
niet_uitgevoerde_controles:
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek, geen manifest of lockfile in het bereik)"
  - "rls-isolation-reviewer: niet van toepassing (geen multi-tenant code)"
  - "proef P-01..P-12 (echte npm/pnpm/yarn/dotnet/gh, echte sessie): buiten deze review"
```

## Besluit
**OPMERKINGEN.** Geen P0 of P1. Wel twee geverifieerde P2-defecten in `worktree-lifecycle` die het contract met limiet-poort en de poortindeling raken. Advies: P2-1 en P2-2 binnen de spec herstellen (G-8 en §2.4), met regressietest, en daarna herreview vóór installatie in `~/.config/devloop/bin`. S1 vóór de doorvoer beantwoorden.

## Gereviewd bereik
- Niet-gecommitte wijzigingen (`git diff`) t.o.v. `6c864d8d1a593c5bf5072bf548388548f9481df3`, 0 commits, opgegeven door de aanroeper.
- 12 bestanden, +5105/−1214 regels. De geïnstalleerde versies in `~/.config/devloop/bin` zijn gelijk aan HEAD (sha256 gecontroleerd).

| Bestand | sha256 |
|---|---|
| worktree-lifecycle/worktree-lifecycle.py | `6fa480023bc6981fbc452bc7978ff00e7c4abf70c78d438d681daf0cb97e2d2c` |
| worktree-lifecycle/test_worktree_lifecycle.py | `2aaf9c4a4a07fd3ddf5f5920a6ac39019adf3626b33ccf23ed6278c1504af819` |
| worktree-lifecycle/README.md | `a6f03aa14e35353e01dbfc7ff026a5d802967df5cd53256f893768271c88587f` |
| taak-merge/taak-merge.py | `a5000a145e7d9ffa1a5a1d61ddd5e50c98137dfe709dd72b38d0d9274df59a1f` |
| taak-merge/test_taak_merge.py | `f87c75d99a7a91ed0e22f2faeb807dd4d02fa24d2275bc111913822dad2eff12` |
| taak-merge/README.md | `61d9a043a9cd9ed935f6523412c920d4a144136ff8c3d1328432eb58786cab78` |
| review-poll/review-poll.py | `034bd2f5dd44508913a117bdeeb7e8356ce5b0dba9e14ac46d7d38923556b45f` |
| review-poll/test_review_poll.py | `9e040bcbd94db29e232dbb9fd97905444509e53cd24eb9ded28cebd457a3ae67` |
| review-poll/README.md | `b141f06cbf6ce720aa3e4e771777535e666ea4fc1deb711b53e5874ef3114843` |
| gate-runner/gate-runner.py | `7a6cf45a74368640116aa24f0e76764974a38cb5ae29aadc97573d0d1ef4a574` |
| gate-runner/test_gate_runner.py | `c5ca6f922d349ecf0bb589c82c9a3c3ff1974786beb3a45f9dc730fee3456b3e` |
| gate-runner/README.md | `b5d7cfec17ee121544e9eda04db334c13f218d9e1e7373887af9161db26cbbc5` |

## Methode
- Type code-review met drie assen (Standards, Spec, Security), na elkaar en zelf uitgevoerd; `code-review-and-quality` als basis voor de assen 1 en 2.
- Norm: WIJZIGINGEN-CHG-214-216-SPEC.md v0.3 (G-1..G-13, §0, §2-§7), voorstel-chg-217.md, ADR-008, limiet-poort SPEC §4.1/§4.6 en `geldig_merkteken`, en de lessen uit REVIEW-CHG-213, REVIEW-LIMIET-POORT en REVIEW-ITEMPLAN.
- Hulpcontroles: secrets (gitleaks 8.30.1 op de diff), design-drift (tegen de spec), dependency-audit en RLS niet van toepassing.
- Alle vijf suites gedraaid in een kopie in de scratchpad, met `python3 -I -W error::ResourceWarning`, zonder `GH_TOKEN`. Daarnaast 35 mutaties en 5 gerichte experimenten.

## Samenvatting
- git-veiligheid (argv, `GIT_VEILIG` met `protocol.ext.allow=never`, geen hooks, time-outs), padcontroles met `lstat` en `O_NOFOLLOW`, het register onder `flock` met atomair schrijven, het omgevingsbestand (strikte tekenset, geen `"`, `$` of `\`), `--ignore-scripts`, terugdraaien van pakketten, taak-merge (nergens uitgecheckt, `--remote-bron`, push zonder force) en review-poll (plaatst nooit iets meer) zijn in orde. De weigerlijsten in worktree-lifecycle en de gate-runner zijn gelijk.
- De merkteken- en hartslaglogica staat er drie keer in. gate-runner en review-poll hebben exact hetzelfde blok; worktree-lifecycle heeft een eigen variant, in strijd met G-8, en die ververst de hartslag niet bij korte commando's (P2-1). `al_aanwezig` kan een omgevingsbestand laten staan dat niet bij het blok past (P2-2).
- De tests zijn breed (437 + 80 groen), maar 9 van de 33 toegepaste mutaties overleven, en de gate-runner-suite laat nog `__pycache__` achter (G-12).

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen

**[P2-1] Hartslag van `installeer` wordt niet ververst bij commando's korter dan 60 s: `worktree-lifecycle.py:995-1017` (tik alleen na `TimeoutExpired`, r.1015), `Merkteken.tik` r.962-972**
- Probleem: `draai` roept `merk.tik()` alleen aan als `p.wait(timeout=min(60, HARTSLAG_INTERVAL_S, rest))` verloopt. Een commando dat binnen de wachtstap klaar is, ververst niets, en tussen de commando's wordt niet getikt. Bij een reeks korte commando's blijft `hartslag` dus gelijk aan `start`.
- Bewijs (geverifieerd): experiment met `HARTSLAG_INTERVAL_S=3` en vier nep-`npm ci` van 2,5 s. De leeftijd van de hartslag bij de start van elk commando was 0,0 / 2,5 / 5,1 / 7,7 s, dus nooit ververst. Met de echte waarden ververst geen enkel commando onder 60 s de hartslag.
- Impact: na 2400 s (`GRENS_PROCES_S`) noemt limiet-poort `stand` het merkteken dood terwijl de installatie nog loopt. `bouw_of_test` wordt dan onterecht onwaar, en ACT-25.9 kan een label weghalen terwijl er gebouwd wordt: precies het risico dat A5 moet afdekken. De eigen A5-stop (1800 s) werkt dan ook niet. De README belooft "hartslag elke 120 s".
- Trigger: meer dan 2400 s aan opeenvolgende korte commando's, bijvoorbeeld een groot deel van de toegestane 20 lockfiles + 20 `dotnet restore` + 50 pakketten.
- Aanbeveling: tik vóór elke wachtstap, zoals `tik(volgende)` in de gate-runner. Het beste is het blok van gate-runner/review-poll over te nemen, want G-8 schrijft voor dat de code gelijk is. De commentaarregel "dit blok is gelijk in … worktree-lifecycle" in `gate-runner.py:80` en `review-poll.py:57` klopt nu niet.
- Regressietest: het experiment hierboven, met de eis dat de leeftijd van de hartslag nooit groter wordt dan interval + wachtstap.

**[P2-2] `al_aanwezig` wijst een nieuw blok toe maar houdt het oude omgevingsbestand: `worktree-lifecycle.py:479-500` (r.494)**
- Probleem: staat de naam niet (meer) in het register, dan kiest `kies` een nieuw blok. Het omgevingsbestand wordt alleen geschreven als `maken` is gezet of als het bestand ontbreekt.
- Bewijs (geverifieerd): na `maak-taak` is blok 0 in het register aan een andere naam gegeven. De herhaalde `maak-taak` geeft `al_aanwezig` met `poortblok {index: 1, basis: 47010}` en variabelen 47010/47011, terwijl het bestand `WORKTREE_PORT_BASE="47000"` en `FV_API_PORT="47001"` houdt.
- Impact: de gate-runner leest het bestand (GR-g) en draait op de poorten van een andere werkmap, wat een poortconflict geeft (OPEN-234 punt 10). Uitvoer en bestand spreken elkaar tegen.
- Trigger: het register is verloren of hersteld (de spec zegt bij een ongeldig register "Carlo herstelt") terwijl de omgevingsbestanden blijven staan.
- Aanbeveling: herschrijf het bestand als `nieuw_blok` waar is of als de inhoud afwijkt. Regressietest: dit scenario (WL-16 dekt alleen een ontbrekend bestand).

**[P3-1] review-poll tikt niet tijdens gh-aanroepen: `review-poll.py:256-265`, `:301-303`.** Per ronde lopen er tot 3 `gh`-aanroepen van elk hoogstens 120 s zonder tik, dus de hartslag kan tot ongeveer 480 s oud worden. G-8 vraagt 120 s, het contract §4.6 hoogstens 300 s. De grens van 2400 s wordt niet gehaald, dus er is geen dood merkteken. Aanbeveling: tik vóór elke gh-aanroep.

**[P3-2] Een tweede signaal na het werk geeft geen JSON: `worktree-lifecycle.py:1216-1219`, `:1247`.** De handlers blijven na `finally` actief. Een signaal tijdens `herstel()` of tijdens het schrijven van de JSON geeft een `Gestopt` (BaseException) buiten `run()`. Gevolg: een traceback, geen JSON, en mogelijk een half teruggezet manifest. gate-runner en review-poll zetten de handlers tijdens het wissen op SIG_IGN en herstellen ze daarna. Status: sterk onderbouwd, niet gereproduceerd.

**[P3-3] Een time-out van de push na `update-ref` is misleidend: `taak-merge.py:35-40`, `:122`.** `run_git` geeft `MISLUKT git_timeout` zonder `feature_nieuw`, en de docstring zegt "niets is dan gewijzigd", terwijl de lokale featurebranch al verzet is. Het kindproces van git (ssh of de https-helper) kan blijven bestaan. Het is herstelbaar: een herhaling geeft `al_gemerged` met push. Aanbeveling: uitkomst `push: mislukt` met `push_fout: time-out`, en `feature_nieuw` meegeven.

**[P3-4] De gate-runner-tests laten `__pycache__` achter: `test_gate_runner.py:22-29` (WRAPPER, `ENV` zonder `PYTHONDONTWRITEBYTECODE`).** Geverifieerd: alleen de gate-runner-suite gedraaid, daarna staat `gate-runner/__pycache__/` er. Dit staat al open sinds REVIEW-CHG-213 P3 en G-12 eist het nu. In de staging-map staat er al een, van 13:05.

**[P3-5] Testgaten: 9 van de 33 toegepaste mutaties blijven groen (G-12).**
Wezenlijk, want er is geen test voor de controle:
- `worktree-lifecycle.py:347`: allowlist via commonpath. WL-29 slaagt via de naamcontrole; er is geen test met een symlink naar buiten die dezelfde naam heeft.
- `worktree-lifecycle.py:1117`: realpath van `--pakket-doel`. Er is geen test met een symlinkmap in W die naar buiten wijst.
- `gate-runner.py:660`: `beheerd_pad` op `omgeving/`. Er is geen test met `.devloop/omgeving` als symlink; GR-25 dekt alleen het bestand.
- `gate-runner.py:523`: `:(exclude).devloop`. Er is geen test van `--eis-schoon` op de hoofdworktree met een niet-genegeerde `.devloop`.
- `gate-runner.py:429`: de grens van 200 worktrees.

Overbodig, want een andere controle vangt het al:
- `worktree-lifecycle.py:1193`: `plan-*` bij `installeer`. De key-controle vangt het, en WL-49 slaagt daardoor ook zonder.
- `worktree-lifecycle.py:1114`: `..`/absoluut pad.
- `worktree-lifecycle.py:492`: symlink van het omgevingsbestand.
- `review-poll.py:426`: de 16 MB-controle tijdens het lopen; de controle achteraf vangt het.

**[P3-6] `--ignore-scripts` is geen volledige grens bij `installeer`.** pnpm draait `.pnpmfile.cjs` (alleen `--ignore-pnpmfile` zet dat uit), yarn classic volgt `yarn-path` uit `.yarnrc`, en MSBuild-targets draaien bij een restore. De gates draaien al projectcode, dus er komt geen nieuwe vertrouwensgrens bij. De README noemt alleen MSBuild. Status: sterk onderbouwd, niet gereproduceerd.

**[P3-7] De logmappen zijn ruimer dan werkregel 4: `gate-runner.py:457-485`, `worktree-lifecycle.py:1203-1205`.** De gate-runner accepteert `--log-dir` = `<H>/.devloop` zelf, wat worktree-lifecycle weigert. Beide accepteren `.devloop/lopend` en `.devloop/omgeving`. Geverifieerd voor worktree-lifecycle: daar wordt `lopend/1/` aangemaakt. limiet-poort negeert namen die geen JSON-bestand zijn, dus het geeft geen fout, alleen vervuiling.

**[P3-8] Eén pakketbeheerder per map gaat zonder melding: `worktree-lifecycle.py:1089-1095`.** Staat er een tweede lockfile in dezelfde map, dan wordt die overgeslagen zonder `notitie`. Advies: een notitie toevoegen.

## Ontwerpvragen
**O1: opruim en verzet onder een lopende gate of installatie.** De code controleert niet of er een levend merkteken (gates of installatie) voor de werkmap bestaat. `loopt_nog` is in §0 A11 geschrapt.
- `verzet` tijdens integratiegates verandert de bestanden onder de test.
- `opruim` slaagt als er alleen genegeerde bestanden zijn, en verwijdert dan werkmap, blok en omgevingsbestand onder een draaiend proces.

Er gaat geen werk verloren: `opruim` weigert bij niet-genegeerde wijzigingen. De uitslag van de gate is dan wel onbetrouwbaar. Opties:
- (a) zo laten en de regel vastleggen in ADR-009 en de orchestratie (XP15, het merkteken);
- (b) `opruim` en `verzet` laten weigeren bij een levend merkteken met dezelfde key in `.devloop/lopend/`, met de levendheidsregel van limiet-poort.

Dit is een besluit voor Carlo of Atlas.

## Specvragen
**S1: een brief zonder `pakketten`.** Geverifieerd: dan geeft `installeer --brief` `FOUT invoerfout` "de brief mist het veld pakketten", exit 2. Dat botst met itemplan:
- In itemplan is `pakketten` optioneel (`itemplan.py:454`, `nodig=False`).
- `kopblok` laat ontbrekende velden weg (`itemplan.py:1161-1166`).

Vraag: geeft AGT-08 `--brief` alleen mee als het item pakketten heeft (doorvoerpunt in build.md 6a), of moet een ontbrekend veld gelden als `[]`? Daarnaast accepteert itemplan bereiken zoals `zod@^3`, die `installeer` weigert. Dat is fail-closed en volgt §2.9, maar AGT-08 moet het weten.

**S2: opruim van een geregistreerde worktree waarvan de map weg is.** Dat geeft `GEWEIGERD ontbreekt`; blok en omgevingsbestand blijven bezet tot iemand met de hand `git worktree prune` draait. §2.10 zegt hier niets over. Is dat de bedoeling (fail-closed, handwerk), of moet `opruim` na een prune `al_opgeruimd` geven?

## Keuzes van de bouwers
| Keuze | Oordeel |
|---|---|
| Eén pakketbeheerder per map (npm, dan pnpm, dan yarn) | Akkoord; graag een notitie (P3-8) |
| `--default` blijft op `maak-taak` | Akkoord: de naam wordt gevalideerd en het is een uitbreiding van de spec |
| `pakketten` verplicht, hoogstens 50 | De grens is akkoord; verplicht zie S1 |
| `maak-plan`: lokale P zonder `origin/P` geeft `bestaat_lokaal` | Akkoord: fail-closed, en `-b` zou toch falen |
| `opruim` van een geregistreerde worktree zonder map geeft `ontbreekt` | Zie S2 |
| `{basis}` altijd getoetst op bindbaarheid | Akkoord (conservatief) |
| `installeer` zonder commando's: GROEN `niets_te_doen` | Volgt §2.9 |
| review-poll `uitslag` OK/MELDING | Akkoord: G-2 vraagt een uitslag, en het veld is nieuw en breekt niets |
| gate-runner maakt de logsubmap vóór de validatie | Volgt de volgorde in §5; een lege map is onschadelijk |
| `.devloop` ontbreekt: INFRASTRUCTUUR `devloop_onbruikbaar` | Akkoord (G-8: niets uitvoeren) |
| `--eis-schoon` sluit `.devloop` uit op de hoofdworktree | Akkoord, anders is het altijd VUIL door de eigen merktekens; de test ontbreekt (P3-5) |
| Onbekende werkmapnaam geeft `onbekende_worktree` | Akkoord (G-7) |
| `valideer` zonder merkteken | Volgt GR-f |
| Hartslag `tik(volgende_stap)` | Akkoord; worktree-lifecycle moet dezelfde krijgen (P2-1) |
| review-poll: git-fout geeft invoerfout | Akkoord (RP-d) |

## Verificatie
- **Suites geslaagd:**

  | Suite | Tests | Uitslag |
  |---|---|---|
  | worktree-lifecycle | 187 | OK |
  | taak-merge | 39 | OK |
  | review-poll | 128 | OK |
  | gate-runner | 83 | OK |
  | itemplan | 80 | OK, 1 overgeslagen |

  Allemaal met `python3 -I -W error::ResourceWarning`, in een kopie.
- **Mutaties:** 35 gedefinieerd, 33 toegepast, 24 gedood, 9 overleefd (P3-5). TM-al_gemerged-push, de vastzittend-takken, de key-controles, de weigerlijsten, `flock`, het terugdraaien en de riskante config worden alle gedood.
- **Experimenten:** P2-1, P2-2, S1 en S2 geverifieerd, en de logmap in `lopend/`.
- **Secrets:** gitleaks op de diff van het bereik: geen vondsten. Er is geen commitgeschiedenis in het bereik.
- **Dependencies:** niet van toepassing; geen nieuwe pakketten, alleen de standaardbibliotheek.
- **Ontwerpafwijking:** tegen de spec v0.3 is de enige afwijking G-8 (het worktree-lifecycle-blok is niet gelijk), opgenomen bij P2-1. A9/CHG-217 is gevolgd: er staan geen databasecommando's in de code.
- **CI:** ontbreekt.

## Beperkingen
- Geen echte npm, pnpm, yarn, dotnet of gh, en geen proef P-01..P-12.
- SIGINT en SIGHUP niet apart getoetst.
- De testbestanden zijn getoetst via draaien en mutaties, niet regel voor regel gelezen. PRC-37 en de voorstellen CHG-214/215/216 zijn alleen via de spec gelezen.

---

# Herreview (ronde 2)

```yaml
feature: CHG-214-216-werkmiddelen
type: code
ronde: 2
besluit: OPMERKINGEN
bereik: "uncommitted wijzigingen t.o.v. HEAD 6c864d8d1a593c5bf5072bf548388548f9481df3; ronde 2 vergeleken met de stand van ronde 1 (kopie, sha256's hierboven); SPEC v0.4"
hoogste_ernst: P3
ci: "ontbreekt en gemeld (staging, geen workflow); suites zelf gedraaid"
ontwerpvragen:
  - "O2: S2 wijkt af van SPEC v0.4 §2.10 (geen git worktree prune, geen ook_opgeruimd); veiliger dan de spec, maar Carlo beslist"
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit en rls-isolation-reviewer: niet van toepassing"
  - "proef P-01..P-12: buiten deze review"
```

## Besluit ronde 2
**OPMERKINGEN.**
- Geen P0, P1 of P2 meer: P2-1, P2-2, P3-1..P3-8, O1, S1 en S2 zijn opgelost (tabel hieronder).
- Er blijft één ontwerpvraag over (O2): in S2 wijkt de code af van de tekst van SPEC v0.4. De afwijking is veilig en voldoende, maar volgens de spec-regel beslist Carlo of de code of de spec verandert.
- **Aanbeveling:** zodra Carlo de S2-variant aanvaardt (of Atlas de spectekst gelijktrekt), keur ik de twaalf sha256's hieronder goed zonder nieuwe review, mits de code niet meer verandert.
- **Aanbevolen vóór installatie, niet blokkerend:** de test voor de pad-controle in `ruim_ingang_op` (N3) en de volgorde in de gate-runner (N1).

| Bestand | sha256 (ronde 2) |
|---|---|
| worktree-lifecycle/worktree-lifecycle.py | `96313c0d9877647b54615f87222852f1b54b4513f8b9a5a70a2c3ca9ae1ee106` |
| worktree-lifecycle/test_worktree_lifecycle.py | `27d5dc88fc37cfbef8b9a2ff3afb74b0ce01ee5c3a4bc7a172dfa64b7961a01a` |
| worktree-lifecycle/README.md | `a187e21de13c63f99df5b43e845370a49de24090084d89fe3e2a40af2fb798a5` |
| taak-merge/taak-merge.py | `a156d052d1d75f6c7a7db9aa83d597bb07bc2396e2e227615a25937e9195ed63` |
| taak-merge/test_taak_merge.py | `b2e8bf4db2648a4e6406a96e6a6cbcae414f642a921d6ee94337ca1c97d22ade` |
| taak-merge/README.md | `6dd997466d774630462fcf2f10942361583d277ed5d183a9e8f333a3acefa2b9` |
| review-poll/review-poll.py | `c5ff344ccff052e7215c51f67bded87e0217ce2ca9d9ab88a994c93fb5e13505` |
| review-poll/test_review_poll.py | `d519402e14c63a53b37ba5337f7e9a7b7c81201cfd96271173556446edcf3738` |
| review-poll/README.md | `bccdf9e8533e906da2e0f5c85f1a51c380b64518ce87cb37598ffd9c27f72b85` |
| gate-runner/gate-runner.py | `d70b5558736fae0763e649cdcbd9816d1c68a5cf3d9377dacc716eb6bc0a06f1` |
| gate-runner/test_gate_runner.py | `341beb92822d06489c6805bb2b403e81ebe461db1877d072b7a5699536e2778f` |
| gate-runner/README.md | `2a29474a20e3ceed047ad9fbc5dbe16d76c41a911ccd9507dbec28c060a1d035` |

## Bevindingen uit ronde 1
| ID | Status | Bewijs |
|---|---|---|
| P2-1 | Opgelost | Het blok van gate-runner/review-poll is overgenomen, met `tik(WACHT_STAP)` vóór elke wachtstap (`worktree-lifecycle.py:1133`). Bewijsgeval herhaald (vier commando's van 2,5 s, interval 3 s): leeftijd van de hartslag 0,0 / 0,6 / 0,6 / 0,6 s (was 0,0 / 2,5 / 5,1 / 7,7). Mutatie gedood door `test_p2_1`, WL-85 en WL-86 |
| P2-2 | Opgelost | `worktree-lifecycle.py:498-505` herschrijft het bestand als de inhoud afwijkt. Bewijsgeval herhaald: het bestand bevat nu 47010/47011, gelijk aan de uitvoer. Mutatie gedood |
| P3-1 | Opgelost | `TikGh` tikt vóór elke gh-aanroep (`review-poll.py:240-251`). Mutatie gedood door RP-25 |
| P3-2 | Opgelost | Handlers op SIG_IGN tijdens het wissen, het terugdraaien en het opbouwen van de uitvoer, daarna hersteld (`worktree-lifecycle.py:1375-1395`). De mutatie overleeft: hiervoor is geen test (zie N3) |
| P3-3 | Opgelost, met een kanttekening | `push: mislukt`, `push_fout` "time-out", `feature_nieuw` (TM-13). Kindprocessen: zie N4 |
| P3-4 | Opgelost | Na alleen de gate-runner-suite ontstaat geen `__pycache__` meer. Er staat nog een oude map van 13:05 in staging (genegeerd en onschadelijk) |
| P3-5 | Opgelost | Nieuwe tests: allowlist met de goede naam als symlink naar buiten, `--pakket-doel` via een symlinkmap, `omgeving/` als symlink (GR), `--eis-schoon` op de hoofdworktree met een niet-genegeerde `.devloop` (GR), en `MAX_WORKTREES` (GR) |
| P3-6 | Opgelost | De README noemt `.pnpmfile.cjs`, `yarn-path` en MSBuild |
| P3-7 | Opgelost, met een kanttekening | worktree-lifecycle weigert vóór het aanmaken. De gate-runner weigert pas ná het aanmaken: zie N1 |
| P3-8 | Opgelost | Een overgeslagen lockfile staat in `notities` (WL-100). Mutatie gedood |
| O1 | Opgelost (optie b) | `loopt_nog` in `verzet` en `opruim` (`worktree-lifecycle.py:799-844`, `:754`, `:925`). Levendheid zoals limiet-poort: `/proc/<pid>/stat` veld 22 en een hartslag van hoogstens 2400 s. Ongeldig met dezelfde key telt als levend. Alle mutaties op de levendheid, de key en de twee aanroepen worden gedood |
| S1 | Opgelost | Een brief zonder `pakketten` geeft GROEN (bewijsgeval herhaald). Mutatie gedood |
| S2 | Opgelost, met een afwijking | `ontbrak_opgeruimd`, exit 0, blok vrij, omgevingsbestand weg (bewijsgeval herhaald). Zie O2 en N2/N3 |

## Afwijkingen die de bouwers noemden
1. **S2 zonder `git worktree prune` en zonder `ook_opgeruimd`.**
   - **Veilig:** geverifieerd met twee ingangen zonder map. Alleen de ingang waarvan `gitdir` naar W wijst verdwijnt; de andere blijft "prunable" staan. Een vergrendelde ingang geeft `vergrendeld` (exit 1), en blok en bestand blijven dan staan. Er wordt niet in een symlinkmap gewist (`islink`), `gitdir` wordt gelezen met `O_NOFOLLOW` en hoogstens 4 KB, en `rmtree` volgt geen symlinks.
   - **Voldoende:** de ingang is daarna weg uit `git worktree list`. Een prune zou ook ingangen van anderen weghalen (bijvoorbeeld een werkmap op een losgekoppelde schijf die niet vergrendeld is); deze variant doet dat niet en is dus veiliger.
   - Toch wijkt de code af van SPEC v0.4 §2.10: daarom ontwerpvraag O2.
   - Beperkingen: N2 (relatieve paden) en N3 (testgat).
2. **O1: elke soort telt, ook ongeldig met dezelfde key.** Dat volgt de tekst van v0.4 (§2.7, §2.10: "elke soort"). Gevolg voor de orchestratie: een lopende review-poll met dezelfde key blokkeert `opruim` en `verzet` ook, bij `--vastzittend` tot 12 uur. Een taakworktree heeft key T, de feature- en integratieworktree delen key E. Dat is verdedigbaar (fail-closed), maar moet in references/parallel.md en ADR-009 staan.
3. **WL-101 zonder eindmarkering.** De test vergelijkt vanaf de beginmarkering tot de eerste dubbele lege regel na `class Merkteken:`, dus de hele klasse tot en met `wis`. Ik heb het blok ook zelf vergeleken: de drie zijn gelijk. Dat volstaat. Een vaste eindmarkering is robuuster, want een blanco regel in de klasse zou de vergelijking stil inkorten.
4. **TM-13 toetst het stoppen van kindprocessen niet.** Zie N4.
5. **GR-36..38 weigeren alles onder `lopend/` en `omgeving/`.** Dat volgt G-11 in v0.4 ("of een map daaronder") en worktree-lifecycle doet hetzelfde. Wel klopt de volgorde niet: zie N1.

## Nieuwe bevindingen (allemaal P3)

**[N1, P3] De gate-runner maakt de logmap aan vóór de reserveringscontrole: `gate-runner.py:490-493`.**
- `beheerd_pad(…, maak=True)` maakt de mappen, pas daarna volgt `log_dir_gereserveerd`.
- Geverifieerd: `run --log-dir <H>/.devloop/lopend/AB-2-gates-1.json` geeft FOUT (exit 2), maar de map `lopend/AB-2-gates-1.json/` blijft staan.
- Gevolg (volgt uit de code, niet apart gedraaid): `loopt_nog` in worktree-lifecycle leest die naam als een ongeldig merkteken met key AB-2, dus als levend. Daardoor weigert `opruim` van die taakworktree (`loopt_nog`) tot iemand de map weghaalt, en limiet-poort telt hem als een onzeker merkteken (bouwen of testen).
- Trigger: alleen een verkeerde `--log-dir` van AGT-08.
- Aanbeveling: controleer vóór het aanmaken, zoals worktree-lifecycle (`:1330-1333`), met een regressietest die nagaat dat de map niet bestaat.

**[N2, P3] S2 herkent geen relatieve `gitdir`: `worktree-lifecycle.py:850-866`.**
- Met `worktree.useRelativePaths=true` (git ≥ 2.48; hier 2.53) staat in `gitdir` `../../../.worktrees/<naam>/.git`.
- `realpath` lost dat op ten opzichte van de huidige map, waardoor `opruim` `ingang_niet_gevonden` geeft (exit 1). Geverifieerd.
- Het faalt veilig. Aanbeveling: een relatief pad oplossen ten opzichte van de ingangsmap.

**[N3, P3] Testgaten in de gewijzigde delen: 4 van de 21 mutaties overleven.**
- **Wezenlijk:** de pad-controle in `ruim_ingang_op` (`worktree-lifecycle.py:861`, `os.path.realpath(os.path.dirname(tekst)) != doel`).
  - Zonder die controle wist de code de eerste ingang in alfabetische volgorde, die van een andere werkmap kan zijn. Die werkmap is dan geen git-worktree meer: de bestanden blijven, maar HEAD en de index zijn weg.
  - De test `test_s2_geregistreerde_worktree_zonder_map_wordt_opgeruimd` vangt dat niet, omdat de doelingang (`AB-10-AB-12`) vóór de andere (`AB-10-AB-99`) sorteert.
  - Aanbeveling: een tweede ingang die vóór de doelingang sorteert (bijvoorbeeld `AB-10-AB-11`).
- **Minder wezenlijk:**
  - SIG_IGN tijdens het wissen (`:1377`): er is geen test.
  - De grens van 200 bestanden in `lopend/` (`:823`): er is geen test.
  - `except MerkertekenFout` in `review-poll.py:259`: overbodig, want `_main` vangt dezelfde fout met dezelfde uitvoer.

**[N4, P3] Bij een time-out van de push blijven kleinkindprocessen van git staan: `taak-merge.py:38-43`.**
- `subprocess.run(timeout=…)` doodt alleen git zelf. `git-remote-https` of `ssh` kunnen blijven lopen tot hun eigen I/O faalt.
- SPEC v0.4 TM-13 verwacht "geen git-kindproces meer", maar de test controleert dat niet; de nep-git laat zelf een `sleep` als wees achter.
- Er gaan geen gegevens of locks verloren. Aanbeveling: de push via `Popen(start_new_session=True)` starten en bij een time-out met `killpg` stoppen, en dat in TM-13 toetsen.

**[N5, P3, aandachtspunt] `opruim` van een werkmap zonder map controleert `loopt_nog` niet: `worktree-lifecycle.py:914-924`.** Dat pad keert terug vóór `weiger_als_het_loopt`. De volgorde in §2.10 ("controles (met `loopt_nog`)") laat dat open. Omdat de map al weg is, is het risico klein: alleen het blok en het omgevingsbestand komen vrij terwijl er nog een merkteken leeft.

## Ontwerpvraag
**O2: S2-variant.** SPEC v0.4 §2.10 schrijft `git worktree prune` en het veld `ook_opgeruimd` voor. De code verwijdert alleen de ingang van W en weigert een vergrendelde ingang. Opties:
- (a) de spectekst gelijktrekken met de code (aanbevolen: veiliger, raakt geen andere werkmappen);
- (b) de code laten prunen zoals de spec zegt.

Carlo beslist.

## Verificatie ronde 2
- **Suites geslaagd** (met `python3 -I -W error::ResourceWarning`, kopie in de scratchpad, zonder `GH_TOKEN`):

  | Suite | Tests | Uitslag |
  |---|---|---|
  | worktree-lifecycle | 205 | OK |
  | taak-merge | 40 | OK |
  | review-poll | 129 | OK |
  | gate-runner | 89 | OK |
  | itemplan | 80 | OK, 1 overgeslagen |

  Na alleen de gate-runner-suite ontstaat geen `__pycache__` meer.
- **Mutaties op de gewijzigde delen:** 21, waarvan 17 gedood en 4 overleefd (N3).
- **Bewijsgevallen herhaald:** P2-1, P2-2, S1, S2. Nieuw: S2 met een tweede ontbrekende ingang, met een vergrendelde ingang en met een relatieve `gitdir`, en de gate-runner-logmap in `lopend/`.
- **Merkteken-blok:** gelijk in de drie werkmiddelen (WL-101 en eigen vergelijking).
- **Secrets:** gitleaks 8.30.1 op de diff van ronde 2: geen vondsten.
- **CI:** ontbreekt.

## Beperkingen ronde 2
- Geen echte npm, pnpm, yarn, dotnet of gh, en geen proef P-01..P-12.
- De nieuwe tests heb ik beoordeeld via mutaties en steekproeven, niet regel voor regel.
- Niet getoetst: S2 met een `.git`-ingang op een ander bestandssysteem en met submodules.

---

# Herreview (ronde 3)

```yaml
feature: CHG-214-216-werkmiddelen
type: code
ronde: 3
besluit: GOEDGEKEURD
bereik: "uncommitted wijzigingen t.o.v. HEAD 6c864d8d1a593c5bf5072bf548388548f9481df3; ronde 3 vergeleken met de stand van ronde 2; alleen de restpunten N1-N5, O2 en regressies"
hoogste_ernst: P3
ci: "ontbreekt en gemeld (staging, geen workflow); suites zelf gedraaid"
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit en rls-isolation-reviewer: niet van toepassing"
  - "proef P-01..P-12: buiten deze review"
```

## Besluit ronde 3
**GOEDGEKEURD** voor installatie, voor precies deze twaalf bestanden. Er is geen P0, P1 of P2 en geen open ontwerp- of specvraag. O2 is gesloten: Carlo aanvaardde de S2-variant en SPEC v0.4 is bijgewerkt (historieregel "Na herreview ronde 2"). Er blijft één P3 open (R3-1, een testgat) die de installatie niet blokkeert. Er zijn geen commits: de goedkeuring geldt voor de sha256's hieronder. Een latere wijziging vraagt een nieuwe review.

| Bestand | sha256 (goedgekeurd) |
|---|---|
| worktree-lifecycle/worktree-lifecycle.py | `9e7350e143105392c9f5d3329a5232c5a237a7f16de16cde32733521211eca68` |
| worktree-lifecycle/test_worktree_lifecycle.py | `e55d4e6b9dad83ffa0cddffefd80e6a0156f8fed237176daa7ac91ff7cb351fc` |
| worktree-lifecycle/README.md | `5ce361778e747352268345efa958a65fcecb8d453584ce9c2e7901a9591ec389` |
| taak-merge/taak-merge.py | `d2fd51c4f1b11635de99f715209e8b443008ab01bced53a2621514d0e42032f7` |
| taak-merge/test_taak_merge.py | `d4720ad36e9e1408d54186457c92e8c8bbdea1263f15717e192634bb7e4ab1fe` |
| taak-merge/README.md | `edeb104bbad95af169e016a74d93f6cd5bf680c270a591336a8c228f93dbcf2b` |
| review-poll/review-poll.py | `9d611fde4a0045cc1e26651cb3027d341a93900a50188410959055a891fe06eb` |
| review-poll/test_review_poll.py | `d519402e14c63a53b37ba5337f7e9a7b7c81201cfd96271173556446edcf3738` |
| review-poll/README.md | `bccdf9e8533e906da2e0f5c85f1a51c380b64518ce87cb37598ffd9c27f72b85` |
| gate-runner/gate-runner.py | `9a31b216a498b2b2fc8ccab1ca561232ffb01043de6b849431143ff0fb934bba` |
| gate-runner/test_gate_runner.py | `0523b21aa285b49e8048d8a1a9922ff64a89944342864556e033bb7c7fc67a22` |
| gate-runner/README.md | `32f9d26a5964f8c7b6c30a15a0f0804b724e0801e056175ae25dddc855e6c120` |

## Restpunten uit ronde 2
| ID | Status | Bewijs |
|---|---|---|
| N1 | Opgelost | De gate-runner controleert eerst zonder aanmaken en maakt de map pas daarna (`gate-runner.py:493-497`). Bewijsgeval herhaald: `--log-dir .devloop/lopend/AB-2-gates-1.json` geeft FOUT `log_dir_gereserveerd` en de map bestaat niet. Mutatie (eerst aanmaken) gedood door GR-x6 |
| N2 | Opgelost | Een relatief `gitdir` wordt opgelost ten opzichte van de ingang (`worktree-lifecycle.py:861`). Bewijsgeval herhaald met `worktree.useRelativePaths=true`: `ontbrak_opgeruimd`, exit 0. Mutatie gedood |
| N3 | Opgelost | Nieuwe tests voor de pad-controle (de mutatie die de eerste ingang zou wissen wordt nu gedood), voor SIG_IGN tijdens het wissen en voor de grens van 200 in `lopend/`: alle drie de mutaties gedood |
| N4 | Opgelost in de code | git draait in een eigen procesgroep en `killpg` bij een time-out (`taak-merge.py:37-54`). Eigen experiment: het kleinkind (`sleep 300` onder de nep-git) is na de time-out weg. TM-13b vangt een regressie niet: zie R3-1 |
| N5 | Opgelost | `loopt_nog` staat nu vóór de tak voor een ontbrekende map (`worktree-lifecycle.py:914`). Bewijsgeval: map weg plus een levend merkteken geeft `loopt_nog` (exit 1) en de ingang blijft. Mutatie gedood |
| O2 | Gesloten | Carlo aanvaardde de variant; SPEC v0.4 is bijgewerkt. Bewijsgevallen herhaald: een andere ingang zonder map blijft staan, een vergrendelde ingang wordt geweigerd |
| Overbodige `except` (review-poll) | Opgelost | Weggehaald; `_main` vangt `MerkertekenFout` met dezelfde uitkomst |
| Eindmarkering G-8 | Opgelost | Het blok tussen de twee markeringen is in alle drie de bestanden byte-gelijk (sha256 `94d3db01…d744`); WL-101 vergelijkt tussen de markeringen |

## Regressies
Ik heb de diff ten opzichte van ronde 2 helemaal gelezen: 4 scripts en de README's van worktree-lifecycle, taak-merge en gate-runner. Er is geen regressie gevonden.
- In taak-merge krijgt nu elke git-aanroep `stdin=DEVNULL` en een eigen sessie. Dat is strenger dan voorheen en verandert de uitvoer niet.
- `loopt_nog` geldt nu ook voor de route `al_opgeruimd`. Dat is conservatief: alleen bij een levend merkteken met dezelfde key.

## Nieuwe bevinding

**[R3-1, P3] TM-13b vangt het terugdraaien van de procesgroep-fix niet: `test_taak_merge.py:497-516`.**
- Beide mutaties blijven groen: `killpg` vervangen door `p.kill()`, en `start_new_session` weghalen.
- Oorzaak: na de kill wacht `p.communicate()` (`taak-merge.py:51`) tot ook het kleinkind de pijp sluit. Dat is na 30 s, en daarna is het kleinkind vanzelf weg.
- De suite duurt met de mutatie 43 s in plaats van 6 s. Een regressie zou de push dus laten hangen tot de remote-helper stopt, zonder dat een test faalt.
- Aanbeveling: in TM-13b een tijdgrens toetsen, bijvoorbeeld "cmd_merge keert binnen 10 s terug".
- Bijkomend restrisico: een afstammeling die de procesgroep verlaat (setsid) en de pijp vasthoudt, laat `communicate()` zonder time-out wachten. Een tijdgrens op die tweede `communicate()` sluit dat uit.

Dit blokkeert de installatie niet, want de code doet het juiste (geverifieerd).

## Verificatie ronde 3
- **Suites geslaagd** (met `python3 -I -W error::ResourceWarning`, kopie in de scratchpad, zonder `GH_TOKEN`):

  | Suite | Tests | Uitslag |
  |---|---|---|
  | worktree-lifecycle | 211 | OK |
  | taak-merge | 41 | OK |
  | review-poll | 129 | OK |
  | gate-runner | 91 | OK |
  | itemplan | 80 | OK, 1 overgeslagen |

  Alleen itemplan laat nog `__pycache__` achter; dat valt buiten het bereik.
- **Mutaties:** 8, waarvan 6 gedood en 2 overleefd (R3-1).
- **Bewijsgevallen herhaald:** N1, N2, N4 (eigen experiment met een kleinkind), N5 en S2 (andere ingang, vergrendelde ingang).
- **Secrets:** gitleaks 8.30.1 op de diff van ronde 3: geen vondsten.
- **CI:** ontbreekt.

## Beperkingen ronde 3
- Geen echte npm, pnpm, yarn, dotnet of gh, en geen proef P-01..P-12. Die horen bij de proef na de installatie.
