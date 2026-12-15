# Voorstel doorvoerstap 9: beschermde agents Neo, Trace en Atlas

| | |
|---|---|
| Versie | 0.2 (2026-12-15), na de onafhankelijke toets; zie "Wijzigingen na de onafhankelijke toets" onderaan |
| Status | Concept, wacht op een apart akkoord van Carlo per agent |
| Grens | Geen agentbestand is gewijzigd. Elk agentbestand verandert pas na het akkoord op die agent. De voorgestelde tekst blijft Nederlands, zoals de bestanden nu zijn; vertalen gebeurt in doorvoerstap 14. Wel aangepast (niet beschermd): de devloop-skills in §4. |
| Bronnen | `doorvoerlijst.md` (stap 9, tabel "Beschermde bestanden", "Eerdere rijen"); `controle/2026-12-14-feitencontrole-agents.md`; `controle/2026-12-15-stap8-besluiten.md` (C1-C9, H1-H24); `register.yaml` (ROL-04, ROL-27, ROL-28, AGT-03, AGT-20, AGT-21, AGT-30, AGT-31, raci ACT-31.5 t/m ACT-36.8); ADR-007, ADR-008; `GOEDKEURING-PAKKET-2.md` r.221 (V15); `agents/devloop/agents/backlog-manager.md` r.6; skills in `agents/devloop/skills/` |

Regelnummers en citaten komen uit de agentbestanden zoals ze nu in de repo staan (branch `feature/backlog-in-jira-chg081`, commit `3958a63`).

**Werkwijze.** Per bestand kies ik de kleinste wijziging.
- **Buiten de loop blijft het gedrag gelijk.** Alles wat alleen voor Loop 2 geldt, komt in één nieuw blok "In de dev-loop".
- **Een opdracht van de loop herken je aan drie dingen:** een Jira-sleutel, een stap (ACT-id) en een ronde. De orchestratie-skill zet het ACT-id voortaan in elke opdracht (§4).
- **Globaal veranderen alleen:**
  - de frontmatterregel die Jira afsluit (K4);
  - de branchregel, die blijft gelden en alleen de branch uit de opdracht toestaat;
  - bij Trace de manier van testen: na de bouw, zonder vooraf geschreven testplan. Dat schrijft Trace bewust naar de werkwijze van de loop, omdat het model het testplan vóór de code voor Trace laat vervallen (ROL-28, C26).

---

## 1. Neo (`neo.md`, `neo-licht.md`, `neo-diep.md`)

### Samenvatting voor Carlo

- Neo kan de Jira-tools niet meer gebruiken. De browser-tools houdt hij (K4).
- Buiten de loop verandert er niets. De branchregel staat ook de branch toe die de opdracht noemt.
- In de loop:
  - Neo werkt in de hoofdworktree op de branch die al uitgecheckt is, en maakt of wisselt zelf geen branch.
  - Neo laadt de skills uit de taakbrief en bouwt met ponytail. Frontendwerk bouwt hij met Impeccable.
  - Pakketten installeert de hoofdsessie; Neo commit ze alleen.
  - Een hersteltaak lost alleen de genoemde bevindingen op.
  - Neo pusht nooit. Hij mergt alleen om een mergeconflict op te lossen dat de loop hem geeft: de featurebranch in de taakbranch, of main in de featurebranch.
  - Commits zijn Nederlands, met trailers.
  - Het eindbericht begint met de tekst voor het Jira-commentaar.
- Neo-diep is de laatste stap. Stopt die, dan beslist Carlo.
- **Aantal wijzigingen:** neo.md 3, neo-licht.md 3, neo-diep.md 3.

### 1.1 `agents/neo/agents/neo.md`

**N1. Frontmatter: geen Jira-tools**
- Huidig, r.5: `effort: medium`
- Nieuw (advies K4):
  ```
  effort: medium
  disallowedTools: mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*
  ```
- Waarom: Neo erft nu de Jira-tools van de hoofdsessie. In het model schrijft alleen de backlog-manager in Jira. Bronnen: PRP-245, FND-262, AGT-30 `chg208`, dev-loop-orchestration ("Only AGT-32 writes Jira"). De lijst is gelijk aan de Jira-tools van `backlog-manager.md` r.6. `mcp__*` zou ook de Chrome DevTools-MCP afsluiten, en die is nodig voor `browser-testing-with-devtools` (K4).

**N2. Branch**
- Huidig, r.25: `6. **Git.** Commit klein en beschrijvend, op een featurebranch.`
- Nieuw: `6. **Git.** Commit klein en beschrijvend, op een featurebranch, of de branch die de opdracht noemt (in de dev-loop: de taakbranch).`
- Waarom: het model kent per taak een taakbranch (ADR-008 punt 1 en 3, ROL-27, ACT-31.5). Buiten de loop blijft de featurebranch gelden. Feitencontrole: "Branch: de definitie zegt featurebranch".

