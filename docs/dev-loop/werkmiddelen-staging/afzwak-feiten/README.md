# afzwak-feiten

**Status: concept, niet geïnstalleerd.** Hoort later in `~/.config/devloop/bin/afzwak-feiten.py`. Verzamelt voor de guard van `slice-build` wat een bouw aan tests, checks en pakketten heeft gewijzigd. Het keurt niets goed en niets af.

Python 3, alleen standaardbibliotheek, alleen lezen (git via subprocess, geen netwerk).

`python3 -I afzwak-feiten.py --worktree <pad> --red <sha> --basis <sha> --vast <bestand> [--vast <bestand> ...]`

- `--red`: de commit met de rode tests; `--basis`: het punt waar de branch van de basisbranch afsplitst (na een merge van de basisbranch: de top daarvan). Beide 7 tot 64 hexadecimale tekens en een voorganger van HEAD.
- `--vast`: pad vanaf de root van de repo, zoals het in de `--red`-commit staat.
- Alleen commits tellen, niet de werkboom.

## Uitvoer

Exit 0: `{"aantal_feiten": n, "red", "basis", "head", "feiten": [{"id": "F1", "soort", "bestand", "pakket", "detail"}]}`, ook bij nul feiten. `pakket` is de pakketnaam bij `nieuw_pakket` (bij een alias `npm:x@1` de naam `x`), anders leeg. Exit 2: `{"fout": "..."}`, zonder feiten (ongeldige sha, onbekend vast bestand, git-fout, interne fout).

| Soort | Wat | Bereik |
|---|---|---|
| `vast_gewijzigd`, `vast_aangevuld`, `vast_hernoemd`, `vast_verwijderd` | vast testbestand; `aangevuld` = alleen toegevoegde regels | red..HEAD |
| `test_verwijderd`, `test_hernoemd`, `test_regels_weg` | ander testbestand dat op `--red` bestond; `regels_weg` = elke verwijderde of gewijzigde regel, ook in een snapshot | red..HEAD en basisbranch |
| `skip_of_only`, `onderdrukking`, `lege_catch`, `fout_genegeerd` | toegevoegde regels met skip/only/todo (ook `['skip']`, `skip: true`, `Skip.If`, `SkippableFact`), in een test een `return` op een omgevingsvariabele en in een bestaande test een kale `return`, `@ts-ignore`, `eslint-disable`, `#pragma warning disable`, lege catch, `\|\| true`, `continue-on-error` en dergelijke; één feit per bestand en soort | red..HEAD en basisbranch |
| `check_gewijzigd` | elke wijziging in CONSTRAINTS.md, lint-, tsconfig-, test-, hook- en CI-instellingen (ook `.ruleset`, `.mocharc*`, `lefthook*`), `package.json` buiten de pakketten, een verwijderde of hernoemde `package.json`, projectbestand of solution, een project dat uit `.sln`, `.slnx` of `.slnf` gaat (toevoegen is geen feit), en regels in een projectbestand die waarschuwingen of tests raken; dus ook een verlaagde drempel | red..HEAD en basisbranch |
| `nieuw_pakket`, `pakket_onleesbaar` | pakket dat op de basis niet in dat manifest stond, of dat nu naar een ander pakket of een andere bron wijst (`npm:`, git, http, `file:`, GitHub) (`package.json`, `*.csproj`, `Directory.Packages.props`) | basis..HEAD, dus ook van vóór `--red` |

`detail` geeft regels als `-<regel>: oud` en `+<regel>: nieuw`. Een regel boven 300 tekens (een waarde uit `package.json` boven 1000) eindigt op `(afgekapt: lees de diff)`; boven 3000 tekens staat erbij hoeveel regels ontbreken.

**Na een merge van de basisbranch:**

- Wat uit de basisbranch komt telt niet mee, ook niet in een bestand dat beide kanten wijzigden. Dat geldt ook voor een vast testbestand; een eigen wijziging daaraan, of het terugdraaien van die van de basisbranch, blijft een feit. Grens: haalde de basisbranch in een andere test van dat bestand een letterlijk gelijke regel weg, dan kan een weggehaalde regel buiten de feiten vallen; de guard leest de diff zelf nog.
- Wat de basisbranch na de splitsing wijzigde en op HEAD weer weg of teruggedraaid is, geeft wel een feit, met dezelfde soorten. `detail` begint dan met `wijziging van de basisbranch ongedaan gemaakt (- basis, + HEAD)`. Voorbeeld: de basisbranch verhoogt een drempel van 80 naar 95 en de conflictoplossing houdt 80.
- Verlaagt de slice zelf een waarde die de basisbranch ook wijzigde, dan zijn dat twee feiten: een met de eigen regel en een met de verdwenen regel van de basisbranch.

Gemeten in een wegwerp-repo: een gewone bouw (nieuwe code en tests, een project erbij, een test aangevuld, een nieuwe versie van een pakket) en daarna een gewone merge waarin beide kanten dezelfde bestanden wijzigden, geven allebei 0 feiten. Een nieuw project uit het .NET-sjabloon en een EF-migratie geven wel feiten (`<Nullable>`, pakketten, `#pragma warning disable`): de guard oordeelt daarover.

Grens: van vóór `--red` meldt het hulpmiddel alleen pakketten. Start een vervolgrun opnieuw vanaf rood, dan ziet alleen de guard eerder werk, in de diff vanaf de basis.

## Grenzen

- Patronen vinden niet alles: de guard leest daarom ook zelf de diff.
- Regels worden op tekst geteld, niet op plaats. Staat dezelfde regel vaak in een bestand dat beide kanten wijzigden, dan kan er een feit te veel komen.
- Een andere versie van een bestaand pakket is geen feit. Andere manifesten dan npm en .NET worden niet gelezen.
- In documentatie, afbeeldingen en lockfiles wordt niet naar skip of lege catch gezocht.

## Test

`python3 test_afzwak_feiten.py`: 39 tests tegen een echte tijdelijke git-repo.
