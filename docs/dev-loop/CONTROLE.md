# Controle van pakket 1 (zelfcontrole vóór Checkpoint 2)

**Doel:** laten zien dat pakket 1 de eisen dekt en dat de scenario's geen dode eindjes hebben.
**Open punten:** onderaan. **Onafhankelijke review:** [REVIEW-PROCES.md](REVIEW-PROCES.md) (agent met schone context); 4 blockers en 14 majors zijn grotendeels verwerkt, de rest staat als bewuste afwijking.

## 1. Traceability R1 t/m R26

| R | Waar gedekt | Opmerking |
|---|---|---|
| R1 | m01, m02, m03; G-01 t/m G-12 | Loop 1 alleen het trigger-mechanisme (loop1-wijzigingsvoorstel) |
| R2 | Roster in 00-samenvatting; matrices | Aanvullende rollen: `simplicity-guard`, `pr-manager`, `status-reporter`, `task-planner`; hulprollen vooral als script |
| R3 | ADR-002, m05 | Aantal volgt uit geheugen, begin 1 tot 2 |
| R4 | m02, m04; G-06, G-07 | Carry-over en laatste-taak-regel in 04 §1 |
| R5 | m03, m01; G-11, G-12 | Notificatie ADR-004 |
| R6 | MATRICES.md ("nooit rechtstreeks"), RACI | Niemand beoordeelt eigen werk; Atlas in G-08 |
| R7 | 01-bronanalyse | Kopiëren zelf in pakket 2 |
| R8 | 06 §6; m07, m06 | Ontdekt werk wordt voorstel (`backlog/proposals/`); formeel in pakket 2 |
| R9 | **Bewust nog niet**: modelkeuzes zijn pakket 2 | Zonder goedkeuring niets vastgelegd |
| R10 | 04 §4 (STATUS, Decision Inbox, Feature Brief) | |
| R11 | 04 §5, m09 | |
| R12 | **Pakket 2** (agentbestanden) | In pakket 1 alleen naam, rol, in- en uitvoer, partners |
| R13 | m08, 01 §4 | Impeccable na review; design system van Carlo |
| R14 | 01 §6, ADR-006 | Graphify is op jouw verzoek geen onderdeel meer; scan nieuwe categorieën niet gedaan |
| R15 | 04 §4 testplan, G-04, m02 | |
| R16 | 06 §7 | Resultaat op dit ontwerp in §3 hieronder |
| R17 | m06, m07, 06, loop1-wijzigingsvoorstel | |
| R18 | 01 §3, m07 | Skills kopiëren in pakket 2 |
| R19 | **Pakket 2** (`08-bestaande-agents.md`); mapping in 00-samenvatting | Cloudpoort vervallen (ADR-005) |
| R20 | 01 §5; m02 gebruikt `stack` | Cross-stack flow in pakket 2 (`07`) |
| R21 | **Pakket 2** (`05-skills.md`) | Feiten over laden zijn vastgesteld (ADR-001) |
| R22 | m05, 04 §1 | Modi in pakket 2 (`09`) |
| R23 | **Pakket 2** (`09`) | Pilot-uitkomsten staan als meetpunten in ADR-001 en 06 |
| R24 | §3 hieronder | |
| R25 | m01 (startpoort), m05, G-02 | |
| R26 | Dit pakket, `GOEDKEURING-PROCES.md` | Pakket 2 niet gemaakt |

## 2. Scenario's (droog doorlopen)

