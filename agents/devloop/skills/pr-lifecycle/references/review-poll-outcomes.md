# review-poll outcomes → next step (PRC-33, XP14)

The main session runs `review-poll` in the background with `--verzoek-id`, `--key`, `--hoofdworktree` and `--eerste-verzoek`, after the one new request also with `--na-nieuw-verzoek`; it places nothing. Per review: 5 min for 👀 after the first request, at most one new request, 180 min from the first request (also with `parts=<n>`). "Close" = `review-bezig` off and the Reviewuitkomst comment (ACT-33.17).

| `uitkomst` | Meaning | Next | Jira value |
|---|---|---|---|
| `ontvangen`, verdict `approved` or `changes` | valid outcome for this type and head | `verdict-normalization` (ACT-33.4), then close | geslaagd / afgekeurd |
| `skip_geslaagd` | no new commits; earlier `approved` for this head | close, record (ACT-33.9) | geslaagd |
| `geen_eyes`, `eyes_weg`, `fout`, `onvolledig`, `skip_niet_geslaagd` | failed round | no new request yet and no `parts=` override in this review: one new request (ACT-33.3), poll again with the new `--verzoek-id`, the same `--eerste-verzoek` and `--na-nieuw-verzoek`. Otherwise: close, park | mislukt / onvolledig |
| `fout_herhaald`, `eyes_weg_herhaald`, `onvolledig_herhaald` | second failure | close, park; the same at the next review of another PR → direct question | mislukt / onvolledig |
| `tijd_op` | 180 min after the first request | close, park | tijd op |
| `too_big` | over the part limit; fields `lines` and `parts` (or `null`) | close; feature PR: one new request with `parts=<n>` up to 12, else epic parked; task PR: task parked (ASM-255, `dev-loop-orchestration/references/review.md`) | te groot |
| `gh_fout` | `gh` failed 5 rounds in a row | label stays; tell Carlo; poll again; the second time a stuck request (`--vastzittend`) | — |
| `INVOERFOUT` (exit 2) | wrong arguments, `parts` outside 1..12, head not 40 or 64 hex | fix the call; nothing was placed | — |
| `merkteken_fout` | `.devloop` missing or a symlink, or the marker could not be written | tell Carlo; the label stays | — |
| `gestopt` | signal (TaskStop, emergency stop) | restart the poll on resume | — |

**`--vastzittend`** (stuck request): `ontvangen`, `skip_*`, `fout`, `too_big` and `onvolledig` as above, with `vastzittend: true` and without a new request; `vrijgekomen` = no 👀 and no outcome: the job no longer runs → close, ACT-37.9 may place a new request; `tijd_op_vastzittend` (12 h) → close, park.

After a new request a missing 👀 is no failure: the request may wait while the first job runs.
