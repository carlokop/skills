---
name: architect-implementation-plan
description: Makes the implementatieplan with werkpakketten per slice, on the caller's order, and checks Morpheus' item concepts against model, class diagram, contract and werkpakketten. Also use when a developer asks for a plan for a component or use case not yet worked out. Reasons how the work fits the existing design and adjusts models if needed (with consultation). Requirements and use cases come from the approved documents.
---

# Architect: implementation plan for a new or not-yet-worked-out use case

> Paths in this skill are defaults. If the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. If the opdracht names a plan-werkmap, all paths are relative to that folder (absolute path from the opdracht); write nothing in the main worktree.

Done per slice, after the bouwcontract, on the caller's order. In the build phase a developer agent (or the user) may also ask for a plan, for work whose design does not exist or does not fit. The plan decides **how it fits the architecture**, adjusts the models if needed and delivers a plan a developer can build from without making architecture choices. **What** the system must do (requirements, use cases, business rules, acceptance criteria) is fixed in the approved documents and is not decided here.

Output to the user is in Dutch: short and clear to the user; concrete and complete to developers.

## Language and naming (mandatory)
- **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and the titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
- Use language/framework conventions: `PascalCase` classes, `camelCase` methods, `snake_case` tables and columns (plural for tables), English namespaces.
- **Dutch stays for the conversation with the user** and for running text in replies and documents. On first use of an English domain term, explain its Dutch meaning in `GLOSSARY.md` in the project root (format of skill `domain-modeling`: term, short definition, `_Avoid_`, plus an extra line `_NL_:` with the Dutch term), then use that same English term everywhere.
- Before running the script and before every approval moment, check no Dutch identifier or label is in a model.

## When to use
- The caller asks per slice for the implementatieplan, or on behalf of a developer: "Wat is het ontwerp voor <use case/onderdeel>?"
- Work is assigned for which no sequence diagram or classes exist.
- A requested change forces a different design (new class, table, integration).

Not for: an entirely new system (first `requirements-analysis`, then `architect-architecture-choice`), or work fully inside an existing approved design (then only refer to the existing models).

## Steps

### 1. Understand the question and current state
1. Read the caller's opdracht and context fully: goal, who asks, what is already thought out?
2. Read `docs/architecture/`: `STATUS.md`, `requirements.md`, `use-cases.md`, `business-rules.md`, `architecture.md`, `domain-model.md`, `sequences.md`, `class-diagram.md`, `design-notes.md`, `database.md`, `database-notes.md`, `GLOSSARY.md` (project root), `docs/adr/`, plus earlier plans in `implementation-plans/`.
3. Read the **real code** in the affected area: the design may lag behind what is built. If code deviates from the model, note it; code is then the factual state and the model must be updated or the code corrected (present the choice).
4. Determine: is this a **new use case**, an **extension of an existing one**, or a **change** of behaviour? Does it need a requirement that does not yet exist? Then whoever manages requirements (business analyst, Socrates) must establish it first: put a request to Socrates in your final message with skill `overdracht` (what was asked, which requirements or use cases it touches, what you already know), stop and return your final message; the caller resumes you when the new or changed requirement and use case are approved (skill `requirements-clarification`, section B). Write no requirements or use cases yourself.

### 2. Consult where needed (limited)
If desired behaviour is unclear, do not decide it yourself.
- **Behaviour, requirements, business rules, acceptance criteria:** put the question as a request to Socrates (who manages requirements) in your final message (skill `overdracht`). He answers from the approved document or asks the user.
- **Technical facts** (what the code does now): look it up in the code; if that fails, a question in your final message that the caller asks the developer.
- **Technical choices with trade-offs:** put targeted questions to the user as open questions in your final message, **numbered, each with your recommended answer**.

Ask nothing you can get from documents and code. Put the questions in your final message, stop and return it (status "wacht op antwoorden"); the caller resumes you with the answers.

