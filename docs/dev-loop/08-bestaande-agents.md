# Bestaande agents: wat verandert er per agent (pakket 2)

**Versie 1.17.** Akkoord van Carlo op de vragen 1 t/m 11 (2026-12-10); vraag 12 tot en met 14 zijn beantwoord (2026-12-10); invulplek deels open (Next.js-versie, pas relevant voor F1-003). Wie wat getoetst heeft staat in [CONTROLE-PAKKET-2.md](CONTROLE-PAKKET-2.md), de stand van de bouw en de tests in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand) (enige plek). Doorvoeren volgt pas na de voorwaarden in [VERVOLG-NA-AKKOORD.md](VERVOLG-NA-AKKOORD.md). Er is niets geactiveerd en geen bestaand agentbestand gewijzigd.
**Legenda:** *Beschermd* = apart akkoord van Carlo per bestand (doorvoerlijst, tabel "Beschermde bestanden"). *Geen* = niets te wijzigen. Regelnummers zijn nagelopen in de bestanden (feit), voor zover bij het voorstel vermeld.

## 1. Per agent

| Agent | Bestand | Verandert | Voorstel | Doorvoerlijst | Beschermd | Waar uitgewerkt |
|---|---|---|---|---|---|---|
| AGT-29 Sentinel | agents/sentinel/agents/sentinel.md | `Write` erbij (r.6); r.3 en r.24 laten het eigen rapportbestand toe; r.41 CI-regel gelijk aan sentinel-review r.128. **Pas activeren na de padcontrole** (02 §3.2) | PRP-223 (besluit 34, organisatiemodel), PRP-224 (vraag 13) | rij 1 | ja | 02 §5.1 |
| AGT-29 Sentinel | agents/sentinel/skills/sentinel-review/SKILL.md | r.9 en r.137-138: rapport ook naar het pad van de aanroeper (zonder pad: alleen eindbericht); vaste velden bovenaan het rapport (`besluit`, `bereik`, `hoogste_ernst`, `ci`, `ontwerpvragen`, `specvragen`, `niet_uitgevoerde_controles`) | PRP-223 | rij 2 | ja, apart bestand; **niet "ongewijzigd"** | 02 §5.1 |
| AGT-03 Atlas | agents/atlas/agents/atlas.md | advies: **niets** (verdict onder `docs/architecture/verdicts/` op pad van de opdracht; daarvoor een ignore-regel in de klantrepo, archivering en een pad in 04 §4). Alleen bij de kleinste wijziging: r.102 | PRP-223, OPEN-219 | rij 3 | ja | 02 §5.2 |
| AGT-30 Neo | agents/neo/agents/neo.md | advies: **niets** (dev-report via de opdracht). Kleinste wijziging: r.55 | PRP-223, OPEN-219 | rij 4 | ja | 02 §5.3 |
| AGT-20 Neo-licht | agents/neo/agents/neo-licht.md | idem; kleinste wijziging: r.43-44 | PRP-223, OPEN-219 | rij 4 | ja | 02 §5.3 |
| AGT-21 Neo-diep | agents/neo/agents/neo-diep.md | idem; kleinste wijziging: r.40-41 | PRP-223, OPEN-219 | rij 4 | ja | 02 §5.3 |
| AGT-31 Trace | agents/trace/agents/trace.md | advies: kleinste wijziging van r.22 (eigen testrapport op het pad van de aanroeper) | PRP-223, OPEN-219 | rij 5 | ja | 02 §5.4 |
| AGT-02 Socrates | agents/socrates/agents/socrates.md | **geen** wijziging aan de agent. Wel de skills `requirements-clarification` (paginabrieven), `backlog-regie` en `regie`, die Socrates zelf gebruikt (zijn gedrag verandert, zijn bestand niet), en `vragen-en-akkoordrondes`. **`vragen-en-akkoordrondes` wordt voorgeladen door socrates.md r.9 en atlas.md r.9: twee beschermde agents veranderen van gedrag zonder dat hun bestand verandert** (zie onder) | PRP-205, PRP-225, PRP-226 | tabel Skills | agent: ja; de skills niet | 05 §3 |
| AGT-03 Atlas (skills) | agents/atlas/skills/ | Atlas gebruikt zelf `architect-implementation-plan` (plandekking, 05 §3), `regelbestanden-en-kwaliteitslat` (werkregel 1 in de klantrepo) en laadt `vragen-en-akkoordrondes` voor: zijn gedrag verandert, atlas.md niet | PRP-202, PRP-226 | tabel Skills | agent: ja; de skills niet | 05 §3 |
| AGT-09 Socrates-licht | agents/socrates/agents/socrates-licht.md | **geen**; antwoordt in de bouw alleen als het letterlijk uit het goedgekeurde document volgt (r.20) | PRP-205 | — | nee | 02 §5.6 |
| AGT-10 Atlas-licht | agents/atlas/agents/atlas-licht.md | **geen** | — | — | nee | 02 §5.6 |
| AGT-08 hoofdsessie | geen bestand | skills en regels (zie 02 §5.5); verplaatsen van taakbestanden pas na PRP-226 | PRP-201, PRP-210, PRP-226 | tabel Skills | nee | 02 §5.5 |
| AGT-22 task-planner, AGT-23 simplicity-guard | nieuw, in `agents-staging/` (plugin `devloop`, P2-3) | volledige conceptdefinitie; geen bestaand bestand | PRP-200 | tabel Agents | nee | 02 §5.7 |

