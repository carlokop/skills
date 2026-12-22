---
name: verdict-normalization
description: "Not used in the slice loop (PRC-39); do not select this skill. The schema of the review agent in slice-build and review-poll give the verdict."
---

> **Not used in the slice loop (PRC-39).** The review agent of `slice-build` reads the marker through `review-poll` and returns verdict, head, P0-P3 and questions in its schema; `slice-build` applies the route per kind of failure (XS19). Nothing is posted to Jira, and review outcomes never go into the PR text. Kept for reference only (CHG-219).

# Verdict normalization (main session, ACT-33.4)

**Language:** this skill is English. Everything the loop writes for Carlo, in Jira or on GitHub is Dutch; terms from `TERMS.md` stay verbatim.

## Rule
Read fields and apply the tables. Do not judge: the reviewer already did. A field you cannot read mechanically means ONVOLLEDIG.

## Input
Only the outcome that your own background review-poll delivered for this review: marker and text of the cloud-Sentinel (AGT-34). Never the builder's reasoning, never the local Sentinel. A valid marker is the last line `<!-- sentinel:... -->` of an outcome by `<APP_SLUG>[bot]`, posted after the first request of this review, with the requested `type` and `sha` = head (review-poll checks this).

## 1. Verdict (from the marker only; never recompute it from the findings)
| Outcome | Verdict | Next |
|---|---|---|
| `verdict=approved` | approved (Jira: geslaagd) | close request (ACT-33.17), then section 3 |
| `verdict=changes` | changes (Jira: afgekeurd) | close request, then section 3 |
| `verdict=incomplete`, or no valid marker | ONVOLLEDIG | no new request and no `parts=` override yet in this review: one new request (ACT-33.3); otherwise close and park |
| skip "no new commits", previous marker for this head `approved` | passed for this head | close, record (ACT-33.9) |
| skip, previous marker for this head not `approved` | ONVOLLEDIG | as above |
| error marker `too_big` (review-poll gives `lines`, `parts`) | none | close; feature PR: one new request with `parts=<n>` up to 12, else the epic is parked; task PR: the task is parked (ASM-255, `dev-loop-orchestration/references/review.md`) |

Other errors (an error marker, or a bot comment starting `Sentinel:` without marker) are failures on the path of your review-poll: one new request, then the task (feature PR: the epic) is parked; the same at the next review of another PR is a direct question (GOV-37). A failure or ONVOLLEDIG is never a herstelronde. As long as Sentinel reports no `incomplete`, the marker only knows `approved|changes`.

## 2. Notes and gaps
- **Notes** are fixed, expected limitations (no CI, tests not run, no scanner, no advisory lookup, more findings than the maximum, excluded built files, skill not applicable). They never block and never make ONVOLLEDIG; the loop covers them itself (gate-runner, Trace, CI). They always go into the Jira comment.
- **Gaps** ("Niet gereviewd (blokkeert)": unreadable file, truncated context, part not reviewed, pass failed) give `incomplete`, so ONVOLLEDIG. The distinction comes from the output format, never from free text: as long as Sentinel reports no separate gaps, every limitation line is a note.
- **Parts:** a review in parts states "K parts" and the boundaries; both go into Jira.

## 3. Open questions (X8), before the findings
Split the "Open vragen" section of the outcome per question:
- design deviation, or changed rule or design files → Atlas (ACT-33.11);
- requirements or acceptance criteria → Socrates via the question flow (ACT-33.16, `question-pack`); the task waits with label `geblokkeerd`; after the answer, any design questions go to Atlas (X19).
- a question about plan documents that came from the planbranch is a known note: record it, do not send it to Atlas.
Classify with the route rule of `question-pack`. A deviation from a criterium confirmed by Socrates becomes a finding that is always fixed, like P0/P1.

## 4. Findings (X2)
Severity: critical = P0, high = P1, medium = P2, low and info = P3.
| Case | Route |
|---|---|
| no findings | record (ACT-33.9) |
| fewer than 2 herstelrondes on this PR | P0/P1 always into the fix; P2/P3 to `review-triage` (ACT-33.5) |
| 2 rounds done, only P2/P3 | skip them with the fixed reason "niet hersteld: maximum van 2 herstelrondes bereikt" (no judgement), record in Jira (ACT-33.9) |
| 2 rounds done, P0 or P1 | park the task (feature PR: the epic); choices in the overview |
Round counter = hersteltaken linked `Herstel` ("is herstel van") whose first comment is `Bron: codereview` or `Bron: securityreview` for this PR (feature PR: only `Bron: securityreview`), counted by the backlog-manager; it restarts after Carlo's decision. A new request after ONVOLLEDIG adds no round.

Order when several apply: ONVOLLEDIG first, then open questions, then findings. The first that applies decides; name the others in the summary.

## Security review
Same tables for type `security`. Never accept an open security risk yourself: park it; Carlo decides GOV-47 in the overview.

## Output
One block for the backlog-manager and, on escalation, for the escalation question (VR): verdict, findings per severity with references to the blocking ones, open questions per route, skipped P2/P3 with reason, notes, parts. AGT-32 posts it with the one Jira template "Reviewuitkomst" in `jira-taakstroom` (ACT-33.9, ACT-33.17); values: geslaagd, afgekeurd, onvolledig, overgeslagen, mislukt, tijd op, te groot. Do not write your own template.
