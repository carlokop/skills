# Gelijkheidsrapport S6: reviewskills cloud-Sentinel gelijk met lokaal (2026-12-15)

**Opdracht:** ADR-007 S6, met de werkregel van doorvoerlijst stap 7b. De vier skills in `docker/sentinel/config/skills/` volgen nu de inhoud van `agents/sentinel/skills/`, ingekort en in het Engels. Wat in de cloud anders moet, staat in de skill gemarkeerd met `[cloud]` en een reden.
**Status:** niet gecommit. Carlo reviewt en commit zelf.

## Bronnen

| Skill (cloud) | Lokale bron | Commit bron | Oude cloudversie |
|---|---|---|---|
| `dependency-audit` | `agents/sentinel/skills/dependency-audit` | `f3e5a5b` | `e01b3af` |
| `design-drift` | `agents/sentinel/skills/design-drift` | `828ddcf` | `e01b3af` |
| `rls-isolation-reviewer` | `agents/sentinel/skills/rls-isolation-reviewer` | `0d05487` | `e01b3af` |
| `secrets-detection` | `agents/sentinel/skills/secrets-detectie` | `f3e5a5b` | `e01b3af` |

Omgeving waarin de skills draaien: `config/AGENTS.md`, `config/prompts/{code,security}.md`, `src/config/skills.ts` en `src/review/job.ts`. Een skillpass krijgt AGENTS.md, de skilltekst en het UNTRUSTED-blok. Hij krijgt geen typeprompt. De pass heeft alleen Read, Grep en Glob: geen shell, geen netwerk, geen GitHub en geen CI-uitslag. De uitvoer is JSON met `findings`, `questions` en `limitations`. De norm staat in `context/norm/` (basisbranch). De service leidt het verdict zelf af: `changes` bij elke `critical` of `high`, ook met status `open`. Ernstvertaling volgens ADR-007: P0 = `critical`, P1 = `high`, P2 = `medium`, P3 = `low`.

**Frontmatter:** in alle vier byte voor byte ongewijzigd (`name`, `description`, `types`, `model`, `effort`, `fallback`, `paths`). Daardoor blijven de verwachtingen in `test/config.test.ts` en `test/job.test.ts` gelden. Ik heb dat gelezen, niet gedraaid.

**Vaste cloudredenen (verwijzing in de tabellen):**
- **R-ENV**: de pass heeft geen shell, netwerk, package manager, scanner, database, GitHub of CI-uitslag.
- **R-OUT**: de uitvoerregels van de service (`config/AGENTS.md`): JSON-velden, maximaal 10 bevindingen, bestaand = `low` met "already existed", statussen `verified`/`probable`/`open`, het verdict komt van de service.
- **R-AGT**: de regel staat al in `config/AGENTS.md` of in het UNTRUSTED-blok, en die krijgt elke skillpass mee. Hij geldt dus nog steeds.
- **R-NORM**: de norm komt uit de basisbranch (`context/norm/`, c5e3516). PR-tekst en PR-bestanden gelden niet als norm of goedkeuring. `context/norm/` bevat alleen de regelbestanden in de root en `docs/adr/` (`src/review/context.ts` r.26-27). Ander ontwerp en andere regels leest de skill daarom in `repo/`. Wijzigt de diff zo'n bestand, dan geldt de oude kant van de hunks voor de gewijzigde delen; voor de rest van het bestand geldt `repo/`, want dat deel is niet gewijzigd. **Beperking:** een diff bevat alleen hunks, niet het hele oude bestand. De omweg werkt dus alleen als het model de hunks correct terugleest.
- **R-TAAL**: Sentinel communiceert in het Engels (ADR-007, aanvulling 2026-12-15).
- **R-PASS**: de service start de skill als aparte pass via `types` en `paths`. Hij is geen hulpcontrole van `sentinel-review` stap 5.3.

## 1. dependency-audit

