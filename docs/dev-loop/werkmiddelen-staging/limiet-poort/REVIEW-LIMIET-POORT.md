# Review limiet-poort (SPEC 2026-12-17)

Stand na herreview (ronde 2). De kop hieronder geldt; de kop van ronde 1 staat bij ronde 1.

```yaml
task_id: limiet-poort (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus), herreview ronde 2
besluit: GOEDGEKEURD
bereik: untracked bestanden op HEAD a21bb8417cd29859c7b31a8aecfe59d1847e66a3 (branch feature/backlog-in-jira-chg081); limiet-poort.py sha256 65a29d66a9a1b1c5e6bb28cbb58c477ffefbedb2360953f6c9b3f2d91253305d, test_limiet_poort.py 888b5efdec6bf08649af4bd2b1bbf4df40b632c8d2b69db05e19c16ea839f54b, README.md 626fe6474a2c90ec6463e9ea24b91ae650ee1d067c21f81c3d3c4e6a5bb464de; norm SPEC.md 33726e55bb093b83d3d5390920c748a718e51e5fbe43e9408c0fbc552113d222 (gewijzigd, niet gecommit)
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 85/85 geslaagd
ontwerpvragen:
  - "O3 (open, proefbewijspunt in SPEC §10.2): startwegen buiten de matcher Agent|SendMessage|Workflow"
specvragen: []
niet_uitgevoerde_controles:
  - "dependency-audit, rls-isolation-reviewer, design-drift: niet van toepassing"
  - "gedrag in een echte Claude Code-sessie (BP-1..BP-12): hoort bij de proef"
```

## Ronde 1 (oorspronkelijke review)

Kop van ronde 1:

```yaml
task_id: limiet-poort (werkmiddel, vóór installatie in ~/.config/devloop/bin)
type: code (met securityfocus), ronde 1
besluit: OPMERKINGEN
bereik: untracked bestanden op HEAD c14ee0a81ed8cc86d91df3fd49dbd1c9f4224045 (branch feature/backlog-in-jira-chg081); limiet-poort.py sha256 34dc1010abe8075068c62ce422322940a7451569542d0a76f39df2d8f147809e, test_limiet_poort.py 0deb4a4a4f6b489344f18790cc4656c1335940dabdaa4a1761f24dc677f4ec21, README.md 741fe73e519cfcacc90efa98b8c6d8188338fa5aac62b4a76f9facb07705c6cf; norm SPEC.md b7f6813e558da6675774368d97574844ef8782f154db504c4eb46519c145f9f8 en FEITEN-CLAUDE-CODE.md aafb057110be7c378f24586bf5ae327dcdea7d6416e9702a55c154cd263091b2 (gecommit in c14ee0a)
hoogste_ernst: P2
ci: ontbreekt en gemeld (geen workflow voor werkmiddelen-staging); lokale suite 65/65 geslaagd
ontwerpvragen:
  - "O1: SPEC §5.3 claimregel geeft verwisselde keys als een hervatte agent (SendMessage) en een nieuwe Agent van hetzelfde type binnen 120 s starten (P2-1)"
  - "O2: soort komt uit de typetabel van agent_type, niet uit de reservering zoals SPEC §5.3 zegt (Neo-keuze 3)"
  - "O3 (open vraag): starten in de loop-sessie ook subagents buiten Agent/SendMessage/Workflow om (bijv. een skill met context: fork)? Die passeren de poort zonder weigering"
specvragen:
  - "S1: rate_limits.<venster> = null of {}: als ontbrekend (0%) of als ongeldig (niets schrijven) behandelen? (P3-6)"
niet_uitgevoerde_controles:
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek)"
  - "rls-isolation-reviewer: niet van toepassing (geen multi-tenant code)"
  - "design-drift: niet van toepassing (geen klassen, tabellen, endpoints of pakketten); SPEC-toets zit in de Spec-as"
  - "gedrag in een echte Claude Code-sessie (BP-1..BP-12): niet getoetst, hoort bij de proef (SPEC §10.2)"
```

### Besluit (ronde 1)
**OPMERKINGEN.** Geen P0/P1. De beslisregels (normaal/zacht/hard, AGT-32, planningsagents, Workflow als Agent), de sessielock, fail-closed van `hook` en fail-open van `start`/`stop` volgen de SPEC; elke eigen fout in `hook` wordt exit 2 zonder code. Lezen is `O_NOFOLLOW|O_NONBLOCK` + `fstat` + strikt UTF-8 met grenzen, schrijven atomair met `O_EXCL`, geen proces of netwerk. Vóór installatie: P2-1 (ontwerpvraag O1), P2-2 en P2-3 oplossen of door Carlo laten accepteren.

