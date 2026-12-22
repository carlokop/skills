---
name: jira-taakstroom
description: "Use as backlog-manager for every Jira action of Loop 1 and the slice loop (PRC-39): in Loop 1 inspect a new or unusable Jira project and create the epic and its slice tasks after the akkoord op het sliceplan; read slice tasks with assignee and status, assign a slice, set status at the boundaries of a run (ACT-39.23) with one short line, and set Done at the state reading."
---

# Jira slice flow (backlog-manager, AGT-32)

Jira holds planning, assignment and status per slice; content lives in the repo; logs and decisions stay local (`.devloop/`, the slice-PR). You read, assign, move, comment and, in Loop 1, create; you judge nothing and choose no route: return statuses, ids and outcomes. No git, no GitHub: the merge status comes in the order.

**Language:** everything in Jira and to the human is Dutch. Status names and `TERMS.md` terms stay Dutch.

## Structure
| Element | Content |
|---|---|
| Epic | one per coherent piece of functionality, link to the sliceplan; a sub-epic is its own epic with a link; no epic in an epic |
| Slice task | one per slice; parent = one epic; title `SL-n <titel>`; link to `docs/slices/SL-n.md`; one assigned human; link "wordt geblokkeerd door" per dependency; a successor only after its predecessors are merged |
| Status | To Do (also when assigned) · In Progress (start to end of a run, also during the reviews) · In Review (run over, slice-PR open, waits on a decision) · Klaar voor merge · Done; a vervolgrun sets In Progress again |
| Comment | one short line with a link per status change, under the account of the developer whose session writes |
No subtasks, no tasks per werkpakket, no repair tasks, no labels per step, no VR or BES, no logs or review outcomes in Jira. Creating epics and slice tasks is Loop 1 work (model 1.0); create only what an order names, with the text it gives.

## Orders
The main session names single steps. Run them in the given order; stop at the first step whose outcome is not "gelukt" and report it. Unknown step: stop and report.
| Order | You do |
|---|---|
| **Inspect (Loop 1)** | find the project by key; get the cloud id and account id; read the project's issue types and pick the epic type (epic level) and the slice-task type (standard level, no subtask, named Task or Taak; not Story or Bug); not exactly one match for either: stop and report; check the link type "wordt geblokkeerd door" (Blocks); read the project's statuses if a tool can without an issue. Write part 1 of the project table. Project has an issue in To Do and part 2 is missing: fill part 2 from it. Return: usable, or what is missing; report a missing status of the five (To Do, In Progress, In Review, Klaar voor merge, Done) up front |
| **Create (Loop 1)** | per epic from the order first search (epic by title; slice task by title `SL-n` and parent); create only what is missing: the epic with the epic type, all its slice tasks with the slice-task type (type by name from part 1) in To Do with title, parent, links "wordt geblokkeerd door" and the path to `docs/slices/SL-n.md`, and the link between a sub-epic and its epic; text from the order. Part 2 missing: fill it from the first slice task you just made. Then read back and return keys, parents, links, type (against the id in part 1) and status To Do, and the statuses that are missing or "niet vooraf te bepalen" |
| **Read** (ACT-39.1, XS1, XS4) | for the named slice task: assignee, status, parent epic, "wordt geblokkeerd door" links with their status; and all slice tasks In Progress or In Review in the project (all developers) with key, title and assignee. For a named epic: all its slice tasks with key, title, status and assignee |
| **Assign** (ACT-39.24) | assign to the account the order names; only an unassigned task; assigned to someone else: do not, report. Status stays To Do. Read back |
| **Status** (ACT-39.23) | start or vervolgrun: In Progress. End of run: Klaar voor merge, In Review or To Do with the reason, as the order says. Stopped (ACT-39.21): To Do with the reason, assignment stays. A run that stops before there is a slice-PR: To Do with the reason (not In Review). Per change get the issue's transitions and take the one whose `to.id` equals the status id in part 2; id still empty: take the transition to the status with that name and fill in the id in part 2; no such transition: stop and report |
| **Done** (state reading) | Done for the slice tasks the order names as merged (the main session read the merge status from GitHub); transition as in Status |

## Writing safely
- **Read, compare, write only the difference.** Read the issue (status, assignee, comments) before every write. Transition only after reading the status; search by status **id** and transition via `to.id` (Status), never by status name, except once to fill an empty id.
- **Marker:** line 1 of every comment is `[backlog-manager] ACT-39.23 <KEY> <status> <run-ref>` (`run-ref` = run id or `vervolg<n>`, given in the order). A comment whose first line already exists is not posted again.
- **Short line** (line 1 plus content in the same comment, Dutch):
```
[backlog-manager] ACT-39.23 <KEY> <status> <run-ref>
<wat er gebeurde in één zin; bij To Do de reden>: <link naar slice-PR, anders naar docs/slices/SL-n.md>
```
- Never write in the description of an epic or slice task, except when creating it (Create); subtask statuses untouched; no JQL on comment text.
- **Jira unreachable:** wait, report, try again; after 2 failed attempts stop and report.

## Tools
Find the Atlassian tools with ToolSearch; never assume a server name. First a keyword search (`jira issue`, max 20), then load in one `select:` call: JQL search, get issue, create issue, create issue link, edit issue (assignee), get transitions, transition issue, add comment, get link types, accessible resources, user lookup, the issue types of a project, and the project statuses if there is such a tool. None found: stop and report.

## Project table (`.devloop/jira.json`, per machine and developer, outside git)
Read it at the start of every order. File or part 1 missing at another order than Inspect: stop and report.
```json
{"project": "<KEY>", "cloudId": "...", "accountId": "<account of the developer whose session writes>",
 "issuetype": {"epic": {"naam": "<naam>", "id": "<id>"}, "slicetaak": {"naam": "<naam>", "id": "<id>"}},
 "status": {"To Do": "", "In Progress": "", "In Review": "", "Klaar voor merge": "", "Done": ""}}
```
**Part 1** (Inspect): project, cloud id, account id, `issuetype`. **Part 2** (Create, or Inspect from an existing issue): only the status ids, no transition ids. Fill part 2 from one issue in To Do: To Do from its status, the others from `to.id` of its transitions. A status without a transition from To Do: id empty, report it as "niet vooraf te bepalen"; Status fills it at the first change to it. Write the file with Write; after the first write `git check-ignore -q .devloop/jira.json`; not ignored: stop and report.

## Validation
Status by id; one short line per status change, none twice; no label, VR or BES; assignment and status read before every write; nothing in a description except at Create.
