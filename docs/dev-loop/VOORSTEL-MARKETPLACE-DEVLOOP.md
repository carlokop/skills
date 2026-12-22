# Voorstel: de plugin `devloop` blijvend installeerbaar maken

Status: voorstel. Er is niets gewijzigd in `.claude-plugin/marketplace.json` en niets verplaatst of gecommit. Jij beslist en voert door.

## Wat nu is

De marketplace `carlokop` (`.claude-plugin/marketplace.json`) kent vijf plugins, elk met een map onder `agents/`. De plugin `devloop` staat als concept in `docs/dev-loop/werkmiddelen-staging/devloop-plugin/` en is dus niet te installeren. Tot dan werkt `claude --plugin-dir <map>` per sessie.

## Voorstel (twee keuzes)

**Keuze 1: waar staat de plugin?**
- **a (aanbevolen): `agents/devloop/`**, gelijk aan de andere plugins. Je verplaatst dan de inhoud van `devloop-plugin/` (zonder `tests/` en `SOURCE.md`, die horen bij de staging) naar `agents/devloop/`. Daarna is `skills-staging/` de bron en de plugin de kopie, zoals nu al met `devloop-plugin/`.
- b: de marketplace wijst naar de stagingmap. Geen verplaatsing, maar de installatie hangt dan af van een map in `docs/`.

**Keuze 2: de wijziging in `.claude-plugin/marketplace.json`** (bij keuze a), een extra regel in `plugins`:

```json
    {
      "name": "devloop",
      "source": "./agents/devloop",
      "description": "Dev-loop (Loop 2): task-planner, simplicity-guard en skills voor het bouwen van Ready backlog-items."
    }
```

## Volgorde na jouw akkoord

1. Verplaats of kopieer de pluginmap naar `agents/devloop/` en controleer: `claude plugin validate agents/devloop`.
2. Voeg de regel hierboven toe aan `marketplace.json`.
3. Commit, in dezelfde commit als de B6-wijzigingen van Sentinel en Trace (met een versie-ophoging van `sentinel` in zijn `plugin.json`).
4. `claude plugin marketplace update carlokop`, dan `claude plugin install devloop@carlokop` en `claude plugin update sentinel@carlokop`. Daarna een nieuwe sessie.

## Let op

- De plugin heeft een eigen versie (nu 0.1.0, "CONCEPT, niet geactiveerd" in de beschrijving). Pas die tekst aan voor je hem blijvend installeert.
- Of de hook de agents van `devloop` (`devloop:task-planner`) herkent, is niet vastgesteld; dat blijkt in B10.
- Neo en Trace installeer je pas bij B10 (jouw besluit, 2026-12-11).