| # | Regel uit de lokale versie (lijst a) | Status | Toelichting |
|---|---|---|---|
| D1 | Doel: kwetsbaar, niet-ondersteund of verdacht, plus een passende oplossing | gelijk | |
| D2 | Alleen beoordelen wat de wijziging verandert | gelijk | |
| D3 | Bestaande problemen apart als "bestaand" | cloud-specifiek aangepast | R-OUT: `low` met "already existed" |
| D4 | De skill wijzigt geen dependencies of lockfiles | gelijk | |
| D5 | Taal Nederlands, identifiers ongewijzigd | cloud-specifiek aangepast | R-TAAL; regel voor identifiers in AGENTS.md |
| D6 | CI/Dependabot vervangt de beoordeling niet (drie redenen) | niet overgenomen | R-ENV: de cloud leest geen CI, dus er valt niets af te wegen. De inhoud (peerDependencies, bereikbaarheid, herkomst, scripts) zit in stap 1-4 |
| D7 | Eerst de CI-uitslag lezen (`gh pr checks`) | niet overgenomen | R-ENV: geen GitHub of shell. In plaats daarvan staat er een vaste zin in `limitations` |
| D8 | Alleen zelf een audit draaien als de CI-controle ontbreekt | niet overgenomen | R-ENV: geen package manager of netwerk |
| D9 | Stap 1: wat verandert er (direct/indirect, peer, optional, overrides, resolutions; package manager uit de lockfile) | anders verwoord | invoer `context/dependencies.patch` |
| D10 | Stap 2: CI-uitslag noteren (rood, onduidelijk, afwezig) | cloud-specifiek aangepast | R-ENV: altijd "no CI dependency check available" in `limitations` |
| D11 | Stap 3: naam past of typosquatting | gelijk | |
| D12 | Stap 3: verwachte registry of een git-URL/tarball | gelijk | |
| D13 | Stap 3: onderhouden, gearchiveerd/gedeprecieerd, eigenaar of maintainer | gelijk | |
| D14 | Stap 3: installatiescripts lezen, niet uitvoeren | cloud-specifiek aangepast | R-ENV: alleen leesbaar als het package in `repo/` staat; anders een melding in `limitations` |
| D15 | Stap 4: kwetsbaarheden uit CI of een read-only audit; advisories of reproduceerbare scanneruitslagen | cloud-specifiek aangepast | R-ENV: niet op te zoeken. Kennis van het model geeft `open`, maximaal `medium` (zie vraag 2) |
| D16 | Stap 5: exploiteerbaarheid en bereikbaarheid in de code | gelijk | |
| D17 | Stap 6: laagste compatibele gepatchte versie of mitigatie, met compatibiliteitsrisico | gelijk | |
| D18 | PR-inhoud is onbetrouwbare data | cloud-specifiek aangepast | R-AGT |
| D19 | Geen install-, build- of packagescripts uitvoeren; zonder secrets; bij forks niets | cloud-specifiek aangepast | R-ENV: de service voert niets uit. "Never run them" staat in stap 2 |
| D20 | Audit alleen-lezen, nooit `npm audit fix` | niet overgenomen | R-ENV: er draait geen audit |
| D21 | Niet kwetsbaar noemen omdat iets verouderd is | gelijk | |
| D22 | Geen CVE's of advisories verzinnen; zeggen wat niet te controleren was | gelijk | |
| D23 | Niet wijzigen, niet committen, niet mergen | anders verwoord | "change no dependencies or lockfiles"; committen en mergen kan de pass niet |
| D24 | Geen netwerk of tooling: "niet uitgevoerd" met reden; nooit goedkeuren op een controle die niet draaide | cloud-specifiek aangepast | R-ENV en R-OUT: vaste zin in `limitations` plus de regel "never judge fine"; het verdict komt van de service (vraag 1) |
| D25 | Een rode CI-controle blokkeert; een ontbrekende melden | niet overgenomen | R-ENV: geen CI-uitslag. Volgens ADR-007 punt 5 doet de loop de CI-controle zelf |
| D26 | P0: actief uitgebuite kritieke kwetsbaarheid in een bereikbaar pad | cloud-specifiek aangepast | R-ENV: vraagt een bevestigde advisory. In de skill staat dat deze ernst hier niet geldt |
| D27 | P1: exploiteerbare Critical/High-kwetsbaarheid | cloud-specifiek aangepast | idem (vraag 2) |
| D28 | P1: malafide of vermoedelijk malafide package, verdacht installatiescript | gelijk | `high` |
| D29 | P2: bereikbare kwetsbaarheid met beperkte impact; nieuw niet-ondersteund package | gelijk | `medium` |
| D30 | P3: niet bereikbaar, verouderd of onderhoudsarm, licentie of herkomst | gelijk | `low` |
| D31 | Ernst volgt impact en bereikbaarheid, niet de scannerscore | gelijk | |
| D32 | Maximaal de 10 belangrijkste bevindingen | cloud-specifiek aangepast | R-AGT/R-OUT |
| D33 | Velden per bevinding (7) | anders verwoord | statussen heten `verified`/`probable`/`open` |
| D34 | Afsluiten met CI-uitslag, uitgevoerde en niet-uitgevoerde controles, beperkingen | cloud-specifiek aangepast | R-OUT: in `limitations` |
| D35 | Geverifieerde P0/P1 blokkeert | cloud-specifiek aangepast | R-OUT: de service blokkeert op elke `high`/`critical` |
| D36 | Vermoeden van een malafide package: P1 met voorbehoud | gelijk | "say it is not confirmed; it still blocks" |
| D37 | P2/P3 blokkeren niet | cloud-specifiek aangepast | R-OUT: volgt uit het verdict van de service |
| D38 | Inzet: hulpcontrole bij `sentinel-review` stap 5.3 | cloud-specifiek aangepast | R-PASS: `types: [code, security]` en `paths` op manifesten |

## 2. secrets-detection (lokaal: secrets-detectie)

