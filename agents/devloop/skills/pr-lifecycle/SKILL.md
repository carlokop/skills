---
name: pr-lifecycle
description: "Use for git, GitHub and the worktree tools of one slice (PRC-39): slice branch and work folder (main session), and for the slice-build agents slice-pr and basis: push, slice-PR to the basisbranch, basisbranch into the slice branch, CI, review requests to the cloud Sentinel, noticing the merge and the cleanup after it. Never a merge."
---

# PR lifecycle (slice)

Per slice one branch `slice/<slice-id>` in its own work folder `.worktrees/<key>-feature` and one slice-PR to the basisbranch. `<H>` = hoofdworktree; stays on the basisbranch, never check out a branch there. Jira: `jira-taakstroom`.

- **basisbranch** = the default branch of origin (`main` or `master`). Determine: `git symbolic-ref --short refs/remotes/origin/HEAD` without `origin/`; not set: `git ls-remote --symref origin HEAD` (the line `ref: refs/heads/<name>`); both empty: stop and ask the human. Never assume `main`.
- **`<slice-id>`** = the id from the sliceplan and `args.slice`, without prefix (`F2`, `4a`). Title of the slice task `SL-<slice-id> <titel>`; spec `docs/slices/<slice-id>.md`; branch `slice/<slice-id>`. The prefix `SL-` is only in the Jira title.
- **`<key>`** = the Jira key of the slice task (`FC-6` for F2): the key of the work tools (`--epic`, `--key`) and in the work folder `.worktrees/<key>-feature`. Slice-build gets it as `args.key`.

**Language:** PR titles and bodies, PR comments, commit and merge messages and messages to humans are Dutch. The review request line is a command and stays as written.

## Who
| Step | Who |
|---|---|
| ACT-39.3 branch and work folder, ACT-39.21 cleanup | main session (AGT-08) |
| ACT-39.13 push and slice-PR, ACT-39.22 basisbranch into the branch, ACT-39.16 CI, ACT-39.14 review requests | workflow agents of `slice-build` (AGT-35: slice-pr, basis, ci, review-code, review-security); a merge conflict is resolved by Neo |
| ACT-39.20 merge of the slice-PR | **a human only** |

## Hard limits
- **Commits:** only the human (packages from the plakblok), Trace (red tests), Neo (build, fixes) and the merge commit of ACT-39.22. Never by a PR or review agent.
- **Plain pushes only:** `git push -u origin slice/<slice-id>` first time, then `git push`. Never force, never a refspec to another branch, never to the basisbranch. Never rebase.
- **Merge commits** (`--no-ff`), never squash.
- **Never merge:** no `gh pr merge`, no auto-merge, never approve a PR.
- **One PR per branch.** Look it up first: `gh pr list --head slice/<slice-id> --state all --json number,state,url`.
- **Folders:** in a work folder always `cd <absolute path> && git …`; never `git -C`.

## Branch and work folder (ACT-39.3, main session)
`git fetch origin` once (ACT-39.1). Then, as `python3 -I ~/.config/devloop/bin/worktree-lifecycle.py …`:
1. `featurebranch --repo <H> --branch slice/<slice-id> --basis <basisbranch>`: the branch on the basis.
2. `maak-feature --repo <H> --epic <key> --branch slice/<slice-id> [--env-van <H>/.env]`: `.worktrees/<key>-feature`, port block, env file.
3. `installeer --repo <H> --pad <H>/.worktrees/<key>-feature --key <key> --log-dir <H>/.devloop/<slice-id>-installatie`.
Any refusal (`loopt_nog`, `uitgecheckt_elders`, `geen_vrij_poortblok`, `vuil`, …): stop and report; never retry with other options.

