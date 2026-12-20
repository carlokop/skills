---
name: jira-taakstroom
description: "Use as backlog-manager for every Jira action of Loop 1 and Loop 2: items and epic in Jira, exports for itemplan, finding work, statuses, labels, comments, parking, hersteltaken and antwoordtaken in the project of the current loop."
---

# Jira task flow (backlog-manager, AGT-32)

Jira is the backlog, the state and the memory of the loop. You find, export, move, label and comment; you judge nothing and choose no route: return statuses, labels, ids and outcomes. Git, GitHub and the worktree tools: `pr-lifecycle`.

**Language:** everything you write in Jira, on GitHub and to Carlo is Dutch. Templates below are verbatim. Status names, labels and the terms in `TERMS.md` stay Dutch.

## Orders
Each order from the main session names a moment (M1..M5) with its step list, or single steps. Run the steps in the given order. Stop at the first step whose outcome is not "gelukt"; report that step and its outcome. Always return the counts of `in-bouw` and `in-test` in the project. A step you do not know: stop and report.

## Steps in the moments (M1..M5)
| Step | You do |
|---|---|
| ACT-37.4 | `maak-taak` (`pr-lifecycle`); `in-bouw`; comment with branch, `start_sha`, worktree path |
| export | `item.md` of the task (below) |
| ACT-31.7, ACT-37.5 | Tests with the builder's comment text, the head sha and the gate outcome; `in-bouw` off |
| ACT-32.1 | `in-test`; `cd <W> && git status --porcelain && git rev-parse --abbrev-ref HEAD`: report branch and whether the worktree is dirty |
| `in-test` off, ACT-32.7 | In Review with the test comment |
| ACT-32.6, ACT-33.15 | push, task PR, review request (`pr-lifecycle`); `review-bezig` before the GitHub comment |
| ACT-33.17, ACT-33.9 | `review-bezig` off; Reviewuitkomst with the block the main session gives |
| ACT-33.19 | `review-geslaagd` on the original task; a hersteltaak or antwoordtaak to Done |
| ACT-33.10, ACT-37.10, ACT-37.11 | `taak-merge`, `opruim`, `verzet` (`pr-lifecycle`); comment with the merge sha; `herstel-voorrang` off |
| ACT-37.11 outcome | comment on the epic: featurebranch sha and outcome |
| ACT-33.13 | `wacht-op-voorganger` off for the tasks the main session names |
| ACT-34.4 | hersteltaak (below) |

## Writing safely
- **Read, compare, write only the difference.** Read the issue (status, labels, comments) before every write. A transition only after reading the status. `editJiraIssue` replaces the whole label list: read and write it in one step; use add/remove label actions where the tool offers them.
- **Marker:** the first line of every comment is `[backlog-manager] <ACT-id> <KEY> <onderscheid>` (or the name of the agent whose text you post). A comment whose first line already exists is not posted again, so the marker must differ for every comment that may legitimately occur more than once:
  | Comment | Marker (line 1) |
  |---|---|
  | step comment | `… <ACT-id> <KEY> r<n> <sha7>` (round and head; `-` where none applies) |
  | Reviewverzoek | `… ACT-33.15 <KEY> Reviewverzoek <type> <sha7> <verzoek-id>` |
  | Reviewuitkomst | `… ACT-33.9 <KEY> Reviewuitkomst <type> <sha7> <verzoek-id>` (id of the last request) |
  | integration outcome | `… ACT-37.11 <EPIC> <featurebranch sha7> run<n>` (run number, so a repeat after a disruption is posted) |
  | `Basis:`, `Planbranch:` | `… ACT-30.7 <EPIC> Basis <sha7>` (ACT-30.12 the same), `… ACT-02.60 <EPIC> Planbranch <naam>`; line 2 `Basis: <sha>` or `Planbranch: <naam>` |
  | vingerafdruk | `… ACT-02.61 <KEY> GOV-18 <sha7>` (after "huidige tekst accepteren": `… ACT-38.5 <KEY> vingerafdruk <sha7>`); line 2 `vingerafdruk <sha256>` |
  | parking, release | `… ACT-37.7 <KEY> r<n> <reden kort>`, `… ACT-38.5 <KEY> BES-<nr>` |
  | pause | `… ACT-25.10 <EPIC> gepauzeerd tot <T>` |
- **New issue** (hersteltaak, antwoordtaak, item): search for its title marker first; it exists: use it.
- Description limit: 32,767 characters. Longer: stop and report.

