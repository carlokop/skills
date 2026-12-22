---
name: requirements-analysis
description: Turn a product request into a testable, traceable requirements document the user approves, as basis for the system architect. Use for a new system, a major change or a wens. The architecture choice itself is out of scope.
---

# Requirements-analyse

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Turn a product request into a testable, traceable requirements document the user approves: what the system must do and why, before any design. This skill writes no code, chooses no architecture and takes no product decisions for the user.

## Use what exists
Do not repeat other skills' methods:
- **Asking questions:** skill `grilling`.
- **Exploring, separating assumptions, probing topics, turning vague words into numbers:** skill `spec-driven-development` (phase Specify).
- **Concepts and glossary:** skill `domain-modeling`.
- **Use cases with acceptance criteria:** skill `uml-use-cases`.
- **Business rules and lifecycle:** skill `domain-analysis`.
- **Quality check:** skill `requirements-validation`.
- **Questions, changes and handover:** skill `requirements-clarification`.

Out of scope: the architecture choice (drivers, alternatives, ADRs, context and container diagram). That is for skill `architect-architecture-choice`, after this document is approved.

## Precondition
`docs/architecture/requirements.md` already exists with `Status: Goedgekeurd`? Then this is a change: follow section B of `requirements-clarification`. Do not edit an approved document directly.

## Steps
1. **Explore, separate and probe** per `spec-driven-development` (Specify): first read what exists, separate facts, decisions, assumptions and open questions, go through the topics and turn vague words into numbers. Ask nothing you can find yourself. Prepare the questions with `grilling`, only if requirements are incomplete, ambiguous or untestable, put them in your final message and stop (status "wacht op antwoorden"); the caller resumes you with the answers.
2. (Vervallen: zie stap 1.)
3. (Vervallen: zie stap 1.)
4. **Write the document** per the template below. Every requirement has a unique ID, is testable and has a priority (MoSCoW). One requirement is one thing. Describe what, not how. Non-functional requirements are measurable and cover security, privacy, performance and reliability where relevant. Invent nothing: what the user did not say goes under assumptions or open questions.
   - **Legal choices:** in every analysis, also of a wish, go through the legal choices that follow from the assignment, such as privacy, retention periods, terms and processor agreements. Record each choice as a requirement or business rule and add an open question to the user; the choice is the user's. You give no legal advice: the question makes the choice visible. Done when every legal choice has an ID and an open question.
   - **Standard web-project requirements:** for every web project include these two in section 5, priority Must. *Compatibiliteit:* every page and function works fully in the current and previous major version of Chrome, Edge, Firefox and Safari, also mobile (Safari on iOS, Chrome on Android); test: when an AC is tested, that test passes in each of those browser versions. *Toegankelijkheid:* every page meets WCAG 2.2 level AA; test: when a page is delivered, axe-core reports no AA violations and the page is fully operable by keyboard and followable with a screen reader.
5. **Terms:** record every new domain concept with the English term in `GLOSSARY.md`, per `domain-modeling` (including `_NL_`).
6. **Check** with `requirements-validation`.
7. **Submit the choices (mandatory).** Do not submit the whole document for review: the user gets short questions, not documents. The document is a file at the document location (reference); state the path in your final message. Put in your final message numbered open questions about the choices and assumptions you filled in yourself (each one sentence, advice and what happens on no), per `vragen-en-akkoordrondes`. The caller has your work checked before submission by the light variant (socrates-licht); the questions carry only "volledig gecontroleerd" or what is missing. Stop and return your final message (status "wacht op antwoorden"). Do not continue without an answer.
8. **After feedback:** adjust, raise the version and add a line to the wijzigingshistorie. Submit again.
9. **After approval:** set `Status: Goedgekeurd (<datum>, <wie>)` only when the caller reports the user agreed. Then work out the use cases and acceptance criteria with `uml-use-cases` and the business rules with `domain-analysis`. Hand over per section C of `requirements-clarification` once those documents are approved too.

## Template (`docs/architecture/requirements.md`)

```markdown
# Requirements – <systeemnaam>
Status: Concept | Ter goedkeuring | Goedgekeurd (<datum>, <wie>) · Versie: 0.1

## 1. Samenvatting
Vijf regels: doel, gebruikers, scope.

## 2. Context
Probleem, doelen en succescriteria, huidige situatie, gebruikers en rollen.

## 3. Scope
**Binnen versie 1:** …  **Buiten scope:** …

## 4. Functionele eisen
| ID | Eis | Prioriteit | Bron | Toets |
|----|-----|-----------|------|-------|
| FR-001 | … | Must | … | Wanneer …, dan … |

## 5. Niet-functionele eisen
| ID | Categorie | Eis (meetbaar) | Prioriteit | Toets |
|----|-----------|----------------|-----------|-------|

## 6. Randvoorwaarden en aannames
Aannames expliciet als "Aanname A-1: …".

## 7. Open vragen
| # | Vraag | Wie | Effect |

## 8. Traceerbaarheid
Eis → use case → acceptatiecriterium (wordt aangevuld).

## 9. Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
```

## Rules
- Write no production code and choose no architecture.
- Do not silently resolve material ambiguity.
- Set nothing to `Goedgekeurd` without confirmation from the user, reported by the caller.
- Report a conflict with existing requirements. Do not choose yourself.
- Do not continue after a vague reaction ("ziet er goed uit") if open questions exist. Ask whether you may mark it approved, including your proposed answers.

## Kern, visie, projecttype and grill session

This addition overrides step 7 (submit) and step 9 (after approval) above where they differ.

Begin with a grill session with the user per `vragen-en-akkoordrondes`, in the form of `grilling`: for the analysis of a new project and of an extension. As a subagent you prepare the round: all questions answerable now, numbered, each with a recommended answer, in your final message. No open points after reading means no session. Do not repeat decision rules, context log and counting here.

- **Mark the kern:** add a "kern" marking per requirement in the template. Mark the kern after Atlas has no more remarks on the use cases and briefs, before the akkoord op het analysepakket. The user confirms the kern at that akkoord. If he rejects the kern, only adjust the marking. The "nu" pages of the paginalijst cover the kern.
- **No own stop for a new project:** at the first design of a new project continue to the vision and the use cases; the akkoord is that on the analysepakket. For an extension the akkoord op de requirements comes before the use cases, as open questions per choice, not as a verdict on the whole document.
- **Visie en projecttype:** a step after the requirements. Record: the **productvisie** in `vision.md` (doel, doelgroepen, kernboodschap, hoofdstructuur, wat nu en later in principe), the **projecttype** with the signals for the profile, and a **proposal for the form of the use cases** (licht of volledig). You signal; Atlas chooses the profile. Signals and criteria are in `architectuurprofielen`. The vision goes with the akkoord op het analysepakket; on rejection revise the vision. For an extension update the vision where needed, along with the akkoord op de requirements.
- **Design system:** during research ask about the design system, as an open question in your final message (form of `grilling`). It is normally in Claude Design: the user shares a link or project name via the caller, and for every design going to the build the user supplies an export as fixed version. The design system is input if it exists; the analysis does not wait for it.
- Requirements you do not fill or invent here: if something is missing, ask.
