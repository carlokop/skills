# review-poll

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: register `review-poll` (ACT-33.2), ADR-007 besluit 3 en 4 en S1/S2, PRC-33. Stijl: zie `../worktree-lifecycle/`.

Python 3, alleen standaardbibliotheek, `python3 -I review-poll.py poll ...`. `gh` alleen via subprocess (`gh api --paginate` en `gh pr comment`). Het script draait **een** reviewronde van **een** type op **een** PR en keert terug bij een uitkomst of een melding.

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = uitkomst ontvangen, 1 = melding voor de aanroeper, 2 = invoerfout (`uitslag: INVOERFOUT`).

## Aanroep

```
python3 -I review-poll.py poll --repo owner/naam --pr N --type code|security --head <40-teken sha> --app-slug ck-sentinel \
    [--interval 30] [--eyes-grens 300] [--max 10800] [--verzoek-id <id van een al geplaatst verzoekcommentaar>]
```

- **Standaard plaatst het script het verzoek zelf:** `gh pr comment N --repo R --body "@<app_slug> <type> review"`. Zo zijn er nooit twee verzoeken tegelijk, en het script kent het tijdstip van het eerste verzoek.
- **Met `--verzoek-id`** plaatst de aanroeper het verzoek (het script leest het tijdstip uit dat commentaar). Het script plaatst dan nooit iets; waar het anders een nieuw verzoek zou plaatsen, meldt het.

## Wat het per ronde van `--interval` (30 s) doet

Eerst de markers, dan 👀:

1. Leest PR-reviews (`/pulls/N/reviews`) en PR-commentaren (`/issues/N/comments`). Alleen berichten van `<app_slug>[bot]` tellen, ingediend **na** het eerste verzoek, en alleen de **marker aan het eind** van de tekst. De rest van de tekst wordt nooit gelezen als opdracht (data).
2. **Uitkomst:** `<!-- sentinel:type=<type>;sha=<head>;base=...;verdict=approved|changes|incomplete[;critical=n;high=n;medium=n;low=n;info=n;questions=n;gaps=n;parts=n] -->`. Type en sha moeten gelijk zijn aan het verzoek. Het oude formaat (alleen `approved` of `changes`, geen tellingen) geldt ook (`tellingen: null`). `incomplete` is ook een uitkomst: de aanroeper normaliseert (ACT-33.4).
3. **Skip:** `<!-- sentinel:skip=no-new-commits;type=...;sha=... -->`. Geslaagd (exit 0) als er voor deze head al een approved-marker van dit type van de bot is (ook van voor het verzoek), anders melding `skip_niet_geslaagd`.
4. **Fout:** `<!-- sentinel:error=timeout|limit|refusal|too_big|restart|closed|invalid|internal;type=...;sha=... -->`, of (zolang S2 niet draait) een bericht van de bot dat met `Sentinel:` begint en geen marker aan het eind heeft (`fout: zonder_marker`).
5. **👀:** de reactie `eyes` van de bot op een van de verzoekcommentaren.

Voorrang binnen een ronde: uitkomst, dan skip, dan fout, dan 👀. Een uitkomst telt dus ook als 👀 nooit gezien is of net weg is.

## Regels

| Situatie | Gedrag |
|---|---|
| Geen 👀 binnen `--eyes-grens` (300 s) na het eerste verzoek, geen uitkomst, geen fout | Eenmaal een nieuw verzoek (alleen als het script zelf plaatst; anders `geen_eyes`). Daarna wacht het op uitkomst of fout, ook zonder 👀 |
| 👀 gezien en weer weg, zonder uitkomst of fout | Eenmaal een nieuw verzoek (anders `eyes_weg`) |
| Fout (niet `too_big`) | Eenmaal een nieuw verzoek (anders `fout` met de code; de aanroeper beslist) |
| Tweede probleem (fout, of 👀 weer weg na het nieuwe verzoek) | `fout_herhaald` met `reden: fout` of `eyes_weg`, exit 1 |
| `too_big` | Direct `too_big`, exit 1, geen nieuw verzoek (ook na een eerste fout) |
| `--max` (10800 s = 180 min) na het **eerste** verzoek zonder uitkomst | `tijd_op`, exit 1 (de aanroeper doet GOV-37) |
| `gh` faalt 5 rondes achter elkaar | `gh_fout`, exit 1 (een enkele storing wordt overbrugd) |

In een run nooit meer dan een nieuw verzoek. Elke fout wordt maar een keer geteld (op bericht-id).

## Uitvoer

Bij een uitkomst (`uitkomst: ontvangen`): `verdict`, `tellingen` (of `null`), `parts` (of `null`), `bron` (`review` of `commentaar`), `review_url`, `head`, `type`, `marker_ruw`, `verzoeken` (aantal geplaatst of bekend). `skip_geslaagd` geeft `verdict: approved`, de URL van de eerdere approved (`review_url`), `marker_ruw` daarvan en `skip_url`. Meldingen hebben `uitkomst` (`skip_niet_geslaagd`, `too_big`, `fout`, `fout_herhaald`, `geen_eyes`, `eyes_weg`, `tijd_op`, `gh_fout`) en `melding` in gewone taal.

## Testen

`cd review-poll && python3 -I test_review_poll.py` (geen netwerk, geen echte `gh`, nep-klok; de CLI-tests gebruiken een nep-`gh` op PATH).

**Uitslag (2026-12-15, python 3.14.4):** `Ran 60 tests ... OK`. Gedekt: uitkomst in review en in commentaar, oud formaat, `incomplete`, ander type, andere sha, andere gebruiker (ook zonder `[bot]`), marker niet aan het eind, marker voor het verzoek, skip met en zonder eerdere approved, alle acht fouten (waarvan `too_big` direct), fout zonder marker, geen 👀 na 5 min, 👀 weg, tweede probleem, 180 min, uitkomst zonder 👀, instructies in commentaar, gh-storingen, invoerfouten. Een mutatie (marker-eindanker weg) laat drie tests falen.

## Niet bewezen

- De echte `gh`-velden: `submitted_at` (reviews), `created_at`, `user.login` (`<slug>[bot]`), `html_url`, en `content: eyes` met `user.login` van de reacties zijn aangenomen uit de GitHub REST-documentatie, niet tegen een echte PR gedraaid.
- Het tijdstip van de reactie: het script leest niet wanneer 👀 werd gezet, alleen of hij er is. Reacties van GitHub Apps aan `reactions` zijn niet gecontroleerd.
- Gedrag van `gh pr comment` (URL met `#issuecomment-<id>` op de laatste regel) en van `gh api --paginate` zonder `--slurp` (de losse JSON-lijsten worden zelf samengevoegd, want `--slurp` bestaat pas vanaf gh 2.48; hier staat 2.46). Niet met een echte `gh` gedraaid.
- Tijd: het tijdstip van het eerste verzoek komt van GitHub, de klok van de poll is lokaal; een klokverschil van enkele seconden verschuift de 5 en 180 minuten evenveel.
- Een bot-bericht dat met `Sentinel:` begint zonder marker telt als fout, ook als het bij een ander type of een andere review hoort (zolang S2 niet draait). Alleen berichten na het eerste verzoek tellen.
- Rate limits van de GitHub API, en een bericht van de bot dat achteraf wordt bewerkt (het script leest de tekst van het moment van de ronde).
- Het script past nooit labels of Jira aan; dat is ACT-33.15 en ACT-33.17 van de aanroeper.
