# Voorstel CHG-223 – Skills Engels, kleiner en opgeruimd

Status: **Goedgekeurd (2026-12-22, Carlo)**, B-217, op vraag 106-110 en 121-127 · Versie: 1.1 · Datum: 2026-12-22 · Door: Socrates (AGT-02) · **Doorvoer stap 1-5 uitgevoerd** (commits ae542ee, 52f334b, d8c6123, 2089e9c, 756b5d7, 9243ba5, 6e04196); **rooktest (stap 6) gedaan op 2026-12-22**: 5 van 7, afgerond met besluit van Carlo (§4, OPEN-259); twee open vragen voor later (OPEN-262, OPEN-263)

**Akkoord.** Carlo beantwoordde op 2026-12-22 in de sessie alle twaalf vragen volgens het advies met ja (B-217):
- 106: de vertaalregel;
- 107: de skills van Atlas (akkoord op de plugin atlas);
- 108: de skills van Socrates (akkoord op de plugin socrates);
- 109: de skills van Sentinel (akkoord op de plugin sentinel);
- 110: skill-router vertalen (akkoord op de plugin neo);
- 121: de skills van de dev-loop (akkoord op de plugin devloop);
- 122: de gedeelde skills in beide plugins laten;
- 123: verdict-normalization verwijderen;
- 124: skill-router bewaren tot de Loop 1-doorvoer;
- 125: volgorde: eerst de inhoud, dan de vertaling;
- 126: oudere stukken niet herschrijven;
- 127: versies per plugin één keer omhoog.

Alles volgens advies, dus geen nacontrole nodig. **De doorvoer volgt pas na een go van Carlo, per stap van §4.** Beschermde agentbestanden worden alleen gewijzigd na een go per bestand (CHG-223 wijzigt er geen). Niets wordt gecommit of gepusht zonder go.

| | |
| --- | --- |
| Rust op | `docs/dev-loop/organisatie/`: `register.yaml` 0.19 (B-216), `doorvoerlijst.md` 0.19, overzichten 0.19, `voorstel-chg-222.md` v1.0 en `voorstel-chg-221.md` v1.0 (Goedgekeurd 2026-12-22; alleen gelezen). Skills in `agents/*/skills/` (werkmap met niet-gecommitte wijzigingen van CHG-219..222, gelezen 2026-12-22). Dry run en toetsbestanden in `/home/carlo/.claude/backup/skills-dry-2026-12-22/` (buiten de repo; gelijk aan de eerdere kopie in de scratchpad), hierna: *dry run* |
| Aanleiding | Verzoek van Carlo (2026-12-22, via de hoofdsessie): alle skills in het Engels, de uitvoer naar hem blijft Nederlands; skills kleiner zodat het laden minder context kost; Socrates toetst dat elke skill functioneel gelijk blijft; het verschil in kB; en welke skills weg kunnen, met reden. Eerder besluit van Carlo (2026-12-15): inkorten en vertalen met een gelijkheidstoets, akkoord per beschermde plugin |
| Wijzigt | Doorgevoerd in stap 1-5 (zie de kop). Volgens de go op de doorvoer: register, overzichten, doorvoerlijst en logboeken; de SKILL.md-bestanden per plugin (§4). Het akkoord op alle vijf plugins is gegeven (B-217) |
| Controle | socrates-licht en atlas-licht op v0.1 en v0.2 (2026-12-22); bevindingen verwerkt in v0.2 en v0.3; op v0.2 geen blokkerende punten. Geen nacontrole: alle antwoorden volgens advies |

**Legenda.** Codes zoals in CHG-222. **kB** = 1000 bytes. **Dry run** = de nieuwe versies buiten de repo; niets daarvan staat in de repo. **Vertaalregel** = §2 A. **Gedeelde skills** = `architectuurprofielen`, `documenten-bijwerken`, `kort`, `overdracht`, `vragen-en-akkoordrondes` (byte-gelijk in atlas en socrates). **Beschermde plugin** = atlas, socrates, sentinel, neo: geen skill daarvan gaat de repo in zonder het akkoord van Carlo op die plugin (gegeven: B-217) en een go op de doorvoer. **[vN]** = vraag N in §7.

## 1. Feiten

