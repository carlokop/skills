# Voorstel CHG-231 – Meer bouwwerk op Sonnet, met scherpe grenzen voor Opus

Status: **Concept, wacht op akkoord van Carlo (vraag 177)** · Versie: 0.3 · Datum: 2026-12-31 · Door: Socrates (AGT-02)

| | |
| --- | --- |
| Rust op | `register.yaml` 0.27 (CHG-230, B-226), `processen/PRC-39-slice-build.md` 1.6, `voorstel-chg-221.md` 1.0 (B-215), de proef van 2026-12-29 (`.devloop/besluiten.md` van asp-facturen), en de skills, agentbestanden en slice-build van commit ddc5629 |
| Aanleiding | Vraag van Carlo (2026-12-31): meer dan 90% van zijn verbruik van Neo gaat naar Neo-diep |
| Wijzigt | na akkoord: vier Atlas-skills, twee Neo-agents en `skill-router`, drie devloop-skills, slice-build, het model (register, PRC-39, eindontwerp, twee overzichten) en één rij in het conventiebestand van asp-facturen |
| Controle | v0.1 getoetst door socrates-licht en atlas-licht (2026-12-31), bevindingen verwerkt in v0.2; criterium en klassenlijst van v0.2 blind getoetst door atlas-licht: 12 van 12 pakketten gelijk; vier tekstverduidelijkingen en één pad verwerkt in v0.3 |

**Legenda.** **Neo** = bouwer op Sonnet (AGT-30). **Neo-diep** = bouwer op Opus (AGT-21). **Werkpakket** = één bouwstap uit de spec. **Aanpak** = het veld in de spec dat de bouwer kiest: `standaard` (Neo) of `oordeel` (Neo-diep). **RLS** = row-level security: de database laat elke organisatie alleen haar eigen rijen zien. **P0/P1** = ernstige bevinding uit een review.

## 1. In het kort

**Wat verandert er?** Neo bouwt voortaan ook:
- werk met RLS volgens het vaste sjabloon en met bestaande rechten;
- werk met gelijktijdige toegang of een extern systeem, als het niet om geld, nummers of inloggen gaat en het plan het gedrag voorschrijft;
- werk dat op andere werkpakketten voortbouwt.

Neo-diep houdt inloggen, bijzondere toegang, geld en nummers, en bijna alle migraties. Herstelwerk blijft altijd op Neo-diep. Bij twijfel is het Neo-diep.

**Waarom?** In 60 van de 78 pakketten op Opus was rechten of RLS een reden, en in 26 dat ze op andere pakketten voortbouwden. Dat is vooral invulwerk: het ontwerp ligt vast en vaste tests vangen een fout.

**Hoeveel scheelt het?** Naar schatting 10% minder bouwverbruik van Neo-diep, en circa 17% bij gewone productslices. Dat is minder dan de 14% en 24% uit het advies; §2 legt uit waarom. Extra herstelrondes zijn er niet van afgetrokken.

**Besluiten van Carlo (2026-12-31, voorgesteld als B-227):**
1. Een migratie die alleen nieuwe, lege tabellen volgens het vaste sjabloon maakt, mag op Sonnet. Elke andere migratie blijft op Opus.
2. Werk dat geld boekt, factuurnummers uitgeeft of de keten van de auditlog wijzigt, blijft op Opus.
3. De proef met RLS stopt. De nieuwe grens geldt meteen, met een evaluatie na 8 verplaatste werkpakketten en de terugdraairegels uit het advies.

Daarnaast: herstelwerk blijft altijd op Opus.

**Zelf ingevuld, valt onder vraag 177:**

Strenger of ruimer dan het advies:
1. Een klasse die voor het eerst zelf de organisatie mag zetten, is bijzondere toegang en dus Opus. In het advies stonden twee zulke pakketten op Sonnet.
2. Bij punt 4 horen ook andere wettelijk verplichte nummers (zoals een platformfactuur), alle contact met de betaalprovider, en elke wijziging aan de transactie die boekt of nummert, ook één extra opgeslagen waarde.
3. Schermen met mockdata, ook inlogschermen, en pakketten met alleen tests of testinstellingen zijn Sonnet.
4. Sonnet mag alleen als het plan bij gelijktijdigheid of een extern systeem het gedrag en een testscenario noemt. Ontbreekt dat, dan vult Atlas eerst het plan aan.
5. Blijft er twijfel, dan is het Opus.

Werkwijze:

6. Een vaste rij "Inloggen en toegang" in het conventiebestand noemt de klassen en bestanden die altijd Opus zijn (§4.1).
7. Een verplaatst werkpakket krijgt in de spec bij Reden `verplaatst: <woord>`. Zo is te tellen wanneer het er 8 zijn, en zie je het in de spec-PR.
8. "Herstelwerk" is ook een losse herstelopdracht van de hoofdsessie, dus niet alleen een herstelronde in slice-build. Neo stopt voortaan bij een hersteltaak.
9. Neo krijgt dezelfde testplicht voor rechten en RLS die Neo-diep al heeft.
10. Het criterium staat nog maar op één plek. Nu staat het in twee skills en lopen teksten uit elkaar.
11. Terugdraaien na de evaluatie betekent: terug naar het criterium van CHG-221, voor alle soorten, tenzij jij dan kiest voor één soort.

## 2. Het nieuwe criterium
Letterlijke tekst voor `architect-implementation-plan`. Hij vervangt r. 164 tot en met 173.