## 2. Wat blijft zoals het is, ook al staat het in de loop
- Neo, Neo-licht en Neo-diep committen zelf op de featurebranch (r.25, r.28, r.24; besluit 10); Trace ook (r.27). Verandert niet. De hoofdsessie eist in de opdracht wel een commit-trailer met taak-id en stap (04 §7) en commit zelf niet.
- De stopregels van Neo (twee fixpogingen, auth/RLS/migratie, r.28-31), Neo-licht (één herstelpoging, r.27) en Neo-diep (geen twee-pogingen-stop; alleen schema, contract of dependency, r.34) blijven; in de loop telt een stop als storing, niet als herstelronde (besluit 19c). De variantwissel regelt de hoofdsessie (`dev-loop-orchestration`), niet de definitie.
- Sentinel blijft read-only voor code en antwoordt in het eindbericht; alleen een rapportbestand is erbij gekomen als voorstel. Atlas schrijft alleen documentatie onder `docs/` en doet geen code-review (besluit 16).
- Atlas heeft in zijn definitie Write, Edit en Bash; 04 §5 r.81 noemt hem read-only. Dat verandert dit pakket niet: keuze C2 (GOEDKEURING-PAKKET-2.md, vraag 6).

## 3. Gevolgen buiten pakket 2 (niet door mij gedaan)

| Wat | Waar | Eigenaar | Afhankelijk |
|---|---|---|---|
| Ritme naar de runway-variant, draft/-map, taakbestanden door de hoofdsessie, vragen asynchroon, CHG-080 vervalt (PRP-225, PRP-226, PRP-208; FND-238) | organisatie/ (model 1.0) | Carlo, of Socrates op zijn verzoek | blokkeert het doorvoeren van backlog-regie en regelbestanden-en-kwaliteitslat, niet de pilot in stap-modus met de huidige regel |
| Wijzigingsvoorstellen aan pakket 1 (FND-228; PRP-201, 203, 205-217, 219-220, 222-223, 225-226; FND-239) en de aanvullingen van dit pakket: plek van `state.json` en `.devloop/` (04 §4, §5), rapporten per ronde, `diff.patch` en `plan-uittreksel.md` als overdrachtsbestand, pad van `atlas-verdict.md`, uitzondering voor `test-report.md` (04 §5 r.81), Atlas-regel in 04 §5 (keuze C2), inbox-typen modelkeuze en open securityrisico (04 §4) | `docs/dev-loop/` buiten organisatie/ | maker van pakket 1 | na akkoord; ik heb ze niet doorgevoerd |
| Taakbestand naar `done/` vóór de merge, door de bouwer (Carlo, 2026-12-11) | organisatie/ (model 1.0), zie VERVOLG §3 (WV-A13) | Socrates stelt op, Carlo voert door | A13 besloten; niet doorgevoerd |
| Padcontrole (hook), deny-regels en de plek ervan in `settings*.json` (keuzes C3, C4) | `.claude/settings*.json` of gebruikersinstellingen, scripts buiten de repo | Carlo of de aanroeper | activering, niet gedaan; een weigertest (09 §4.2) is voorwaarde voor Sentinel `Write` |
| `.gitignore`-regel (of `.git/info/exclude`) voor `.devloop/` en bij het Atlas-advies `docs/architecture/verdicts/` | klantrepo | Carlo of de aanroeper (een commit; de hoofdsessie commit niet) | P2-2; niet getest |
| `docs/besluiten.md` en `docs/backlog/proposals/` in de klantrepo | klantrepo | hoofdsessie schrijft, Carlo commit | P2-9; map niet afgestemd met organisatie/ |
| Werkmiddelen bouwen | scripts | aanroeper | zie 09 §3 |

## 3b. Een hook die gedrag verandert zonder dat een agentbestand verandert
De padcontrole (02 §3.2) geldt, volgens het besluit van Carlo bij vraag 8, buiten de loop alleen voor Sentinel en simplicity-guard. Atlas, Neo en Trace en onbekende agents blijven buiten de loop ongemoeid. (De andere optie, alleen met regelbestand, is niet gekozen: een gewist regelbestand zou de controle uitzetten.) Dat raakt geen agentbestand maar wel hun gedrag; het staat daarom als gevolg bij C4.

**Aanvulling 1.2 (akkoord van Carlo, 2026-12-10, GOEDKEURING vraag 8):** de hook doet buiten de loop iets meer dan dit besluit: voor elke subagent weigert hij een Bash-opdracht van meer dan 4096 tekens en schrijven naar hookscript en regelbestanden, en zodra er ergens één regelbestand van een actieve feature bestaat, weigert hij Neo, Neo-licht, Neo-diep, Trace en de planner te schrijven buiten een worktree, ook in andere projecten. Dat raakt ook hun gedrag zonder dat hun bestand verandert (02 §3.2). Een regelbestand van een afgeronde feature moet dus worden opgeruimd; de hoofdsessie doet dat nu met de hand, een werkmiddel komt later (BOUWPLAN B8).

## 4. Volgorde van doorvoeren (voorstel)

1. Carlo heeft over dit pakket beslist (GOEDKEURING-PAKKET-2.md, 2026-12-10), per beschermd bestand apart, en over C1 t/m C5.
2. Padcontrole (hook) bouwen en met de weigertests van 09 §4.2 controleren; pas daarna Sentinel `Write` geven (FND-236). De deny-regels (C3) horen daar ook bij.
3. Plugin `devloop` aanmaken uit `agents-staging/` en `skills-staging/` en installeren; afsluitende controle dat de agents de skills vinden.
4. Wijzigingen van pakket 1 doorvoeren (WV), inclusief de plek van `.devloop/` en de ignore-regel.
5. organisatie/ wijzigen (Carlo), daarna de skill-uitbreidingen van 05 §3 (let op: `vragen-en-akkoordrondes` raakt het gedrag van Socrates en Atlas).
6. Pilot (09).

Stap 2 moet vóór de pilot; stap 5 niet.
