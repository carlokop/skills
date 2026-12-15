# review-poll outcomes → next step (PRC-33 X1, X16, X17)

The backlog-manager places every request; `review-poll` runs with `--verzoek-id <id> --eerste-verzoek <time>`, after a new request also with `--na-nieuw-verzoek`; it places nothing. Per review: 5 min for 👀 after the first request, at most one new request, 180 min from the first request. "Close request" = `review-bezig` off and the Reviewuitkomst comment (ACT-33.17, `jira-taakstroom`). A valid outcome goes to the main session first.

| `uitkomst` | Meaning | Next | Jira value |
|---|---|---|---|
| `ontvangen`, verdict `approved` or `changes` | valid outcome for this type and head | main session: `verdict-normalization` (ACT-33.4), then close request | geslaagd / afgekeurd |
| `skip_geslaagd` | no new commits; earlier `approved` for this head | close request, record (ACT-33.9) | geslaagd |
| `geen_eyes`, `eyes_weg`, `fout`, `onvolledig`, `skip_niet_geslaagd` | failed round | no new request yet in this review: one new request (ACT-33.3), poll again with `--verzoek-id <new id> --eerste-verzoek <first time> --na-nieuw-verzoek`. Already one: close request, GOV-37 (a) | mislukt (or onvolledig) |
| `fout_herhaald`, `eyes_weg_herhaald`, `onvolledig_herhaald` | second failure | close request, GOV-37 (a) | mislukt / onvolledig |
| `tijd_op` | 180 min after the first request | close request, GOV-37 (a) | tijd op |
| `too_big` | more than 4000 changed lines | close request, GOV-37 (d): split, one-time override (`parts=<n>`), or continue without this review (counts as done for this head) | te groot |
| `gh_fout` | `gh` failed 5 rounds in a row | report to the main session; the request may still be open, keep the label | — |
| `INVOERFOUT` (exit 2) | wrong arguments or wrong `--verzoek-id` | fix the call | — |

After a new request a missing 👀 is no failure: the request may be silently ignored while the first job runs; wait for an outcome or error.
