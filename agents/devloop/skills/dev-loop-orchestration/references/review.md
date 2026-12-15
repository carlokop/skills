# Review handling (PRC-33)

Starts for a task-PR with type `code` (ACT-32.6, or routing: In Review without a review for this head), a risk task-PR with type `security` after a passed code review (ACT-33.14), or the feature-PR with type `security` (ACT-34.7). The cloud Sentinel (external) reviews; there is no fallback to the local Sentinel.

## Rules
- Never two review requests at once, also not across features. At most one new request per review.
- "Done" holds per head: a new commit invalidates earlier outcomes. After `changes`, Sentinel reviews the whole PR again if it has no `approved` of that type yet, otherwise from the last passed review.
- Herstelrondes per PR = hersteltaken linked `Herstel` to the task (task-PR), or to the epic with the comment `Bron: securityreview` (feature-PR, "Herstel feature n"); AGT-32 counts, you ask. After a GOV-37 decision the count restarts.
- Every path that ends a request goes through ACT-33.17 (label off, outcome comment with the Jira template of `jira-taakstroom`: geslaagd, afgekeurd, onvolledig, overgeslagen, mislukt, tijd op or te groot); a re-request within the same review keeps the label.

## Steps
1. **X15** AGT-32: is there a `review-bezig` label anywhere in the Jira project? Younger than 180 min: wait. Older: ACT-33.18, AGT-32 checks GitHub for a running job (👀, no outcome): none → label off, back to X15; still running → GOV-37 (a), where only "stop" or "wait until the job ends" make sense.
2. **ACT-33.15** AGT-32 posts the own line `@<APP_SLUG> <type> review` (with `parts=<n>` only after an override in GOV-37 d), sets `review-bezig` on the task or epic, and writes the request comment (time, type, PR, head, comment id or URL). He returns the comment id and the time.
3. **ACT-33.2** Start AGT-33 in the background with `review-poll poll --repo <r> --pr <n> --type <type> --head <sha> --app-slug <APP_SLUG> --verzoek-id <id> --eerste-verzoek <time of the first request>`; after the one re-request add `--na-nieuw-verzoek` (no 5-minute limit, 180 min still from the first request). The script places nothing. AGT-33 runs it as a background command and ends with its JSON; you get that as a task notification. On resume, AGT-32 reads id, first time and whether a re-request was made from the request comments, and you start the poll again.
4. **While waiting** you may: build and test other tasks of the feature (Neo and Trace one after the other in the hoofdworktree), Jira work through AGT-32, questions to Carlo. Not: commits on the branch under review, another review request, a task merge or PRC-34 for this feature. In step mode, stop and show "wacht op review".
5. **X1, X16, X0** Map the poll result (`pr-lifecycle/references/review-poll-outcomes.md`):

| Poll result | Next |
|---|---|
| `geen_eyes`, `fout`, `eyes_weg`, `onvolledig`, `skip_niet_geslaagd`; outcome `incomplete` or no valid marker (ONVOLLEDIG) | first failure: ACT-33.3 |
| `fout_herhaald`, `eyes_weg_herhaald`, `onvolledig_herhaald` (run with `--na-nieuw-verzoek`) | close (mislukt or onvolledig) → GOV-37 (a) |
| `too_big` | close (te groot) → GOV-37 (d) |
| `tijd_op` (180 min after the first request) | close (tijd op) → GOV-37 (a) |
| `skip_geslaagd` (earlier `approved` for this head) | close (geslaagd) → step 9 |
| `ontvangen` with verdict `approved` or `changes` | ACT-33.4, close (geslaagd or afgekeurd) → step 6 |
| `gh_fout` | label stays; treat as GitHub unreachable: wait, tell Carlo, poll again; second time GOV-37 (a) |
| `INVOERFOUT` | fix the call; nothing was placed |

   ACT-33.3: AGT-32 posts one new request and returns its id; label stays, time in a comment; then step 3 with the new `--verzoek-id`, the same `--eerste-verzoek` and `--na-nieuw-verzoek`. ACT-33.4: `verdict-normalization` (verdict from the marker; critical = P0, high = P1, medium = P2, low and info = P3; "Open vragen" split; notes and parts for Jira).
6. **X8 Open vragen.** Only design or rule files: ACT-33.11 Atlas (Atlas mode): aanvaardbaar → step 7; code terug → step 8; planafwijking → GOV-38 (accept → step 7). Requirements or criteria (maybe also design): ACT-33.16, question via PRC-27 to Socrates (`escalation.md`); AGT-32 sets `geblokkeerd` on that task only and removes it after the answer. A deviation from a criterion becomes a finding that is always fixed. Also design questions (X19): then Atlas.
7. **X2 Findings.** None → step 9. Two rounds done: only P2/P3 → step 9, skipped with the fixed reason "niet hersteld: maximum van 2 herstelrondes bereikt"; P0/P1 → GOV-37 (b) (extra round → step 8 with Neo-diep; stop). Otherwise ACT-33.5: task-planner `review-triage` per P2/P3 (echt, onterecht, bewust; design issue → Atlas); P0/P1 always in the hersteltaak. Something to fix → step 8, nothing → step 9. A security finding that cannot be fixed within the feature, or that Carlo wants to keep at GOV-37 (b): GOV-47.
8. **ACT-33.6/33.7** task-planner describes the hersteltaak; AGT-32 creates "Herstel n" under the epic, link `Herstel` to the original task, In Progress, on Carlo; the original stays In Review with `geblokkeerd`; a comment on the PR. Feature-PR: "Herstel feature n", linked to the epic, first comment `Bron: securityreview` (`feature.md` step 9). Then PRC-31, 32 and a new review on the same PR.
9. **ACT-33.9** AGT-32 writes the review outcome in Jira: type, head, outcome, skipped P2/P3 with reason, notes, parts.
10. **X13** Risk task (brief `risico_triggers`) and security not yet passed or skipped for this head: ACT-33.14, type `security`, back to step 1. After a security rejection and its hersteltaak, the code review comes first again.
11. **X10** Feature-PR: back to `feature.md` (ACT-34.11). Task-PR: ACT-33.19, AGT-32 sets `review-geslaagd` on the original task; a hersteltaak goes to Done and `geblokkeerd` comes off.
12. **ACT-33.10** AGT-32 runs `taak-merge merge --repo <hoofdworktree> --taak <taakbranch> --feature <featurebranch> --bericht "<Dutch merge message with trailers>" --push` (message `Merge <taakbranch> in <featurebranch>` plus the trailers of `local-files.md`):
    - `gemerged` or `al_gemerged`: ACT-33.13, AGT-32 removes `wacht-op-voorganger` from successors now in the featurebranch; each goes to ACT-32.8 (`test.md`).
    - `race`: run once more; again `race`: GOV-37 (c).
    - `uitgecheckt`: GOV-37 (c) (retry after freeing → this step; stop).
    - `conflict`: ACT-33.12, the builder of the task (Neo for a Neo-licht task) merges the featurebranch into the taakbranch, resolves, commits; then ACT-31.7 (Tests), PRC-32 and a new review.
    - push `mislukt` or another refusal: stop, the local ref stays; GOV-37 with the error (plain push again, or stop).
13. **X7** All tasks except hersteltaken `review-geslaagd`: PRC-34 (`feature.md`); otherwise wait for the others.

GOV-37 (a): ask again → step 1; stop → end. GOV-37 (d): split (Atlas and the loop split the feature into two feature-PRs), one-time override with more parts → step 1, or continue without this review → step 9 (counts as done for this head; risk for Carlo).
