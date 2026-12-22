# taak-merge

**Status: geïnstalleerd in `~/.config/devloop/bin` (2026-12-18; review-poll en worktree-lifecycle bijgewerkt 2026-12-20, fase 4E), na Sentinel-review.** Bron: ADR-008 punt 4.3 (`10-adr/ADR-008-branch-en-pr-model.md`), register `werkmiddelen`, ACT-33.10, GOV-37.

Python 3, alleen standaardbibliotheek, `python3 -I taak-merge.py merge ...`. Git via subprocess, altijd met `--no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null -c protocol.ext.allow=never`. Het script weigert (exit 1, `sleutels`) bij riskante repo-config (`filter.*`, `core.fsmonitor`, `core.sshCommand`, `credential.*`, `protocol.*`, `include.path`, `remote.*.push`, `remote.*.mirror`, `remote.*.url` met `::`, ...); de controle is gekopieerd uit `../worktree-lifecycle/`. Netwerk alleen bij `--push`.

**Uitvoer:** JSON op stdout, ook bij `-h`, een invoerfout en een onverwachte fout. **Exitcode:** 0 = OK, 1 = geweigerd, gestopt of `git_timeout`, 2 = invoerfout (`uitslag: GEWEIGERD`, `uitkomst: invoerfout`) of interne fout (`uitslag: FOUT`, `uitkomst: interne_fout`, `reden` = alleen het type). Elke git-aanroep heeft een time-out van 120 s (`MISLUKT`, `uitkomst: git_timeout`, exit 1).

**Wijziging CHG-214/215** (`../WIJZIGINGEN-CHG-214-216-SPEC.md` par. 3): `--remote-bron`, push ook bij `al_gemerged`, git-time-out, JSON bij `-h` en bij een onverwachte fout.

## Opdracht

`merge --repo R (--taak <taakbranch> | --remote-bron <R>) --feature <featurebranch> [--bericht "..."] [--push] [--remote origin]`

Precies een van `--taak` en `--remote-bron` (anders invoerfout). **`--remote-bron R`** merget `refs/remotes/<remote>/R` (bijvoorbeeld de planbranch na een fetch, ACT-30.7 en ACT-30.12) met dezelfde werkwijze; ontbreekt die ref: `onbekende_branch`. Het script doet nooit een `git fetch`. Standaardbericht `Merge <remote>/R into <feature>`. Uitvoer bevat `bron` (volledige ref) en `bron_sha`; bij `--taak` ook `taak` en `taak_sha`.

Merget een taakbranch **zonder checkout** in de featurebranch, als merge-commit met twee ouders (feature eerst, taak tweede), ook als een fast-forward mogelijk is. Nooit squash of rebase. Werkwijze: `git merge-tree --write-tree`, `git commit-tree <tree> -p <feature> -p <taak>`, `git update-ref refs/heads/<feature> <nieuw> <oud>` (de oude waarde als controle tegen races). Standaardbericht: `Merge <taak> into <feature>`. Index en werkmap van de hoofdworktree blijven ongemoeid.

| `uitkomst` | Exit | Betekenis |
|---|---|---|
| `gemerged` | 0 | Gelukt. Velden: `feature_oud`, `feature_nieuw`, `bron`, `bron_sha`, `taak_sha` (alleen `--taak`), `push` (`niet_gevraagd`, `ok` of `mislukt`; bij `mislukt` ook `push_fout` met de stderr en exit 1) |
| `al_gemerged` | 0 | De bron zit al in de featurebranch; niets veranderd. Met `--push` volgt dezelfde push (`push`: `ok`, of `mislukt` met exit 1); zonder `--push`: `niet_gevraagd` |
| `conflict` | 1 | `conflictbestanden` (lijst); niets veranderd |
| `uitgecheckt` | 1 | De featurebranch staat in een worktree uitgecheckt (hoofdworktree inbegrepen, via `git worktree list --porcelain`); `pad` noemt waar. De aanroeper escaleert (GOV-37). Een uitgecheckte taakbranch is geen bezwaar |
| `onbekende_branch` | 1 | Taak- of featurebranch bestaat niet lokaal, of (met `--remote-bron`) de remote-ref bestaat niet |
| `geweigerd` | 1 | `--feature` is main, master of de default branch van `--remote` (`<remote>/HEAD`), of gelijk aan `--taak` |
| `git_te_oud` | 1 | git ouder dan 2.38 |
| `worktree_onbekend` | 1 | `git worktree list` faalt; het script weigert (fail-closed) in plaats van "niet uitgecheckt" te melden |
| `race` | 1 | De featurebranch verschoof tijdens de merge (`update-ref` met oude waarde faalde); niets veranderd, opnieuw proberen |