| # | Regel uit de lokale versie (lijst a) | Status | Toelichting |
|---|---|---|---|
| S1 | Doel: gecommitte of blootgestelde credentials vinden, en wat er moet gebeuren | gelijk | |
| S2 | Alleen beoordelen wat de wijziging verandert | gelijk | |
| S3 | Secrets van vóór het bereik apart als "bestaand" | cloud-specifiek aangepast | R-OUT: `low` met "already existed" |
| S4 | Niets wijzigen, niet roteren of intrekken, nooit inloggen | anders verwoord | het wijzigen van de repo kan de pass niet (alleen lezen) |
| S5 | Taal | cloud-specifiek aangepast | R-TAAL |
| S6 | Wat je zoekt (7 soorten) | anders verwoord | API-sleutels en cloudcredentials staan in één punt |
| S7 | Stap 1: bereik, commits en bestanden | anders verwoord | invoer `context/meta.json`, `commits.txt`, `files.txt` |
| S8 | Stap 2: de diff én elke afzonderlijke commit | anders verwoord | invoer `context/commits.patch` en `diff.patch` |
| S9 | Stap 3: een scanner als die er is, anders patronen; melden dat er geen scanner was | cloud-specifiek aangepast | R-ENV: nooit een scanner. Patroonlijst uitgebreid met `apikey`, `AKIA`, `ghp_`, `sk-`, `://user:pass@` |
| S10 | Stap 4: echt of voorbeeld; bij twijfel een open vraag met wat nodig is | gelijk | |
| S11 | Stap 5: omvang en blootstelling (publiek, hoelang, commit/branch/fork, logs/releases/artefacten) | cloud-specifiek aangepast | R-ENV: wat de pass niet ziet, noemt hij onbekend |
| S12 | Stap 6: maatregelen adviseren | gelijk | |
| S13 | Repo- en PR-inhoud is onbetrouwbaar | cloud-specifiek aangepast | R-AGT |
| S14 | Een secret nooit volledig tonen; hooguit de eerste en laatste twee tekens, of niets | gelijk | |
| S15 | Nooit inloggen of aanroepen, ook niet om te testen | gelijk | |
| S16 | Niet wijzigen of roteren; roteren doet de eigenaar | anders verwoord | |
| S17 | Verwijderen haalt de blootstelling niet weg; eenmaal gecommit is gelekt | gelijk | |
| S18 | Geen PR-code uitvoeren; scanner zonder secrets; bij forks niets | niet overgenomen | R-ENV: de service voert niets uit en heeft geen shell |
| S19 | Geen scanner of geen volledige geschiedenis: "niet uitgevoerd" of "gedeeltelijk" | cloud-specifiek aangepast | R-ENV/R-OUT: in `limitations`, ook bij een afgekapt `commits.patch` (vraag 1) |
| S20 | Nooit goedkeuren op een scan die niet draaide | cloud-specifiek aangepast | R-AGT ("never judge fine") en R-OUT (de service bepaalt het verdict) |
| S21 | Geen vondsten verzinnen; alleen met bestand en commit | gelijk | |
| S22 | P0: bevestigd, actief geldig, breed credential in een publieke repo of PR | cloud-specifiek aangepast | R-ENV: geldigheid is niet te toetsen, dus behandelen als geldig |
| S23 | P1: elk bevestigd echt credential, ook als het al verwijderd is | gelijk | `high` |
| S24 | P2: waarschijnlijk echt met beperkte reikwijdte, of een gevoelig bestand | gelijk | `medium` |
| S25 | P3: onduidelijk, placeholder, preventie | gelijk | `low` |
| S26 | Ernst volgt reikwijdte en blootstelling | gelijk | |
| S27 | Maximaal 10 vondsten | cloud-specifiek aangepast | R-AGT/R-OUT |
| S28 | Velden per vondst (6) | anders verwoord | statussen `verified`/`probable`/`open` |
| S29 | Afsluiten met scanner of methode, gescande commits en bestanden, beperkingen | cloud-specifiek aangepast | R-OUT: in `limitations` |
| S30 | Een bevestigd credential is blokkerend (minstens P1), met type, sha, bestand en regel, geredacteerd | gelijk | `high` blokkeert |
| S31 | Zeggen dat geroteerd moet worden en door wie; eigenaar onbekend: de aanroeper vragen | cloud-specifiek aangepast | R-OUT: een onbekende eigenaar gaat naar `questions` |
| S32 | Verwijderen, geschiedenis opschonen en preventie als aanbeveling | gelijk | |
| S33 | Vermoeden: open vraag (P2/P3); blokkeert alleen als het niet uit te sluiten is en de kans groot | gelijk | |
| S34 | Nooit goedkeuren zolang een bevestigd secret openstaat, ook na verwijdering | cloud-specifiek aangepast | R-OUT: `high` "even if already removed … it blocks"; het verdict komt van de service |
| S35 | Inzet: hulpcontrole bij `sentinel-review` stap 5.3 | cloud-specifiek aangepast | R-PASS: `types: [code, security]`, geen `paths` (draait altijd) |

## 3. design-drift

