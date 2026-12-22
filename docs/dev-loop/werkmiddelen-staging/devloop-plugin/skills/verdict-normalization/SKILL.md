---
name: verdict-normalization
description: Vertaalt de rapporten van Sentinel en Trace (en de bevindingen van simplicity-guard en de design review) mechanisch naar één G-06-verdict per taak, met vaste regels voor ernst, herhalen bij onvolledigheid en "niet getest". Gebruik in de hoofdsessie na de toetsers van een taak of feature, en na een herstelronde.
---

# Verdict-normalisatie (hoofdsessie)

**Status:** concept in staging. P2-n verwijst naar de tabel "Eigen keuzes" in GOEDKEURING-PAKKET-2-bijlage.md. **Taal:** Nederlands.

## Doel
Eén verdict per taak (G-06) uit rapporten die elk hun eigen woorden gebruiken. De hoofdsessie **leest velden en past de tabel toe; hij oordeelt niet** (besluit 21). Er staat daarom geen "wezenlijke onzekerheid" of "twijfel" als test voor de hoofdsessie in: de toetser heeft dat al gemeld in zijn besluit (ONVOLLEDIG of OPMERKINGEN). Is een rapport zelf onduidelijk of mist een verplicht veld, dan geldt de regel voor ONVOLLEDIG.

## Invoer
Alleen de rapportbestanden (`test-report.md`, `review-report.md`) en de bevindingen van simplicity-guard uit de event-log, met de hash-controle uit `dev-loop-orchestration`. Nooit de redenering van de bouwer.

## Sentinel (besluit 12a-c; sentinel-review §7)
Sentinel kent vier besluiten. OPMERKINGEN betekent "alle andere gevallen" (§7) en dekt dus ook een falende of ontbrekende verplichte CI, een open ontwerpvraag, een open specvraag en een niet uitgevoerde controle. Daarom is OPMERKINGEN alleen carry-over als **alle** punten hieronder gelden; anders volgt de andere kolom. Alle rijen voor OPMERKINGEN zijn mijn invulling (voorstel P2-23): besluit 12 zegt er niets over.

| Sentinel-besluit | Veld-test door de hoofdsessie | Wordt | Gevolg |
|---|---|---|---|
| WIJZIGINGEN GEVRAAGD | (P0 of P1 aanwezig) | REQUEST_CHANGES | herstelronde |
| GOEDGEKEURD | geen bevindingen | APPROVE | |
| GOEDGEKEURD | alleen P2 en P3 | APPROVE_WITH_REMARKS (P2 = MINOR, P3 = NIT) | carry-over; in de laatste taak van de feature ook oplossen en herreviewen |
| OPMERKINGEN | alleen P2 en P3, en `ci` staat als geslaagd (of "ontbreekt en gemeld"), en de lijsten `ontwerpvragen`, `specvragen` en `niet_uitgevoerde_controles` in het rapport zijn leeg | APPROVE_WITH_REMARKS | carry-over |
| OPMERKINGEN | `hoogste_ernst` is P0 of P1 (een niet-geverifieerd of potentieel risico, sentinel-review §7) | niet beslist | betreft het security (open securityrisico): GOV-47, de gebruiker beslist; anders één keer opnieuw reviewen om het risico te verifiëren, daarna GOV-37 |
| OPMERKINGEN | `ci` staat als mislukt | REQUEST_CHANGES na onderscheid infrastructuur (storing, herplan) of code | herstelronde of herplanning |
| OPMERKINGEN | een ontwerpvraag is open | niet beslist | de hoofdsessie legt de vraag bij Atlas (besluit 5c, 21); de taak wacht |
| OPMERKINGEN | een specvraag is open | niet beslist | vraagroute van `question-pack` (besluit 5) |
| OPMERKINGEN met een niet uitgevoerde controle; ONVOLLEDIG | | niet beslist | één keer opnieuw laten reviewen; weer onvolledig: GOV-37 (besluit 12b) |

