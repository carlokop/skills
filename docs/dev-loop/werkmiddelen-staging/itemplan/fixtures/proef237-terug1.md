## Item S3-T2 – Factuur versturen per e-mail

Afhankelijk van: S3-T1 – de PDF-generator moet bestaan voordat we hem kunnen versturen.

```yaml
item: "S3-T2"
werkpakket: "WP-3.2"
hotspots:
  - "src/Facturen/**/*.cs"
  - "db/migrations/2026*_factuur_mail.sql"
database: "tabel factuur_verzending (nieuw)"
contract: "POST /api/facturen/{id}/verstuur"
criteria:
  - id: "AC-1"
    tekst: "Een verstuurde factuur krijgt status 'verzonden' & een tijdstempel"
    afgeleid: false
  - id: "AC-2"
    tekst: "Bij een ongeldig e-mailadres → 422 met code FACTUUR_ADRES"
    afgeleid: true
```

### Klassen en methoden

| Klasse | Methode | Zichtbaarheid |
| --- | --- | --- |
| `FactuurVerzender` | `Task<Result> VerstuurAsync(Guid factuurId, CancellationToken ct)` | public |
| `IMailKanaal` | `Task StuurAsync(MailBericht bericht)` | public |

### Taakplan

1. Test eerst: `VerstuurAsync_zet_status_verzonden` (rood).
2. Implementeer `FactuurVerzender` met _dependency injection_ van `IMailKanaal`.
3. Migratie toevoegen; **geen** wijziging aan `facturen`-tabel.

    * let op: tijdzone UTC, niet `DateTime.Now`
    * bedragen als `decimal`, nooit `double`
    

### Extra DoD

- [ ] Logregel zonder persoonsgegevens (geen e-mailadres in de log).
- [ ] Tekens: é ë ï ç ß € ½ “aanhalingstekens” ‘enkel’ — gedachtestreepje … en een emoji ✅.

> Opmerking: regels die beginnen met `>` blijven een citaat.

Pad met underscores: snake_case_naam en **dubbel** en 2_3_4 en <tag> & &.