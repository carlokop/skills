**Vervallen (CHG-212, 2026-12-15).** Vragen en besluiten voor Carlo lopen via de sessie en een Jira-commentaar VR-<nr>. Niet activeren; de map blijft als archief.

# decision-inbox (B8)

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: 04 par. 4 (Decision Inbox-item, typen), 06 par. 5 (vragenpakket, budget 6), skills `status-report` en `question-pack`, register `decision-inbox`.

Python 3, alleen standaardbibliotheek, `python3 -I decision-inbox.py --dir <hoofdcheckout>/.devloop <opdracht> ...`. Items zijn Markdown-bestanden `inbox/INB-<nnn>-<slug>.md` (kop met `id, type, titel, urgentie, status, taak, blokkerend, risicovol, aangemaakt`), aangemaakt met `open(..., "x")`: nooit overschrijven. Geen netwerk, schrijft binnen `--dir`. Een inbox-bestand dat een symlink is wordt niet gelezen of gevolgd (status `symlink` in `lijst`, `beantwoord` weigert); het antwoord wordt met `O_NOFOLLOW` geschreven.

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = OK, 1 = geweigerd (regel geschonden), 2 = invoerfout.

| Opdracht | Gedrag |
|---|---|
| `nieuw --type T --titel X --context C --aanbeveling A --optie "A: ..." --optie "B: ..." [--urgentie geel\|rood] [--standaard S] [--taak T] [--blokkerend] [--risicovol]` | typen: development starten, batch starten, escalatie, planafwijking, PR klaar, release-go, backlog bijna leeg, vragenpakket, design system, ontwerp goedkeuren, modelkeuze, open securityrisico. Weigert: onbekend type, lege aanbeveling, minder dan twee opties, `--standaard` bij `--risicovol` of bij modelkeuze, open securityrisico, release-go, design system of planafwijking, een tweede open "backlog bijna leeg". Uitvoer `onderbreekt_actief` is waar bij rood en blokkerend (alleen dan onderbreken, 06 par. 4) |
| `pakket --plan P --vragen v.json [--budget 6] [--aanbeveling A]` | `v.json` is een lijst `{vraag, waarom, standaard?, blokkerend?, risicovol?, product?}`. Weigert: meer dan het budget, vraag zonder "Het gaat om" aan het begin, zonder `waarom`, of een `standaard` bij `risicovol` of `product`. Urgentie rood bij risicovol en blokkerend |
| `lijst [--status open\|beantwoord\|aanname\|vervallen]` | `aantal` en items; `aantal` voor `status open` is het getal voor "Wacht op jou" in STATUS.md |
| `beantwoord --id INB-nnn --antwoord T [--door gebruiker]` | de regel `status: open` **in het kopblok** wordt `beantwoord` (niet een tekst in de titel), het antwoord komt onderaan; een tweede antwoord wordt geweigerd. Vastleggen in `docs/besluiten.md` doet de hoofdsessie met `decision-log` (niet dit script) |

Het sjabloon in het bestand: `[type] titel   urgentie ...`, `Context`, `Aanbevolen keuze`, `Opties en gevolgen`, `Standaardantwoord als je niet reageert` (alleen als toegestaan).

**Items zonder kopblok** (handmatig aangemaakt of beschadigd) laten het script niet crashen: ze staan in `lijst` met status `geen-kop`, hun nummer telt mee voor het volgende `INB-nnn` en `beantwoord` weigert ze.

**Niet gebouwd:** de status `aanname` zetten (de hoofdsessie kan dit bestand daarvoor nog niet laten overgaan; alleen `open` en `beantwoord` komen voor), rustige uren en melden (`notify`), de runway-drempels, opruimen van oude items.

**Aanname:** de toets "standaardantwoord alleen bij technisch en omkeerbaar" is hier een lijst typen plus de vlaggen die de aanroeper zet; dat de aanroeper `--risicovol` en `product` juist zet is een afspraak, geen controle.

**Testen:** `cd decision-inbox && python3 -I test_decision_inbox.py`.

## Herstel na Sentinel-review

Zie `../HERSTEL-NA-REVIEW.md` (per bevinding: opgelost, deels of niet; test; wat niet gedekt blijft). Kern voor dit werkmiddel staat hierboven in de beschrijving.
