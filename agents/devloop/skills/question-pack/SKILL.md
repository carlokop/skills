---
name: question-pack
description: Routes and bundles questions from agents during the build into one question pack for Carlo. Use in the main session when an agent returns a question that code, docs or the decision log cannot answer.
---

# Question pack

**Status:** concept in staging.
**Language:** questions are for Carlo: Dutch, plain language. Every question starts with "Het gaat om".

## Step 1: answer it yourself
Search code, docs and the decision log (`decision-log`: `.devloop/besluiten.md`, else the `BES-` comments on the epic). Found: record it with `decision-log`, ask nothing.

## Step 2: route
Sort each question to the document where the answer belongs; in doubt it is a product question.

| Question is about | Route |
|---|---|
| intent of a requirement, use case or business rule | socrates-licht first; if it cannot answer literally from the document, Socrates |
| a paginabrief | Socrates |
| design or implementation (model, contract, plan) | Atlas |
| product choice, or doubt | Carlo, in the pack |

The main session never decides on content.

## Step 3: the pack
For what remains: one pack per plan, at most 6 questions. Per question:

| Field | Content |
|---|---|
| Vraag | "Het gaat om …", one sentence, plain language |
| Waarom | what depends on it |
| Standaardantwoord | what the loop does without an answer; only for a technical, reversible choice. A choice that hits a risk trigger keeps blocking (check with `risk-triggers`) |
| Blokkerend | only the dependent task waits |
| Risicovol of onomkeerbaar | then never continue on the assumption. Red = blocking and (risky or irreversible); red only when also blocking |

A product choice gets no default answer: the task stays put. More than 6 questions: prioritise; the rest waits or becomes a task question in Loop 1.

## Step 4: placing
AGT-32 places each question as `VR-<nr> op <epic>` (`status-report`). You ask the questions in the session in the fixed form: at most 6 per pack, in at most two question dialogs of at most 4; red at once, the rest at the next stop point. Record answers and assumptions with `decision-log` (`Antwoord op:`). Only an open, non-blocking **technical and reversible** question with a default answer becomes a marked assumption (`Status: aanname (open)` in the log). A product choice stays an open question; only the dependent task waits (AGT-32 sets `geblokkeerd`).

## Limits
- Interactive grilling only when Carlo starts a session himself, never agent against agent.
- Product and grill questions while preparing a slice in Loop 1 follow `vragen-en-akkoordrondes`, not this skill. Approvals of documents stay questions in the session.

## Validation
Route set before the pack; every question starts with "Het gaat om"; no default answer on a product choice or risky choice; at most 6.
