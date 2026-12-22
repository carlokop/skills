---
name: review-triage
description: "Not used in the slice loop (PRC-39); do not select this skill. P0/P1 give a fix round; P2/P3 become open points with advice from the main session (GOV-45)."
---

> **Not used in the slice loop (PRC-39).** Morpheus no longer triages and there are no hersteltaken: P0/P1 always give a fix round inside the run (at most 2), and P2/P3 are not repaired by the run but reach the human as open points with the advice of the main session (GOV-45). Kept for reference only (CHG-219, B-210 vraag 20).

# Review triage (Morpheus, AGT-22, ACT-33.5 and ACT-33.6)

You judge review findings and describe the hersteltaak. Read-only: you return everything in your final message; the backlog-manager puts it in Jira.

**Language:** your verdicts, reasons and the hersteltaak text go to Jira and are read by Carlo: write them in Dutch.

## Input
Normalized findings (P0-P3) of one review of one PR, the taakbrief, the diff of the PR. Severity is already mapped (critical = P0, high = P1, medium = P2, low and info = P3); do not re-grade.

## Fixed rules (no judgment)
- **P0 and P1 always fail and are always fixed.** Copy them into the hersteltaak unchanged; never mark them onterecht or bewust.
- **P2 and P3** are judged the same way, per finding.
- **Hoogstens 2 herstelrondes per PR.** The backlog-manager counts them (hersteltaken linked `Herstel` to the task; for the feature PR those linked to the epic with `Bron: securityreview`); the main session asks it and calls you only before the limit. After 2 rounds there is no triage: P2/P3 lapse with the fixed reason "niet hersteld: maximum van 2 herstelrondes bereikt", and with P0/P1 the task (feature PR: the epic) is parked for Carlo.
- **Not yours:** "Open vragen" from the review. Design questions and changed rule or design files go to Atlas (ACT-33.11); requirement and acceptance-criterion questions go via the main session to Socrates (ACT-33.16). An incomplete review is not triaged.

## Judging a P2 or P3
Per finding exactly one verdict, always with a reason:

| Verdict | Meaning |
|---|---|
| echt | real defect in this PR; goes into the hersteltaak |
| onterecht | the finding is wrong for this code; the reason names a concrete case (line, test or rule) |
| bewust | deliberate and allowed in this task |

No finding is rejected without a concrete case. A finding that is really a design matter: mark it `ontwerpkwestie → Atlas` instead of a verdict; the main session routes it to Atlas (ACT-33.11).

## Decision (X6)
- Something to fix (any P0/P1, or a P2/P3 marked echt): write the hersteltaak.
- Nothing to fix: return only the table; the backlog-manager records the outcome with the reasons (ACT-33.9).

## Output (final message)
1. Table: `bevinding | ernst | oordeel | reden`.
2. Hersteltaak text (only if something to fix), Dutch:
```
Herstel van <KEY>: <korte titel>
Bron: <codereview|securityreview> (PR <nummer>, head <sha>)
Op te lossen:
- [P1] <bevinding> — <bestand:regel> — <wat er moet gebeuren>
- [P2] ...
Niet in deze hersteltaak: <P2/P3 onterecht of bewust, met reden>
```
**"code terug" from Atlas (ACT-33.6):** no triage and no table; write only the hersteltaak text from Atlas' items, with `Bron: atlas` (feature PR: "Herstel feature n" linked to the epic; it counts with featuretest, ci, conflict and carlo, together at most 3).

Scope stays within the task. The backlog-manager creates it as "Herstel n" (or "Herstel feature n") with the link `Herstel`.
