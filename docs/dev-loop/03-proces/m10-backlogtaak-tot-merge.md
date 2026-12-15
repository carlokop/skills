# m10 Backlogtaak tot gemergde PR

> **Historisch (2026-12-15), niet meer bijgewerkt.** Vervangen door [organisatie/](../organisatie/) (model 0.11, PRC-30..36), [ADR-007/008](../10-adr/) en de plugin `agents/devloop`. Zie [00-samenvatting.md](../00-samenvatting.md).

Geschreven voor: Carlo, als basis om het proces goed te keuren en om te zien wie waarvoor verantwoordelijk is.

**Bestanden:** [m10-backlogtaak-tot-merge.bpmn](m10-backlogtaak-tot-merge.bpmn) (opent in bpmn.io of Camunda Modeler), [m10-backlogtaak-tot-merge.svg](m10-backlogtaak-tot-merge.svg) (plaatje), bron [bron/m10-backlogtaak-tot-merge.model.mjs](bron/m10-backlogtaak-tot-merge.model.mjs).

**Status:** concept. Het ontwerp volgt de besluiten in [GOEDKEURING-PAKKET-2.md](../GOEDKEURING-PAKKET-2.md) (A11, A12) en de gates in [04-gates-rapportage-veiligheid.md](../04-gates-rapportage-veiligheid.md). Nog niet getest in een echte run; zie "Wat nog niet klopt".

## Wat het model dekt

Eén taak uit `docs/backlog/todo/`, van de go van Carlo tot de merge van de PR door Carlo. Eén feature heeft één worktree, één branch en één draft-PR. Het model loopt van links naar rechts; de pijlen tussen de banen zijn overdrachten.

**Start:** Carlo geeft de go op de startpoort (G-02). Zonder go start niets.
**Eind:** Carlo merget in GitHub (G-12), of Carlo vraagt wijzigingen, die komen als nieuwe gelabelde taak terug in het proces.

## Stappen en controles

| # | Stap | Wie voert uit | Controle | Gate |
|---|---|---|---|---|
| 1 | Taak naar in-progress, worktree en branch maken | Hoofdsessie | Worktree buiten de hoofdcheckout | V22 |
| 2 | Taakbrief schrijven, Definition of Ready toetsen | task-planner | Niet DoR: terug naar Carlo | |
| 3 | Taakbrief letterlijk opslaan als `task-brief.md` | Hoofdsessie | Geen herschrijving door de hoofdsessie | |
| 4 | Testplan per acceptatiecriterium, vóór de code | Trace | Goedkeuring van het plan | G-04 |
| 5 | Testplan goedkeuren; hoogstens 2 rondes | simplicity-guard | Scope en overengineering | G-04 |
| 6 | Bouwen: tests eerst, dunne slices | Neo | Commits in de worktree | |
| 7 | Gate-runner: lint, types, build, tests, secret-scan, dekking | Script | Groen of rood; rood is een herstelronde | G-05 |
| 8 | Toetsen parallel: testrapport, taakreview, scope-toets | Trace, Sentinel, simplicity-guard | Bewijs per bewering; geen verdict zonder bewijs | G-06 |
| 9 | Verdict: één BLOCKER of MAJOR geeft herstel; alleen MINOR of NIT geeft carry-over | Hoofdsessie (telt, oordeelt niet) | Hoogstens 3 rondes | G-07 |
| 10 | Na ronde 3: Carlo kiest | Carlo | Escalatie | G-07 |
| 11 | Eerste goedgekeurde taak: lokaal rebasen op `origin/slice_1`, eerste push, draft-PR openen | Script en hoofdsessie | Alleen vóór de eerste push | A11 |
| 12 | Na alle taken: feature toetsen aan het plan | Atlas | CONFORM of MINOR door; MAJOR of PLAN_GAP naar Carlo | G-08 |
| 13 | Feature-review over alle taken | Sentinel | Zonder open MINOR of NIT voor goedkeuring | G-10 |
| 14 | Rebase op `slice_1` en push (zonder force) | Script (rebase-push) | Rebase schoon; conflict terug naar Neo | A11 |
| 15 | CI draait | GitHub en CI | Groen, anders terug naar Neo | G-11 |
| 16 | Draft-PR op ready, Feature Brief in de PR | Hoofdsessie | Alleen bij groene gates, reviews, Atlas en CI | G-11, A12 |
| 17 | PR klaar melden aan Carlo | Hoofdsessie | Notificatie | |
| 18 | PR beoordelen: merge of wijzigingen | Carlo | Merge in GitHub | G-12 |
| 19 | Taakbestand naar done; worktree opruimen | Hoofdsessie | Opruimen alleen als de worktree schoon is | |

