---
name: pr-lifecycle
description: "Use for git, GitHub and the worktree tools of one slice (PRC-39): the slice branch and work folder (main session), and for the slice-build agents slice-pr and basis: push, slice-PR to main, main into the slice branch, CI, review requests to the cloud Sentinel, cleanup after the merge. Never a merge."
---

# PR lifecycle (slice)

Per slice one branch `slice/SL-n` in its own work folder `.worktrees/SL-n-feature` and one slice-PR to main. "Main" is the project's base branch. `<H>` = hoofdworktree; it stays on main, never check out a branch there. Jira: `jira-taakstroom`.

**Language:** PR titles and bodies, PR comments, commit and merge messages and messages to humans are Dutch. The review request line is a command and stays as written.

## Who
| Step | Who |
|---|---|
| ACT-39.3 branch and work folder, ACT-39.21 cleanup | main session (AGT-08) |
| ACT-39.13 push and slice-PR, ACT-39.22 main into the branch, ACT-39.16 CI, ACT-39.14 review requests | workflow agents of `slice-build` (AGT-35: slice-pr, basis, ci, review-code, review-security); a merge conflict is resolved by Neo |
| ACT-39.20 merge of the slice-PR | **a human only** |

## Hard limits
- **Commits:** only Trace (red tests), Neo (build, fixes) and the merge commit of ACT-39.22. Never a commit by a PR or review agent.
- **Plain pushes only:** `git push -u origin slice/SL-n` the first time, then `git push`. Never force, never a refspec to another branch, never to main. Never rebase.
- **Merge commits** (`--no-ff`), never squash.
- **Never merge:** no `gh pr merge`, no auto-merge, never approve a PR.
- **One PR per branch.** Look it up first: `gh pr list --head slice/SL-n --state all --json number,state,url`.
- **Folders:** in a work folder always `cd <absolute path> && git …`; never `git -C`.

## Branch and work folder (ACT-39.3, main session)
`git fetch origin` once (ACT-39.1). Then, as `python3 -I ~/.config/devloop/bin/worktree-lifecycle.py …`:
1. `featurebranch --repo <H> --branch slice/SL-n --basis <main>`: the branch on the basis.
2. `maak-feature --repo <H> --epic SL-n --branch slice/SL-n [--env-van <H>/.env]`: `.worktrees/SL-n-feature`, port block, env file.
3. `installeer --repo <H> --pad <H>/.worktrees/SL-n-feature --key SL-n --log-dir <H>/.devloop/SL-n-installatie`.
Any refusal (`loopt_nog`, `uitgecheckt_elders`, `geen_vrij_poortblok`, `vuil`, …): stop and report; never retry with other options.

## Slice-PR (ACT-39.13)
1. Push `slice/SL-n`; make the slice-PR to main, not as draft; look the PR up first and update it when it exists.
2. `gh pr edit` fails here (GraphQL projectCards): update with `gh api -X PATCH repos/<repo>/pulls/<n> -f body=…`.
3. **PR text:** what the slice builds; a table AC → test → result; the assumptions from the spec; the open questions. **No review outcomes and no other assessments** in the text (Sentinel treats them as influence). End with `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
4. Report number, head sha, changed lines (`git diff --numstat origin/main...HEAD`, without lockfiles) and `parts = ceil(lines / 400)`, no upper limit.

## Main into the branch (ACT-39.22)
Only when no review has run yet and `origin/main` is past the basis (`git merge-base --is-ancestor origin/main HEAD`): `cd <W> && git merge --no-ff origin/main`; fetch nothing. Conflict: `git merge --abort`, report; it becomes a fix round. After a merge the control (gates, guard, AC-verification) runs again.

## CI (ACT-39.16, before the reviews)
Wait through a tool with a lopend-merkteken (not a bare `gh pr checks --watch`). Failed checks: one repeat (`gh run rerun <run-id> --failed`); a check green only at the repeat is reported as flaky. Hung (30 min) or not started: one restart, then GOV-37. "No CI" counts only with `zonder_ci`.

## Review requests (ACT-39.14)
- Order: first `@<app_slug> code review`; `@<app_slug> security review` only after a code review that is approved without P0/P1 (not incomplete, too_big or failed). After a fix round: a new head, so the code review first. Each request on its own line, never quoted; the first without `parts=`.
- The id is the number after `#issuecomment-` in the returned URL. Wait with `review-poll.py poll --repo <owner/repo> --pr <n> --type <code|security> --head <sha> --app-slug <app_slug> --verzoek-id <id> --key SL-n --hoofdworktree <H> [--eerste-verzoek <time> --na-nieuw-verzoek]`. Check each value before use (repo `owner/repo`; numbers; head 40 hex; ISO time; slug `[a-z0-9-]`).
- Waiting: after Sentinel's start marker the expected duration + 15 min; from request to start marker at most 180 min; 👀 within 5 min. Until review-poll knows the start marker, slice-build passes `--max`.
- **One new request** per review and head, for a temporary failure; `too_big`: one new request with `parts=<n>` from the marker. `limit`, `refusal`, `closed` and a second failure: no request, report (`dev-loop-orchestration`).

## After the merge (ACT-39.21, main session)
`worktree-lifecycle.py opruim --repo <H> --pad <H>/.worktrees/SL-n-feature --archief <dir>` (`--archief` only when `.devloop/` exists in the folder); then delete the local branch (`git branch -d slice/SL-n`, separately).

## Unverified
Branch protection on the repo; a loop account without merge rights. Without it "no merge" is only an agreement and the local deny on `gh pr merge` (OPEN-254). Whether workflow agents may run `git push` and `gh` without asking (OPEN-246).

## Validation
No second PR per branch; no force push, rebase, refspec to another branch or push to main; merge commits only; no review outcome in the PR text; the second review only after an approved code review; never a checkout in the hoofdworktree; never a merge by an agent.