### Gereviewd bereik
Uncommitted (untracked): `docs/dev-loop/werkmiddelen-staging/limiet-poort/{limiet-poort.py (980 r.), test_limiet_poort.py (879 r.), README.md (74 r.)}` op HEAD `c14ee0a81ed8cc86d91df3fd49dbd1c9f4224045`. Bereik door de aanroeper opgegeven; SPEC.md en FEITEN-CLAUDE-CODE.md gelden als norm.

### Methode
Codereview met security-as. Assen zelf na elkaar (geen subagents): Standards (lessen REVIEW-ITEMPLAN.md, vorm gate-runner), Spec (SPEC §2-§13 met besluiten (a)-(e2)), Security. `code-review-and-quality` gebruikt, met 40 mutaties op een kopie in de scratchpad. Daarnaast acht gerichte experimenten (CLI via de testwrapper) en een tijdmeting met een maximaal register. Hulpcontroles: secrets (gitleaks, map), dependencies (n.v.t.), RLS (n.v.t.), design-drift (n.v.t.), aanvalsvlak (nieuw: hooks op Claude Code-invoer en bestanden in `.devloop`; SPEC §2 en e2 dekken het).

### Samenvatting
- Claimregel: een hervatte agent en een nieuwe agent van hetzelfde type krijgen elkaars key, allebei met `onzeker: false` (P2-1, geverifieerd).
- `fouten.jsonl` loopt vol en wordt nooit geleegd. Daarna verdwijnt `teller_fouten` uit `stand` en worden fouten van `start`/`stop` stil (P2-2, geverifieerd).
- T-32 toetst de AGT-32-voorwaarden in hard niet echt: marker en `run_in_background` weglaten blijft groen (P2-3, geverifieerd).

### Blokkerende bevindingen (P0/P1)
Geen.

### Niet-blokkerende bevindingen (P2/P3)

**[P2-1] Verwisselde keys bij claim: `limiet-poort.py:762-766` (ontwerpvraag O1)**
- Probleem: SubagentStart kiest eerst de niet-geclaimde Agent-reserveringen van hetzelfde type en pas daarna de SendMessage-reserveringen (SPEC §5.3, letterlijk gevolgd). Een hervatte agent van type X pakt zo de Agent-reservering van een nieuwe X-agent.
- Bewijs (geverifieerd): normaal; Agent `neo:neo` "AB-13 bouw" en SendMessage "AB-12 ga door" toegestaan; SubagentStart van de hervatte neo, daarna van de nieuwe. Uitkomst: hervat `key AB-13`, nieuw `key AB-12`, allebei `onzeker: false`. PostToolUse herstelt alleen de nieuwe (AB-13); de hervatte houdt AB-13, en AB-12 heeft geen agent meer.
- Hetzelfde via de terugval: een agent die een Workflow start (reservering zonder `subagent_type`) pakt een openstaande SendMessage-reservering van een ander item.
- Impact: precies het risico van K-4. ACT-25.9 ziet na een onderbreking geen agent bij AB-12 en kan het label weghalen terwijl een agent op AB-12 doorwerkt. Dan kan er een tweede agent op AB-12 starten. De telling blijft goed; alleen de key is fout.
- Trigger: normale stand, een hervatting en een start van hetzelfde type binnen 120 s, waarbij de hervatte SubagentStart als eerste komt. Daarna een onderbreking met ACT-25.9.
- Aanbeveling (keuze van Atlas/Carlo): (a) staan er zowel een typegelijke Agent-reservering als een SendMessage-reservering open, dan niet claimen maar `onzeker: true`. Dat is klein en conservatief. Of (b) bij SendMessage het doel (BP-3, veld `to`) in de reservering bewaren en alleen claimen als het doel klopt.
- Regressietest: het geval hierboven; verwacht bij (a) dat beide agentbestanden `onzeker: true` en `key: null` hebben.