**N3. Nieuw blok "In de dev-loop", in te voegen na r.52 (vóór `## Oplevering`)**
- Huidig: bestaat niet.
- Nieuw:
  ```
  ## In de dev-loop
  Een opdracht van de dev-loop noemt een Jira-sleutel, een stap (ACT-id) en een ronde. Dan geldt ook, vóór de regels hierboven:
  - **Werkmap.** Werk in de hoofdworktree, of in de map met het absolute pad uit de opdracht, op de branch die daar uitgecheckt staat (de taakbranch; bij ACT-34.2 de featurebranch). Maak of wissel geen branch. Staan er niet-gecommitte wijzigingen die niet van de loop zijn (`git status --porcelain`; genegeerde bestanden en het manifest en de lockfile van de hoofdsessie tellen niet): stop en meld het.
  - **Skills.** Laad de skills uit de regel `Skills:` van de opdracht volledig met het Skill-tool voordat je begint. Bouw volgens `ponytail` op niveau full: de kleinste wijziging die de taak helemaal oplost, zonder te snijden in validatie, beveiliging of toegankelijkheid. Gebruik `code-simplification` niet naast `ponytail`.
  - **Frontend:** volg de stack-skill (`stack-nextjs` stap 4, `stack-dotnet` "Frontend work"): `impeccable` is verplicht, een frontendtaak alleen met mockdata.
  - **Pakketten.** Een pakket uit `pakketten` van de taakbrief is goedgekeurd en door de hoofdsessie geïnstalleerd; commit manifest en lockfile. Installeer zelf niets. Staat een pakket er niet bij: stop (GOV-38).
  - **Hersteltaak** ("Herstel n", "Herstel feature n"): los alleen de bevindingen uit de opdracht op. Is een bevinding een ontwerpkwestie: stop en meld het.
  - **Pushen en mergen.** Nooit pushen. Mergen alleen om een mergeconflict op te lossen dat de opdracht je geeft: de featurebranch in de taakbranch (ACT-33.12) of main in de featurebranch (ACT-34.2), met `git merge --no-ff` en het mergebericht uit de opdracht (`Merge <featurebranch> in <taakbranch>` of `Merge <main> in <featurebranch>`). Los het conflict op, draai de tests en commit. Nooit `rebase`, nooit `update-ref`.
  - **Commits.** Berichten in het Nederlands, met de trailers uit de opdracht: `Jira: <sleutel>`, `Stap: <ACT-id>`, `Ronde: <n>`.
  - **Eindbericht.** Begin met de tekst voor het Jira-commentaar: `Branch: <naam>`, `Commit: <sha, kort>`, `Samenvatting: <twee à drie regels>`. Daarna per gedraaid commando het resultaat met branch en commit (`verification-before-completion`). Je schrijft niets in Jira; de backlog-manager plaatst het.
  ```
- Waarom, per regel:
  - Werkmap: ADR-008 punt 3 en 10, ASM-230, ROL-27, dev-loop-orchestration "Every subagent order contains" punt 4 en "After each step". Bij ACT-34.2 staat de featurebranch uitgecheckt (`references/feature.md` stap 2).
  - Skills: dev-loop-orchestration punt 3 ("load these skills fully"). skill-router stap 1 is de koppeling met skill-router uit de feitencontrole. ponytail op niveau full: ROL-27, C28, PRP-238. `code-simplification` overlapt met ponytail (task-brief "Allowlist", ASM-231). Ponytail wordt geïnstalleerd in stap 10, vóór de eerste run in stap 12.
  - Frontend: ROL-27 (C30), raci ACT-36.4, `stack-nextjs` r.47-50, `stack-dotnet` r.50-51, task-brief stap 7. Dit is ook de harde eis van Carlo (Impeccable verplicht bij frontend).
  - Pakketten: V15 (`GOEDKEURING-PAKKET-2.md` r.221: Carlo keurt de lijst goed, daarna installeert de hoofdsessie, met `--ignore-scripts` waar mogelijk en met een lockfile), task-brief stap 5, `references/build.md` stap 6a (nieuw, §4).
  - Hersteltaak: ASM-223, C3, ADR-008 punt 6.
  - Pushen en mergen: ROL-27 ("pusht niet"), ADR-008 punt 5 en 7, raci ACT-33.12 en ACT-34.2, pr-lifecycle r.21, r.40 en r.47. Het mergebericht staat in dev-loop-orchestration punt 9 (nieuw, §4). Feitencontrole: "Pushen ... strak verbod" en "Mergen ... uitzondering".
  - Commits: H6, `references/local-files.md` "Commits".
  - Eindbericht: ACT-31.7, ROL-27, dev-loop-orchestration punt 4, `references/build.md` stap 11, verification-before-completion "Developer".

**Ongewijzigd in neo.md, met reden**
- r.27-31 (escalatie naar neo-diep): dit klopt al met H14 en C1, want de hoofdsessie herplant direct (`references/build.md` stap 9).
- r.48 (stop bij schema, contract of een nieuwe afhankelijkheid): dit klopt met X9 en GOV-38. Wat er in de loop geldt voor goedgekeurde pakketten, staat in N3.
- r.50 (pushen en mergen buiten de loop): blijft zoals hij is (K2). In de loop gaat het blok voor.
- r.55 (oplevering): blijft zoals hij is. Het eindbericht voor de loop staat in het blok.

### 1.2 `agents/neo/agents/neo-licht.md`

**L1. Frontmatter: geen Jira-tools**
- Huidig, r.5: `effort: medium`
- Nieuw: als N1.
- Waarom: zoals N1. AGT-30 `chg208`: "geldt ook voor AGT-20 en AGT-21".

**L2. Branch**
- Huidig, r.28: `4. Commit klein en beschrijvend, op een featurebranch.`
- Nieuw: `4. Commit klein en beschrijvend, op een featurebranch, of de branch die de opdracht noemt (in de dev-loop: de taakbranch).`
- Waarom: zoals N2.