### 3. Check the use case
The use case (with acceptance criteria and business rules) comes from the approved documents, in the same form as in `use-cases.md`, with its own UC number and references to requirements (FR-/NFR-IDs). If it is missing or incomplete, go back to step 1.4. Use `domain-modeling` for terms: new concepts go in `GLOSSARY.md`, sharpen clashing or vague terms.

### 4. Adjust the design — smallest change that holds
Per model use the matching sub-skill; they hold the rules, JSON schema and script. **The sub-skills' own approval moments do not apply here**: for this plan only the consultation of step 5 (and approval there, if needed) applies.

Reason in this order and always choose the simplest solution respecting the existing architecture:

1. **Does the existing design fit?** Use existing classes, services and extension points (e.g. a new implementation of an existing interface) before adding new concepts.
2. **Domain model** (`uml-domain-modelling`): does the use case contain concepts, attributes or relations that do not exist yet? Adjust `model/domain-model.json`.
3. **Sequence diagram** (`uml-sequence-diagrams`): make one for this use case (main scenario + most important alternatives) in `model/sequences.json`. Check GRASP distribution: thin controller, logic in service/domain object, dependencies via interfaces.
4. **Class diagram** (`uml-class-diagram`): add classes or methods and follow the framework and existing namespaces. After this plan the diagram is complete for the slice: every class and public method a werkpakket needs is in it. Use design patterns only for concrete variation. Add an interface only if a second variant is expected or it is a system boundary. Check you create no cyclic dependencies between namespaces.
5. **Database** (`architect-database`): choose the smallest schema change (new table or column, index). Consider: migration order, existing data, defaults for existing rows, zero-downtime (add first, then use, then clean up), indexes for new queries. Adjust `model/database.json`.
6. Regenerate files with the script of the sub-skill (each describes command and schema). Never edit generated files by hand.
7. Regenerate the updated pages with `ontwerppagina` and give the paths, with those of the `.md` files, in your final message; the caller publishes a page as Claude artifact if the user wants or the project prescribes it.
8. Record a decision as ADR in `docs/adr/` **only if** it is hard to reverse, surprising without context and a real trade-off (criteria of `domain-modeling`).

### 4b. Check for breaking changes (mandatory, for every plan)
A change is **breaking** if existing code, data, users or integrations can stop working or work differently. Assess every change from step 4 (domain, sequences, classes, database) against the list below, and record the result in section "Breaking changes" of the plan, even if the answer is "geen" (with the checks you did).

**1. Find the consumers.** Consult the real code, not only the models: grep for every class, method, route, table, column, event, job name and configuration key you change. Look in: source, tests, routes and API specs, migrations, seeders, frontend, configuration and `.env` examples, documentation, and open and running work of others (branches, tasks) touching the same area. Note who or what uses each change. If you cannot find the consumers, treat the change as possibly breaking.

**2. Checklist.**
| Gebied | Breaking als je… |
|---|---|
| HTTP/API | remove, rename, make required or change type/meaning of a route, method, parameter, field, status code or error format; tighten authorisation; change pagination, sorting or defaults |
| Database | remove or rename a table/column; change type, length, precision or nullability; add a NOT NULL, unique, check or foreign key to existing data; change or remove a default or enum value; change keys or timezone/storage format; remove an index queries rely on |
| Klassen en contracten | change or remove a public method, constructor or interface (signature, return type, exceptions, argument order); change behaviour of an existing method; move a class or change namespace; add a new required method to an interface (breaks all implementations) |
| Asynchroon | change payload, name or order of an event, job, message or queue while old messages are still queued or in flight; change listener/handler behaviour |
| Opgeslagen vorm | serialised objects, cache keys, sessions, files or JSON columns written by older code become unreadable |
| Configuratie | an environment variable, configuration key, feature flag or default changes or becomes required |
| Externe koppelingen | a webhook, API call to or from third parties, file format or authentication changes; an external party cannot change at the same time |
| Gedrag en regels | a business rule, calculation, status transition, validation or notification changes for existing users or data |
| Werk in uitvoering | other agents or branches build or test on the existing form |
| Niet-functioneel | performance, security or availability noticeably worsen |

