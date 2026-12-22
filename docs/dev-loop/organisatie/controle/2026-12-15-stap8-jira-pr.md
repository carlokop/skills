# Gelijkheidsrapport doorvoerstap 8, groep jira-pr (2026-12-15)

**Skills:** `jira-taakstroom` (nieuw), `review-triage` (nieuw), `pr-lifecycle` (uitbreiden). **Schrijver:** subagent van de hoofdsessie, volgens werkregel 7b. **Model:** register 0.10, PRC-30..34, ADR-007 (met aanvulling 2026-12-15), ADR-008, proef Jira (`2026-12-15-proef-jira.md`), README's van `review-poll` en `taak-merge`, `TERMS.md`. **Nog te doen:** de toets door een lichte controleur (stap 3 van werkregel 7b); dit rapport is de invoer daarvoor.

Bestanden:
- `agents/devloop/skills/jira-taakstroom/SKILL.md` (nieuw)
- `agents/devloop/skills/review-triage/SKILL.md` (nieuw)
- `agents/devloop/skills/pr-lifecycle/SKILL.md` (herschreven)
- `agents/devloop/skills/pr-lifecycle/references/review-poll-outcomes.md` (nieuw)

## Grootte

| Skill | Oud (bytes) | Nieuw (bytes) | Beschrijving oud / nieuw (tekens) |
|---|---|---|---|
| jira-taakstroom | — | 10240 (eerst 8600) | — / 164 |
| review-triage | — | 2794 (eerst 2890) | — / 157 |
| pr-lifecycle | 4580 | 7495 + 1826 (references) (eerst 6835 + 1850) | 399 / 168 |

pr-lifecycle is groter omdat het model er veel bij legt (taak-PR, reviewverzoek, review-poll, taak-merge, main mergen, CI, opruimen). De regels voor de uitkomsten van review-poll staan in `references/`, want die zijn alleen nodig na een poll.

---

## 1. jira-taakstroom (nieuw)

Elke regel in de skill met zijn bron. "Eigen keuze" = niet in het model, ingevuld door de schrijver.