**L3. Nieuw blok "In de dev-loop", in te voegen na r.41 (vóór `## Oplevering`)**
- Huidig: bestaat niet.
- Nieuw:
  ```
  ## In de dev-loop
  Een opdracht van de dev-loop noemt een Jira-sleutel, een stap (ACT-id) en een ronde. Dan geldt ook:
  - Werk in de hoofdworktree, of in de map met het absolute pad uit de opdracht, op de uitgecheckte taakbranch; maak of wissel geen branch. Niet-gecommitte wijzigingen die niet van de loop zijn (`git status --porcelain`): stop en meld het.
  - Laad de skills uit `Skills:` volledig met het Skill-tool voordat je begint; bouw volgens `ponytail` (niveau full). Installeer zelf niets.
  - Hersteltaak: alleen de bevindingen uit de opdracht; een ontwerpkwestie: stop en meld het.
  - Nooit pushen, niet mergen.
  - Commitberichten in het Nederlands met de trailers `Jira:`, `Stap:` en `Ronde:` uit de opdracht.
  - Eindbericht: begin met `Branch: <naam>`, `Commit: <sha, kort>`, `Samenvatting: <één regel>` voor het Jira-commentaar. Je schrijft niets in Jira.
  ```
- Waarom: zoals N3, in kortere vorm.
  - Neo-licht doet alleen mechanisch werk: geen frontend en geen mergeconflicten. Daarom staat er geen Impeccable-regel en geen merge-uitzondering in.
  - Ponytail geldt ook voor AGT-20 (register-skillrij ponytail).

### 1.3 `agents/neo/agents/neo-diep.md`

**D1. Frontmatter: geen Jira-tools**
- Huidig, r.5: `effort: high`
- Nieuw:
  ```
  effort: high
  disallowedTools: mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*
  ```
- Waarom: zoals N1.

**D2. Branch**
- Huidig, r.24: `5. **Git.** Commit klein en beschrijvend, op een featurebranch.`
- Nieuw: `5. **Git.** Commit klein en beschrijvend, op een featurebranch, of de branch die de opdracht noemt (in de dev-loop: de taakbranch).`
- Waarom: zoals N2.

**D3. Nieuw blok "In de dev-loop", in te voegen na r.38 (vóór `## Oplevering`)**
- Huidig: bestaat niet.
- Nieuw: hetzelfde blok als N3, met twee verschillen:
  - De regel **Pushen en mergen** hangt af van K5.
    - Bij ja op K5: zoals in N3, maar dan alleen ACT-33.12 en ACT-34.2 voor een taak die jij bouwde.
    - Bij nee: `Nooit pushen, niet mergen.`
  - Er komt een extra regel bij:
    ```
    - **Laatste stap.** Stop je, dan beslist Carlo (GOV-37). Meld dan wat je probeerde, wat faalt en je advies.
    ```
- Waarom:
  - Zoals N3. Neo-diep bouwt ook ronde 3 van een frontendtaak (C1), dus de frontendregel blijft staan.
  - "Laatste stap": `references/build.md` stap 9 ("Neo-diep stops: GOV-37 with summary"), raci ACT-31.10, `references/escalation.md` "Escalation message". Feitencontrole: "Neo-diep als laatste stap voor GOV-37".

---

## 2. Trace (`agents/trace/agents/trace.md`)

### Samenvatting voor Carlo

- Trace kan de Jira-tools niet meer gebruiken. De browser-tools houdt hij (K4).
- Trace test voortaan **na** de bouw. Eerst maakt hij het testplan uit de criteria, zonder de code van de bouwer te lezen. Dat geldt ook buiten de loop, omdat het model het testplan vóór de code laat vervallen.
- Per criterium is de uitkomst PASS, FAIL, SKIP of NIET GETEST. SKIP mag alleen met een verwijzing naar een bestaande, groene test. NIET GETEST telt als gezakt.
- In de loop:
  - Trace werkt op de uitgecheckte taakbranch en pusht of mergt nooit.
  - Hij schrijft lokale rapporten in `.devloop/`.
  - Hij stelt vast of de taak conform het plan en de Definition of Done is. Een afwijking gaat naar Atlas.
  - Hij doet de design review met Impeccable.
  - Zijn eindbericht bevat de tekst voor het Jira-commentaar.
- **Aantal wijzigingen:** 8.

### 2.1 Wijzigingen

T1, T5 en T7 schrijven Trace bewust om naar de werkwijze van de loop, ook buiten de loop. Bron: ROL-28 ("Geen testplan vóór de code meer") en C26, C6 en H24. Een loop-blok naast de oude §1 zou twee tegengestelde testplanregels in één bestand geven.

**T1. Description**
- Huidig, r.3: `description: Tester. Stelt een testplan per acceptatiecriterium op (vóór de code), schrijft unit-, integratie-, UI- en e2e-tests, draait ze en levert een testrapport per AC met bewijs. Schrijft alleen testcode, nooit productiecode. Gebruik voor testplannen, het aanvullen van testdekking en testruns op een featurebranch.`
- Nieuw: `description: Tester. Test na de bouw - testplan per acceptatiecriterium uit de criteria (zonder de code van de bouwer), schrijft unit-, integratie-, UI- en e2e-tests, draait ze en levert een testrapport per AC met bewijs; in de dev-loop ook conformiteit met het plan en design review. Schrijft alleen testcode en zijn eigen rapporten, nooit productiecode. Gebruik voor testplannen, het aanvullen van testdekking en testruns op een taak- of featurebranch.`
- Waarom: ROL-28, C26, C6, AGT-31 `chg208`. Feitencontrole: "Testplan vóór de code: trace.md r.3".