De velden `hoogste_ernst` (P0, P1, P2, P3 of geen), `ci`, `ontwerpvragen`, `specvragen` en `niet_uitgevoerde_controles` zijn de velden van het rapportformat (schema in 02-agents.md §3.2; voorgesteld in het Sentinel-voorstel van GOEDKEURING-PAKKET-2.md). **Sentinel en tests (besluit vraag 9):** Sentinel draait zelf geen projectcode. De tekst "niet zelf uitgevoerd, uitslag gate-runner" in zijn rapport is **geen** niet uitgevoerde controle; `ci` komt uit de uitslag van de `gate-runner` die de hoofdsessie meegaf. Ontbreekt die uitslag, dan is `ci` "ontbreekt en gemeld" (carry-over als de rest dat toelaat). Alleen een controle die Sentinel wel zou moeten doen en niet deed (bv. het lezen van het hele bereik) is een niet uitgevoerde controle. Volgorde bij meerdere open punten: eerst ONVOLLEDIG/niet uitgevoerde controle, dan mislukte `ci`, dan open ontwerp- of specvraag (gaat naar de gebruiker), dan de hoogste ernst; de eerste rij die past bepaalt de uitkomst en de overige worden in de samenvatting genoemd. Zonder die velden kan de hoofdsessie deze test niet mechanisch doen en geldt ONVOLLEDIG.

## Trace
| Bron | Wordt | Gevolg |
|---|---|---|
| PASS met bewijs per criterium | PASS | |
| FAIL, of een criterium mislukt | FAIL | herstelronde |
| een criterium "niet getest" | FAIL | "niet getest" is niet geslaagd (12c) |
| design review van het gebouwde scherm (ACT-28.6), uitkomst PASS of FAIL van Trace | PASS wordt APPROVE (G-09) | |
| design review: FAIL | REQUEST_CHANGES (G-09) | herstelronde, hoogstens 3 rondes voor de UI-route |

## simplicity-guard (voorstel P2-4: geen besluit bepaalt wat zijn uitkomst betekent)
| Modus | Bron | Wordt | Gevolg |
|---|---|---|---|
| taak (G-06) | SCHRAPPEN met een concreet geval | REQUEST_CHANGES | herstelronde |
| taak | VEREENVOUDIGEN of RECHTVAARDIGEN | APPROVE_WITH_REMARKS | carry-over; bouwer rechtvaardigt in `dev-report.md` of vereenvoudigt |
| taak | `onderengineering: ja` (een criterium zonder test of een onaantastbare eis ontbreekt) | REQUEST_CHANGES | herstelronde (voorstel P2-24; zonder deze rij zou het als APPROVE eindigen) |
| taak | alleen OK en `onderengineering: nee` | APPROVE | |
| testplan (G-04) | SCHRAPPEN | afgewezen: Trace schrijft het plan opnieuw | maximaal 2 rondes, dan GOV-37 (04 G-04: "dan orchestratie"; besluit 21) |
| testplan | `onderengineering: ja` | afgewezen | Trace vult het testplan aan; telt mee in de 2 rondes |
| testplan | VEREENVOUDIGEN of RECHTVAARDIGEN | goedgekeurd met opmerkingen | opmerkingen gaan mee naar de bouwer |
| plan (G-01) | elke uitkomst | geen verdict: de totaalregel gaat letterlijk in het inbox-item "eenvoudscheck"; de gebruiker beslist (GOV-31) | |

## Samenvoegen en herhalen
Het taakverdict is het strengste van de toetsers: één REQUEST_CHANGES of FAIL geeft herstelronde. Alle toetsers blijven verantwoordelijk voor hun deel (ASM-207). Geen verdict zonder bewijs: een bevinding zonder bestand:regel, testnaam of loguitvoer telt als ONVOLLEDIG.
**Voorstel P2-11:** de herhaalde review na ONVOLLEDIG telt niet als herstelronde (buiten de teller). Besluit 12b zegt "één keer herhalen, dan naar jou" maar niet hoe het telt; dit is de lezing van PRP-203. Alternatief: het telt mee.

## Ook voor de security-reviewer
Bij een risico-trigger is er één aanroep van Sentinel als securityreview (besluit 18); dezelfde tabel geldt. Een open securityrisico accepteert de hoofdsessie niet: dat is GOV-47.

## Uitvoer
Eén blok in de event-log en in het inbox-item bij escalatie: `taak | ronde | commit | verdict | per toetser: bron en waarde | blokkerend: verwijzing | carry-over: verwijzingen`.

## Infrastructuur
Een crash, time-out of tekort aan geheugen of tokens van een toetser is geen verdict maar een storing: herplan, geen herstelronde.
