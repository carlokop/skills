---
name: requirements-validation
description: Check the analysepakket (requirements, use cases, business rules, vision, paginalijst and briefs, also the aligned briefs) for completeness, consistency, testability, traceability and readiness for the system architect, before submission for review. Also does the nacontrole when a user answer deviated from the advice.
---

# Requirements-validatie

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Perform a quality check on the analysepakket, or on the aligned briefs, before it goes for review. It checks own work or that of an earlier version, so it is not independent approval.

## IDs
Requirements: `FR-` (functional) and `NFR-` (non-functional). Use cases: `UC-`. Business rules: `BR-`. Acceptance criteria: `AC-`.

## Checklist
Done when every point that applies to the submitted package is checked.

1. **Completeness:** do the requirements cover the main actors, flows, rights, error cases and edge cases?
2. **Clarity:** could two reasonable readers interpret a requirement differently? Are vague words replaced by numbers or examples?
3. **Testability:** can every requirement be checked with observable evidence?
4. **Consistency:** do requirements clash with each other, with `GLOSSARY.md` or with approved existing behaviour?
5. **Traceability:** does every Must and Should requirement have at least one use case, and every use case at least one acceptance criterion? Does every business rule have a source? Do all requirements, use cases, rules and criteria have an ID?
6. **Feasibility:** are there unresolved constraints needing technical research by the system architect?
7. **Security and privacy:** are access control, sensitive data, retention and threats covered? Does the attack surface change? Then report to the system architect for a threat model.
8. **Legal choices:** are the legal choices from the assignment (such as privacy, retention periods, terms and processor agreements) in the package as requirement or business rule, each with an open question to the user? The choice is the user's.
9. **Scope:** are exclusions and dependencies explicit?
10. **Vision:** does `vision.md` name the project type with the signals for the profile and a proposal for the form of the use cases (`requirements-analysis`, "Visie en projecttype")?
11. **Paginalijst and briefs** (`pages.md`):
    - Every "nu" page has a brief with gegevens, acties and UC/AC.
    - The ontwerpniveau names the criterion.
    - Every data item in a brief comes from a UC/AC or BR, not from mock data.
    - The "nu" pages cover the kern.
    - For aligned briefs: there is a list of differences with the design export; brief and design say the same about data and actions, and the differences are in the open questions.
12. **Kern:** are the kern requirements marked?
13. **Approval:** is it clear what is proposed and what is approved? Is the status one of `Concept`, `Ter goedkeuring`, `Goedgekeurd`?
14. **Open questions:** do the open questions in the final message cover all choices and assumptions Socrates filled in himself?
15. **Ready for architecture:** intent and scope clear, criteria testable, essential business rules recorded, dependencies named and no unanswered question that could change the design.

## Nacontrole
If the caller asks for a nacontrole after a user answer that deviated from the advice, check only the processing. Done when every deviating answer is checked:
1. Is the answer processed in every place it affects?
2. Does the processing introduce a new choice or assumption without an open question?

Result: **VERWERKING IN ORDE**, or per answer the place and the correction.

## Output
- Status: **KLAAR VOOR BEOORDELING**, **VERDUIDELIJKING NODIG** or **GEBLOKKEERD**
- Findings, grouped by impact
- The exact IDs or paragraphs concerned
- Why each finding matters
- The concrete correction or question
- Remaining assumptions and risks

## Rules
- Do not approve requirements on behalf of the user.
- KLAAR VOOR BEOORDELING means the document is coherent enough to review, not that it is approved.
- Do not block on cosmetic wording if the intent is clear.
- Claim no traceability or validation you did not perform.
- Technical design choices go as a request to the system architect (Atlas) in your final message; the caller passes them on. Planning and backlog are not part of this skill.
