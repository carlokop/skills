---
name: question-pack
description: Routes questions from a slice run and composes the one bundle per run for Carlo (PRC-27, GOV-45). Use in the main session when a slice-build run stops with a question that code, docs or the decision log cannot answer, and when a run has ended with open points.
---

# Questions and the bundle

**Language:** everything for Carlo is Dutch, plain language. Every question starts with "Het gaat om".

No Jira, no VR comments, no parking of tasks (PRC-39). A run stops with its questions; the main session bundles them once per run (ACT-27.2) and asks in the session (ACT-27.3).

## Step 1: answer it yourself (ACT-27.1)
Search code, the slice spec, docs and the decision log (`decision-log`: `.devloop/besluiten.md`). Found: record it with `decision-log`, ask nothing.

## Step 2: route
| Question is about | Route |
|---|---|
| intent of a requirement, use case or business rule | socrates-licht first; if it cannot answer literally from the document, Socrates |
| a paginabrief | Socrates |
| design or implementation (model, contract, plan, design deviation) | Atlas |
| product choice, or doubt | Carlo |

The main session never decides on content.

## Step 3: the bundle (ACT-27.2)
Use `risk-triggers`. One bundle per run: the remaining questions, open P2/P3 findings and change requests from Atlas, each with an advice. Red (blocking and risky or irreversible, e.g. security, data loss, production) is asked at once; the rest at the stop point of the run. Previously answered points not again.

Per point, sorted by consequence (what blocks most first):
```
<nr>. Het gaat om …
Waarom: …
Keuzes: A … (aanbevolen) / B … / C …
```
Show the diff where a choice rests on one.

## Step 4: answer and follow-up
- Answer: `decision-log`, then continue (`dev-loop-orchestration`).
- No answer and the point is technical, reversible and not blocking: continue on the advice as a marked assumption (ACT-27.5, `decision-log`).
- No answer on a product choice or a P0/P1: the question stays `open (wacht)` and the slice waits.

## Limits
- Interactive grilling only when Carlo starts it himself (ACT-27.7), never agent against agent.
- Approvals of Loop 1 documents follow `vragen-en-akkoordrondes`.

## Validation
Route set before judging; every question starts with "Het gaat om"; one bundle per run; every point has its advice and choices; no assumption on a product choice or P0/P1.
