# ADR-003: Wanneer start de draft-PR

> **Vervangen door [ADR-008](ADR-008-branch-en-pr-model.md) (2026-12-14, CHG-208).** Deze tekst geldt niet meer.

**Voorstel:** na de **eerste goedgekeurde taak** van de feature opent `pr-manager` de draft-PR; elke goedgekeurde taak voegt daarna een push toe. Waarom: eerder is er niets te reviewen; later geeft Carlo geen zicht.
**Rebase:** vóór `ready` (G-11), nooit tijdens een lopende taak, met `--force-with-lease` op de eigen featurebranch (alleen `pr-manager`); force-push naar `main` of andere branches blijft verboden. Alternatief zonder force-push: `main` in de branch mergen (extra merge-commit).
**Terug naar draft:** na een wijzigingsverzoek van Carlo zet `pr-manager` de PR terug op draft tot de rework-taak klaar is (niet getekend in het model).
**Wijzigingsverzoek van Carlo op de PR:** een gelabelde rework-taak binnen de scope van de feature (geen scope-uitbreiding); nieuw werk wordt een voorstel (`backlog/proposals/`).
**Open:** bevestigen in pakket 1.