## Wie is waarvoor verantwoordelijk

| Onderwerp | Verantwoordelijk (beslist) | Voert uit | Controleert of toetst | Niet |
|---|---|---|---|---|
| Wat er gebouwd wordt en in welke volgorde | Carlo (startpoort, prioriteit) | Hoofdsessie | task-planner (DoR) | Geen agent kiest zelf de volgende taak |
| Taakbrief | task-planner | task-planner | Hoofdsessie bewaart letterlijk | |
| Testplan | Trace | Trace | simplicity-guard | Neo schrijft geen testplan |
| Bouwen | Neo | Neo | Gate-runner, Trace, Sentinel, simplicity-guard | Neo reviewt zijn eigen werk niet |
| Uitslag tests en gates | Gate-runner | Script | Trace | Geen oordeel door het script |
| Verdict per taak | Hoofdsessie (telt de verdicts) | Trace, Sentinel, simplicity-guard | Hoofdsessie | Geen toetser past het werk van een ander aan |
| Herstelronde | Hoofdsessie | Neo | dezelfde toetsers | Na 3 rondes: Carlo |
| Planconformiteit van de feature | Carlo (bij afwijking) | Atlas | Hoofdsessie | De loop beslist nooit over het plan |
| Feature-review | Sentinel | Sentinel | Hoofdsessie | |
| Rebase en push | Hoofdsessie | Script (rebase-push) | CI | Geen force-push |
| CI en ready | Hoofdsessie | GitHub en CI | Hoofdsessie | Alleen ready bij groene CI |
| Merge | **Carlo** | Carlo, in GitHub | Carlo | Geen agent mergt; de agent-gebruiker heeft geen merge-rechten (zie hieronder) |
| Escalaties en planwijzigingen | Carlo | Carlo | | |

Samengevat: **Carlo beslist** over de go, de escalaties, de planafwijkingen en de merge. **De hoofdsessie** houdt de volgorde, geeft de overdrachten door en telt de verdicts zonder ze zelf te maken. **De agents** oordelen binnen hun eigen rol. **De scripts** meten.

## Wat nog niet klopt

- **Merge door Carlo is nu afgedekt door afspraak, niet door techniek.** De deny-regels en de hook zijn een extra laag. Echte afdekking is branch protection op GitHub (verplichte checks, geen direct pushen naar `slice_1`/`main`, de agent-gebruiker zonder merge-rechten). Dat is niet geverifieerd.
- **Taak gestopt of planwijziging** staat niet in het model als eigen uitgang. Die loopt nu via de escalatie na ronde 3 en de planafwijking van Atlas.
- **Rework na wijzigingsverzoek** komt als nieuwe taak terug bij de task-planner, zoals in het model. Hoe lang een feature open mag blijven, is niet vastgelegd.
- **Oude modellen** [m02](m02-samenwerking.bpmn), [m03](m03-feature-levenscyclus.bpmn) en [PROCES.md](PROCES.md) gebruiken namen die niet meer bestaan: `test-engineer`, `developer`, `code-reviewer`, `pr-manager`, `status-reporter`, `release-manager`. Die zijn nu Trace, Neo, Sentinel, de hoofdsessie (met de skill `pr-lifecycle`). Gates in [04](../04-gates-rapportage-veiligheid.md) hebben dezelfde oude namen. Dat moet bij de volgende wijziging worden bijgewerkt; dit model vervangt ze voor de taakketen niet automatisch.
- **Het register** heeft voor deze keten alleen PRC-09 als lege stub (B-29, "buiten scope"). Het model is er nog niet in opgenomen.
- **Validatie:** de `.bpmn` is als XML gecontroleerd (wel goed gevormd), maar niet met een BPMN 2.0-validator. `bpmn-moddle` is hier niet geïnstalleerd.
- **Breedte:** het model is breed (34 kolommen, links naar rechts). Open het `.bpmn` in een viewer en zoom in.
