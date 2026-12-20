# Questions, parking and direct questions (PRC-27, ACT-37.7, GOV-37)

Nothing waits for a dialog: you apply a recommended choice, park, or send a message. Only the task (or epic) that waits on Carlo stands still, and what depends on it.

## A question from an agent (PRC-27)
1. **ACT-27.1** Answer it from code, documents, the decision log and open VR (`decision-log`). Found → ACT-27.6.
2. Route what remains (`question-pack`): requirement → Socrates (socrates-licht first); design → Atlas; product → Carlo.
3. **ACT-27.8 Hard?** (with `risk-triggers`; Morpheus may judge the risk). Hard = irreversible or risky (security, data loss, production); a product choice without advice; schema, contract or package outside the plan. A product choice with advice is not hard.
4. **Not hard → ACT-27.9:** apply the recommended choice; you give the VR number, AGT-32 places `VR-<nr>` with status `aangenomen` on the epic and sets `wacht-op-carlo`; the choice goes into the agent's order; ACT-27.6 records a BES `aanname (open)`. Without an epic: no VR, a session message.
5. **Hard → XV3:** a task → park the task; the whole feature → park the epic; no epic → BES `open (wacht)` in `.devloop/besluiten.md` and a session message; the loop waits (ASM-236).
- ACT-31.4 (task without plan, `goedkeuring_gebruiker: open`) goes the same way, without `geblokkeerd`.
- A requirement question from a review (ACT-33.16): `geblokkeerd` on that task until the answer; then design questions to Atlas (X19).
- Loop 1 questions during the build come as messages; that slice's planning waits.

## Parking (ACT-37.7)
Own order to AGT-32: `geparkeerd` on the task or epic; `geblokkeerd`, `wacht-op-akkoord` and `in-bouw` off; comment with the reason and the choices of `overview.md`; successors keep `wacht-op-voorganger`. The place is free: ACT-37.3, then ACT-37.8. Every bounded loop ends here: gates 3, tests 3, Trace failures 3, replans 3, review rounds 2, merge conflicts 2, worktree creation 2, integration repair 3, base or integration gate disruption 2.

## Direct question (GOV-37)
Only for a disruption of the whole loop:
- Jira unreachable twice;
- featurebranch checked out by someone else, `race` twice, push failed twice;
- a failed review (second failure or 180 min) at the next review of another PR in a row;
- the hoofdworktree has foreign changes or is not on the base branch;
- `limiet-poort sessie` refused, or a poort refusal without code twice.
Message in the session (and a VR on the epic): what happened, what was tried, recommended choice. Choices: **opnieuw** → the step of the disruption; **pauzeren** → ACT-25.7. Merges (or the whole loop) wait.

## Message form
Dutch, short: what happened, what was tried, what fails, recommended choice, options. Every question starts with "Het gaat om".
