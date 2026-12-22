---
name: skill-router
description: "Analyses a task or question, selects all skills it needs and loads them fully before work starts. Use at the start of a development task, bugfix, refactor, review or design question, or when a backlog item names no skills. Quality over token saving: no maximum number of skills; a fitting skill is always loaded."
---

# Skill-router

Goal: before the work, decide **which skills** the task needs, **load them fully**, then start. Skills determine code quality, so never omit a fitting skill to save tokens.

## Step 1 — Is the choice already made?
Look in the task, backlog item or order for an explicit *Skills:* line or a named skill. If present, **load exactly those** and skip steps 2 and 3 (still check step 4). A planner knows the design; their choice outranks yours.

## Step 2 — Analyse the task
Answer briefly, for yourself:
1. **Kind of work:** build, bug, refactor, review, design/plan, document, deploy/release?
2. **What it touches:** auth/input/secrets, database or migration, endpoint or contract, UI, pipeline/CI, performance, logging, dependencies?
3. **How certain is the outcome:** fixed design (execute) or still open (design)?
4. **Stakes of an error:** low, or high (security, data, production)?

## Step 3 — Choose the skills
Choose per signal. Take only what the task really touches.

**Kind of work**
| Signal | Skill |
|---|---|
| Writing or changing code (always when building) | `test-driven-development` |
| Task touches multiple files | `incremental-implementation` |
| Test fails, build breaks, unexpected behaviour | `debugging-and-error-recovery` |
| Preserve behaviour, make code more readable | `code-simplification` |
| Replace or remove old API, system or schema | `deprecation-and-migration` |
| Commit, branch, PR, conflicts | `git-workflow-and-versioning` |
| Deploy (uitrollen), release, monitoring, rollback | `shipping-and-launch` |

**Subject**
| Signal | Skill |
|---|---|
| Auth, authorization, input, secrets, external services, personal data | `security-and-hardening` |
| Check endpoint, response, contract, module boundary | `api-and-interface-design` |
| Logging, metrics, traces, alerts | `observability-and-instrumentation` |
| Slow, N+1, load time, measurements | `performance-optimization` |
| UI, components, accessibility | `frontend-ui-engineering` |
| Check in a real browser, console, network | `browser-testing-with-devtools` |
| Pipeline, workflow, quality gates | `ci-cd-and-automation` |
| Record a decision, docs lag behind | `documentation-and-adrs` |
| Unknown framework or library, correctness matters | `source-driven-development` |

**Before building (only if the design is still open)**
| Signal | Skill |
|---|---|
| Vague wish or missing requirements | `interview-me`, then `spec-driven-development` |
| Split work into tasks | `planning-and-task-breakdown` |
| Develop or test an idea | `idea-refine` |
| High stakes and you want a decision challenged | `doubt-driven-development` |

**Project skills:** skills in `.claude/skills/` for testing, executing tasks, reviewing or the stack (e.g. `dotnet-test`, `implement-sprint-task`, `clerk-auth`) **take precedence** over the general variant.

## Step 4 — Check completeness
- **No maximum.** Every skill with a matching signal in step 3 is loaded. Six or ten skills: load six or ten.
- **Doubt = load.** A skill that might fit is loaded. One skill too many costs tokens; one too few costs quality.
- Walk the tables once more asking: *"Is there a signal I skipped?"* Watch security, tests, migrations and contracts, where an error costs most.
- Only **substantive** exceptions, never for tokens:
  - **Role:** an executing agent (like Neo) does not load plan, spec and interview skills when the design is already approved. A role boundary, not a saving.
  - **Independence:** the builder does not load review skills to approve their own work; a separate reviewer does that.
- **Escalation:** task touches auth, RLS, tenant isolation, a migration with existing data or a stubborn error: report that a heavier model (neo-diep, Opus high) or a reviewer is needed. Still load the skills.

## Step 5 — Load and report
1. Load **all** chosen skills with the Skill tool, **fully** and **before the first line of code**, in order of use. Only naming or summarising does not count: read the instructions and apply them.
2. Write one line: `Skills: <list> — reden: <short reason per skill>`.
3. Start the work. If the task changes along the way (a test fails unexpectedly, work suddenly touches auth), redo steps 2 to 4 and load what is added.
4. State in the delivery which skills you used and which you added later.

## Examples
- *"Voeg het endpoint toe voor facturen die op de tenant gefilterd worden."* → `test-driven-development`, `api-and-interface-design` (check against contract), `security-and-hardening`. Tenant isolation: report escalation.
- *"Hernoem `Invoice` naar `SalesInvoice` in alle bestanden."* → no skill needed, mechanical (neo-licht). Only devise a check command.
- *"Test X faalt na de laatste merge."* → `debugging-and-error-recovery`, `test-driven-development`.
- *"Maak een migratie die een kolom hernoemt in productie."* → `deprecation-and-migration`, `security-and-hardening`, `test-driven-development`; escalation to neo-diep.
- *"Bouw het dashboard-scherm."* → `frontend-ui-engineering`, `test-driven-development`, `browser-testing-with-devtools`.
