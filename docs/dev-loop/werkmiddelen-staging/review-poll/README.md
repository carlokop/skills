# review-poll

**Status: geïnstalleerd in `~/.config/devloop/bin` (2026-12-18; review-poll en worktree-lifecycle bijgewerkt 2026-12-20, fase 4E), na Sentinel-review.** Bron: register `review-poll` (ACT-33.2), ADR-007 besluit 3 en 4 en S1/S2, PRC-33. Stijl: zie `../worktree-lifecycle/`.

Python 3, alleen standaardbibliotheek, `python3 -I review-poll.py poll ...`. `gh` alleen via subprocess en alleen lezen (`gh api --paginate`; het script roept `gh pr comment` nooit aan, CHG-214 vraag 51). Het script draait **een** reviewronde van **een** type op **een** PR en keert terug bij een uitkomst of een melding.

**Uitvoer:** JSON op stdout, ook bij `-h` (dan `INVOERFOUT`, exit 2). **Exitcode:** 0 = uitkomst ontvangen, 1 = melding voor de aanroeper, 2 = invoerfout (`uitslag: INVOERFOUT`, `uitkomst: invoerfout`) of onverwachte fout (`uitslag: FOUT`, `uitkomst: interne_fout`, `reden` = het type). De hartslag wordt ook vóór elke gh-aanroep ververst (RP-25), zodat hij nooit ouder dan 120 s wordt. Elke uitvoer heeft `uitslag` (`OK` bij exit 0, `MELDING` bij exit 1; zie vraag voor Atlas in het eindbericht van de bouw).

**Wijziging CHG-214/215** (`../WIJZIGINGEN-CHG-214-216-SPEC.md` par. 4): geen plaatsmodus meer, `--key` en `--hoofdworktree` verplicht (lopend-merkteken), `--vastzittend`, signaalafhandeling, `gh`-uitvoer begrensd op 16 MB.

## Aanroep

```
python3 -I review-poll.py poll --repo owner/naam --pr N --type code|security --head <sha van 40 of 64 tekens> --app-slug ck-sentinel \
    --verzoek-id <id> --key AB-12 --hoofdworktree <pad> \
    [--interval 30] [--eyes-grens 300] [--max 10800] [--eerste-verzoek <ISO-tijdstip>] [--na-nieuw-verzoek] [--vastzittend]
```

**`--verzoek-id` is verplicht** (zonder: invoerfout). AGT-32 plaatst het reviewverzoek en het ene nieuwe verzoek; review-poll wacht alleen en plaatst nooit iets.
- **`--key` en `--hoofdworktree`:** de Jira-key (`^[A-Z][A-Z0-9]+-[0-9]+$`, hoogstens 32 tekens) en de hoofdworktree (het echte pad moet gelijk zijn aan de eerste regel van `git worktree list --porcelain` in dat pad; een taakworktree is een invoerfout). Samen leggen ze het lopend-merkteken `<hoofdworktree>/.devloop/lopend/<KEY>-review-poll-<pid>.json` (contract: `../limiet-poort/SPEC.md` par. 4.6, `verzoek_id` = de tekst van `--verzoek-id`). Vóór de eerste gh-aanroep geschreven, elke 120 s ververst (slapen in stappen van hoogstens 120 s), gewist aan het eind. Ontbreekt `.devloop`, is het een symlink of is het merkteken niet te schrijven: exit 1 `merkteken_fout`, geen enkele gh-aanroep. Is de hartslag 1800 s niet te verversen: exit 1 `merkteken_fout`. SIGTERM, SIGINT en SIGHUP: exit 1 `gestopt`, merkteken weg.
- **`--vastzittend`** (ASM-249, ACT-33.18): `--interval` standaard 1800 s; `--max` is de eigen eindtijd vanaf de start van deze run, standaard 43 200 s (12 uur, een technische invulling); `--eyes-grens` en `--na-nieuw-verzoek` zijn niet toegestaan (invoerfout). Per ronde eerst 👀, dan de berichten. gh-storingen beëindigen de run niet. Uitkomst, skip, fout, `too_big` en `onvolledig` als gewoon, met `vastzittend: true`; `vrijgekomen` (geen 👀 en geen uitkomst of fout: de job loopt niet meer, exit 1) en `tijd_op_vastzittend` (met `laatste_gh_fout` als de laatste ronde faalde, exit 1). Nooit een nieuw verzoek.