```markdown
**Criterium aanpak.** `oordeel` if at least one point holds, otherwise `standaard`. Still in doubt after completing the plan: `oordeel`.
| # | Punt | Te zien in het plan |
| --- | --- | --- |
| 1 | Login and access classes: creates or changes something in the row "Inloggen en toegang", or a new class or file for sign-up, login, session, token, password or the link with the identity service | Klassen of modules marks something from the row "Inloggen en toegang" in the conventiebestand as nieuw or gewijzigd |
| 2 | Access outside the template: creates or changes (a) a database role, a function that bypasses RLS (`SECURITY DEFINER`), a permission or the rights check; (b) how a request or background task gets its organisation, also a class that is newly allowed to set it; (c) an existing assertion or an exception list in a test that guards isolation or rights (a row or case that only confirms template access with an existing permission does not count; a new row on an exception list does); (d) access without a logged-in user: such a route, a webhook, or a secret link or key that grants it (sending an existing link or using an outbound API key does not count); (e) access that depends on more than the own organisation plus an existing permission, e.g. only the own user | §4, Klassen of modules, Klaar als, Vóór de start, the bouwcontract, or an item in §5 with the WP-ID |
| 3 | A database migration, except one that only creates new, empty tables from the template | an item in §5 with the WP-ID |
| 4 | Money and numbers: books or changes a balance or payment, issues an invoice number or another legally required number, changes the transaction that does this (also one extra stored value), calls the payment provider or handles its messages, or changes how the audit chain is written. Only reading these data, or adding a normal audit line, does not count | Klassen of modules, Klaar als, or an item in §6 with the WP-ID |
| 5 | Performance with real measurements | Klaar als names a measured limit |

**New, empty tables from the template.** The migration only creates new tables with their keys, constraints and indexes, and gives the app access to rows of the own organisation (RLS on the organisation column, with the fixed rules for migration and backup). Anything else is point 3: a starting row, a function, a trigger, a shared table, access for another role, or a change to an existing table, row, rule or grant. §5 names per new table the access this migration makes, not the access the table gets later.

**Reading the plan.** Klassen of modules marks each name as nieuw, gewijzigd or gebruikt; only nieuw and gewijzigd count. A name of which only the namespace, a using or the file location changes is gebruikt. An existing permission is one that is in the project's rights list before this slice. The row "Inloggen en toegang" is missing, or a new class belongs in it: add it to the conventiebestand first (`architect-conventions`).

**No reason by itself:** RLS or tenant isolation from the template, an existing permission on a route, concurrent access or an external system outside the points above, dependence on other werkpakketten, ordinary input validation. A frontend package with mock data, and a werkpakket that adds only tests, test doubles and test or CI configuration, are `standaard` unless point 2(c) holds.

**Condition for `standaard`.** Does the werkpakket have concurrent access or an external system, then §6 names the behaviour per case (which lock, unique index or order; what happens on time-out, error or retry) and §8 has a scenario `S<n>` for it. Missing: complete the plan first.

**Until 8 moved werkpakketten are evaluated:** a `standaard` werkpakket that CHG-221 made `oordeel` gets Reden `verplaatst: <woorden>`, naming every word that holds: `rechten` (RLS, tenant isolation or a permission), `gelijktijdig` (concurrent access to the same data), `extern` (handles time-out, error or retry at an external system, webhook, file or queue), `samenkomen` (Afhankelijk van names two or more werkpakketten, without the frontend packages of its own screens).

The criterion leaves no choice: do not report `oordeel` werkpakketten as an open question; the merge of the spec-PR is the approval of the aanpak.
```

### Uitkomst op bekende werkpakketten
Hiermee controleert atlas-licht of de tekst werkt zoals bedoeld.

| Werkpakket | Uitkomst | Waarom |
| --- | --- | --- |
| 1d WP-2 API voor relaties | `standaard` | twee nieuwe, lege tabellen volgens het sjabloon; het recht bestond al |
| 2b WP-5 Opwaarderen van begin tot eind | `standaard` | alleen tests en een nagebootste Mollie |
| 3a WP-5 Opnieuw versturen | `standaard` | gelijktijdigheid, het gedrag staat in het plan; telt auditregels, maar wijzigt de keten niet |
| 9a WP-5 Voorbeeld met de ingevulde gegevens | `standaard` | alleen voortbouwen op andere pakketten |
| 1e WP-3 Rekenen en btw-tarieven | `oordeel`, punt 2 en 3 | gedeelde tabel met startrijen, op een uitzonderingslijst in de test |
| 1e WP-4 Tabellen voor facturen | `oordeel`, punt 3 | nieuwe tabellen, maar met een trigger |
| 2a WP-3 Mails opmaken en versturen | `oordeel`, punt 2 | de verzendtaak mag voor het eerst de organisatie zetten |
| 2a WP-4 Versturen via de app | `oordeel`, punt 4 | geeft een nummer uit en boekt af |
| 3c WP-5 Mail over een signaal | `oordeel`, punt 2 en 3 | nieuw recht voor een andere databaserol |
| 4-1 WP-3 Btw-regime per datum | `oordeel`, punt 3 | meer rechten op een bestaande tabel |
| 8 WP-2 Meldingen in de API | `oordeel`, punt 2 | alleen de eigen gebruiker mag zijn meldingen zien |
| 9a WP-2 Factuurinstellingen en nummering | `oordeel`, punt 3 en 4 | wijzigt bestaande tabellen en de nummering |

