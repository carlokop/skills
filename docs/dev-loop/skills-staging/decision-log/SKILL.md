---
name: decision-log
description: Legt een antwoord van de gebruiker of een aanname vast in het besluitenlogboek docs/besluiten.md, zodat niets twee keer wordt gevraagd. Gebruik in de hoofdsessie na elk antwoord op een vragenpakket, elke escalatiebeslissing en elke gemarkeerde aanname; ook vóór een nieuwe vraag om te zoeken of ze al beantwoord is.
---

# Besluitenlogboek

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
Eén door mensen leesbaar, versiebeheerd bestand `docs/besluiten.md` met alles wat besloten of aangenomen is (ADR-006). Alleen de hoofdsessie schrijft erin; agents lezen op taakbasis.

## Vóór een vraag
Doorzoek het logboek op het onderwerp. Staat het besluit er, gebruik het en vraag niets. Staat er een aanname, noem die in plaats van opnieuw te vragen.

## Regel per besluit
```
### BES-<nr>  <korte titel>  (<datum>)
Vraag: Het gaat om …
Antwoord: <letterlijk, of "aanname: …">
Door: <gebruiker | aanname (standaardantwoord)>
Gevolg: <taak, document of plan dat ervan afhangt>
Bron: <inbox-item, rapport of bestand>
Status: besloten | aanname (open) | open (wacht) | vervallen
```
Een aanname bestaat alleen voor een technische, omkeerbare keuze met standaardantwoord (besluit 8); een productkeuze zonder antwoord staat niet als aanname maar als `Status: open (wacht)`. Een aanname krijgt `Status: aanname (open)`, blijft zichtbaar in `STATUS.md` en wordt `besloten` zodra de gebruiker antwoordt. Een afwijkend antwoord dat een taak raakt: meld de taak aan de hoofdsessie, die de stap opnieuw plant.

## Plek en commit (voorstel P2-9)
`docs/besluiten.md` staat in de klantrepo. De hoofdsessie schrijft het in de hoofdcheckout (met een absoluut pad: zij werkt tijdens een feature vanuit de worktree) en commit niet (besluit 10, geen commit door de hoofdsessie). De hoofdcheckout is daardoor soms "dirty" op de default branch. Alternatief: de gebruiker commit het bij een merge. Dit is een keuze die in GOEDKEURING-PAKKET-2-bijlage.md staat; ADR-006 geeft alleen "schrijfrechten voor orchestratie".

## Grenzen
- Wijzig een eerder besluit niet; voeg een nieuw besluit toe dat het vervangt (`Status: vervallen` op het oude).
- Het logboek beslist niets en wijzigt geen plan of ontwerp; een ontwerpbesluit hoort ook als ADR bij Atlas.
- Geen secrets, geen persoonsgegevens.

## Validatie
Elk besluit heeft een bron; geen dubbele vraag; elke aanname is gemarkeerd.
