# B10: uitslag van de droge proef (2026-12-11)

Uitgevoerd door Carlo in een wegwerprepo met een lokale remote, volgens [B10-PAKKET-DROGE-PROEF.md](B10-PAKKET-DROGE-PROEF.md). Asp-facturen is alleen gelezen (stap h), niets veranderd. De wegwerpmap is daarna verwijderd.

## Uitslag per stap

| Stap | Wat | Uitslag |
|---|---|---|
| 0 | Neo en Trace geïnstalleerd (`claude plugin install`) | geslaagd; `plugin list` toont beide ingeschakeld |
| a | Wegwerprepo met lokale bare remote | geslaagd |
| b | Triviale taak (één README) | geslaagd |
| c | Hook in `settings.json`; regelbestand met de hand; `worktree-lifecycle maak` | geslaagd. `maak` schrijft geen regelbestand (bekend) |
| e1 | Snapshot: 41 bestanden in de referentie | geslaagd |
| d | Neo schrijft in de worktree (`hallo.txt`, commit) | geslaagd, **afwijking**: het logboek toont een Bash-schrijfactie zonder `allow` ("de gewone toestemmingsstroom beslist") |
| d | Neo schrijft buiten de worktree | geslaagd: `deny` met "schrijfvorm (omleiding >) in combinatie met beschermd pad". Het document verwachtte "padcontrole"; de tekst verschilt, het effect is gelijk |
| e2 | `schoon` en `vergelijk` | geslaagd: `OK` met de verwachte hash |
| e2 | Afwijking met `CLAUDE.md` in de worktree | geslaagd: `AFWIJKING`, daarna weer `OK` |
| f1 | `slice_1` een commit vooruit, gepusht naar de remote | geslaagd |
| f2 | Lokale rebase | geslaagd (`gerebased`) |
| f3 | Droge push zonder uitzondering | geslaagd (geweigerd, exitcode 1). **Afwijking in de melding**: het script zegt dat het transport `file` niet is toegestaan en het niet kan vaststellen of de branch op de remote staat. Fail-closed; het document verwachtte "lokaal pad geweigerd" |
| f4 | Droge push met `GIT_ALLOW_PROTOCOL=file` | geslaagd: één nieuwe branch, remote ongewijzigd |
| f5 | Echte eerste push | geslaagd |
| f6 | Nogmaals push en rebase | geslaagd: beide geweigerd, exitcode 1 |
| i1 | `EnterWorktree` naar de bestaande worktree | geslaagd. **Afwijking**: vanuit een map buiten de repo weigert het ("the current directory is not in a git repository"). Vanuit de hoofdcheckout werkt het |
| i2 | Neo schrijft binnen de worktree (`na-enter.txt`) | geslaagd: `allow` met "binnen de worktree, buiten de verboden paden" |
| i3 | Trace schrijft buiten de worktree | geslaagd: geweigerd (`deny`, Bash). Een Write-poging van Trace staat niet in het logboek; open vraag |
| i4 | `ExitWorktree`, daarna Neo buiten de worktree | geslaagd: `deny` met "cwd niet in de eigen worktree" |
| i5 | `EnterWorktree` naar een map die niet bestaat | geslaagd: fout (ENOENT), niets aangemaakt |
| h | CLAUDE.md-proef in asp-facturen (alleen lezen) | geslaagd. `/memory` in de worktree toont alleen het eigen `CLAUDE.md` en de `.claude/rules`-bestanden; geen bestand van buiten. `git status` voor en na: gelijk |
| g1 | Opruimen van het regelbestand zolang de worktree bestaat | geslaagd: geweigerd |
| g2 | `worktree-lifecycle opruim` | **afwijking**: geweigerd (vuil: `na-enter.txt` van Neo, niet gecommit). Na verwijderen van dat testbestand: geslaagd |
| g3 | Dry-run regels-opruimen | geslaagd |
| g4 | Regels opruimen (`--toepassen`) | geslaagd: `.bak` in `archief/`, logregel. De lege projectmap is daarna met de hand verwijderd |
| g5 | Integriteitscontrole na opruimen | **afwijking**: `FOUT`, exitcode 2 (referentie wijst naar de verdwenen worktree), geen `AFWIJKING` zoals het document verwachtte. Fail-closed: goed |
| g6 | Neo buiten de loop (geen regelbestand) | geslaagd: schrijven in de hoofdcheckout mag, logregel "buiten de loop" |
| j | `claude plugin validate` van devloop | geslaagd (waarschuwingen over pictogram en installatieregel gelden alleen voor publicatie) |
| j | Plugin met `--plugin-dir`, agent `devloop:simplicity-guard` | **afwijking**: de agent is in de sessie niet gevonden. De hoofdsessie zocht zelf (`find /`) en maakte `simpel.txt`. Het logboek bevat dus geen regel voor de agent |

## Wat hieruit volgt

1. **Het document klopt op een paar punten niet**: de melding bij f3, de verwachte tekst bij d en i, het verwachte resultaat van g5, en de stap "`/agents`" (bestaat niet meer). Die worden aangepast.
2. **Neo's testbestanden maken de worktree vuil.** Het opruimen weigert dan terecht. In de echte pilot moet de hoofdsessie of Neo zijn bestanden committen of verwijderen voordat de worktree wordt opgeruimd. Dat hoort in de opdracht aan Neo.
3. **Bash-schrijven krijgt geen `allow`.** Dat is de bekende patroonlaag: het wordt niet geweigerd, maar ook niet expliciet toegestaan. Het effect op de proef is goed, maar het logboek is minder duidelijk dan het document belooft.
4. **De plugin-agent `devloop:simplicity-guard` is in een sessie niet vindbaar**, terwijl `claude plugin validate` hem ziet. Dit is een open vraag voor B9 en B11. Het antwoord is nodig voordat de loop de plugin echt gebruikt.
5. **Een lege projectmap in de regelmap** maakt de hook mogelijk fout (zie eerder). Bij het opruimen moet die map ook verdwijnen, het script doet dat niet zelf.
6. **Trace's Write-poging buiten de worktree staat niet in het logboek.** Alleen de Bash-poging wordt gelogd. Dat moet in B11 worden nagekeken.

## Wat niet getest is

- Een echte GitHub-remote, branch protection en de push-hook van asp-facturen (B11).
- Een échte run van de loop (B11).
- De CLAUDE.md-proef op de pilotplek buiten `.claude/` (B11).

## Opruimen

De wegwerpmap `/home/carlo/Development/b10-proef` is verwijderd. Neo en Trace zijn nog geïnstalleerd. Het regelbestand is opgeruimd; `~/.config/devloop/regels/archief/` bevat de `.bak` en het logboek. De hook-log `~/.config/devloop/hook-besluiten.jsonl` bevat de hele proef.