### Aantallen, en het verschil met het advies
Toegepast op dezelfde 115 werkpakketten:

| | Nu | Advies | Dit voorstel |
| --- | --- | --- | --- |
| Opus / Sonnet | 78 / 37 | 64 / 51 | **68 / 47** |
| Naar Sonnet | – | 14 | **11** |
| Van Sonnet naar Opus | – | 0 | **1** |
| Bouwverbruik van Neo-diep | – | circa -14% | **circa -10%** |
| Idem, zonder F2, 1a en 6a1 | – | circa -24% | **circa -17%** |

- **Naar Sonnet:** 1b WP-3, 1c WP-2, 1d WP-2, 1e WP-5, 1g WP-6, 2a WP-5, 2b WP-5, 2c WP-3, 2c WP-4, 3a WP-5 en 3c WP-4.
- **Toch Opus, anders dan in het advies:** 2a WP-3 en 3c WP-6, omdat hun taak voor het eerst de organisatie mag zetten; F2d WP-10, omdat het `app/src/proxy.ts` wijzigt en dat bestand de inlogsessie ververst.
- **Van Sonnet naar Opus:** 1e WP-3. Zijn migratie zet startrijen in een gedeelde tabel, en besluit 1 gaat over lege tabellen.
- **Twijfelgevallen, geteld als Sonnet:** 2c WP-4 en 3a WP-5. Ze wijzigen een klasse die ook boekt of de auditlog schrijft, maar lezen of tellen alleen.
- **Berekening:** de 11 pakketten lazen circa 38 van de 327 miljoen cachetokens van Neo-diep; 1e WP-3 voegt er circa 6 toe. De getallen zijn naar beneden afgerond. Het werk verdwijnt niet: het verbruik van Sonnet stijgt. De meeste van deze pakketten zijn al gebouwd; de aantallen laten zien wat je bij nieuwe slices kunt verwachten.

## 3. Wijzigingen per bestand
Regelnummers volgens commit ddc5629. Bij lange regels staat alleen het deel dat verandert.

### 3.1 Atlas (plugin atlas 0.4.4 → 0.4.5)

**`agents/atlas/skills/architect-implementation-plan/SKILL.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 31 | "`docs/adr/`, plus earlier plans in `implementation-plans/`." | "`docs/adr/`, the conventiebestand (e.g. `conventies.md`), plus earlier plans in `implementation-plans/`." |
| 144 | "migrations in order (table/column, type, null, default, index, FK + delete behaviour)," | "migrations in order (table/column, type, null, default, index, FK + delete behaviour; for a new table the access rules and grants this migration makes)," |
| 152 | "for `oordeel` with **Reden**: the point from the criterion below and the plan field where it shows." | "for `oordeel` with **Reden**: every point from the criterion below that holds and the plan field where it shows; for a moved `standaard` werkpakket `verplaatst: <woorden>`." |
| 153 | "as name with reference to the class diagram, componentontwerp or contract. Files are decided by the builder" | "as name with reference to the class diagram, componentontwerp or contract, each marked nieuw, gewijzigd or gebruikt; also an existing file or function from the row \"Inloggen en toegang\" in the conventiebestand. Other files are decided by the builder" |
| 164-173 | het huidige criterium met zes punten, tot en met "… is the approval of the aanpak." | de tekst van §2 |
| 218 | "each werkpakket has an aanpak (`oordeel` with reason, exactly where a point of the criterion holds in the plan fields);" | "each werkpakket has an aanpak (`oordeel` with reason, exactly where a point of the criterion holds in the plan fields; `standaard` with concurrent access or an external system has its behaviour in §6 and a scenario in §8);" |

**`agents/atlas/skills/slice-spec/SKILL.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 43 | "Reden is leeg bij `standaard`; bij `oordeel` het punt uit het criterium hieronder en het veld van het plan waar het te zien is." | "Reden is leeg bij `standaard`, of `verplaatst: <woorden>` zoals in het plan; bij `oordeel` elk punt uit het criterium in `architect-implementation-plan` dat geldt, met het veld van het plan waar het te zien is." |
| 90-99 | de kop "## Aanpak per werkpakket", de zes punten en de alinea "Ordinary input validation …" | zie hieronder |
| 107 | "reden for `oordeel`," | "reden for `oordeel` and for a moved `standaard`," |

```markdown
## Aanpak per werkpakket
Take aanpak and reden literally from the implementatieplan. The criterion is only in `architect-implementation-plan` ("Criterium aanpak" in §7 of the plan). Merging the spec-PR is also the akkoord on the aanpak per werkpakket; `oordeel` werkpakketten are not an open question.
```

Het voorbeeld op r. 117 blijft: "Kortingstegoed verbruiken" valt ook onder het nieuwe punt 4.

