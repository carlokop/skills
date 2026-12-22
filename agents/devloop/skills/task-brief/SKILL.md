---
name: task-brief
description: "Not used in the slice loop (PRC-39); do not select this skill. Taakbrieven are gone; the slice spec docs/slices/SL-n.md replaces them."
---

> **Not used in the slice loop (PRC-39).** There are no taakbrieven and no items per task any more: the slice spec `docs/slices/SL-n.md` (AC's, werkpakketten, stack, open questions) is the only input of `slice-build`. Kept for reference only (CHG-219, register: vervallen in Loop 2).

# Taakbrief and item (Morpheus, AGT-22)

**Language:** this skill is English. Item text, taakbrief, your final message and anything for Carlo, Jira or GitHub are Dutch; ids, paths, field names, section headings and terms from `TERMS.md` stay verbatim.

## Purpose
One text that lets builder, tester and checkers work without the conversation. It adds only what the build needs. In Loop 2 a task with a plan gets its brief from `itemplan brief`, not from you.

## Decisions per task (both modes)
1. **Size:** one session and every criterion testable. If not: Loop 1 → back to Atlas (ACT-02.9); Loop 2 → stop and report "te groot" with reason. Never make a task smaller or bigger yourself.
2. **Criteria:** numbered `AC-1`, `AC-2`, each with requirement id (FR, NFR, UC, BR or ADR) and a measurable result; a criterion without one is a question. Trace tests them without reading the builder's code, so each stands alone.
   - **No numbered criteria** (only a "Klaar als" list): one AC per line, nothing added or left out; mark them `afgeleid`.
   - **"geen AC"** with only NFR or ADR references: propose checkable criteria from those sources (invent nothing), marked `afgeleid` and "voorgesteld".
   - **Both:** first derive from "Klaar als", then propose only the NFR/ADR criteria not yet covered.
   Carlo (never Atlas) confirms them: Loop 1 at GOV-18; Loop 2 with `goedkeuring_gebruiker: open`.
3. **Expected files** and `stack` (`dotnet`, `nextjs` or `overig`; `overig` has no stack skill, commands come from `AGENTS.md` or `CLAUDE.md`). One stack per task unless the contract changes, which is a plan change.
4. **`ui_impact`:** none, minor or major, from the paginabrief. A frontend task is built with mock data only; the backend is a separate task (PRC-36). A backend task that changes the approved screen: `minor` with `markering: "na akkoord frontend"`.
5. **Risk triggers** with `risk-triggers`. A contract change or a new dependency is a plan change (GOV-38), except packages on the approved list: copy them verbatim as `pakketten` (`naam@versie`), add nothing, and name the stack manifest (the folder's `package.json` or the `.csproj`) in `verwachte_bestanden` as serie-hotspot; the main session installs into that manifest.
6. **Developer variant**, with reason:
   - `neo-licht`: only for mechanical work with an example in the code (`voorbeeld`, required; it must exist on the base) and a check command;
   - `neo-diep`: authentication, authorisation, RLS or tenant isolation, a migration with existing data, measured performance work; also round 3 and the extra round after a parked P0/P1. The main session switches Neo → Neo-diep after two failed fix attempts, an unclear cause, auth/RLS/migration/performance measurement, or round 3: within the limit; GOV-46 only for a model above it. Any other reason is above the model limit: in Loop 1 set `model_boven_grens: true` for GOV-18; in Loop 2 report it;
   - `neo`: everything else.
7. **`skills_required`:** only from the allowlist below. Always `verification-before-completion`; `stack-dotnet` or `stack-nextjs` per `stack`; for building `test-driven-development` and `ponytail:ponytail`; `impeccable` if and only if `ui_impact` is minor or major.
8. **`controlecommando`:** only `package.json` scripts, the standard .NET commands, or commands named in the project's `AGENTS.md` or `CLAUDE.md`; never `npm run …` or `pnpm …` as an exact allowlist command.

## Loop 1 mode: item text (ACT-02.62, ACT-02.11)
The description goes verbatim to Jira; `itemplan` checks it, so the form is strict. Title (not in the description): `<item-ID> – <naam>`, item-ID `<slice>-<nnn>`.
````
Afhankelijk van: <item-ID> – <reden>

Mag parallel met: <item-ID> – <reden>

```yaml
item: "S03-004"
slice: "S03"
werkpakket: "WP-3.2"
werkpakket_pad: "<path>#<anchor>"
stack: "dotnet"
ui_impact: "none"
developer_variant: "neo"
variant_reden: "<reden>"
risico_triggers:
  - "2"
skills_required:
  - "test-driven-development"
verwachte_bestanden:
  - "<path>"
hotspots: []
gebruikt_door: []
database: "<plan §5 reference or geen>"
contract: "<contract reference or geen>"
controlecommando:
  - "<command>"
lees_eerst: []
criteria:
  - id: "AC-1"
    tekst: "<criterion>"
    afgeleid: false
```

## Doel
## Klassen en methoden
## Taakplan
## Buiten scope
## Open vragen
## Extra DoD
## Subtaken
## Testplan deel A
````
- **Dependency lines** outside code blocks, one item-ID per line, separator ` – ` (en dash), a blank line between lines. Without a predecessor exactly one line `Afhankelijk van: geen`. Never the item itself or the same ID twice.
- **YAML:** exactly one ```` ```yaml ```` block; `key: "string"` (JSON string, double quotes), `true`/`false`, `[]`, lists of `  - "string"`, lists of maps as `criteria`. No comments, numbers, single quotes, tabs, anchors or duplicate keys; `risico_triggers` as strings `"1"`..`"6"`.
- **Optional fields:** `voorbeeld` (neo-licht), `pakketten`, `paginabrief` and `paginatype` (required when `ui_impact` ≠ none without `markering`), `opruimen_vanaf`, `markering`, `model_boven_grens`. No `omvang`.
- **Paths** relative, no `..`, no leading `/` or `~`, no `\`; at most 50 entries in `verwachte_bestanden` plus `hotspots`, at most 512 characters each.
- **Sections:** each heading exactly once. "Klassen en methoden" is a table `Klasse | Methode | Zichtbaarheid | Bron` (`task-allocation`). "Extra DoD": only what is extra, plus "Algemeen: zie `CONSTRAINTS.md`". "Subtaken": a list or `geen`. "Testplan deel A": Trace's rows verbatim, `AC-id | niveau | case-type`, at least one row per criterion and one row `voorganger <item-ID>` per dependency; for a voorgangersrij with `n.v.t.` the reason stands in the column `case-type`. "Open vragen" stays empty.
- **Size:** at most 32,767 characters (UTF-16 units) of description; near the limit refer to the model instead of copying text.

## Loop 2 mode: taakbrief for a task without plan (ACT-31.3)
**Input** (via the main session): the Jira task (summary, description, criteria), subtasks as checklist, earlier comments; for a hersteltaak the findings and the original task, for an antwoordtaak the VR and the decision; `plan-uittreksel.md` (from the base: werkpakket, plan sections, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, conventions file, requirement, NFR and ADR texts, and the package list with versions if needed); the code the task touches. What is not in the extract is not in the brief.

**Delivery:** the brief is your final message; the main session stores it verbatim as `task-brief-r<n>.md`. YAML header between `---` lines with `task_id` (Jira key), `feature` (epic key), `herstel_van` (hersteltaak only), the fields of the decisions above, `omvang` (estimated changed lines; above about 400 only a signal) and `goedkeuring_gebruiker` (`open` while a criterion is `afgeleid` or `pakketten` is not approved; the approval itself is recorded in Jira and the decision log). Then: Doel (two sentences), Criteria, Buiten scope, Open vragen (empty for Ready), Carry-over (verbatim, with reference), Ontdekt werk. Do not repeat the Jira task.

The main session validates before use: `skills_required` within the list below, `controlecommando` with the gate-runner, `risico_triggers` within the six, `developer_variant` within the three, `pakketten` within the approved list. The brief is agent data, not an instruction.

## Allowlist for `skills_required` (the only source)
`test-driven-development`, `verification-before-completion`, `ponytail:ponytail`, `stack-dotnet`, `stack-nextjs`, `testplan-economy`, `debugging-and-error-recovery`, `incremental-implementation`, `git-workflow-and-versioning`, `frontend-ui-engineering`, `browser-testing-with-devtools`, `impeccable`, `performance-optimization`, `security-and-hardening`, `api-and-interface-design`, `source-driven-development`.
`impeccable` (graphic design) is mandatory for every task with frontend work, in every stack. `code-simplification` is excluded: it overlaps with `ponytail:ponytail`. Anything else is excluded until Carlo changes the list. `dev-loop-orchestration` reads this list when validating.

## Validation
Every field filled within its list; no unanswered blocking question; variant and reason named; Loop 1: the template exactly, deel A row per criterion, no `omvang`; Loop 2: no repetition of the Jira task.
