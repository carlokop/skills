# UI route: frontend first with mock data (PRC-36)

For a task with `ui_impact` minor or major. No backend work for a screen Carlo has not seen as a working frontend with mock data. The backend task is linked "wordt geblokkeerd door" its frontend task and waits with `geblokkeerd`. Impeccable only for frontend tasks.

1. **ACT-36.8** You compare: design system and design delivered, or does the screen resemble an approved screen (same kind of page, same parts, other content)? Yes → step 3. No or doubt (doubt counts as no) → step 2.
2. **ACT-36.1** Ask Carlo for the design (PRC-27, `escalation.md`); AGT-32 sets `geblokkeerd` and removes it when design system, prototype or pages arrive (ACT-36.2); then step 1.
3. **ACT-36.4** Neo builds the frontend with mock data, `impeccable` in `Skills:`; input taakbrief, paginabrief, design or similar screen, design system. Commits.
4. **ACT-36.5** `memory-check`, then `ui-gates` (a11y, 3 viewports, console, budget; browser only `--isolated`; `ui-gates-r<n>/`). Tool missing: tell Carlo and ask whether to continue.
5. **ACT-36.6** Trace design review (`impeccable` critique and audit, `accessibility-review`) with only paginabrief, design, design system and screenshots, never the builder's reasoning: PASS or FAIL (`ontwerpreview-r<n>.md`). FAIL fewer than 3 times → step 3; 3 times → GOV-37.
6. **GOV-48** PASS: Carlo judges the working screen (link or screenshots per viewport, design review outcome). Approved → step 7. Not approved fewer than 3 times → step 3; 3 times → GOV-37 (extra round → step 3, counter restarts; stop).
7. **ACT-36.7** AGT-32 removes `geblokkeerd` from the backend task (already In Progress) with a comment; the frontend task goes to ACT-31.7 (Tests).

**Backend task after the akkoord.** It runs through PRC-31 as a normal task. It may adjust the approved screen a little. If its diff touches the screen, run steps 4-5 for it too before Tests; a design review FAIL sends it back to the builder (3 times: GOV-37).

The loop never changes the design system. Residual risk: Carlo's own design gets no independent check; only the built screen is checked.
