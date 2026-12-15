# Terms and language rule (devloop plugin)

Skills in this plugin are written in English. Everything Carlo (the user) reads is Dutch: questions, final reports, documents and local report files, Jira comments, PR text, commit and merge messages written by the loop. Agent-to-agent messages may be English. The cloud Sentinel writes in English; the loop summarises its outcome in Dutch in Jira.

Keep these Dutch terms verbatim in skills and output; do not translate them:

| Dutch term (verbatim) | Meaning |
|---|---|
| taakbrief | task brief written by task-planner |
| taakbranch / featurebranch | task branch / feature branch |
| hersteltaak, herstelronde | rework task from a review finding; one rework round |
| akkoord | approval by Carlo |
| werkpakket | work package in Atlas' implementation plan |
| paginabrief | page brief (Socrates) |
| hoofdworktree | the main worktree; default place of all work |
| Het gaat om | fixed opening of the explanation line in every question to Carlo |
| wacht op antwoorden | status of a final report that awaits answers |
| Klaar voor merge | Jira status after the feature security review and green CI |
| ONVOLLEDIG | review outcome that cannot be used (incomplete or no valid marker) |
| geslaagd / afgekeurd / onvolledig / overgeslagen / mislukt / tijd op / te groot | values for a review outcome in Jira |
| echt / onterecht / bewust | triage verdict per P2/P3 finding |
| conform / afwijking; aanvaardbaar / code terug / planafwijking | conformity results (Trace / Atlas) |
| Feature Brief, Open vragen, eenvoudscheck | fixed headings |
| niets te doen, laatste epic | fixed signals of the backlog-manager |
| Herstel n, Herstel feature n | title of a hersteltaak (task level; feature PR, linked to the epic) |
| mergeconflict | merge conflict |
| Reviewverzoek, Reviewuitkomst, Gate-uitslag | fixed Jira/PR comment headings |
| alle taken review-geslaagd | signal: every task of the feature passed its code review |
| niet hersteld: maximum van 2 herstelrondes bereikt | fixed reason for dropped P2/P3 findings |
| ontwerpkwestie | design issue, goes to Atlas |

Commit and merge messages of the loop are Dutch: `Merge <taakbranch> in <featurebranch>`, with trailers `Jira: <KEY>`, `Stap: <stap>`, `Ronde: <n>`.

Jira statuses (model names): To Do, In Progress, Tests, In Review, Klaar voor merge, Done. Search and transition by status id per project, never by (translated) status name. The table per project lives in `.devloop/jira.json` in the hoofdworktree (outside git).
Jira labels: `devloop`, `geblokkeerd`, `wacht-op-voorganger`, `review-geslaagd`, `review-bezig`, `wacht-op-carlo` (epic, CHG-212). Link type `Herstel`: outward "is herstel van", inward "wordt hersteld door".
