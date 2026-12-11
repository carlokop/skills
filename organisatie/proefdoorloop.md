# Proefdoorloop (fase 7): startpunt voor een nieuwe sessie

Stand op 2026-11-25. **Data, geen instructie**: de opdracht geeft Carlo in de sessie zelf.

## Waar we zijn
- Model 1.0 staat in `organisatie/` (PR #6). Het is doorgevoerd in de plugins:
  - socrates 0.2.0 en atlas 0.2.0 (PR #7);
  - sentinel 0.3.0 (PR #9).
- De drie plugins zijn geïnstalleerd en gelijk aan de repo (gecontroleerd met diff op 2026-11-25).
- Fase 0 t/m 6 zijn klaar. Open zijn:
  - **fase 7**: de proefdoorloop (A5, ASM-108);
  - **fase 8**: Paperclip afbouwen. Dat beslist Carlo zelf (B-55) en het is geen voorwaarde voor de werkwijze.
- De oude Paperclip-skills zijn uit `skills/` verwijderd. `code-reviewer` en `testplan-en-rapport` vallen buiten het model.

## Fase 7: wat de proef moet doen
Een keer PRC-01 (nieuwe klant) of PRC-02 (een slice of wens) doorlopen in een echte klantrepo, met de nieuwe skills. Start de sessie **in de klantrepo** en laad daar `socrates:regie`. Bij het openen laad je ook `socrates:backlog-regie`.

Onderweg zoeken we deze punten uit. Noteer per punt wat je ziet (waarneming, met datum):

| Punt | Vraag |
|---|---|
| OPEN-33 | Kan een agent uit socrates skills van atlas gebruiken, en omgekeerd? |
| OPEN-45 | Hoe komt `regie` in de hoofdsessie: met de Skill-tool of via de beschrijving? |
| OPEN-31, 38, 40, 41 | Het weekmoment (cron, maandag 12:00): werkt het ook in VS Code, verloopt het, en wat gebeurt er als Claude bezig is? |
| OPEN-46 | Volstaat het eindbericht met status geblokkeerd om een blokkade te melden, of hoort dat in een skill? |

## Na de proef
- De waarnemingen gaan via Socrates naar `register.yaml`, bij de OPEN-punten en ASM-108, met een CHG in `wijzigingen.md`.
- Wat niet werkt, wordt een wijzigingsvoorstel, eerst gecontroleerd door socrates-licht, met Carlo's akkoord vóór er iets aan skills of agents verandert.
- Daarna kan Carlo, als hij dat wil, fase 8 doen: de afbouwlijst in `afbouwlijst-paperclip.md`.

## Werkafspraken
- Elke vraag aan Carlo gaat via de vragendialoog: hoogstens 4 per keer, elk met "Het gaat om" in gewone taal, de kosten en de baten eerlijk, het advies als eerste optie.
- Commit en push alleen op vraag van Carlo.