## Tools
Find the Atlassian tools with ToolSearch; never assume a server name. First a keyword search (`jira issue`, max 20), then load in one `select:` call: JQL search, get issue, create issue, edit issue, get transitions, transition issue, add comment, create issue link, get link types, accessible resources, user lookup. None found: stop and report.

**Jira unreachable:** wait, report, try again; after 2 failed attempts stop and report. After a decision the count restarts.

## Project table (`.devloop/jira.json`)
Search and transition by **id**, never by status name. Read the file at the start of every order.
```json
{"project": "<KEY>", "cloudId": "...", "accountId": "<Carlo>", "herstelLinkId": "...", "antwoordLinkId": "...", "app_slug": "<Sentinel app>",
 "status":     {"To Do": "", "In Progress": "", "Tests": "", "In Review": "", "Klaar voor merge": "", "Done": ""},
 "transition": {"To Do": "", "In Progress": "", "Tests": "", "In Review": "", "Klaar voor merge": "", "Done": ""}}
```
**First time (file missing):** get the cloud id and Carlo's account id; take one issue and get its transitions; match each target to a model status (missing or ambiguous: stop and ask). Get the ids of link types `Herstel` (outward "is herstel van", inward "wordt hersteld door"; missing: stop and report) and `Antwoord` (missing: report it as a warning; it is required only at ACT-38.4). `app_slug` comes in the order. Write the file with Write, then `git check-ignore -q .devloop/jira.json`; not ignored: stop and report. When `antwoordLinkId` is missing in an existing file, add it before the first ACT-38.4.

## Finding work (PRC-30)
`{X}` = id from the table, `{P}` = project key; the connection runs as Carlo, so `currentUser()` is Carlo.
1. **ACT-30.1:** `project = {P} AND labels = devloop AND assignee = currentUser() AND status in ({In Progress},{Tests},{In Review},{Klaar voor merge}) ORDER BY Rank ASC`. Group per epic (`parent`). Return tasks per epic with status and labels.
2. **ACT-30.2/30.3:** `project = {P} AND status = {In Progress} AND assignee is EMPTY`: assign to Carlo, add `devloop`, comment; return them.
3. **ACT-30.4:** `project = {P} AND issuetype = Epic AND status = {To Do} ORDER BY Rank ASC`; the first whose predecessors (blocking links) are all Done. None: report `niets te doen`.
4. **X6:** tasks on Klaar voor merge in another epic: report both epics.
5. **X4:** the epic was the last in To Do: report `laatste epic`.

Tasks of an epic: `parent = {epic}`. Subtasks are a checklist only; never change their status.

## Set up a feature
- **ACT-30.6:** epic and tasks In Progress, on Carlo, `devloop`.
- **ACT-30.7:** featurebranch and planbranch merge (`pr-lifecycle`); the Basis comment on the epic (the merge commit; see Marker). Planbranch missing or conflict: report it.
- **ACT-30.10:** `maak-integratie` (`pr-lifecycle`); the outcome of the base gates as comment on the epic.
- **ACT-30.11:** export `.devloop/<epic>/graaf.json` (below); then set or remove `wacht-op-voorganger` per the `wacht_op` list the main session gives.
- **ACT-30.12:** label `vrijgave-open` on the epic; after a successful push a new Basis comment.
- **ACT-30.13:** new tasks In Progress, on Carlo, `devloop`; `vrijgave-open` off.

## Exports for `itemplan`
Write them with Write, only under `<root>/.devloop/`; never with content you invented.
- **`.devloop/<epic>/graaf.json`** (ACT-02.61, ACT-30.11): `{"epic": "<KEY>", "taken": [{"key", "titel", "statuscategorie": "new|indeterminate|done", "beschrijving": "<description verbatim>", "geblokkeerd_door": ["<KEY>", …]}], "buiten_epic": [{"key", "titel", "epic": "<KEY>|null", "statuscategorie"}], "epic_item": {"key": "<epic KEY>", "titel", "beschrijving": "<epic description verbatim>"}}`. `taken`: all tasks of the epic, no subtasks. `buiten_epic`: every task outside the epic that a "wordt geblokkeerd door" link points to. `epic_item`: the epic itself (not one of `taken`); include `epic_item` when the epic title starts with `<slice>-EPIC – `; an old epic without it: leave the field out (without it a new epic concept lands in `ontbreekt_in_jira`).
- **`.devloop/<epic>/<taak>/item.md`** (M1): the task description verbatim. Return the Jira title and the sha256 from line 2 (`vingerafdruk <64 hex>`) of the last vingerafdruk comment, or `geen`.
- **`.devloop/<epic>/<epic>/item.md`** (ACT-34.1): the epic description verbatim; return the sha the same way.