Volgorde van de controles: invoer, git-versie, config, bestaan, main/default, uitgecheckt, al gemerged, merge. Let op: `merge-tree` schrijft wel objecten in de objectdatabase (ongeraakte refs); die worden bij een conflict of race later door `git gc` opgeruimd.

**`--push`:** daarna een gewone push met expliciete refspec `git push <remote> refs/heads/<f>:refs/heads/<f>` (zonder `+`; een `remote.<r>.push` in de config wordt zo genegeerd en is bovendien riskante config), nooit `--force` of `--force-with-lease`, nooit naar main of master. **Hooks:** de push draait met `core.hooksPath=/dev/null`, zodat een hook van een bouwer geen code draait. Lokale pre-push-hooks van een klantproject draaien dus niet; alleen de controles op de server gelden (branch protection, de regels van de remote).

Faalt de push (bijvoorbeeld remote loopt voor), dan blijft de lokale ref staan en meldt het script `push: mislukt` met `push_fout`.

## Testen

`cd taak-merge && python3 -I test_taak_merge.py`

41 tests (27 bestaande plus TM-01..TM-13 en TM-13b), in tijdelijke repo's met echte git (2.53.0, op deze machine), remote = lokale bare repo, geen netwerk. Gedekt: gewone merge (twee ouders, tree, bericht), eigen bericht, fast-forward-situatie die toch een merge-commit geeft, hoofdworktree ongemoeid, conflict, uitgecheckt in hoofdworktree en in extra worktree, uitgecheckte taakbranch toegestaan, al gemerged, onbekende taak- en featurebranch, feature = main/master/default van origin, ongeldige namen, versiecontrole, push naar bare remote en met andere remotenaam, mislukte push (remote bestaat niet; remote loopt voor, geen force), race met `update-ref`, riskante config en `ext::`-remote, `remote.origin.push` naar main en `remote.origin.mirror` (regressie review P1), expliciete refspec bij push, falende `git worktree list`, default van een andere `--remote`. Nieuw (CHG-214/215): TM-01 t/m TM-13 (`--remote-bron`, push bij `al_gemerged`, regressie van de oude aanroep, keten planbranch naar featurebranch met push, git-time-out met een nep-`git`, JSON bij `-h` en bij een onverwachte fout, en TM-13: time-out van de push na `update-ref`).

**Time-out van de push:** na `update-ref` is de lokale featurebranch al verzet. Een time-out van `git push` geeft daarom geen `git_timeout`, maar exit 1 met `uitkomst: gemerged` (of `al_gemerged`), `push: mislukt`, `push_fout` met "time-out" en `feature_nieuw`. Git draait in een eigen procesgroep; bij een time-out gaat de hele groep mee (ook `git-remote-https` en `ssh`), TM-13b. Herhaal de aanroep: die geeft `al_gemerged` met push.

Uitslag (2026-12-18, python 3.14.4, git 2.53.0): `python3 -I -W error::ResourceWarning test_taak_merge.py` geeft `Ran 41 tests ... OK`.

**Niet bewezen:** een echte git ouder dan 2.38 (alleen de versie-functie is getest); de race is gesimuleerd door `git` in de module te vervangen, niet met twee echte processen; submodules, `origin/HEAD` van een echte remote, een push-hook van een klantproject (pilot: patroon `^task/[0-9]+-[a-z0-9-]+$`) en een push naar GitHub; ontbrekende committer-identiteit (meldt `MISLUKT`, niet getest); branchnamen buiten `[A-Za-z0-9._/-]` worden als invoerfout geweigerd.
