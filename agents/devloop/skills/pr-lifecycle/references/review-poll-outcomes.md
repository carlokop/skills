# review-poll outcomes → next step (PRC-39, XS13, XS19)

The review agent of `slice-build` runs `review-poll` per review with `--verzoek-id`, `--key`, `--hoofdworktree` and, after the one new request, `--eerste-verzoek` and `--na-nieuw-verzoek`; it places nothing. It runs in the foreground under `timeout 590`; exit 124 (also when the output says `gestopt`) is no outcome: the same command again with the same `--verzoek-id`. Per review: 5 min for 👀 after the request, at most one new request, wait after Sentinel's start marker for the expected duration + 15 min, `--max` (always passed by slice-build, grows with the number of parts) only from request to start marker.

| `uitkomst` | Meaning | Next |
|---|---|---|
| `ontvangen`, verdict `approved` or `changes` | valid outcome for this type and head | first count the findings against the marker (`pr-lifecycle`); XS13: a P0/P1 never passes, also not with `approved` (fix round, then the code review again); code review approved without P0/P1 → security review; security review without P0/P1 → XS14; P2/P3 are open points, no fix round |
| `skip_geslaagd` | no new commits; earlier `approved` for this head | counts as passed for this head |
| `geen_eyes`, `eyes_weg`, `fout`, `onvolledig`, `skip_niet_geslaagd` | temporary failure | first time: one new request for the same review and head, poll again with the new `--verzoek-id`, the same `--eerste-verzoek` and `--na-nieuw-verzoek`; otherwise `REVIEW_ONVOLLEDIG` |
| `fout_herhaald`, `eyes_weg_herhaald`, `onvolledig_herhaald` | second failure | `REVIEW_ONVOLLEDIG` → GOV-37 |
| `tijd_op` | the wait limit passed | `REVIEW_ONVOLLEDIG` (`tijd_op`) → GOV-37 |
| `too_big` | fields `lines` and `parts` (or `null`) | first time: one new request with `parts=<n>` from the marker, never lower than requested before, without a fixed limit; second time `REVIEW_ONVOLLEDIG` with what Sentinel stopped |
| `gh_fout` | GitHub did not answer, no outcome | the same command again with the same `--verzoek-id`, at most 3 times in a row; only then `REVIEW_ONVOLLEDIG` (`infra`) |
| `merkteken_fout`, `gestopt` (without exit 124), `INVOERFOUT` | tool or call problem | `REVIEW_ONVOLLEDIG` (`infra`); with `INVOERFOUT` fix the call (nothing was placed) |
| error `limit` in Sentinel's message | token limit | `REVIEW_ONVOLLEDIG` (`limit`): no GOV-37, vervolgrun from `review` when `limiet-poort` is normal |
| error `refusal` or `closed`, unknown model alias | not repairable | `REVIEW_ONVOLLEDIG` → GOV-37, no new request |

`--vastzittend` (stuck request) is not used in `slice-build`. After a new request a missing 👀 is no failure: the request may wait while the first job runs.