| # | Regel uit de lokale versie (lijst a) | Status | Toelichting |
|---|---|---|---|
| G1 | Doel: code klopt met wat is goedgekeurd | gelijk | |
| G2 | Wijzigt niets: geen code, geen diagrammen | gelijk | |
| G3 | Het ontwerp is de norm; een afwijking is een bevinding over de code | gelijk | |
| G4 | … tenzij de taak een goedgekeurde ontwerpwijziging noemt | cloud-specifiek aangepast | R-NORM: alleen de basisversie van het taakitem telt. Wijzigt de PR het taakitem, dan geldt de oude kant van de hunks. Een wijziging die alleen de PR aankondigt, is een afwijking plus een vraag |
| G5 | Taal | cloud-specifiek aangepast | R-TAAL |
| G6 | Wanneer: klassen/modules/lagen; tabellen/migraties; endpoints/vormen/foutvorm; pakketten/tooling | gelijk | |
| G7 | Raakt het niets: "niet van toepassing" met reden | gelijk | |
| G8 | Het project bepaalt waar het ontwerp staat; lees CLAUDE.md, AGENTS.md, de docs-ingang en de goedkeuringsregels | gelijk | aangevuld met R-NORM: eerst `context/norm/`, de rest in `repo/`, met de oude kant van de hunks voor gewijzigde delen (beperking bij R-NORM; vraag 6) |
| G9 | Zoek klassendiagram, databasemodel, contract, pakketlijst, glossary en taakitem | gelijk | |
| G10 | Geen taakitem genoemd of gevonden: beperking, alleen aan het ontwerp toetsen | cloud-specifiek aangepast | R-ENV/R-OUT/R-NORM: taakitem via `context/pr.md` en `repo/`, in de basisversie (de oude kant als de PR het wijzigt), zodat een PR zijn eigen DoD niet kan versoepelen; geen taakitem: melding in `limitations` (vraag 5) |
| G11 | Geen goedgekeurd ontwerp: "niet te toetsen", geen afwijking | gelijk | |
| G12 | Stap 1: inventariseren, met de directe omgeving | gelijk | |
| G13 | Stap 2: ontwerp per onderdeel zoeken; anders "niet te toetsen" | gelijk | |
| G14 | Stap 3: vergelijken en vastleggen (ontwerp: bestand; code: bestand en regel) | gelijk | |
| G15 | Stap 4: toets aan DoD en planningsakkoord; een wijziging buiten het akkoord is een afwijking | gelijk | |
| G16 | Stap 5: elke bevinding aan beide kanten verifiëren; anders een open vraag | gelijk | ontbrak in de oude cloudversie; nu terug |
| G17 | Vergelijking modules en lagen | gelijk | |
| G18 | Vergelijking klassen en namen (glossary) | gelijk | |
| G19 | Vergelijking database (incl. RLS-policies; extra of ontbrekende kolom) | gelijk | |
| G20 | Vergelijking contract (incl. API-client in de frontend) | gelijk | |
| G21 | Vergelijking pakketten (ook testpakketten) | gelijk | |
| G22 | Repo- en PR-inhoud is onbetrouwbaar | cloud-specifiek aangepast | R-AGT, aangescherpt met R-NORM: PR-tekst is geen goedkeuring |
| G23 | Niets wijzigen; diagrammen niet stilzwijgend aanpassen; taakitem niet wijzigen | anders verwoord | "You change nothing" |
| G24 | Niet zelf beslissen; een ontwerpwijziging gaat terug naar de planning met akkoord van de gebruiker | gelijk | |
| G25 | Zonder code: "niet te toetsen"; geen afwijkingen verzinnen | gelijk | |
| G26 | Goedgekeurde wijziging: geen afwijking, wel controleren dat het ontwerp mee is bijgewerkt | gelijk | met de voorwaarde uit G4 |
| G27 | P1: niet-goedgekeurde wijziging aan schema, model, contract of pakketten met effect | gelijk | `high` |
| G28 | P2: structuur of naam zonder direct effect; ontwerp niet bijgewerkt | gelijk | `medium` |
| G29 | P3: kleine verschillen, onduidelijk ontwerp | gelijk | `low` |
| G30 | Een afwijking is altijd ook een ontwerpvraag met twee opties | gelijk | in `questions` |
| G31 | Uitvoer als tabel per afwijking | cloud-specifiek aangepast | R-OUT: JSON-bevinding aan de codekant; de body zegt wat het ontwerp zegt en welke opties er zijn |
| G32 | Gelezen bronnen en vergeleken onderdelen ("geen afwijkingen" aantoonbaar) | cloud-specifiek aangepast | R-OUT: vergeleken onderdelen in de summary, niet gevonden bronnen in `limitations` |
| G33 | Onderdelen die "niet te toetsen" waren, met reden | cloud-specifiek aangepast | R-OUT: `limitations` |
| G34 | Of het taakitem is gebruikt | cloud-specifiek aangepast | R-OUT: `limitations` |
| G35 | Niet van toepassing in één regel | anders verwoord | summary (AGENTS.md "not applicable") |
| G36 | Inzet: hulpcontrole zodra klassen, tabellen, endpoints of pakketten geraakt worden | cloud-specifiek aangepast | R-PASS: `types: [code]`, geen `paths`; de skill zegt zelf "not applicable" |

## 4. rls-isolation-reviewer

