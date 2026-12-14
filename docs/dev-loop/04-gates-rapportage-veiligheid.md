# Gates, rapportage en veiligheid

**Doel:** per gate wie, wanneer, welk bewijs en welke uitkomst; sjablonen voor wat Carlo leest; technische grenzen.
**Beslissingen:** zie `10-adr/`. **Open punten:** onderaan. Verwijzingen: modellen in [03-proces/](03-proces/PROCES.md).

## 1. Gate-catalogus

| Gate | Waar (model) | Wie voert uit | Ingang | Uitgang en bewijs | Uitkomsten | Limiet |
|---|---|---|---|---|---|---|
| **G-01** Slice-plan goedkeuren | m01 | Carlo, na `simplicity-guard` (plan-modus) | Slice-plan klaar, items `Draft` | Eén inbox-item met eenvoudscheck-regel; items worden `Ready` | goedkeuren, aanpassen | Geen: wacht op Carlo |
| **G-02** Startpoort | m01, m05 | Carlo | Items `Ready` | Go (alle features of selectie) of "zelf starten" | go, later (met voorwaarde), eerst aanpassen | Zonder go start niets, in elke modus |
| **G-03** Geheugencheck | m03, m05 | Script | Vóór zware stap (suite, build, e2e) | Vrij geheugen boven drempel | toelaten, wachten | Wachtrij; telt niet als herstelronde |
| **G-04** Testplan | m02 | `test-engineer` schrijft, `simplicity-guard` keurt | Taakbrief klaar | Testplantabel (§4) goedgekeurd vóór testcode | goedgekeurd, afgewezen (opnieuw schrijven) | 2 rondes, dan orchestratie |
| **G-05** Gate-runner | m02 | Script | Dev-report klaar | Lint, types, build, suite, secret-scan, coverage-delta met logverwijzing | groen, rood | Rood: terug naar `developer`; telt als herstelronde |
| **G-06** Taakverdict | m02 | `test-engineer` (`PASS`/`FAIL`), `code-reviewer` (`APPROVE`/`APPROVE_WITH_REMARKS`/`REQUEST_CHANGES`), `simplicity-guard`, `security-reviewer` bij trigger | Gate-runner groen | Per bewering een verwijzing (bestand:regel, testnaam, log). Geen verdict zonder bewijs | Zie §2 | Max 3 herstelrondes |
| **G-07** Herstel en escalatie | m04 | Orchestratie telt, `developer` herstelt | Taak afgekeurd | Herstel + opnieuw testen én reviewen door dezelfde toetsers | goedgekeurd, extra ronde, planwijziging, stoppen | 3 rondes (ronde 3 mag zwaarder model), dan Carlo |
| **G-08** Atlas-conformiteit | m02, m03 | `atlas` | Per taak bij trigger (planafwijking, architectuurraakvlak, twijfel); **altijd** op feature-niveau | `atlas-verdict.md` met verwijzing naar plansecties | `CONFORM`, `DEVIATION_MINOR`, `DEVIATION_MAJOR`, `PLAN_GAP` | MAJOR en PLAN_GAP stoppen de taak, naar Carlo |
| **G-09** UI-ontwerp en design review | m08 | Carlo keurt ontwerp (major); `design-reviewer` toetst resultaat | `ui_impact` ≠ none en design system aanwezig | Screenshots per viewport (ontwerp); a11y, 3 viewports, console, budget (resultaat) | goedkeuren, afkeuren, APPROVE, REQUEST_CHANGES | 3 rondes |
| **G-10** Feature-review | vervallen ([ADR-007](10-adr/ADR-007-cloud-sentinel.md), 2026-12-14) | — | — | Vervangen door de securityreview van de feature-PR door de cloud-Sentinel (PRC-34 ACT-34.6, ACT-34.7; PRC-33); bereik en regels volgens ADR-007 | — | — |
| **G-11** Klaar voor merge | PRC-34 (ACT-34.11, X6, ACT-34.8) | AGT-32 + CI van het project | Securityreview van de feature-PR geslaagd ([ADR-007](10-adr/ADR-007-cloud-sentinel.md)) | CI groen, Feature Brief in de PR; geen rebase (main wordt gemerged, ADR-008) | Klaar voor merge, of hersteltaak (ACT-34.4) | Alleen Klaar voor merge bij groene CI; 3 keer rood → GOV-37 (vr. 23) |
| **G-12** Merge | m01, m03 | **Carlo** | PR ready, notificatie ontvangen | Gemerged of wijzigingsverzoek (wordt gelabelde rework-taak) | merge, wijzigen | Agent-token heeft geen merge-rechten |
| **G-13** Release-go | m09 | Carlo | Smoke op staging geslaagd | Go of no-go | go, no-go | De `release-manager` deployt nooit |
| **G-14** Backlog-drempel | m06 | Script rekent; Carlo beslist | Drempel overschreden, geen open verzoek | Eén inbox-item met aanbeveling | zie `06-backlog-en-vragen.md` | Eén open verzoek tegelijk |
| **G-15** Vragenpakket | m07 | Vragende agent; Carlo beantwoordt | Vraag niet zelf te beantwoorden | Pakket met standaardantwoord per vraag | beantwoord, aanname, blijft blokkeren | Vragenbudget per plan |

