# review-poll

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: register `review-poll` (ACT-33.2), ADR-007 besluit 3 en 4 en S1/S2, PRC-33. Stijl: zie `../worktree-lifecycle/`.

Python 3, alleen standaardbibliotheek, `python3 -I review-poll.py poll ...`. `gh` alleen via subprocess (`gh api --paginate` en `gh pr comment`). Het script draait **een** reviewronde van **een** type op **een** PR en keert terug bij een uitkomst of een melding.

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = uitkomst ontvangen, 1 = melding voor de aanroeper, 2 = invoerfout (`uitslag: INVOERFOUT`).

## Aanroep

```
python3 -I review-poll.py poll --repo owner/naam --pr N --type code|security --head <40-teken sha> --app-slug ck-sentinel \
    [--interval 30] [--eyes-grens 300] [--max 10800] \
    [--verzoek-id <id> [--eerste-verzoek <ISO-tijdstip>] [--na-nieuw-verzoek]]
```

**De loop gebruikt altijd `--verzoek-id`** (model: ACT-33.15 en ACT-33.3). AGT-32 plaatst het reviewverzoek en het ene nieuwe verzoek; review-poll wacht alleen en plaatst dan niets.

- **`--verzoek-id`:** het commentaar van het verzoek. Het script controleert dat het bij deze PR en repo hoort (`issue_url`) en een regel `@<slug> <type> review` bevat, eventueel met ` parts=<n>` (bijvoorbeeld `@ck-sentinel code review parts=3`); anders invoerfout (exit 2). Het tijdstip van het commentaar is het tijdstip van het verzoek (de 5 minuten voor 👀 tellen daarvandaan).
- **`--eerste-verzoek <ISO-tijdstip>`:** het tijdstip van het **eerste** verzoek van deze review (bijvoorbeeld `2026-12-15T10:00:00Z`). De grens van 180 minuten telt vanaf dat tijdstip, ook als er later een nieuw verzoek is geplaatst; uitkomsten en skips vanaf dat tijdstip tellen. Ontbreekt de optie, dan geldt het tijdstip van het commentaar van `--verzoek-id`. Alleen samen met `--verzoek-id`.
- **`--na-nieuw-verzoek`:** `--verzoek-id` is het ene nieuwe verzoek. De 5 minuten voor 👀 vervallen: het script wacht op uitkomst of fout, ook zonder 👀 (ADR-007 besluit 3). Fouten en `incomplete` van voor dat nieuwe verzoek tellen niet opnieuw. Een tweede probleem in deze run geeft `fout_herhaald`, `onvolledig_herhaald` of `eyes_weg_herhaald`. Alleen samen met `--verzoek-id`. Vervolgaanroep na een nieuw verzoek: `poll --verzoek-id <nieuw id> --eerste-verzoek <tijdstip van het eerste> --na-nieuw-verzoek`.
- **Zonder `--verzoek-id` (alleen handmatig gebruik):** het script plaatst het verzoek zelf met `gh pr comment N --repo R --body "@<app_slug> <type> review"` en ook het ene nieuwe verzoek. Zo zijn er nooit twee verzoeken tegelijk. De loop gebruikt dit niet.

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
| Geen 👀 binnen `--eyes-grens` (300 s) na het verzoek, geen uitkomst, geen fout | Met `--verzoek-id`: `geen_eyes`, exit 1 (niet met `--na-nieuw-verzoek`). Handmatig: eenmaal een nieuw verzoek. Daarna wacht het op uitkomst of fout, ook zonder 👀 |
| 👀 gezien en weer weg, zonder uitkomst of fout | Met `--verzoek-id`: `eyes_weg` (met `--na-nieuw-verzoek`: `eyes_weg_herhaald`), exit 1. Handmatig: eenmaal een nieuw verzoek |
| `incomplete` | Als een fout. Met `--verzoek-id`: `onvolledig` (met `--na-nieuw-verzoek`: `onvolledig_herhaald`), exit 1; handmatig eenmaal een nieuw verzoek, daarna `onvolledig_herhaald`. Beide met met `verdict`, `tellingen`, `parts`, `review_url`, `marker_ruw` |
| Fout (niet `too_big`) | Eenmaal een nieuw verzoek (anders `fout` met de code; de aanroeper beslist) |
| Tweede probleem (handmatig: fout, of 👀 weer weg na het nieuwe verzoek) | `fout_herhaald` met `reden: fout` of `eyes_weg`, exit 1 |
| `too_big` | Direct `too_big`, exit 1, geen nieuw verzoek (ook na een eerste fout) |
| `--max` (10800 s = 180 min) na het **eerste** verzoek (`--eerste-verzoek`) zonder uitkomst | `tijd_op`, exit 1 (de aanroeper doet GOV-37) |
| `gh` faalt 5 rondes achter elkaar | `gh_fout`, exit 1 (een enkele storing wordt overbrugd) |

In een run nooit meer dan een nieuw verzoek (handmatig); met `--verzoek-id` plaatst het script nooit iets. Elke fout wordt maar een keer geteld (op bericht-id).