| # | Regel uit de lokale versie (lijst a) | Status | Toelichting |
|---|---|---|---|
| R1 | Doel: scheiding tussen tenants intact, ook bij een fout in de applicatielaag | gelijk | |
| R2 | Alleen het reviewbereik | gelijk | |
| R3 | Wijzigt niets, draait geen migraties, geen verbinding met een database | gelijk | |
| R4 | Taal | cloud-specifiek aangepast | R-TAAL |
| R5 | Wanneer (5 soorten wijzigingen) | gelijk | ontbrak in de oude cloudversie; nu terug. Let op: de pass start alleen als `paths` past (vraag 4) |
| R6 | Raakt het niets: "niet van toepassing" | gelijk | |
| R6b | (niet in de bron) Project niet multi-tenant: "not applicable" | toegevoegd (volgt uit description) | stond in de oude cloudversie; volgt uit de description "multi-tenant applicatie" van de bron |
| R7 | Lees de norm: CLAUDE.md, AGENTS.md, regels (bv. `.claude/rules/`), databaseontwerp, ADR's | cloud-specifiek aangepast | R-NORM: basisversies. Root-regelbestanden en ADR's uit `context/norm/`; overige regels en het databaseontwerp uit `repo/`, met de oude kant van de hunks; ontbreken ze, dan een melding in `limitations` (vraag 6). Na de toets aangepast: eerst stond er alleen `context/norm/`, waardoor regels en databaseontwerp wegvielen |
| R8 | Zoek tenantkolom, sessievariabele of functie, rollen, testpatroon | cloud-specifiek aangepast | R-NORM: dezelfde bronnen als R7; deze conventies staan meestal in regels of databaseontwerp buiten `context/norm/` |
| R9 | Geen norm: de controles als standaard gebruiken en melden | gelijk | |
| R10 | Afwijking van het ontwerp: ontwerpvraag, niet zelf beslissen | gelijk | `questions` |
| R11 | Stap 1: inventariseren (tenant, globaal, koppeltabel) | gelijk | |
| R12 | Stap 2: controles per tabel en codepad | gelijk | |
| R13 | Stap 3: het omzeilpad zoeken | gelijk | |
| R14 | Stap 4: tests controleren (tweede tenant) | gelijk | ontbrak als stap in de oude cloudversie |
| R15 | Stap 5: verifiëren met bestand, regel, pad en trigger; anders een open vraag | gelijk | |
| RA1 | A: tenantkolom `NOT NULL` met FK | gelijk | |
| RA2 | A: `ENABLE` en `FORCE ROW LEVEL SECURITY` | gelijk | |
| RA3 | A: policy per commando; `WITH CHECK` bij INSERT en UPDATE | gelijk | |
| RA4 | A: fail closed zonder context | gelijk | |
| RA5 | A: index op de tenantkolom | gelijk | |
| RA6 | A: uniekheid met de tenantkolom | gelijk | |
| RA7 | A: views met `security_invoker`; `SECURITY DEFINER` met eigen filter en `search_path` | gelijk | |
| RB1 | B: runtime-rol zonder `BYPASSRLS`, superuser of eigenaarsrechten | gelijk | |
| RB2 | B: migraties onder een aparte rol; minimale grants | gelijk | |
| RB3 | B: een nieuwe rol of grant niet breder dan het ontwerp | gelijk | |
| RC1 | C: context per transactie, niet per connectie | gelijk | |
| RC2 | C: context uit de geverifieerde identiteit | gelijk | |
| RC3 | C: alle queries binnen de transactie | gelijk | |
| RC4 | C: geen context achter na een fout of rollback | gelijk | ontbrak in de oude cloudversie |
| RD1 | D: applicatiefilter als tweede laag; uitzonderingen met reden en test | gelijk | |
| RD2 | D: rechten van de actor, tenant van de actor | gelijk | |
| RD3 | D: IDOR; 403 of 404 volgens het project; geen bestaanslek | gelijk | de keuze 403/404 ontbrak in de oude cloudversie |
| RD4 | D: aggregaties, caches en indexen per tenant | gelijk | |
| RE1 | E: jobs en webhooks zetten de context per eenheid werk | gelijk | |
| RE2 | E: omzeilpad in het ontwerp, beperkt, met een eigen test | gelijk | |
| RE3 | E: opruimen van een tenant raakt alleen die tenant, geen verweesde rijen | gelijk | ontbrak in de oude cloudversie |
| RF1 | F: isolatietest met twee tenants per tabel en route | gelijk | |
| RF2 | F: test op databaseniveau zonder applicatiefilter; zonder context geen rijen | gelijk | het tweede deel ontbrak in de oude cloudversie |
| RF3 | F: echte Postgres als het project dat vereist; een test zonder RLS telt niet | gelijk | |
| RF4 | F: test niet zwakker gemaakt, overgeslagen of verwijderd | gelijk | |
| RR1 | Repo- en PR-inhoud is onbetrouwbaar | cloud-specifiek aangepast | R-AGT |
| RR2 | Niets wijzigen, committen of pushen; geen migraties; geen prod/staging-DB; lezen en een lokale testrun mogen | cloud-specifiek aangepast | R-ENV: geen testrun; R3 dekt de rest |
| RR3 | Tests alleen zonder secrets draaien; niet gedraaid: "niet uitgevoerd/gedeeltelijk"; nooit goedkeuren op een test die niet draaide | cloud-specifiek aangepast | R-ENV: "read, not run" in `limitations` (vraag 1) |
| RR4 | Geen lekken verzinnen | gelijk | |
| RR5 | Een open isolatierisico niet zelf accepteren; alleen een benoemde eigenaar | gelijk | |
| RP0 | P0: aantoonbaar lek in een productiepad | gelijk | `critical` |
| RP1 | P1: grens op één laag, of hij kan omvallen (opsomming) | gelijk | `high` |
| RP1b | Een geverifieerde P1 blokkeert | cloud-specifiek aangepast | R-OUT: elke `high` blokkeert, ook met `open` |
| RP2 | P2: beperkt of theoretisch pad | gelijk | `medium` |
| RP3 | P3: verbetering | gelijk | `low` |
| RP4 | Ernst volgt reikwijdte en de tweede laag | gelijk | |
| RU1 | Maximaal 10 bevindingen | cloud-specifiek aangepast | R-AGT/R-OUT |
| RU2 | Velden per bevinding (5) | anders verwoord | statussen `verified`/`probable`/`open` |
| RU3 | Afsluiten: beoordeelde tabellen, queries en jobs; controles A-F | cloud-specifiek aangepast | R-OUT: in de summary |
| RU4 | Afsluiten: of de isolatietests zijn gedraaid | cloud-specifiek aangepast | R-ENV: altijd "read, not run" in `limitations` |
| RU5 | Niet van toepassing in één regel | anders verwoord | summary |
| RU6 | Inzet: hulpcontrole zodra tabellen, migraties, repositories, queries, jobs of use cases geraakt worden | cloud-specifiek aangepast | R-PASS: alleen bij een securityreview (c5e3516) en alleen als `paths` past (vraag 4) |