- **`--verzoek-id`:** het commentaar van het verzoek. Het script controleert dat het bij deze PR en repo hoort (`issue_url`) en een regel `@<slug> <type> review` bevat, eventueel met ` parts=<n>`, n vanaf 1 zonder bovengrens, hoogstens 4 cijfers (bijvoorbeeld `@ck-sentinel code review parts=3`); anders invoerfout (exit 2). Het tijdstip van het commentaar is het tijdstip van het verzoek (de 5 minuten voor 👀 tellen daarvandaan).
- **`--eerste-verzoek <ISO-tijdstip>`:** het tijdstip van het **eerste** verzoek van deze review (bijvoorbeeld `2026-12-15T10:00:00Z`). De grens van 180 minuten telt vanaf dat tijdstip, ook als er later een nieuw verzoek is geplaatst; uitkomsten en skips vanaf dat tijdstip tellen. Ontbreekt de optie, dan geldt het tijdstip van het commentaar van `--verzoek-id`. Alleen samen met `--verzoek-id`.
- **`--na-nieuw-verzoek`:** `--verzoek-id` is het ene nieuwe verzoek. De 5 minuten voor 👀 vervallen: het script wacht op uitkomst of fout, ook zonder 👀 (ADR-007 besluit 3). Fouten en `incomplete` van voor dat nieuwe verzoek tellen niet opnieuw. Een tweede probleem in deze run geeft `fout_herhaald`, `onvolledig_herhaald` of `eyes_weg_herhaald`. Alleen samen met `--verzoek-id`. Vervolgaanroep na een nieuw verzoek: `poll --verzoek-id <nieuw id> --eerste-verzoek <tijdstip van het eerste> --na-nieuw-verzoek`.

## Startmarker (PRP-257, PRP-260; vraag 75, 85, 87)

Sentinel zet na het plannen van de delen `<!-- sentinel:start=1;type=<type>;sha=<head>;parts=K;budget=M -->` (nieuw PR-commentaar; **M in minuten is een aanname** tot Sentinel de marker zet). Alleen een marker van de bot voor dit type en deze head, na het verzoek, met `parts` en `budget` groter dan 0, telt; de laatste geldt.
- **Zonder startmarker:** `--max` (standaard 10800 s = 180 min) vanaf het eerste verzoek is de rijgrens: `tijd_op` met `fase: "rij"`.
- **Met startmarker:** de rijgrens vervalt en de poll wacht tot de tijd van de marker + `budget` min + 15 min: `tijd_op` met `fase: "na_start"`, `parts` en `budget`. De 👀-grens van 5 min geldt dan niet meer (de job loopt aantoonbaar); `eyes_weg` blijft gelden.
- De startmarker is geen uitkomst of fout. In `--vastzittend` wordt hij genegeerd.

## Wat het per ronde van `--interval` (30 s) doet

Eerst de markers, dan 👀:

1. Leest PR-reviews (`/pulls/N/reviews`) en PR-commentaren (`/issues/N/comments`). Alleen berichten van `<app_slug>[bot]` tellen, ingediend **na** het eerste verzoek, en alleen de **marker aan het eind** van de tekst. De rest van de tekst wordt nooit gelezen als opdracht (data).
2. **Uitkomst:** `<!-- sentinel:type=<type>;sha=<head>;base=...;verdict=approved|changes|incomplete[;critical=n;high=n;medium=n;low=n;info=n;questions=n;gaps=n;parts=n] -->`. Type en sha moeten gelijk zijn aan het verzoek. Het oude formaat (alleen `approved` of `changes`, geen tellingen) geldt ook (`tellingen: null`). `incomplete` is een mislukte ronde (zie Regels).
3. **Skip:** `<!-- sentinel:skip=no-new-commits;type=...;sha=... -->`. Geslaagd (exit 0) als er voor deze head al een approved-marker van dit type van de bot is (ook van voor het verzoek), anders melding `skip_niet_geslaagd`.
4. **Fout:** `<!-- sentinel:error=timeout|limit|refusal|too_big|restart|closed|invalid|internal;type=...;sha=... -->`, of (zolang S2 niet draait) een bericht van de bot dat met `Sentinel:` begint en geen marker aan het eind heeft (`fout: zonder_marker`), behalve de skip-tekst hieronder.
5. **👀:** de reactie `eyes` van de bot op een van de verzoekcommentaren.

Per ronde wordt **eerst 👀 gelezen en daarna de berichten**: een job die tussen die twee leesacties klaar is (👀 weg, uitkomst net geplaatst) geeft dan geen onnodig nieuw verzoek.

Voorrang binnen een ronde: uitkomst (`approved` of `changes`), dan skip, dan `too_big`, dan fout of `incomplete`, dan 👀.

**Bewerkte commentaren tellen niet** (`updated_at` ongelijk aan `created_at`): niet als uitkomst, skip of fout, en niet als eerdere approved bij een skip. PR-reviews hebben in REST geen bewerktijd; een bewerkte review telt dus wel (restrisico, vóór S4). Niet bewezen: of een reactie (👀) `updated_at` van het commentaar verandert; doet hij dat, dan zou het verzoekcommentaar zelf niet meer als onbewerkt gelden, maar dat commentaar is geen bericht van de bot.

