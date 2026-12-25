# Terms and language rule (devloop plugin)

Skills in this plugin are written in English. Everything Carlo (the user) reads is Dutch: messages, the overview, final reports, documents and local report files, Jira comments, PR text, commit and merge messages written by the loop. Agent-to-agent messages may be English. The cloud Sentinel writes in English; the loop summarises its outcome in Dutch in Jira.

Keep these Dutch terms verbatim in skills and output; do not translate them:

| Dutch term (verbatim) | Meaning |
|---|---|
| taakbrief | task brief: made by `itemplan brief` from the item |
| item, item-ID | backlog item (task) in Jira; its own number like `S03-004`, first in the title |
| taakbranch / featurebranch / planbranch | task branch / feature branch / branch with the plan documents of a slice |
| hoofdworktree | the main worktree; stays on the basisbranch; holds `.devloop/` |
| basisbranch | the default branch of origin (`main` or `master`), read from the repo; `basis` in slice-build is a sha |
| slice-id | the id of a slice in the sliceplan and `args.slice`, without prefix (`F2`, `1`, `4a`); the Jira title is `SL-<slice-id> <titel>` |
| key | the Jira key of the slice task (`FC-6`): the key of the work tools and in `.worktrees/<key>-feature`; `args.key` of slice-build |
| losse taak | a Jira issue under an epic that is not a slice task (title does not start with `SL-`); the loop never makes or changes it; as a predecessor it must be in the role Done |
| taakworktree, integratieworktree, featureworktree, plan-werkmap | `.worktrees/<epic>-<taak>`, detached `.worktrees/<epic>-integratie`, temporary `.worktrees/<epic>-feature`, `.worktrees/plan-<slice>` |
| omgevingsbestand | `.devloop/omgeving/<worktree>.env`: ports and database name of a worktree |
| poortblok | fixed range of ports per worktree |
| lopend-merkteken | marker of a running gate run, installation or review-poll in `.devloop/lopend/` |
| M1..M5 | fixed moments with one order to the backlog-manager |
| groottegrens | at most 10 werkpakketten per slice; no line limit and no maximum number of review parts |
| voorgangerstest, FAIL-VOORGANGER | test of a task against the real code of its predecessor; its outcome when the predecessor deviates from its own plan |
| DoD van de feature | feature criteria `<slice>-F<n>` in the epic |
| snelle set, volledige set | gate sets after each merge / at feature closing |
| hersteltaak, herstelronde | rework task; one rework round |
| antwoordtaak | task "Antwoord VR-n" that carries out an answer of Carlo that differs from the applied choice |
| geparkeerd, parkeren | task or epic set aside until Carlo chooses in the overview |
| vragenoverzicht | the overview for Carlo (PRC-38) |
| stilstand | nothing can run without Carlo |
| akkoord | approval by Carlo |
| werkpakket | work package in Atlas' implementation plan |
| plakblok | commands with literal values that the human pastes and runs himself |
| paginabrief | page brief (Socrates) |
| Het gaat om | fixed opening of every question to Carlo |
| wacht op antwoorden | status of a final report that awaits answers |
| Klaar voor merge | Jira status after the feature security review and green CI |
| ONVOLLEDIG | review outcome that cannot be used |
| geslaagd / afgekeurd / onvolledig / overgeslagen / mislukt / tijd op / te groot | values for a review outcome in Jira |
| conform / afwijking; aanvaardbaar / code terug / fout in de voorganger / grote afwijking | conformity results (Trace / Atlas) |
| Feature Brief, Open vragen, eenvoudscheck | fixed headings |
| Herstel n, Herstel feature n, Antwoord VR-n | titles of a hersteltaak (task level; feature level) and an antwoordtaak |
| mergeconflict | merge conflict |
| Reviewverzoek, Reviewuitkomst, Gate-uitslag | fixed Jira/PR comment headings |
| niet hersteld: maximum van 2 herstelrondes bereikt | fixed reason for dropped P2/P3 findings |
| ontwerpkwestie | design issue, goes to Atlas |

Commit and merge messages of the loop are Dutch: `Merge <taakbranch> in <featurebranch>`, with trailers `Jira: <KEY>`, `Stap: <stap>`, `Ronde: <n>`.

Jira statuses (model names): To Do, In Progress, Tests, In Review, Klaar voor merge, Done. Search and transition by status id per project, never by name; the table lives in `.devloop/jira.json` in the hoofdworktree (outside git).
Jira labels: `devloop`, `in-bouw`, `in-test`, `herstel-voorrang`, `review-bezig`, `review-geslaagd`, `wacht-op-voorganger`, `geparkeerd`, `geblokkeerd`, `wacht-op-akkoord`, `in-eindcontrole`, `gepauzeerd`, `wacht-op-carlo`, `vrijgave-open`, `grootte-akkoord`. Link types `Herstel` (outward "is herstel van", inward "wordt hersteld door") and `Antwoord`. Epic comments `Basis: <sha>` and `Planbranch: <naam>`.
