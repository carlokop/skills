Afhankelijk van: S03-001 – de PDF-generator moet bestaan voordat de mail hem kan meesturen.

Afhankelijk van: S02-004 – gebruikt `IMailKanaal` uit slice 2.

Mag parallel met: S03-003 – beide wijzigen `src/Program.cs` (registratie); conflict lost de bouwer op.

```yaml
item: "S03-004"
slice: "S03"
werkpakket: "WP-3.2"
werkpakket_pad: "docs/architecture/implementation-plans/slice-03.md#wp-32"
stack: "dotnet"
ui_impact: "none"
developer_variant: "neo"
variant_reden: "gewone servicelogica"
risico_triggers:
  - "2"
skills_required:
  - "test-driven-development"
  - "verification-before-completion"
  - "ponytail:ponytail"
  - "stack-dotnet"
verwachte_bestanden:
  - "src/Facturen/FactuurVerzender.cs"
  - "db/migrations/20261220_factuur_mail.sql"
hotspots:
  - "db/migrations/2026*_factuur_mail.sql"
gebruikt_door:
  - "S03-006"
database: "plan §5, tabel factuur_verzending (nieuw)"
contract: "contract.yaml#/paths/~1api~1facturen~1{id}~1verstuur"
controlecommando:
  - "dotnet build -warnaserror"
  - "dotnet test"
lees_eerst:
  - "docs/architecture/model/klassediagram.md#facturen"
criteria:
  - id: "AC-1"
    tekst: "Een verstuurde factuur krijgt status 'verzonden' en een tijdstempel"
    afgeleid: false
  - id: "AC-2"
    tekst: "Bij een ongeldig e-mailadres volgt 422 met code `FACTUUR_ADRES`"
    afgeleid: true
```

## Doel
Een factuur per e-mail versturen. De status wordt bijgehouden.

## Klassen en methoden
| Klasse | Methode | Zichtbaarheid | Bron |
| --- | --- | --- | --- |
| `FactuurVerzender` | `Task<Result> VerstuurAsync(Guid factuurId, CancellationToken ct)` | public | klassediagram#facturen |

## Taakplan
1. Test eerst: `VerstuurAsync_zet_status_verzonden`.

## Buiten scope
PDF maken.

## Open vragen

## Extra DoD
Algemeen: zie `CONSTRAINTS.md`. Extra:
- [ ] Geen e-mailadres in de log.

## Subtaken
geen

## Testplan deel A
| AC-id | niveau | case-type |
| --- | --- | --- |
| AC-1 | unit | happy |
| AC-2 | integratie | fout, grens |
| voorganger S03-001 | integratie | happy |
| voorganger S02-004 | n.v.t. | alleen gedeeld bestand, geen gebruik van de code |
