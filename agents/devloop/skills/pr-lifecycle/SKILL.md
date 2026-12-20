---
name: pr-lifecycle
description: "Use as backlog-manager for git, GitHub and the worktree tools in Loop 1 and Loop 2: planbranch, featurebranch, worktrees, push, task PR and feature PR, review requests to the cloud Sentinel, task merges, and CI."
---

# PR lifecycle (backlog-manager, AGT-32)

Per feature one featurebranch and one feature PR to main; per task one taakbranch in its own taakworktree and one task PR to the featurebranch. "Main" is the project's base branch. `<H>` = hoofdworktree; it stays on the base branch, you never check out a branch there. Every Jira action: `jira-taakstroom`.

**Language:** PR titles and bodies, PR comments, commit and merge messages and messages to Carlo are Dutch. The review request line is a command and stays as written.

## Hard limits
- **Commits:** only the merge commits below and the plan documents of ACT-02.64. Never code, tests or rule files.
- **Plain pushes only:** `git push -u origin <branch>` the first time, then `git push`. Never force, never a refspec to another branch, never to main. `taak-merge --push` pushes with a refspec to the same branch; that is allowed. Never rebase.
- **Merge commits** (`--no-ff`), never squash. Message `Merge <bron> in <doel>`, a blank line, the trailers `Jira: <KEY>`, `Stap: <ACT-id>`, `Ronde: <n>`.
- **Carlo merges to main (GOV-42).** Never `gh pr merge`, no auto-merge, never approve a PR.
- **One PR per branch.** Look it up first: `gh pr list --head <branch> --state all --json number,state,url`.
- **Folders:** in a worktree always `cd <absolute path> && git …`; never `git -C`.

## Loop tools
Always as `python3 -I ~/.config/devloop/bin/<tool>.py …`, written exactly so. Return the JSON fields `uitkomst`, `uitslag` and the ones named below verbatim. Before `featurebranch`, `maak-plan` and `taak-merge --remote-bron`: `git fetch origin` in `<H>`. Not yours: `installeer`, `controleer` (the main session).

| Step | Command |
|---|---|
| ACT-30.7 featurebranch | `worktree-lifecycle.py featurebranch --repo <H> --branch <F> --basis <main>`, then `taak-merge.py merge --repo <H> --feature <F> --remote-bron <planbranch> --bericht "<…>" --push`; base sha = the new featurebranch sha from the output |
| ACT-30.10 | `worktree-lifecycle.py maak-integratie --repo <H> --epic <E> --sha <base sha>` |
| ACT-30.12 | `taak-merge.py merge --repo <H> --feature <F> --remote-bron <planbranch> --bericht "<…>" --push` |
| ACT-37.4 (M1) | `worktree-lifecycle.py maak-taak --repo <H> --epic <E> --taak <T> --branch <taakbranch> --van <F> [--env-van <H>/.env]`; return `worktree`, `branch_status`, `start_sha`, `poortblok`, `omgeving` |
| ACT-33.10 | `taak-merge.py merge --repo <H> --taak <taakbranch> --feature <F> --bericht "<…>" --push` |
| ACT-37.10 | `worktree-lifecycle.py opruim --repo <H> --pad <H>/.worktrees/<E>-<T> --branch-verwijderen` |
| ACT-37.11 | `worktree-lifecycle.py verzet --repo <H> --epic <E> --sha <featurebranch sha>` |
| ACT-34.10 | `worktree-lifecycle.py maak-feature --repo <H> --epic <E> --branch <F> [--env-van <H>/.env]` |
| end of ACT-34.3 | `worktree-lifecycle.py opruim --repo <H> --pad <H>/.worktrees/<E>-feature` |
| ACT-02.66 | `worktree-lifecycle.py maak-plan --repo <H> --slice <S> --branch <planbranch> --basis <main> --plan-prefix <prefix>` |
| ACT-02.67 | `worktree-lifecycle.py opruim --repo <H> --pad <H>/.worktrees/plan-<S>` |
| start | `worktree-lifecycle.py ignore-voorstel --repo <H>` |

`loopt_nog`, `uitgecheckt_elders`, `geen_vrij_poortblok`, `vuil` and every other refusal: stop and report; never retry with other options.

