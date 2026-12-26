# Voorstel CHG-227 – De dev-loop sneller, met dezelfde grenzen

Status: **Goedgekeurd (2026-12-26, Carlo, B-222: vraag 172-176 alle ja), in gebruik sinds 2026-12-26** · Versie: 1.0 · Datum: 2026-12-26 · Door: hoofdsessie (AGT-08)

| | |
| --- | --- |
| Rust op | register 0.24, B-212 (geen maximum aan reviewdelen), B-215 (aanpak per werkpakket), CHG-226 (B-221); code op commit 356beec |
| Aanleiding | Opdracht van Carlo (2026-12-25): de loop als geheel versnellen zonder kwaliteitsverlies. De inhoud (A t/m J) is door Carlo in het gesprek goedgekeurd om te bouwen op een aparte branch; dit voorstel legt de wijziging van het model vast, vóór ingebruikname |
| Staat op | branch `feature/devloop-sneller`, niet gepusht, niet in gebruik |
| Buiten de gewone route | gebouwd vóór dit voorstel en niet via Socrates, op verzoek van Carlo. Socrates en atlas-licht hebben dit document niet getoetst |

## 1. Waar de tijd bleef (gemeten op asp-facturen)
| Slice | Verdeling |
| --- | --- |
| F2 | 1.080 min van begin tot eind: 188 min in runs, 892 erbuiten (650 vooral nacht, 242 overdag) |
| F2a | 140 min van splitsen tot merge |
| F2b | 80 min in 3 runs; daarnaast 343 min GitHub-betaling en 130 min uitbreiding |

De meeste winst zit dus in het wachten tussen de stappen, minder in het bouwen zelf.

## 2. Wat er verandert
| Letter | Wijziging | Geraakt in het model |
| --- | --- | --- |
| A | Alles vóór de start: spec §11 (pakketten, handelingen, bekende testwijzigingen), één vragenbundel met plakblok, preflight meldt alles in één keer | ACT-39.4, 39.5, XS5, GOV-45 |
| B | Reviewdelen zonder grens van 12, berekend met 250 regels per deel; boven 10 delen al in het eerste verzoek. Boven circa 4.000 regels een vraag van Atlas in de spec: splitsen of zo laten | ACT-39.14, XS13, XS19 |
| C | Doorbouwen als alleen tests van een later werkpakket rood zijn; na het laatste werkpakket moet alles groen zijn | XS8 |
| D | De hoofdsessie merkt je merge zelf op; een open vraag houdt alleen tegen wat ervan afhangt | GOV-42, PRC-27 |
| E | Alle reviewbevindingen tellen en ophalen; open P2/P3 blijven bekend over een vervolgrun | ACT-39.14, XS13, ACT-39.19 |
| F | Gedeelde testdata in losse bestanden per werkpakket, bewaakt door een vaste test | ACT-39.7 |
| G | Een script verzamelt de feiten voor de afzwakcontrole; de guard oordeelt per feit; het script beslist en zoekt zelf de bron van een akkoord. Alleen wat jij moet beslissen gaat direct naar jou | ACT-39.10, XS9, ROL-31 |
| H | De bouwer draait gerichte tests en elke snelle gate één keer aan het eind; de PR-stap draait geen tests | ACT-39.8, 39.13 |
| I | Wachten zonder vaste pauzes; een CI die niet start (betaling, limiet) kost geen fixronde | XS18, XS19 |
| J | Meetregel per slice; atlas-licht maakt de ontwerppagina niet opnieuw | PRC-39 §meting, CAP van atlas-licht |

Daarbij kwam uit de controles: `vervolg.herstel`. Wil jij of Atlas na een run nog iets gewijzigd hebben, dan voert Neo-diep dat eerst uit en volgt daarna de volledige controle.

**K, toegevoegd op 2026-12-26 na de vraag van Carlo ("dit moet 's nachts doorlopen"); akkoord van Carlo op dezelfde dag (B-223):** `dev-loop-orchestration`, sectie "Doorlopen without the human", en één zin in `question-pack`. Carlo noemt 's avonds de slices en de volgorde. Wacht een slice op hem, dan gaat de hoofdsessie door met de volgende genoemde slice; alle vragen komen 's ochtends in één bundel. Geen ruimere rechten en geen besluit dat van Carlo is. Een slice die op een merge van Carlo wacht, start 's nachts niet. Niet getest in een echte nacht.

**Nieuwe hulpmiddelen:** `afzwak-feiten.py` (G) en `slice-meting.py` (J). Beide lezen alleen.

