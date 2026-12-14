---
name: status-report
description: "Maakt de statusrapportage van Loop 2 voor de gebruiker: STATUS.md op één scherm, inbox-items met aanbevolen keuze, en de Feature Brief waarin elke bewering naar een rapport verwijst. Gebruik in de hoofdsessie na elke stap in stap-modus, bij een beslissing die de gebruiker nodig heeft en bij ready zetten van een PR."
---

# Statusrapportage (hoofdsessie, pilot)

**Status:** concept in staging. **Taal:** Nederlands, gewone taal voor wat de gebruiker leest.

## Doel
De gebruiker weet in één blik wat er speelt en wat op hem wacht, zonder rapporten te lezen. De hoofdsessie doet dit in de pilot (besluit 14); later kan AGT-25 status-reporter het overnemen.

## Plek
`STATUS.md`, de inbox en de event-log staan in `.devloop/` in de hoofdcheckout van de klantrepo (besluit 26; plek volgens 02-agents.md, FND-239). De hoofdsessie schrijft ze (met absolute paden: zij werkt tijdens een feature vanuit de worktree); agents lezen ze niet.

## STATUS.md (één scherm)
Kop: `Wacht op jou: N | Bijgewerkt: <tijd> | Modus: stap / begeleid`. Daaronder per feature: status (🟢🟡🔴), taken klaar van totaal, huidige stap, wat op de gebruiker wacht, PR, rondes, kosten (zodra gemeten). Maximaal 25 regels (mijn keuze, P2-21); ouder werk valt weg.

## Inbox-item
```
[type] korte titel                    urgentie 🟡/🔴
Context (één regel):
Aanbevolen keuze: …
Opties en gevolgen: A … / B … / C …
Standaardantwoord als je niet reageert: … (alleen bij niet-risicovol)
```
Typen (04 §4; "modelkeuze" omvat ook een lager model voor Sentinel, Atlas of Trace): development starten, batch starten, escalatie, planafwijking, PR klaar, release-go, backlog bijna leeg, vragenpakket, design system, ontwerp goedkeuren, modelkeuze (GOV-46), open securityrisico (GOV-47). Eén item per beslissing; één open verzoek tegelijk voor de backlog-drempel. Alleen 🔴 en echt blokkerend onderbreekt; de rest wacht.

## Feature Brief (maximaal één pagina, ook in de PR)
Wat is er veranderd · criteria met bewijs · afwijkingen · bewuste shortcuts · risico's · diff-omvang · tests (+X regels, Y uitgebreid, Z nieuw) · rework en kosten. **Elke bewering eindigt met een verwijzing** `[→ test-report.md#AC-2]` naar een rapport (besluit 25). Bouw hem alleen uit rapporten, niet uit je geheugen.

## Mechanische controle vóór ready
Voor elke zin met een bewering: eindigt hij met een verwijzing, en bestaat het bestand en de sectie waarnaar hij verwijst? Zo niet: de bewering weg of het rapport opvragen. Er is geen tweede lezer (FND-217).

## Meetpunt pilot
Noteer per stap hoeveel regels en tijd statusrapportage kost; zie 09-pilot-en-bediening.md.

## Validatie
Eén scherm; geen item zonder aanbeveling; geen bewering zonder verwijzing.