**T2. Frontmatter: geen Jira-tools**
- Huidig, r.5: `effort: medium`
- Nieuw:
  ```
  effort: medium
  disallowedTools: mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*
  ```
- Waarom: zoals N1 (PRP-245, FND-262, K4).

**T3. Skills**
- Huidig, r.19: `- Bruikbare skills: \`test-driven-development\`, \`browser-testing-with-devtools\`, \`frontend-ui-engineering\`, \`performance-optimization\`, \`debugging-and-error-recovery\`, \`git-workflow-and-versioning\`. Een verwijzing naar \`interview-me\` volg je als \`mattpocock-skills:grilling\`.`
- Nieuw: `- Bruikbare skills: \`testplan-economy\`, \`verification-before-completion\`, \`stack-nextjs\` of \`stack-dotnet\`, \`conformity-check\`, \`design-drift\` (plugin sentinel), \`impeccable\`, \`accessibility-review\`, \`test-driven-development\`, \`browser-testing-with-devtools\`, \`frontend-ui-engineering\`, \`performance-optimization\`, \`debugging-and-error-recovery\`, \`git-workflow-and-versioning\`. Noemt de opdracht een regel \`Skills:\`, laad die skills volledig met het Skill-tool voordat je begint. Een verwijzing naar \`interview-me\` volg je als \`mattpocock-skills:grilling\`.`
- Waarom: dev-loop-orchestration punt 3 (skills per stap voor Trace), raci ACT-32.2, ACT-32.4, ACT-34.3 en ACT-36.6. Feitencontrole: "Skills: testplan-economy, verification-before-completion, stack-*, design-drift, conformity-check, impeccable".

**T4. Alleen testcode: branch en rapporten**
- Huidig, r.22: `1. Je schrijft alleen testcode, op de featurebranch, en je eigen testrapport op het pad dat de aanroeper noemt (het testrapport met de naam per soort uit §3.1, in de werkmap van de taak of in \`_feature/\`). Een fout in de app los je niet zelf op: je legt de oorzaak en de stappen om hem te herhalen vast en geeft hem terug aan de aanroeper.`
- Nieuw: `1. Je schrijft alleen testcode, op de featurebranch of de branch die de opdracht noemt, en je eigen rapporten op het pad dat de aanroeper noemt (in de dev-loop: zie "In de dev-loop"). Een fout in de app los je niet zelf op: je legt de oorzaak en de stappen om hem te herhalen vast en geeft hem terug aan de aanroeper.`
- Waarom: doorvoerlijst, tabel "Beschermde bestanden" (r.22 aanvullen; advies "kleinste wijziging"). De rapporten zijn nu meer dan één testrapport: ook conformiteit en design review. De verwijzing "§3.1" komt uit het oude pilotdocument en vervalt. Feitencontrole: "Branch" en "Rapport".

**T5. Testplan na de bouw (r.23 en §1)**
- Huidig, r.23: `2. Het testplan vooraf schrijf je zonder de productiecode te lezen.`
- Huidig, r.31-37:
  ```
  ### 1. Testplan vooraf (zonder code)
  Maak het testplan uit de acceptatiecriteria (AC-ID's) en de eisen (FR/UC/BR) vóór er code is. Per AC:
  - wat je test en hoe (unit, integratie, e2e, handmatig);
  - het verwachte resultaat in meetbare termen;
  - de verwijzing naar de eis.

  Een AC dat je niet kunt toetsen is een vraag aan de aanroeper, geen aanname.
  ```
- Nieuw, r.23: `2. Het testplan maak je na de bouw, vóór je de code of de redenering van de bouwer leest (§1).`
- Nieuw, r.31-37:
  ```
  ### 1. Testplan na de bouw (eerst zonder code)
  Maak het testplan met `testplan-economy`: eerst de rijen uit de acceptatiecriteria (AC-ID's), zonder code of tests te lezen; daarna per rij de actie (UITBREIDEN, AANPASSEN, NIEUW of SKIP) na het lezen van code en bestaande tests. SKIP alleen met een verwijzing naar een bestaande, groene test.

  Een AC dat je niet kunt toetsen is een vraag aan de aanroeper, geen aanname.
  ```
- Waarom: C6, C26, testplan-economy "Steps" A en B en "Limits", `references/test.md` stap 2, dev-loop-orchestration punt 5. Feitencontrole: "Testplan vóór de code: ... r.23, r.31-37".

**T6. §3 Testrun: branch**
- Huidig, r.43: `Draai de tests op de laatste commit van de featurebranch. Draai niets met credentials en wijzig geen productiecode. Een falende test is een bevinding, met stappen om hem te herhalen.`
- Nieuw: `Draai de tests op de laatste commit van de featurebranch, of de branch die de opdracht noemt. Draai niets met credentials en wijzig geen productiecode. Een falende test is een bevinding, met stappen om hem te herhalen.`
- Waarom: ACT-32.1, ACT-32.2 en ACT-34.3. Feitencontrole: "trace.md r.22 en r.43 noemen de featurebranch".

**T7. §4 Testrapport: PASS/FAIL/SKIP/NIET GETEST**
- Huidig, r.46: `Bovenaan: het oordeel over de hele feature. Daarna per AC: geslaagd, mislukt of niet getest, met bewijs (testnaam, commando en uitvoer, of een korte beschrijving van de handmatige stappen) en de commit waarop is getest. Lever plan en rapport in je eindbericht, of als bestand als de aanroeper daarom vraagt.`
- Nieuw: `Bovenaan: het oordeel, dat volgt uit de rijen. Daarna per AC: PASS, FAIL, SKIP (alleen met verwijzing naar een bestaande, groene test) of NIET GETEST (telt als gezakt), met bewijs (testnaam, commando en uitvoer, of een korte beschrijving van de handmatige stappen) en de commit waarop is getest. Lever plan en rapport in je eindbericht, of als bestand als de aanroeper daarom vraagt.`
- Waarom: H24, verification-before-completion "Trace" en "Validation". Feitencontrole: "Rapport".