## Statuses
| Step | Status |
|---|---|
| ACT-30.6, ACT-37.6, ACT-30.13, new hersteltaak or antwoordtaak | In Progress, on Carlo |
| ACT-31.7 (in M2) | Tests, comment with the builder's text, head sha and gate outcome |
| ACT-32.7 (in M3) | In Review, comment with test outcome |
| ACT-33.19 hersteltaak or antwoordtaak | Done |
| ACT-34.8 | tasks Klaar voor merge (the epic stays In Progress) |
| ACT-34.9 | tasks and epic Done |

## Labels (who sets, who removes)
| Label | Set | Removed |
|---|---|---|
| `devloop` | ACT-30.3, 30.6, 30.13, 33.7, 34.4, 38.4 | — |
| `in-bouw` (task; epic at ACT-34.2) | ACT-37.4, ACT-34.2 | ACT-37.5, 37.7, 37.12, end of ACT-34.2, ACT-25.9 |
| `in-test` (task; epic at ACT-34.3) | ACT-32.1, ACT-34.3, ACT-36.6 | end of ACT-32.4, XP12 nee, FAIL-VOORGANGER, Trace out, end of ACT-34.3 and ACT-36.6, ACT-25.9 |
| `herstel-voorrang` | ACT-37.6, 33.7, 34.4, 38.4, ACT-25.9 | ACT-37.10, ACT-38.5 (stop) |
| `review-bezig` | ACT-33.15 (label first, then the GitHub comment) | ACT-33.17 |
| `review-geslaagd` | ACT-33.19 | ACT-37.6 |
| `wacht-op-voorganger` | ACT-30.11, FAIL-VOORGANGER | ACT-30.11, ACT-33.13 |
| `geparkeerd` (task or epic) | ACT-37.7; ACT-38.5 on successors of a stopped task | ACT-38.5 |
| `geblokkeerd` | ACT-33.16, ACT-37.12, ACT-38.5 (stop) | after the answer, ACT-37.7, ACT-30.11 after a plan change |
| `wacht-op-akkoord` | ACT-37.12 | ACT-36.7, 37.6, 37.7 |
| `in-eindcontrole` (epic) | ACT-34.1 | ACT-34.8, 34.9, ACT-25.9 |
| `gepauzeerd` (epic) | ACT-25.10, with comment "gepauzeerd tot <T>" | ACT-25.9 |
| `wacht-op-carlo` (epic) | ACT-27.9 (VR placed) | ACT-38.2 (no open VR left after reading all comments) |
| `vrijgave-open` (epic) | ACT-30.12 | ACT-30.13 |
| `grootte-akkoord` (epic) | ACT-02.60 (size approval at GOV-17), ACT-38.5 (toch bouwen) | — |

**One review request at a time (X15):** before any request `project = {P} AND labels = review-bezig`; return what you find with the time from its Reviewverzoek comment.

## Steps with their own order
- **ACT-37.6** In Progress, `herstel-voorrang`, `review-geslaagd` and `in-test` off, comment with reason, round and start step.
- **ACT-37.7 Park:** `geparkeerd` on the task or epic; `geblokkeerd`, `wacht-op-akkoord`, `in-bouw` off; comment with reason and the choices the main session gives. Successors keep `wacht-op-voorganger`.
- **ACT-37.12** `wacht-op-akkoord` (GOV-48) or `geblokkeerd` "terug naar Atlas"; `in-bouw` off.
- **ACT-38.5** release: `geparkeerd` off, comment with decision and start step; stop: `geparkeerd` and `herstel-voorrang` off, `geblokkeerd` with the reason, successors `geparkeerd` "voorganger gestopt". "Toch bouwen": also `grootte-akkoord` on the epic. "Huidige tekst accepteren": the vingerafdruk comment with the sha the main session gives.

## Hersteltaak and antwoordtaak
- **Task level (ACT-33.7):** "Herstel n" under the epic, description from Morpheus, link `Herstel` to the original, In Progress, on Carlo, `devloop`, `herstel-voorrang`. The original stays In Review. Comment on the PR: `Hersteltaak <KEY> aangemaakt: <titel>`.
- **Feature level (ACT-34.4):** "Herstel feature n" under the epic, link `Herstel` to the epic, `herstel-voorrang`. No second one with the same `Bron:` while one is open (not Done). `Bron: voorgangerstest <item-ID>`: criterion = test path, command and output; an open one with that source exists: link the waiting task to it ("wordt geblokkeerd door") instead.
- **First comment:** `Bron: <codereview|securityreview|featuretest|atlas|ci|conflict|carlo|integratiegates|voorgangerstest <item-ID>>`.
- **Antwoordtaak (ACT-38.4):** "Antwoord VR-n" under the epic, text from Morpheus, link `Antwoord`, In Progress, on Carlo, `devloop`, `herstel-voorrang`; the task with the applied choice not yet merged: link it as predecessor.
- **Counters (you count, the main session asks):** task PR = hersteltaken linked `Herstel` to the task, maximum 2. Feature PR per source from the `Herstel` links to the epic: securityreview 2; featuretest, atlas, ci, conflict and carlo together 3; integratiegates and voorgangerstest together 3. Antwoordtaken do not count. After a decision the count restarts: note the restart in a comment.