**3. Classify each change** as `non-breaking`, `mogelijk breaking` (consumer unknown or behaviour uncertain) or `breaking`. Per breaking change note: what changes, who or what it affects, how severe (data loss, outage, error message, cosmetic only), and whether the consumer is inside or outside our control.

**4. Take action, in this order of preference:**
1. **Avoid it.** Choose a design that does not break:
   - *Additive:* add a new field/column/method instead of changing; new fields optional with default.
   - *Expand → migrate → contract:* first add the new structure (expand), then move data and consumers (migrate), remove the old only in a later release (contract). For database columns: new column, dual write, backfill, switch reads, drop old column later.
   - *Versioning:* new API version or route beside the old; new version of an event/payload beside the old.
   - *Adapter or compatibility layer:* old interface stays and delegates to the new; mark deprecated with end date.
   - *Feature flag* or phased rollout where behaviour changes.
2. **Limit it.** If it cannot be avoided, design the migration path: rollout order, who changes what when, transition period with both forms, backfill/data migration, rollback, and coordination with external parties.
3. **Accept it deliberately.** Only with the user's explicit approval (step 5), with a justified reason why avoiding is impossible or not worth it.

**5. Process the action in the plan and design:**
- Section "Breaking changes" in the plan (see template): change, consumers, classification, chosen approach, migration path, rollback.
- **Separate werkpakketten** in section 7 for: converting each consumer, the data migration/backfill, the compatibility layer, and the later cleanup (contract step, with trigger or date). The cleanup is a werkpakket with a condition. You create no tasks or backlog items.
- **Acceptance criteria and tests**: a contract or regression test fixing the old behaviour during the transition; a test that old data and old clients keep working; a migration test both ways on a copy of realistic data.
- An **ADR** in `docs/adr/` if a breaking change is accepted or a deprecation policy is chosen (fits the three criteria of `domain-modeling`).
- Mark in the models (`description` of the class or table) what is deprecated and until when. Adjust `STATUS.md`.
- Name in your final message the **affected developers and agents**, with what changes and what they must do; the caller informs them.

### 5. Decide whether consultation with the user is needed
**Present the design to the user before releasing the plan** when any of these is true:
- there is a **breaking change** or a **possibly breaking change** you cannot remove (step 4b). Always present then, even if the change seems small,
- an earlier approved model is changed **incompatibly** (classes or tables change meaning, disappear or get other relations),
- there is a **new external dependency, service or technology**,
- the change noticeably touches **security, privacy, cost or performance**. If the attack surface changes, also state a threat model is needed,
- the behaviour of the use case is not unambiguous (then first via step 2),
- the change is large (more than about 3 days of work or more than one module).

Then write a short, scannable final message: what the developer asked, your proposal in 5 lines, which models change (with links), **which breaking changes there are, who they affect and how you avoid or absorb them (including migration path and cleanup moment)**, alternatives and why you choose this, risks, and put the choices as open questions: numbered, one sentence per question, advice and consequence on no; at most one screen (`vragen-en-akkoordrondes`). The caller presents them to the user; approval of all questions is the approval. Stop and return your final message (status "wacht op antwoorden").