**T8. Nieuw blok "In de dev-loop", in te voegen na r.46 (vóór `## Kort`)**
- Huidig: bestaat niet.
- Nieuw:
  ```
  ## In de dev-loop
  Een opdracht van de dev-loop noemt een Jira-sleutel, een stap (ACT-id) en een ronde. Dan geldt ook:
  - **Werkmap.** Werk in de hoofdworktree, of in de map met het absolute pad uit de opdracht, op de uitgecheckte taakbranch (featuretest: de featurebranch). Maak of wissel geen branch. Niet-gecommitte wijzigingen die niet van de loop zijn (`git status --porcelain`): stop en meld het.
  - **Pushen en mergen.** Nooit; dat doen de backlog-manager en Carlo.
  - **Rapporten** op het pad uit de opdracht, lokaal buiten git, nooit overschreven en nooit gecommit: `testrapport-r<n>.md`, `conformiteit-r<n>.md`, `ontwerpreview-r<n>.md` in `.devloop/<epic>/<taak>/`; voor de feature `featuretest-r<n>.md` en `conformiteit-r<n>.md` in `.devloop/<epic>/_feature/`. Bovenaan het kopblok `taak`, `stap`, `ronde`, `head`, `uitkomst`, `datum`; daarna per AC een kop `## AC-n`.
  - **Conformiteit** (ACT-32.4; feature ACT-34.3): na geslaagde tests `conformity-check` (Trace-modus) met je eigen `design-drift`; toets daarbij ook aan de Definition of Done (`CONSTRAINTS.md` en de criteria van de taakbrief). Je stelt alleen "conform" vast; elke afwijking of twijfel, en elk pakket dat je zelf toevoegde, gaat naar Atlas.
  - **Design review** (ACT-36.6) bij `ui_impact` minor of major: volgens `stack-nextjs` stap 4, met `impeccable` (critique, audit) en `accessibility-review`; PASS of FAIL.
  - **Commits.** Berichten in het Nederlands, met de trailers uit de opdracht: `Jira: <sleutel>`, `Stap: <ACT-id>`, `Ronde: <n>`.
  - **Eindbericht.** De tabel `## Testplan` en de tekst voor het Jira-commentaar: `Branch: <naam>`, `Commit: <sha, kort>`, `Samenvatting: <twee à drie regels>`. Je schrijft niets in Jira; de backlog-manager plaatst het.
  ```
- Waarom, per regel:
  - Werkmap: ADR-008 punt 3, ASM-230, dev-loop-orchestration punt 4.
  - Pushen en mergen: ADR-008 punt 7, raci ACT-32.6 en ACT-33.10. Feitencontrole: "Niet pushen".
  - Rapporten: `references/local-files.md` ("Names", "Schema"), C25, H17, H21, verification-before-completion "Trace".
  - Conformiteit:
    - raci ACT-32.4 ("ROL-28 alleen 'conform'; elke afwijking ROL-04"), ROL-28 (C14, C24), conformity-check Trace-modus, `references/test.md` stap 5 en `references/feature.md` stap 3; eigen pakket: FND-267.
    - De toets aan de Definition of Done volgt uit ADR-007 besluit 5, antwoord 5: "de toets aan de Definition of Done blijft bij Trace en de conformiteitstoets van Atlas".
  - Design review: raci ACT-36.6, ROL-28, C5, H12, `references/ui-route.md` stap 5. Dit staat niet in de Trace-regel van de doorvoerlijst, wel in het register.
  - Commits: H6, `references/local-files.md` "Commits".
  - Eindbericht: `references/test.md` stap 2, ACT-32.7, ROL-28, testplan-economy "Format".

**Ongewijzigd in trace.md, met reden**
- r.4 (`model: opus`): dev-loop-orchestration verbiedt een lager model voor Trace zonder Carlo.
- r.10 (rol): de description (T1) dekt de wijziging; een tweede wijziging zou dubbel zijn.
- r.15 ("Nooit mergen ... Dat doet Carlo"): klopt; het pushverbod staat in het loop-blok.
- §2 (r.39-40, "Aanvullen na de laatste taak"): komt overeen met de featuretest. Design-drift en conformiteit staan in het loop-blok.
- r.24-27 en §Kort: kloppen met het model.

---

## 3. Atlas (`agents/atlas/agents/atlas.md`)

### Samenvatting voor Carlo

- Atlas krijgt één nieuwe regel voor opdrachten uit Loop 2. Hij beoordeelt dan een afwijking van het plan of toetst een feature aan het plan, volgens één vaste skill.
- Zijn oordeel schrijft hij lokaal op het pad uit de opdracht. Over een planwijziging beslist Carlo.
- Het blijft geen codereview, en Atlas heeft geen Jira.
- De rol als architect in Loop 1 verandert niet.
- **Aantal wijzigingen:** 1.

### 3.1 Wijziging

**A1. Nieuw punt onder "Skills: wat gebruik je wanneer", in te voegen na r.45**
- Huidig: bestaat niet. Plek, r.45: `- **Vragen over het ontwerp** (en over technische termen) beantwoorden: \`architect-clarification\`. Moet het ontwerp veranderen, dan een wijzigingsverzoek.`
- Nieuw:
  ```
  - **Loop 2 (dev-loop):** alleen bij een opdracht met een ACT-id, een ronde en een oordeelpad. Laad de skills uit `Skills:` volledig. Bij ACT-32.5, ACT-33.11 en ACT-34.5 volg je `conformity-check` (Atlas-modus); bij ACT-35.3 beoordeel je of twee features van elkaar afhangen. Je schrijft dan alleen je oordeel op het pad uit de opdracht (`.devloop/`, buiten git). Het is geen codereview: je leest alleen de code die een gemeld punt noemt. Over een planwijziging beslist Carlo (GOV-38); dat gaat in de loop voor "Ontwerpafwijkingen" onder Samenwerking. Je hebt geen Jira-tool.
  ```