## Telling

| Skill | gelijk | anders verwoord | cloud-specifiek aangepast | niet overgenomen | toegevoegd | weggevallen |
|---|---|---|---|---|---|---|
| dependency-audit (38) | 15 | 3 | 15 | 5 | 0 | 0 |
| secrets-detection (35) | 15 | 6 | 13 | 1 | 0 | 0 |
| design-drift (36) | 25 | 2 | 9 | 0 | 0 | 0 |
| rls-isolation-reviewer (57 + 1 toegevoegd) | 44 | 2 | 11 | 0 | 1 | 0 |

## Wat de oude cloudversie had en de lokale niet

| Skill | Regel in de oude cloudversie | Wat ermee gedaan |
|---|---|---|
| alle | frontmatter (`types`, `model`, `effort`, `fallback`, `paths`) | behouden, ongewijzigd (servicebesturing; tests verwachten hem) |
| alle | uitvoerveldnamen `limitations`, `questions`, `status` | behouden (R-OUT; S8 is nog niet doorgevoerd, vraag 1) |
| dependency-audit | vaste zin "no advisory lookup possible" in `limitations` | behouden en uitgebreid met "no CI dependency check" |
| dependency-audit | kwetsbaarheid uit eigen kennis: `open`, maximaal `medium` | behouden als `[cloud]` (vraag 2) |
| dependency-audit | installatiescripts alleen lezen als het package in `repo/` of vendored staat | behouden als `[cloud]` |
| dependency-audit | "recent version jump" bij herkomst | vervallen: staat niet in de lokale versie (vraag 3) |
| dependency-audit | "a new package imported nowhere is itself worth a remark" | vervallen: staat niet in de lokale versie (vraag 3) |
| secrets-detection | extra patronen `apikey`, `AKIA`, `ghp_`, `sk-`, `://user:pass@` | behouden als `[cloud]`: vervanging voor de ontbrekende scanner |
| secrets-detection | "whether the repo is public as far as you can see from the repo" | behouden, opgenomen in stap 5 (onbekend benoemen) |
| secrets-detection | eigenaar noemen "if that is evident from the repo" | behouden, samengevoegd met S31 |
| secrets-detection | publieke brede sleutels `critical`, anders `high` | behouden (komt overeen met lokaal P0/P1) |
| design-drift | toetsen aan `context/norm/` (basisbranch) | behouden als `[cloud]` (R-NORM), aangevuld voor ontwerp buiten `context/norm/` (vraag 6) |
| design-drift | PR-tekst is geen goedkeuring; een aangekondigde ontwerpwijziging gaat naar `questions` | behouden als `[cloud]` |
| design-drift | "not assessable" in `limitations` | behouden |
| rls-isolation-reviewer | norm uit `context/norm/` | behouden als `[cloud]` |
| rls-isolation-reviewer | tests statisch beoordelen; "not executed but only read" in `limitations` | behouden als `[cloud]` |
| rls-isolation-reviewer | test tegen een in-memory-DB telt niet | behouden (staat ook lokaal) |


## Grootte