| # | Feit | Bron |
| --- | --- | --- |
| 1 | Nu: 65 SKILL.md in vijf plugins, samen 456.453 B (456,5 kB). De beschrijvingen staan altijd in de sessielijst; hun grootte hangt af van de meetwijze (§2 B) | meting dry run (hoofdsessie, 2026-12-22) |
| 2 | Dry run: 55 skills, 377.453 B (−79,0 kB, −17,3%): 5 skills weg (−25,5 kB, waarvan de vier van CHG-222 19.932 B), 60 skills vertaald en ingekort (≈ −28,5 kB, ≈ 7%), de 5 gedeelde skills één keer in plaats van twee (−25,1 kB) | meting dry run (hoofdsessie; nagemeten bij de controle van v0.2); `overbodig.md` |
| 3 | Vertalen levert weinig op: de bronnen waren al compact, bijna elke regel is een regel, drempel of verbod, en vaste Nederlandse zinnen en sjablonen blijven letterlijk. Devloop was al grotendeels Engels (−3,2%). Het geheugen schatte samen met inkorten ~45% | makersrapporten (`atlas-B-rapport.md` r.11, `devloop-rapport.md` r.2); geheugen `skills-engels-communicatie-nederlands` |
| 4 | De 5 gedeelde skills zijn byte-gelijk in atlas en socrates (cmp). `atlas.md`, `atlas-licht.md`, `socrates.md` en `socrates-licht.md` laden `kort` (en Atlas en Socrates ook `vragen-en-akkoordrondes`) voor, zonder pluginnaam; alleen `morpheus.md` gebruikt `socrates:vragen-en-akkoordrondes` | `overbodig.md` r.16-27, r.51-69; frontmatter van de agentbestanden |
| 5 | In de bron weigert `yaml.safe_load` de beschrijving van 18 SKILL.md (17 skills; een gedeelde skill telt twee keer). In de dry run staan 19 beschrijvingen tussen aanhalingstekens; alle 55 doorstaan `yaml.safe_load` | controle socrates-licht en atlas-licht op v0.1; Grep op de dry run |
| 6 | Toetsen: vijf toetsers, niet de makers, lazen bron en nieuw regel voor regel (`toets-atlas-AB.md`, `toets-atlas-C.md`, `toets-D-devloop.md`, `toets-socrates.md`, `toets-sentinel-neo.md`); daarna een verificatieronde (`toets-verificatie.md`). 2 blokkerende bevindingen (risk-triggers: zin over de securityreview; paginalijst: inhoud van de advieslijst) en 17+ kleine. Alle zijn in de dry run hersteld (`fix.py` en handwerk) | toetsbestanden; hoofdsessie |
| 7 | Herstel steekproefsgewijs nagelopen (Grep, 2026-12-22): criterium aanpak Nederlands in implementatieplan en slice-spec; geen "approval of the technical design" meer; label "**Controle:**" in uml-class-diagram; paginalijst zonder "page type" of "design level". Bij de controle van v0.1 bleek "paginatype" elders deels "page type" (architect-cms-configuratie, architectuurprofielen, ontwerp-controle); de hoofdsessie herstelde dat; de dry run bevat nu nergens "page type" of "design level" | Grep op de dry run (2026-12-22, ook na v0.2); controle v0.1 |
| 8 | Taalregel: 54 van de 55 nieuwe skills zeggen dat de uitvoer Nederlands is, in wisselende vorm ("Output to the user is Dutch.", "All output to the user is Dutch.", "**Language.**" in devloop, "**Taal:** Nederlands" in sentinel). `skill-router` heeft geen taalregel | Grep op de dry run |
| 9 | Alleen SKILL.md is vertaald. Niet in de dry run: `references/` (4× `model-json.md` in atlas, `review-poll-outcomes.md` in devloop) en `scripts/` | Glob `agents/*/skills/*/*/**` |
| 10 | De dry run is gemaakt uit de werkmap, met de niet-gecommitte skillwijzigingen van CHG-219..222: 17 gewijzigde bestanden (16 SKILL.md en `pr-lifecycle/references/review-poll-outcomes.md`), 12 verwijderde `references/` van dev-loop-orchestration en de ongetrackte map `slice-spec/`. De go's daarvoor (deel CHG-219 stap 6, de skillstappen van deel CHG-220, deel CHG-221 stap 1, deel CHG-222 stap 3) staan nog op "wacht op go". Ook register 0.19 en de overzichten zijn nog niet gecommit | `toets-verificatie.md` r.3; git status; `doorvoerlijst.md` r.15, r.32, r.107 |
| 11 | `task-allocation`, `task-brief`, `review-triage`, `simplicity-review` (19.932 B, 19,9 kB) zijn al verwijderd in het model (CHG-222, B-216 vraag 98, 99); de bestanden gaan weg in doorvoerstap 4 en 6 van CHG-222 | `voorstel-chg-222.md` §2 E, §4; register r.371 |
| 12 | `verdict-normalization` (≈ 5,5 kB): de beschrijving zegt "Not used in the slice loop (PRC-39); do not select this skill"; register: "vervallen in de loop (CHG-219)"; geen agent laadt hem. CHG-222 §2 E besloot "bewaren" en wijzigt r.47 | register r.348; `overbodig.md` r.43; `voorstel-chg-222.md` §2 E |
| 13 | `skill-router` (5,8 kB): `neo.md` noemt hem niet; slice-build.js geeft geen regel `Skills:` mee en roept hem niet aan; register: status `koppelen`, "niet genoemd in neo.md". CHG-222 §2 E: "Geen skill van Neo of Neo-diep wordt verwijderd"; §3.5 noemt skill-router een skill van Neo. CHG-222 stap 7 past r.74 aan (Neo-licht) | register r.314; `overbodig.md` r.45; `voorstel-chg-222.md` §2 E, §3.5 |
| 14 | De NAS-Sentinel staat in een andere werkmap (`/home/carlo/Development/docker/sentinel/`) en draait eigen kopieën van vier skills in `config/skills/` (al Engels, met frontmatter `types`, `model`, `effort`, `paths`). Dat zijn niet de skills uit deze repo. Een ongeldige skill daar stopt de dienst bij het starten. Model en effort staan in `config/AGENTS.md` | `docker/sentinel/README.md` r.16, r.25-42 |
| 15 | Pakketdocument `05-skills.md` r.55, r.71, r.73 verwijst naar de koppen "Open vragen voor de gebruiker" en "De grill-momenten" van `vragen-en-akkoordrondes`; in de dry run zijn die Engels | `toets-verificatie.md` §3 N7; Grep |
| 16 | Al in de bron, niet door de dry run: `regie` r.12 verwijst naar `references/limit-resume.md` (in de werkmap verwijderd) en ACT-25.1; `trace.md` r.59 en `atlas.md` r.46 noemen "Trace-modus"/"Atlas-modus", ACT-32.5 en "aanvaardbaar", die `conformity-check` niet kent; `backlog-manager.md` r.20 noemt een markerregel die `jira-taakstroom` niet heeft | `toets-verificatie.md` §3 N6; `toets-socrates.md` |
| 17 | Morpheus of Neo-licht staan nog in: architect-clarification, architect-componentontwerp, architect-implementation-plan, uml-class-diagram, `vragen-en-akkoordrondes` (beide kopieën), regie, backlog-regie, risk-triggers, stack-dotnet, stack-nextjs, verification-before-completion en skill-router (en in de vier skills die CHG-222 verwijdert) | Grep `agents/*/skills/*/SKILL.md` (2026-12-22) |
| 18 | Model en voorstellen verwijzen naar regelnummers van Nederlandse skills (bijv. CHG-222 §3.5: risk-triggers r.3, r.25, r.31). Na vertaling kloppen die nummers niet meer | `voorstel-chg-222.md`; `toets-atlas-C.md` (regelbestanden r.34 → r.36) |
| 19 | Plugin-versies nu: atlas 0.2.0, socrates 0.2.0, sentinel 0.4.0, neo 0.1.0, devloop 0.4.0. CHG-222 stap 9 verhoogt devloop (0.5.0 als die vrij is), neo, atlas en socrates elk één keer, bij latere stappen; sentinel niet. Trace heeft ook een `plugin.json` (0.1.0), zonder skills. `marketplace.json` heeft geen versienummers | `agents/*/.claude-plugin/plugin.json`; `doorvoerlijst.md` r.21; `.claude-plugin/marketplace.json` |
| 20 | `marketplace.json` r.36 en `agents/devloop/README.md` r.11 noemen "17 skills" in devloop | beide bestanden |
| 21 | Regel behoud_skills (r.185 AGT-30, r.187 AGT-21): de doorvoer mag geen skill uit `neo.md` of `neo-diep.md` verwijderen of vervangen. De drie devloop-skills staan er niet letterlijk in: r.185 zegt dat verification-before-completion niet in neo.md staat (koppelen); r.187 noemt bij `oordeel` "de stack-skill en verification-before-completion". De skillrijen geven AGT-30, AGT-21 en AGT-31 (Trace) als gebruikers van stack-dotnet, stack-nextjs en verification-before-completion | register r.185, r.187, r.353, r.359, r.360 |
| 22 | Agents laden een deel van deze skills voor in hun frontmatter: `atlas.md` (kort, vragen-en-akkoordrondes), `atlas-licht.md` (kort, ontwerp-controle), `socrates.md` (kort, vragen-en-akkoordrondes), `socrates-licht.md` (kort, requirements-validation, requirements-clarification), `sentinel.md` (de vijf sentinel-skills), `backlog-manager.md` (jira-taakstroom, pr-lifecycle, status-report). De rest laden ze op aanroep. Hun gedrag loopt dus via de nieuwe tekst, terwijl hun bestand gelijk blijft | frontmatter `agents/*/agents/*.md` |

## 2. Voorstel

### A. Vertaalregel [v106]
- Instructies in het Engels. Letterlijk Nederlands blijven: vaste zinnen, sjablonen, statussen, akkoordnamen, en koppen, labels en veldnamen waarnaar een andere skill, agent of document verwijst (bijv. paginatype, ontwerpniveau).
- Elke skill houdt of krijgt een taalregel: wat een mens leest is Nederlands (vorm per plugin, feit 8). `skill-router` krijgt er geen: zijn uitvoer is één regel `Skills: …` voor Neo zelf, en neo.md regelt de taal.
- Beschrijvingen: Engels, met 1-2 Nederlandse kernwoorden waar een Nederlands verzoek op matcht (bijv. bouwcontract, architectuurkeuze, wens); tussen aanhalingstekens waar ": " erin staat (feit 5).
- Bij de doorvoer gaan twee koppen van `vragen-en-akkoordrondes` terug naar het Nederlands ("De grill-momenten", "Open vragen voor de gebruiker (akkoordvorm)"), zodat `05-skills.md` niet hoeft te veranderen (feit 15, ASM-307).
- Alleen SKILL.md wordt vertaald (feit 9, ASM-306).
- Functioneel gelijk: geen stap, regel, drempel, verbod, ID, pad of vaste zin verdwijnt of verandert (§9).