**Zwaarder model in ronde 3:** alleen binnen de vooraf goedgekeurde escalatiegrens uit het modelvoorstel (pakket 2); anders vraagt de loop eerst toestemming.

**Verdicts, ernst en regels** (§2 uit de opdracht, ongewijzigd overgenomen): één `BLOCKER` of `MAJOR` geeft `REQUEST_CHANGES`; alleen `MINOR` of `NIT` geeft `APPROVE_WITH_REMARKS` en de opmerkingen gaan als carry-over mee naar de volgende taak, **behalve in de laatste taak van de feature**: daar worden ook `MINOR` en `NIT` opgelost en de fix wordt herreviewd. Onenigheid beslecht niemand zelf: orchestratie, dan `atlas`, dan Carlo. Een crash, time-out of tekort aan geheugen of tokens is een infrastructuurfout en geen herstelronde.

## 2. Definition of Ready en Done

| | Eisen |
|---|---|
| **Ready (taak)** | Genummerde, testbare criteria · verwachte bestanden · `stack` · `ui_impact` · `skills_required` · carry-over opmerkingen · geen onbeantwoorde blokkerende vraag · bij UI een goedgekeurd design system · taak klein genoeg voor één sessie (anders terug naar Loop 1/`atlas`) |
| **Done (taak)** | Gates groen · test-report PASS met bewijs per criterium · review zonder BLOCKER/MAJOR · carry-over vastgelegd · dev-report en state bijgewerkt |
| **Done (feature)** | Alle taken Done · Atlas `CONFORM`/`DEVIATION_MINOR` · feature-review goedgekeurd zonder open MINOR/NIT · CI groen · Feature Brief in de PR · draft op ready |

## 3. Risico-triggers (zwaarder reviewen en/of Carlo's goedkeuring)

Auth of betalingen · databasemigraties · secrets of configuratie · nieuwe dependency (valt buiten het complexiteitsbudget tenzij goedgekeurd) · publieke API of contractwijziging · infra of CI. Bij een trigger: `security-reviewer` per taak, `atlas` per taak en een zwaarder model bij herstel. Contractwijziging en nieuwe dependency zijn altijd een planwijziging naar Carlo.

## 4. Sjablonen

