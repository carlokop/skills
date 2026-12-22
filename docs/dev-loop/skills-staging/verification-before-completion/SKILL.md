---
name: verification-before-completion
description: Verbiedt "klaar", "geslaagd" of "werkt" zonder uitvoer uit een draaiende controle, en legt per acceptatiecriterium het bewijs vast (commando, resultaat, commit). Gebruik voor developers (Neo, Neo-licht, Neo-diep) vóór de oplevering en voor Trace bij het testrapport.
---

# Verificatie vóór "klaar"

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Elke bewering over werk heeft bewijs uit een controle die in deze sessie draaide. Wat niet draaide, meld je als niet gedraaid.

## Regel
Voordat je meldt dat iets af, geslaagd, opgelost of gecontroleerd is:
1. Draai de controle: de tests van de taak, daarna build, lint en typecheck van het project (bestaande scripts of commando's, geen `--no-verify`).
2. Lees de uitvoer, niet je verwachting. Eén mislukte of overgeslagen controle is geen "klaar".
3. Leg vast: commando, resultaat (aantal geslaagd en mislukt, exitcode) en de commit waarop je draaide.
4. Een controle die niet kon draaien (geen browser, omgevingsprobleem, ontbrekend script): zeg dat, met reden, en het gevolg. "Niet getest" is een toegestane uitslag en geen geslaagd.

## Per rol
- **Developer:** in `dev-report.md` per commando het resultaat; geen "tests slagen" zonder dat je ze draaide na de laatste wijziging. Een bestaande test aanpassen om groen te worden is geen verificatie.
- **Trace:** in `test-report.md` per criterium geslaagd, mislukt of niet getest, met bewijs (testnaam, commando en uitvoer, of de handmatige stappen) en de commit. Het oordeel bovenaan volgt uit de rijen: één criterium niet getest of mislukt is geen PASS.

## Beperkingen
Draai geen controles met credentials of tegen staging of productie. Is een controle destructief of duur (volledige e2e), draai dan eerst de gerichte tests en meld dat de rest in CI draait.

## Validatie
Elke bewering in het rapport heeft een verwijzing; geen bewering over een commit die niet de laatste is; "niet getest" staat expliciet waar iets niet draaide.
