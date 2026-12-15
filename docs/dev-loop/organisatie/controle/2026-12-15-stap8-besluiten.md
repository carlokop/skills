# Besluiten bij doorvoerstap 8 (devloop-skills), 2026-12-15

Vastgelegd tijdens de herstelrondes van stap 8. C = besluit van Carlo (ROL-01), H = keuze van de hoofdsessie die het goedgekeurde model volgt of een gat dichtzet; Carlo ziet de H-keuzes bij het akkoord op stap 8.

## Besluiten van Carlo
- **C1 Neo-diep:** een taak die al twee keer is gezakt, bouwt de derde keer met neo-diep (derde testronde, en een extra ronde na GOV-37 (b)); ook na een stop van de bouwer.
- **C2 Omvang:** boven ~400 gewijzigde regels alleen een signaal in de taakbrief (de review gaat dan in delen); alleen een taak die niet in één sessie past, gaat terug naar Atlas (Loop 1).
- **C3 Hersteltaken uit de review van de feature-PR:** naam "Herstel feature n", koppeling `Herstel` ("is herstel van") naar het epic.
- **C4 Refspec:** nooit force, nooit een refspec naar een andere branch, nooit naar main; een expliciete refspec naar dezelfde branchnaam mag (ADR-008 verduidelijkt).
- **C5 Backendtaak na het akkoord op de frontend** mag het goedgekeurde scherm een beetje aanpassen; de design review van Trace vangt afwijkingen.
- **C6 Trace na de bouw:** eerst het testplan uit de acceptatiecriteria zonder de code van de bouwer te lezen; SKIP alleen met verwijzing naar een bestaande, groene test.

- **C7 Taak-PR minimaal:** titel `<Jira-sleutel> <titel>`, tekst `Jira: <sleutel>`, commentaar met de gate-uitslag.
- **C8 Epic van de werkmap:** de backlog-manager leidt het af uit de uitgecheckte branch (featurebranch als commentaar op het epic), in een tweede worktree uit het pad.
- **C9 Besluitenlogboek:** elk besluit als Jira-commentaar op het epic (`BES-<nr>`) en lokaal in `.devloop/besluiten.md`, buiten git; geen `docs/besluiten.md` tijdens de loop.
- **Akkoord op stap 8:** Carlo, 2026-12-15.

## Keuzes van de hoofdsessie
- **H1 Reviewverzoek:** AGT-32 plaatst het verzoek (ACT-33.15) en het ene nieuwe verzoek (ACT-33.3) en geeft comment-id en tijdstip terug; AGT-33 pollt met `review-poll --verzoek-id --eerste-verzoek` (na een nieuw verzoek ook `--na-nieuw-verzoek`). `parts=<n>` staat in de verzoekregel van AGT-32.
- **H2 Statustabel Jira:** `.devloop/jira.json` in de hoofdworktree, buiten git; AGT-32 maakt hem de eerste keer, de hoofdsessie geeft het pad mee.
- **H3 Rondes:** AGT-32 telt uit de `Herstel`-koppelingen; de hoofdsessie vraagt het aantal.
- **H4 Eén Jira-sjabloon "Reviewuitkomst"** in jira-taakstroom, waarden: geslaagd, afgekeurd, onvolledig, overgeslagen, mislukt, tijd op, te groot.
- **H5** Na 2 herstelrondes vervallen P2/P3 met de vaste reden "niet hersteld: maximum van 2 herstelrondes bereikt".
- **H6** Commit- en mergeberichten van de loop zijn Nederlands, met trailers `Jira:`, `Stap:`, `Ronde:`.
- **H7** Geen statusoverzicht op verzoek in status-report.
- **H8** Geen Sentinel-wijzigingscodes of herkomst in de skilltekst.
- **H9 Routering Klaar voor merge:** kijkt naar taken (het epic blijft In Progress); een open "Herstel feature n" van dat epic gaat voor, in elke status vóór Done; geen tweede hersteltaak voor dezelfde bron zolang er een open is.
- **H10 Rondes per bron:** eerste comment `Bron: <…>` op elke hersteltaak; feature-PR: securityreview max 2, featuretest/Atlas/CI/conflict/Carlo samen max 3; taakniveau: `Bron: <codereview|securityreview>`.
- **H11 Inbox-items:** AGT-32 schrijft ze, de hoofdsessie levert de aanbevolen keuze; het vragenpakket is van de hoofdsessie.
- **H12 Backendtaak na GOV-48:** `ui_impact: none` als het scherm niet verandert; anders `minor` met markering "na akkoord frontend": geen tweede frontendroute, wel `impeccable`, UI-gates en design review.
- **H13 Twee tellers:** het rondenummer in bestanden en trailers loopt altijd op en wordt nooit hergebruikt; de teller voor de grens begint na een GOV-37-besluit opnieuw.
- **H14 Neo-diep** na twee mislukte fixpogingen of bij een onduidelijke oorzaak: direct, binnen de modelgrens (zoals vóór stap 8); GOV-46 alleen daarbuiten.
- **H15 `app_slug`:** de hoofdsessie vraagt Carlo bij de eerste koude start (standaard `ck-sentinel`) en geeft het aan AGT-32 mee, die het in `.devloop/jira.json` schrijft bij het aanmaken; daarna uit dat bestand.
- **H16 Ready-poort:** "AC en pakketten goedgekeurd <datum>" als Jira-comment en via decision-log; de bewaarde taakbrief blijft letterlijk.
- **H17** Een lokaal rapport zonder verplicht kopveld is ONVOLLEDIG: één keer opnieuw vragen, dan GOV-37 (a).
- **H18 Featurebranch:** aangemaakt zonder checkout; PRC-34 checkt hem uit voor de merge van main en de featuretest en zet daarna de base branch terug.
- **H19** Een bestaande taak- of featurebranch wordt uitgecheckt, nooit opnieuw gemaakt.
- **H20 Overgeslagen securityreview:** PR-tekst "Securityreview overgeslagen (besluit Carlo)"; bericht aan Carlo "Securityreview overgeslagen op jouw besluit".
- **H21** Paden: `.devloop/<epic>/<taak>/`.
- **H22** Geen "pilot" of andere herkomst; plaatshouders in het Engels.
- **H23 Nieuwe taakbrief per ronde:** elke nieuwe ronde (ook na rode gates en na GOV-37 (b)) loopt via de taakplanner, zodat `task-brief-r<n>.md` altijd bestaat.
- **H24 Testrapport per criterium:** PASS / FAIL / SKIP / NIET GETEST; NIET GETEST telt als gezakt. SKIP verwijst naar een bestaande groene test.
