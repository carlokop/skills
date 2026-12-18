# Voorstel CHG-217 – Testdatabase door de testscripts van het project, niet door het werkmiddel

Status: Goedgekeurd (2026-12-18, Carlo; besluit bij vraag 1 van de werkmiddelspecificatie) · Versie: 0.1 · Datum: 2026-12-18 · Door: Socrates (AGT-02)
Bouwt op: [voorstel-chg-214.md](voorstel-chg-214.md) v0.11 (Goedgekeurd 2026-12-17, nog niet doorgevoerd), `processen/PRC-37-parallelle-taakstroom.md` v0.10, `processen/PRC-35-parallelle-features.md`, `register.yaml` 0.13. Doorvoer samen met CHG-214, CHG-215 en CHG-216.

**Legenda:** ACT stap · XP beslispunt in PRC-37 · ASM aanname · CAP capability · AGT-08 hoofdsessie · AGT-32 backlog-manager · omgevingsbestand = `<hoofdworktree>/.devloop/omgeving/<naam>.env` van `worktree-lifecycle` (het "bestand met overschrijvingen" van ASM-254).

## 1. Besluit
Carlo, 2026-12-18, vraag 1 van [WIJZIGINGEN-CHG-214-216-SPEC.md](../werkmiddelen-staging/WIJZIGINGEN-CHG-214-216-SPEC.md) §10, antwoord "Ja (aanbevolen)": `worktree-lifecycle` maakt en wist de testdatabase niet meer. Het geeft per werkmap alleen een eigen databasenaam (via `{id}`) en eigen poorten door, in het omgevingsbestand. De testscripts van het project starten en wissen hun database zelf.

Vraag 2 (poortreeks en namen van de variabelen in het allowlistbestand, door Carlo goedgekeurd) raakt geen modelrij; die staat in de werkmiddelspecificatie §2.4.