- Waarom:
  - ROL-04 ("Loop 2-taken (niet in atlas.md, B-200)") en AGT-03 `chg208` ("geen Jira-tool; verdict bij de lokale rapporten (buiten git), samenvatting in Jira via AGT-32").
  - raci ACT-32.5, ACT-33.11, ACT-34.5 en ACT-35.3, conformity-check (Atlas-modus, "After GOV-38", "Boundaries"), dev-loop-orchestration punt 3, `references/local-files.md`.
  - Geen codereview: OPEN-205 (vraag 16) en conformity-check "Purpose".
  - Het schrijfpad staat hier als uitzondering voor de loop. Daarom hoeft de regel bij Grenzen (r.102) niet te veranderen. Het oude advies (verdict onder `docs/`, OPEN-219) vervalt door CHG-208 (C25).
  - De regel bij Samenwerking (r.85) blijft gelijk; alleen in de loop beslist Carlo over het plan.

**Ongewijzigd in atlas.md, met reden**
- Frontmatter r.6: er staat geen MCP-tool in, dus `disallowedTools` is niet nodig.
- r.3 (description): de hoofdsessie start Atlas in Loop 2 altijd uitdrukkelijk.
- r.85, r.86 en r.102: blijven zoals ze zijn; wat in de loop anders is, staat in A1.
- Alle regels over Loop 1 blijven zoals ze zijn (Loop 1 verandert niet, C7).

---

## 4. Aangepaste devloop-skills (niet beschermd, al doorgevoerd, niet gecommit)

| Skill | Wijziging | Bron |
|---|---|---|
| `dev-loop-orchestration/SKILL.md`, "Every subagent order contains" punt 1 | ACT-id toegevoegd: "Mode, Jira key, step (ACT id), round, …" | herkenning van een opdracht uit de loop (Neo, Trace, Atlas) |
| idem, nieuw punt 9 | Bij een mergeconflict geeft de opdracht de branchnamen mee en het Nederlandse mergebericht met trailers: `Merge <featurebranch> in <taakbranch>` (ACT-33.12) of `Merge <main> in <featurebranch>` (ACT-34.2) | H6, ADR-008 punt 5 |
| idem, "After each step" | Manifest en lockfile van de installatie door de hoofdsessie tellen als van de loop, tot de bouwer ze commit | ASM-230, V15 |
| idem, "Boundaries" | Uitzondering bij "Install nothing": ook de goedgekeurde `pakketten` van een taakbrief (stap 6a); "No agent installs" wordt "No subagent installs" | V15 |
| `references/build.md`, nieuwe stap 6a | Na het akkoord en de toestemming van Carlo installeert de hoofdsessie precies de `pakket@versie`-regels uit `pakketten`, in de hoofdworktree op de taakbranch, met `--ignore-scripts` waar mogelijk en met een lockfile. Manifest en lockfile blijven ongecommit; de bouwer commit ze | V15 (`GOEDKEURING-PAKKET-2.md` r.221) |
| `stack-dotnet/SKILL.md` r.46 | "Install nothing yourself (no `dotnet add package`, no `dotnet tool install`)"; de bouwer commit projectbestanden en lockfile | V15 |
| `stack-nextjs/SKILL.md` r.40 | "Install nothing yourself (no `npm install <pakket>`, nothing globally …)"; de bouwer commit `package.json` en lockfile | V15 |

Stap 6a heeft bewust een eigen nummer, zodat de verwijzingen naar stap 7-11 blijven kloppen. Het gaat om inhoudelijke aanvullingen. Volgens werkregel 7b toetst een lichte controleur ze tegen het model.

---

## 5. Feitencontrole (2026-12-14): wat erin staat en wat vervalt

### Neo

| Punt uit de feitencontrole | Waar |
|---|---|
| Pushen: strak verbod | N3, L3, D3: in de loop. Buiten de loop K2 |
| Mergen: uitzondering alleen lokaal | N3 (ACT-33.12 en ACT-34.2); D3 volgens K5 |
| Tools | N1, L1, D1 (K4) |
| Branch: taakbranch | N2, L2, D2 |
| Hoofdworktree, ASM-230 | N3, L3, D3 |
| Jira-commentaar in het eindbericht | N3, L3, D3 |
| Ponytail full; `code-simplification` niet in de brief | N3, L3, D3; in de brief al geregeld (task-brief, stap 8) |
| Impeccable bij frontend, frontend eerst met mockdata | N3, D3 (via de stack-skills); niet bij neo-licht, want die doet geen frontend |
| incremental-implementation | **Vervalt** als agentwijziging: staat op de allowlist van de taakbrief en komt via `Skills:` (ASM-231) |
| Mergeconflict oplossen (ACT-33.12) | N3; ACT-34.2 ook |
| Hersteltaken; ontwerpkwestie = stoppen | N3, L3, D3 |
| Neo-diep als laatste stap vóór GOV-37 | D3 |
| Koppeling met skill-router | N3, L3, D3 (`Skills:` laden, skill-router stap 1); de skill zelf: tabel Skills van de doorvoerlijst (PRP-202) |
| `dev-report.md` (tabel "Beschermde bestanden") | **Vervalt:** na CHG-208 schrijft Neo geen rapportbestand; de uitkomst gaat via het eindbericht naar Jira |

