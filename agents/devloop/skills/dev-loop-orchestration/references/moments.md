# Orders to AGT-32: fixed moments M1..M5

Per moment one order with a fixed step list, in this order. You check every condition before the order and leave out a step whose condition fails. AGT-32 runs the listed steps (`jira-taakstroom`, `pr-lifecycle`), stops at the first step whose outcome is not "gelukt", reports that step and outcome, and always returns the counts `in-bouw` and `in-test` of the project. You then follow the route of that step (for example XP15, XP19). Every step is idempotent; a half-done list is finished by ACT-25.9 or the next order.

| Moment | Steps, in order | Condition |
|---|---|---|
| M1 Start of a round | ACT-37.4 (taakworktree with `maak-taak`, `in-bouw`, branch name and start sha in Jira); export of the item (`.devloop/<epic>/<taak>/item.md`, Jira title, sha256 of the last comment with `vingerafdruk` or `geen`) | A repeat round without ACT-37.4 (XP8 nee, XP9 rood, recommended choice after XP5) gets the export as its own order |
| M2 After the build | ACT-31.7 (Tests, comment with builder text and gate outcome); ACT-37.5 (`in-bouw` off); ACT-32.1 (`in-test`, check the taakworktree) | ACT-32.1 only if XP6 is "ja" for this task. Otherwise ACT-32.1 goes with the order that frees a test place (M3, or `in-test` off at XP12 nee) |
| M3 After the plan check | `in-test` off (end of ACT-32.4); ACT-32.7 (In Review); ACT-32.6 (push, task PR); ACT-33.15 (review request); ACT-32.1 for the next task in Tests | ACT-33.15 only if ACT-37.9 chose this task, no other request is open (X15) and the poort is not hard. ACT-32.1 as in M2 |
| M4 After the review | first M5 if it waits; ACT-33.17, ACT-33.9, ACT-33.19 (outcome, `review-geslaagd`); ACT-33.10 (`taak-merge`); ACT-37.10 (`opruim`); ACT-37.11, AGT-32 part (`verzet` of the integratieworktree); ACT-33.15 for the next task in the review queue | ACT-33.19 only if no security review is still due for this head; otherwise ACT-33.15 with `security`, which takes the only open place (X15), and the next task waits. ACT-33.10/37.10/37.11 only for a task with `review-geslaagd`. ACT-33.10 only if the last ACT-37.11 on the featurebranch has an outcome (also after ACT-30.12) and no featureworktree exists (XP15). Otherwise skip ACT-33.10, 37.10 and 37.11; they wait for M5. ACT-33.15 for the next task as in M3 |
| M5 After the integration | ACT-37.11 outcome in Jira; ACT-33.13 (successors free) or ACT-34.4 (hersteltaak `Bron: integratiegates`); then the deferred merge: ACT-33.10, ACT-37.10 and ACT-37.11 (AGT-32 part) for the first waiting task by queue order | Goes at the front of M4 if a review ends before M5 got its own order. At most one merge per integration outcome; the ACT-33.10 condition of M4 holds |

**Own orders** (not bundled): ACT-37.6, ACT-37.7, ACT-37.12, ACT-36.7, `in-test` off at XP12 nee or FAIL-VOORGANGER, PRC-30 steps, PRC-34 steps, ACT-38.x, Loop 1 steps, VR and BES comments.

**Stand hard:** AGT-32 only finishes a list that was already running, and records the pause (ACT-25.10).

**Per task** on the happy path: M1, M2, M3, M4, plus one M5 per merge (usually inside a later M4).