## 2. Geraakte rijen
| ID | Huidige tekst (kern) | Nieuwe tekst |
| --- | --- | --- |
| ASM-248 (CHG-214) | `installeer` per lockfile …; goedgekeurde pakketten van ACT-31.11; **de testdatabase** | `installeer` per lockfile …; goedgekeurde pakketten van ACT-31.11. Geen databasecommando's: de testscripts van het project starten en wissen hun database zelf, met de databasenaam en poorten uit het omgevingsbestand (CHG-217). Rest ongewijzigd |
| ASM-254 (CHG-214) | worktree-lifecycle schrijft per worktree een eigen bestand met overschrijvingen (poorten, database-URL) …; zonder dat bestand bereiken poortblok en database de app niet | … een eigen omgevingsbestand met de variabelen die Carlo in de allowlist goedkeurde (poorten, databasenaam uit `{id}`, eventueel een verbindingsregel); de testscripts en de gate-runner gebruiken het; zonder dat bestand bereiken poortblok en databasenaam de app niet. Rest ongewijzigd |
| ACT-37.4 (PRC-37 v0.10) | … ; **database uit de Jira-key**; laagste vrije poortblok …; bestand met overschrijvingen (poorten, database-URL) (ASM-254) … | … ; databasenaam uit de Jira-key (`{id}`), alleen als variabele, geen database maken; laagste vrije poortblok …; omgevingsbestand (poorten, databasenaam) (ASM-254) … Rest ongewijzigd |
| ACT-37.10 (PRC-37 v0.10) | worktree (zonder `--force`), **database**, poortblok en lokale taakbranch vrij | worktree (zonder `--force`), poortblok, omgevingsbestand en lokale taakbranch vrij; de database wist het testscript van het project zelf (CHG-217) |
| XP19 (PRC-37 v0.10) | Worktree klaar (worktree, **database**, poortblok, installatie)? | Worktree klaar (worktree, poortblok, omgevingsbestand, installatie)? Uitgangen ongewijzigd |
| ACT-34.10 (CHG-214 §4.2) | AGT-32 maakt de featureworktree (**database**, poortblok, bestand met overschrijvingen) … | AGT-32 maakt de featureworktree (poortblok, omgevingsbestand met databasenaam) … Rest ongewijzigd |
| CHG-214 §5 punt 4 | Middelen: database, poortblok en installatie per worktree; daarom start 2 en 2 | Middelen: eigen database (gestart door de testscripts), poortblok en installatie per worktree; daarom start 2 en 2 |
| CHG-214 §6 punt 4, `worktree-lifecycle` | … poortblokken in `.devloop/poortblokken.json` **en database beheren**, per worktree een bestand met overschrijvingen (poorten, **database-URL**) …, subopdracht `installeer` met vaste commando's (per lockfile, goedgekeurde pakketten, **testdatabase**; met lopend-merkteken) … | … poortblokken in `.devloop/poortblokken.json` beheren, per worktree een omgevingsbestand (poorten, databasenaam; reeks en namen uit de allowlist) …, subopdracht `installeer` met vaste commando's (per lockfile, goedgekeurde pakketten; met lopend-merkteken), geen databasecommando's … Rest ongewijzigd |
| ACT-35.4 (register 0.13, PRC-35 r.27) en PRC-35 r.16 | eigen `.env`, poorten, testdatabase | eigen omgevingsbestand, poorten en databasenaam; de testscripts starten de database |
| Skill `worktree-lifecycle` (register 0.13 r.169), doel | … eigen .env, poorten, testdatabase; opruimen … | … eigen omgevingsbestand, poorten en databasenaam (geen databasecommando's); opruimen … |
| CAP-78 Werkruimtebeheer (register 0.13 r.228) | worktree, branch, poorten, testdatabase, .env; opruimen | worktree, branch, poorten, databasenaam en omgevingsbestand; opruimen |

**Niet geraakt:** ADR-002 r.6 en ADR-008 r.26 ("eigen … testdatabase" per worktree) blijven waar: elke werkmap heeft nog een eigen database, alleen het project maakt hem. CHG-215 §7.1 punt 1 en §13 punt 4 (plan-werkmap "zonder poortblok, database of `.env`") en CHG-216 risico 14 blijven ongewijzigd.

## 3. Gevolgen
- **Stack-skills** (`stack-dotnet`, `stack-nextjs`): de testscripts van het project moeten de databasenaam en poorten uit het omgevingsbestand gebruiken en hun database zelf starten en wissen. Dat wordt een eis bij de doorvoer.
- **Risico:** blijft een testdatabase achter na een crash of harde stop, dan ruimt de loop die niet op. Maatregel: de databasenaam is per werkmap uniek (`{id}`), dus een rest botst niet met een andere werkmap; de stack-skill vraagt dat het testscript bij de start een bestaande database met die naam eerst wist.
- Geen nieuwe agent, stap of beslispunt; de uitgangen van XP19 blijven gelijk.

## 4. Modelcontrole (kort)
| Check | Resultaat | Bewijs |
| --- | --- | --- |
| ID's uniek | voldoet | CHG-217 komt nergens anders voor; geen nieuwe ID's verder |
| Elke verwijzing bestaat | voldoet | ASM-248, ASM-254, ACT-34.10, §5 punt 4, §6 punt 4 in `voorstel-chg-214.md` r.80, 86, 145, 222, 238; ACT-37.4, 37.10, XP19 in PRC-37 r.59, 79, 97; ACT-35.4 in PRC-35 r.27 en register r.434; register r.169 en r.228 |
| Alle verwijzingen naar "database beheren" gevonden | voldoet | Grep op "database" in `processen/`, `voorstel-chg-214/215/216.md`, `register.yaml` en `10-adr/`; elke rij die het werkmiddel de database laat maken of wissen staat in §2 |
| Beslissingen en routes | voldoet | XP19 houdt zijn uitgangen; geen route vervalt |
| Goedgekeurd model niet gewijzigd | voldoet | Alleen dit voorstel geschreven; doorvoer samen met CHG-214 |
| Eigen keuze zonder vraag | voldoet | Het besluit is van Carlo; de opruimregel in §3 volgt mechanisch uit "het testscript wist zijn database zelf" |

Oordeel: geen bevindingen.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-18 | Opgesteld na het besluit van Carlo bij vraag 1 van de werkmiddelspecificatie; korte modelcontrole; Goedgekeurd | Socrates (AGT-02) |