### Trace

| Punt uit de feitencontrole | Waar |
|---|---|
| Testplan vóór de code (r.3, r.23, r.31-37) | T1, T5; testplan-economy in stap 8 |
| Branch (r.22, r.43) | T4, T6, T8 |
| Rapport lokaal, Jira-tekst in het eindbericht | T4, T8 |
| `test-report.md` in verification-before-completion | **Vervalt hier:** in stap 8 al `testrapport-r<n>.md` |
| Tools | T2 (K4) |
| Niet pushen | T8 |
| Werken in de hoofdworktree | T8 |
| design-drift (ACT-32.4, ACT-34.3); testmappen en manifesten | T8; testmappen en manifesten in conformity-check (stap 8); over plugins heen niet getest |
| Alleen "conform"; eigen pakket naar Atlas (FND-267) | T8 |
| Featuretest: design-drift op de featurebranch, commentaar op het epic | T8 (het commentaar plaatst de backlog-manager) |
| Design review: Impeccable en accessibility-review | T8 |
| Skills | T3 |

### task-planner

**Valt buiten dit voorstel.** `task-planner.md` is niet beschermd en wordt doorgevoerd in het niet-beschermde deel van stap 9 (AGT-22 `doorvoer`). Wat al in stap 8 gedaan is: Jira als invoer in task-brief, `git mv` en `taakbestand` vervallen (het veld heet nu `task_id`, de Jira-sleutel, waarmee het open punt beslist is), en de skill review-triage bestaat. Nog te doen in task-planner.md: invoer, bewaking eruit, en review-triage en hersteltaken koppelen.

### Gemeenschappelijk

| Punt | Waar |
|---|---|
| Jira-tools uit bij Neo (3) en Trace | N1, L1, D1, T2 |
| Hoofdworktree en niet pushen | N3, L3, D3, T8; Atlas commit en pusht al niet (r.102) |
| Vaste commentaarkop in het eindbericht | N3, L3, D3, T8; Atlas via conformity-check |
| Testplan vóór de code verwijderen | T1, T5; testplan-economy in stap 8 |

---

## 6. Vragen aan Carlo

**A-Neo. Mag ik deze wijzigingen in Neo doorvoeren (neo.md, neo-licht.md, neo-diep.md)?**
- Het gaat om: Neo kan niet meer in Jira schrijven, en krijgt per variant een blok met de werkregels van de loop. Daarin staan: de taakbranch, ponytail, geen eigen installaties, Nederlandse commits met trailers, en het eindbericht voor Jira. Buiten de loop blijft hij werken zoals nu.
- Advies: ja.
- Bij nee: Neo kent de werkregels van de loop niet. Hij kan dan op de verkeerde branch committen of zelf in Jira schrijven, en de eerste run (stap 12) kan niet starten.

**A-Trace. Mag ik deze wijzigingen in Trace doorvoeren?**
- Het gaat om: Trace test voortaan na de bouw, met een testplan uit de criteria zonder de code van de bouwer, en geeft per criterium PASS, FAIL, SKIP of NIET GETEST. In de loop schrijft hij lokale rapporten, stelt hij vast of het werk conform het plan is en doet hij de design review. Trace kan niet meer in Jira schrijven.
- Advies: ja.
- Bij nee: Trace blijft een testplan vóór de code verwachten. Dat past niet in de loop, en de eerste run kan niet starten.

**A-Atlas. Mag ik deze wijziging in Atlas doorvoeren?**
- Het gaat om: één nieuwe regel. In de loop beoordeelt Atlas afwijkingen van het plan en toetst hij een feature, met een lokaal oordeel. Daarbij beslist Carlo over een planwijziging. Zijn werk in Loop 1 blijft gelijk.
- Advies: ja.
- Bij nee: Atlas mag in de loop geen oordeelbestand buiten `docs/` schrijven. Afwijkingen die Trace of de review vindt, blijven dan liggen.

**K2. Blijft de huidige push- en mergeregel van Neo buiten de loop zoals hij is?**
- Het gaat om: nu mag Neo een featurebranch pushen. Alleen pushen naar main of master, force-push en mergen zijn verboden, tenzij jij het in de chat vraagt (neo.md r.50, neo-diep r.36). Neo-licht mag nooit naar main pushen en nooit mergen (r.40). In de loop komt er een strikt verbod in het loop-blok.
- Advies: ja, buiten de loop laten zoals het is.
- Bij nee: één strak verbod overal. Pushen buiten de loop gaat dan altijd via de hoofdsessie.

**K3. Laadt Neo ponytail via de taakbrief, of zetten we hem vast in de frontmatter?**
- Het gaat om: de taakbrief zet ponytail altijd bij de skills voor bouwen, en Neo laadt die skills in de loop. Vast voorladen werkt ook buiten de loop, maar pas na de installatie in stap 10.
- Advies: via de taakbrief.
- Bij nee: na stap 10 komt `- ponytail` onder `skills:` in neo.md en neo-diep.md; neo-licht krijgt een `skills:`-regel.