## Taal van Sentinel

Sentinel communiceert in het Engels (Sentinel-repo, commit e01b3af). Zolang S2 niet draait herkent het script deze Engelse melding als **skip**, strikt (hele bericht, voor het gevraagde type, zeven hexadecimale tekens, `src/review/job.ts` r.95):

`Sentinel: no new commits since the last passing code-review (`abc1234`).` (bij security: `security-review`)

Dan geldt de regel van de skip-marker: geslaagd (exit 0) als er voor deze head al een approved-marker van dit type is, anders `skip_niet_geslaagd`. Elk ander bericht dat met `Sentinel:` begint en geen marker heeft, blijft een fout; dat zijn onder meer `Sentinel: the service restarted during this review; please request it again.` (`server.ts` r.49), `Sentinel: this pull request is closed; it will not be reviewed.` (`job.ts` r.70, `decide.ts` r.45), `Sentinel: <reden>` bij een ongeldig commando (`decide.ts` r.44) en `Sentinel: <fout>` uit `job.ts` r.49. De markers zelf zijn taalonafhankelijk (de skip-marker blijft ook geldig). Een uitkomst telt dus ook als 👀 nooit gezien is of net weg is.

## Regels

| Situatie | Gedrag |
|---|---|
| Geen 👀 binnen `--eyes-grens` (300 s) na het verzoek, geen uitkomst, geen fout | `geen_eyes`, exit 1 (niet met `--na-nieuw-verzoek`) |
| 👀 gezien en weer weg, zonder uitkomst of fout | `eyes_weg` (met `--na-nieuw-verzoek`: `eyes_weg_herhaald`), exit 1 |
| `incomplete` | Als een fout: `onvolledig` (met `--na-nieuw-verzoek`: `onvolledig_herhaald`), exit 1, met `verdict`, `tellingen`, `parts`, `review_url`, `marker_ruw` |
| Fout (niet `too_big`) | `fout` met de code, exit 1; de aanroeper beslist over een nieuw verzoek |
| Tweede probleem (met `--na-nieuw-verzoek`: fout) | `fout_herhaald`, exit 1 |
| `too_big` | Direct `too_big`, exit 1, geen nieuw verzoek (ook na een eerste fout); met `lines` en `parts` uit de marker (of `null`) |
| Geen startmarker en `--max` (10800 s = 180 min) na het **eerste** verzoek (`--eerste-verzoek`) zonder uitkomst, ook met `parts=<n>` in de verzoekregel | `tijd_op` met `fase: rij`, exit 1 (de aanroeper doet GOV-37) |
| Wel een startmarker, geen uitkomst na marker + `budget` min + 15 min | `tijd_op` met `fase: na_start`, `parts`, `budget`, exit 1 (GOV-37) |
| `gh` faalt 5 rondes achter elkaar (ook bij uitvoer boven 16 MB) | `gh_fout`, exit 1 (een enkele storing wordt overbrugd); met `--vastzittend` nooit |
| `--vastzittend`: geen 👀 en geen uitkomst of fout | `vrijgekomen`, exit 1 |
| `--vastzittend`: eigen eindtijd bereikt | `tijd_op_vastzittend`, exit 1 |
| Merkteken niet te schrijven of te verversen | `merkteken_fout`, exit 1 |
| Signaal | `gestopt`, exit 1 |

Het script plaatst nooit iets. Elke fout wordt maar een keer geteld (op bericht-id).

## Vervolgstap van de aanroeper (model PRC-33)

Review-poll meldt alleen. Het vervolg volgens het model:

| Melding | Vervolg |
|---|---|
| `fout`, `eyes_weg`, `geen_eyes`, `onvolledig`, `skip_niet_geslaagd` (eerste mislukking) | AGT-32 plaatst **een** nieuw verzoek (ACT-33.3) en start review-poll opnieuw met `--verzoek-id <nieuw> --eerste-verzoek <eerste> --na-nieuw-verzoek` |
| `fout_herhaald`, `onvolledig_herhaald`, `eyes_weg_herhaald`, `tijd_op` | GOV-37 (a) |
| `too_big` | direct GOV-37, met de keuzes van vraag 8 |
| `gh_fout` | de hoofdsessie wacht, meldt het aan Carlo en escaleert de tweede keer (GOV-37 a) |

## Uitvoer

