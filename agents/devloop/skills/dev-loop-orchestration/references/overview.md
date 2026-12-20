# Overview and answers (PRC-38, GOV-49)

**When** (not after every parking): end of the slice (XP18, together with PRC-34); stilstand (XP17), with an alert; on Carlo's request. A session message, never a dialog.

**ACT-38.1 Compose** (`question-pack`, `status-report`): VR with status `aangenomen`; parked tasks and epics with their choices; tasks with `wacht-op-akkoord`; tasks waiting on Loop 1 (terug naar Atlas, gestopt); stuck review requests; disruptions; pause; waiting Loop 1 questions; an open planbranch without a feature. Sorted by consequence; closed VR not again. AGT-32 posts it on the epic. Nothing to judge → no GOV-49, ACT-34.8 may.

**GOV-49 open** (no label; from Jira): the epic has `wacht-op-carlo`, or a parked task or epic, a task with `wacht-op-akkoord`, or an open antwoordtaak.

## Per answer
1. **ACT-27.6** BES `besloten` (`decision-log`); an `aanname (open)` becomes `besloten`.
2. **VR** → **ACT-38.2** AGT-32 closes it through the BES; `wacht-op-carlo` off when no VR is open. **XO2** The answer differs from the applied choice → **ACT-38.3** Morpheus writes the antwoordtaak text → **ACT-38.4** AGT-32 first searches the marker "Antwoord VR-n"; none: "Antwoord VR-n" under the epic, link `Antwoord`, In Progress, on Carlo, `devloop`, `herstel-voorrang`; the task with the choice not yet merged becomes its predecessor. Does not count for the limit of 3. Then ACT-30.11.
3. **Parked task or epic** → **XO3:** keep a security finding → GOV-47; heavier model → GOV-46; else **ACT-38.5**: release (`geparkeerd` off, decision and start step in a comment, limit counter restarts, round number continues; then ACT-30.11) or stop (`geparkeerd` and `herstel-voorrang` off, `geblokkeerd` with the reason, successors `geparkeerd` "voorganger gestopt", the feature waits for a plan change).
4. `wacht-op-akkoord` → the answer goes to GOV-48 (`ui-route.md`).
5. A point Carlo skips stays open for the next overview. **XO5** No open VR, parked task or epic, or open antwoordtaak → ACT-34.8 may; check again after every merge.

"Via ACT-37.6 (<start step>)" below = AGT-32 sets `herstel-voorrang`; the task waits for a build place and starts at that step (XP4).

## Choices per parking reason
| Reason | Choices → next |
|---|---|
| Gates 3 times red, tests 3 times failed, Trace 3 times out, 3 replans, Neo-diep stopped | extra round → via ACT-37.6 (bouwround) with Neo-diep (Trace failures: ACT-37.13); stop; plan change |
| Design review or GOV-48 3 times not approved (frontend) | extra round → via ACT-37.6 (niet akkoord); stop; plan change |
| Design review 3 times failed (backend) | extra round → via ACT-37.6 (resume with decision); stop; plan change |
| Gate-runner exit 2 | changed script approved or cause fixed → ACT-31.6 again; extra round; stop |
| Secret found | extra round (secret out of the commits); stop |
| Schema, contract or package outside the plan (builder) | accept or code back → via ACT-37.6 (resume with decision); plan change or stop |
| Grote afwijking after the test (ACT-32.5) | accept → ACT-32.6; code back → via ACT-37.6 (bouwround); plan change or stop |
| Grote afwijking from the review (ACT-33.11) | accept → findings; code back → hersteltaak; plan change or stop |
| P0/P1 after 2 rounds (task; feature PR: epic) | extra round with Neo-diep → hersteltaak; keep the security finding → GOV-47 (accept → ACT-33.9; reject → hersteltaak); stop |
| Review failed twice or 180 min | ask again → ACT-37.9; plan change; stop |
| Task PR te groot | again in more parts (only if n ≤ 12) → ACT-37.9 with `parts=<n>`; split via Atlas (plan change); continue without this review → ACT-33.9 (counts as done for this head; risk for Carlo) |
| Feature PR te groot (again after the override, or n > 12) | plan change (Atlas splits into two feature PRs); continue without this review → ACT-33.9; stop. No "ask again" |
| Worktree creation failed twice | again after repair → ACT-37.4; stop |
| Model above the limit (GOV-46) | approve → via ACT-37.6 (bouwround) with that model; reject → standard model: extra round or stop |
| Second merge conflict | extra round → via ACT-37.6 (mergeconflict); stop |
| Hard question at a task | answer → via ACT-37.6 (bouwround, no round counted); a requirement question from a review → X19 |
| Design missing | design delivered → via ACT-37.6 (ontwerp geleverd) |
| Installation failed | again after repair → via ACT-37.6 (installation again); drop the package (plan change); stop |
| Predecessor stopped | release after the plan change → ACT-30.11; stop |
| Nacontrole taakworktree deviates | repaired → back to its step; stop |
| Graaf ongeldig (X10) | plan change; stop |
| Vingerafdruk klopt niet (XP23), with the diff | plan change; stop; huidige tekst accepteren → AGT-32 comments `vingerafdruk <sha>`, you run `itemplan.py vergelijk --accepteer .devloop/<E>/<T>/item.md --vingerafdruk <sha>`, then release |
| Feature te groot (X12) | plan change to split (recommended); toch bouwen → AGT-32 sets `grootte-akkoord`, release (ACT-30.11, X10, X12 ja; Sentinel reviews in more parts per ASM-255); stop |
| DoD van de feature ongeldig (X8) | plan change; stop; huidige tekst accepteren (as XP23, for the epic item) |
| Planbranch missing or conflict (ACT-30.7) | again (AGT-32 pushes the planbranch again, or the conflict is resolved as at ACT-34.10); plan change; stop |
| Base move failed twice (ACT-30.12) | again; stop the feature |
| Epic: base red, exit 2 or disruption twice (X9) | again after repair or changed script approved → ACT-30.10; stop the feature |
| Epic: hard question | answer → PRC-34 resumes where it stopped |
| Epic: featuretest, CI or conflict 3 times, or integration repair 3 | extra round → ACT-34.4 (counter restarts); stop the feature |
| Epic: integration gates disruption twice or exit 2 | again or changed script approved → ACT-37.11; stop the feature |
| Epic: grote afwijking at the feature check | accept → ACT-34.6; code back → ACT-34.4; plan change or stop |
| Terug naar Atlas, gestopt (waiting on Loop 1) | info only; after the plan change ACT-30.11 |
| Open planbranch without a feature | wait for the next slice (default); Carlo merges it himself; delete |

"Plan change" = Loop 1 via the plan-change entry; afterwards ACT-30.12 (new planbranch commits) or ACT-30.13.
