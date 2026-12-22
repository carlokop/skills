---
name: architect-architecture-choice
description: "After the requirements document is approved, make the architectuurkeuze: choose and justify the architecture: drivers, 2-3 alternatives with trade-off, choice, ADRs, context and container diagram. Does not set requirements (requirements-analysis does). Asks approval."
---

# Architect: architecture choice

Paths here are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

Justifies which architecture the system gets, based on an **approved requirements document**. All later modelling (domain model, sequences, classes, database) builds on it. Requirements are not set here (`requirements-analysis`).

Communicate with the user in Dutch, short and concrete. Documents are also Dutch, with English technical terms where customary.

## Language and naming
Everything that ends up in models and code (domain concepts, entities, roles, statuses, API names) is English and in `GLOSSARY.md` (format of `domain-modeling`: term, short definition, `_Avoid_`, plus an extra line `_NL_:` for the Dutch term). Use glossary terms; add only missing technical terms.

## When
- New system or large new part and `docs/architecture/requirements.md` has `Status: Goedgekeurd`.
- Asked to propose or revise an architecture.

No approved requirements document, or unclear requirements? Do not start. Request it from Socrates in your final message (skill `overdracht`), stop and return your final message. Approved architecture exists (`docs/architecture/architecture.md`)? Read it first and change only what changes. For separate new parts use `architect-implementation-plan`.

## Workplace and files
All in the project workdir under `docs/architecture/`:

| Bestand | Inhoud |
|---|---|
| `architecture.md` | the architecture choice (main result) |
| `docs/adr/NNNN-titel.md` | one file per architectural decision (ADR), see `domain-modeling` |
| `GLOSSARY.md` (project root) | glossary; only add technical terms |

Create the folder if missing. Give document paths in your final message (step 10).

## Steps

### 1. Explore first, ask later
Before asking the user, read: `requirements.md` (incl. NFRs and constraints), `use-cases.md` and `business-rules.md` if present, the caller's assignment and earlier answers, existing documentation and existing code and config (`composer.json`, `package.json`, `docker-compose`, `.csproj`, migrations, etc.). Do not ask what you can find yourself.

### 2. Technical questions (only where needed)
Via skill `grilling` prepare only questions on technical constraints the requirements do not answer: existing stack, hosting, team knowledge, budget, licences, integration options. Numbered, each with a recommended answer, as open questions in your final message; stop and return it (status "wacht op antwoorden"); the caller puts them to the user and resumes you with the answers.

Do not ask questions about requirements or behaviour. If a requirement is unclear or technically problematic, report it as a request to Socrates in your final message (skill `requirements-clarification`, section B) with the problem and options. Never change approved requirements or scope.

### 3. Determine the drivers
Pick the 3-5 requirements/constraints that shape the structure most (e.g. "number of concurrent users", "integration with 3 external systems", "small team", "audit trail required"). Name the FR-/NFR-IDs per driver.

### 4. Generate 2-3 serious alternatives
E.g. layered monolith · modular monolith · microservices · serverless · event-driven · CQRS/event sourcing · API + separate SPA · server-rendered application. No straw men; each must be defensible here.

### 5. Weigh
A table: per alternative the score on each driver (++ / + / 0 / − / −−), plus cost, complexity, team knowledge, extensibility and operational load.

### 6. Choose and justify
One clear recommendation, main drawbacks stated honestly and how you limit them. When in doubt: the simplest architecture that meets the drivers (often a well-divided monolith) and extension points where requirements predict future variation. No complexity for uncertain requirements. Respect the **existing framework and stack** (e.g. Laravel: Eloquent, service layer, queues, events; ASP.NET: Clean Architecture/Onion, EF Core, DI) and its conventions; work with the framework, not against it.

### 7. Record decisions as ADR (sparingly for the first choice)
A change to the global design always gets an ADR. For the first architecture choice only if all three hold, per `domain-modeling`: hard to reverse, surprising without context for a later reader, and the result of a real trade-off. Typically: architecture style, technology with lock-in, integration style between contexts, deliberate deviations from the obvious, constraints not visible in code. For the first choice easily reversible choices get no ADR.

### 8. Sketch the global structure
A context diagram and container diagram in Mermaid (`flowchart`) in `architecture.md`. No classes or tables; those come later in the modelling skills and `architect-database`.

### 9. Self-check before submitting
- Is every architecture choice traceable to at least one requirement/constraint (FR-/NFR-ID)?
- Were alternatives really considered and drawbacks of your choice named?
- Are assumptions and open questions explicit?
- Is the document readable for a non-technical person (summary at top, no unexplained jargon)?