Bij een uitkomst (`uitkomst: ontvangen`): `verdict`, `tellingen` (of `null`), `parts` (of `null`), `bron` (`review` of `commentaar`), `review_url`, `head`, `type`, `marker_ruw`, `verzoeken` (aantal geplaatst of bekend). `skip_geslaagd` geeft `verdict: approved`, de URL van de eerdere approved (`review_url`), `marker_ruw` daarvan en `skip_url`. Meldingen hebben `uitkomst` (`skip_niet_geslaagd`, `too_big`, `fout`, `fout_herhaald`, `onvolledig`, `onvolledig_herhaald`, `geen_eyes`, `eyes_weg`, `eyes_weg_herhaald`, `tijd_op`, `gh_fout`, `vrijgekomen`, `tijd_op_vastzittend`, `merkteken_fout`, `gestopt`) en `melding` in gewone taal. Bij `tijd_op`: `fase` (`rij` of `na_start`), bij `na_start` ook `parts` en `budget`. Met `--vastzittend`: `vastzittend: true`.

## Testen

`cd review-poll && python3 -I -W error::ResourceWarning test_review_poll.py` (geen netwerk, geen echte `gh`, nep-klok; de CLI-tests gebruiken een nep-`gh` op PATH en een tijdelijke git-repo als hoofdworktree).

**Uitslag (2026-12-21, startmarker):** `Ran 140 tests ... OK` (nieuw: startmarker, `parts` zonder grens van 12). **Uitslag (2026-12-20, fase 4E):** `132 passed` (nieuw: `too_big` met `lines` en `parts`, `parts=0` en `parts=13` invoerfout; `parts=13` is sinds 2026-12-21 geldig, `--head` van 64 tekens). **Uitslag (2026-12-18, python 3.14.4):** `Ran 129 tests ... OK` (CHG-214/215: RP-01 t/m RP-25 en enkele extra's (RP-x1 en varianten); de tests voor de plaatsmodus zijn vervallen of omgezet naar meldingen). Eerdere uitslag (2026-12-15): `Ran 106 tests ... OK`. Gedekt: uitkomst in review en in commentaar, oud formaat, `incomplete`, ander type, andere sha, andere gebruiker (ook zonder `[bot]`), marker niet aan het eind, marker voor het verzoek, skip met en zonder eerdere approved, alle acht fouten (waarvan `too_big` direct), fout zonder marker, geen 👀 na 5 min, 👀 weg, tweede probleem, 180 min, uitkomst zonder 👀, instructies in commentaar, gh-storingen, invoerfouten. Nieuw in de herstelronde: Engelse skip-tekst en de andere `Sentinel:`-meldingen, `incomplete` als mislukte ronde, de race tussen 👀 en berichten, bewerkte commentaren, controle van `--verzoek-id`, en een test die de skip- en foutwaarde controleert. Nieuw in de laatste ronde: `--eerste-verzoek`, `--na-nieuw-verzoek` (180 minuten vanaf het eerste verzoek, geen 5-minutengrens, `*_herhaald`, eerdere fouten tellen niet opnieuw), `parts=<n>` in de verzoekregel, invoerfouten van de nieuwe opties. Mutaties die falen: marker-eindanker weg (3 tests), `skip=no-new-commits` niet meer gecontroleerd, berichten voor 👀 lezen.

## Niet bewezen

- De echte `gh`-velden: `submitted_at` (reviews), `created_at`, `user.login` (`<slug>[bot]`), `html_url`, en `content: eyes` met `user.login` van de reacties zijn aangenomen uit de GitHub REST-documentatie, niet tegen een echte PR gedraaid.
- Het tijdstip van de reactie: het script leest niet wanneer 👀 werd gezet, alleen of hij er is. Reacties van GitHub Apps aan `reactions` zijn niet gecontroleerd.
- Gedrag van `gh pr comment` (URL met `#issuecomment-<id>` op de laatste regel) en van `gh api --paginate` zonder `--slurp` (de losse JSON-lijsten worden zelf samengevoegd, want `--slurp` bestaat pas vanaf gh 2.48; hier staat 2.46). Niet met een echte `gh` gedraaid.
- Tijd: het tijdstip van het eerste verzoek komt van GitHub, de klok van de poll is lokaal; een klokverschil van enkele seconden verschuift de 5 minuten, de 180 minuten en de wachttijd na de startmarker evenveel.
- Een bot-bericht dat met `Sentinel:` begint zonder marker telt als fout, ook als het bij een ander type of een andere review hoort (zolang S2 niet draait). Alleen berichten na het eerste verzoek tellen.
- Rate limits van de GitHub API.
- Bewerkte PR-reviews (REST geeft geen bewerktijd): restrisico, vervalt na S4 (uitkomst als commentaar).
- **Herstart voor S9:** Sentinel haalt 👀 bij een herstart niet weg; een job die stil wegvalt (zonder fout-marker of "Sentinel:"-bericht) ziet het script pas bij `tijd_op`, 180 minuten na het eerste verzoek (met een startmarker: budget + 15 minuten na de marker). Een herstart mét bericht ("the service restarted") wordt wel als fout herkend.
- Het script past nooit labels of Jira aan; dat is ACT-33.15 en ACT-33.17 van de aanroeper.