## Task PR (ACT-32.6, in M3)
1. `cd <W> && git push -u origin <taakbranch>` (later `git push`).
2. `gh pr create --base <F> --head <taakbranch> --title "<KEY> <titel van de Jira-taak>" --body "Jira: <KEY>"`, not as draft. A hersteltaak before the merge of its original uses the existing PR: push only.
3. If the project CI does not run on PRs to the featurebranch: `gh pr comment <n> --body "Gate-uitslag <sha>: <groen|rood>"`.

## Featurebranch into a taakbranch (ACT-32.8, route FAIL-VOORGANGER)
`cd <W> && git merge --no-ff <F> -m "<Merge <F> in <taakbranch> + trailers>"`. Never `update-ref`. Conflict: `git merge --abort`, report "mergeconflict"; the builder resolves (ACT-33.12). Return the merge sha.

## Review request (ACT-33.15, in M3 or M4)
- Check X15 first (`jira-taakstroom`). Then `review-bezig` in Jira, then `gh pr comment <n> --body "@<app_slug> <type> review"`; with `parts=<n>` in the order: `@<app_slug> <type> review parts=<n>`. Its own line, never quoted.
- The id is the number after `#issuecomment-` in the returned URL; its time: `gh api repos/<owner>/<repo>/issues/comments/<id> --jq .created_at`. Write the Reviewverzoek comment. Return id, time and the time of the first request of this review.
- **One new request (ACT-33.3):** at most one per review, the same way, with the same `parts=<n>` if the first had it.
- **Stale request (ACT-33.18):** look at the request comment on GitHub: bot 👀 still there and no outcome or error → report "job loopt nog"; otherwise remove `review-bezig` and report.

## Task merge (ACT-33.10, in M4 or M5)
`taak-merge` as in the table. Report `uitkomst` (`gemerged`, `al_gemerged`, `conflict`, `uitgecheckt` with `pad`, `race`, `push` `mislukt`) and the new featurebranch sha; Jira comment with that sha. Push `mislukt`: run the same command once more (it pushes again without a new merge) only when the order says so.

## Feature PR (PRC-34)
1. **ACT-34.1:** per task `git merge-base --is-ancestor <taakbranch or its merge sha> <F>`.
2. **ACT-34.10:** `maak-feature`; after the main session's installation `cd <FW> && git fetch origin && git merge --no-ff origin/<main> -m "<Merge origin/<main> in <F> + trailers>"`, `git push`. Conflict: `git merge --abort`, report; the builder redoes the merge in `<FW>` (ACT-34.2); you push.
3. **ACT-34.3:** push Trace's test commits from `<FW>`; afterwards `opruim` of `<FW>`.
4. **ACT-34.6:** `gh pr create --base <main> --head <F>`, not as draft. Title `feat(<epic>): <korte omschrijving>`. Body: samenvatting, Feature Brief (`status-report`), traceerlink (epic, taken, branch, commits, tests), checklist (gates, reviews, Atlas, CI), merge-risico. No Definition of Done in the body.
5. **ACT-34.11:** `gh pr checks <n>`; update the Feature Brief in the PR with review and CI outcome.
6. **While the PR waits:** on every PRC-30 run `gh pr view <n> --json state,mergeable,mergeStateStatus`; report the result.
7. **ACT-34.9** (after Carlo's merge): push the branches of stopped tasks first; `opruim` of the remaining taakworktrees and of `<H>/.worktrees/<E>-integratie`; then delete task, feature and plan branches (`git push origin --delete <branch>`, `git branch -d <branch>`).

## Planbranch (Loop 1)
- **ACT-02.64:** in the plan-werkmap `cd <H>/.worktrees/plan-<S> && git add <plan documents> && git commit` (Dutch message, trailers with `Jira: PLAN-<S>`), then `git push -u origin <planbranch>`. No PR.
- The planbranch stays until ACT-34.9.

## Resume and idempotency
Every push and PR action gets a Jira comment (step, branch, commit). On resume: in the worktree of the step `git status --porcelain` (foreign changes: stop and report), remove `.git/index.lock` only when no git process runs, abort an unfinished merge, look up the PR by branch name, then repeat the step. The tools are idempotent (`al_aanwezig`, `al_opgeruimd`, `al_gemerged`).

## Unverified
Branch protection on the repo; a loop account without merge rights. Without it "no merge" is only an agreement.

## Validation
No second PR per branch; no force push, rebase, refspec to another branch or push to main; merge commits only, Dutch with trailers; no content commit outside ACT-02.64; a review request only with none open; never a checkout in the hoofdworktree.
