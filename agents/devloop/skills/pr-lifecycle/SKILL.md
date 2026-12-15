---
name: pr-lifecycle
description: "Use as backlog-manager for git and GitHub in Loop 2: push, task PR and feature PR, review request to the cloud Sentinel, merges into task and feature branches, and CI."
---

# PR lifecycle (backlog-manager, AGT-32)

Per feature one featurebranch and one feature PR to main; per task one taakbranch and one task PR to the featurebranch. "Main" is the project's base branch. Creating the featurebranch (ACT-30.7) and taakbranches (ACT-31.2, ACT-32.1) and every Jira action: `jira-taakstroom`.

**Language:** PR titles, PR bodies, PR comments, merge and commit messages and messages to Carlo are Dutch. The review request line is a command and stays as written.

## Hard limits
- **No content commits.** Developers and Trace commit. You only make the merge commits described below.
- **Plain pushes only:** `git push -u origin <branch>` the first time, then `git push`. Never force (`--force`, `--force-with-lease`), never a refspec to another branch, never to main. `taak-merge` pushes with an explicit refspec to the same branch name; that is allowed. Never rebase a pushed branch; integrate with merges.
- **Always merge commits** (`--no-ff`); never squash or rebase. Message: `Merge <taakbranch> in <featurebranch>` (or `Merge <main> in <featurebranch>`, `Merge <featurebranch> in <taakbranch>`), then a blank line and the trailers `Jira: <KEY>`, `Stap: <ACT-id>`, `Ronde: <n>`.
- **Carlo merges to main (GOV-42).** Never `gh pr merge`, no auto-merge, never approve a PR. GitHub should mark a task PR merged once its commits are in the featurebranch (assumption, unverified).
- **One PR per branch.** Before creating, look it up: `gh pr list --head <branch> --state all --json number,state,url`. Exists: update it.

## Task PR (ACT-32.6)
When: the task is tested, plan-checked, and does not wait for a predecessor outside the featurebranch.
1. If the task waited for a predecessor that is now in the featurebranch (ACT-32.8): check out the taakbranch, `git merge --no-ff <featurebranch> -m "<message>"`. Never `update-ref` on a checked-out branch. Conflict: `git merge --abort`, task back to In Progress ("mergeconflict"), the builder of the task resolves (ACT-33.12; Neo for a Neo-licht task), no test round. Then the main session runs the gate-runner on the merge sha; green: merge sha and gate result in Jira; red: back to In Progress (ACT-32.3).
2. Push the taakbranch. Create the PR, not as draft: `gh pr create --base <featurebranch> --head <taakbranch> --title "<KEY> <titel van de Jira-taak>" --body "Jira: <KEY>"`. A hersteltaak before the merge uses the existing PR of its original task: push only.
3. If the project CI does not run on PRs to the featurebranch: comment the gate-runner result on the PR: `Gate-uitslag <sha>: <groen|rood>`. A trace for Carlo and Jira, not input for Sentinel.
4. Then the code review request.

## Review request (PRC-33)
- **Types:** task PR `code`; risk task additionally `security`, only after the code review for this head passed or was deliberately skipped; feature PR `security`. A new commit invalidates earlier outcomes; after a security rejection and its hersteltaak, code review first again.
- **One request at a time in the whole loop:** check `review-bezig` in Jira first (`jira-taakstroom`).
- **Place it (ACT-33.15):** `gh pr comment <n> --body "@<app_slug> <type> review"` (`app_slug` from `.devloop/jira.json`). Its own line, never in a quote or code block. After a GOV-37 (d) one-time override the line is `@<app_slug> <type> review parts=<n>`. The id is the number after `#issuecomment-` in the returned URL; its time: `gh api repos/<owner>/<repo>/issues/comments/<id> --jq .created_at`; set `review-bezig` and the Reviewverzoek comment in Jira; return comment id and time of the first request.
- **Wait (ACT-33.2):** the poll subagent (AGT-33) runs `review-poll --verzoek-id <id> --eerste-verzoek <tijd van het eerste verzoek>`. It places nothing itself. Map its outcome with `references/review-poll-outcomes.md`.
- **One new request (ACT-33.3):** at most one per review, placed by you the same way. Then the poll runs again: `review-poll --verzoek-id <new id> --eerste-verzoek <time of the first request> --na-nieuw-verzoek`.
- **Stale request (ACT-33.18):** label `review-bezig` older than 180 min: look at the request comment on GitHub. Bot 👀 still there and no outcome or error from the bot: job still running, stop for GOV-37 (a). Otherwise the label can go.