## Slice-PR (ACT-39.13)
1. Push `slice/<slice-id>`; make the slice-PR to the basisbranch, not draft; look it up first and update it when it exists.
2. `gh pr edit` fails here (GraphQL projectCards): update with `gh api -X PATCH repos/<repo>/pulls/<n> -f body=…`.
3. **PR text:** what the slice builds; a table AC → test → result; the assumptions from the spec; the open questions. **No review outcomes and no other assessments** (Sentinel treats them as influence). End with `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
4. **Run no tests, build or e2e here.** The results come from the order (`per_ac` and the log folder of the control). Missing (vervolgrun): leave the existing table, or write "niet opnieuw gedraaid, zie CI".
5. Report number, head sha and changed lines (`git diff --numstat origin/<basisbranch>...HEAD`, without exactly what Sentinel excludes: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `*.min.js`, `*.min.css`, `dist/**`; everything else counts, other lockfiles too). The script computes `parts = ceil(lines / 250)`, no upper limit.

## Basisbranch into the branch (ACT-39.22)
Only when no review has run yet and `origin/<basisbranch>` is past the basis (`git merge-base --is-ancestor origin/<basisbranch> HEAD`): `cd <W> && git merge --no-ff origin/<basisbranch>`; fetch nothing. Conflict: `git merge --abort`, report; it becomes a fix round. After a merge the control (gates, guard, AC-verification) runs again.

## CI (ACT-39.16, before the reviews)
Wait in the foreground (Waiting, below) with `gh pr checks <n> --repo <owner/repo> --watch`, at most 30 minutes in total. Failed checks: one repeat (`gh run rerun <run-id> --failed`); a check green only at the repeat is reported as flaky. Hung (30 min): one restart, then GOV-37. `niet_gestart` (no job began, e.g. payment or limit; read the annotation): no repeat, no fix round, `GEBLOKKEERD` step ci with the reason; the run must be restarted before a vervolgrun (`dev-loop-orchestration`). `gh run rerun` refused by the permissions: report that at once; the first outcome stands, so a red check stays red with its own details. A repeat without a result counts as hung. "No CI" counts only with `zonder_ci`.

## Waiting (workflow agents, CI and review-poll)
In the foreground as `timeout 590 <command>` with tool timeout 600000 ms. Exit 124 is no failure: run the same command again, for review-poll with the same `--verzoek-id`. `gh_fout` of review-poll: also the same command again, at most 3 times in a row, only then `infra`. No sleep, pgrep, Monitor or background task.

## Review requests (ACT-39.14)
- Order: first `@<app_slug> code review`; `@<app_slug> security review` only after a code review approved without P0/P1 (not incomplete, too_big or failed). After a fix round: a new head, so code review first. Each request on its own line, never quoted; the first with `parts=<n>` only above 10 parts (Sentinel's own default).
- The id is the number after `#issuecomment-` in the returned URL. Wait (Waiting, above) with `review-poll.py poll --repo <owner/repo> --pr <n> --type <code|security> --head <sha> --app-slug <app_slug> --verzoek-id <id> --key <key> --hoofdworktree <H> [--eerste-verzoek <time> --na-nieuw-verzoek]`. Check each value before use (repo `owner/repo`; numbers; head 40 hex; ISO time; slug `[a-z0-9-]`).
- Limits: after Sentinel's start marker the expected duration + 15 min; 👀 within 5 min. slice-build always passes `--max`; it only limits the time until the start marker and grows with the number of parts.
- **Count the findings:** compare the number read with the number in Sentinel's marker (`verwacht`; `verwacht_hoog` = P0 or P1). Different: agent `bevindingen-<type>` reads only the findings of the posted review; no new request. Still a P0/P1 missing: `REVIEW_ONVOLLEDIG` (`bevindingen_onvolledig`); only P2/P3 missing: the run goes on and names it in `bevindingen_onvolledig`.
- **One new request** per review and head, for a temporary failure; `too_big`: one new request with `parts=<n>` from the marker, never lower than requested before. `limit`, `refusal`, `closed` and a second failure: no request, report (`dev-loop-orchestration`).

## Noticing the merge (main session)
After every "wacht op merge" (spec-PR or slice-PR) first run `gh pr view <n> --repo <owner/repo> --json state --jq .state` once in the foreground: an error (login, wrong number) you solve or report now, `MERGED` or `CLOSED` you handle at once. `OPEN`: start one read loop per PR with Bash, `run_in_background: true`, literally:
```
timeout 43200 bash -c 'until gh pr view <n> --repo <owner/repo> --json state --jq .state | grep -xE "MERGED|CLOSED"; do sleep 60; done'
```
It only reads; the merge stays with the human. `MERGED`: continue by yourself (slice-PR: After the merge; spec-PR: Loop 1). `CLOSED`: report, clean up nothing. Exit 124 (12 hours) does not say the PR is open: run the foreground command once more and report what it gives (open, merged after all, or the error).

## After the merge (ACT-39.21, main session)
`worktree-lifecycle.py opruim --repo <H> --pad <H>/.worktrees/<key>-feature --archief <dir>` (`--archief` only when `.devloop/` exists in the folder); then the local branch, separately: `git fetch origin && git merge-base --is-ancestor slice/<slice-id> origin/<basisbranch>`.
- Exit 0: `git branch -d slice/<slice-id>`. Refuses it with "not fully merged" (it tests against the hoofdworktree, which can lag behind): `git branch -D slice/<slice-id>`; the check above replaces that test. `-D` can ask for permission; do the rest of the cleanup first, so that nothing waits for it.
- Exit 1: the branch has commits that are not merged: keep it and ask the human.
- Any other exit is an error: stop and report.

## Unverified
Branch protection on the repo; a loop account without merge rights. Without it "no merge" is only an agreement and the local deny on `gh pr merge` (OPEN-254). Whether workflow agents may run `git push` and `gh` without asking (OPEN-246).

## Validation
No second PR per branch; no force push, rebase, refspec to another branch or push to the basisbranch; merge commits only; no review outcome in the PR text; second review only after an approved code review; never a checkout in the hoofdworktree; never a merge by an agent.