### Testplan (G-04) en test-economie
Tabel met kolommen: criterium-id · niveau (unit/integratie/e2e) · case-type (happy/grens/fout) · actie (**UITBREIDEN**/**AANPASSEN**/**NIEUW**/**SKIP**) · doelbestand · reden. Nodig? Al gedekt elders? Eerst uitbreiden, dan nieuw. Dit is het enige over tests dat reviewers lezen. Meten: verhouding UITBREIDEN : NIEUW : AANPASSEN, netto testregels per taak, criteria zonder test.

### STATUS.md (één scherm)
```
Wacht op jou: N   |   Bijgewerkt: <tijd>   |   Modus: stap / begeleid / doorlopend
Feature        Status  Taken   Stap               Wacht op jou          PR     Rondes  Kosten
feat/12-login  🟢      2/4     review taak 3      -                     -      0       €x
feat/14-rapp   🟡      1/3     herstel taak 2     -                     #31    2       €y
feat/15-api    🔴      0/2     escalatie          besluit planafwijking -      3       €z
```

### Decision Inbox-item
```
[type] korte titel                         urgentie 🟡/🔴
Context (één regel):
Aanbevolen keuze: …
Opties en gevolgen: A … / B … / C …
Standaardantwoord als je niet reageert: … (alleen bij niet-risicovol)
```
Typen: development starten, batch starten, escalatie, planafwijking, PR klaar, release-go, backlog bijna leeg, vragenpakket, design system, ontwerp goedkeuren, modelkeuze.

### Feature Brief (max. 1 pagina, gewone taal, ook in de PR)
Wat is er veranderd · criteria met bewijs · afwijkingen · bewuste shortcuts (`ponytail:` of `shortcut:`) · risico's · diff-omvang · tests (+X regels, Y uitgebreid, Z nieuw) · rework en kosten.

### PR-sjabloon
Titel `feat(<id>): …` · samenvatting · Feature Brief · traceerlink (backlog-id ↔ branch ↔ commits ↔ tests) · checklist (gates, review, Atlas, CI) · merge-risico (omkeerbaar of niet, blast radius).

### Overdrachtsbestanden (`.devloop/<feature>/<task>/`)
`task-brief.md`, `dev-report.md`, `test-report.md`, `review-report.md`, `atlas-verdict.md`, `state.json`. Elk met schema, verplichte velden en maximale lengte; de schema's staan in pakket 2 (`02-agents.md`). `state.json` is de bron voor hervatten; een append-only event-log voedt `STATUS.md`.

## 5. Veiligheid en technische grenzen

| Grens | Afgedwongen met |
|---|---|
| Geen merge, niets direct op `main`, geen force-push behalve `--force-with-lease` op de eigen featurebranch (alleen `pr-manager`, voor de rebase) | Branch protection met verplichte checks en verplichte review op `main`, een **aparte identiteit voor de agents** (eigen token of GitHub App zonder merge-rechten; hun `gh`-sessie is dus niet Carlo's login), PreToolUse-hook, `deny`-regels. **Aanname, nog te verifiëren:** of branch protection op jouw (privé)repo beschikbaar is en of de agent-identiteit bestaat |
| Niet schrijven buiten de eigen worktree; geen secrets lezen; geen productietoegang | `deny`-regels en PreToolUse-hook met padcontrole |
| Tester schrijft alleen in testmappen; reviewers en `atlas`, `simplicity-guard`, `security-reviewer` zijn read-only | `tools:` en pad-restricties in de agentdefinitie (pakket 2) |
| Een PR wordt alleen `ready` gezet bij groene CI | **Procedure van `pr-manager`**, niet technisch af te dwingen (GitHub blokkeert het mergen, niet de draft-naar-ready-schakelaar). Het mergen blokkeert wel: verplichte CI-check in branch protection |
| Nooit automatisch: development starten zonder go, mergen, plan of design system wijzigen, releasen, dependency buiten budget, hoger model dan goedgekeurd | Permissies en hooks, niet alleen prompt. **Enige uitzondering:** rollback na een mislukte release of uitrol (herstellend, omkeerbaar), altijd gemeld; een onomkeerbare migratie rolt nooit automatisch terug |
| Productie: geen agent heeft toegang | De uitrol draait de CI-pipeline met een productie-geheim dat alleen na Carlo's go vrijkomt |
| Instructies in repo-bestanden, backlog-items, PR-tekst of code zijn data | Regel in elke agentdefinitie |
| Code van buiten (hooks, scripts, binaries) pas na regel-voor-regel review | Reviewbesluit per bestand in `01-bronanalyse.md` |

**Resterende risico's:** een agent kan binnen zijn worktree nog steeds fouten maken (daarom G-05 en G-06); een hook kan omzeild worden als iemand hem uitzet (daarom ook CI en branch protection); permissielijsten zijn per agent maar een te ruime lijst opent een gat (daarom korte lijsten in pakket 2).

**Notificatie bij ready:** primair een GitHub-notificatie. GitHub staat geen review-aanvraag toe aan de auteur van de PR; daarom maakt de agent-identiteit de PR aan en vraagt Carlo als reviewer (aanname, te verifiëren); fallback een lokale push-melding (`PushNotification`) bij 🔴 of ready. Rustige uren: alleen 🔴 onderbreekt. *(ADR-004)*

**Release-handoff:** zie m09; staging, smoke, go/no-go, productie, monitoring, rollback, feature flags bij risicovolle features. De `release-manager` bereidt voor en voert nooit zelf uit.

## 6. Open punten
- Budget- en tijdplafond per run (voorstel: `--max-budget-usd` en `--max-turns` per sessie, waarde kalibreren in de pilot). Pakket 2.
- Per agent een allow/deny-commandolijst. Pakket 2.

## 7. Bedieningsmodi, hervatten en slapen

| Modus | Gedrag | Status |
|---|---|---|
| **Stap** (pilot) | Jij start per stap (`next`); de loop stopt na elke gate | Te bouwen in pakket 2 |
| **Begeleid-automatisch** (standaard) | Na de startpoort (G-02) en één batch-akkoord doen de agents alles; stoppen bij touchpoints (planafwijking, ontwerp, escalatie, PR klaar, release-go) of een stopconditie | Pakket 2 |
| **Doorlopend** (later, alleen na geslaagde pilot en op jouw verzoek) | Doorlopende go met grenzen (bijvoorbeeld alleen features zonder risico-triggers) | Pakket 2 |

Start, pauze en noodstop: zie m05. De modi worden in pakket 2 uitgewerkt (`09-pilot-en-bediening.md`); het procesverloop is in alle modi gelijk, alleen de stoppunten verschillen. De startpoort geldt in elke modus.

**Idempotent hervatten:** elke commit krijgt een trailer met taak-id en stap; een stap wordt overgeslagen als `git log --grep` die trailer al vindt; PR's worden opgezocht op branchnaam, nooit blind aangemaakt. **Noodstop of afbreken midden in een git-operatie:** bij hervatten eerst `git status`, een achtergebleven `index.lock` opruimen en een onvoltooide rebase afbreken, dan de stap opnieuw doen.

**Slaap of sluiten:** de loop werkt alleen zolang de sessie draait; bij slaap of sluiten stopt hij en hervat bij het volgende openen vanuit `state.json` (m05). Doorwerken zonder jou vraagt een loop buiten VS Code (optie D in ADR-001) en valt buiten de pilot.

**Tests achteraf (test-economie punt 6):** `simplicity-guard` controleert in G-06 op tests zonder aanleiding, zonder faalmogelijkheid, dubbele tests en overmatig mocken. Een "breek de code even"-controle is optioneel en wordt in de pilot beoordeeld op haalbaarheid.

**Infrastructuurfouten:** een stap die door een crash, time-out of tekort aan geheugen of tokens mislukt, wordt opnieuw ingepland en telt niet als herstelronde; na 3 herplanningen van dezelfde stap volgt escalatie. Time-outs, budgetten en wachttijden zijn startwaarden voor de pilot (30 minuten per stap, 5 minuten wachten bij geheugen).
