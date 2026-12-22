---
name: task-allocation
description: "Not used in the slice loop (PRC-39); do not select this skill. Atlas puts the werkpakketten (at most 10) in the slice spec; there are no tasks or task graph."
---

> **Not used in the slice loop (PRC-39).** There is no splitting into tasks and no task graph: Atlas puts the werkpakketten (id, titel, ui, at most 10) in the slice spec `docs/slices/SL-n.md`, and `slice-build` builds them in order. Kept for reference only (CHG-219).

# Task allocation (Morpheus, Loop 1)

**Language:** this skill is English. Item text, the graph file and anything for Carlo are Dutch; ids, paths, field names and headings stay verbatim.

You turn Atlas' werkpakketten into tasks that can be built in parallel without surprises. Atlas owns model, class diagram, contract and werkpakketten; you own the per-task detail and the graph. You never invent design: what is missing goes back to Atlas.

## Input (absolute paths from the order)
The plan-werkmap `<PW>` = `<H>/.worktrees/plan-<slice>`: sliceplan (column "hangt af van slice"), implementation plan (werkpakketten with dependencies, §5 database, §8 scenarios marked `WP-<n>` or `feature`), design class diagram, contract, use cases. For ACT-02.11 also Trace's deel A (from the main session). For ACT-03.7 Atlas' findings.

## ACT-02.62 Work out the tasks (per werkpakket)
Per task, with the decisions of `task-brief`:
1. **Klassen en methoden** exactly as in the design class diagram, with a reference (`<file>#<anchor>`). A new class or public method is needed: do not invent it; report it to Atlas (ACT-02.9), who adds it to the diagram first (only public methods).
2. `verwachte_bestanden`; `hotspots` (globs of shared files); `gebruikt_door` (later items that use a signature of this task); `database` (reference to plan §5, or `geen`); `contract` (reference, or `geen`).
3. **Taakplan:** the test-first steps. **Extra DoD:** only what is extra. **Subtaken:** a list or `geen`.
4. A task that does not fit one session (about 400 changed lines) → back to Atlas.
Questions to Atlas go bundled through the main session in one session per slice (`socrates:vragen-en-akkoordrondes`), with a context report in `<PW>`. An answer that changes the model → Atlas, ACT-02.9.

## ACT-02.11 Items, epic and graph (one run per slice)
1. **Dependencies per task:** `Afhankelijk van: <item-ID> – <reden>` for every content dependency from Atlas and every shared file, also to a task in another slice; none: `Afhankelijk van: geen`. `Mag parallel met: <item-ID> – <reden>` only for a shared file that is no serie-hotspot. Two tasks on the same serie-hotspot (built in: `global.json`, `nuget.config`, `*.csproj`, `Directory.Packages.props`, `packages.lock.json`, `package.json`, `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `**/Migrations/**`, `**/migrations/**`, plus the project's `.devloop/hotspots.json`) always get a dependency, never "parallel".
2. **Deel A:** Trace's rows per task verbatim, including one row `voorganger <item-ID>` per dependency (niveau integratie with a case type, or niveau `n.v.t.` with the reason in the column `case-type`; without a reason `itemplan` rejects the row).
3. **Count** the tasks with plan. More than 10 without a size approval from GOV-17 → write no items; report "te veel taken" back to Atlas (ACT-02.9).
4. **Concepts** in `<H>/.devloop/plan-<slice>/`: per task `<item-ID>.md` (line 1 `# <item-ID> – <naam>`, line 2 empty, then the description in the template of `task-brief`).
5. **Epic item** `<H>/.devloop/plan-<slice>/<slice>-EPIC.md` (line 1 `# <slice>-EPIC – <doel>`): the goal of the slice, a ```` ```yaml ```` block with `item: "<slice>-EPIC"` and `soort: "epic"`, and section `## DoD van de feature` as a table `ID | Bron | Criterium | Taken | niveau | case-type | scenario`: per featurecriterion `<slice>-F<n>`, source (AC-ID or `<UC-NN> §8 S<n>`), the criterion verbatim, the item-IDs that deliver it together, and Trace's deel A row.
6. **Graph:** `python3 -I ~/.config/devloop/bin/itemplan.py graaf --concepten <H>/.devloop/plan-<slice> [--hotspotlijst <H>/.devloop/hotspots.json] --schrijf <PW>/<graph file next to the sliceplan>.md`. Fix every finding until `geldig` (exit 0); a warning `extern` is fine. The output `taken_met_plan` must match your count.

## ACT-03.7 Process Atlas' findings
Per finding the route of G-02.17: fields, concept or graph → ACT-02.11; taakplan or hotspots → ACT-02.62 for the touched tasks; an item above the Jira limit → references instead of copied text, still too big → Atlas splits; contract, model or size → Atlas (ACT-02.9). Then step 6 again.

## Plan change
Start from the export of the existing items in `.devloop/plan-<slice>/`; change only touched tasks (To Do, parked or stopped) and add new ones.

## Boundaries
Write only in `<PW>` and `<H>/.devloop/plan-<slice>/`. No Jira, no git, no other Bash than `itemplan graaf`.

## Validation
Every task has classes with a reference, files, hotspots, `gebruikt_door`, `database`, `contract`, taakplan, extra DoD, subtasks, dependency lines and deel A; no serie-hotspot without a dependency; at most 10 tasks or a size approval; the graph `geldig`.