**[P2-2] `fouten.jsonl` vol: melding weg en fouten stil: `limiet-poort.py:698` en `:907`**
- Probleem: `log_fout` voegt een regel toe zolang de grootte ≤ 64 KB is, dus het bestand wordt 64 KB plus één regel. `teller_fouten` leest met grens `MAX_KLEIN` (64 KB): `Leesfout` → `False`. `sessie` leegt `fouten.jsonl` nooit.
- Bewijs (geverifieerd): bestand op 65.533 bytes, daarna één Stop zonder lijst → 65.604 bytes, `teller_fouten` weg. Daarna een echte `start`-fout (`agents/` weg): niets gelogd, geen melding.
- Impact: het enige signaal van de fail-open-route (§2: "teller kan te laag zijn; `stand` toont de melding") valt weg, voor altijd en in elke volgende sessie van het project. Realistisch: als BP-7 niet klopt, schrijft elk Stop-event (elke beurt van de hoofdsessie) een regel van ~75 bytes. Na ~870 beurten is het bestand vol.
- Aanbeveling: lees `fouten.jsonl` met een ruimere grens (64 KB plus de maximale regel), of meld `fouten_vol` zodra het bestand groter is dan de grens; laat `sessie` (bij `genomen`) het bestand legen of roteren. Het laatste is een SPEC-aanvulling (§5.5).
- Regressietest: een vol bestand met één regel nieuwer dan `sessie.json` geeft `teller_fouten` (of `fouten_vol`).

**[P2-3] T-32 toetst marker en `run_in_background` niet: `test_limiet_poort.py:501-508`**
- Probleem: het eerste geval maakt een levende vrijgestelde reservering (`toolu_1`). Daardoor worden de gevallen "zonder marker" en "met `run_in_background: true`" al geweigerd door "er is al een levend vrijgesteld item", niet door de voorwaarde die ze moeten toetsen.
- Bewijs (geverifieerd): mutatie M35 (`"[devloop:schrijver]" in desc` weg) en M24 (`run_in_background`-toets weg) blijven groen.
- Impact: AGT-32 is de enige uitzondering op hard. Een regressie in die twee voorwaarden laat elke backlog-manager, of een backlog-manager op de achtergrond, door bij hard. De code is nu juist (`:662-663`); alleen de test beschermt niet.
- Aanbeveling: wis `toolu_1.json` vóór de gevallen 2 en 3, of gebruik een verse opstelling per geval.

**[P3-1] Overige testgaten: 10 van 40 mutaties blijven groen, naast M24/M35**
Groen bleven: M05 (onzeker merkteken telt niet als bouw, Neo-keuze 6); M08 (toets "waarneemtijd > nu + 60" weg, keuze 5); M10 (`stop.tijd > laatste_activiteit` weg uit de dood-regel; een oude `stop.json` maakt dan een stille agent dood); M14 (corrupte reservering niet levend, keuze 6); M15 (`tool_use_id` in het bestand ≠ bestandsnaam); M27 (`teller_fouten` zonder tijdseis); M28 (verlopen reservering toch kandidaat voor de claim); M29 (`hook` vergelijkt alleen `pid`, niet `pid_start`, K-10); M30 (stdin > 4 MB niet geweigerd; gemaskeerd doordat afgekapte JSON ongeldig is); M39 (een merkteken telt als agent voor "één tegelijk", in strijd met §4.6). Per groene mutatie één test. Rood en dus gedekt: de andere 28, waaronder de drempels, marge, `vensters_hard`, planningsgrenzen, sessielock, wachten, wissen van verlopen reserveringen, claim/PostToolUse/SubagentStop, symlinks en `O_NOFOLLOW`.

**[P3-2] Corrupte reservering blokkeert de hele sessie: `limiet-poort.py:518-522` (Neo-keuze 6)**
Geverifieerd: een `reserveringen/kapot.json` telt na een uur nog steeds (`LIMIET-ZACHT lopend=1`), en `sessie` in dezelfde sessie geeft `al_genomen` en laat het bestand staan. Dat volgt de SPEC (§2: telt als lopend). Maar `stand` toont het item zonder bestandsnaam (`agent_id` en `key` zijn `null`), zodat Carlo niet ziet welk bestand hij moet wissen. Advies: voeg `bestand` toe aan het item in `lopend` als `onzeker: true` is.

