# Review, merge and integration gates (PRC-37 with PRC-33)

The cloud Sentinel reviews; there is no fallback to the local Sentinel. Types: task PR `code`; a risk task (brief `risico_triggers`) also `security` after its code review passed; feature PR `security`.

## Rules
- Never two review requests at once in the project, also not across features (X15). At most one new request per review.
- An outcome holds per head: a new commit invalidates it.
- Herstelrondes per PR: at most 2 (AGT-32 counts the `Herstel` links). A failure or ONVOLLEDIG is no herstelronde.
- Every path that ends a request goes through ACT-33.17 (label off, Reviewuitkomst comment).

## Steps
1. **ACT-37.9 Choose.** From tasks In Review without a review for their head, security reviews due, requests after a decision, and a feature PR after `too_big`: the first by queue order. Not in stand hard. Then ACT-33.15 in M3 or M4 (`moments.md`); AGT-32 returns comment id and time of the first request.
2. **X15 one request.** `review-bezig` anywhere younger than 180 min: wait. Older: ACT-33.18, AGT-32 checks GitHub; no running job → label off, go; still running → stuck request (step 4, `--vastzittend`).
3. **ACT-33.2 Poll** in the background (you, no agent):
   `review-poll.py poll --repo <owner/repo> --pr <n> --type <code|security> --head <sha> --app-slug <APP_SLUG> --verzoek-id <id> --key <K> --hoofdworktree <H> --eerste-verzoek <time of the first request> [--na-nieuw-verzoek]`
   `<K>` = task key (task PR) or epic key (feature PR). Check each value before use: repo `owner/repo`; PR and id numbers; type `code` or `security`; head 40 or 64 hex; ISO 8601 time; slug `[a-z0-9-]`. Never `--interval`, `--eyes-grens` or `--max`. On resume AGT-32 returns id, first time and whether a re-request was made; restart only when `stand` shows no review-poll with that `verzoek_id`.
4. **Stuck request** (old job still running, or GitHub unreachable twice): label stays; the same command with `--vastzittend` instead of `--eerste-verzoek`/`--na-nieuw-verzoek`. Building and testing go on; merges and successors wait.
5. **While waiting** other tasks build and test; no commits on the branch under review, no other request, no merge of this task.
6. **Outcome** → `pr-lifecycle/references/review-poll-outcomes.md`. A valid outcome → `verdict-normalization`. ACT-33.3 (one new request) keeps `parts=<n>` if the first had it; after an override no further request.

## too_big (ASM-255)
- **Feature PR, first `too_big`** (request line without `parts=`): n = field `parts` of the outcome, else ⌈`lines` / 400⌉. n ≤ 12 → close (te groot), then ACT-37.9 places one new request `@<app_slug> security review parts=<n>` with the same `--eerste-verzoek`; this is the one new request of this review, any failure after it is the second failure. The poll of the override request runs with `--na-nieuw-verzoek`. n > 12, n unknown, or `too_big` again after the override → epic parked "feature-PR te groot".
- **Task PR:** close (te groot), task parked "taak-PR te groot". Does not count for "two failed reviews in a row".
- Choices for Carlo: `overview.md`.

## XP14 Review outcome
| Outcome | Next |
|---|---|
| passed for this head, no open questions | ACT-33.9; risk task without passed security for this head → ACT-37.9 with `security`; else ACT-33.19 (`review-geslaagd`) and step 7 |
| Open vragen | design or rule files → ACT-33.11 Atlas (a question about plan documents from the planbranch is a known note, not for Atlas): aanvaardbaar → findings; code terug → hersteltaak; grote afwijking → park. Requirements or criteria → ACT-33.16 via PRC-27 (`escalation.md`) |
| findings, fewer than 2 rounds | P0/P1 always fixed; P2/P3 → Morpheus `review-triage` (ACT-33.5). Something to fix → ACT-33.6/33.7: Morpheus writes, AGT-32 creates "Herstel n" (feature PR: "Herstel feature n", `Bron: securityreview`) with `herstel-voorrang`; the original stays In Review; ACT-30.11, then the lanes |
| 2 rounds done, only P2/P3 | skipped with "niet hersteld: maximum van 2 herstelrondes bereikt" → ACT-33.9 |
| 2 rounds done, P0/P1 | park (task; feature PR: epic) |
| second failure, or 180 min (`tijd_op`) | park; the same failure at the next review of another PR → direct question (GOV-37) |
| `too_big` | section above |
| security finding that cannot be fixed in the feature | park; Carlo decides GOV-47 in the overview |

7. **ACT-33.10 Task merge** (in M4 or M5): `taak-merge.py merge --repo <H> --taak <taakbranch> --feature <featurebranch> --bericht "<Merge <taakbranch> in <featurebranch> + trailers>" --push`. **XP15:**
   - `gemerged`, `al_gemerged` (also pushes) → ACT-37.10 `opruim --repo <H> --pad <W> --branch-verwijderen` (`herstel-voorrang` off), then ACT-37.11;
   - integration gates of the previous merge still running, or `uitgecheckt` with the featureworktree path → wait, retry at M5;
   - `conflict` first time → ACT-37.6 (start step mergeconflict); second time → park;
   - `uitgecheckt` elsewhere, or `race` twice → direct question (GOV-37);
   - push `mislukt` first time → push again without a new merge; second time → direct question.
8. **ACT-37.11 Integration gates.** AGT-32 `verzet --repo <H> --epic <E> --sha <featurebranch sha>` (`loopt_nog`: wait); you `installeer`, then the snelle set (`build.md`). **XP16:**
   - green with `vrijgave-open` → ACT-30.13; green → M5 with ACT-33.13 (successors whose predecessors are all merged lose `wacht-op-voorganger`), then ACT-37.3;
   - red without an open hersteltaak `Bron: integratiegates` → ACT-34.4 (successors wait); red with one open → wait; red when 3 hersteltaken `integratiegates`/`voorgangerstest` together exist → epic parked;
   - disruption first time → again; second time or exit 2 → epic parked.
9. **ACT-37.8 Completion.** Before declaring stilstand run ACT-25.9 again; with two features also `worktree-lifecycle controleer` (ACT-35.8). **XP17:** all tasks (without herstel- and antwoordtaken) merged, integration green for the current featurebranch sha, epic not parked and not on Klaar voor merge or Done → XP18 (`feature.md`); something still runs without Carlo → end of this lane; otherwise stilstand → `overview.md` with an alert.