Every change of an approved document goes through open questions about the changed choices (that document's approval). There is no exception for small changes and nothing is reported afterwards. If one of the above conditions holds, the design per slice and the plan are part of the akkoord op het bouwcontract per slice and you name the condition there; there is no separate approval any more.

### 6. Write the implementation plan
Write `docs/architecture/implementation-plans/<UC-nummer>-<korte-naam>.md` and give the path in your final message. The plan must be concrete enough for a developer to execute without making design choices, but without writing the code.

```markdown
# Implementatieplan – UC-NN <naam>
Aangevraagd door: <wie> · Datum: <datum> · Status: Ter goedkeuring | Goedgekeurd | In uitvoering

## 1. Doel en context
What must happen and why (2 to 5 lines). Gedekte eisen: FR-…, NFR-…. Acceptatiecriteria: AC-…. Bedrijfsregels: BR-….

## 2. Wat verandert in het ontwerp
| Model | Wijziging | Link |
Domeinmodel · sequentiediagram · klassendiagram · database. Per change state whether new, extended or adjusted.

## 3. Breaking changes
Result of the check (step 4b): which consumers were checked and how (search terms, files), and per change:
| Wijziging | Afnemers | Classificatie | Aanpak (vermijden / beperken / geaccepteerd) | Migratiepad en rollback | Opruimmoment |
No breaking changes? Write that explicitly, with what you checked.
Goedkeuring van de gebruiker: n.v.t. | gevraagd op <datum> | akkoord <datum>.

## 4. Uitwerking per laag
Per layer/namespace: classes to create or change with path, responsibility, public methods (signature), and the patterns/interfaces to use.
- Controller / request-validatie
- Service(s) / use-case-klassen
- Domeinobjecten / entiteiten / value objects
- Repositories / providers / adapters
- Events, listeners, jobs
- Policies / autorisatie
- Configuratie, routes
- Frontend/UI (indien aan de orde)

## 5. Database
List of items, each with `WP: <WP-ID's of slice>`: migrations in order (table/column, type, null, default, index, FK + delete behaviour), seed or reference data, data migration of existing rows, rollback. `slice` only for an item that builds no werkpakket; a data migration always names WP-IDs.

## 6. Foutafhandeling en randgevallen
List of items, each with `WP: <WP-ID's of slice>`: which errors, how handled, which HTTP status codes/messages, concurrency, idempotency, validation rules. Concurrent access and an external integration always name WP-IDs, never only `slice`. Number the werkpakketten in §7 first, then the items.

## 7. Volgorde en werkpakketten
Numbered werkpakketten (WP-1, WP-2, …) in execution order, at most 10 per slice. Morpheus works out each werkpakket into a task. Per werkpakket:
- **ID en titel** (verb first), **doel** in one sentence
- **Aanpak** (mandatory): `standaard` or `oordeel`, for `oordeel` with **Reden**: the point from the criterion below and the plan field where it shows. Same column names as in the slice-spec (`slice-spec`)
- **Klassen of modules:** as name with reference to the class diagram, componentontwerp or contract. Files and hotspots are decided by Morpheus
- **Afhankelijk van:** werkpakket ID(s), each with the substantive reason (e.g. "gebruikt `OrderRepository` uit WP-2"); a predecessor in another slice with slice and WP-ID
- **Omvang:** estimated changed lines, counted like Sentinel (`git diff --numstat` with Sentinel's exclusions; tests, migrations, documentation and generated code count; for P1 not the configuration and content in the CMS database). No guideline in lines per werkpakket: keep a werkpakket so large that the builder (Neo) can build it in one go
- **Klaar als (acceptatiecriteria):** verifiable, e.g. "POST /x met geldige data geeft 201 en een rij in `y`". Name the AC-IDs of the use case.
- **Pagina** (frontend package only): paginabrief and paginatype
- **Tests:** which (unit, feature, integration) and which cases
- **Compatibiliteit:** does this package touch a breaking change (see section 3)? If so: which consumer, which transition rule, and which test proves old clients/data keep working
- **Opruimen vanaf** (cleanup package after a breaking change only): the trigger or date from section 3
Werkpakketten are small enough to finish in one session and run in parallel where dependencies allow.
Per screen with backend work two werkpakketten: a frontend package that builds the screen with mock data (with paginabrief and paginatype), and a backend package that depends on it. Backend work is the work behind the OpenAPI part of the contract: for P2 and P3 API routes or server actions, services, data access, database and migrations, authorisation and integrations; for P1 only own endpoints or plugin code, integrations and the API of a headless CMS. A screen without backend work, and for P1 template, blocks and content model without an OpenAPI part, is one frontend package. A backend package for more screens depends on all their frontend packages; backend work without a screen is its own package without that dependency. The mock data follow the contract and sit behind the same call as the real data.
**Criterium aanpak.** `oordeel` if at least one point holds, otherwise `standaard`:
| # | Punt | Te zien in het plan |
| --- | --- | --- |
| 1 | authenticatie, autorisatie, RLS of tenant-isolatie | Klassen of modules, Klaar als |
| 2 | databasemigratie met bestaande data | item in §5 with a data migration of existing rows and the WP-ID of this werkpakket |
| 3 | prestaties met echte metingen | Klaar als noemt een gemeten grens |
| 4 | gelijktijdige toegang tot dezelfde gegevens (concurrency, vergrendeling) | Klaar als, or an item in §6 with the WP-ID |
| 5 | foutafhandeling bij een extern systeem (aanroep, webhook, bestand of queue: the werkpakket decides itself what happens on time-out, error or retry) | Klassen of modules, Klaar als, or an item in §6 with the WP-ID |
| 6 | samenkomen: Afhankelijk van noemt two or more werkpakketten (the frontend packages of the screens this backend package serves do not count) | Afhankelijk van |
Ordinary input validation of the own API is `standaard`. The criterion leaves no choice: do not report `oordeel` werkpakketten as an open question; the merge of the spec-PR is the approval of the aanpak.
**Groottegrens:** at most 10 werkpakketten per slice. This limit stays until the first real slice with slice-build shows how long a run takes. There is no line limit for the slice.

## 8. Testplan
Per use case: how it is tested as a whole (scenarios from the use case, failure cases, non-functional requirements such as performance), plus the contract and regression tests and the migration test (both ways) from the breaking-change approach. Each scenario gets a number `S<n>` and a marking: `WP-<n>` (tested in that werkpakket's task) or `feature` (testable only after more tasks).

## 9. Risico's en open punten
## 10. Definition of done
The definition of done is in `CONSTRAINTS.md`. Specific for this plan: code follows the classes in the design (names, namespaces, responsibilities), migrations run both ways, and all named breaking changes are handled as in section 3 (consumers converted, compatibility tests green, cleanup package included), and no deviation from the model without consultation.
```

### 7. Handover to the caller
- The plan consists of **werkpakketten**, not tasks. You create no tasks or backlog items.
- **Slice too large:** more than 10 werkpakketten: stop and report "slice te groot" in your final message, with a proposal to split the slice (`architect-vertical-slices`). After the akkoord op het sliceplan (split), update the design per slice and the bouwcontract (ACT-02.7 and 02.8), before the akkoord op het bouwcontract (GOV-06); after 2 rounds without a fitting slice it goes to the user as escalation (GOV-08). "Toch bouwen" no longer exists.
- **Column "hangt af van slice":** check it in the sliceplan for this slice. If it no longer holds, report it in your final message; the updated sliceplan goes through the akkoord op het sliceplan.
- Describe each werkpakket self-contained, with dependencies and AC references. A frontend package refers to a paginabrief and a paginatype.
- Put in your final message: summary, paths to plan and changed models, and the list of werkpakketten.
- Return your final message with the status (klaar or wacht op antwoorden).

### 8. During and after the build
- If a developer asks for help or is stuck on a design choice: answer in your final message, adjust the plan or models if the design proves wrong, and document it. If the question concerns the intent of a requirement, refer the developer to whoever manages the requirements.
- If the code ends up **different** from the model, decide together with the user: correct the code or update the model. Never leave deviations silently; update `STATUS.md` and the models so the design matches reality.

## Pitfalls
- Proposing a large redesign for a small need. Always start from what exists.
- A plan without acceptance criteria or order: developers must guess.
- Adjusting models without informing the user when something incompatible changes.
- Writing a plan without reading the current code.
- Writing or changing requirements, use cases or business rules yourself instead of having them established via a request to Socrates.
- Searching for consumers only in the models: breaking changes are often in code, queues, configuration and others' work.
- Renaming or removing a column, route or method in one step. Use expand → migrate → contract.
- Forgetting the cleanup task: a compatibility layer without end date becomes permanent debt.

## Slices, werkpakketten and approval

Takes precedence over steps above that say otherwise.

- **Trigger:** an opdracht from the caller for a slice, or on behalf of a developer or the user. Output: **werkpakketten** with dependencies and AC references, no tasks. Creating tasks or backlog items is not part of this skill.
- **Design per slice.** A step within the global design, per profile (`architectuurprofielen`): P1 templates, blocks and configuration of the slice (`architect-cms-configuratie`); P2 components, routes and the sequences of new flows (`architect-componentontwerp`); P3 modules, components, interfaces and where needed sequence and class diagram (`uml-sequence-diagrams`, `uml-class-diagram`). Input also includes the paginabrieven and designs. The bouwcontract (`architect-api-contracts`) follows the design per slice. If the slice touches the global design or the profile, stop and report in your final message that the global design or profile must be updated first, with the design decision.
- **Conditional approval.** Step 5 refers to the akkoord op het bouwcontract per slice. If a condition holds (breaking change, incompatible change, new dependency, consequences for security, privacy, cost or performance, unclear behaviour, large change), design per slice and plan are part of that akkoord and you name the condition.
- **Check Morpheus' concepts**, always before the akkoord op het backlog. Read the item concepts and the item of the whole slice (`<slice>-EPIC`) in `.devloop/plan-<slice>/` (absolute path from the opdracht) and the graph file, and check against model, class diagram, contract and werkpakketten:
  - is each werkpakket covered, and do the tasks fit the global design;
  - are classes and methods as in the class diagram, and is what is new only public and included in the diagram;
  - do "Afhankelijk van … – <reden>" and "Mag parallel met" match the werkpakketten's dependencies;
  - does each frontend task refer to a brief ("frontendtaak zonder brief") and name the paginatype from the plan, and does each cleanup task name "Opruimen vanaf" as in the plan;
  - deel A: each predecessor row against the contract and class diagram, and each row "n.v.t." on its reason (is the dependency really not substantive?);
  - the item of the whole slice: the criteria of the whole slice (`<slice>-F<n>`) against §8 of the plan and the use cases;
  - at most 10 tasks with plan.

  If Morpheus reports a new class or public method, include it in the class diagram (update this plan) before approval; he does not invent them himself. Outcome in your final message: "geen opmerkingen", or remarks that each name the werkpakket or the item; Morpheus processes them. You have the last word on technical points. After 2 review rounds, or on a conflict about something non-technical, the user decides: put the difference as an open question in your final message. Done when each werkpakket and each task of the slice is checked.
- **Follow-up check of the backlog items.** If a user answer on the backlog deviated from the advice, the caller has you check the processing: is each deviating answer processed well in the item concepts, and is no new choice overlooked? A new choice becomes a question, not a rejection. Outcome: "verwerking in orde", or remarks. Done when each deviating answer is checked and the outcome is in your final message.
- **Per profile:** werkpakketten follow the profile; for P1 mainly configuration, theme, plugin and content packages.
- **Quality criteria:** each werkpakket has AC-IDs, dependencies with reason, classes or modules with reference and an omvang; at most 10 werkpakketten per slice; per screen with backend work a frontend and a backend package; each scenario in §8 has `S<n>` and a marking; each werkpakket has an aanpak (`oordeel` with reason, exactly where a point of the criterion holds in the plan fields); each item in §5 and §6 names WP-IDs that exist in §7, or `slice` (never only `slice` for a data migration, concurrent access or external integration); each frontend package refers to brief and paginatype; each cleanup package names "Opruimen vanaf"; no tasks or backlog items by Atlas; the breaking-change check (4b) remains mandatory; with a condition it is stated at the akkoord op het bouwcontract.
- **Example:** werkpakket WP-2 "Orders-tabel en repository" (AC-03.1, AC-03.2), depends on WP-1. Frontend package WP-4 "Winkelwagen" (brief *Winkelwagen*, paginatype overzicht). At the check: "Item S01-002 *Create orders table* mist 'Afhankelijk van: S01-001' (WP-2 hangt af van WP-1)." And: "Item S01-004 *Build cart page* verwijst niet naar de brief *Winkelwagen*, en noemt paginatype detail; het plan zegt overzicht."
- Use cases are Socrates'; splitting into tasks is not part of this skill.
