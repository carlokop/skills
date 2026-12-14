# ADR-002: Parallelle eenheid is de feature

> **Vervangen door [ADR-008](ADR-008-branch-en-pr-model.md) (2026-12-14, CHG-208).** Deze tekst geldt niet meer.

**Status:** aanname A1 (niet gevraagd; voorstel). **Besluit:** één feature = één worktree = één branch `feat/<id>-<slug>` = één draft-PR. Taken binnen een feature zijn sequentieel; onafhankelijke stappen (tester ∥ reviewers) en meerdere instanties van dezelfde agent mogen parallel.
**Grenzen:** alleen features zonder voorspelde bestands- of migratieoverlap starten tegelijk, anders serialiseren. Per worktree eigen poorten, testdatabase en `.env`. Begin met 1 feature in de pilot, daarna 2; opschalen alleen op gemeten pieken. Een OOM op de computer neemt VS Code en Claude Code mee; zware stappen draaien waar eenvoudig met een eigen limiet.
**Waarom:** de feature is de kleinste eenheid die één PR en één review verdient; een taak is te klein, een slice te groot.