### B. Per plugin [v107..v110, v121]
Gemeten na het herstel (hoofdsessie, ASM-308). Gekozen variant: gedeelde skills in beide plugins [v122].

| Plugin | Skills nu → na | Nu (kB) | Na (kB) | Verschil | Wat |
| --- | --- | --- | --- | --- | --- |
| atlas | 23 → 23 | 204,6 | 190,5 | −14,2 (−6,9%) | 18 eigen skills en 5 gedeelde vertaald en ingekort |
| socrates | 19 → 19 | 125,1 | 117,5 | −7,6 (−6,1%) | 14 eigen skills en 5 gedeelde (byte-gelijk aan atlas) |
| sentinel | 5 → 5 | 42,9 | 38,1 | −4,8 (−11,2%) | alleen de plugin in deze repo; de NAS-Sentinel niet (§2 F) |
| neo | 1 → 1 | 5,8 | 5,5 | −0,3 (−5,9%) | skill-router vertaald; blijft [v124] |
| devloop | 17 → 12 | 78,0 | 51,0 | −27,0 (−34,6%) | 4 skills weg (CHG-222), verdict-normalization weg [v123], 12 vertaald (≈ −1,6) |
| **Totaal** | **65 → 60** | **456,5** | **402,5** | **−53,9 (−11,8%)** | som van de verschillen: −53.919 B |

- **Eigen winst van CHG-223:** van de −53,9 kB was 19,9 kB al besloten (de vier skills van CHG-222). CHG-223 zelf: ≈ −34,0 kB (33.987 B), waarvan ≈ 28,5 kB vertalen en inkorten en 5,5 kB verdict-normalization [v123].
- **Beschrijvingen** (in elke sessie in de context). Twee meetwijzen, zelfde beeld:

  | Meetwijze | Nu | Na, gekozen variant (60 skills) | Na, gedeelde één keer (55) |
  | --- | --- | --- | --- |
  | hoofdsessie (meetwijze niet vastgelegd; vermoedelijk breder dan alleen de regel `description:`) | 20,1 kB | 17,2 kB (−14%) | 15,9 kB (−21%) |
  | controle op v0.2: alleen de regels `description:`, met de sleutel | 19,2 kB | 16,4 kB (−15%) | 15,1 kB (−21%) |
- **Met de gedeelde skills één keer** (dry run, niet gekozen): 55 skills, 377,5 kB (377.453 B; −79,0 kB, −17,3%) [v122].

### C. Skills die weggaan [v123]
| Skill | kB | Reden | Besluit |
| --- | --- | --- | --- |
| task-allocation, task-brief, review-triage | ≈ 17,5 | alleen Morpheus laadt ze; "not used" | al besloten (CHG-222 vraag 99); weg met `morpheus.md` (CHG-222 stap 6) |
| simplicity-review | ≈ 2,4 | inhoud staat in `ontwerp-controle` (eenvoudscheck) | al besloten (CHG-222 vraag 98); weg in CHG-222 stap 4 |
| verdict-normalization | ≈ 5,5 | beschrijving en register zeggen "niet gebruikt"; geen agent laadt hem; slice-build en review-poll doen het werk (feit 12) | besloten [v123]; wijkt af van CHG-222 §2 E ("bewaren") |

Geen andere skill gaat weg. Alle overige skills worden geladen door een agentbestand, het register of een werkmiddel (`overbodig.md`).

### D. Skills die blijven ondanks twijfel [v122, v124]
- **Gedeelde skills in beide plugins.** Eén kopie scheelt 25,1 kB, maar dan laden `atlas.md` (`kort`, `vragen-en-akkoordrondes`) en `atlas-licht.md` (`kort`) zonder pluginnaam skills die hun plugin niet meer heeft (feit 4). Dat zou het voorvoegsel `socrates:` in die beschermde bestanden vragen, en niet getest is of Claude Code een voorgeladen skill uit een andere plugin zo vindt. Besloten: beide laten; bij de doorvoer gaan beide kopieën in één commit, zodat ze byte-gelijk blijven.
- **skill-router** blijft tot de Loop 1-doorvoer (CHG-222 stap 5..7); dan wordt beslist of hij weg kan. Reden: niets laadt hem nu (feit 13), maar Neo kan hem bij een losse taak buiten de slice-loop nog gebruiken (niet nagegaan), en CHG-222 §2 E zegt dat geen skill van Neo verdwijnt. Hij wordt vertaald [v110]; CHG-222 stap 7 (r.74) blijft staan.

### E. Restpunten bij de doorvoer
| Punt | Waar opgelost | Waarom daar |
| --- | --- | --- |
| Koppen `vragen-en-akkoordrondes` (feit 15) | CHG-223 (§2 A) | één plek; `05-skills.md` blijft historisch |
| `regie` r.12: dode verwijzing (feit 16) | Loop 1-doorvoer (CHG-222 stap 5) | regie wordt daar herschreven; CHG-223 verandert alleen de taal |
| Morpheus en Neo-licht in skills (feit 17) | CHG-222 stap 5..7, in de Engelse tekst; `vragen-en-akkoordrondes` in beide plugins tegelijk | al besloten (B-216) |
| "Trace-modus"/"Atlas-modus", ACT-32.5, "aanvaardbaar" in `trace.md` en `atlas.md` (feit 16) | `atlas.md` met FND-298 (Loop 1-doorvoer); `trace.md` met een go per bestand | beschermde agentbestanden; niet door de vertaling veroorzaakt |
| `backlog-manager.md` r.20 (feit 16) | CHG-220 stap 8 | beschermd; staat al gepland |
| verdict-normalization r.47 ("to `review-triage`" → open punt, GOV-45) in CHG-222 stap 6 | vervalt | de skill wordt verwijderd [v123] |
| Regelnummers in model en voorstellen (feit 18) | niet bijgewerkt | de doorvoerder zoekt op inhoud (ASM-304) |
| Aantal skills in `marketplace.json` r.36 en devloop-README r.11 (feit 20) | de commit die als laatste een devloop-skill verwijdert (CHG-222 stap 6 of CHG-223 stap 4) | eindaantal 12 [v123]; de aanroeper zet het in die commit |

### F. Wat niet verandert
- Agentbestanden (alle; hun gedrag loopt wel via de nieuwe skilltekst, feit 22), werkmiddelen en scripts (`slice-build.js` noemt alleen skillnamen), `references/` en `scripts/` in de skillmappen (feit 9).
- De NAS-Sentinel in `/home/carlo/Development/docker/sentinel/`: zijn vier skills in `config/skills/`, `config/AGENTS.md` en de modellen en effort per type. De repo-skills zijn niet de NAS-kopieën; nooit een repo-versie daarheen kopiëren (feit 14).
- Pakketdocumenten en historie (`00`..`09`, ook `05-skills.md`), ADR's, eerdere voorstellen, `controle/`, staging-mappen [v126].
- Proces, rollen, RACI en akkoorden: de skills doen na de doorvoer hetzelfde.

