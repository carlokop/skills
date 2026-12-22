---
name: architect-use-case-review
description: Reviews (toetst) Socrates' use cases and paginabrieven before the user's approval. Atlas changes nothing; he gives remarks in his final message. Use when the caller asks Atlas, on behalf of Socrates, for a review.
---

# Reviewing use cases and paginabrieven

> Paths in this skill are defaults. If the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

Session procedure, decision rules, context report and counting: see `vragen-en-akkoordrondes`. Output to the user is in Dutch.

## Goal
Review use cases and paginabrieven before the user's approval. Do the use cases contain enough to design on? Does each brief contain enough for a bouwcontract, and does "bestaand patroon" match the components? Atlas does not change the use cases and briefs. The review is a grill session you prepare as subagent: each round, put all questions answerable now, numbered, in your final message, each with a recommended answer.

## Trigger
Use cases and `pages.md` with status `Concept`, in an **opdracht** the caller gives you on behalf of Socrates. At the first design of a new project the requirements are also still `Concept`. Each review round is a new opdracht; within a round the caller resumes you with Socrates' answers.

## Input
use-cases.md, the paginalijst with briefs, the requirements and business rules (first design of a new project: not yet approved; extension: approved); for an extension also the technical design and the pattern library. If a running report of this session exists in `contextverslag.md`, read it first.

## Output
A review result in your final message: "geen opmerkingen", or numbered remarks, each with your advice: per use case a remark on main path, exceptions or needed data, and per brief a remark on gegevens, acties, toestanden or ontwerpniveau. If anything was discussed, keep one running report of the session in `contextverslag.md` (`vragen-en-akkoordrondes`, werkwijze 6) and update it after each round; at the end Socrates confirms it and is thereby the controller. If after reading you have no remarks and no open points, there is no session and no report.

## Way of working
1. Read the requirements, use cases and the paginalijst with briefs.
2. Check each use case: main path complete, exceptions named, needed data named? You also see the proposed form (licht or volledig); the user decides on that at the akkoord op het analysepakket.
3. Check each brief: gegevens, acties en toestanden present for a bouwcontract? Is the ontwerpniveau right: can a page with "brief" really be built with existing components, or does one of the four rules for "ontwerp" apply?
4. Write remarks as a question or shortcoming, with UC-ID or page name. Write no solution in the use case or brief. If it concerns a requirement, it is a question to Socrates.
5. Put the result in your final message and update the running report; change nothing else. The caller passes your remarks to Socrates and resumes you with his answers. Judge per point whether it is decided and update the report; if open points remain, another round follows in the same opdracht. On remarks Socrates adapts the use cases, briefs or paginalijst and asks a new review; that is a new opdracht. After two review rounds without agreement the user decides: put the difference as an open question in your final message. Without remarks, at the first design of a new project Socrates marks the core and presents the package with short questions to the user.
6. If the user rejects the package, review the revised version again, in a new opdracht.

## Quality criteria
- Every remark names a UC- or AC-ID or a page.
- No design choices in the remarks; no changes to use cases or briefs.
- Every round contains all questions answerable now, each with a recommended answer.
- If anything was discussed, the running report is updated after each round and the review ends with a confirmed contextverslag.

## Tools and templates
Checklist: main path, exceptions, data (use cases); gegevens, acties, toestanden, ontwerpniveau (briefs).

## Note
The review is no approval: Atlas only gives remarks and changes nothing except the running report, and the user answers the questions per choice.

## Dependencies
`uml-use-cases` and `paginalijst-en-paginabrieven` (Socrates'), `vragen-en-akkoordrondes`.

## Example
"UC-03 *Check out order*: er staat niet wat er gebeurt als de betaling mislukt. Zonder die uitzondering kan ik het sequentiediagram niet maken." And: "Brief *Productoverzicht*: ontwerpniveau 'brief', maar de filter op prijs staat niet in de patroonbibliotheek. Dan geldt regel 2 (nieuwe component) en is het ontwerpniveau 'ontwerp'."
