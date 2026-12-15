# taak-merge

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: ADR-008 punt 4.3 (`10-adr/ADR-008-branch-en-pr-model.md`), register `werkmiddelen`, ACT-33.10, GOV-37.

Python 3, alleen standaardbibliotheek, `python3 -I taak-merge.py merge ...`. Git via subprocess, altijd met `--no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null -c protocol.ext.allow=never`. Het script weigert (exit 1, `sleutels`) bij riskante repo-config (`filter.*`, `core.fsmonitor`, `core.sshCommand`, `credential.*`, `protocol.*`, `include.path`, `remote.*.push`, `remote.*.mirror`, `remote.*.url` met `::`, ...); de controle is gekopieerd uit `../worktree-lifecycle/`. Netwerk alleen bij `--push`.

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = OK, 1 = geweigerd of gestopt, 2 = invoerfout (ook ontbrekende of ongeldige argumenten, dan ook als JSON).

## Opdracht

`merge --repo R --taak <taakbranch> --feature <featurebranch> [--bericht "..."] [--push] [--remote origin]`

Merget een taakbranch **zonder checkout** in de featurebranch, als merge-commit met twee ouders (feature eerst, taak tweede), ook als een fast-forward mogelijk is. Nooit squash of rebase. Werkwijze: `git merge-tree --write-tree`, `git commit-tree <tree> -p <feature> -p <taak>`, `git update-ref refs/heads/<feature> <nieuw> <oud>` (de oude waarde als controle tegen races). Standaardbericht: `Merge <taak> into <feature>`. Index en werkmap van de hoofdworktree blijven ongemoeid.

| `uitkomst` | Exit | Betekenis |
|---|---|---|
| `gemerged` | 0 | Gelukt. Velden: `feature_oud`, `feature_nieuw`, `taak_sha`, `push` (`niet_gevraagd`, `ok` of `mislukt`; bij `mislukt` ook `push_fout` met de stderr en exit 1) |
| `al_gemerged` | 0 | De taakbranch zit al in de featurebranch; niets veranderd |
| `conflict` | 1 | `conflictbestanden` (lijst); niets veranderd |
| `uitgecheckt` | 1 | De featurebranch staat in een worktree uitgecheckt (hoofdworktree inbegrepen, via `git worktree list --porcelain`); `pad` noemt waar. De aanroeper escaleert (GOV-37). Een uitgecheckte taakbranch is geen bezwaar |
| `onbekende_branch` | 1 | Taak- of featurebranch bestaat niet lokaal |
| `geweigerd` | 1 | `--feature` is main, master of de default branch van `--remote` (`<remote>/HEAD`), of gelijk aan `--taak` |
| `git_te_oud` | 1 | git ouder dan 2.38 |
| `worktree_onbekend` | 1 | `git worktree list` faalt; het script weigert (fail-closed) in plaats van "niet uitgecheckt" te melden |
| `race` | 1 | De featurebranch verschoof tijdens de merge (`update-ref` met oude waarde faalde); niets veranderd, opnieuw proberen |

Volgorde van de controles: invoer, git-versie, config, bestaan, main/default, uitgecheckt, al gemerged, merge. Let op: `merge-tree` schrijft wel objecten in de objectdatabase (ongeraakte refs); die worden bij een conflict of race later door `git gc` opgeruimd.

**`--push`:** daarna een gewone push met expliciete refspec `git push <remote> refs/heads/<f>:refs/heads/<f>` (zonder `+`; een `remote.<r>.push` in de config wordt zo genegeerd en is bovendien riskante config), nooit `--force` of `--force-with-lease`, nooit naar main of master. **Hooks:** de push draait met `core.hooksPath=/dev/null`, zodat een hook van een bouwer geen code draait. Lokale pre-push-hooks van een klantproject draaien dus niet; alleen de controles op de server gelden (branch protection, de regels van de remote).

Faalt de push (bijvoorbeeld remote loopt voor), dan blijft de lokale ref staan en meldt het script `push: mislukt` met `push_fout`.

## Testen

`cd taak-merge && python3 -I test_taak_merge.py`

27 tests, in tijdelijke repo's met echte git (2.53.0, op deze machine), remote = lokale bare repo, geen netwerk. Gedekt: gewone merge (twee ouders, tree, bericht), eigen bericht, fast-forward-situatie die toch een merge-commit geeft, hoofdworktree ongemoeid, conflict, uitgecheckt in hoofdworktree en in extra worktree, uitgecheckte taakbranch toegestaan, al gemerged, onbekende taak- en featurebranch, feature = main/master/default van origin, ongeldige namen, versiecontrole, push naar bare remote en met andere remotenaam, mislukte push (remote bestaat niet; remote loopt voor, geen force), race met `update-ref`, riskante config en `ext::`-remote, `remote.origin.push` naar main en `remote.origin.mirror` (regressie review P1), expliciete refspec bij push, falende `git worktree list`, default van een andere `--remote`.

Uitslag (2026-12-15):

```
$ python3 -I test_taak_merge.py
Ran 27 tests in 1.595s
OK
```

**Niet bewezen:** een echte git ouder dan 2.38 (alleen de versie-functie is getest); de race is gesimuleerd door `git` in de module te vervangen, niet met twee echte processen; submodules, `origin/HEAD` van een echte remote, een push-hook van een klantproject (pilot: patroon `^task/[0-9]+-[a-z0-9-]+$`) en een push naar GitHub; ontbrekende committer-identiteit (meldt `MISLUKT`, niet getest); branchnamen buiten `[A-Za-z0-9._/-]` worden als invoerfout geweigerd.