**`agents/atlas/skills/ontwerp-controle/SKILL.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 48 | "every werkpakket has an aanpak, `oordeel` has a reason and appears exactly where a point of the criterion applies according to the plan's fields (Klassen of modules, Klaar als, Afhankelijk van, items in §5 and §6);" | "every werkpakket has an aanpak, `oordeel` has a reason and appears exactly where a point of the criterion in `architect-implementation-plan` applies according to the plan's fields (§4, Klassen of modules, Klaar als, Afhankelijk van, Vóór de start, items in §5 and §6), the bouwcontract and the row \"Inloggen en toegang\" in the conventiebestand; Klassen of modules marks nieuw, gewijzigd or gebruikt; §5 names per new table the access the migration makes; a `standaard` werkpakket with concurrent access or an external system has its behaviour in §6 and a scenario `S<n>` in §8; a moved `standaard` werkpakket has Reden `verplaatst: <woorden>`;" |
| 49 | "each with aanpak (`standaard` or `oordeel`), for `oordeel` a reden," | "each with aanpak (`standaard` or `oordeel`), for `oordeel` a reden, for `standaard` an empty Reden or `verplaatst: <woorden>`," |
| 52 | "the definition of done is only a reference to `CONSTRAINTS.md`." | "the definition of done is only a reference to `CONSTRAINTS.md`; the row \"Inloggen en toegang\" names the classes and files, or \"geen\"." |

**`agents/atlas/skills/architect-conventions/SKILL.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 14 | "if a wish or slice brings a new NFR or agreement." | "if a wish or slice brings a new NFR or agreement, or a new class for the row \"Inloggen en toegang\". An existing project without that row: add it at the next implementatieplan." |
| 26 | "3. Add what developers need; for P1 also theme, plugins, updates and deploy (`architectuurprofielen`)." | dezelfde tekst, met erachter: "Always one row \"Inloggen en toegang\": the classes and files for sign-up, login, session, token, password, rights check, setting the organisation and the link with the identity service, or \"geen\". The criterium aanpak in `architect-implementation-plan` reads it." |

### 3.2 Neo (plugin neo 0.3.1 → 0.3.2)
`neo.md` en `neo-diep.md` zijn beschermd: wijzigen mag alleen na een uitdrukkelijke go van Carlo (vraag 177). De skillsecties verliezen geen skill.

**`agents/neo/agents/neo.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 3 | "Voor lastige gevallen (auth, migraties, hardnekkige bugs) is er neo-diep." | "Voor lastige gevallen (inloggen, toegang buiten het vaste sjabloon, geld en nummers, migraties die meer doen dan nieuwe, lege sjabloontabellen maken, hardnekkige bugs) en hersteltaken in de dev-loop is er neo-diep." |
| 25 | "5. **Controleer.** Draai tests, build en lint van het project. Meld eerlijk wat faalt of niet gedraaid kon worden." | dezelfde tekst, met erachter: "Bij rechten, RLS of tenant-isolatie: een test voor de verkeerde tenant, de verkeerde rol en IDOR, en bij RLS een test tegen echte Postgres als het project dat voorschrijft." |
| 31 | "- de taak **authenticatie of autorisatie** raakt (RLS of tenant-isolatie alleen is geen reden; proef, evaluatie na slice 3c van asp-facturen);" | drie regels, zie hieronder |
| 32 | "- de taak een **databasemigratie met bestaande data** bevat, of prestaties met echte metingen vraagt." | "- de taak een **databasemigratie** bevat die meer doet dan nieuwe, lege tabellen volgens het vaste sjabloon maken, of prestaties met echte metingen vraagt." |
| 39 | "(bij auth: escaleer naar neo-diep)" | "(escaleer volgens \"Escalatie\" hierboven)" |
| 59 | "- **Hersteltaak** (\"Herstel n\", \"Herstel feature n\"): los alleen de bevindingen uit de opdracht op. Is een bevinding een ontwerpkwestie: stop en meld het." | "- **Hersteltaak** (\"Herstel n\", \"Herstel feature n\", of een losse opdracht om bevindingen op te lossen): dat is werk voor neo-diep. Stop en meld het." |

Nieuwe tekst voor r. 31:

```markdown
- de taak **inloggen** maakt of wijzigt: aanmelden, sessie, token, wachtwoord of de koppeling met de inlogdienst;
- de taak **toegang buiten het vaste sjabloon** geeft: een databaserol, een functie die RLS omzeilt, een nieuw of gewijzigd recht, een klasse die voor het eerst de organisatie zet, een route zonder ingelogde gebruiker, een geheime link, toegang die van meer afhangt dan organisatie plus bestaand recht, of een wijziging aan een bestaande controle of uitzonderingslijst in een test voor isolatie of rechten. RLS volgens het sjabloon en een bestaand recht op een route zijn geen reden;
- de taak **geld of nummers** wijzigt: saldo, betaling, betaalprovider, factuurnummer of ander wettelijk verplicht nummer, of de keten van de auditlog;
```

**`agents/neo/agents/neo-diep.md`**, r. 3
- Oud: "Development-agent op Opus high voor de lastige gevallen waar Neo op stopt - authenticatie, autorisatie, RLS en tenant-isolatie, databasemigraties met bestaande data, prestatie-optimalisatie met metingen, en hardnekkige bugs (race conditions, flaky tests, fouten die na twee pogingen blijven). Duur; gebruik niet voor standaardtaken."
- Nieuw: "Development-agent op Opus high voor de lastige gevallen waar Neo op stopt - inloggen, toegang buiten het vaste sjabloon, geld en nummers, databasemigraties die meer doen dan nieuwe, lege sjabloontabellen maken, prestatie-optimalisatie met metingen, hardnekkige bugs (race conditions, flaky tests, fouten die na twee pogingen blijven) en alle herstelwerk in de dev-loop. Duur; gebruik niet voor standaardtaken, ook niet voor RLS volgens het sjabloon."

**`agents/neo/skills/skill-router/SKILL.md`**

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 64 | "task touches auth, RLS, tenant isolation, a migration with existing data or a stubborn error: report that a heavier model (neo-diep, Opus high) or a reviewer is needed." | "a point under \"Escalatie\" in neo.md holds (login, access outside the template, money or numbers, a migration that does more than create new, empty tables from the template, a stubborn error): report that a heavier model (neo-diep, Opus high) or a reviewer is needed. RLS from the template and an existing permission are no reason." |
| 73 | "`security-and-hardening`. Tenant isolation: report escalation." | "`security-and-hardening`. Tenant isolation from the template: no escalation." |

Het voorbeeld op r. 76 (een kolom hernoemen in productie: naar neo-diep) blijft.

### 3.3 Devloop (plugin devloop 0.6.6 → 0.6.7)

**`agents/devloop/skills/risk-triggers/SKILL.md`**, r. 28
- Oud: "Tenant isolation, RLS, detailed authorisation, a migration with existing data and performance work with real measurements are no separate trigger. Apart from tenant isolation and RLS (trial: built by Neo, evaluate after asp-facturen slice 3c), they make a work package `oordeel` (built by Neo-diep), with the other points of the criterion in `architect-implementation-plan`."
- Nieuw: "Tenant isolation, RLS, detailed authorisation and performance work with real measurements are no separate trigger. Which work package is `oordeel` (built by Neo-diep) follows only from the criterion in `architect-implementation-plan`; a trigger here does not decide the builder."
- De rest van r. 28 en trigger 2 (r. 15, "Database migrations", voor de securityreview) blijven gelijk.

**`agents/devloop/skills/dev-loop-orchestration/SKILL.md`**, r. 76
- Oud: "Neo-diep does those first, then the full controle and new reviews."
- Nieuw: "Neo-diep does those first, then the full controle and new reviews. A repair you order outside a run also goes to Neo-diep, never to Neo."

**`agents/devloop/skills/status-report/SKILL.md`**, na r. 33 een nieuwe regel:

```markdown
- **Moved werkpakketten (until 8 are counted):** after every run of a slice add or update one line in `.devloop/metingen.md` per built werkpakket whose Reden starts with `verplaatst`: `- <datum> | verplaatst | <slice> WP-<n> | <woorden> | <bouwers> | P0/P1: <kern of geen> | <teller>/8`. Builders and commits: `meting.werkpakketten`. P0/P1: `meting.fixrondes`, and for a run that stopped also `open` and the findings in `rev`. A P0/P1 belongs to the werkpakket when its file is in `git show --name-only` of those commits (a shared file counts for each; in doubt Atlas decides).
  - One P0/P1 about data of another organisation or a missing right: that kind of work goes back to Neo-diep. Tell the human at once.
  - 8 counted, or earlier as soon as 2 of them needed a restart on Neo-diep or a P0/P1 repair: put the evaluation to the human.
  - A kind that went back: record it (`decision-log`) and in `stand-van-de-keten.md`, and put it literally in every order to Atlas until the criterium itself is changed. Atlas does not read `.devloop/`.