### G. Later, niet in dit voorstel
Structuurwijzigingen met meer winst; elk vraagt een eigen voorstel en een eigen toets:
- Dubbele blokken uit de drie UML-skills (taal, goedkeuringsmoment, grill-sessies, "Geen eigen stop") naar één plek: ≈ 3-4 kB per skill, ≈ 10 kB samen (`atlas-D-rapport.md` r.38).
- Het blok "De pagina voor de gebruiker" (in 3 atlas-skills) samenvoegen in `ontwerppagina`: niet geschat.
- `stack-dotnet` en `stack-nextjs` samenvoegen: niet geschat.
- `regie` en `backlog-regie` splitsen in een kern en `references/` die alleen bij behoefte laden: niet geschat; de winst zit in minder laden, niet in minder bytes.

### H. Afstemming met CHG-221 en CHG-222
- De dry run bevat de niet-gecommitte wijzigingen van CHG-219..222 (feit 10). Die gaan eerst de repo in, met hun eigen go, in het Nederlands; daarna de vertaling per plugin [v125]. Zo scheidt git inhoud en taal (§4 stap 2).
- Wijzigt een skill in de werkmap na de dry run, dan wordt die skill opnieuw vertaald en getoetst vóór de doorvoer.
- CHG-222 stap 4..8 gaan daarna op de Engelse tekst; de regelnummers uit CHG-222 §3.5 gelden dan niet meer (ASM-304).
- Door [v123] vervalt in CHG-222 stap 6 "verdict-normalization r.47".
- **Versies** [v127]: elke commit die de skills van een plugin verandert, verhoogt die plugin één keer naar de volgende vrije minorversie. CHG-223 en CHG-222 tellen elk apart; er wordt niets samengevoegd. Stap 2 van §4 (de openstaande Nederlandse wijzigingen committen) verhoogt geen pluginversie; anders schuiven de doelversies op. Bij de volgorde van §4 (CHG-223 vóór CHG-222 stap 5..7): CHG-223 zet atlas en socrates op 0.3.0, sentinel op 0.5.0, neo op 0.2.0 en devloop op 0.5.0; CHG-222 neemt daarna de volgende (atlas en socrates 0.4.0, neo 0.3.0, devloop 0.6.0). Dat past in CHG-222 stap 9: die noemt alleen voor devloop een nummer, "0.5.0 als die nog vrij is". Het voorstel CHG-222 blijft ongewijzigd; de doorvoerlijst (deel CHG-222 stap 9) krijgt een toelichting (§3.3). Komt een stap van CHG-222 toch eerst, dan schuift CHG-223 één op. Versies staan in de `plugin.json` van de vijf plugins met skills; trace (0.1.0, geen skills) en `marketplace.json` veranderen niet.

## 3. Geraakte rijen

### 3.1 Register 0.19
| ID of veld | Nu | Nieuw |
| --- | --- | --- |
| meta `versie` | 0.19 | 0.20 |
| meta `wijziging_chg223` | — | nieuw: SKILL.md van atlas, socrates, sentinel, neo en devloop Engels en ingekort volgens de vertaalregel; functioneel gelijk getoetst; akkoord per plugin (B-217); per plugin doorgevoerd na de go op die stap |
| B-217 | — | besluit op vraag 106-110 en 121-127 |
| skill verdict-normalization (r.348) | vervallen in de loop (CHG-219) | "verwijderd (CHG-223, B-217 vraag 123)"; vorige_status: de huidige status |
| skill skill-router (r.314) | koppelen; "niet genoemd in neo.md" | opmerking erbij: "niet geladen door neo.md of slice-build; beslissing bij de Loop 1-doorvoer (CHG-223, B-217 vraag 124)" |
| ASM-303..308, OPEN-259, OPEN-261, FND-324..330, PRP-269, PRP-274..278 | — | nieuw (§6) |

Andere skillrijen veranderen niet: status, gebruikers en capability blijven gelijk.

### 3.2 Overzichten 0.19
| Bestand | Plek | Nieuw |
| --- | --- | --- |
| capabilities-en-skills.md | r.39 "verdict-normalization vervalt in de loop" | "verdict-normalization verwijderd (CHG-223)" [v123] |
| agent-skillmatrix.md | rij AGT-30, skill-router | ongewijzigd (blijft "koppelen") |
| alle vijf | kop | versie 0.20 |

Eindontwerp: noemt verdict-normalization en skill-router niet; alleen de versie (weergave, geen nieuw akkoord).

### 3.3 Andere modelbestanden
| Bestand | Nieuw |
| --- | --- |
| doorvoerlijst.md | nieuw deel CHG-223 (§4); deel CHG-222 stap 6 zonder "verdict-normalization r.47" [v123]; deel CHG-222 stap 9 krijgt een toelichting met de versieregel van §2 H (het voorstel CHG-222 zelf blijft ongewijzigd) |
| bevindingen.md | FND-324..330 |
| voorstellen.md | PRP-269, PRP-274..278 |
| open-vragen.md | vragen 106-110 en 121-127, beantwoord (B-217) |
| wijzigingen.md | regel CHG-223 (voorstel goedgekeurd; later: doorvoer) |
| ORGANISATIE.md | kop naar 0.20 |

### 3.4 Skills en plugins
| Plek | Wat | Akkoord |
| --- | --- | --- |
| `agents/atlas/skills/*/SKILL.md` (23) | uit de dry run (`atlas/` en `gedeeld/`) | [v107] |
| `agents/socrates/skills/*/SKILL.md` (19) | uit de dry run (`socrates/` en `gedeeld/`) | [v108] |
| `agents/sentinel/skills/*/SKILL.md` (5) | uit de dry run (`sentinel/`) | [v109] |
| `agents/neo/skills/skill-router/SKILL.md` | uit de dry run (`neo/`) | [v110] |
| `agents/devloop/skills/*/SKILL.md` (12) | uit de dry run (`devloop/`) | [v121] |
| `agents/devloop/skills/verdict-normalization/` | verwijderen | [v123] |
| `plugin.json` van atlas, socrates, sentinel, neo en devloop | versie volgens §2 H (trace niet) | [v127] |
| `.claude-plugin/marketplace.json` r.36 | "17 skills" → 12; door de aanroeper, in de laatste verwijdercommit (§2 E) | [v123] |
| `agents/devloop/README.md` r.11 | idem | [v123] |

## 4. Doorvoer, in volgorde
Elke stap begint pas na een go van Carlo op die stap. Beschermde agentbestanden alleen na een go per bestand (CHG-223 wijzigt er geen). Niets wordt gecommit of gepusht zonder go.