## 3. Wat gelijk blijft
Trace schrijft de rode tests onafhankelijk; vaste tests blijven vast; de afzwakcontrole blijft verplicht; hoogstens 2 fixrondes; eerst codereview, dan security; een P0 of P1 gaat nooit door; geen agent merget, pusht naar de basisbranch of installeert; alleen de backlog-manager schrijft naar Jira; geen hoger model.

**Strenger dan nu:** een bron voor een aanvaarde afwijking wordt door het script gecontroleerd; een nieuw pakket gaat nooit stil door; een check die bij een merge van de basisbranch verdwijnt, wordt gemeld.

**Nieuw en ruimer dan nu:** een wijziging aan een test of check mag blijven als jij die letterlijk hebt goedgekeurd, in §9 of §11 van de gemergde spec of als antwoord. Vroeger was elke wijziging aan een vaste test afgezwakt. Elke aanvaarde afwijking staat bij de PR.

## 4. Bewust niet gedaan
- Werkpakketten tegelijk bouwen: meer kans op conflicten en geheugentekort. De kolom "Afhankelijk van" is alleen informatie.
- Een harde grens aan de grootte van een PR (B-212).
- Uitslagen van gates per commit bewaren.
- Specpad: `slice-spec` noemt `docs/slices/SL-n.md`, de loop leest `docs/slices/<slice-id>.md`. Al bekend uit CHG-226; bij asp-facturen speelt het niet. Opgelost op 2026-12-26 (atlas 0.4.3, socrates 0.4.4).

## 5. Ingebruikname (door Carlo, als er geen run loopt)
Alles hoort bij elkaar: neem niet één deel los in gebruik.

```bash
W=/home/carlo/Development/skills-devloop-sneller/samen/docs/dev-loop/werkmiddelen-staging
D=$(date +%Y%m%d%H%M%S)
# 1. Bewaar de oude versie
cp ~/.claude/workflows/slice-build.js ~/.config/devloop/slice-build.js.bak-voor-chg227-$D
cp ~/.config/devloop/instellingen-loop.json ~/.config/devloop/instellingen-loop.json.bak-voor-chg227-$D
# 2. Hulpmiddelen eerst: zonder afzwak-feiten.py stopt elke run in de preflight
cp $W/afzwak-feiten/afzwak-feiten.py $W/slice-meting/slice-meting.py ~/.config/devloop/bin/
cp $W/stap6-toestemmingen/instellingen-loop.json ~/.config/devloop/instellingen-loop.json
# 3. De workflow
cp $W/slice-build/slice-build.js ~/.claude/workflows/slice-build.js
# 4. De skills: live zodra de werkkopie de branch bevat
cd /home/carlo/Development/skills && git merge --ff-only feature/devloop-sneller
```
Start daarna nieuwe sessies: een open sessie houdt de oude skilltekst. Plugins: devloop 0.6.3, socrates 0.4.3, atlas 0.4.2, neo 0.3.1. `instellingen-proef.json` heeft dezelfde twee regels erbij, alleen nodig voor een nieuwe proef.

| Bestand op de branch | Live plek |
| --- | --- |
| `slice-build/slice-build.js` | `~/.claude/workflows/slice-build.js` |
| `afzwak-feiten/afzwak-feiten.py` (nieuw) | `~/.config/devloop/bin/afzwak-feiten.py` |
| `slice-meting/slice-meting.py` (nieuw) | `~/.config/devloop/bin/slice-meting.py` |
| `stap6-toestemmingen/instellingen-loop.json` (twee regels erbij) | `~/.config/devloop/instellingen-loop.json` |
| `agents/devloop`, `agents/socrates`, `agents/atlas`, `agents/neo` (skills en drie agentbestanden) | de werkkopie, via de merge van stap 4 |

**Terug naar de oude versie:** zet de twee reservekopieën terug op hun plek, verwijder de twee nieuwe `.py`-bestanden uit `~/.config/devloop/bin/` en draai in de werkkopie `git revert --no-edit 356beec..feature/devloop-sneller`. Een run die al met de nieuwe versie begon: eerst laten aflopen of stoppen.

## 6. Tekst in beschermde bestanden (akkoord vraag 174 en 175, verwerkt 2026-12-26)
- `agents/neo/agents/neo.md` r.58 en `neo-diep.md` r.46 worden: "- **Pakketten.** In slice-build staan de goedgekeurde pakketten in §11 van de slice-spec; Carlo heeft ze vóór de run geïnstalleerd en gecommit. Installeer zelf niets. Heb je een pakket nodig dat er niet bij staat: stop (GOV-38)."
- `agents/atlas/agents/atlas.md` r.40 (Opdelen in slices) krijgt erbij: "Boven circa 4.000 geschatte regels: open vraag in de spec, splitsen of bewust zo laten."