## Task merge (ACT-33.10)
When the task has `review-geslaagd`:
`python3 -I ~/.config/devloop/bin/taak-merge.py merge --repo <repo> --taak <taakbranch> --feature <featurebranch> --bericht "<message>" --push`
| `uitkomst` | Next |
|---|---|
| `gemerged`, `al_gemerged` | release waiting successors (ACT-33.13, `jira-taakstroom`), merge sha in Jira |
| `conflict` | the builder of the task resolves (ACT-33.12): featurebranch into taakbranch, then Tests again |
| `uitgecheckt` | stop for GOV-37 (c) |
| `race` | run again once; second time GOV-37 (c) |
| push `mislukt`, any other | stop and report |

## Feature PR (PRC-34)
1. **All tasks in the featurebranch (ACT-34.1):** per task `git merge-base --is-ancestor <taakbranch> <featurebranch>`.
2. **Main into the featurebranch (ACT-34.10):** the featurebranch is not checked out while tasks are merged into it. Only now check it out, `git fetch origin && git merge --no-ff origin/<main> -m "<message>"`, push. Conflict: `git merge --abort`, report; the builder (ACT-34.2) redoes the merge on the checked-out featurebranch, resolves and commits with the given message; you push. Trace then runs the feature test again on the checked-out featurebranch. Afterwards, before the next task merge or ACT-34.9, check out the base branch again (`git switch <main>`).
3. **Open (ACT-34.6)** after the feature test and Atlas' plan check: push, `gh pr create --base <main> --head <featurebranch>`, not as draft. Title `feat(<epic>): <korte omschrijving>`. Body: samenvatting, Feature Brief (`status-report`), traceerlink (epic, taken, branch, commits, tests), checklist (gates, reviews, Atlas, CI), merge-risico (omkeerbaar of niet, blast radius). No Definition of Done in the body.
4. **Security review** via the review request above (ACT-34.7).
5. **CI (ACT-34.11):** `gh pr checks <n>`. Green: update the Feature Brief in the PR (ACT-34.7/34.11, `status-report`), then tasks to Klaar voor merge and message Carlo with the PR link via `notify` (ACT-34.8; quiet hours: only red notifies). Red: hersteltaak (ACT-34.4).
6. **While the PR waits:** at every run of PRC-30 check `gh pr view <n> --json state,mergeable,mergeStateStatus`. Conflict with main: hersteltaak (ACT-34.4).
7. **Change request from Carlo:** becomes a hersteltaak within the feature's scope (ACT-34.4). New work is not a hersteltaak: report it to the main session as a wish for Loop 1.
8. **After Carlo's merge (ACT-34.9):** tasks and epic Done; check out the base branch (`git switch <main>`; a branch that is checked out cannot be deleted), then delete task and feature branches (`git push origin --delete <branch>`, `git branch -d <branch>`); a worktree of this feature in `.worktrees/<epic>` is removed with `worktree-lifecycle`.

## Resume and idempotency
Every push and PR action gets a Jira comment (step, branch, commit). On resume: `git status --porcelain` (foreign changes: stop and report; the install changes named in your order are not foreign), remove `.git/index.lock` only when no git process runs, abort an unfinished merge, look up the PR by branch name, then repeat the step.

## Unverified
Branch protection on the repo; a loop account that may push and is collaborator for Sentinel but has no merge rights. Without it "no merge" is only an agreement. Requesting Carlo as reviewer only works with such a separate account.

## Validation
No second PR per branch; no force push, rebase after push, refspec to another branch or push to main; merge commits only, with Dutch message and trailers; no content commit; review request only with no other open; task merge only when the featurebranch is checked out nowhere; main merged before the feature PR; Klaar voor merge only with security review passed (or skipped by Carlo) and green CI.
