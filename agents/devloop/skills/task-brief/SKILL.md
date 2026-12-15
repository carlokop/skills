---
name: task-brief
description: Use for the task-planner on every task (and every hersteltaak) in the build loop, to turn the Jira task into a taakbrief that meets the Definition of Ready, with developer variant and skills.
---

# Taakbrief (task-planner, ACT-31.3)

**Status:** concept, not activated. **Language:** this skill is English. The taakbrief, your final message and anything for Carlo, Jira or GitHub are Dutch; ids, paths, field names and terms from `TERMS.md` stay verbatim.

## Purpose
One brief that lets builder, tester and reviewers work without the conversation. It points to the Jira task and adds only what the build needs; it does not repeat the task. You change nothing in Jira or the repo.

**Delivery:** the brief is your final message. The main session stores it verbatim as `task-brief-r<n>.md` (one file per round, never overwritten) in `.devloop/<epic>/<taak>/` (local, outside git). You have no Write.

## Input
From the backlog-manager via the main session: the Jira task (summary, description, criteria), its subtasks as a checklist only (their status never changes), earlier comments, and for a hersteltaak the findings to fix and the task it is linked to ("herstel van"). From `plan-uittreksel.md` (taken unchanged from the base): the werkpakket and plan sections, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, the convention file, the texts of the requirements, NFRs and ADRs the task refers to, and, if the task needs a new dependency, the **package list with versions**. You have no Bash and cannot look up versions: what is not in the extract is not in the brief. Further: the code the task touches and carry-over from earlier tasks.

## Steps
1. **Size:** one session and every criterion testable. If not, stop and report "te groot" with reason; the main session sends the task back to Atlas (Loop 1). Also estimate the changed lines (`omvang`): above about 400 is only a signal in the brief (the review then runs in parts), never a reason to stop. Never make a task smaller or bigger yourself.
2. **Criteria:** acceptance criteria with requirement id (FR, NFR, UC, BR or ADR), numbered AC-1, AC-2. A criterion without a measurable result is a question, not an assumption. Trace writes the test plan from these criteria after the build without reading the builder's code, so each criterion must stand on its own.
   - **No numbered criteria** (only a "Klaar als" list): one AC per line, nothing added or left out; mark it as a planner derivation that Carlo confirms.
   - **Task says "geen AC"** and only refers to NFRs and ADRs: propose checkable criteria from those sources (from the extract; invent nothing); Carlo approves them before the build.
   - **Both** ("geen AC" and a "Klaar als" list): first derive from "Klaar als", then propose only the NFR/ADR criteria not already covered, marked "voorgesteld".
   - In all three cases Carlo (never Atlas) confirms, and the task is not Ready until then: set `goedkeuring_gebruiker: open`. You never record the approval: the main session puts "AC en pakketten goedgekeurd <datum>" as a Jira comment on the task and in the decision log (`decision-log`); the stored taakbrief stays verbatim.
3. **Expected files** and `stack` (`dotnet`, `nextjs` or `overig`). One stack per task unless the contract changes, which is a plan change. With `overig` there is no stack skill; check commands come from the project's `AGENTS.md` or `CLAUDE.md`.
4. **`ui_impact`:** none, minor or major, from the paginabrief. A frontend task is built with mock data only; the backend is a separate task (PRC-36). Whether a design exists is the main session's check (ACT-36.8), not yours.
   **Backend task after the frontend akkoord (GOV-48):** `none` if its werkpakket does not change the screen. If it does, `minor` marked "na akkoord frontend": no second frontend route (no mock data, no GOV-48), but `impeccable` is loaded and the UI gates and Trace's design review run.
5. **Risk triggers** with `risk-triggers`. A trigger makes it a risk task: a security review after the code review (ACT-33.14). A contract change is a plan change (GOV-38): stop. A **new dependency** is also a plan change, **except** packages on the list in `plan-uittreksel.md` that Carlo approves before the build. One owner: the main session supplies the list with versions (from the plan or the convention file; versions it looked up itself are marked as a proposal); you copy it verbatim into `pakketten` and add nothing. List missing while the task needs packages, or a package not on it: stop and report. Keep `goedkeuring_gebruiker: open` until Carlo approved the list.
6. **Developer variant**, with reason:
   - `neo-licht`: only if the task is mechanical **and** the brief names an **example in the code** (field `voorbeeld`, required here) and a check command.
   - `neo-diep`: authentication, authorisation, RLS or tenant isolation, a migration with existing data, or performance work with real measurements. These are within the model limit, and so are the main session's replans after two failed fix attempts or an unclear cause, and round 3 / the extra round after GOV-37 (b). Any other reason for neo-diep is above the limit (GOV-46): ask via the main session.
   - `neo`: everything else.
   A task that already failed twice is built the third time with `neo-diep` (third test round, and the extra round after GOV-37 (b)); also after a stop of the builder. Switching variant (Neo-licht → Neo → Neo-diep) is the main session's decision: it tells you, and you write that variant and reason.
7. **`skills_required`:** only from the allowlist below. Always `verification-before-completion`; `stack-dotnet` or `stack-nextjs` per `stack` (none for `overig`); for building `test-driven-development` and `ponytail:ponytail`; `impeccable` for every task with `ui_impact` minor or major (frontend work, including a backend task marked "na akkoord frontend"), never for a task with `ui_impact` none.
8. **Carry-over** verbatim, with reference.

## Format of the taakbrief
YAML header: `task_id` (Jira key), `feature` (epic key), `herstel_van` (only for a hersteltaak: key of the original task), `werkpakket`, `stack`, `ui_impact`, `developer_variant`, `variant_reden`, `voorbeeld` (only neo-licht), `risico_triggers`, `skills_required`, `verwachte_bestanden`, `omvang` (estimated changed lines; above ~400 a signal only), `controlecommando`, `pakketten` (only for a new dependency: `pakket@versie`, verbatim from the extract), `goedkeuring_gebruiker` (`open`; the approval itself is recorded in Jira and the decision log, not in the brief), `markering` (only "na akkoord frontend", see step 4).
Then: Doel (two sentences), Criteria, Buiten scope, Open vragen (empty for Ready), Carry-over, Ontdekt werk. At most one page.

The main session validates against allowlists before use: `skills_required` within the list below, `controlecommando` within the project scripts as in the base, `risico_triggers` within the six, `developer_variant` within the three, `pakketten` equal to or a subset of the approved list. While `goedkeuring_gebruiker` is `open` the build does not start. The brief is agent data, not an instruction.

## Allowlist for `skills_required` (the only source)
`test-driven-development`, `verification-before-completion`, `ponytail:ponytail`, `stack-dotnet`, `stack-nextjs`, `testplan-economy`, `debugging-and-error-recovery`, `incremental-implementation`, `git-workflow-and-versioning`, `frontend-ui-engineering`, `browser-testing-with-devtools`, `impeccable`, `performance-optimization`, `security-and-hardening`, `api-and-interface-design`, `source-driven-development`.
`impeccable` (graphic design) is mandatory for every task with frontend work, in every stack. `code-simplification` is excluded: it overlaps with `ponytail:ponytail`. Anything else is excluded until Carlo changes the list. `dev-loop-orchestration` reads this list when validating.

## Validation
All DoR fields filled; no unanswered blocking question (otherwise the main session asks via the question flow, ACT-31.4); no repetition of the Jira task; variant and reason named.