| Skill | Oud (bytes) | Nieuw (bytes) | Lokale bron (bytes) |
|---|---|---|---|
| dependency-audit | 3123 | 4157 | 5456 |
| secrets-detection | 3084 | 4808 | 6306 |
| design-drift | 3815 | 5496 | 6058 |
| rls-isolation-reviewer | 5580 | 8189 | 9599 |
| **Totaal** | **15602** | **22650** | **27419** |

De cloudversies zijn ongeveer 45% groter dan eerst. De oude versies misten lokale regels (onder meer G16, R5, R14, RC4, RE3 en RF2), en de omweg voor de norm kost tekst. Ten opzichte van de lokale bron zijn ze 17% kleiner.

## Niet getoetst

- De tests van de Sentinel-repo heb ik niet gedraaid (opdracht: daar niets draaien). De frontmatter is byte voor byte gelijk. De eerste 80 tekens van elke body zijn uniek (`job.test.ts` zoekt daarop). Een body is langer dan 200 tekens. Dat heb ik gelezen, niet gedraaid.
- Er is geen gedragstoets met scenario's gedaan (die is volgens 7b(4) alleen verplicht voor de grote skills). Of het model de oude kant van een hunk correct gebruikt als norm (R-NORM), is dus niet getoetst.

## Open vragen voor Carlo

1. **Vaste meldingen van Sentinel: waar ze komen te staan**
   Het gaat om: in het ADR is besloten dat Sentinel vaste, verwachte beperkingen van de cloudomgeving (geen CI-uitslag, geen scanner, geen opzoeking van kwetsbaarheden, tests alleen gelezen) apart meldt als notities. Ze blokkeren dan niet. Echte gaten in de review (een afgekapt bestand, een deel dat niet bekeken is) blokkeren wel (ADR-007 S8, velden `notes` en `gaps`). Die scheiding zit nog niet in de service: die kent alleen één lijst met beperkingen (`limitations`). De vier skills schrijven hun vaste meldingen daarom nu in die ene lijst.
   Advies: zo laten. Zet de vaste meldingen in de skills om naar notities in dezelfde wijziging waarmee de service de scheiding krijgt. De skillregels staan al op de wijzigingslijst in het ADR.
   Bij nee (nu al notities schrijven): de skills geven een veld op dat de service nog niet kent. Die meldingen gaan dan verloren of de uitvoer is ongeldig.

2. **Bekende kwetsbaarheden in dependencies blokkeren in de cloud niet**
   Het gaat om: lokaal blokkeert een kwetsbaarheid met een hoge of kritieke score die in de code bereikbaar is. De cloud-Sentinel heeft geen netwerk en kan geen beveiligingsadvies (advisory) opzoeken. Een kwetsbaarheid die hij uit eigen kennis kent, meldt hij daarom als onbevestigd en hoogstens als "medium". Zo'n melding blokkeert niet.
   Advies: zo laten. Laat de controle op bekende kwetsbaarheden over aan CI of Dependabot, die de loop zelf controleert. Sentinel blokkeert dan niet op kennis die hij niet kan nagaan.
   Bij nee (hoge ernst toestaan): een onbevestigde, mogelijk verouderde melding uit het model blokkeert de merge. Elke hoge ernst blokkeert, ook als de status onzeker is.

3. **Twee controles die alleen de oude cloudversie had**
   Het gaat om: de oude cloudversie van de dependency-controle keek ook naar "een opvallende recente versiesprong" en "een nieuw package dat nergens in de code wordt gebruikt". De lokale skill heeft die controles niet. Omdat de inhoud de lokale skill volgt, heb ik ze geschrapt.
   Advies: neem ze op in de lokale skill `dependency-audit`, bij het inkorten en vertalen van de lokale Sentinel-skills (doorvoerlijst stap 14). Bij de volgende gelijktrekking komen ze dan ook in de cloud terug.
   Bij nee: beide controles bestaan in de cloud en lokaal niet meer.

4. **De tenant-isolatiecontrole start bij veel relevante wijzigingen niet**
   Het gaat om: de cloud start de RLS-controle alleen als een gewijzigd bestand past bij de bestandspatronen in de skill (`paths`). Die patronen dekken SQL, migraties, `*Repository*`, `*DbContext*`, `db/`, en namen met tenant, middleware, interceptor of job. Ze dekken niet:
   - controllers, handlers en use cases die tenantdata lezen of schrijven;
   - webhooks, import en export;
   - code voor actor en autorisatie;
   - schema- of entiteitsbestanden zonder "Repository" of "DbContext" in de naam.

   De lokale skill noemt die wijzigingen wel als reden om te controleren. Daarnaast draait de cloudcontrole alleen bij een securityreview, niet bij een gewone codereview. Ik heb de patronen niet aangepast, omdat de instellingen bovenaan de skill (frontmatter) volgens de opdracht gelijk moesten blijven.
   Advies: breid de patronen uit, bijvoorbeeld met `**/*[Cc]ontroller*`, `**/*[Hh]andler*`, `**/*[Uu]se[Cc]ase*`, `**/*[Ww]ebhook*`, `**/*[Ii]mport*`, `**/*[Ee]xport*`, `**/*[Aa]uth*` en `**/*[Ee]ntit*`. Doe dat als aparte wijziging met een test in `test/config.test.ts`. Kies daarbij of de controle ook bij een codereview moet draaien, of dat de loop bij elke wijziging met tenantdata een securityreview vraagt.
   Bij nee: zo'n wijziging krijgt alleen de algemene securitycontrole ("authorization and tenant isolation"). De specifieke controles op tenantcontext, applicatiefilter en isolatietests vallen dan weg, en bij een gewone codereview is er helemaal geen tenantcontrole.