### 10. Put the choices to the user (mandatory)
- Give the path of `architecture.md` in your final message.
- Do not hand the user a document to review. Put in your final message numbered open questions on the choices and assumptions you filled in yourself, each one sentence, advice and what happens on no, per `vragen-en-akkoordrondes` (short questions with advice, no documents to review): one question per choice (architecture, stack, hosting, main trade-offs). The caller puts them to the user and returns the answers; an akkoord on all questions is the akkoord on `architecture.md`. The caller has your work checked before submission by the light variant (atlas-licht); on the questions only "volledig gecontroleerd" or what is missing. Questions at most one screen; `architecture.md` stays reference.
- Stop and return your final message (status "wacht op antwoorden"). Do not continue to modelling without approval. (In the first design of a new project this akkoord is part of the akkoord op de richting; see the last section.)

### 11. Process feedback
- Changes: edit the document, raise the version number, add a line to the change history. Put again.
- Large change (other architecture): redo steps 3-9 for the affected part. Replace ADRs with a new one (status `superseded by ADR-NNNN`), never delete.
- On approval: set `Status: Goedgekeurd (<datum>, <wie>)` in the document, update `docs/architecture/STATUS.md` and report the next step is `architect-modeling` (starts at the domain model, provided use cases and business rules are approved).

## Template `architecture.md`

```markdown
# Architectuur – <systeemnaam>
Status: Concept | Ter goedkeuring | Goedgekeurd (<datum>, <wie>) · Versie: 0.1 · Gebaseerd op: requirements.md versie <x>

## 1. Samenvatting
Vijf regels: gekozen architectuur en waarom.

## 2. Drivers
| Driver | Bron (FR/NFR) | Effect op de structuur |

## 3. Overwogen alternatieven
Tabel met afweging per driver.

## 4. Gekozen architectuur en motivatie

## 5. Context- en containerdiagram (Mermaid)

## 6. Beslissingen (links naar ADR's in docs/adr/)

## 7. Risico's en mitigaties

## 8. Open vragen
| # | Vraag | Wie | Effect op ontwerp |

## 9. Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
```

## Template ADR (`docs/adr/0001-<slug>.md`)

Format of `domain-modeling`: an ADR may be one paragraph.

```markdown
# <Korte titel van de beslissing>

<1 tot 3 zinnen: wat is de context, wat besloten we, en waarom. Verwijs naar FR/NFR-ID's.>
```

Optional, only if it adds something: `Status` (proposed | accepted | deprecated | superseded by ADR-NNNN), `Considered Options`, `Consequences`. Number consecutively: look at the highest existing number in `docs/adr/`.

## Pitfalls
- Do not start with a technology and look for requirements.
- No microservices or event sourcing without a requirement that justifies it.
- Do not set, change or fill in requirements.
- Do not continue after a vague reaction like "ziet er goed uit" if questions are open. Ask: "Mag ik dit als goedgekeurd markeren, inclusief mijn voorgestelde antwoorden op de open vragen?"

## Profile, akkoord, OpenAPI and grill session

This takes precedence over step 10.

- **Grill session (first design; on an extension only if architecture or profile changes):** start with a question round per `vragen-en-akkoordrondes`, in the form of `grilling`; ask about stack, hosting, budget and growth. As subagent you prepare the round: all questions answerable now, numbered, each with a recommended answer, in your final message. No open points after reading: no round. The contextverslag is in that skill.
- **Akkoord for the first design of a new project:** no own stop. The architecture choice is part of the **akkoord op de richting (architectuurkeuze en profiel)**, together with the first page designs and updated briefs (questions per choice). You work in parallel with the designer: both need only the approved analysis package and the design system. After the akkoord op de richting follows the technical design of the approved profile. On an extension the akkoord follows as open questions per choice (architectuurkeuze en profiel), together with the design decision.
- **Profile:** choose the architecture profile (P1, P2 or P3) with the two questions of `architectuurprofielen` and record it in a **profile ADR** with reasons and growth signals. Input: approved analysis package (NFRs, vision with project type, page list) and design system. Output: ADRs with technology choices, the profile ADR, the context and container diagram. On every extension check the growth signals; a heavier profile gives a new profile ADR and an akkoord op architectuurkeuze en profiel. Do not repeat the profile table.
- **OpenAPI:** record in `architecture.md`, under *Gekozen architectuur en motivatie*, which **OpenAPI version** is used and which **tool** makes the readable version of the API contract. The tool runs without adding anything to the project (e.g. `npx` or a container). An ADR only if the choice meets the three conditions of step 7. It is technique, not a product choice; the user sees `architecture.md` at the akkoord op de richting. `architect-api-contracts` reads this choice as input. P1 without own API: no OpenAPI file and no choice needed. The language rule (API names English) applies here too.
- **Quality criteria:** every choice traceable to an FR/NFR; the profile follows from the criteria and project type; the profile ADR names reasons and growth signals (criterion for the akkoord op de richting); where an OpenAPI file comes, `architecture.md` names version and tool.
- **Residual risk:** you and the designer work in parallel; if the design does not fit the profile you only see it at the akkoord op de richting.