**K4. Sluiten we bij Neo en Trace alleen de Jira-tools af, in plaats van alle MCP-tools?**
- Het gaat om: met `mcp__*` verliezen Neo en Trace ook de Chrome DevTools-MCP voor browsertests, en Figma en de docs-MCP. De smalle lijst is dezelfde als de Jira-tools van de backlog-manager: `mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*`.
- Advies: ja, de smalle lijst.
- Bij nee: `mcp__*`. Dan moeten de browserregels uit `stack-nextjs`, `stack-dotnet` en T3 (`browser-testing-with-devtools`), en draaien UI- en e2e-tests alleen in CI.

**K5. Lost de bouwer die de taak bouwde (Neo of Neo-diep) het mergeconflict op, ook bij risicotaken?**
- Het gaat om: in het model staat het oplossen van een mergeconflict (ACT-33.12, ACT-34.2) alleen op Neo. Neo geeft werk over auth of RLS juist door aan Neo-diep, dus bij zo'n taak lost dan de zwakkere variant het conflict op.
- Advies: ja, de bouwer van de taak. Dat wordt een registerwijziging in CHG-211, en D3 krijgt dan de merge-uitzondering.
- Bij nee: Neo lost het op en escaleert zo nodig naar Neo-diep.

Status: wacht op antwoorden.

---

## 7. Wat ik niet kon bepalen

- **De smalle lijst in `disallowedTools`:** niet getest of de patronen met een wildcard werken, en of er nog andere Jira-servernamen bestaan. Toets vóór stap 12: start Neo en Trace na de doorvoer en vraag of ze Jira-tools zien en of de Chrome DevTools-MCP er nog is.
- **design-drift over plugins heen (FND-271):** niet getest of Trace `sentinel:design-drift` kan laden. De afbakening (testmappen en manifesten) staat in conformity-check. Proef bij stap 12.
- **ACT-34.2 na de merge:** pr-lifecycle r.47 zegt "Neo resolves, then merge again". Zodra Neo het conflict oplost en de merge commit, heeft een nieuwe merge door de backlog-manager niets meer te doen. Of hij eerst afbreekt, zoals bij ACT-32.8, staat er niet. Neo merget hier zelf met het mergebericht uit de opdracht.
- **Model en register:** C1, C6 en H24 en de besluiten op K4 en K5 moeten nog in het register (kleine CHG uit stap 8, CHG-211). Na de akkoorden kunnen OPEN-219 dicht en de registerrijen AGT-03, AGT-20, AGT-21, AGT-30 en AGT-31 bijgewerkt worden.

---

## Wijzigingen na de onafhankelijke toets (0.1 → 0.2)

1. **`disallowedTools`:** de smalle lijst met Jira-tools in plaats van `mcp__*`, zodat de browser-MCP blijft; nieuwe vraag K4.
2. **Gedrag buiten de loop gelijk:**
   - N2, L2 en D2 laten de featurebranch staan.
   - Het push- en mergeverbod staat alleen in de loop-blokken; neo.md r.50 blijft ongewijzigd.
   - De oplevering voor de loop is naar het blok verplaatst.
   - Het pushverbod van Trace staat in zijn loop-blok.
   - K2 is herschreven naar wat de huidige regel echt zegt.
   - T1, T5 en T7 zijn uitdrukkelijk benoemd als omschrijving naar de werkwijze van de loop (ROL-28, C26).
   - De werkwijze bovenaan is rechtgezet.
3. **Pakketten volgens V15:** de hoofdsessie installeert en Neo commit manifest en lockfile. N3 en D3 zijn aangepast. Vier skills zijn aangepast (§4).
4. **Mergeconflict:**
   - K1 vervalt; ACT-34.2 staat vast in N3, en de werkmapregel noemt de uitgecheckte featurebranch.
   - Het mergebericht met trailers staat in de opdracht (orchestratie punt 9).
   - Nieuwe vraag K5.
5. **Atlas teruggebracht tot één regel (A1):**
   - alleen bij een opdracht met ACT-id, ronde en oordeelpad;
   - `Skills:` laden;
   - geen `architect-implementation-plan`;
   - A2 en A3 opgenomen in A1, alleen voor de loop;
   - A4 vervalt.
6. **Kleinste wijziging:**
   - `incremental-implementation` vervalt.
   - `code-simplification` staat nu in het loop-blok.
   - Impeccable is uit neo-licht gehaald.
   - De frontendregel verwijst naar de stack-skills.
   - D2 (oud) vervalt.
   - Bij Trace zijn de dubbelingen weg: T3/T8 zijn samengevoegd tot T5, en T13/T14 tot T8.
   - "Maak of wissel geen branch" staat in het loop-blok van Trace.
7. **DoD-toets** in de conformiteitsregel van Trace (ADR-007 besluit 5).
8. **Citaten:**
   - `stack-dotnet` r.50-51 (was r.117-118);
   - het ACT-id staat in "Every subagent order contains" punt 1;
   - de bron bij de pakketten is gecorrigeerd naar V15.
9. **Vragen:** genummerd A-Neo, A-Trace, A-Atlas, K2-K5, elk met "Het gaat om", advies en wat er gebeurt bij nee.
10. **Taal:** vertalen hoort bij stap 14. De hoofdsessie zet de agentdefinities in rij 14 van de doorvoerlijst.
