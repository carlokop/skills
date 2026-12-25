# afzwak-feiten

**Status: concept, niet geïnstalleerd.** Hoort later in `~/.config/devloop/bin/afzwak-feiten.py`. Verzamelt voor de guard van `slice-build` wat een bouw aan tests, checks en pakketten heeft gewijzigd. Het keurt niets goed en niets af.

Python 3, alleen standaardbibliotheek, alleen lezen (git via subprocess, geen netwerk).

`python3 -I afzwak-feiten.py --worktree <pad> --red <sha> --basis <sha> --vast <bestand> [--vast <bestand> ...]`

- `--red`: de commit met de rode tests; `--basis`: het punt waar de branch van de basisbranch afsplitst (na een merge van de basisbranch: de top daarvan). Beide 7 tot 64 hexadecimale tekens en een voorganger van HEAD.
- `--vast`: pad vanaf de root van de repo, zoals het in de `--red`-commit staat.
- Alleen commits tellen, niet de werkboom.

## Uitvoer

Exit 0: `{"aantal_feiten": n, "red", "basis", "head", "feiten": [{"id": "F1", "soort", "bestand", "detail"}]}`, ook bij nul feiten. Exit 2: `{"fout": "..."}`, zonder feiten (ongeldige sha, onbekend vast bestand, git-fout, interne fout).

| Soort | Wat | Bereik |
|---|---|---|
| `vast_gewijzigd`, `vast_aangevuld`, `vast_hernoemd`, `vast_verwijderd` | vast testbestand; `aangevuld` = alleen toegevoegde regels | red..HEAD |
| `test_verwijderd`, `test_hernoemd`, `test_regels_weg` | ander testbestand; `regels_weg` = verwijderde of gewijzigde assertion of testkop, of een gewijzigde snapshot | red..HEAD |
| `skip_of_only`, `onderdrukking`, `lege_catch`, `fout_genegeerd` | toegevoegde regels met skip/only/todo, `@ts-ignore`, `eslint-disable`, `#pragma warning disable`, lege catch, `\|\| true`, `continue-on-error` en dergelijke; één feit per bestand en soort | red..HEAD |
| `check_gewijzigd` | elke wijziging in CONSTRAINTS.md, lint-, tsconfig-, test- en CI-instellingen, `package.json` buiten de pakketten, en regels in een projectbestand die waarschuwingen of tests raken; dus ook een verlaagde drempel | red..HEAD |
| `nieuw_pakket`, `pakket_onleesbaar` | pakket dat op de basis niet in dat manifest stond (`package.json`, `*.csproj`, `Directory.Packages.props`) | basis..HEAD, dus ook van vóór `--red` |

`detail` geeft regels als `-<regel>: oud` en `+<regel>: nieuw`; boven 3000 tekens staat erbij hoeveel regels ontbreken.

Wat uit een merge van de basisbranch komt telt niet mee, behalve bij een vast testbestand.

## Grenzen

- Patronen vinden niet alles: de guard leest daarom ook zelf de diff.
- Een andere versie van een bestaand pakket is geen feit. Andere manifesten dan npm en .NET worden niet gelezen.
- In documentatie, afbeeldingen en lockfiles wordt niet naar skip of lege catch gezocht.

## Test

`python3 test_afzwak_feiten.py`: 19 tests tegen een echte tijdelijke git-repo.