## Comments
**Step comment:**
```
[backlog-manager] <ACT-id> <KEY> r<n> <sha7>
Stap: <ACT-id> <naam van de stap>
Uitkomst: <wat er gebeurde, kort>
Branch: <branchnaam>
Commit: <sha, kort>
Volgende stap: <ACT-id of wat er nu gebeurt>
```
Leave out a line that does not apply. On the epic `Basis:` and `Planbranch:` are their own comments (see Marker). You never write in the description of an existing epic or item outside ACT-02.60; a new hersteltaak or antwoordtaak does get its description.

**VR** (ACT-27.9): the template of `status-report`, with the number the main session gives; a VR with that number already on the epic: report the duplicate.
**BES** (decision log): the main session gives a `### BES-<nr> …` entry; post it verbatim on the epic, without prefix. On request return all `BES-` and `VR-` comments of an epic (read all pages).

**Reviewverzoek** (ACT-33.15, ACT-33.3):
```
[backlog-manager] ACT-33.15 <KEY> Reviewverzoek <type> <sha7> <verzoek-id>
Tijdstip: <ISO-tijd van het verzoekcommentaar>
Type: <code|security>
PR: <url>
Head: <sha>
Verzoek: <comment-id> <comment-url>
Verzoekregel: <@app_slug type review[ parts=<n>]>
Eerste verzoek: <ISO-tijd van het eerste verzoek van deze review>
```

**Reviewuitkomst** (ACT-33.9, ACT-33.17; also used by `verdict-normalization`):
```
[backlog-manager] ACT-33.9 <KEY> Reviewuitkomst <type> <sha7> <verzoek-id>
Type: <code|security>
PR: <url>
Head: <sha>
Uitkomst: <geslaagd | afgekeurd | onvolledig | overgeslagen | mislukt | tijd op | te groot>
Bevindingen: P0 <n>, P1 <n>, P2 <n>, P3 <n>
Open vragen: <aantal; naar Atlas of Socrates>
Niet hersteld (P2/P3): <bevinding: reden>
Notities: <beperkingen die Sentinel meldde>
Delen: <aantal en grenzen, als in delen gereviewd; bij te groot: regels en delen>
Ronde: <n van 2>
Volgende stap: <...>
```

## Loop 1 (planning; Jira key `PLAN-<slice>` until the epic exists)
- **ACT-02.66** plan-werkmap (`pr-lifecycle`). At a plan change first export the epic's items to `.devloop/plan-<slice>/<item-ID>.md` (line 1 `# <titel>`, line 2 empty, then the description).
- **ACT-02.64** commit and push the planbranch (`pr-lifecycle`), directly after GOV-18, before ACT-02.60.
- **ACT-02.60** in plan order: epic `<slice>-EPIC – <doel>` with the epic item as description; each task with title `<item-ID> – <naam>` and the concept text verbatim (without the title line), under the epic; subtasks from "Subtaken"; links "wordt geblokkeerd door" derived from every line `Afhankelijk van: <item-ID> – …`, also to tasks in other epics; the Planbranch comment on the epic; `grootte-akkoord` when the order names a size approval (GOV-17). At a plan change update only the touched items; a touched item that is already merged becomes a new task "wijziging van <KEY>".
- **ACT-02.61** export `graaf.json` of the epic; after the main session's check post per item (and on the epic) the vingerafdruk comment: line 1 the marker, line 2 `vingerafdruk <sha256>` (the sha the main session gives), line 3 `AC, pakketten en model goedgekeurd <datum> (GOV-18)`, plus the lines the main session adds (planregels or "planregels niet gemeten", "grootte-akkoord (GOV-17)").
- **ACT-02.67** plan-werkmap cleanup (`pr-lifecycle`).

## Validation
Searched in the order above with `devloop`; status by id; only listed labels; every change commented with a marker line, none twice; one `review-bezig` in the project; counters from `Herstel` links; subtask statuses untouched; no JQL on comment text; no write in the description of an existing epic or item outside ACT-02.60.