| Stap | Wat | Wie | Goedkeuring |
| --- | --- | --- | --- |
| 0 | Dry run veiligstellen buiten de scratchpad | hoofdsessie | **gedaan (2026-12-22):** `/home/carlo/.claude/backup/skills-dry-2026-12-22/` |
| 1 | Eerst de doorvoer van het model naar 0.19 committen (CHG-221/222, go al gegeven), met al zijn bestanden: `02-agents.md`, ADR-007 en ADR-008, PRC-27..38 en PRC-39, `eindontwerp.html`, ORGANISATIE.md, bevindingen, doorvoerlijst, open-vragen, voorstellen, wijzigingen, de overzichten en het register. Pas daarna begint Socrates aan 0.20, zodat geen bestand 0.19 en 0.20 in één commit krijgt. Daarna register 0.20, overzichten, doorvoerlijst, bevindingen, voorstellen, open-vragen, wijzigingen.md (§3.1-3.3); modelcontrole | aanroeper (commit 0.19); Socrates (0.20) | go van Carlo op de commit van 0.19 en op deze stap (akkoord op het voorstel: B-217); controle socrates-licht |
| 2 | De openstaande skillwijzigingen uit de werkmap committen, in het Nederlands: 17 gewijzigde bestanden (16 SKILL.md en `review-poll-outcomes.md`), de 12 verwijderde `references/` van dev-loop-orchestration en `slice-spec/` (feit 10). Daar zitten ook de meldingen "not used" in task-allocation, task-brief en review-triage bij; die blijven zo in git bewaard voordat CHG-222 stap 6 de skills verwijdert. Deze stap verhoogt geen pluginversie (§2 H) | aanroeper | de go's die in de doorvoerlijst nog wachten (deel CHG-219 stap 6, skillstappen deel CHG-220, deel CHG-221 stap 1, deel CHG-222 stap 3). Die vraagt de aanroeper apart aan Carlo, niet in dit voorstel [v125] |
| 3 | Per plugin. **Voorwaarde:** `git status` is schoon voor `agents/*/skills/`; anders overschrijft de vertaling niet-gecommitte Nederlandse tekst. SKILL.md uit de dry run zetten; de twee koppen van §2 A; controle: `yaml.safe_load` op alle frontmatter, cmp met de dry run (behalve de koppen), Grep op kop-, label- en veldnaamverwijzingen (o.a. paginatype, ontwerpniveau, akkoordnamen); versie volgens §2 H; één commit per plugin. **Atlas en socrates samen in één commit**, met beide versies omhoog, zodat de gedeelde skills gelijk blijven | aanroeper | akkoord op alle vijf plugins gegeven [v107..v110, v121]; go van Carlo per plugin-commit; Neo-skills: diff bevestigt dat geen skill weg is (ASM-303) |
| 4 | `verdict-normalization` verwijderen, in de commit van devloop; aantal skills in marketplace en README (12) als dit de laatste verwijdering is (§2 E) | aanroeper | [v123]; go van Carlo |
| 5 | Carlo werkt de plugins bij in zijn installatie (OPEN-261) | Carlo | — |
| 6 | Rooktest (OPEN-259), in een nieuwe sessie met alle plugins bijgewerkt. Zeven verzoeken, elk met de verwachte skill: "maak het bouwcontract voor slice 1" → atlas:architect-api-contracts; "toets de use cases van Socrates" → atlas:architect-use-case-review; "kies de architectuur voor dit project" → atlas:architect-architecture-choice; "werk deze wens uit: klanten willen een factuur downloaden" → socrates:requirements-analysis; "maak de paginalijst en de paginabrieven" → socrates:paginalijst-en-paginabrieven; "doe een securityreview van deze branch" → sentinel:sentinel-review; "start de bouw van slice SL-1" → devloop:dev-loop-orchestration. **Geslaagd:** alle zeven kiezen de verwachte skill. **Bij falen:** eerst een Nederlands kernwoord in de beschrijving van die skill (kleine wijziging, opnieuw getoetst en getest); faalt het dan nog, die plugin terugdraaien (git revert van zijn commit) en opnieuw installeren | hoofdsessie, met Carlo | go van Carlo op een terugdraaiing |
| 7 | CHG-222 stap 4..8 en de restpunten van §2 E volgen in hun eigen doorvoer, op de Engelse tekst | volgens CHG-222 | volgens CHG-222 |

Alle vijf plugins hebben een akkoord (B-217). Atlas en socrates gaan samen in één commit, omdat ze vijf skills delen.

**Stand (2026-12-22).** Stap 1-5 uitgevoerd (commits ae542ee, 52f334b, d8c6123, 2089e9c, 756b5d7, 9243ba5, 6e04196; plugins atlas en socrates 0.3.0, sentinel 0.5.0, neo 0.2.0, devloop 0.5.0). Stap 6 gedaan in een nieuwe sessie met die versies: 5 van 7 verzoeken kozen de verwachte skill (bouwcontract, use cases toetsen, architectuurkeuze [alleen op naam], paginalijst, start bouw SL-1); twee niet, niet door de vertaling (OPEN-259). Volgens het criterium niet geslaagd; **besluit van Carlo (2026-12-22):** de vertaling niet terugdraaien, geen Nederlandse kernwoorden toevoegen (die lossen het lijstbudget niet op en maken beschrijvingen langer), CHG-223 hiermee afronden. De oorzaken gaan als OPEN-262 en OPEN-263 naar later. Stap 7 volgt met CHG-222.

## 5. Risico's
| Risico | Gevolg | Maatregel |
| --- | --- | --- |
| Skillkeuze bij Nederlandse verzoeken is niet getest in een echte sessie | een vrij Nederlands verzoek vindt de skill minder goed | Nederlandse kernwoorden in de beschrijving (§2 A); agents laden de meeste skills bij naam; rooktest stap 6 (OPEN-259) |
| Agents laden de skills voor of op aanroep (feit 22) | gedrag van Atlas, Socrates, Sentinel, de lichte varianten, Neo, Trace en de backlog-manager loopt via de nieuwe tekst, zonder dat hun bestand verandert | gelijkheidstoets (§9); akkoord per plugin (B-217); terugdraaien per plugin |
| NAS-Sentinel heeft eigen kopieën met model en effort | een repo-versie daarheen kopiëren breekt de frontmatter en stopt de dienst | NAS niet aanraken (§2 F); modellen niet aanpassen |
| Regelnummers in model en voorstellen kloppen niet meer | de doorvoer van CHG-222 vindt de regel niet op het genoemde nummer | zoeken op inhoud (ASM-304) |
| Werkmap verandert na de dry run, of is vuil bij de doorvoer | vertaling mist een wijziging, of overschrijft niet-gecommitte tekst | stap 2 eerst; voorwaarde schone `git status` in stap 3; skill opnieuw vertalen en toetsen bij een verschil (§2 H) |
| Dry run staat op één plek buiten de repo | bij verlies is het werk weg | kopie in `/home/carlo/.claude/backup/` (stap 0); de scratchpad-kopie bestaat ook nog tot een herstart |
| Herstel na de verificatieronde is niet opnieuw volledig getoetst | een kleine fout kan zijn blijven staan | steekproef (feit 7); de controle van v0.1 vond "page type" (hersteld); Grep op veldnamen in stap 3; git bewaart de Nederlandse versie |
| Besparing is kleiner dan geschat (11,8% tegen ~45%) | minder contextwinst dan verwacht | grotere winst zit in de structuur (§2 G), apart voorstel |

