---
name: pr-lifecycle
description: "Beheert in de pilot de pull request van een feature vanuit de hoofdsessie: pushen, draft-PR aanmaken na de eerste goedgekeurde taak, PR bijwerken, rebasen alleen vóór de eerste push, CI lezen en op ready zetten als de lokale gates groen zijn (en de project-CI groen, als die op een draft draait). Gebruik na een goedgekeurde taak en aan het einde van een feature. Commit niet zelf en merge nooit."
---

# PR-levenscyclus (hoofdsessie, pilot)

**Status:** concept in staging. **Taal:** Nederlands.

## Doel
De PR volgt de voortgang van de feature zonder dubbele PR's of commits. De hoofdsessie doet dit in de pilot (besluit 14); de rol ROL-22 kan later naar AGT-24 pr-manager als de meetpunten dat vragen.

## Regels
1. **Geen commit.** Developers en Trace committen zelf (besluit 10). De hoofdsessie pusht, werkt de PR bij en rebaset.
2. **Draft** na de eerste goedgekeurde taak (ADR-003). Voor het aanmaken: zoek de PR op **branchnaam** (`gh pr list --head <branch>`); bestaat hij, werk hem bij. Maak de PR met `gh pr create --draft --base <basisbranch>` (pilot: `slice_1`).
3. **Titel** `feat(<id>): <korte omschrijving>`; **tekst** met samenvatting, Feature Brief (zie `status-report`), traceerlink (backlog-id, branch, commits, tests), checklist (gates, review, Atlas, CI) en merge-risico (omkeerbaar of niet, blast radius).
4. **Rebase alleen vóór de eerste push**: lokaal, op de basisbranch van de feature (pilot: `slice_1`); push daarna met een gewone `git push -u origin <branch>`. Na de eerste push **geen rebase en geen force-push meer**: alleen gewone commits en gewone pushes (besloten door Carlo, 2026-12-10: de push-hook van het pilotproject blokkeert `--force-with-lease`, een refspec en een andere remote). Is de basisbranch intussen verder gegaan, meld dat dan aan de gebruiker in plaats van te rebasen. Nooit een gewone `--force`, nooit op `main`. Het werkmiddel `rebase-push` pusht nu altijd met `--force-with-lease` en past daarom niet bij zo'n project (BOUWPLAN, nog te doen).
5. **Ready voor review** (besloten, A12, 2026-12-10: de loop zet de draft-PR zelf op ready met `gh pr ready`; de gebruiker keurt goed en merget; de toestemming voor `gh pr ready` en `gh pr edit` is niet getest) alleen als: feature-review goedgekeurd zonder open P2/P3 uit de laatste taak, Atlas CONFORM of DEVIATION_MINOR, de branch schoon gerebaset vóór de eerste push (daarna geen rebase, regel 4), de **lokale gates groen** (uitslag van `gate-runner`: build met waarschuwingen als fout, tests met een dekking van minstens 80 procent op gewijzigde regels, `format`; plus de secret-scan van de hoofdsessie), Feature Brief in de PR (alle beweringen met verwijzing). **Project-CI:** draait de CI van het project niet op een draft-PR (pilot asp-facturen: de verzamelcheck `CI` draait pas na goedkeuring van de PR, niet op een draft; besluit A9, 2026-12-10), dan is "CI groen" geen voorwaarde om op ready te zetten maar volgt daarna: zet in de Feature Brief "CI nog niet gedraaid (draft)", laat de gebruiker de PR goedkeuren, lees dan de CI-uitslag en meld een rode CI direct; de gebruiker merget pas bij groene CI. Draait de CI van het project wel op een draft, dan blijft "CI groen" een voorwaarde voor ready. Niet technisch af te dwingen op GitHub: het is jouw procedure.
6. **Merge doet alleen de gebruiker** (GOV-42). Geen auto-merge instellen.
   **Na een wijzigingsverzoek van de gebruiker** op de PR: zet de PR **terug op draft** tot de gelabelde rework-taak klaar is (ADR-003; de procedure staat niet getekend in het model). Nieuw werk dat de gebruiker noemt is een voorstel in `docs/backlog/proposals/`, geen uitbreiding van de feature.
7. **Notificatie** bij ready via GitHub; de gebruiker als reviewer aanvragen is een **aanname** (04 r.90: GitHub staat geen review-aanvraag toe aan de auteur van de PR; werkt alleen met een aparte agent-identiteit, niet geverifieerd). Fallback: lokale push-melding (`notify`). Rustige uren: alleen rood meldt actief.

## Idempotentie
Elke push en elke PR-actie krijgt een eventregel met taak-id en stap. Bij hervatten: eerst `git status`, `index.lock` opruimen, onvoltooide rebase afbreken, dan pas de stap herhalen.

## Aannames die nog niet geverifieerd zijn
Branch protection op de repo, en een aparte agent-identiteit zonder merge-rechten (04 §5). Zonder dat is "geen merge" alleen een afspraak.

## Validatie
Geen tweede PR voor dezelfde branch; geen force-push; ready alleen met groene lokale gates (en groene CI als het project die op een draft draait); geen commit door de hoofdsessie.