| Regel in de skill | Bron |
|---|---|
| Gebruiker backlog-manager; geen code, geen oordeel, geen merge naar main | register AGT-32 (definitie) |
| Routering is van de hoofdsessie; skill geeft statussen en labels terug | PRC-30 ACT-30.5 (R = AGT-08) |
| Alles in Jira, GitHub en naar Carlo in het Nederlands; sjablonen letterlijk | werkregel 7b; TERMS.md |
| Atlassian-tools via ToolSearch, geen vaste servernaam; één `select:` | proef Jira (ToolSearch, servernaam); OPEN-227 |
| Lijst van benodigde tools | proef Jira (13 tools); eigen keuze voor de lijst |
| Geen Jira-tools gevonden: stoppen en melden | eigen keuze (gevolg van OPEN-227) |
| Jira onbereikbaar: wachten, melden, na 2 pogingen GOV-37; teller opnieuw na besluit | ASM-221; PRC-30 Uitzonderingen; register-rij jira-taakstroom |
| Zoeken en transities op id, nooit op statusnaam | proef Jira; TERMS.md |
| Tabel modelstatus → status-id en transitie-id per project | proef Jira; opdracht |
| Ook koppeltype-id `Herstel`, account-id Carlo, projectsleutel, cloud-id | proef Jira (id 10075); eigen keuze voor de lijst |
| Eerste keer: transities van één issue ophalen, doelstatus koppelen; bij twijfel stoppen | eigen keuze (proef: transities globaal) |
| Koppeltype `Herstel` ontbreekt: stoppen | TERMS.md; ASM-223 |
| Tabel in `.devloop/jira.json` in de hoofdworktree, buiten git; AGT-32 maakt hem de eerste keer; pad van de hoofdsessie | besluit H2; TERMS.md |
| Zoekvolgorde 1-5 (actief op Carlo, zonder toewijzing, eerste epic, wachtende feature, laatste epic) | PRC-30 ACT-30.1..30.4, X1..X6, X4; register-rij (zoekvolgorde met label devloop) |
| Binnen stap 1: eerst epic van deze map, dan hersteltaak van een feature die op merge wacht | PRC-30 ACT-30.1 |
| Stap 1 met In Progress, Tests, In Review, Klaar voor merge | PRC-30 ACT-30.1 (ook Klaar voor merge) en ACT-30.5 (routering op Tests en In Review); eigen lezing |
| `currentUser()` = Carlo | ASM-220 (koppeling onder Carlo's account) |
| Zonder toewijzing: op Carlo, `devloop`, commentaar | ACT-30.2, ACT-30.3 |
| Eerste epic in To Do waarvan de voorgangers Done zijn; anders "niets te doen" | ACT-30.4, X3 |
| Wachtende feature: onafhankelijkheid door de hoofdsessie | X6, ACT-30.9 |
| Laatste epic: signaal "laatste epic"; hoofdsessie vraagt Loop 1 om de volgende slice | X4, ACT-30.8 (R = AGT-08, zie bevinding B1) |
| `parent = <epic>` | proef Jira |
| Subtaken alleen checklist; status nooit wijzigen | ASM-227 |
| Feature oppakken: epic en taken In Progress, Carlo, `devloop`; backend die op frontend wacht `geblokkeerd` | ACT-30.6 |
| Featurebranch van main, pushen; naam en basis-sha in het epic | ACT-30.7; ASM-229; ADR-008 besluit 2 |
| Naam volgens het branchpatroon van het project | ADR-008 besluit 1 |
| Taakbranch van featurebranch of van de voorganger; hersteltaak vóór merge: branch van het origineel | ACT-31.2; ASM-225; ASM-223 |
| Branchnaam in een comment | proef Jira (geen veld); ACT-31.2 |
| Vreemde wijzigingen: stoppen, niet stashen | ASM-230; ADR-008 besluit 3 |
| Alleen de statussen en labels van het model; elke wijziging met comment | register-rij (alleen statussen en labels van ASM-224); TERMS.md |
| Tabel "wanneer → actie" (Tests, In Progress, In Review, toets, wacht-op-voorganger, mergeconflict, geblokkeerd, review-bezig, review-geslaagd, Klaar voor merge, Done) | ACT-31.7, 32.3, 32.7, 32.4, 32.5, 32.9, 33.13, 32.8, 31.4, 33.16, 36.1, 36.7, 33.15, 33.3, 33.17, 33.19, 34.8, 34.9; ASM-224 |
| Eén reviewverzoek in het hele project; jonger dan 180 min wachten; ouder: GitHub nalopen; loopt nog: GOV-37 (a) | X15, X18, ACT-33.18; ASM-232 |
| Na een herstart hervat de hoofdsessie de poll | ASM-232 |
| Alle taken review-geslaagd, hersteltaken niet meegeteld | X7; ACT-33.19; ASM-223 |
| Hersteltaken herkennen aan de uitgaande `Herstel`-koppeling | eigen keuze (JQL op koppeltype niet getest) |
| Hersteltaak taakniveau: "Herstel n", onder epic, koppeling "is herstel van", In Progress, Carlo; origineel In Review + `geblokkeerd` | ACT-33.7; ASM-223 |
| Hersteltaak featureniveau: "Herstel feature n", eigen branch, eigen PR; bronnen test, Atlas, CI, conflict, Carlo | ACT-34.4; ADR-008 besluit 6 |
| Koppeling van "Herstel feature n" aan het epic; securityreview van de feature-PR is een bron; rondes via die koppelingen | besluit C3; ACT-34.7 |
| Hersteltaak doorloopt de statussen, Done bij geslaagde review | ASM-223; ACT-33.19 |
| Teller per PR = gekoppelde hersteltaken; opnieuw na GOV-37 | ASM-223; register-rij; PRC-33 Uitzonderingen |
| Comment begint met agentnaam | ASM-220 |
| Stapsjabloon (taak, stap, uitkomst, branch, commit, volgende stap) | opdracht; eigen vorm |
| Epic: regel `Basis: <sha>` | ACT-30.7; ASM-229 |
| Sjabloon reviewverzoek (tijdstip, type, PR, head) | ASM-232; ACT-33.15 |
| Sjabloon reviewuitkomst (type, head, geslaagd/afgekeurd/overgeslagen, overgeslagen P2/P3 met reden, notities, delen) | register-rij; ACT-33.9; ADR-007 besluit 5 |
| Validatie | register-rij `validatie` |

## 2. review-triage (nieuw)

| Regel in de skill | Bron |
|---|---|
| Gebruiker task-planner, alleen lezen, uitkomst in het eindbericht | register AGT-22; feitencontrole agents r.82 |
| Oordelen en hersteltaaktekst in het Nederlands (Jira) | werkregel 7b |
| Input: genormaliseerde bevindingen, taakbrief, diff | register-rij `input`; ACT-33.5 |
| Ernst niet opnieuw bepalen (critical = P0 ... info = P3) | ADR-007 besluit 5; ACT-33.4 |
| P0 en P1 altijd fail en altijd in het herstel | ADR-007 besluit 6; register-rij `validatie`; ACT-33.5 |
| P3 zoals P2 | ASM-214 |
| Hoogstens 2 herstelrondes per PR; daarna P2/P3 overslaan met reden, P0/P1 naar GOV-37 (b); de hoofdsessie telt | ADR-007 besluit 6; PRC-33 X2, GOV-37 (b) |
| Open vragen niet triëren: ontwerp en regelbestanden naar Atlas, eisen naar Socrates; onvolledige review niet triëren | PRC-33 X8, ACT-33.11, ACT-33.16, X0; ADR-007 besluit 2 en 4 |
| Oordeel per bevinding: echt, onterecht, bewust, met reden | register-rij `output`; ACT-33.5 |
| Geen afwijzing zonder concreet geval | register-rij `validatie` |
| Ontwerpkwestie → Atlas | register-rij `validatie`; ACT-33.5 |
| Iets op te lossen → hersteltaak; niets → vastleggen door backlog-manager | PRC-33 X6, ACT-33.6, ACT-33.9 |
| Uitvoer: tabel en hersteltaaktekst (sjabloon) | register-rij `output`; ACT-33.6; eigen vorm |
| Scope blijft binnen de taak | ADR-008 "Blijft als regel" (nieuw werk is geen hersteltaak) |
| Backlog-manager maakt "Herstel n" met koppeling `Herstel` | ACT-33.7 |

De opdracht noemde ADR-007 besluit 5; de regel over de herstelrondes staat in besluit 6 (besluit 5 is het normaliseren). Beide zijn gebruikt.

## 3. pr-lifecycle (uitbreiden)

### Oude skill

| # | Oude regel | Status | Bron of plek |
|---|---|---|---|
| 1 | Doel: PR volgt de feature zonder dubbele PR's of commits | gelijk | "One PR per branch", "No content commits" |
| 2 | Hoofdsessie doet dit in de pilot; rol kan later naar AGT-24 | gewijzigd door het model | register-rij pr-lifecycle: gebruiker AGT-32 |
| 3 | Geen commit; developers en Trace committen | gelijk | Hard limits; register-rij (vraag 10) |
| 4 | Hoofdsessie pusht, werkt de PR bij en rebaset | gewijzigd door het model | AGT-32; rebase vervalt (ADR-007 besluit 9, ADR-008 besluit 4) |
| 5 | Draft na de eerste goedgekeurde taak (ADR-003) | vervallen door het model | ADR-008 "Wat vervalt" en besluit 8 |
| 6 | PR opzoeken op branchnaam; bestaat hij, bijwerken | gelijk | register-rij `validatie` |
| 7 | `gh pr create --draft --base <basis>` (pilot `slice_1`) | gewijzigd door het model | taak-PR naar featurebranch, feature-PR naar main (pilot `slice_1`), geen draft; ADR-008 besluit 1, 8, Open |
| 8 | Titel `feat(<id>): …` | gelijk | id = Jira-sleutel; ook voor de taak-PR (eigen keuze) |
| 9 | Tekst: samenvatting, Feature Brief, traceerlink, checklist, merge-risico | gelijk (feature-PR) | traceerlink met epic en taken in plaats van backlog-id (CHG-081, Jira) |
| 10 | Rebase alleen vóór de eerste push, op de basisbranch | gewijzigd door het model | geen rebase; main mergen (ADR-008 besluit 4.4; ADR-007 besluit 9) |
| 11 | Daarna gewone `git push -u origin <branch>` | gelijk | Hard limits |
| 12 | Na de eerste push geen rebase en geen force-push | gelijk | register-rij `validatie`; ADR-008 besluit 7 |
| 13 | Basisbranch verder: melden in plaats van rebasen | gewijzigd door het model | main mergen vóór de feature-PR (ACT-34.10); wachtende PR: mergeable-controle, conflict = hersteltaak (ACT-30.5, ACT-34.4) |
| 14 | Nooit `--force`, nooit op main | gelijk | ADR-008 besluit 7 (ook nooit refspec) |
| 15 | Werkmiddel `rebase-push` past niet | vervallen door het model | doorvoerlijst stap 7 (rebase-push vervallen) |
| 16 | Loop zet de draft op ready met `gh pr ready` | vervallen door het model | ADR-008 besluit 8 (feature-PR niet als draft) |
| 17 | Voorwaarden voor ready (feature-review zonder open P2/P3, Atlas, rebase, lokale gates met 80% dekking en format, secret-scan, Feature Brief) | gewijzigd door het model | Klaar voor merge: featuretest, Atlas, securityreview, CI groen, Feature Brief (PRC-34, ADR-007 besluit 9, GOV-42). G-10 en "rebase schoon" vervallen (ADR-007 besluit 9). De gates zelf zijn van de gate-runner (AGT-08, ACT-31.6); deze skill zet alleen de uitslag als PR-commentaar (ASM-222) |
| 18 | Project-CI draait niet op een draft: werkwijze met "CI nog niet gedraaid" | vervallen door het model | geen draft; CI lezen vóór Klaar voor merge (ACT-34.11, X6) |
| 19 | Niet technisch af te dwingen, jouw procedure | anders verwoord | "Unverified … only an agreement" |
| 20 | Merge alleen door de gebruiker; geen auto-merge | gelijk | GOV-42; ADR-008 besluit 7 (ook geen `gh pr merge`, nooit goedkeuren) |
| 21 | Na een wijzigingsverzoek terug naar draft tot de rework-taak klaar is | gewijzigd door het model | hersteltaak (ACT-34.4; ADR-008 besluit 8) |
| 22 | Nieuw werk als voorstel in `docs/backlog/proposals/` | gewijzigd door het model | wens naar Loop 1 via de hoofdsessie (ADR-008 "Blijft als regel") |
| 23 | Notificatie bij ready via GitHub | gewijzigd door het model | `notify` bij Klaar voor merge, met PR-link (ACT-34.8) |
| 24 | Gebruiker als reviewer vragen is een aanname (alleen met aparte agent-identiteit) | gelijk | Unverified; ASM-219 |
| 25 | Fallback lokale melding; rustige uren alleen rood | gelijk | `notify` (register werkmiddel notify) |
| 26 | Idempotentie: eventregel per push en PR-actie | gewijzigd door het model | Jira-commentaar (events.jsonl vervallen; Jira is het geheugen) |
| 27 | Hervatten: `git status`, `index.lock` opruimen, onvoltooide rebase afbreken, stap herhalen | anders verwoord | onvoltooide merge afbreken (er wordt niet meer gerebaset); plus vreemde wijzigingen stoppen (ASM-230) en PR opzoeken |
| 28 | Aannames: branch protection, agent-identiteit zonder merge-rechten | gelijk | Unverified; ASM-219 |
| 29 | Validatie: geen tweede PR, geen force-push, ready met groene gates en CI, geen commit | gelijk / gewijzigd door het model | Validation (ready → Klaar voor merge, zie 17) |
| 30 | Status concept, taal Nederlands | gewijzigd door werkregel 7b | Engels; output Nederlands |

Geen regel is weggevallen.

### Nieuw uit het model

| Regel | Bron |
|---|---|
| Eenheid: featurebranch + feature-PR naar main, taakbranch + taak-PR naar de featurebranch | ADR-008 besluit 1 |
| Altijd merge-commits, nooit squash of rebase | ADR-008 besluit 4.1; register-rij `validatie` |
| Nooit refspec; geen `gh pr merge`; nooit goedkeuren | ADR-008 besluit 7; ADR-007 besluit 7 |
| GitHub zet de taak-PR op merged (aanname) | ASM-218 |
| Taak-PR: wanneer, niet als draft, hersteltaak vóór merge op de bestaande PR | ACT-32.6, X6; ASM-223; ADR-008 besluit 6 |
| Featurebranch in de taakbranch met `git merge --no-ff`, nooit `update-ref`; conflict afbreken, Neo, geen testronde; gates rood terug | ACT-32.8; ADR-008 besluit 5 |
| Geen DoD in de PR-tekst | ADR-007 aanvulling (S6, besluit 5) |
| Gate-uitslag als PR-commentaar als de CI daar niet draait; spoor, geen invoer voor Sentinel | ASM-222; ADR-007 besluit 8 |
| Reviewtypes en volgorde (code; security bij risicotaak na geslaagde code; security op feature-PR); nieuwe commit maakt uitkomsten ongeldig | ADR-007 besluit 1; ASM-233; ACT-33.14 |
| Eén verzoek tegelijk (label in Jira) | X15; ASM-232 |
| Verzoek als eigen regel `@<APP_SLUG> <type> review`, buiten citaat of codeblok | ACT-33.15; ADR-007 (aanroep); OPEN-230 (slug) |
| AGT-32 plaatst verzoek en het ene nieuwe verzoek met `gh pr comment`, geeft comment-id en tijdstip terug; AGT-33 pollt met `--verzoek-id` en `--eerste-verzoek` | ACT-33.15, ACT-33.3, ACT-33.2; besluit H1 |
| Uitkomsten van review-poll naar de volgende stap (references) | PRC-33 X1, X16, X17, X0, GOV-37 (a) en (d); README review-poll |
| Oud verzoek ouder dan 180 min nalopen | ACT-33.18, X18 |
| Override met `parts=<n>` na GOV-37 (d) | ACT-33.15; GOV-37 (d) |
| Taak-merge met het werkmiddel en uitkomsten | ACT-33.10, X12, X11, GOV-37 (c); ADR-008 besluit 4.3; README taak-merge |
| Alle taken in de featurebranch controleren | ACT-34.1 |
| Main in de featurebranch mergen, conflict Neo, featuretest opnieuw | ACT-34.10, ACT-34.2, X1; ADR-008 besluit 4.4 |
| Feature-PR na featuretest en plantoets, niet als draft | ACT-34.6; ADR-008 besluit 8 |
| Securityreview op de feature-PR | ACT-34.7 |
| CI lezen; groen → Klaar voor merge en melding; rood → hersteltaak | ACT-34.11, X6, ACT-34.8 |
| Wachtende PR: bij elke run mergeable controleren | ACT-30.5; ADR-008 besluit 8 |
| Opruimen na merge | ACT-34.9; ADR-008 besluit 8 |

## Bevindingen

- **B1.** De opdracht noemde "Atlas vragen om de volgende slice" als werk van de backlog-manager. In het model is dat ACT-30.8 van de hoofdsessie (start PRC-02 van model 1.0). De skill laat de backlog-manager alleen het signaal "laatste epic" geven.
- **B2 (bijgewerkt in de herstelronde).** `review-poll` accepteert alleen de regel `@<slug> <type> review` zonder toevoeging; een override met `parts=<n>` (ACT-33.15, GOV-37 d) kan hij niet volgen. De skill laat de backlog-manager dan melden in plaats van pollen. Sentinel kent `parts` ook nog niet (S7 niet doorgevoerd, ADR-007 aanvulling).
- **B3 (vervallen door H1: de poll plaatst niets meer, AGT-32 doet het ene nieuwe verzoek met het oude eerste-verzoektijdstip).** Bij `skip_niet_geslaagd` stopt review-poll zonder zelf het ene nieuwe verzoek te doen. De skill start dan één nieuwe poll; de klok van 180 minuten begint daardoor opnieuw in plaats van bij het eerste verzoek (PRC-33). Klein verschil; op te lossen in het werkmiddel.
- **B4.** `gh_fout` van review-poll heeft geen pad in PRC-33. De skill meldt het aan de hoofdsessie en laat het label staan.

## Open vragen voor Carlo

De vragen 1-3 van de eerste versie zijn vervallen: vraag 1 door H2, vraag 2 door H1, vraag 3 door C3. Nieuwe vragen staan onder "Herstelronde na onafhankelijke toets".

## Niet getoetst

- Geen controle door een lichte controleur (stap 3 van werkregel 7b) en geen gedragstoets; dat doet de aanroeper.
- JQL met `currentUser()`, `assignee is EMPTY`, `status in (<ids>)` en `issuetype = Epic` is niet tegen Jira gedraaid; de proef toetste `status = <id>`, `statusCategory` en `parent`.
- `gh pr checks`, `gh pr view --json mergeable,mergeStateStatus` en `git push origin --delete` zijn niet gedraaid.
- review-poll en taak-merge zijn concept en niet geactiveerd; hun installatiepad staat nog niet vast, de skill noemt alleen de naam.
- ASM-218, ASM-219 en OPEN-230 (slug `ck-sentinel`) blijven niet geverifieerd.

## Herstelronde na onafhankelijke toets (2026-12-15)

Verwerkt volgens de besluiten C1-C6 en H1-H8 en de nieuwe `TERMS.md`.

| Punt | Wat veranderd is | Waar |
|---|---|---|
| H1 reviewverzoek | AGT-32 plaatst het verzoek (`gh pr comment`) en het ene nieuwe verzoek, ook de regel met `parts=<n>`, en geeft comment-id en tijdstip terug; AGT-33 pollt met `--verzoek-id` en `--eerste-verzoek`; de poll plaatst niets. "its README" weg | pr-lifecycle "Review request"; references (hele tabel herschreven); jira-taakstroom sjabloon Reviewverzoek (comment-id, URL, tijdstip, eerste verzoek) |
| H2 statustabel | `.devloop/jira.json` in de hoofdworktree, buiten git; AGT-32 maakt hem de eerste keer, leest hem daarna; pad van de hoofdsessie; controle `git check-ignore` | jira-taakstroom "Project table" |
| Klaar voor merge | wachtende feature gezocht op taken op Klaar voor merge; epic blijft In Progress tot ACT-34.9 | jira-taakstroom "Finding work" 1 en 4 |
| ACT-33.7 | commentaar op de PR bij een nieuwe hersteltaak | jira-taakstroom "Hersteltaak" |
| C3 | "Herstel feature n" met `Herstel` naar het epic; securityreview van de feature-PR (ACT-34.7) als bron; rondes via die koppelingen | jira-taakstroom "Hersteltaak"; review-triage |
| H4 | één sjabloon Reviewuitkomst met de zeven waarden, bevindingen per ernst, open vragen, ronde | jira-taakstroom, sectie **"Comments" → "Reviewuitkomst"** (hierheen verwijst `verdict-normalization`) |
| H3 | AGT-32 telt, de hoofdsessie vraagt | jira-taakstroom "Round counter"; review-triage "Fixed rules" |
| C4 | "never force, never a refspec to another branch"; taak-merge pusht met een refspec naar dezelfde naam | pr-lifecycle "Hard limits" |
| ACT-34.9 | worktree opruimen met `worktree-lifecycle` | pr-lifecycle "Feature PR" 8 |
| ACT-32.8 | merge-sha en gate-uitslag in Jira na groene gates | pr-lifecycle "Task PR" 1; jira-taakstroom tabel |
| ACT-32.1 | volgende taak in Tests zoeken en de branch uitchecken | jira-taakstroom "Branches" |
| ACT-30.1 | hoe "het epic van deze map" bepaald wordt | jira-taakstroom "Finding work" 1 (eigen invulling, zie hieronder) |
| X18 | bij "stoppen" haalt AGT-32 het label weg | jira-taakstroom "One review request at a time" |
| X4 | na ACT-30.7 | jira-taakstroom "Picking up a feature" 4 |
| r.8 | verwijzing naar de git-commando's van ACT-30.7, ACT-31.2 en ACT-32.1 in jira-taakstroom | pr-lifecycle inleiding |
| H5 | P2/P3 na 2 rondes: vaste reden "niet hersteld: maximum van 2 herstelrondes bereikt", geen oordeel | jira-taakstroom sjabloon; review-triage |
| H6 | merge-berichten Nederlands: `Merge <a> in <b>` met trailers `Jira:`, `Stap:`, `Ronde:`; ook `--bericht` voor taak-merge | pr-lifecycle "Hard limits", "Task merge" |
| H8 | geen herkomst of wijzigingscodes in de skills (gecontroleerd met grep) | alle drie |

**Eigen invullingen (punt 10):**

| Invulling | Besluit |
|---|---|
| `index.lock` alleen weghalen als er geen git-proces draait | blijft: gelijk aan `dev-loop-orchestration` |
| "race: run again once" | "once" geschrapt; "run again" blijft, want het werkmiddel meldt bij `race` dat niets veranderd is en opnieuw geprobeerd kan worden |
| Titel, tekst en gate-commentaar van de taak-PR | minimaal en Nederlands gemaakt: titel `<KEY> <titel van de Jira-taak>`, tekst `Jira: <KEY>`, commentaar `Gate-uitslag <sha>: <groen|rood>`; zie open vraag 1 |
| "Bij twijfel echt" en de plek van een "bewust"-besluit (review-triage) | geschrapt; "bewust" vraagt alleen een reden |
| `statusCategory` | geschrapt |
| JQL op `Herstel` | er is geen JQL meer op het koppeltype; hersteltaken worden herkend aan hun uitgaande `Herstel`-koppeling, wat volgt uit ASM-223 (hersteltaak = gekoppeld "herstel van") |
| Stapsjablonen | blijven: gevraagd in de opdracht van de hoofdsessie (taak, stap, uitkomst, branch, commit, volgende stap) |
| Epic van deze map (ACT-30.1) | ingevuld als: het epic waarvan de featurebranch (uit zijn branchcomment) is uitgecheckt of de basis is van de uitgecheckte taakbranch; in `.worktrees/<epic>` het epic uit het pad; zie open vraag 2 |
| Controle `git check-ignore` op `.devloop/jira.json` | toegevoegd: een niet-genegeerd bestand zou de loop stoppen (ASM-230) |

**Termen in de skills die niet in `TERMS.md` staan:** de titels "Herstel n" en "Herstel feature n", "mergeconflict", de sjabloonkoppen "Reviewverzoek" en "Reviewuitkomst", "Gate-uitslag", "alle taken review-geslaagd" (signaal), de trailers `Jira:`, `Stap:`, `Ronde:`, de vaste reden "niet hersteld: maximum van 2 herstelrondes bereikt", `ontwerpkwestie → Atlas`.

**Bevindingen voor de werkmiddelen:**
- **B5.** `review-poll` heeft nog geen optie `--eerste-verzoek` en accepteert met `--verzoek-id` alleen de regel `@<slug> <type> review` zonder `parts=<n>` (controle `controleer_verzoek`). H1 gaat uit van beide; het werkmiddel moet worden uitgebreid voordat de skill zo kan werken.
- **B6.** `.devloop/` moet in `.gitignore` van het klantproject staan (of in `.git/info/exclude`); de skill stopt anders. Wie dat regelt, staat niet in het model.

**Nieuwe open vragen voor Carlo:**
1. Is de taak-PR goed met alleen de Jira-sleutel en de titel als titel en "Jira: <sleutel>" als tekst? Het gaat om: het model zegt niets over de tekst van een taak-PR, en Sentinel leest van een PR alleen titel en beschrijving. Advies: ja, minimaal houden; de inhoud staat in Jira. Bij nee: de loop zet ook een korte samenvatting en de testuitkomst in de beschrijving.
2. Mag de backlog-manager "het epic van deze map" afleiden uit de uitgecheckte branch? Het gaat om: de zoekvolgorde begint bij het epic van de werkmap, en het model zegt niet hoe de loop dat herkent. Advies: ja, via de featurebranch in het branchcommentaar van het epic, en in een tweede worktree via het pad. Bij nee: de hoofdsessie geeft het epic mee in elke opdracht aan de backlog-manager.

## Tweede herstelronde (2026-12-15)

Verwerkt volgens de hertoets en de besluiten H9-H22. `jira-taakstroom` was intussen door een andere schrijver aangepast (featurebranch zonder checkout); die tekst is gelijkgetrokken met H18 in plaats van overschreven.

| Punt | Wat veranderd is | Waar |
|---|---|---|
| B1 | na het nieuwe verzoek pollt AGT-33 met `--verzoek-id <nieuw> --eerste-verzoek <eerste> --na-nieuw-verzoek`; `eyes_weg_herhaald` bij de tweede mislukking | pr-lifecycle "Review request"; references |
| B2, H9 | routering op taken op Klaar voor merge; een open "Herstel feature n" (In Progress of Tests) van dat epic gaat voor; geen tweede "Herstel feature n" voor dezelfde bron zolang er één open is | jira-taakstroom "Finding work" 1 en "Hersteltaak" |
| B3, H10 | eerste comment op elke hersteltaak `Bron: …`; tellen per bron: securityreview hoogstens 2, featuretest, atlas, ci, conflict en carlo samen hoogstens 3; review-triage telt voor de feature-PR alleen `Bron: securityreview` | jira-taakstroom "Hersteltaak"; review-triage "Fixed rules" |
| B8, H18 | featurebranch zonder checkout aangemaakt en niet uitgecheckt zolang er taken in gemerged worden; PRC-34 checkt hem uit voor de merge van main en de featuretest, daarna weer de base branch; vóór `git branch -d` de base branch uitchecken | jira-taakstroom "Picking up a feature" 2; pr-lifecycle "Feature PR" 2 en 8 |
| B9, H19 | bestaande taak- of featurebranch uitchecken of gebruiken in plaats van opnieuw maken, ook bij hervatten | jira-taakstroom "Picking up a feature" 2 en "Branches" |
| B14 | `gh pr view --json state,mergeable,mergeStateStatus`; `<epic>` in paden en plaatshouders (`.worktrees/<epic>`, `{epic}`, `feat(<epic>)`); overal "hersteltaak" in plaats van "fix" | pr-lifecycle; jira-taakstroom; review-triage |
| B15, H15 | veld `app_slug` in `.devloop/jira.json`, gevuld door de hoofdsessie bij de eerste koude start; pr-lifecycle leest het daaruit | jira-taakstroom "Project table"; pr-lifecycle "Review request" |
| B13, H22 | "pilot" weg uit pr-lifecycle | pr-lifecycle inleiding |

Grootte na deze ronde: jira-taakstroom 11171, review-triage 2842, pr-lifecycle 7863, references 1935 bytes.

Eigen invulling in deze ronde: op taakniveau is het bron-comment `Bron: <codereview|securityreview>` (H10 noemt alleen de bronnen van de feature-PR). De twee open vragen van de eerste herstelronde (taak-PR minimaal; epic uit de werkmap) blijven staan.