## 7. Getest en niet getest
**Met echte agents, in een wegwerp-repo, tot vlak vóór de PR-stap (5 geslaagde runs):**
- volledige slice van 2 werkpakketten, vóór en na de herstelronde: alle criteria PASS, 0 fixrondes; doorbouwen na WP-1 werkte;
- een weggehaalde assertie en een pakket buiten de spec: assertie teruggezet, vraag over het pakket;
- een geweigerd pakket, een aanvaarde testwijziging en een weggehaalde assertie samen: alle drie goed, 1 fixronde;
- een herstelopdracht en een kort akkoord ("ms 2.1.3"): beide goed.

De proeven vonden drie fouten die de droogtest niet zag; die zijn hersteld en getest: dubbel verpakte argumenten, een controlerende agent die een antwoord van Carlo zelf uitvoerde, en een lege tekst die als foutmelding telde. Na de laatste proef zijn nog kleine punten uit de eindcontrole verwerkt; die zijn alleen met nagemaakte agents getest.

**Zonder echte agents:** droogtest van slice-build groen; afzwak-feiten 39 tests, slice-meting 10 tests, alle groen. Een toevalstest van een controleur op de eindversie: 200.000 runs, 96.799 keer KLAAR_VOOR_CARLO, nooit zonder groene gates, afzwakcontrole, alle criteria, CI en beide reviews. Onafhankelijke controle in drie rondes (12, 4 en 1 controleur). De laatste vond geen verzwakte grens (geen P0 of P1) en één P2. Een vierde controle (1 controleur, 2026-12-26) op de fixes daarna vond geen P0 of P1 en vier P2's; die zijn hersteld en nagekeken door dezelfde controleur. Hij vond toen nog vier P2's waardoor een run of de nacht onnodig kon stilvallen, geen verruimde grens; ook die zijn verwerkt. Die laatste tekst- en scriptwijzigingen zijn alleen met nagemaakte agents getest.

**Niet getest:**
- echte GitHub-PR, CI, review-poll en Sentinel met de nieuwe versie, en uren wachten in stukken van 590 seconden;
- Jira, de leeslus van 12 uur en het plakblok met echte installaties;
- of `timeout 590 …`, de leeslus, `gh run rerun` en `afzwak-feiten.py` zonder toestemmingsvraag draaien;
- of de Sentinel-server de versie zonder maximum aan delen draait (in de code is het maximum weg);
- hoofdsessie, Atlas en Trace met de nieuwe skillteksten in een echt project;
- de tijdwinst zelf: die blijkt pas uit `metingen.md` na een echte slice.

**Bekende restpunten:** een akkoord op een pakket is niet hard gekoppeld aan het versienummer; het staat wel zichtbaar bij de PR. Begint een vervolgrun opnieuw vanaf rood, dan ziet alleen de guard het eerdere werk.

## 8. Vragen aan Carlo (beantwoord 2026-12-26: alle vijf ja)
172. Het gaat om dit voorstel: model en register nemen A t/m J over zoals in §2, met de grenzen van §3. Advies: ja. Bij nee blijft de branch liggen en verandert er niets aan de loop.
173. Het gaat om de afzwakcontrole: een wijziging aan een test of check mag blijven als jij die letterlijk hebt goedgekeurd, en het script controleert of dat akkoord echt bestaat. Advies: ja; nu stopt de loop ook op wijzigingen die jij al goedkeurde. Bij nee blijft elke wijziging aan een vaste test verboden, ook met jouw akkoord.
174. Het gaat om de beschermde bestanden van Neo en Neo-diep: de regel over pakketten van §6. Advies: ja, vóór de eerste slice met een nieuw pakket; anders spreekt hun vaste tekst de nieuwe route tegen en kunnen ze onnodig stoppen. De bouwopdracht zegt nu al dat de nieuwe route voorgaat.
175. Het gaat om het beschermde bestand van Atlas: de regel over 4.000 regels van §6. Advies: ja, maar niet dringend: de skill zegt het al.
176. Het gaat om de eerste echte slice met de nieuwe versie: kies een kleine, met jou erbij. Advies: ja; GitHub, CI en Sentinel zijn met de nieuwe versie nog niet echt gedraaid. Bij nee gaat meteen een gewone slice, met meer kans dat je halverwege moet ingrijpen.

## 9. Gereserveerde ID's
CHG-227; B-222 (besluit op vraag 172-176); B-223 (akkoord op K); vragen 172-176. ASM-327, OPEN-272, FND-348 en PRP-304 blijven vrij. Register, logboeken en procesdocumenten zijn bijgewerkt (0.25, 2026-12-26).
