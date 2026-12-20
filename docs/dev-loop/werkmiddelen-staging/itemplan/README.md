# itemplan

**Status: geïnstalleerd in `~/.config/devloop/bin` (2026-12-18; review-poll en worktree-lifecycle bijgewerkt 2026-12-20, fase 4E), na Sentinel-review.** Bouwspecificatie: `SPEC.md` (goedgekeurd 2026-12-17). Ontwerp: `10-adr/ADR-010-itemplan-en-jira-als-bron.md`.

Python 3, alleen standaardbibliotheek, een bestand: `python3 -I itemplan.py <opdracht> ...`. Geen proces, geen shell, geen netwerk; schrijft nooit in Jira of git.

**Uitvoer:** JSON op stdout met `opdracht`, `uitkomst` en `uitslag` (`GROEN`, `ROOD`, `FOUT`). Een invoerfout geeft `{"opdracht", "uitkomst": "invoerfout", "uitslag": "FOUT", "reden"}`.

**Exitcode:** 0 = geldig, gelijk of gemaakt; 1 = inhoudelijk negatief; 2 = invoerfout.

## Opdrachten

| Opdracht | Aanroep | Doel |
|---|---|---|
| `graaf` | `graaf (--concepten DIR \| --export .devloop/<epic>/graaf.json) [--hotspotlijst PAD] [--schrijf PAD \| --controleer PAD]` (`--schrijf` alleen naar een `*.md` onder `.worktrees/plan-<slice>/`) | sjabloon en graaf controleren; graafbestand schrijven of vergelijken (alleen met `--concepten`) |
| `vergelijk` | (A) `vergelijk --concepten DIR --export PAD [--goedkeuren [--items ID,ID]]`; (B) `vergelijk --accepteer .devloop/<epic>/<taak>/item.md --vingerafdruk SHA` | concept tegen Jira-tekst; lokale kopie `.devloop/<epic>/goedgekeurd/<item-ID>.md` schrijven |
| `brief` | `brief --item .devloop/<epic>/<taak>/item.md --titel T --commentaar SHA\|geen --ronde N --voor bouwer\|trace --uit PAD [--variant V --variant-reden T] [--carry-over PAD] [--bevindingen PAD]` | vingerafdruk controleren en de taakbrief maken |

`uitkomst`: `graaf` geldig of ongeldig; `vergelijk` (A) gelijk of afwijking, (B) opgeslagen, afwijking, geen_plan of item_ongeldig; `brief` gemaakt, geen_plan, afwijking, item_ongeldig, vingerafdruk_ontbreekt, lokaal_ontbreekt, commentaar_wijkt_af of vingerafdruk_klopt_niet.

Veiligheid: invoer wordt geopend met `O_NOFOLLOW` en `O_NONBLOCK` (alleen gewone bestanden), strikt UTF-8, grens 128 KB per item en 16 MB voor `graaf.json`. `--uit` wordt nooit overschreven (`O_EXCL`); de lokale kopie en `--schrijf` gaan via een tijdelijk bestand en `os.replace`. Een symlink als doel of als `goedgekeurd/` wordt geweigerd. Een item-ID komt pas in een pad nadat het op `^[A-Z][A-Z0-9]*-[A-Z0-9]+$` past.

## Installeren

Niet door dit werkmiddel zelf. Na review en akkoord (SPEC par. 11) kopieert Carlo `itemplan.py` naar `~/.config/devloop/bin/itemplan.py`, met de sha256 in het register; de hoofdsessie doet de doorvoer (kopieerregel in `stap6-toestemmingen/README.md`, toestemming `python3 -I ~/.config/devloop/bin/itemplan.py` in `instellingen-loop.json`). Morpheus krijgt alleen `graaf *`.

## Review
- Ronde 1 (Sentinel): OPMERKINGEN; P2-1, P2-2, P2-3 en P3-1..P3-3 hersteld (zie `REVIEW-ITEMPLAN.md`).
- Herreview (ronde 2): GOEDGEKEURD met P3-restpunten H-1 tot en met H-5. Daarna hersteld, en dus opnieuw te reviewen (SPEC par. 11.5): H-1 (hoogstens 50 ingangen per item, bevinding `te_veel_ingangen`, en 1.000 ingangen per graaf, anders invoerfout), H-2 (`--schrijf` alleen onder `<root>/.worktrees/plan-<slice>/`, `<root>` boven `.devloop` van `--concepten`), H-4 (`brief`: item-ID uit `--titel` gelijk aan `item`, anders `item_ongeldig`, veld `titel`), en het testgat bestandsnaampatroon. Ronde 3 (GOEDGEKEURD): H-6 hersteld (hoogstens 512 tekens per ingang; een item met een ongeldige ingang doet niet mee in de overlap). H-3 (`geen_plan` na drie Jira-wijzigingen tegelijk) blijft een restrisico in ADR-010; H-5 is documentatie in SPEC.

## Bekende beperkingen
- Een symlink hoger in het pad (`.devloop`, `<epic>`) wordt niet gezien, en de map `goedgekeurd/` wordt gecontroleerd en daarna opnieuw via het pad gebruikt (geen `dir_fd`). Misbruik vraagt schrijfrecht op `.devloop/<epic>/`, waarmee de kopie ook rechtstreeks te vervalsen is. Geaccepteerd risico (review P3-4).
- Hoogstens 500 items per graaf. De overlapcontrole is gebucket op het letterlijke voorvoegsel van een ingang; veel ingangen met `**/` vooraan of zonder `/` blijven onderling kwadratisch (begrensd door de 500 items).
- `difflib` loopt op de volle tekst (hoogstens 128 KB per item).

## Testen

`cd itemplan && python3 -I test_itemplan.py`

Tests T-01..T-52 uit SPEC par. 9 (naam bevat het T-nummer), in tijdelijke mappen, zonder proces of netwerk (in alle tests zijn de procesfuncties vervangen door een functie die faalt). T-49 vergelijkt de allowlist met `agents/devloop/skills/task-brief/SKILL.md` en wordt buiten deze repo overgeslagen. Vaste invoer: `fixtures/`.

Uitslag (2026-12-17): 80 tests, OK (inclusief T-53..T-60 en herstel na review).
