# Decisions, questions and VR

## Carlo decides
| Decision | When | Options and next step |
|---|---|---|
| GOV-32 | cold start | start, or nothing starts |
| GOV-37 | a limit in `SKILL.md` reached; non-technical disagreement | extra round or ask again (limit counter restarts; the extra round after (b) goes via step 3 of `build.md` with a new taakbrief and Neo-diep); stop or plan change: as GOV-38 "plan change" |
| GOV-37 (a) | review failed twice, 180 min, old request still running | ask again; stop (or wait for the running job) |
| GOV-37 (b) | P0/P1 after 2 herstelrondes | extra round (Neo-diep); stop; keep a security risk: GOV-47 |
| GOV-37 (c) | featurebranch checked out at task merge | retry after freeing; stop |
| GOV-37 (d) | `too_big` | split; one-time override with `parts=<n>`; continue without this review |
| GOV-38 | schema, contract or package outside the plan; Atlas: big deviation or plan gap | accept → go on at the step after the check that raised it, Atlas writes a plan change request outside the loop; code back → task to In Progress (task) or hersteltaak (review, feature); plan change or stop → AGT-32 sets `geblokkeerd` with comment "planwijziging via Loop 1" (or "gestopt"), the loop goes on with other tasks, the plan change runs in Loop 1 |
| GOV-42 | feature-PR on Klaar voor merge | merge (`state: MERGED`); changes become "Herstel feature n" |
| GOV-46 | model above the approved limit | heavier model for that step; standard model or GOV-37 |
| GOV-47 | a security finding of Sentinel that stays open (cannot be fixed in the feature, or Carlo keeps it at GOV-37 b) | accept: logged with `decision-log`, the review counts as overgeslagen with that reason; reject: fix (hersteltaak) |
| GOV-48 | frontend with mock data | approve; back to the build |

## Question for Carlo
One VR per decision: AGT-32 places it (`status-report`) with the content and recommended choice you give him; you ask the question in the session. Dutch; at least two options with consequences. Red at once, the rest at the next stop point. Without an epic, or with Jira unreachable: ASM-236 (session and `.devloop/besluiten.md` only; AGT-32 places the VR as soon as there is an epic and Jira works again). A question about a Done epic gets a VR on that epic. The Feature Brief and the message at Klaar voor merge are AGT-32's.

## Questions (PRC-27)
- First answer from approved sources yourself; then sort: product question to Carlo, requirement question to Socrates, technical to Atlas.
- Bundle remaining questions with `question-pack`: every question starts with "Het gaat om", with why, blocking and risky; budget 6; a default answer only for technical and reversible questions.
- Search the decision log before asking (`decision-log`); record every answer, escalation decision and marked assumption there.
- The task that waits gets `geblokkeerd` (AGT-32); only that task stands still.

## Escalation message
Dutch, short: what happened, what was tried, what fails, recommended choice, options. A final message that waits for Carlo has status "wacht op antwoorden".