```

**`agents/devloop/README.md`**, r. 3: "versie 0.6.4" wordt "versie 0.6.7". Dit getal liep al achter.

### 3.4 slice-build
**`~/.claude/workflows/slice-build.js` is de versie die echt draait.** De bron staat in `docs/dev-loop/werkmiddelen-staging/slice-build/slice-build.js`, met de test `test-slice-build.mjs` ernaast. Beide zijn nu gelijk (met `cmp` vergeleken door de hoofdsessie, 2026-12-31). Wijzig eerst de bron, draai de test en kopieer daarna.

| Regel | Oud | Nieuw |
| --- | --- | --- |
| 195 | "// Proef sinds 29-12-2026: RLS en tenant-isolatie bouwt Neo (Sonnet). Na slice 3c evalueren; bij veel fouten hierin terug naar Neo-diep (ook neo.md, atlas-criterium punt 1, risk-triggers)." | "// Wie bouwt volgt uit de kolom Aanpak; het criterium staat in architect-implementation-plan (CHG-231). Evaluatie na 8 verplaatste werkpakketten (status-report)." |
| 203 | "Heb je Neo-diep nodig (neo.md: auth, migratie met bestaande data, prestaties met metingen, hardnekkige fout; RLS of tenant-isolatie alleen is geen reden)? Zet dan" | "Heb je Neo-diep nodig volgens \"Escalatie\" in neo.md (RLS volgens het vaste sjabloon en een bestaand recht op een route zijn geen reden)? Zet dan" |

De functie `fix` (r. 332-334) blijft gelijk: elke herstelronde draait op Neo-diep.

**`test-slice-build.mjs`:** één controle erbij: de opdracht aan `neo-WP1` bij `standaard` bevat "Escalatie", en die aan `neo-diep-WP1` bij `oordeel` niet. De README van slice-build verandert niet.

### 3.5 Het model (`docs/dev-loop/organisatie/`)

| Bestand | Wijziging |
| --- | --- |
| `register.yaml` 0.27 → 0.28 | `meta`: versie, `wijziging_chg231` en status. Nieuw besluit B-227. Nieuw: ASM-327 en OPEN-272 (§6), ook in `korte_namen`. ASM-292: status "vervangen door ASM-327 (CHG-231)". OPEN-257 (r. 972): "Toetst ASM-292" wordt "Toetst ASM-327". Veld `chg231` bij AGT-21, AGT-30, de skills uit §3.1 tot en met §3.3 en slice-build |
| `register.yaml` r. 256, AGT-30, definitie | Oud: "stopt na twee fixpogingen en bij auth/RLS/migratie, r.28-31". Nieuw: "stopt na twee fixpogingen, bij een hersteltaak, en bij inloggen, toegang buiten het vaste sjabloon, geld en nummers of een migratie die meer doet dan nieuwe, lege sjabloontabellen maken (\"Escalatie\")" |
| `register.yaml` r. 815, GOV-46 (model boven grens goedkeuren), criteria | zie hieronder |
| `processen/PRC-39-slice-build.md` 1.6 → 1.7 | r. 83, oud: "Elke fixronde draait op Neo-diep (B-215 vraag 93)." Nieuw: "Elke fixronde en elke losse herstelopdracht draait op Neo-diep (B-215 vraag 93, B-227)." |
| idem | r. 84, erachter: "Het criterium staat in `architect-implementation-plan` (CHG-231, B-227): Neo-diep bij inloggen, toegang buiten het vaste sjabloon, migraties die meer doen dan nieuwe, lege sjabloontabellen maken, geld en nummers, en prestaties met metingen." |
| idem | r. 268: "ASM-292 (te meten)" wordt "ASM-327 (te meten)"; OPEN-272 erbij; een regel in de wijzigingshistorie |
| `eindontwerp.html`, r. 200 (Werkpakketten bouwen) | Oud: "Moeilijke pakketten, zoals inloggen en rechten, doet Neo-diep, de zwaardere bouwer. Als proef bouwt Neo nu zelf de scheiding tussen organisaties." Nieuw: "Neo-diep, de zwaardere bouwer, doet inloggen, bijzondere toegang, geld en nummers, en migraties die meer doen dan nieuwe, lege tabellen volgens het vaste sjabloon maken." |
| `overzichten/activiteit-skillmatrix.md` r. 42 | "ASM-292, 293" wordt "ASM-293, ASM-327" |
| `overzichten/proces-catalogus.md` r. 14 | "criterium `oordeel` te smal (ASM-292)" wordt "Neo bouwt verplaatst werk minder goed (ASM-327)"; OPEN-272 erbij; "(1.5)" wordt "(1.7)" |
| `ORGANISATIE.md` r. 3, `open-vragen.md`, `bevindingen.md`, `voorstellen.md`, `wijzigingen.md`, `doorvoerlijst.md` | stand en de nieuwe ID's van §6 |

**GOV-46, criteria**
- Oud: "Neo-diep (AGT-21, Opus high) voor: authenticatie, autorisatie, RLS of tenant-isolatie; een migratie met bestaande data; prestatiewerk met echte metingen; een hardnekkige fout na twee fixpogingen; een stop van Neo, in PRC-39 via het vangnet; gelijktijdige toegang tot dezelfde gegevens, foutafhandeling bij een extern systeem en werkpakketten die op twee of meer andere voortbouwen (punt 4-6 van het criterium `oordeel`); elke fixronde."
- Nieuw: "Neo-diep (AGT-21, Opus high) voor: een werkpakket met `oordeel` volgens het criterium in architect-implementation-plan (inloggen; toegang buiten het vaste sjabloon; een migratie die meer doet dan nieuwe, lege sjabloontabellen maken; geld en nummers; prestatiewerk met echte metingen; blijvende twijfel); een hardnekkige fout na twee fixpogingen; een stop van Neo, in PRC-39 via het vangnet; elke fixronde en elke losse herstelopdracht."
- De rest van GOV-46 blijft gelijk.

Het algemene model in `organisatie/` noemt Neo-diep niet en verandert niet.

## 4. asp-facturen

### 4.1 Rij in het conventiebestand
`docs/architecture/conventies.md`, onder "Code" (nu versie 0.12). Atlas is de eigenaar. De rij gaat mee in de eerstvolgende spec-PR; de merge door Carlo is het akkoord. De lijst mag ook klassen noemen die nog niet gebouwd zijn.

| Afspraak | Bron |
| --- | --- |
| **Inloggen en toegang** (werkpakketten die hier iets van maken of wijzigen, bouwt Neo-diep). **Inloggen:** `AuthEndpoints`, `AuthRoutes`, `MeEndpoints`, `SignUpService`, `AuthOutcome`, `IIdentityProvider`, `SupabaseAdminClient`, `AuthSession`, `StepUpService`, `StepUpChallenge`, `MfaResetService`, `MfaResetRequest`, `CaptchaVerifier`, `AuthMailGuard`, `AuthMailCounter`, `VerificationMailSlots`, `CommonPasswordList`, `DisposableDomainList`, `IdentityRetentionJob`, en in `Program` de tokencontrole. **Toegang:** `PrincipalResolver`, `CurrentUserContext`, `Permission`, `PermissionMatrix`, `OrgRole`, `PlatformRole`, `User`, `ActiveAdminGuard`, `Invitation`, `TeamEndpoints`, `TeamService`, `IUserLifecycle`, `IUserAccessRevocation`, `UserAccessRevocationService`, `AccessEndpoints`, `AccessGrantService`, `AccessGrant`, `RegistrationService`, `TenantSessionInterceptor`, `AppDbContext.SetTenantAsync`, en in `Program` de autorisatie. **App:** `app/src/proxy.ts`, `app/src/app/bff/`, `app/src/app/api/v1/auth/`, `app/src/bff/loginLimit.ts`, in `app/src/bff/server.ts` de functies voor sessie, token en herkomstcontrole, en `app/src/auth/`. Een scherm met mockdata telt niet mee | CHG-231; dcd-identity, dcd-platform |

Keuzes in deze lijst:
- **Inlogschermen (`app/src/auth/`) tellen mee zodra ze op de echte inlogdienst werken.** Een nieuw scherm met mockdata telt niet mee. `returnPath.ts` hoort er zeker bij: dat bestand houdt doorsturen naar een andere site tegen.
- **`SupabaseKeepAliveJob` staat er niet in.** Die taak roept de inlogdienst alleen aan om hem wakker te houden en wijzigt niets aan inloggen.
- **`UserDirectory` staat er niet in.** Andere modules vragen daar alleen gebruikers op. Bepaalt een werkpakket daar wie iets mag zien, dan geldt punt 2(e).

### 4.2 Hoe Atlas het criterium hier leest
- **Sjabloon:** `database-notes.md`, "Toegang per tabel", geeft elke tabel letters. Het sjabloon is alleen letter **T** (eigen organisatie, met de vaste M en B). Tabellen krijgen soms later pas een extra letter. Daarom telt wat de migratie in §5 maakt, niet de eindstand in die tabel.
- **Bestaand recht:** het recht stond vóór de slice al in `Permission`.
- **Organisatie zetten:** een klasse die nieuw op de lijst komt van wie `SetTenantAsync` mag aanroepen (`ModuleStructureTests`), valt onder punt 2(b).
- **Uitzonderingslijsten in tests:** bijvoorbeeld `SignedInOnly` en de openbare routes in `AuthorizationTests`, en `TablesWithoutRls` in `CatalogTests`. Een nieuw geval in `PermissionMatrixTests`, `CatalogTests` of `TwoOrganizationsTests` voor een gewone tabel of route telt niet.

### 4.3 Specs die er al zijn

| Slice | Stand op 2026-12-31 | Wat er gebeurt |
| --- | --- | --- |
| 1b t/m 3b, 6a1 | gebouwd, klaar voor merge | niets |
| 3c | in uitvoering | niets; de lopende slice houdt zijn aanpak |
| 4-1 en 8 | spec klaar, nog niet gebouwd | niets: ook met het nieuwe criterium blijft elk pakket zoals het is |
| 9a | spec klaar (spec-PR gemerged), nog niet gebouwd | niets. WP-5 (voorbeeld met de ingevulde gegevens) zou naar Sonnet kunnen |
| 9b en later | spec in voorbereiding of nog te doen | Atlas past het nieuwe criterium toe, als de doorvoer vóór de merge van de spec-PR klaar is |

**Advies: niets met terugwerkende kracht wijzigen.** Bij 4-1 en 8 verandert er niets. Bij 9a gaat het om één pakket van circa 450 regels; daarvoor is een extra spec-PR niet de moeite.

De hoofdsessie zet in `.devloop/besluiten.md` dat de proef van 2026-12-29 voorbij is en vervangen door CHG-231. De zin over de proef gaat niet meer mee in `vervolg.antwoorden`.

**Wat de proef opleverde.** Eén pakket: 3c WP-5, op de slicebranch bewust op `standaard` gezet. Neo bouwde het af. De reviews van 3c heb ik niet gezien. Het pakket geeft een andere databaserol toegang en valt daarom in het nieuwe criterium onder Opus. Over RLS volgens het sjabloon zegt de proef dus weinig; dat moet de evaluatie doen.

## 5. Evaluatie en terugdraaien

| Wat | Wie | Waar |
| --- | --- | --- |
| Verplaatst pakket markeren (`verplaatst: <woorden>`) | Atlas; atlas-licht controleert | implementatieplan §7 en de kolom Reden in de spec |
| Bouwer, herstart, commits en P0/P1 | slice-build | uitkomst van de run: `meting`, `open` en `rev`, bestaan al |
| Eén regel per verplaatst pakket, met teller | hoofdsessie, bijgewerkt na elke run | `.devloop/metingen.md`, bestaat al |
| Evaluatie | hoofdsessie legt voor, Carlo beslist | `.devloop/besluiten.md`; daarna Socrates in OPEN-272 |

`meting` alleen is niet genoeg: stopt een run na de tweede herstelronde, dan staan de nieuwe bevindingen alleen in `open`; bij een onvolledige review staan ze in `rev`.

**Terugdraairegels:**
1. **Direct:** één P0 of P1 over gegevens van een andere organisatie of een ontbrekend recht, in een pakket dat Neo bouwde. Die soort werk (het woord achter `verplaatst`) gaat terug naar Opus.
2. **Na 8 pakketten, of eerder zodra het er 2 zijn:** bij 2 of meer pakketten was een herstart op Neo-diep of herstel van een P0 of P1 nodig. Dan gaat alles terug naar het criterium van CHG-221, tenzij Carlo kiest voor één soort.
3. **Anders:** de grens blijft en de regels over `verplaatst` gaan uit de skills.

**Hoe terugdraaien werkt.** De hoofdsessie meldt het Carlo, legt het vast en zet de teruggedraaide soort letterlijk in elke opdracht aan Atlas. Voor een gemergde spec die nog niet gebouwd is, vraagt zij Carlo om een spec-PR vóór de start. Socrates past daarna het criterium aan met een eigen wijziging.

**Wat je hiermee niet ziet:** fouten die Sentinel mist, en of Neo-diep hetzelfde pakket beter had gebouwd. In 36 runs vroeg Neo nooit zelf om Neo-diep; reken dus niet op die melding.

## 6. Nieuwe ID's

| ID | Soort | Tekst |
| --- | --- | --- |
| CHG-231 | wijziging | dit voorstel |
| B-227 | besluit | de drie antwoorden van 2026-12-31, herstelwerk altijd op Opus, en het antwoord op vraag 177 |
| ASM-327 | aanname | Neo (Sonnet) bouwt de verplaatste soorten werk zonder meer P0/P1 dan de terugdraairegels toelaten. Te toetsen met OPEN-272. Vervangt ASM-292 |
| OPEN-272 | open | Evaluatie na 8 verplaatste werkpakketten (hoofdsessie meet, Carlo oordeelt) |
| FND-348 | bevinding | De regels over Neo en Neo-diep spraken elkaar tegen. Voor de proef telde RLS niet, maar `neo-diep.md`, `skill-router` en GOV-46 zeiden van wel. `neo.md` noemde bovenaan alle migraties en in r. 32 alleen die met bestaande data. Punt 5 gold als het pakket zelf over fouten beslist, maar werd afgelezen aan een regel in het plan die dat al vastlegt |
| PRP-304 | voorstel | Eén criterium op één plek, met de grenzen van §2 |

Daarna vrij: CHG-232, B-228, ASM-328, OPEN-273, FND-349, PRP-305, vraag 178.

## 7. Doorvoer, na akkoord

**Vooraf:** geen lopende slice-run. De skills laden direct uit de werkmap, dus een wijziging werkt meteen door in nieuwe sessies; 3c moet dus eerst klaar zijn of stilliggen. `eindontwerp.html` heeft al een wijziging die niet is vastgelegd: die eerst vastleggen of terugzetten.

| Stap | Wat | Wie |
| --- | --- | --- |
| 1 | Register, PRC-39, eindontwerp, overzichten en logboeken (§3.5) | Socrates |
| 2 | Vier Atlas-skills (§3.1), atlas 0.4.5 | Atlas |
| 3 | `neo.md`, `neo-diep.md`, `skill-router` (§3.2), neo 0.3.2 | hoofdsessie, na de go op vraag 177 |
| 4 | Drie devloop-skills en de README (§3.3), devloop 0.6.7 | hoofdsessie |
| 5 | Bron en test van slice-build (§3.4); na een groene test kopiëren naar `~/.claude/workflows/` | hoofdsessie |
| 6 | Controle (hieronder), daarna vastleggen in git | atlas-licht op stap 1, 3, 4 en 5; socrates-licht op stap 2 |
| 7 | asp-facturen: rij in `conventies.md` en de aanpak van de eerstvolgende spec, in die planbranch | Atlas |

Stap 2 tot en met 5 horen bij elkaar: neem niet één deel los in gebruik. De versies staan in `agents/<plugin>/.claude-plugin/plugin.json`. Terugdraaien kan door de commits terug te zetten en de oude `slice-build.js` terug te kopiëren.

**Controle:**
1. Zoek in `agents/`, `~/.claude/workflows/slice-build.js` en de bronmap op `slice 3c`, `trial:`, `trial, evaluate`, `proef, evaluatie` en `Proef sinds`. Er mag geen tekst over de proef over zijn.
2. Zoek op `Neo-diep`, `neo-diep` en `oordeel`. Geen enkele plek buiten `architect-implementation-plan` heeft nog een eigen lijst die daarvan afwijkt.
3. `node test-slice-build.mjs` is groen.
4. Vóór het kopiëren: `cmp` tussen de oude bron en de live versie geeft geen verschil. Erna: `cmp` tussen de nieuwe bron en de live versie ook niet.
5. atlas-licht past het criterium toe op de twaalf pakketten uit §2. Hij krijgt alleen het criterium, de rij van §4.1, de plannen en de namen van de pakketten, niet dit voorstel. Alle twaalf moeten kloppen.
6. De diff van `neo.md` en `neo-diep.md` bevat alleen de regels uit §3.2: `neo.md` r. 3, 25, 31, 32, 39 en 59, en `neo-diep.md` r. 3.
7. In een nieuwe sessie laadt elke gewijzigde skill, en toont `claude plugin list` de nieuwe versies.
8. Bij de eerste slice erna staat in `meting` dat `standaard` door Neo en `oordeel` door Neo-diep is gebouwd.

## 8. Vraag aan Carlo
177. Het gaat om dit voorstel als geheel, met een uitdrukkelijke go op de twee beschermde bestanden `neo.md` en `neo-diep.md` (§3.2, ook de regel dat Neo stopt bij een hersteltaak) en op de elf punten onder "Zelf ingevuld" (§1). Advies: ja. Bij nee verandert er niets en blijft de huidige proefregel gelden; je kunt ook een los punt afwijzen.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-31 | Opgesteld na het akkoord van Carlo op de drie vragen uit het advies van dezelfde dag | Socrates (AGT-02) |
| 0.2 | 2026-12-31 | Toetsen van socrates-licht en atlas-licht verwerkt: alleen lege tabellen, klasse die de organisatie zet is Opus, uitzonderingslijsten in tests, "bij twijfel oordeel", markering in woorden, `neo.md` r. 31 en r. 59, meting ook uit `open` en `rev`, klassenlijst aangevuld, aantallen en schatting herzien, stand van 9a | Socrates (AGT-02) |
| 0.3 | 2026-12-31 | Blinde natoets van atlas-licht (12 van 12 gelijk) verwerkt: punt 1, 2(c) en 2(d) en "gewijzigd" scherper verwoord, aanmeldroutes van de app in de klassenlijst. Geen uitkomst of aantal verandert | hoofdsessie |