## Vervolgstap van de aanroeper (model PRC-33)

Review-poll meldt alleen. Het vervolg volgens het model:

| Melding | Vervolg |
|---|---|
| `fout`, `eyes_weg`, `geen_eyes`, `onvolledig`, `skip_niet_geslaagd` (eerste mislukking) | AGT-32 plaatst **een** nieuw verzoek (ACT-33.3) en start review-poll opnieuw met `--verzoek-id <nieuw> --eerste-verzoek <eerste> --na-nieuw-verzoek` |
| `fout_herhaald`, `onvolledig_herhaald`, `eyes_weg_herhaald`, `tijd_op` | GOV-37 (a) |
| `too_big` | direct GOV-37, met de keuzes van vraag 8 |
| `gh_fout` | de hoofdsessie wacht, meldt het aan Carlo en escaleert de tweede keer (GOV-37 a) |

## Uitvoer

Bij een uitkomst (`uitkomst: ontvangen`): `verdict`, `tellingen` (of `null`), `parts` (of `null`), `bron` (`review` of `commentaar`), `review_url`, `head`, `type`, `marker_ruw`, `verzoeken` (aantal geplaatst of bekend). `skip_geslaagd` geeft `verdict: approved`, de URL van de eerdere approved (`review_url`), `marker_ruw` daarvan en `skip_url`. Meldingen hebben `uitkomst` (`skip_niet_geslaagd`, `too_big`, `fout`, `fout_herhaald`, `onvolledig`, `onvolledig_herhaald`, `geen_eyes`, `eyes_weg`, `eyes_weg_herhaald`, `tijd_op`, `gh_fout`) en `melding` in gewone taal.

## Testen

`cd review-poll && python3 -I test_review_poll.py` (geen netwerk, geen echte `gh`, nep-klok; de CLI-tests gebruiken een nep-`gh` op PATH).

**Uitslag (2026-12-15, python 3.14.4):** `Ran 106 tests ... OK`. Gedekt: uitkomst in review en in commentaar, oud formaat, `incomplete`, ander type, andere sha, andere gebruiker (ook zonder `[bot]`), marker niet aan het eind, marker voor het verzoek, skip met en zonder eerdere approved, alle acht fouten (waarvan `too_big` direct), fout zonder marker, geen 👀 na 5 min, 👀 weg, tweede probleem, 180 min, uitkomst zonder 👀, instructies in commentaar, gh-storingen, invoerfouten. Nieuw in de herstelronde: Engelse skip-tekst en de andere `Sentinel:`-meldingen, `incomplete` als mislukte ronde, de race tussen 👀 en berichten, bewerkte commentaren, controle van `--verzoek-id`, en een test die de skip- en foutwaarde controleert. Nieuw in de laatste ronde: `--eerste-verzoek`, `--na-nieuw-verzoek` (180 minuten vanaf het eerste verzoek, geen 5-minutengrens, `*_herhaald`, eerdere fouten tellen niet opnieuw), `parts=<n>` in de verzoekregel, invoerfouten van de nieuwe opties. Mutaties die falen: marker-eindanker weg (3 tests), `skip=no-new-commits` niet meer gecontroleerd, berichten voor 👀 lezen.

## Niet bewezen

- De echte `gh`-velden: `submitted_at` (reviews), `created_at`, `user.login` (`<slug>[bot]`), `html_url`, en `content: eyes` met `user.login` van de reacties zijn aangenomen uit de GitHub REST-documentatie, niet tegen een echte PR gedraaid.
- Het tijdstip van de reactie: het script leest niet wanneer 👀 werd gezet, alleen of hij er is. Reacties van GitHub Apps aan `reactions` zijn niet gecontroleerd.
- Gedrag van `gh pr comment` (URL met `#issuecomment-<id>` op de laatste regel) en van `gh api --paginate` zonder `--slurp` (de losse JSON-lijsten worden zelf samengevoegd, want `--slurp` bestaat pas vanaf gh 2.48; hier staat 2.46). Niet met een echte `gh` gedraaid.
- Tijd: het tijdstip van het eerste verzoek komt van GitHub, de klok van de poll is lokaal; een klokverschil van enkele seconden verschuift de 5 en 180 minuten evenveel.
- Een bot-bericht dat met `Sentinel:` begint zonder marker telt als fout, ook als het bij een ander type of een andere review hoort (zolang S2 niet draait). Alleen berichten na het eerste verzoek tellen.
- Rate limits van de GitHub API.
- Bewerkte PR-reviews (REST geeft geen bewerktijd): restrisico, vervalt na S4 (uitkomst als commentaar).
- **Herstart voor S9:** Sentinel haalt 👀 bij een herstart niet weg; een job die stil wegvalt (zonder fout-marker of "Sentinel:"-bericht) ziet het script pas bij `tijd_op`, 180 minuten na het eerste verzoek. Een herstart mét bericht ("the service restarted") wordt wel als fout herkend.
- Het script past nooit labels of Jira aan; dat is ACT-33.15 en ACT-33.17 van de aanroeper.