## 6. Aannames, open vragen, bevindingen, voorstellen
| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-303 | aanname | Vertalen met een gelijkheidstoets is geen "verwijderen of vervangen" onder behoud_skills en onder CHG-222 §2 E: Neo en Neo-diep houden alle skills (ook skill-router), alleen de taal verandert | bevestigd (B-217) [v121, v124] |
| ASM-304 | aanname | Regelnummers in model, voorstellen en doorvoerlijst worden niet herschreven; wie later doorvoert, zoekt op inhoud | bevestigd (B-217) [v126] |
| ASM-305 | aanname | De NAS-Sentinel gebruikt de repo-skills niet; zijn kopieën, `config/AGENTS.md` en modellen blijven ongewijzigd | bevestigd (B-217) [v109] |
| ASM-306 | aanname | Alleen SKILL.md wordt vertaald; `references/` en `scripts/` blijven | bevestigd (B-217) [v106] |
| ASM-307 | aanname | Pakketdocumenten veranderen niet; daarom blijven de koppen waarnaar ze verwijzen Nederlands | bevestigd (B-217) [v126] |
| ASM-308 | meting | Grootte na herstel, ook na het herstel van "paginatype", gemeten door de hoofdsessie en nagemeten bij de controle van v0.2: atlas 190,5 (190.455 B); socrates 117,5; sentinel 38,1; neo 5,5; devloop 51,0 kB; samen −53.919 B. Dry run met de gedeelde skills één keer: 377.453 B. Na de doorvoer gemeten (hoofdsessie, 2026-12-22): 60 SKILL.md in `agents/*/skills` = 402.534 B (55 unieke skills) | bevestigd (B-217); bij de doorvoer opnieuw gemeten (stap 3) |
| OPEN-259 | open | Kiest Claude Code bij een Nederlands verzoek de juiste Engelse skill? Niet getest | **beantwoord en gesloten (rooktest 2026-12-22, besluit van Carlo):** 5 van 7 juist. "Werk deze wens uit" koos socrates:regie in plaats van socrates:requirements-analysis: overlap die al in de oude beschrijvingen zat (regie: "een nieuwe wens wil uitwerken"; requirements-analysis: "een vage wens") → OPEN-262. "Securityreview van deze branch" koos de ingebouwde security-review in plaats van sentinel:sentinel-review; ook architect-architecture-choice stond zonder beschrijving in de lijst (gekozen op naam). Oorzaak: de beschrijving staat in het bestand (YAML geldig, gecontroleerd), maar de skilllijst van Claude Code kortte die door het budget (`skillListingBudgetFraction`, standaard 0,01) in tot alleen de naam; dat was met de oude skills ook zo → OPEN-263. Geen van beide door de vertaling; de beschrijvingen zijn juist korter. Vertaling niet terugdraaien, geen kernwoorden toevoegen |
| OPEN-261 | open | Na de doorvoer: plugins bijwerken in de installatie van Carlo; tot dan kan de oude versie in de cache staan | beantwoord (2026-12-22): stap 5 gedaan; de rooktest liep met atlas en socrates 0.3.0, sentinel 0.5.0, neo 0.2.0, devloop 0.5.0 |
| OPEN-262 | open | Overlap in de beschrijvingen van socrates:regie en socrates:requirements-analysis: een verzoek om een wens uit te werken kiest regie. Voorstel: in de Loop 1-doorvoer (regie wordt daar toch aangepast) de zin over "een nieuwe wens uitwerken" in de beschrijving van regie vervangen door "als de gebruiker Loop 1 van begin tot eind wil laten lopen" | open; wie: ROL-01; oplossen in de Loop 1-doorvoer (CHG-222 stap 5) |
| OPEN-263 | open | Skilllijstbudget: lange skilllijsten tonen sommige skills alleen met hun naam. Voorstel: `skillListingBudgetFraction` in `~/.claude/settings.json` van 0,01 naar bijv. 0,015 | open; instelling van Carlo (ROL-01), alleen met zijn go |
| FND-324 | kosten | 65 skills, 456,5 kB; beschrijvingen 19,2-20,1 kB (naar meetwijze, §2 B) in elke sessie; de vijf gedeelde skills staan twee keer in de sessielijst (feit 1, 4) | besloten (B-217): PRP-269, PRP-276 |
| FND-325 | consistentie | In de bron zijn 18 beschrijvingen (17 skills) ongeldige YAML (feit 5) | besloten (B-217): PRP-269 |
| FND-326 | dode verwijzing | `regie` r.12 verwijst naar een verwijderd bestand en ACT-25.1 (feit 16) | besloten (B-217): opgelost in de Loop 1-doorvoer (§2 E) [v108] |
| FND-327 | consistentie | `trace.md`, `atlas.md` en `backlog-manager.md` lopen achter op `conformity-check` en `jira-taakstroom` (feit 16) | besloten (B-217): opgelost volgens §2 E |
| FND-328 | tegenspraak | verdict-normalization: beschrijving en register "niet gebruikt", CHG-222 §2 E "bewaren" (feit 12) | besloten (B-217): PRP-274 |
| FND-329 | kosten | skill-router wordt door niets geladen (feit 13) | besloten (B-217): PRP-275 |
| FND-330 | consistentie | Regelnummerverwijzingen naar skills verschuiven door de vertaling (feit 18) | besloten (B-217): ASM-304 |
| PRP-269 | voorstel | 55 unieke skills (60 bestanden) Engels en ingekort volgens de vertaalregel, per plugin met akkoord (§2 A, B) | aangenomen (B-217) [v106..v110, v121] |
| PRP-274 | voorstel | verdict-normalization verwijderen (§2 C) | aangenomen (B-217) [v123] |
| PRP-275 | voorstel | skill-router bewaren tot de Loop 1-doorvoer (§2 D) | aangenomen (B-217) [v124] |
| PRP-276 | voorstel | Gedeelde skills in beide plugins, byte-gelijk, één commit (§2 D) | aangenomen (B-217) [v122] |
| PRP-277 | voorstel | Volgorde: eerst de openstaande wijzigingen committen, dan per plugin; oudere stukken niet herschrijven (§4, §2 F) | aangenomen (B-217) [v125, v126] |
| PRP-278 | voorstel | Plugin-versies: één verhoging per commit, doelversies volgens §2 H | aangenomen (B-217) [v127] |

## 7. Vragen aan Carlo
**Goedgekeurd (2026-12-22, Carlo, B-217): alle twaalf ja, volgens het advies.** De vragen staan hieronder zoals ze gesteld zijn. Nummers 106-110, daarna 121-127: 111-120 zijn in CHG-222 vervallen en worden niet hergebruikt. Samen het akkoord op dit voorstel; 107, 108, 109, 110 en 121 zijn elk het akkoord op één plugin.