5. **Het taakitem staat in Jira, waar Sentinel niet bij kan**
   Het gaat om: de ontwerpcontrole toetst of de wijziging doet wat de Definition of Done vraagt en binnen het planningsakkoord blijft. Sinds het backlog naar Jira is verhuisd (CHG-081), staat het taakitem niet meer in de repo. De cloud-Sentinel kan Jira niet lezen. De skill meldt dan "toets aan de Definition of Done ontbrak".
   Advies: laat de loop de Jira-sleutel, de Definition of Done en de verwijzing naar het akkoord in de PR-beschrijving zetten, als informatie. Een ontwerpwijziging die alleen de PR noemt, blijft een vraag aan de mens, en de loop handelt die af tegen Jira.
   Bij nee: de toets aan de Definition of Done draait in de cloud nooit. Die toets ligt dan alleen bij Trace en de conformiteitstoets van Atlas.

6. **Ontwerp en regels uit de basisbranch ontbreken voor Sentinel**
   Het gaat om: Sentinel moet het ontwerp en de regels gebruiken zoals ze op de basisbranch staan, niet de versie uit de PR. De service kopieert daarvoor alleen `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, `CODE_REVIEW.md`, `GLOSSARY.md` en `docs/adr/` (`src/review/context.ts` r.26-27). Daardoor ontbreken altijd:
   - voor de ontwerpcontrole: het klassendiagram, het databasemodel en het contract;
   - voor de tenant-isolatiecontrole: het databaseontwerp en de regels over architectuur, database en autorisatie (zoals `.claude/rules/`).

   Beide skills lezen die bestanden nu in de versie van de PR (`repo/`). Voor de stukken die de PR wijzigt, nemen ze de oude kant van de diff. Een diff toont alleen de gewijzigde stukken, niet het hele oude bestand. Deze omweg leunt er dus op dat het model die stukken goed terugleest.
   Advies: laat de service ook `docs/architecture/` en `.claude/rules/` uit de basisbranch kopiëren (ADR-007 wijziging S5 noemt alleen `docs/architecture`; `.claude/rules/` moet erbij), of maak de lijst instelbaar. Daarna kan de omweg uit beide skills.
   Bij nee: de omweg blijft. Bij een grote of afgekapte diff kan het model de PR-versie van het ontwerp of de regels als norm nemen, en een PR die het ontwerp aanpast, toetst dan deels tegen zichzelf.

## Onafhankelijke toets (socrates-licht, 2026-12-15)

**Oordeel:** aanpassen, maar klein. Er waren geen weggevallen regels. De punten:

| # | Punt van socrates-licht | Ernst | Verwerkt |
|---|---|---|---|
| 1 | rls: de norm alleen uit `context/norm/` liet het databaseontwerp en de tenantconventies wegvallen (bron r.24-29) | P2 | de omweg uit design-drift opgenomen (`repo/`, de oude kant van de hunks, ontbreken melden), gemarkeerd `[cloud]`; R7 en R8 bijgewerkt |
| 2 | design-drift: de oude kant van de diff bevat alleen hunks | P3 | in de skill: de oude kant geldt voor de gewijzigde delen, `repo/` voor de rest; de beperking staat bij R-NORM |
| 3 | design-drift: voor de DoD-toets geldt de basisversie van het taakitem | P3 | in de skill (taakitem en stap 4); G4 en G10 bijgewerkt |
| 4 | rls: "not multi-tenant" staat niet in de bron | P3 | blijft staan; als R6b met de status "toegevoegd (volgt uit description)" |
| 5 | vraag 4 te smal | — | uitgebreid met webhooks, import/export, actor/autorisatie, schema/entiteiten en "alleen bij security" |
| 6 | vraag 6: rls en `.claude/rules/` ontbraken | — | toegevoegd |
| 7 | vragen niet zelfstandig leesbaar | — | alle vragen herschreven in gewone woorden, met de codes tussen haakjes |

## Besluiten van Carlo (2026-12-15)

- Vraag 1, 2 en 3: volgens advies.
- Vraag 4: patronen uitbreiden en de controle ook bij een codereview laten draaien, als nieuwe Sentinel-wijziging S10 met test.
- Vraag 5: nee. De DoD gaat niet in de PR-beschrijving; de toets aan de Definition of Done blijft bij Trace en de conformiteitstoets van Atlas.
- Vraag 6: de service kopieert ook `docs/architecture/` en `.claude/rules/` uit de basisbranch (S5 uitgebreid). Daarna kan de omweg uit `design-drift` en `rls-isolation-reviewer`.

Vastgelegd in ADR-007 (aanvulling 2026-12-15) en de doorvoerlijst (stap 3a en 14).
