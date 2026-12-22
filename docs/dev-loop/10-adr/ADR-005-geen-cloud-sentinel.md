# ADR-005: Codereview binnen Claude Code, geen cloudreview op GitHub

> **Vervangen door [ADR-007](ADR-007-cloud-sentinel.md) (2026-12-14, CHG-208).** Deze tekst geldt niet meer.

**Besluit van Carlo (Checkpoint 1):** de codereview draait binnen Claude Code, niet in GitHub.
**Gevolg:** de Sentinel-cloudpoort uit §4.15 (commentaar plaatsen, 👀, wachten op een uitkomst-commentaar, time-out en herhalen) vervalt uit het model. Sentinel blijft de lokale review: één definitie voor `code-reviewer` en `security-reviewer`, aangeroepen per taak en per feature (G-10), incrementeel vanaf de laatst goedgekeurde commit, antwoordt alleen aan de aanroeper. `pr-manager` plaatst geen reviewcommentaar.
**Wat daarmee verdwijnt aan risico:** een commentaar dat nooit wordt opgepikt en een cloudlimiet. **Wat blijft:** een tokenlimiet in de lokale sessie is een infrastructuurfout met terugval naar een ander model (te toetsen in de pilot).