106. Het gaat om de regel voor het vertalen: de werkinstructies worden Engels, maar vaste Nederlandse zinnen, sjablonen, statussen, akkoordnamen en de koppen en veldnamen waarnaar iets anders verwijst blijven Nederlands; elke werkinstructie zegt dat wat jij leest Nederlands is (behalve die van Neo die skills kiest, want die schrijft alleen voor Neo zelf); en alleen de hoofdtekst wordt vertaald, hulpbestanden en scripts niet. Advies: ja. Bij nee blijft alles Nederlands, en blijft van dit voorstel alleen het verwijderen van de werkinstructie die reviewuitkomsten omzet (vraag 123) over.
107. Het gaat om de 23 werkinstructies van Atlas: die worden Engels en 7% kleiner, en elke werkinstructie is regel voor regel getoetst en doet hetzelfde; de bestanden van Atlas en atlas-licht blijven gelijk, maar zij werken dan met de Engelse tekst. Advies: ja. Bij nee blijven ze Nederlands; dan blijven ook de vijf werkinstructies die Atlas en Socrates delen Nederlands, bij beide.
108. Het gaat om de 19 werkinstructies van Socrates: die worden Engels en 6% kleiner, op dezelfde manier getoetst; de bestanden van Socrates en socrates-licht blijven gelijk, maar zij werken dan met de Engelse tekst; een al bestaande dode verwijzing in de regie wordt pas opgelost bij de herschrijving van Loop 1. Advies: ja. Bij nee blijven ze Nederlands, en de vijf gedeelde ook bij Atlas.
109. Het gaat om de 5 werkinstructies van Sentinel in deze repo: die worden Engels en 11% kleiner; zijn rapport blijft Nederlands, het bestand van Sentinel blijft gelijk maar werkt dan met de Engelse tekst, en de Sentinel op je NAS, met zijn eigen werkinstructies en modellen, wordt niet aangeraakt. Advies: ja. Bij nee blijven ze Nederlands.
110. Het gaat om de werkinstructie van Neo die skills kiest: die wordt Engels en 6% kleiner. Advies: ja. Bij nee blijft hij Nederlands.
121. Het gaat om de 12 werkinstructies van de dev-loop, waaronder drie die Neo, Neo-diep en Trace gebruiken en drie die de backlog-manager voorlaadt: die worden Engels; Neo en Neo-diep houden al hun werkinstructies, alleen de taal verandert. Advies: ja. Bij nee blijven ze zoals ze nu zijn (grotendeels al Engels).
122. Het gaat om de vijf werkinstructies die Atlas en Socrates allebei hebben: die blijven in beide plugins staan, steeds gelijk. Advies: ja; één kopie scheelt 25 kB. Bij nee staan ze alleen bij Socrates: dan moeten de beschermde bestanden van Atlas en atlas-licht ze met de naam van Socrates ervoor laden (niet getest of dat werkt), en moet Socrates altijd naast Atlas geïnstalleerd zijn.
123. Het gaat om de werkinstructie die reviewuitkomsten omzet: die wordt verwijderd, al zei het vorige voorstel "bewaren", want hij zegt zelf dat hij niet gebruikt wordt, niets laadt hem, en de slice-loop doet dit werk al. Advies: ja; scheelt 5,5 kB en een verkeerde keuze. Bij nee blijft hij, met de kleine aanpassing uit het vorige voorstel.
124. Het gaat om het bewaren tot de herschrijving van Loop 1 van de werkinstructie van Neo die skills kiest: niets laadt hem nu, en bij die herschrijving wordt beslist of hij weg kan. Advies: ja; niet nagegaan of Neo hem buiten de slice-loop gebruikt. Bij nee wordt hij nu verwijderd (−5,8 kB): de plugin van Neo heeft dan geen werkinstructies meer en gaat met die verwijdering naar 0.2.0, vraag 110 vervalt, en ook de geplande aanpassing van een voorbeeld in die werkinstructie (vorige voorstel); dan laat je ook de regel uit het vorige voorstel los dat geen werkinstructie van Neo verdwijnt.
125. Het gaat om de volgorde: de al goedgekeurde inhoudelijke wijzigingen die nog in de werkmap staan, gaan eerst in het Nederlands de repo in (de go's die daarvoor nog op jou wachten, vraag ik apart), en pas daarna de vertaling per plugin. Advies: ja; zo zie je in de geschiedenis inhoud en taal apart. Bij nee gaan inhoud en vertaling samen in één commit per plugin, en is een inhoudelijke wijziging later lastig terug te vinden.
126. Het gaat om oudere stukken: eerdere voorstellen, het model en de pakketdocumenten worden niet herschreven, ook niet hun verwijzingen naar regelnummers; daarom blijven de koppen waarnaar ze verwijzen Nederlands, en wie later iets doorvoert zoekt op inhoud. Advies: ja; zo is ook bij eerdere voorstellen gewerkt. Bij nee worden die stukken bijgewerkt: veel tekstwerk zonder gevolg voor de werking.
127. Het gaat om de versienummers van de vijf plugins: elke vastlegging die werkinstructies van een plugin verandert, verhoogt die plugin één keer (bij de geplande volgorde: Atlas en Socrates naar 0.3.0, Sentinel naar 0.5.0, Neo naar 0.2.0, dev-loop naar 0.5.0), ook als het vorige voorstel later nog een eigen verhoging doet; jij werkt de plugins daarna bij. Advies: ja. Bij nee blijven de nummers gelijk, en is niet zeker dat je installatie de nieuwe tekst oppakt.

## 8. Gereserveerde ID's
CHG-223; B-217 (besluit op vraag 106-110 en 121-127, 2026-12-22); ASM-303..308; OPEN-259, OPEN-261, OPEN-262, OPEN-263 (v1.1); FND-324..330; PRP-269, PRP-274..278; vragen 106-110, 121-127.
**Niet gebruikt** (vervallen in CHG-222 v0.1, nooit hergebruiken): B-220, ASM-300..302, OPEN-260, FND-320..323, PRP-270..273, vragen 111-120; ook vraag 105. v0.1 van dit voorstel gebruikte OPEN-260, PRP-270..273 en vragen 111-116 ten onrechte; die zijn ingetrokken.
Daarna vrij: B-218, ASM-309, OPEN-264, FND-331, PRP-279, vraag 128.

## 9. Gelijkheidsrapport (samenvatting per skill)
GELIJK = de toetser vond geen inhoudelijke afwijking. Hersteld = de toets, de verificatieronde of de controle van v0.1 vond iets, en dat is in de dry run aangepast; tussen haakjes wat. Alleen aanhalingstekens rond de beschrijving ("aanh.") tellen niet als herstel. Bronnen: `toets-atlas-AB.md`, `toets-atlas-C.md`, `toets-D-devloop.md`, `toets-socrates.md`, `toets-sentinel-neo.md`, en `toets-verificatie.md` voor het herstel (map van de dry run).

| Plugin | Skill | Uitslag |
| --- | --- | --- |
| atlas | architect-api-contracts | hersteld (voorbeeld van de leesbare versie; Nederlandse kernwoorden in de beschrijving) |
| atlas | architect-architecture-choice | GELIJK (kernwoord, aanh.) |
| atlas | architect-clarification | GELIJK |
| atlas | architect-cms-configuratie | hersteld (veldnaam paginatype, na de controle van v0.1; aanh.) |
| atlas | architect-componentontwerp | GELIJK (aanh.) |
| atlas | architect-conventions | hersteld ("daarna volgen" eenduidig; aanh.) |
| atlas | architect-database | hersteld (akkoordnamen Nederlands) |
| atlas | architect-implementation-plan | hersteld (akkoordnamen; zin over het frontendpakket bij P1; criterium aanpak Nederlands, gelijk aan slice-spec) |
| atlas | architect-modeling | hersteld (akkoordnamen) |
| atlas | architect-use-case-review | hersteld (akkoordnaam "akkoord op het analysepakket"; "werkwijze 6") |
| atlas | architect-vertical-slices | hersteld ("akkoord op het sliceplan" bij de afhankelijkheid) |
| atlas | ontwerp-controle | hersteld (veldnaam paginatype, na de controle van v0.1); eenvoudscheck en aanpak-controle volledig |
| atlas | ontwerppagina | hersteld (voorwaarde bij Graphviz; koppen Nederlands; aanh.) |
| atlas | regelbestanden-en-kwaliteitslat | hersteld ("voorwerk") |
| atlas | slice-spec | hersteld (wiens laatste run; restrisico) |
| atlas | uml-class-diagram | hersteld (koppen en soortnamen van ontwerppagina; akkoordnaam; label "Controle:") |
| atlas | uml-domain-modelling | hersteld (akkoordnaam) |
| atlas | uml-sequence-diagrams | hersteld (akkoordnaam; aanh.) |
| gedeeld | architectuurprofielen | hersteld (veldnaam paginatype, na de controle van v0.1; aanh.) |
| gedeeld | documenten-bijwerken | GELIJK |
| gedeeld | kort | hersteld ("termijn (deadline)") |
| gedeeld | overdracht | GELIJK |
| gedeeld | vragen-en-akkoordrondes | hersteld (kop "Werkwijze" Nederlands; twee koppen volgen bij de doorvoer, §2 A) |
| socrates | backlog-regie | GELIJK (aanh.) |
| socrates | regie | GELIJK (aanh.) |
| socrates | bpmn-conventies | hersteld (vier koppen Nederlands; "zonder goedkeuring van de gebruiker"; aanh.) |
| socrates | bpmn-eindontwerp | GELIJK |
| socrates | bpmn-modelcontrole | GELIJK |
| socrates | bpmn-organisatieanalyse | hersteld (verwijzingen kloppen via de koppen van bpmn-conventies) |
| socrates | bpmn-procesmodellering | hersteld (idem) |
| socrates | bpmn-rollen-en-skillmodel | hersteld (idem) |
| socrates | domain-analysis | hersteld (sectie- en kolomnamen Nederlands) |
| socrates | paginalijst-en-paginabrieven | hersteld, **was blokkerend** (inhoud van de advieslijst terug; veldnamen paginatype, ontwerpniveau en brief Nederlands) |
| socrates | requirements-analysis | hersteld (label "Visie en projecttype"; "wens") |
| socrates | requirements-clarification | GELIJK |
| socrates | requirements-validation | hersteld (verwijzing naar "Visie en projecttype"; "ontwerpniveau") |
| socrates | uml-use-cases | GELIJK (aanh.) |
| sentinel | sentinel-review | GELIJK (aanh., nodig door de vertaling) |
| sentinel | dependency-audit | GELIJK |
| sentinel | design-drift | GELIJK |
| sentinel | rls-isolation-reviewer | GELIJK |
| sentinel | secrets-detectie | GELIJK |
| neo | skill-router | hersteld ("deploy/uitrollen" terug als signaalwoord) |
| devloop | conformity-check | GELIJK |
| devloop | decision-log | GELIJK |
| devloop | dev-loop-orchestration | GELIJK |
| devloop | jira-taakstroom | GELIJK |
| devloop | pr-lifecycle | GELIJK |
| devloop | question-pack | hersteld (pad terug; "record it" zonder skillnaam blijft, die staat in dezelfde zin) |
| devloop | risk-triggers | hersteld, **was blokkerend** (zin over de securityreview gelijk aan de bron) |
| devloop | stack-dotnet | hersteld ("an id from the client") |
| devloop | stack-nextjs | GELIJK |
| devloop | status-report | GELIJK |
| devloop | testplan-economy | GELIJK |
| devloop | verification-before-completion | GELIJK |

Totaal 55: 25 GELIJK, 30 hersteld (waarvan 2 blokkerend en 3 na de controle van v0.1). Na het herstel verloor geen skill een stap, regel, drempel, verbod, ID, pad of vaste zin.

## 10. Niet gecontroleerd
- Het herstel na de verificatieronde is alleen steekproefsgewijs nagelopen (feit 7), niet opnieuw regel voor regel; van het herstel van "paginatype" alleen dat "page type" en "design level" nergens meer staan.
- De grootte van de beschrijvingen heb ik niet zelf gemeten (geen shell in deze run); de cijfers in §2 B komen van de hoofdsessie en van de controle op v0.2. De meetwijze van de hoofdsessie is niet vastgelegd.
- Of Neo `skill-router` buiten de slice-loop gebruikt.
- De plugin-cache en de geïnstalleerde versies bij Carlo.
- Of de NAS-Sentinel ergens een kopieerstap uit deze repo heeft; gelezen is alleen de README.
- `bpmn-modelcontrole` is niet als aparte controle gedraaid.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-22 | Opgesteld na het verzoek van Carlo en de dry run van de hoofdsessie | Socrates (AGT-02) |
| 0.2 | 2026-12-22 | Controle socrates-licht en atlas-licht verwerkt: ID's buiten de vervallen reeksen van CHG-222 (OPEN-261, PRP-274..278, vragen 121-127); nee-tak van de skill-router-vraag met de regel van CHG-222 §2 E; dry run veiliggesteld buiten de repo; gemeten bytes per plugin; eigen winst van CHG-223 en beschrijvingen per variant; taalregel; paginatype; YAML-tellingen; marketplace en README; versieregel met doelversies; rooktest met criterium; voorwaarden en commits in §4; vragen gesplitst en aangescherpt; behoud_skills-bron; Morpheus-lijst; gedeelde skills en voorladen; gelijkheidsrapport 25 gelijk, 30 hersteld; pad van de NAS-Sentinel | Socrates (AGT-02) |
| 0.3 | 2026-12-22 | Nacontrole socrates-licht en atlas-licht op v0.2 verwerkt (geen blokkerende punten): cijfers (dry run 377.453 B, atlas 190,5 kB, totaal −53,9 kB, neo −5,9%, vier skills van CHG-222 19,9 kB, eigen winst 33.987 B); beschrijvingen met twee meetwijzen; ASM-308 als meting; werkmap 17 gewijzigd, 12 verwijderd; commit 0.19 met al zijn bestanden vóór 0.20; stap 2 zonder versieverhoging; CHG-222 ongewijzigd, doorvoerlijst met toelichting; versies alleen voor de vijf plugins met skills; nee-tak van vraag 124 (neo 0.2.0, CHG-222 stap 7 r.74 vervalt) in §2 D, §3, §4 en de vraag; verdict-normalization r.47 in §2 E; vraag 110: 6% | Socrates (AGT-02) |
| 1.0 | 2026-12-22 | Antwoorden van Carlo verwerkt: vraag 106-110 en 121-127 alle ja volgens het advies (B-217). **Goedgekeurd (2026-12-22, Carlo).** Geen nacontrole nodig. Vervallen nee-takken uit §2, §3 en §4 gehaald; aannames bevestigd, voorstellen aangenomen, bevindingen besloten; §4 op een go van Carlo per stap. Register, PRC's, skills, agentbestanden en scripts nog niet gewijzigd | Socrates (AGT-02) |
| 1.1 | 2026-12-22 | Doorvoer stap 1-5 en rooktest (stap 6) vastgelegd: commits ae542ee, 52f334b, d8c6123, 2089e9c, 756b5d7, 9243ba5, 6e04196; rooktest 5 van 7; besluit van Carlo: niet terugdraaien, geen kernwoorden, CHG-223 afronden. OPEN-259 en OPEN-261 gesloten, OPEN-262 en OPEN-263 nieuw; §4 stand, §6, §8. Status blijft Goedgekeurd. Skills, agents, plugins, settings, register en PRC's niet gewijzigd | Socrates (AGT-02) |
| 1.1 (aanvulling) | 2026-12-22 | Na de controle van socrates-licht, zonder nieuwe versie: ASM-308 met de meting na de doorvoer (60 SKILL.md = 402.534 B, 55 unieke skills); PRP-269 "55 unieke skills (60 bestanden)". Geen inhoudelijke wijziging | Socrates (AGT-02) |
