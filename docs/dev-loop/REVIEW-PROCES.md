# Onafhankelijke review van pakket 1 en wat ik ermee deed

**Door:** een agent met schone context (`atlas-licht`), alleen lezen, zonder mijn redenering. 24 bevindingen (4 BLOCKER, 14 MAJOR, 6 MINOR). Het rapport stond tijdens het schrijven van `GOEDKEURING-PROCES.md` nog niet klaar, daarom meldde het dat bestand terecht als ontbrekend; dat bestand en dit staan er nu.

## Verwerkt
| # | Bevinding | Wat ik deed |
|---|---|---|
| 1 | m04: "extra ronde" kon T_fix niet bereiken (teller) | Flow gaat nu rechtstreeks naar het herstel, buiten de teller |
| 2 | m02 stuurde na herstel opnieuw door T_dev; uitgangen van m04 hadden geen terugweg | m02: herstel gaat naar Atlas; m03: uitgang "taak gestopt of planwijziging" met eindpunt en route via m01; m01: planwijziging naar Loop 1 |
| 3 | R5 en R11 rustten op onbewezen GitHub-aannames | 04 §5 en ADR-004 herschreven als aanname met de te verifiëren punten (aparte agent-identiteit, review-aanvraag, ready-schakelaar, branch protection) |
| 4 | Ontbrekende goedkeuringspagina, verouderde samenvatting | Aangemaakt en bijgewerkt (kosten en open vragen) |
| 5 | Rebase tegenover force-push | `--force-with-lease` op de eigen featurebranch, alternatief merge van `main` |
| 6 | Gate rood zonder uitgang | m02: foutgrens "Gate rood" naar de herstelronde; m03: "CI rood of rebase-conflict" |
| 7 | X_ver zonder uitgang voor remarks en zonder laatste-taak-regel | Uitgangen met voorwaarde op de pijlen (remarks: carry-over; in de laatste taak: herstel) en documentatie op het element |
| 8 | Taakbrief zonder DoR-faal, Atlas per taak | Doc op T_pl en T_atl; berichtstroom planafwijking naar Carlo |
| 9 | m03-gaten | Atlas-eindpunt benoemd, CI-fout, verdictnamen, teller en wachtgedrag in de documentatie |
| 10 | Infra-lussen zonder teller of duur | Duren en teller als startwaarden (04 §7, docs op de elementen) |
| 11 | m01 | Planwijziging, aanpassen, later/eerst aanpassen toegevoegd; de bewaking start Loop 1 niet meer zelf; eenvoudscheck als eigen taak |
| 12 | m05 | Multi-instance (parallel per feature), selectie uit de go, geheugencheck vóór elke zware stap, modi in 04 §7 |
| 13 | m06 | Urgentiestijging werkt het open item bij; "binnen plan uitbreiden" benoemd |
| 14 | m07 | Risicobeoordeling per vraag door `task-planner` of `atlas`; reactievenster; later antwoord |
| 15 | m08 | Hervatten na design system, a11y-blocker terug naar ontwerp, teller |
| 16 | m09 | Foutpaden voor uitrol, no-go met terugdraaien, productie-geheim, monitorcriterium |
| 17 | Tegenstrijdigheden | "Dezelfde toetsers", zwaarder model binnen goedgekeurde grens, DEVIATION_MAJOR, Feature Brief door `status-reporter`, RACI-uitleg |
| 19 t/m 24 | ADR-003 terug naar draft, eenvoudscheck als taak, idempotent hervatten, noodstop, slaap, tests achteraf | Beschreven in 04 §7 en ADR-003 |

## Bewust niet verwerkt
| # | Reden |
|---|---|
| 7, 8 (deels) | m02 zit op de grens van 25 elementen: "Taak afgekeurd naar T_pl/Loop 1" en CI-rood in m02 zijn als tekst gedekt, niet als extra element |
| 9 | Timer op "wachten op Carlo" (W_bes): de PR wacht in de inbox; een herinnering volgt uit het meldbeleid, geen aparte timer |
| 13 | Een eigen "urgentie gestegen?"-gateway in m06: opgelost met tekst om het diagram klein te houden |
| 15 | Een `ui_impact`-gateway in m02: staat in de documentatie op T_pl; m02 zit op 25 elementen |
| 18 | Data-objecten, conditionExpressions en `calledElement`: niet gemodelleerd; de overdracht staat als bestandsnaam op de pijlen. Dit is een **bewuste afwijking van §6** (Data) en kan in pakket 2 alsnog |
| 18 | Parallelle gateway: een inclusieve is bewust gekozen (security alleen bij trigger); `conditionExpression` ontbreekt, de voorwaarde staat in het label |
| 18 | Message events zonder message flow (m01, m05 t/m m09): externe of andere-model triggers, bewust |
| 15 | `ui-designer` en `design-reviewer` als "later" terwijl de pilot Next.js bevat: **vraag aan Carlo** (UI-taken in de pilot of niet) |