**[P3-3] `stop` zonder sessielocktoets: Stop van een andere sessie maakt agents dood: `limiet-poort.py:825-834` (Neo-keuze 7)**
Geverifieerd: in zacht een agentbestand dat 2 uur stil is, zonder transcript. Een Stop met `background_tasks: []` uit een proces zonder `CLAUDE_PID` schrijft `stop.json`, daarna staat `hook` een tweede agent toe. Dat vraagt een tweede loop-sessie in hetzelfde project (wat de sessielock juist afvangt bij `hook`) en een agent zonder activiteit > `grens_agent_s`. Klein. Advies: in `stop` (Stop-event) alleen schrijven als de sessielock van het eigen claude-proces is. SubagentStart/Stop mogen open blijven.

**[P3-4] `.devloop` als symlink geeft in `hook` "interne fout" in plaats van `SESSIELOCK`: `limiet-poort.py:559`**
Geverifieerd: `limiet-poort: interne fout Projectfout`. SPEC §2 noemt voor "geen project" `SESSIELOCK` (melden en stoppen). Nu volgt AGT-08 de route "één nieuwe poging, dan stilstand". Beide zijn dicht; alleen de route verschilt. Advies: `Projectfout` in `sessielock_reden` omzetten naar `reden=geen_project`.

**[P3-5] `log_fout` opent zonder `O_NONBLOCK`: `limiet-poort.py:695`**
Is `fouten.jsonl` een FIFO, dan blijft `open(O_WRONLY)` hangen tot de hook-time-out, bij elke `start`/`stop`-fout. Het valt onder e2 (lokale schrijfrechten in `.devloop/limiet-poort/`). De oplossing is één vlag: `O_NONBLOCK`.

**[P3-6] Venster `null` of `{}` bevriest `limiet.json`: `limiet-poort.py:852-859` (Neo-keuze 4, specvraag S1)**
Geverifieerd: `{"five_hour": null, "seven_day": {...}}` en `{"five_hour": {}}` geven `limiet: ongeldige gegevens` en schrijven niets. `{}` geeft `normaal`. Volgens FEITEN valt een venster "weg" na `resets_at`. Stuurt Claude Code dan `null` in plaats van de sleutel weg te laten (BP-1), dan schrijft de statusline niets meer en zit de loop na 10 min in zacht. Dat is veilig, maar hij blijft zacht staan. `null` als ontbrekend (0%) behandelen is even veilig als het ontbreken van de sleutel. Beslissing via S1; de proef (BP-1) laat zien welke vorm het wordt.

### Beoordeling van Neo's keuzes
| # | Keuze | Oordeel |
|---|---|---|
| 1 | `hook`: SessionStart → exit 0; ander event → weigering zonder code | Aanvaardbaar. SPEC §5.2 stap 1 en T-58 spreken elkaar tegen; Neo volgt T-58. Alleen bereikbaar bij een verkeerde hookconfiguratie. |
| 2 | `project_ongeldig` / `register_onleesbaar` | Aanvaardbaar: FOUT, exit 2, de README noemt ze. AGT-08 moet FOUT algemeen behandelen. Zie P3-4 voor `hook`. |
| 3 | soort uit de typetabel; een SendMessage-claim geeft `tester` | Beter dan de letter van §5.3 ("neem soort over" gaf `overig`), en de soort stuurt geen beslissing. Wel een afwijking: O2 (SPEC aanpassen, advies). |
| 4 | venster `null`/`{}` ongeldig; verlopen venster wordt opgeslagen en telt als 0 | Verlopen: conform §6.1. `null`/`{}`: veilig, maar de loop blijft zacht staan (P3-6, S1). |
| 5 | waarneemtijd > 60 s in de toekomst = onleesbaar → zacht, zonder wachten | Conservatief en juist (anders blijven gegevens eeuwig vers). Niet getest (M08). |
| 6 | corrupte reservering blijft levend; corrupt merkteken telt als `bouw_of_test` | Conform §2 (conservatief). Niet getest (M05, M14); de bruikbaarheid van `stand` is P3-2. |
| 7 | `start`/`stop` toetsen de sessielock niet | Niet vereist door de SPEC; aanvaardbaar voor SubagentStart/Stop. Het Stop-event: P3-3. |
| - | veldnamen BP-3 (`BERICHT_VELDEN`) en BP-11 (`AGENT_ID_VELDEN`) als constanten | Conform de regel uit SPEC §0. Is de gok fout, dan is het veilig: `key: null`, geen koppeling, ACT-25.9 wist niets. |

