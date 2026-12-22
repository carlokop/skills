---
name: uml-use-cases
description: "UML Use Cases: turn approved requirements into a complete, aligned list of use cases with acceptance criteria (actors, scenarios, exceptions, business rules, requirement coverage), optionally with a grill session. Produces use-cases.md and asks approval. Result is input for the domain model."
---

# UML use cases uitwerken

Output to the user is in Dutch ("Communiceer in het Nederlands"). Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

This skill works out the **use cases** with their **acceptance criteria**. It is phase 1 of the modelling track (`architect-modeling`); the domain model (`uml-domain-modelling`) follows. It can also be used standalone, e.g. to add one new use case (see `requirements-clarification`, section B, and `architect-implementation-plan`).

Precondition: `docs/architecture/requirements.md` has `Status: Goedgekeurd`. If not, use `requirements-analysis` first.

## Language and naming (mandatory)

* **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and also titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
* **Dutch stays for the conversation with the user** and for running text in replies and documents. Every English domain term is in `GLOSSARY.md` (format of skill `domain-modeling`: term, short definition, `_Avoid_`), with an extra line `_NL_:` for the Dutch term. Then use the same English term everywhere.
* Before the approval moment check that no Dutch actor or concept name is in the titles.

## Shared working agreements

Use `domain-modeling` for terms: use the words from `GLOSSARY.md`, sharpen vague terms and update the glossary directly.

### IDs
Use cases: `UC-01`. Requirements: `FR-001` and `NFR-001`. Business rules: `BR-001` (see `domain-analysis`). Acceptance criteria: `AC-<UC-nummer>.<n>`, e.g. `AC-03.2`.

### Approval moment
1. Check: every use case references the requirements it covers, every Must and Should requirement is covered, every use case has at least one acceptance criterion, nothing references something that does not exist, and everything has an ID.
2. Check with skill `requirements-validation`.
3. Write your final message in Dutch: what was made (3 to 6 lines), the file path as reference, and numbered open questions about the choices you filled in yourself (each with advice and what happens on no; at most one screen; `vragen-en-akkoordrondes`) instead of the request for akkoord on the document. The caller has your work checked before submission by the light variant (socrates-licht); the questions carry only "volledig gecontroleerd" or what is missing.
4. Stop and return your final message (status "wacht op antwoorden"); the caller resumes you with the answers.
5. On feedback: adjust the document, raise the version in the wijzigingshistorie and submit again.
6. On akkoord: set the document status to `Goedgekeurd (<datum>, <wie>)` only when the caller reports the user agreed. Then hand over with skill `overdracht` (see also `requirements-clarification`, section C) and report the approval in the handover in your final message, so `STATUS.md` can be updated.

### Grill sessions

Where something is unclear use skill `grilling`: ask the questions that can be asked now in one round, with your recommended answer, and stop when the result no longer changes. Ask nothing you can get from requirements, code or earlier answers.

## Steps

1. Derive actors and use cases from the functional requirements. Every Must/Should requirement must be covered by at least one use case, and every use case references the requirements it covers (FR IDs).
2. Write per use case, in `docs/architecture/use-cases.md`. Titles, actors and domain concepts are English (see the glossary); the descriptive text may stay Dutch:

```markdown
### UC-03 Check out order
- **Actor(en):** Customer (primair), PaymentProvider (secundair)
- **Doel:** Klant betaalt de inhoud van de winkelwagen.
- **Dekt eisen:** FR-012, FR-013, NFR-004
- **Voorwaarden vooraf:** Klant is ingelogd, winkelwagen bevat minstens één artikel.
- **Trigger:** Klant kiest "Afrekenen".
- **Hoofdscenario:**
  1. …
  2. …
- **Alternatieve scenario's:** 3a. Betaling mislukt → …
- **Uitzonderingen en foutgevallen:** …
- **Resultaat (nacondities):** Bestelling is betaald, voorraad gereserveerd, klant krijgt bevestiging.
- **Bedrijfsregels:** BR-004, BR-007 (zie `business-rules.md`)
- **Prioriteit:** Must · **Complexiteit:** M
- **Acceptatiecriteria:**
  - AC-03.1 (succes) Gegeven een ingelogde klant met een gevulde winkelwagen, wanneer de klant afrekent en de betaling slaagt, dan is de bestelling betaald en krijgt de klant een bevestiging.
  - AC-03.2 (fout) Gegeven …, wanneer de betaling mislukt, dan …
  - AC-03.3 (rand) Gegeven … dan …
```

3. Write acceptance criteria for every use case: at least the success path, an error path, rights and tenant boundaries where relevant, and the edge cases. A criterion describes **observable behaviour** (Gegeven/Wanneer/Dan), not that a developer did something, and is independent of the implementation. The code reviewer and tester check against it, so they must be unambiguous and separately verifiable.
4. Reference business rules by their `BR-` ID instead of repeating the rule. If `business-rules.md` does not exist yet, use `domain-analysis` to create it.
5. Add at the top an overview diagram (Mermaid `flowchart` with actors and use cases) and a **dekkingstabel** (eis → use case → acceptatiecriteria; no requirement without use case, no use case without criterion).
6. **Grill session** where scenarios, exceptions, roles or business rules are unclear. Typical questions: "Wat gebeurt er als dit mislukt?", "Wie mag dit nog meer?", "Is dit direct of mag het later (asynchroon)?", "Wat als twee gebruikers dit tegelijk doen?"
7. This document is text and tables; an artifact is not required. The approval moment concerns the `.md` file.
8. Check with `domain-modeling`: use the terms from `GLOSSARY.md` everywhere; if a term clashes or is vague, sharpen it and update the glossary directly.
9. Approval moment.

## Working on Concept, light form and grill session

This addition overrides "from approved requirements" and the approval moment above where they differ.

Begin with a grill session with the user per `vragen-en-akkoordrondes`, in the form of `grilling`: for the use cases of a new project and of an extension. As a subagent you prepare the round: all questions answerable now, numbered, each with a recommended answer, in your final message. No open points after reading means no session.

- **New project:** at the first design of a new project you may work on requirements and business rules with status `Concept`. Then follow the paginalijst (`paginalijst-en-paginabrieven`), Atlas's check (`architect-use-case-review`), the kern and the akkoord op het analysepakket with a verdict per document. For an **extension** the requirement of approved requirements stays (akkoord op de requirements before the use cases).
- **Light form:** for a simple site (project type; P1) every use case gets: actor, goal, main path in at most five steps, and acceptance criteria for the success path and the main error path. Content pages without behaviour get no use case: paginalijst and brief cover them. You propose the form in the vision, Atlas sees it at the check, the user decides at the akkoord op het analysepakket. If Atlas later chooses a heavier profile, update the use cases to the full form: for a new project in the package of the akkoord op de richting, for an extension at Atlas's request (a request the caller passes on), along with the akkoord on the ontwerpbesluit. For an extension the use cases follow the form of the profile.
- **Role division:** you make the use cases, Atlas checks them and does not change them. Atlas does not need this skill.
- Quality criteria: every FR covered; every UC has AC's with ID; exceptions described. In the light form: main path in at most five steps and AC's for the success path and the main error path.
