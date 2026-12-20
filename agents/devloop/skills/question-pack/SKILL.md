---
name: question-pack
description: Routes and judges questions from agents during the build, and composes the overview for Carlo (PRC-38). Use in the main session when an agent returns a question that code, docs or the decision log cannot answer, and when the overview is due (end of slice, stilstand, Carlo asks).
---

# Questions and the overview

**Language:** everything for Carlo is Dutch, plain language. Every question starts with "Het gaat om".

Nothing waits for a dialog: a question gets its recommended choice applied, or the task is parked; Carlo answers in the overview when he is there.

## Step 1: answer it yourself
Search code, docs and the decision log (`decision-log`: `.devloop/besluiten.md`, else the `BES-` comments on the epic) and the open VR. Found: record it with `decision-log`, ask nothing.

## Step 2: route
| Question is about | Route |
|---|---|
| intent of a requirement, use case or business rule | socrates-licht first; if it cannot answer literally from the document, Socrates |
| a paginabrief | Socrates |
| design or implementation (model, contract, plan) | Atlas |
| product choice, or doubt | Carlo |

The main session never decides on content.

## Step 3: hard or not (ACT-27.8)
Use `risk-triggers`. **Hard** = irreversible or risky (security, data loss, production); a product choice without advice; schema, contract or package outside the plan. A product choice with advice is not hard.
- **Not hard (ACT-27.9):** apply the recommended choice. You assign the number; AGT-32 places `VR-<nr>` with status `aangenomen` on the epic (`status-report`) and sets `wacht-op-carlo`; record a BES `aanname (open)`. No epic: a session message instead.
- **Hard:** park the task (feature level: the epic); no epic: BES `open (wacht)` and a session message, the loop waits.
- **Loop 1 questions during the build** (GOV-06, GOV-17, GOV-18, grill rounds): a session message; that slice's planning waits.

## Step 4: the overview (ACT-38.1)
**When:** end of the slice, stilstand (with an alert), or on Carlo's request; not after every parking.
**Content:** VR with status `aangenomen`; parked tasks and epics, each with its reason and choices (`dev-loop-orchestration/references/overview.md`); tasks with `wacht-op-akkoord`; tasks waiting on Loop 1; stuck review requests; disruptions; a pause; waiting Loop 1 questions; an open planbranch without a feature. Previously closed VR not again.
**Form:** one session message, sorted by consequence (what blocks most first). Per point:
```
<nr>. Het gaat om … (<VR-n | taak <KEY> geparkeerd | epic <KEY> geparkeerd>)
Waarom: …
Toegepast of reden: …
Keuzes: A … (aanbevolen) / B … / C …
```
Show the diff for "vingerafdruk klopt niet" and "DoD van de feature ongeldig". AGT-32 posts the overview on the epic. Every answer: `decision-log`; the main session follows `overview.md`.

## Limits
- Interactive grilling only when Carlo starts it himself, never agent against agent.
- Approvals of Loop 1 documents follow `vragen-en-akkoordrondes`, as messages during the build.

## Validation
Route set before judging; every question starts with "Het gaat om"; no applied choice on a hard question; every parked point has its choices.