### Ontwerpvragen
- **O1** (P2-1): de claimregel van §5.3. Opties: (a) `onzeker` als een typegelijke Agent-reservering en een SendMessage-reservering tegelijk openstaan (advies); (b) het SendMessage-doel bewaren en daarop claimen (wacht op BP-3); (c) het restrisico accepteren (Carlo).
- **O2**: de soort komt uit de typetabel, niet uit de reservering. Opties: SPEC §5.3 aanpassen aan de code (advies), of de code terugzetten.
- **O3** (open vraag): gebruikt de loop-sessie andere manieren om subagents te starten dan de matcher `Agent|SendMessage|Workflow` (bijvoorbeeld een skill die in een fork draait)? SubagentStart telt ze dan wel mee, maar de poort weigert ze nooit. Niet onderzocht; vraag voor Atlas.

### Specvragen
- **S1**: zie de kop en P3-6.

### Verificatie
- `python3 -I test_limiet_poort.py`: geslaagd, 65 tests OK in 10,4 s (Python 3.14.4).
- Mutaties: 40 op een kopie, 28 rood, 12 groen (P2-3, P3-1).
- Experimenten (geverifieerd met CLI-uitvoer): verwisselde claim (P2-1); `fouten.jsonl` vol (P2-2); Stop van een ander proces (P3-3); `.devloop` als symlink (P3-4); corrupte reservering (P3-2); `null`/`{}`-vensters (P3-6); waarneemtijd +61 s = zacht/onleesbaar, +59 s = normaal/vers; zelfde pid met een andere `pid_start` geeft `SESSIELOCK reden=andere_sessie`.
- Rekentijd: register op de grens (200 agenten, 200 reserveringen en 200 merktekens van ~60 KB elk): `hook` en `stand` elk 0,06 s. Wachten is begrensd: gegevens ≤ 3 s, lock 2 s/5 s; het lezen van stdin eindigt op EOF.
- Geen `subprocess`, `os.system`, `exec` of netwerk in de bron; imports alleen uit de standaardbibliotheek.
- Secrets: gitleaks (`--no-git`, map, ~207 KB) vond niets; de patroonzoektocht ook niet.

### Beperkingen
Geen echte Claude Code-sessie: de BP-velden, de volgorde van SubagentStart/PostToolUse, `onFailure`/`|| exit 2` en parallelle hooks zijn alleen in code en tests beoordeeld. ACT-25.9 alleen in CHG-215 gelezen (impact van P2-1). O3 is niet onderzocht.

## Herreview (ronde 2)

### Besluit
**GOEDGEKEURD** voor `limiet-poort.py` `65a29d66a9a1b1c5e6bb28cbb58c477ffefbedb2360953f6c9b3f2d91253305d`, `test_limiet_poort.py` `888b5efdec6bf08649af4bd2b1bbf4df40b632c8d2b69db05e19c16ea839f54b` en `README.md` `626fe6474a2c90ec6463e9ea24b91ae650ee1d067c21f81c3d3c4e6a5bb464de`, getoetst tegen SPEC.md `33726e55…d222`. Alle bevindingen van ronde 1 zijn opgelost. Er is geen nieuwe P0, P1 of P2; drie kleine P3's staan open (R2-1..R2-3). De goedkeuring geldt alleen voor deze sha256's.

Voorwaarde buiten de code: de SPEC is na ronde 1 gewijzigd door Atlas (historieregel "Na Sentinel-review ronde 1"). De status in de SPEC zegt nog "Goedgekeurd 2026-12-17", en een akkoord van Carlo op deze wijziging staat er niet in. Dat geldt vooral voor O1 (optie a), O2 (SPEC aangepast) en S1 ("niets schrijven" en de loop blijft zacht). Ik kan dat akkoord niet vaststellen. Ontbreekt het, dan moet het er eerst komen, vóór de installatie.

### Bereik en methode
Untracked bestanden op HEAD `a21bb8417cd29859c7b31a8aecfe59d1847e66a3`. Diff tegen ronde 1: `limiet-poort.py` 9 hunks (claim, PostToolUse-soort, `log_fout`, `teller_fouten`, Stop-locktoets, `sessielock_reden`, `pad`/`bestand` in `stand`), tests T-32 herschreven plus 20 nieuwe tests. Gedaan:
- SPEC-diff gelezen;
- de bewijsgevallen van ronde 1 opnieuw gedraaid;
- 25 mutaties, op de 12 groene mutaties van ronde 1 en op de gewijzigde delen;
- gitleaks;
- grep op proces- en netwerkaanroepen.