| | Scenario | Pad | Dode eindjes? |
|---|---|---|---|
| a | Happy path 3 taken | m01: slices → G-01 → G-02 go → L1 (m03) → per taak m02 → Atlas → G-11 → G-12 merge → m09. **Geen reactie:** X_go "nee" (of geen antwoord) = alles blijft Ready (end). **Zelf starten:** start-event "Carlo start zelf" gaat naar dezelfde poort | Nee |
| b | Tester faalt | m02: X_ver → m04 (ronde 1) → T_dev → gates → toetsers; bij 3 mislukte rondes naar Carlo | Nee |
| c | REQUEST_CHANGES in laatste taak | Laatste-taak-regel: ook MINOR en NIT oplossen en herreviewen; G-10 reviewt de hele feature opnieuw incrementeel | Nee |
| d | Atlas `DEVIATION_MAJOR` | m03 X_atl → endEsc → inbox; taak stopt; planwijziging is van Carlo (m04 "plan wijzigen" → Loop 1) | Nee |
| e | Twee features raken hetzelfde bestand | m05 X_ov "ja": wachtrij, daarna opnieuw kiezen; serialiseren | Nee |
| f | Derde herstelronde mislukt | m04 X_max "nee" → samenvatting → Carlo: extra ronde, planwijziging, stoppen | Nee |
| g | Carlo vraagt wijzigingen na PR-review | m03 Carlo "nee" → wijzigingsverzoek → T_rw → gelabelde rework-taak → L2 | Nee; **bewuste lacune**: terugkeer van de PR naar draft staat niet getekend (documentatie in ADR-003) |
| h | `major` UI: ontwerp afgekeurd; a11y-blocker | m08 X_ok "nee" → T_ont (max 3 rondes); X_dr REQUEST_CHANGES → T_bouw | Nee |
| i | Testplan met geheel nieuwe test waar één case volstaat | m02 T_ts (simplicity-guard) wijst af; testplan terug naar `test-engineer`, 2 rondes, dan orchestratie | Nee |
| j | Sessie afgebroken midden in taak | m05 start-event "Loop hervat": `state.json`, laatste voltooide stap, geen dubbele commits of PR's, lage parallelliteit | Nee |
| k | Runway zakt, drie features bouwen, 2 dagen geen reactie | m06: 🟡 → 🔴 (urgentie loopt op); bouwen gaat door; **backlog leeg**: trigger "backlog leeg" 🔴 en de orchestratie pakt geen nieuwe features; lopende taken lopen af | Nee |
| l | Vragenpakket deels onbeantwoord | m07: aanname op standaardantwoord, behalve risicovol of onomkeerbaar (blijft blokkeren, rood) | Nee |
| m | Plan met queue-dienst en abstractielaag voor een paar events per dag; check wil rollback-item schrappen | `simplicity-guard` meldt SCHRAPPEN voor queue en laag; het rollback-item staat op de onaantastbare lijst (06 §7) en wordt niet geschrapt; onenigheid gaat naar Carlo | Nee |
| n | Sentinel-cloudreview in de laatste taak | **Vervallen** (ADR-005). Lokaal: G-10 incrementeel vanaf de laatst goedgekeurde commit; tokenlimiet = infrastructuurfout met terugval op ander model (te toetsen) | Nee, wegens besluit |
| o | Feature met .NET-API en Next.js-frontend | Contract eerst als planwijziging; twee instanties van dezelfde rol met elk `stack`; integratiecontrole in G-10; één of twee PR's (voorstel aan Carlo). **Het uitgewerkte model staat in pakket 2** (`07`) | **Gedeeltelijk**: nu alleen beschreven, niet getekend |
| p | Next.js-taak laadt geen .NET-skills | `skills_required` in de taakbrief (task-planner); `skills:`-lijst in een subagent laadt volledig vooraf (geverifieerd), dus alleen laag 0 en 1 statisch; stack en taak via Skill-tool. **Meting in pakket 2** (`05`) | **Gedeeltelijk** |

## 3. Plan-eenvoudscheck op dit ontwerp (§8)

| Onderdeel | Oordeel | Reden |
|---|---|---|
| Orchestratie als hoofdsessie plus script (geen LLM-orchestrator) | OK | Eenvoudigste dat werkt; tmux pas bij meetpunt |
| `backlog-curator`, `build-fixer`, `loop-retro`, `release-manager`, `ui-designer`, `design-reviewer` | **Later** (niet in de pilot) | Geen eis of risico dat nu een eigen agent rechtvaardigt; `build-fixer` valt onder `developer` |
| `status-reporter` als aparte agent | **RECHTVAARDIGEN** | Mogelijk volstaat een script plus één Haiku-aanroep voor de Feature Brief; te beslissen in pakket 2 |
| `pr-manager` | RECHTVAARDIGEN | Bijna alles script; de agent schrijft alleen PR-tekst en Feature Brief |
| `simplicity-guard` toetst plan, testplan én code | VEREENVOUDIGEN? | Eén agent met drie stands; alternatief: de reviewer krijgt de eenheidsassen. Behouden omdat onafhankelijkheid van de bouwer telt |
| Negen modellen | VEREENVOUDIGEN? | m05 en m07 kunnen later samengevoegd worden met m06 als ze weinig toevoegen; behouden omdat elk een eis dekt (R17, R22, R25) |
| Lijst met 15 gates | RECHTVAARDIGEN | Elke gate heeft een eis of risico; G-14 en G-15 zijn bewaking, geen bouwgate |
| Onaantastbare eisen | OK | Beveiliging, toegankelijkheid, rollback, observability, DoD, tests voor criteria blijven |

Onderengineering: **let op** `loop-retro` en `release-manager` ontbreken in de pilot. Dat is een bewuste keuze, geen vergeten onderdeel; zonder `loop-retro` is er geen systematisch leren (alleen handmatig).

## 4. Onafhankelijke review (schone context)
Zie [REVIEW-PROCES.md](REVIEW-PROCES.md). Mijn eerste versie van de scenario's claimde dekking die er niet was (onder meer c, i, k); na de review zijn de uitgangen in de modellen toegevoegd.

## 5. Niet gevalideerd of niet geverifieerd
- BPMN: elk bestand laadt zonder fouten in `bpmn-moddle` (BPMN 2.0 en BPMNDI). `bpmnlint` (aanbevolen regels) meldt nog: impliciete samenvoegingen en enkele impliciete splitsingen (m01 T_slices en T_besluit, m02 boundary; geldig BPMN maar niet de strengste stijl), labels op niet-gateway-pijlen (bewust: bestandsnamen), een inclusieve gateway (bewust), en 9 "dubbele flows" die ik niet kon herleiden tot een echte dubbele pijl (waarschijnlijk vals alarm; niet onderzocht). Het model is **niet geopend in bpmn.io of Camunda Modeler** door een mens; de lay-out is handmatig en kan kruisende lijnen hebben.
- Alles over de externe repo's: zie 01 per bron.
