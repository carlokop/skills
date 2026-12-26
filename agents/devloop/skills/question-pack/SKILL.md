---
name: question-pack
description: Routes questions from a slice run and composes the one bundle for Carlo (PRC-27, GOV-45). Use in the main session before the start of a slice run (open points from the spec and the decision log), when a slice-build run stops with a question that code, docs or the decision log cannot answer, and when a run ended with open points.
---

# Questions and the bundle

**Language:** everything for Carlo is Dutch, plain. Every question starts with "Het gaat om".

No Jira, no VR comments, no parking of tasks (PRC-39). The main session bundles the questions once before the start (`dev-loop-orchestration`, start check) and once when a run stops (ACT-27.2), and asks in the session (ACT-27.3).

## Step 1: answer it yourself (ACT-27.1)
Search code, slice spec, docs and the decision log (`decision-log`: `.devloop/besluiten.md`). Found: record it with `decision-log`, ask nothing.

## Step 2: route
| Question is about | Route |
|---|---|
| intent of a requirement, use case or business rule | socrates-licht first; if it cannot answer literally from the document, Socrates |
| a paginabrief | Socrates |
| design or implementation (model, contract, plan, design deviation) | Atlas |
| product choice, or doubt | Carlo |

The main session never decides on content.

## Step 3: the bundle (ACT-27.2)
Use `risk-triggers`. Before the start: the open questions of §10, of §11 the packages with the plakblok and the handelingen voor Carlo, and what is `open (wacht)`. The changes to existing tests or checks in the merged §11 are already approved: only name them; ask an akkoord only for one that is not in it. After a run: remaining questions, the points of the afzwakcontrole (each with the full path from the repo root and the exact change), all open P2/P3 findings (how many are missing, with the review link, when `bevindingen_onvolledig` is filled) and Atlas change requests, each with an advice. Red (blocking and risky or irreversible, e.g. security, data loss, production) is asked at once; the rest at the run's stop point. While the human is away (`dev-loop-orchestration`, Doorlopen) everything, red too, waits for the one morning bundle. Previously answered points not again.

Per point, sorted by consequence (most blocking first):
```
<nr>. Het gaat om …
Waarom: …
Keuzes: A … (aanbevolen) / B … / C …
```
Show the diff where a choice rests on one.

## Step 4: answer and follow-up
- Answer: `decision-log`, then continue (`dev-loop-orchestration`).
- No answer, technical, reversible, not blocking: continue on the advice as a marked assumption (ACT-27.5, `decision-log`).
- No answer on a product choice or P0/P1: stays `open (wacht)`, the slice waits.

## Limits
- Interactive grilling only when Carlo starts it (ACT-27.7), never agent against agent.
- Loop 1 document approvals follow `vragen-en-akkoordrondes`.

## Validation
Route set before judging; every question starts "Het gaat om"; one bundle before the start and one per run end (Doorlopen: one in the morning); every point has advice and choices; no assumption on a product choice or P0/P1.