### Bevindingen van ronde 1
| # | Status | Bewijs (ronde 2) |
|---|---|---|
| P2-1 / O1 | opgelost | Kandidaten zijn nu alle open reserveringen behalve Agent van een ander type (`:773-775`). Het scenario gaf in beide volgordes `key: null`, `onzeker: true` voor beide agents; niets geclaimd. T-66, T-67; mutaties N02 en N03 rood. |
| O2 | opgelost (SPEC aangepast) | De soort komt altijd uit de typetabel, ook na PostToolUse (`:804`). N04 rood (T-54). |
| P2-2 | opgelost | Rotatie naar `fouten.jsonl.1` vóór de grens (`:703-706`); `teller_fouten` leest beide bestanden met grens 128 KB. Gecontroleerd: na rotatie 213 B + 65.533 B, de melding staat er, en een latere `start`-fout wordt gelogd. 8 parallelle loggers op een vol bestand: alle oude en alle nieuwe regels bewaard. N05, N06, N07 en N13 rood. |
| P2-3 | opgelost | T-32 maakt per geval de toestand schoon. M24 en M35 nu rood. |
| P3-1 | opgelost | Alle 12 groene mutaties (M05, M08, M10, M14, M15, M24, M27, M28, M29, M30, M35, M39) zijn nu rood. |
| P3-2 | opgelost | `bestand` bij onzekere agents, reserveringen en merktekens (T-71; N12 rood). |
| P3-3 | opgelost | Stop schrijft alleen voor de houder van de sessielock (`:846-848`). Gecontroleerd: Stop zonder claude-proces geeft geen `stop.json`, de volgende Agent krijgt `LIMIET-ZACHT`; Stop uit de eigen sessie schrijft wel. N09 rood. |
| P3-4 | opgelost | `.devloop` als symlink of ontbrekend geeft `SESSIELOCK reden=geen_project` (T-70; N11 rood). `stand` geeft dan `project_ongeldig` (FOUT), zoals bedoeld. |
| P3-5 | opgelost | `O_NONBLOCK`: een FIFO als `fouten.jsonl` geeft exit 0 in 0,02 s (N08 rood). |
| P3-6 / S1 | beslist in de SPEC | `null`/`{}` schrijft niets en is een bekend gevolg (§2). T-72. |

### Nieuwe restpunten (P3, niet blokkerend)
- **[R2-1] Testgat: Agent-reservering van een ander type als enige kandidaat.** Mutatie N01 (alle Agent-reserveringen worden kandidaat) blijft groen. Dan claimt een neo de enige open trace-reservering en krijgt hij de verkeerde key: het P2-1-risico in een andere vorm. De code is juist (gecontroleerd: `key: null`, `onzeker: false`, niets geclaimd). Eén test: open Agent `trace:trace` `AB-13`, SubagentStart `neo:neo` → `key: null`, reservering niet geclaimd.
- **[R2-2] Testgat: Stop vergelijkt pid én `pid_start`.** Mutatie N10 (alleen `pid`) blijft groen. Het risico is klein (hergebruik van een pid). Eén test zoals M29, maar dan voor Stop.
- **[R2-3] Kleinigheden.**
  - `verwerk_stop` toetst `background_tasks` vóór de sessielock (`:838-840`). Een Stop uit een andere sessie met een ongeldige lijst schrijft dus een regel in `fouten.jsonl` en zet `teller_fouten` bij de houder. Er is geen effect op de telling; SPEC §5.4 zet de locktoets eerst.
  - README regel 3 zegt nog "nog niet gereviewd". Regel 32 noemt `fouten.jsonl.1` niet.

### Mutaties (ronde 2)
25 gedraaid: 23 rood, 2 groen (N01, N10; zie R2-1, R2-2).

### Verificatie (ronde 2)
- `python3 -I test_limiet_poort.py`: geslaagd, 85 tests OK in 10,7 s.
- sha256's vóór en na de review gelijk.
- gitleaks (map): niets gevonden. Geen `subprocess`, `os.system`, `exec` of netwerk in de bron.

### Beperkingen (ronde 2)
De parallelle rotatie is één keer gedraaid (8 processen). Dat bewijst niet dat er geen race is; in het slechtste geval gaan oude logregels verloren, niet de nieuwe. Er is geen echte Claude Code-sessie gebruikt; de BP's blijven voor de proef.
