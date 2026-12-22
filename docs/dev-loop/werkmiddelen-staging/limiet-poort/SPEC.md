# limiet-poort – bouwspecificatie

**Status:** Goedgekeurd (2026-12-17, Carlo; alle vragen onderaan §13 met ja; wijzigingen na Sentinel-review ronde 1 (O1, O2, S1) goedgekeurd 2026-12-18, Carlo), voor de bouw door Neo, test-first. Rust op CHG-214 v0.11 (§2a punt 2 en 4, §3 "Limiet", §4.1 werkmiddel `limiet-poort`, ASM-250..253, OPEN-234, §6 punt 4 en 5), CHG-215 v0.9 (§7.2, §9.0, §9.6, §13 punt 4, ASM-265..267), PRC-37 werkregels 8, 11, 12 en "Onderbreking en dataverlies", en [FEITEN-CLAUDE-CODE.md](FEITEN-CLAUDE-CODE.md). ID's na CHG-215: ACT-37.14 heet ACT-25.10, ACT-37.16 heet ACT-25.9, XP21 heet PRC-25 XH1; XP20 en XP6 blijven in PRC-37.

Bouw alleen wat hier staat; §11 noemt wat buiten de scope valt.

**Labels voor invoer van Claude Code:** **doc** = gedocumenteerd (FEITEN-CLAUDE-CODE.md); **b1** = waargenomen in de hookproef ([B1-UITKOMST.md](../../B1-UITKOMST.md), `b1-hook-proef/`); **BP-n** = bewijspunt, niet aangetoond (§10.2). Code die op een BP-veld steunt, leest het veld via één constante, zodat de proef het alleen daar hoeft aan te passen.

## 1. Doel
Eén werkmiddel `limiet-poort.py` dat de start van agents beperkt bij de tokenlimiet en bij een tweede loop-sessie. Geen agent, geen tokens. Eigenaar ROL-02; uitzetten alleen door Carlo.

| Opdracht | Aangeroepen door | Doel |
|---|---|---|
| `statusline` | statusLine van de loop-sessie (`refreshInterval: 60`) | `rate_limits` met waarneemtijd atomair naar `limiet.json`; één regel statustekst |
| `hook` | PreToolUse op `Agent\|SendMessage\|Workflow` | per aanroep toestaan of weigeren (§6); bij toestaan een reservering |
| `start` | SubagentStart; PostToolUse op `Agent` | agentbestand maken of bijwerken; reservering koppelen aan `agent_id` |
| `stop` | SubagentStop; Stop | agentbestand wissen; `background_tasks` vastleggen |
| `sessie` | AGT-08 in ACT-25.1 (Bash) | sessielock nemen; teller van agents op nul |
| `stand` | AGT-08 (Bash), ACT-37.3, ACT-37.13, ACT-25.9, ACT-25.10 | alleen lezen: stand, reden, `resets_at`, sessielock, lopende items |

Het werkmiddel:
- schrijft nooit in Jira of git, plant niets (CronCreate doet AGT-08) en zet geen labels;
- start geen proces (geen `subprocess`, `os.system`, shell of `exec`);
- gebruikt geen netwerk;
- leest `/proc` (alleen Linux).

## 2. Conventies
### Aanroep en tests
- Eén bestand `limiet-poort.py`, alleen de standaardbibliotheek. Aanroep: `python3 -I limiet-poort.py <opdracht>`. Geen andere argumenten; elke extra optie is een invoerfout.
- Tests in `test_limiet_poort.py` (unittest), `python3 -I test_limiet_poort.py`. Ze werken in `tempfile.mkdtemp()`, draaien het script als proces (de tests mogen `subprocess` gebruiken, het werkmiddel niet) en patchen `devloop_map()` via een wrapper (`python3 -I -c`), zoals bij de gate-runner. Ze schrijven nooit in de echte `~/.config` of `/proc`.

### Drie soorten uitvoer
1. **Hookopdrachten** (`hook`, `start`, `stop`) volgen het hookprotocol van Claude Code (doc, b1): stdout blijft **leeg** (Claude Code leest stdout bij exit 0 als hook-JSON); een weigering gaat via exit 2 met één regel reden op stderr.
2. **`statusline`**: stdout is precies één regel statustekst (§5.1), exit altijd 0.
3. **`sessie` en `stand`**: JSON op stdout (`ensure_ascii=False, indent=2`) met altijd `opdracht`, `uitkomst` (kleine letters) en `uitslag` (`GROEN` exit 0, `ROOD` exit 1, `FOUT` exit 2). Ook bij `-h`, `--help`, een onbekende optie of een onverwachte fout: `{"opdracht": ..., "uitkomst": "invoerfout"|"interne_fout", "uitslag": "FOUT", "reden": "..."}`, exit 2; bij een onverwachte fout is `reden` alleen het type van de fout, zonder traceback. Geen helptekst.

Ontbreekt de opdracht of is hij onbekend: JSON met `invoerfout`, exit 2.

### Exitcodes
| Opdracht | 0 | 1 | 2 |
|---|---|---|---|
| `hook` | toestaan | nooit | weigeren (met of zonder code, §6.4) |
| `start`, `stop` | altijd, ook bij een fout | nooit | **nooit** (exit 2 op SubagentStop houdt de agent tegen, doc) |
| `statusline` | altijd | nooit | nooit |
| `sessie` | `genomen`, `al_genomen` | `bezet` | FOUT |
| `stand` | gelezen (`uitkomst` = de stand) | nooit | FOUT |

### Fail-closed of fail-open (expliciet)
| Geval | Keuze | Gevolg |
|---|---|---|
| `hook`: eigen afgevangen fout (stdin, lock, register, onverwachte uitzondering) | **dicht**: exit 2 zonder code (K-8). **Afwijking van CHG-214 §4.1** ("eigen fouten → stand zacht"), besloten door Carlo (vraag (a), ja, 2026-12-17) | AGT-08: als zacht, één nieuwe poging na een minuut, de tweede keer melden en stilstand (CHG-214 §2a punt 4). Bij nee op vraag (a): §6.5 |
| `hook`: limietgegevens ontbreken, verouderd of onleesbaar | stand **zacht** + melding in `stand` (ASM-252) | één agent tegelijk |
| `hook`: instellingen ongeldig | standaardwaarden én minstens zacht + melding | nooit losser dan de standaard |
| `hook`: sessielock onleesbaar, geen project, geen claude-proces | **dicht**: `SESSIELOCK` | melden en stoppen (werkregel 11) |
| `hook`: crash vóór de eigen afvang (Python ontbreekt, syntaxfout) of time-out | dicht **alleen** als `onFailure: "block"` werkt, of de terugval `\|\| exit 2` in het hookcommando (§9) | BP-9: wat Claude Code zonder die optie doet, is niet aangetoond; de terugval dekt een crash, niet een time-out |
| `start`, `stop`: fout | **open**: exit 0, regel in `fouten.jsonl` | teller kan te laag zijn; `stand` toont de melding. Bewust: SubagentStart kan niet blokkeren en SubagentStop mag niet blokkeren |
| `statusline`: fout of ongeldige invoer | niets schrijven | gegevens verouderen; na 10 min zacht |
| corrupt agent- of reserveringsbestand | telt als lopend, `onzeker: true` | conservatief: telt mee in zacht; ACT-25.9 wist niets |

**Bekende gevolgen (geaccepteerd in het ontwerp):**
- Een agent die stopt zonder SubagentStop telt mee tot de dood-regel van §6.3 hem dood noemt (ASM-252).
- Een SendMessage-reservering zonder SubagentStart (de hervatting mislukt) telt `RESERVERING_S` (120 s) mee.
- Twee reserveringen van hetzelfde type die tegelijk starten, tellen tot de PostToolUse-koppeling of tot ze verlopen dubbel (§5.3): conservatief.
- Stuurt Claude Code na `resets_at` een venster als `null` of `{}` in plaats van de sleutel weg te laten, dan schrijft `statusline` niets meer, verouderen de gegevens en blijft de loop zacht tot er weer geldige gegevens komen (S1; de proef toont de vorm, BP-1).
- Bij parallelle voorgrondagents van hetzelfde type blijft de key `null` zolang de agent loopt (PostToolUse komt pas aan het eind); ACT-25.9 wist dan niets en meldt het.

### Lezen (onbetrouwbare invoer)
- Bestanden openen met `O_RDONLY|O_NONBLOCK|O_NOFOLLOW`, daarna `fstat`: alleen een gewoon bestand. Strikt UTF-8, JSON, top-level een object. Een `RecursionError` door diep geneste JSON is een gewone invoerfout.
- Grenzen: stdin hoogstens 4 MB (een Agent-prompt met taakbrief past ruim); `limiet.json`, `limiet-poort.json`, `sessie.json`, agent-, reserverings- en merktekenbestanden hoogstens 64 KB; `stop.json` hoogstens 256 KB; per map (`agents/`, `reserveringen/`, `lopend/`) hoogstens 200 bestanden. Meer is een eigen fout.
- In die mappen leest het werkmiddel alleen namen die passen op `^[A-Za-z0-9_-]{1,128}\.json$`; andere namen (ook `.tmp`-bestanden) negeert het en telt het niet.
- Een map die het werkmiddel beheert (`.devloop/limiet-poort/` en submappen, `.devloop/lopend/`) die een symlink is: eigen fout. `lstat` op elke beheerde map.
- Getallen: `int` of `float`, geen `bool`, eindig. Strings met een maximale lengte per veld (§4).
- `/proc/<pid>/stat`: de velden worden gelezen na de **laatste** `)` (de procesnaam kan spaties en haakjes bevatten).
- Rekentijd: alles lineair in het aantal bestanden; geen regex met geneste herhaling. De hook beslist binnen 6 s (3 s wachten op gegevens, 2 s op de lock, rest rekenen).

### Schrijven
- Alleen in `~/.config/devloop/limiet.json` (`statusline`) en onder `<project>/.devloop/limiet-poort/`.
- Atomair: tijdelijk bestand `.<naam>.<pid>.tmp` in dezelfde map met `O_CREAT|O_EXCL|O_NOFOLLOW`, modus 0600, `fsync`, daarna `os.replace`. Een doel dat een symlink is, wordt nooit gevolgd.
- Mappen maakt alleen `sessie` aan, met `os.mkdir` (0700): `limiet-poort/`, `agents/`, `reserveringen/`. `.devloop/` moet al bestaan als echte map.
- `fouten.jsonl`: toevoegen met `O_APPEND|O_NOFOLLOW|O_NONBLOCK`, één regel van hoogstens 1 KB. Wordt het bestand daarmee groter dan 64 KB, dan eerst roteren: `os.replace(fouten.jsonl, fouten.jsonl.1)` (een oude `.1` vervalt), daarna toevoegen aan een nieuw `fouten.jsonl`. De melding `teller_fouten` leest beide bestanden (elk hoogstens 65 KB) (P2-2).

### Namen in paden
- `agent_id`, `tool_use_id`: `^[A-Za-z0-9_-]{1,128}$`. Anders: eigen fout (hook) of genegeerd met regel in `fouten.jsonl` (start/stop).
- Jira-key: `^[A-Z][A-Z0-9]+-[0-9]+$`; plankey: `^PLAN-[A-Z0-9]{1,20}$`.

### Map van de instellingen
`devloop_map()` = `<pw_dir>/.config/devloop`, met `pw_dir` uit `pwd.getpwuid(os.getuid())`, niet uit `$HOME` (zoals de gate-runner). Geen optie of omgevingsvariabele verplaatst hem.

### Constanten
`VERSHEID_S = 600` (ASM-252), `WACHT_S = 3` (CHG-214 §4.1), `RESERVERING_S = 120` (ASM-252), `GRENS_PROCES_S = 2400` (ASM-252: > 1800 s), `PLAN_MAX_BOUW = 2` en `PLAN_MAX_STIL = 5` (CHG-215 §7.2). Wijzigen via een CHG.

## 3. Invoer van Claude Code
| Bron | Veld | Gebruik | Label |
|---|---|---|---|
| statusLine | `rate_limits.five_hour.used_percentage`, `.resets_at` (epoch s) | limietstand | doc |
| statusLine | `rate_limits.seven_day.used_percentage`, `.resets_at` | limietstand | doc |
| statusLine | `rate_limits` ontbreekt (geen Pro/Max, of vóór het eerste API-antwoord); een venster valt weg na `resets_at` | §5.1 | doc; gedrag in een echte loop-sessie: BP-1 |
| statusLine | draait elke 60 s, ook als de hoofdsessie op agents wacht | versheid | doc (`refreshInterval`); in de praktijk: BP-2 |
| PreToolUse | `hook_event_name`, `session_id`, `tool_name`, `tool_input`, `tool_use_id` | §6 | doc + b1 |
| PreToolUse | `tool_name: "Agent"` met `tool_input.description`, `prompt`, `subagent_type`, `run_in_background` | §6 | doc + b1 (`run_in_background: false` gezien; `true` niet) |
| PreToolUse | `subagent_type` van een plugin-agent als `<plugin>:<agent>` | herkenning AGT-32, soort | b1 (`sentinel:sentinel`) |
| PreToolUse | `tool_name` `SendMessage` en `Workflow` en hun `tool_input` (veld met de berichttekst, doelagent) | §6 | BP-3 |
| PreToolUse | `agent_id`, `agent_type` alleen binnen een subagent | niet nodig voor de beslissing | doc + b1 |
| PreToolUse | weigeren met exit 2 en reden op stderr, zonder toestemmingsvraag | §6.4 | doc + b1 (hoofdsessie, Write en Agent); voor SendMessage en Workflow: BP-3 |
| hookomgeving | `CLAUDE_PROJECT_DIR` = projectwortel, ook voor agents in een worktree | projectmap | b1 |
| hookomgeving | `CLAUDE_PID` = pid van het claude-proces; hookproces is een afstammeling van dat proces | sessielock | BP-4 |
| Bash-omgeving | `CLAUDE_PID` | `sessie` | gezien in een VS Code-sessie (2.1.348), niet in de CLI van de loop (2.1.345): BP-4 |
| PostToolUse | `tool_use_id`, `tool_response` met de `agent_id` van de gestarte agent (veldnaam onbekend) | koppeling | BP-11 |
| SubagentStart | `agent_id`, `agent_type` | agentbestand | doc |
| SubagentStart | `agent_type` gelijk aan `tool_input.subagent_type` van de start | koppeling | BP-5 |
| SubagentStart | interne agents hebben een lege `agent_type` | niet tellen (ASM-252) | BP-12 |
| SubagentStart | vuurt ook bij hervatten (SendMessage) en voor achtergrondagents | teller | BP-4a (OPEN-234 punt 4) |
| SubagentStart | `agent_transcript_path` | laatste activiteit | BP-6 |
| SubagentStop | `agent_id` | wissen | doc; vuurt bij API-fout, TaskStop: OPEN-234 punt 4 |
| Stop | `background_tasks` (vorm van de ingangen) | dood-bepaling | BP-7 |
| hookconfig | `timeout` per hook (standaard 600 s gemeld, niet herbevestigd), `onFailure: "block"`, en wat Claude Code doet bij een andere exitcode dan 0 of 2 | §2, §9 | BP-9 |
| hookconfig | hooks van één event draaien parallel | lock | gemeld, niet herbevestigd: BP-8 (OPEN-234 punt 5) |
| instelling | `autoContinueAtUsageLimit` | niet gebruikt door dit werkmiddel | niet gedocumenteerd: OPEN-234 punt 8 |

## 4. Bestanden
### 4.1 Locaties
| Pad | Schrijver | Inhoud |
|---|---|---|
| `~/.config/devloop/bin/limiet-poort.py` | Carlo (installatie) | het werkmiddel |
| `~/.config/devloop/limiet.json` | `statusline` | limietgegevens, geldt voor het hele account |
| `~/.config/devloop/limiet-poort.json` | Carlo | drempels (optioneel; §4.3) |
| `<project>/.devloop/limiet-poort/lock` | alle schrijvende opdrachten | leeg bestand voor `fcntl.flock` |
| `<project>/.devloop/limiet-poort/sessie.json` | `sessie` | sessielock |
| `<project>/.devloop/limiet-poort/agents/<agent_id>.json` | `start`, `stop` | één bestand per lopende agent (ASM-252) |
| `<project>/.devloop/limiet-poort/reserveringen/<tool_use_id>.json` | `hook`, `start` | reservering per toegestane aanroep |
| `<project>/.devloop/limiet-poort/stop.json` | `stop` (Stop-event) | laatste `background_tasks` |
| `<project>/.devloop/limiet-poort/fouten.jsonl` en `fouten.jsonl.1` | `start`, `stop` | eigen fouten (fail-open); rotatie bij 64 KB (§2 Schrijven) |
| `<project>/.devloop/lopend/<KEY>-<soort>-<pid>.json` | gate-runner, `worktree-lifecycle installeer`, review-poll | lopend-merkteken (§4.6), altijd in `.devloop/lopend/` van de hoofdworktree; dit werkmiddel leest alleen |

`<project>`: bij `hook`, `start`, `stop` de echte map uit `CLAUDE_PROJECT_DIR` (absoluut, bestaand); bij `sessie` en `stand` de huidige map (AGT-08 doet geen `cd`, werkregel 5). In beide gevallen moet `<project>/.devloop` een echte map zijn. In `hook` geeft een ontbrekende of ongeldige projectmap, of een `.devloop` die ontbreekt of een symlink is, `SESSIELOCK reden=geen_project` (P3-4).

### 4.2 `limiet.json`
```json
{"versie": 1, "waarneemtijd": 1797480000.5,
 "five_hour": {"used_percentage": 42.0, "resets_at": 1797490000},
 "seven_day": null}
```
- `waarneemtijd`: `time.time()` bij het schrijven. Versheid geldt op dit veld, niet op de bestandstijd (ASM-252).
- Een venster is `null` als het in `rate_limits` ontbreekt.
- Geldig: `used_percentage` een eindig getal ≥ 0 (boven 100 wordt 100); `resets_at` een eindig getal.

### 4.3 `limiet-poort.json` (instellingen)
| Sleutel | Standaard | Bereik | Bron |
|---|---|---|---|
| `zacht_pct` | 80 | 1..100, ≤ `hard_pct` | ASM-250, vraag 44 |
| `hard_pct` | 92 | 1..100 | ASM-250 |
| `reset_marge_s` | 1800 | 0..86400 | ASM-250 (30 min) |
| `grens_agent_s` | 3600 | 600..86400 | ASM-252 ("instelbare grens"); waarde: K-7 |

Bestand ontbreekt: standaardwaarden, geen melding. Onleesbaar, onbekende sleutel of buiten bereik: het hele bestand telt niet; standaardwaarden, de stand is minstens zacht, melding `instellingen_ongeldig`. Testdrempels voor de proef (OPEN-234 punt 7) zet Carlo hier, bijvoorbeeld `{"zacht_pct": 1, "hard_pct": 2}`.

### 4.4 `sessie.json`
`{"versie": 1, "pid": 84406, "pid_start": 123456789, "genomen": 1797480000.1}`. `pid_start` = de starttijd uit `/proc/<pid>/stat` (veld 22, geteld na de laatste `)`), tegen hergebruik van een pid.

### 4.5 Agentbestand en reservering
Agent (`agents/<agent_id>.json`):
```json
{"versie": 1, "agent_id": "…", "agent_type": "neo:neo", "key": "AB-12",
 "soort": "bouwer", "vrijgesteld": false, "onzeker": false, "tool_use_id": "toolu_…",
 "start": 1797480000.0, "gezien": 1797480000.0, "transcript": "/home/…/x.jsonl"}
```
Reservering (`reserveringen/<tool_use_id>.json`):
```json
{"versie": 1, "tool_use_id": "toolu_…", "tool_name": "Agent", "subagent_type": "neo:neo",
 "key": "AB-12", "soort": "bouwer", "vrijgesteld": false, "tijd": 1797480000.0, "geclaimd_door": null}
```
Maximale lengtes: `agent_type`, `subagent_type` 128; `transcript` 4096; `key` 32.

**Soort** uit `subagent_type`/`agent_type` (vaste tabel in het script; wijzigen via een CHG):
| type | soort |
|---|---|
| `neo:neo`, `neo:neo-licht`, `neo:neo-diep` | `bouwer` |
| `trace:trace` | `tester` |
| `atlas:atlas`, `atlas:atlas-licht` | `atlas` |
| `socrates:socrates`, `socrates:socrates-licht` | `socrates` |
| `devloop:morpheus` | `morpheus` |
| `devloop:backlog-manager` | `schrijver` |
| elk ander type (ook het oude `devloop:task-planner`) | `overig` |

`overig` telt gewoon mee. De oude naam `task-planner` staat niet in de tabel (CHG-215 §13 punt 4).

### 4.6 Lopend-merkteken (contract voor gate-runner, `worktree-lifecycle installeer`, review-poll)
Contract voor de latere wijzigingen van deze drie werkmiddelen (CHG-214 §6 punt 4): het merkteken komt in `.devloop/lopend/` van de **hoofdworktree**, ook als het werkmiddel in een taak- of integratieworktree draait (werkregel 5).
`<hoofdworktree>/.devloop/lopend/<KEY>-<soort>-<pid>.json`, `soort` ∈ {`gates`, `installatie`, `review-poll`}:
`{"versie": 1, "key": "AB-12", "soort": "gates", "pid": 1234, "pid_start": 987, "start": …, "hartslag": …, "verzoek_id": null}`
- De schrijver maakt het atomair bij de start, ververst `hartslag` hoogstens elke 300 s en wist het aan het eind. `verzoek_id` (string ≤ 64) alleen bij review-poll.
- `stand` noemt een merkteken dood als `/proc/<pid>/stat` ontbreekt, `pid_start` verschilt, of `hartslag` ouder is dan `GRENS_PROCES_S` (ASM-252). Een ongeldig merkteken: lopend met `onzeker: true`.
- Merktekens tellen niet voor "één agent tegelijk" (het zijn geen agents); `gates` en `installatie` tellen wel als "er wordt gebouwd of getest" (§6.3). `sessie` wist ze niet (ASM-252).

## 5. Opdrachten
### 5.1 `statusline`
1. Lees stdin (≤ 4 MB) als JSON. Geen JSON: niets schrijven.
2. Ontbreekt `rate_limits` als sleutel: niets schrijven (de vorige waarneming blijft en veroudert). Is het een object: een venster waarvan de sleutel ontbreekt, is `null` in `limiet.json`; een venster dat aanwezig maar ongeldig is (§4.2), ook de waarde `null` of `{}`, betekent: niets schrijven (S1).
3. Schrijf `limiet.json` atomair.
4. stdout, één regel: `limiet: <stand> · 5u <p>% · week <p>%` (ontbrekend venster: `–`), of `limiet: geen gegevens` / `limiet: ongeldige gegevens` / `limiet: fout`. De stand komt uit §6.1 met de zojuist gelezen gegevens. Exit 0.

### 5.2 `hook` (PreToolUse)
1. Lees stdin (≤ 4 MB) als JSON-object. `hook_event_name` `SessionStart`: exit 0, niets doen. Elk ander event dan `PreToolUse`: eigen fout (weigering zonder code).
2. `tool_name` niet in {`Agent`, `SendMessage`, `Workflow`}: exit 0, niets schrijven.
3. `tool_use_id` geldig (§2); anders eigen fout.
4. **Sessielock** (§6.2). Niet van deze sessie: weigeren met `SESSIELOCK`.
5. **Limietgegevens**: lees `limiet.json`. Ontbreekt het of is `waarneemtijd` ouder dan `VERSHEID_S`: elke 0,5 s opnieuw lezen tot verse gegevens er zijn of `WACHT_S` voorbij is. Dit gebeurt vóór de lock.
6. Bepaal de stand (§6.1).
7. Neem de lock (§7). Lees het register; ruim verlopen reserveringen op (`tijd` + `RESERVERING_S` < nu en `geclaimd_door` is `null`).
8. Beslis (§6.3). Toestaan: schrijf de reservering, laat de lock los, exit 0, stdout leeg. Weigeren: laat de lock los, één regel op stderr (§6.4), exit 2.

**Key van de aanroep:** het eerste woord van `tool_input.description` (Agent, Workflow), of van de berichttekst (SendMessage; veldnaam: BP-3), als dat woord past op de Jira-key of plankey (§2). Anders `key: null`. Alleen het eerste woord, zodat een andere key verderop in de tekst nooit meetelt (K-4).

### 5.3 `start`
- **SubagentStart**, `agent_type` leeg of ontbrekend: niets doen (interne agent, ASM-252, BP-12).
- **SubagentStart**, agentbestand bestaat al (hervatten): `gezien` = nu; verder niets.
- **SubagentStart**, nieuw, onder de lock. **Kandidaten** zijn alle niet-geclaimde, niet-verlopen reserveringen, behalve Agent-reserveringen van een ander type: dus Agent-reserveringen met `subagent_type == agent_type`, plus alle `SendMessage`- en `Workflow`-reserveringen (O1):
  - **precies één kandidaat:** claim hem: neem `key`, `vrijgesteld` en `tool_use_id` over en zet `geclaimd_door` = `agent_id`;
  - **twee of meer:** niet gokken: `key: null`, `onzeker: true`, `vrijgesteld: false`; geen reservering geclaimd (ze tellen tot de koppeling of tot ze verlopen: conservatief);
  - **geen:** `key: null`, `onzeker: false`, `vrijgesteld: false`.
  - `soort` komt altijd uit de typetabel (§4.5) op `agent_type`, ook bij een claim van een SendMessage- of Workflow-reservering; nooit uit de reservering (O2).
  - `transcript` = `agent_transcript_path` als dat een gewoon bestand onder `<pw_dir>/.claude/` is (BP-6), anders `null`.
- **PostToolUse** op `Agent`: lees de `agent_id` uit `tool_response` (constante `AGENT_ID_VELDEN`, BP-11). Bestaan reservering `tool_use_id` en agentbestand: zet in het agentbestand `key`, `vrijgesteld` en `tool_use_id` van die reservering, `onzeker: false`, en wis de reservering (`soort` blijft uit de typetabel). Ontbreekt een van beide: niets doen.
- **Lukt de koppeling niet** (BP-11 werkt niet, of geen PostToolUse): het agentbestand houdt `key: null` en eventueel `onzeker: true`. `stand` toont het zo, en ACT-25.9 wist bij een onbekende key niets en meldt het (ACT-37.16 punt 3).
- Elk ander event (ook SessionStart, alle bronnen): niets doen, exit 0.

### 5.4 `stop`
- **SubagentStop**: wis `agents/<agent_id>.json` en een reservering met `geclaimd_door == agent_id`. SubagentStart en SubagentStop toetsen de sessielock niet.
- **Stop**: alleen als de sessielock van het eigen claude-proces is (§6.2); anders niets doen (P3-3). Dan: schrijf `stop.json` = `{"versie": 1, "tijd": nu, "ids": [...]}` met alle strings onder de sleutels `id`, `agent_id` en `task_id` van de ingangen van `background_tasks` (BP-7), hoogstens 500 ingangen; meer of geen lijst: niets schrijven, regel in `fouten.jsonl`.
- Elk ander event: niets doen. Altijd exit 0, stdout leeg.

### 5.5 `sessie`
1. Bepaal het claude-proces (§6.2). Lukt dat niet: FOUT `geen_claude_proces`, exit 2.
2. Maak zo nodig de mappen (§2 Schrijven); neem de lock.
3. Lees `sessie.json`:
   - ontbreekt, of de pid leeft niet (geen `/proc/<pid>/stat` of andere `pid_start`): schrijf de lock, wis alle bestanden in `agents/` en `reserveringen/` en `stop.json`. Uitkomst `genomen`, exit 0.
   - zelfde pid en `pid_start`: uitkomst `al_genomen`, exit 0, **teller blijft** (K-3).
   - andere levende pid: uitkomst `bezet`, exit 1, niets gewijzigd. Veld `pid` van de houder.
   - onleesbaar: FOUT `sessie_onleesbaar`, exit 2, niets gewijzigd.

### 5.6 `stand` (alleen lezen)
Schrijft niets, ook geen opruiming, en neemt geen lock (alle bestanden zijn atomair geschreven). Uitvoer:
```json
{"opdracht": "stand", "uitkomst": "zacht", "uitslag": "GROEN",
 "stand": "zacht", "reden": "five_hour 84%", "resets_at": 1797490000,
 "resets_at_lokaal": "2026-12-17T18:40:00+01:00", "vensters_hard": [],
 "gegevens": "vers", "waarneemtijd": 1797480000.5, "meldingen": [],
 "sessielock": {"status": "eigen", "pid": 84406},
 "tellers": {"agents": 1, "planning": 0, "reserveringen": 0},
 "lopend": [{"key": "AB-12", "soort": "bouwer", "agent_id": "…", "pid": null, "verzoek_id": null,
             "start": 1797480000.0, "laatste_activiteit": 1797480500.0, "vrijgesteld": false,
             "reservering": false, "dood": false, "onzeker": false}]}
```
- `gegevens` ∈ {`vers`, `verouderd`, `ontbreekt`, `onleesbaar`}; `meldingen` o.a. `gegevens_verouderd`, `gegevens_ontbreken`, `instellingen_ongeldig`, `teller_fouten` (als `fouten.jsonl` of `fouten.jsonl.1` regels heeft die nieuwer zijn dan `sessie.json`).
- `sessielock.status` ∈ {`eigen`, `ander`, `geen`, `dood`, `onleesbaar`}; `eigen` alleen als de pid gelijk is aan het claude-proces van de aanroeper.
- `lopend`: agentbestanden, niet-verlopen reserveringen (`reservering: true`, `agent_id: null`) en merktekens (`pid`, `laatste_activiteit` = `hartslag`). Een item met `onzeker: true` heeft ook `bestand`: het pad ten opzichte van `.devloop/` (bijv. `limiet-poort/reserveringen/kapot.json`), zodat Carlo weet wat hij moet wissen (P3-2). `laatste_activiteit` van een agent = max(`start`, `gezien`, mtime van `transcript`).
- `resets_at_lokaal`: ISO 8601 met de offset van de lokale tijdzone, voor de CronCreate van ACT-25.10 (lokale tijd).
- Register onleesbaar (map is symlink, meer dan 200 bestanden): FOUT `register_onleesbaar`, exit 2. ACT-25.9 wist dan niets en meldt (ASM-252).

## 6. Beslisregels
### 6.1 Stand
Per venster met gegevens, `p` = `used_percentage`, `r` = `resets_at`:
- `r` ≤ nu: `p` = 0 (ASM-250; een venster zonder gegevens telt ook als 0).
- **hard** als `p` ≥ `hard_pct`, of `p` ≥ `zacht_pct` en `r` − nu ≤ `reset_marge_s`;
- **zacht** als `p` ≥ `zacht_pct`;
- anders **normaal**.

Totaal: de strengste stand van de vensters. Bij hard: `resets_at` = de laatste `r` van de vensters die hard zijn, `vensters_hard` = die vensters (ASM-250). Bij zacht of normaal: `resets_at` = de vroegste `r` van een venster in die stand, of `null`.

Gegevens `verouderd`, `ontbreekt` of `onleesbaar`: stand **zacht**, `resets_at: null`, melding (ASM-252). Dat geldt ook als de laatste gegevens hard aangaven.

Instellingen ongeldig: stand = de strengste van zacht en de stand met standaardwaarden.

De weeklimiet met een reset na meer dan 24 uur (XH1) beslist AGT-08 met `resets_at` en `vensters_hard`; de poort maakt geen onderscheid.

### 6.2 Sessielock
**Claude-proces:** `CLAUDE_PID` uit de omgeving als dat een voorouder is van het eigen proces (keten via de ouder-pid uit `/proc/<pid>/stat`, na de laatste `)`, hoogstens 64 stappen); anders de dichtstbijzijnde voorouder met `/proc/<pid>/comm` = `claude`; anders geen (BP-4). Voor de pid ook `pid_start`.

`hook`: de lock is van deze sessie als `sessie.json` leesbaar is en `pid` en `pid_start` gelijk zijn aan het claude-proces. Anders `SESSIELOCK` met `reden` = `geen_lock`, `andere_sessie`, `onleesbaar`, `geen_project` of `geen_claude_proces`. Ook AGT-32 wordt dan geweigerd (werkregel 11).

### 6.3 Toestaan of weigeren (na de sessielock)
**Vrijgesteld (AGT-32):** `tool_name` `Agent`, `subagent_type == "devloop:backlog-manager"`, `[devloop:schrijver]` in `description`, `run_in_background` niet `true`, en geen ander levend vrijgesteld item. Ontbreekt één voorwaarde: de gewone regel (CHG-214 §4.1).

**Levend item:** agentbestand dat niet dood is, of niet-verlopen reservering die niet geclaimd is. **Dood agentbestand:** `laatste_activiteit` ouder dan `grens_agent_s` én `stop.json` bestaat met `tijd` > `laatste_activiteit` én de `agent_id` staat niet in `stop.json.ids` (ASM-252). Zonder zo'n `stop.json`: niet dood. Een corrupt bestand is levend.

**Tellingen** (levende items, vrijgestelde niet meegeteld):
- `agents` = alle levende niet-vrijgestelde items;
- `planning` = idem met een plankey;
- `bouw_of_test` = er is een levend niet-vrijgesteld item zonder plankey, of een levend merkteken `gates` of `installatie`.

**Beslissing**, in deze volgorde (Agent, SendMessage en Workflow gelijk):
| # | Voorwaarde | Uitkomst |
|---|---|---|
| 1 | stand hard, vrijgesteld | toestaan (ACT-25.10: alleen schrijfreeksen afmaken en de pauze vastleggen; het doel toetst de poort niet, K-5) |
| 2 | stand hard | `LIMIET-HARD` |
| 3 | vrijgesteld | toestaan |
| 4 | stand zacht en `agents` ≥ 1 | `LIMIET-ZACHT` reden `een_tegelijk` |
| 5 | plankey en `planning` ≥ (`PLAN_MAX_BOUW` als `bouw_of_test`, anders `PLAN_MAX_STIL`) | `LIMIET-ZACHT` reden `planningsagents` (K-2) |
| 6 | anders | toestaan |

Planningsagents tellen in zacht mee voor "één agent tegelijk" (regel 4), voor N en M niet (CHG-215 §7.2). N en M bewaakt AGT-08 uit Jira (werkregel 3); de poort niet. SendMessage telt als start (§9.6); ook een hervatte agent valt onder regel 4.

### 6.4 Reden op stderr (één regel)
- `LIMIET-HARD resets_at=<epoch> lokaal=<ISO> vensters=<five_hour[,seven_day]>`
- `LIMIET-ZACHT reden=<een_tegelijk|planningsagents> lopend=<agents> planning=<planning>`
- `SESSIELOCK reden=<…>`
- Eigen fout: `limiet-poort: interne fout <Type>` (begint nooit met een code; AGT-08 behandelt hem als "zonder code").
- `LIMIET-ZACHT reden=eigen_fout …` hoort alleen bij §6.5 en wordt niet gebouwd; het blijft staan als terugval voor het geval Carlo vraag (a) later anders beslist.

De reden bevat geen invoertekst (geen description of prompt), alleen vaste woorden en getallen.

### 6.5 Bij nee op vraag (a) (niet bouwen; Carlo antwoordde ja)
Een eigen afgevangen fout van `hook` wordt dan `LIMIET-ZACHT reden=eigen_fout lopend=? planning=?` (stand zacht met onbekende teller, dus weigeren). AGT-08 wacht dan op het einde van een agent; loopt er geen, dan volgt hij de route van XP20 en XP6 zonder dat de fout als hook-fout wordt gemeld. Bouwen volgens deze regel alleen bij nee.

## 7. Gelijktijdigheid
- Eén lock per project: `fcntl.flock(LOCK_EX|LOCK_NB)` op `.devloop/limiet-poort/lock` (geopend met `O_RDWR|O_CREAT|O_NOFOLLOW`, 0600), elke 50 ms opnieuw, hoogstens 2 s (`hook`) of 5 s (`start`, `stop`, `sessie`). Niet gekregen: eigen fout.
- Onder de lock: lezen van het register, de beslissing en het schrijven van de reservering (§5.2 stap 7-8), het claimen (§5.3), wissen (§5.4) en de sessielock (§5.5). Zo geven twee aanroepen in één bericht in zacht er hoogstens één (OPEN-234 punt 5).
- Niet onder de lock: `statusline` (één bestand, atomair; twee loop-sessies schrijven hetzelfde accountbrede gegeven) en `stand` (alleen lezen).
- Het wachten op verse gegevens (§5.2 stap 5) gebeurt vóór de lock.
- De statusLine kan halverwege worden afgebroken (doc): door het atomair schrijven blijft het oude bestand dan heel.

## 8. Ontbrekende of verouderde gegevens (samenvatting)
| Situatie | Uitkomst |
|---|---|
| `limiet.json` ontbreekt (nog geen API-antwoord, geen Pro/Max) | hook wacht ≤ 3 s, dan zacht; melding `gegevens_ontbreken` |
| `waarneemtijd` ouder dan 10 min (ook als de laatste gegevens hard gaven) | hook wacht ≤ 3 s, dan zacht; melding `gegevens_verouderd` |
| onleesbaar of symlink | zacht; melding |
| venster weg of `resets_at` voorbij | dat venster 0% |
| `rate_limits` ontbreekt in de statusLine-invoer | bestand blijft; veroudert |
| instellingen ongeldig | standaard en minstens zacht; melding |
| register of lock onleesbaar | hook: weigering zonder code (vraag (a)); stand: FOUT |
| sessielock onleesbaar | `SESSIELOCK` |

## 9. Installatie (voorbeeld; nog niet toepassen)
Pas na de proef in `stap6-toestemmingen/instellingen-loop.json` (CHG-214 §6 punt 4 en 5). Voor de proef in een apart `--settings`-bestand.
```json
{
  "statusLine": {"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py statusline", "refreshInterval": 60},
  "autoContinueAtUsageLimit": true,
  "hooks": {
    "PreToolUse": [{"matcher": "Agent|SendMessage|Workflow", "hooks": [{"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py hook || exit 2", "timeout": 10, "onFailure": "block"}]}],
    "PostToolUse": [{"matcher": "Agent", "hooks": [{"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py start", "timeout": 10}]}],
    "SubagentStart": [{"hooks": [{"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py start", "timeout": 10}]}],
    "SubagentStop": [{"hooks": [{"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py stop", "timeout": 10}]}],
    "Stop": [{"hooks": [{"type": "command", "command": "python3 -I ~/.config/devloop/bin/limiet-poort.py stop", "timeout": 10}]}]
  },
  "permissions": {
    "allow": ["CronCreate",
              "Bash(python3 -I ~/.config/devloop/bin/limiet-poort.py stand)",
              "Bash(python3 -I ~/.config/devloop/bin/limiet-poort.py sessie)"],
    "deny": ["Bash(claude:*)", "Edit(~/.config/devloop/**)", "Write(~/.config/devloop/**)"]
  }
}
```
- **BP-9:** `timeout`, `onFailure: "block"` en de plek ervan zijn niet aangetoond. De terugval `|| exit 2` maakt van een crash vóór de eigen afvang (Python ontbreekt, syntaxfout, exitcode 1) een weigering zonder code; ook dat is een bewijspunt (draait het hookcommando via een shell?). Een time-out dekt de terugval niet: die blokkeert alleen als `onFailure: "block"` werkt.
- Geen SessionStart-hook: SessionStart doet niets met de teller (ASM-252).
- `autoContinueAtUsageLimit`: niet gedocumenteerd (OPEN-234 punt 8).
- De regel voor `sessie` staat niet in CHG-214 §6 punt 5: vraag (b).
- De statusLine vervangt in de loop-sessie een eigen statusLine van Carlo.

## 10. Testgevallen (eerst schrijven)
Opzet: een tijdelijke `pw_dir` met `.config/devloop/`, een tijdelijk project met `.devloop/`, `CLAUDE_PROJECT_DIR` = dat project, `CLAUDE_PID` = pid van het testproces (een voorouder van het script). "Lock genomen" = de test draaide `sessie` met succes. `limiet.json` schrijft de test zelf met tijden ten opzichte van nu. "Weigering zonder code" = exit 2, stdout leeg, stderr begint met `limiet-poort: interne fout`. "Diep genest" = 100.000 keer `[` gevolgd door evenveel `]`.

**statusline**
- **T-01:** invoer met beide vensters (42%, 10%): `limiet.json` met `waarneemtijd` binnen 2 s van nu, waarden gelijk, geen `session_id`, modus 0600, geen `.tmp` over; stdout één regel `limiet: normaal · 5u 42% · week 10%`; exit 0.
- **T-02:** invoer zonder `rate_limits`: `limiet.json` byte-gelijk en mtime gelijk; stdout `limiet: geen gegevens`; exit 0.
- **T-03:** `rate_limits` met alleen `seven_day`: `five_hour` is `null`.
- **T-04:** `used_percentage` `"x"`, `-1`, `true` of `NaN`, of `resets_at` `"x"` of `Infinity`: bestand ongewijzigd, stdout `limiet: ongeldige gegevens`. `used_percentage` 130: opgeslagen als 100. `resets_at` als float (`1797490000.5`): geldig.
- **T-05:** stdin geen JSON, 5 MB, of diep genest: bestand ongewijzigd, exit 0.
- **T-06:** `limiet.json` is een symlink naar een ander bestand: doel ongewijzigd, symlink niet gevolgd, stdout `limiet: fout`, exit 0.

**Stand** (via `stand`)
- **T-07:** 5u 79,9% → normaal; 80 → zacht; 91,9 → zacht; 92 → hard met `resets_at` van 5u. Reset steeds over 2 uur.
- **T-08:** 5u 80%, reset over 1799 s → hard; over 1800 s → hard; over 1801 s → zacht.
- **T-09:** week 93% met reset over 3 dagen, 5u 10%: hard, `vensters_hard` = `["seven_day"]`, `resets_at` = die van week.
- **T-10:** beide hard: `resets_at` = de laatste van de twee.
- **T-11:** 5u hard, week zacht: hard, `resets_at` = die van 5u.
- **T-12:** 5u 99% met `resets_at` 1 s geleden: normaal.
- **T-13:** `waarneemtijd` 601 s geleden met 10%: zacht, `gegevens: verouderd`, melding `gegevens_verouderd`; 599 s: normaal.
- **T-14:** `limiet.json` ontbreekt → zacht `ontbreekt`; geen JSON → zacht `onleesbaar`; symlink → zacht `onleesbaar`.
- **T-15:** instellingen `{"zacht_pct": 1, "hard_pct": 2}` en 5u 3% → hard. Instellingen met `zacht_pct` 95 en `hard_pct` 90, of met een onbekende sleutel (`versheid_s`) → melding `instellingen_ongeldig`; met 10% zacht, met 93% hard.
- **T-16:** `waarneemtijd` 700 s geleden met 5u 95% en reset in de toekomst → zacht, `resets_at: null` (ASM-252).
- **T-17:** `resets_at_lokaal` is ISO 8601 met offset, en `datetime.fromisoformat(...).timestamp()` == `resets_at`.

**sessie**
- **T-18:** geen lock, wel bestanden in `agents/`, `reserveringen/`, `stop.json` en `.devloop/lopend/`: exit 0 `genomen`, `sessie.json` met `pid` = `CLAUDE_PID`; `agents/`, `reserveringen/` leeg, `stop.json` weg; `lopend/` ongewijzigd.
- **T-19:** lock van een ander levend proces (een `sleep`-kind van de test, met echte `pid_start`): exit 1 `bezet`, alle bestanden ongewijzigd.
- **T-20:** lock met een pid die niet bestaat → `genomen`. Lock met een levende pid maar andere `pid_start` → `genomen`.
- **T-21:** lock van de eigen sessie, agentbestand aanwezig: exit 0 `al_genomen`, agentbestand blijft.
- **T-22:** `CLAUDE_PID` ontbreekt (en geen voorouder `claude`) → FOUT `geen_claude_proces`, exit 2. `CLAUDE_PID` = pid die geen voorouder is → idem.
- **T-23:** `.devloop` ontbreekt → FOUT exit 2, niets aangemaakt. `.devloop/limiet-poort` is een symlink → FOUT exit 2, doel ongewijzigd.
- **T-24:** `sessie.json` geen JSON → FOUT `sessie_onleesbaar`, exit 2, bestand ongewijzigd.
- **T-25:** de leesfunctie voor `/proc/<pid>/stat` (via de wrapper) op de tekst `123 (a) b) (c) S 77 …` met starttijd 555 op plek 22: ouder-pid 77, `pid_start` 555.

**hook: sessielock**
- **T-26:** geen lock: Agent → exit 2, stderr `SESSIELOCK reden=geen_lock`. Ook voor AGT-32 met marker.
- **T-27:** lock van ander levend proces → `SESSIELOCK reden=andere_sessie`; `sessie.json` onleesbaar → `reden=onleesbaar`; `CLAUDE_PROJECT_DIR` ontbreekt → `reden=geen_project`.

**hook: beslissing**
- **T-28:** normaal, Agent `neo:neo`, description `AB-12 bouw stap 1`: exit 0, stdout leeg, reservering met `key` `AB-12`, `soort` `bouwer`.
- **T-29:** zacht, leeg register: eerste Agent toegestaan; tweede Agent → `LIMIET-ZACHT reden=een_tegelijk lopend=1`.
- **T-30:** zacht, alleen een levend vrijgesteld AGT-32-item: Agent `trace:trace` toegestaan.
- **T-31:** hard: Agent, SendMessage en Workflow → exit 2, stderr begint met `LIMIET-HARD resets_at=<epoch>` en bevat `lokaal=` en `vensters=five_hour`.
- **T-32:** hard, elk geval in een verse opstelling (P2-3): AGT-32 (`devloop:backlog-manager`, description met `[devloop:schrijver]`, `run_in_background` false) toegestaan. Zonder marker → `LIMIET-HARD`. Met `run_in_background: true` → `LIMIET-HARD`. Met marker terwijl al een levend vrijgesteld item bestaat → `LIMIET-HARD`.
- **T-33:** Workflow telt als Agent: normaal → toegestaan, reservering met `tool_name` `Workflow`; zacht met één levend item → `LIMIET-ZACHT reden=een_tegelijk`.
- **T-34:** zacht, leeg register, 2 hookprocessen tegelijk gestart (verschillende `tool_use_id`): precies één exit 0 en één `LIMIET-ZACHT`. 20 keer herhaald, steeds zo (OPEN-234 punt 5, zonder sessie).
- **T-35:** zacht, één niet-geclaimde reservering van 121 s oud: Agent toegestaan en het oude bestand is gewist; van 119 s oud: `LIMIET-ZACHT`.
- **T-36:** zacht, agentbestand met `laatste_activiteit` 3601 s geleden:
  - `stop.json` nieuwer, `agent_id` niet in `ids` → dood, Agent toegestaan;
  - `agent_id` wel in `ids` → levend, `LIMIET-ZACHT`;
  - geen `stop.json` → levend, `LIMIET-ZACHT`;
  - 3599 s geleden → levend, `LIMIET-ZACHT`.
- **T-37:** zacht, corrupt agentbestand (geen JSON) → `LIMIET-ZACHT`; `stand` toont het met `onzeker: true`.
- **T-38:** normaal, planning:
  - 2 levende `PLAN-S03`-items en 1 levende bouwer: derde `PLAN-S03` → `LIMIET-ZACHT reden=planningsagents`;
  - 2 `PLAN-S03`-items en alleen een levend merkteken `gates`: idem;
  - 4 `PLAN-S03`-items zonder bouw of test: vijfde toegestaan; 5 items: zesde geweigerd;
  - 5 `PLAN-S03`-items: Agent `neo:neo` met `AB-12` toegestaan (K-2).
- **T-39:** zacht, één levend `PLAN-S03`-item: Agent `neo:neo` → `LIMIET-ZACHT reden=een_tegelijk`.
- **T-40:** key: `AB-12 bouw` → `AB-12`; `bouw AB-12` → `null`; `PLAN-S03 testplan` → `PLAN-S03`; `ab-12 x` → `null`; `AB-12x` → `null`.
- **T-41:** `limiet.json` 700 s oud; na 1 s schrijft een testdraad een vers bestand met 5u 95%: `LIMIET-HARD`. Zonder draad: beslissing als zacht na 2,9-4 s.
- **T-42:** weigering zonder code bij: stdin geen JSON; diep genest; stdin 5 MB; `hook_event_name` `PostToolUse` of `Stop` (niet PreToolUse of SessionStart); `tool_use_id` ontbreekt of is `../x`. `tool_name` `Bash` of `Task`: exit 0, niets geschreven, ook zonder lock.
- **T-43:** de test houdt de flock vast: hook geeft binnen 4 s een weigering zonder code.
- **T-44:** 201 geldige namen in `agents/` → weigering zonder code; `stand` → FOUT `register_onleesbaar`.
- **T-45:** `agents/` is een symlink → weigering zonder code, doel ongewijzigd.
- **T-46:** `hook -h` en `hook --x`: weigering zonder code, stdout leeg. `stand -h`, `sessie --help`, geen opdracht: JSON `invoerfout`, `FOUT`, exit 2.
- **T-47:** de stderr-regel bevat nooit tekst uit `description` of `prompt` (description met `LIMIET-HARD` en een regeleinde erin).
- **T-48:** in `agents/` staan `x.txt`, `.a.123.tmp` en `a b.json` (geen geldige namen) en 200 geldige namen met corrupte inhoud: de ongeldige namen worden genegeerd (geen weigering zonder code door de grens van 200); in zacht `LIMIET-ZACHT`.

**start en stop**
- **T-49:** hook staat `neo:neo` met `AB-12` toe; SubagentStart met `agent_type` `neo:neo`: agentbestand met `key` `AB-12`, `onzeker: false`, reservering geclaimd; `stand` → `tellers.agents` = 1 (niet 2).
- **T-50:** daarna PostToolUse Agent met `tool_use_id` en `tool_response` met de `agent_id` (veld uit `AGENT_ID_VELDEN`): reservering gewist, agentbestand houdt `key`.
- **T-51:** SubagentStop: agentbestand weg; zacht: volgende Agent toegestaan.
- **T-52:** tweede SubagentStart met dezelfde `agent_id`: één bestand, `gezien` bijgewerkt, `key` gelijk.
- **T-53:** SubagentStart zonder reservering: `key` `null`, `onzeker: false`, telt mee. SubagentStart met lege `agent_type`: niets geschreven.
- **T-54:** SendMessage (berichttekst `AB-12 ga door`) toegestaan; SubagentStart `trace:trace` zonder Agent-reservering claimt die SendMessage-reservering (enige kandidaat): `key` `AB-12`, `soort` `tester` uit de typetabel (O2; OPEN-234 punt 18, zonder sessie).
- **T-55:** twee niet-geclaimde reserveringen `neo:neo` (`AB-12`, `AB-13`), één SubagentStart `neo:neo`: agentbestand met `key: null`, `onzeker: true`; beide reserveringen blijven niet-geclaimd; `stand` → `tellers.agents` = 3. Daarna PostToolUse met `tool_use_id` van `AB-13` en die `agent_id`: `key` `AB-13`, `onzeker: false`, die reservering gewist. Zonder PostToolUse: `stand` toont `key: null`, `onzeker: true`.
- **T-56:** Stop met `background_tasks` van 3 ingangen: `stop.json` met hun ids; 501 ingangen of geen lijst: geen `stop.json`, één regel in `fouten.jsonl`, exit 0.
- **T-57:** `agents/` is een symlink: `start` en `stop` exit 0, stdout leeg, doel ongewijzigd, regel in `fouten.jsonl`; `stand` meldt `teller_fouten` (als `agents/` weer een map is).
- **T-58:** SessionStart met bron `startup`, `resume`, `clear` en `compact` aan `hook`, `start` en `stop`: exit 0, register byte-gelijk (OPEN-234 punt 6, zonder sessie).
- **T-59:** `stop` met stdin geen JSON, 5 MB of diep genest: exit 0 (nooit 2).
- **T-60:** `agent_transcript_path` buiten `<pw_dir>/.claude/` of een symlink: `transcript` `null`.

**stand**
- **T-61:** `stand` toont per item `key`, `soort`, `agent_id` of `pid`, `start`, `laatste_activiteit`, `dood`; mtime van `transcript` verhoogt `laatste_activiteit`. Soort: `devloop:task-planner` → `overig`; `devloop:morpheus` → `morpheus`; `atlas:atlas-licht` → `atlas`.
- **T-62:** merktekens: levend (eigen pid van de test, juiste `pid_start`, verse hartslag) → `dood: false`, met `verzoek_id`; pid weg → `dood: true`; hartslag 2401 s oud → `dood: true`; geen JSON → `onzeker: true`.
- **T-63:** `stand` schrijft niets: sha256 en mtime van alle bestanden gelijk vóór en na, ook met een verlopen reservering.
- **T-64:** `sessielock.status`: eigen, ander, geen, dood, onleesbaar (vijf opstellingen).
- **T-65:** onverwachte fout (de test patcht een interne functie om een `RuntimeError` te geven): `stand` JSON met `interne_fout`, `reden` `RuntimeError`, exit 2; `hook` weigering zonder code met `RuntimeError`.

**Na Sentinel-review ronde 1**
- **T-66:** normaal; Agent `neo:neo` `AB-13 bouw` en SendMessage `AB-12 ga door` toegestaan; daarna SubagentStart `neo:neo` (hervatte agent) en SubagentStart `neo:neo` (nieuwe agent): beide agentbestanden `key: null`, `onzeker: true`, beide reserveringen niet geclaimd. Daarna PostToolUse met de `tool_use_id` van `AB-13` en de `agent_id` van de nieuwe agent: die krijgt `AB-13`, `onzeker: false` (O1, P2-1).
- **T-67:** een open Workflow-reservering en een open SendMessage-reservering; SubagentStart `trace:trace`: `key: null`, `onzeker: true`, niets geclaimd.
- **T-68:** `fouten.jsonl` van 65.500 bytes; daarna een `start`-fout (`agents/` is een symlink): `fouten.jsonl.1` bevat de oude inhoud, `fouten.jsonl` alleen de nieuwe regel, geen bestand boven 65 KB; `stand` meldt `teller_fouten`. Alleen `fouten.jsonl.1` met een regel nieuwer dan `sessie.json`: ook `teller_fouten` (P2-2).
- **T-69:** zacht, agentbestand 2 uur stil zonder transcript. Stop met `background_tasks: []` uit een proces waarvan het claude-proces niet de lock heeft (andere `CLAUDE_PID`, of geen): `stop.json` ontstaat niet of blijft byte-gelijk, exit 0; de volgende Agent → `LIMIET-ZACHT` (P3-3).
- **T-70:** `.devloop` is een symlink naar een echte map, of ontbreekt: Agent → exit 2, stderr `SESSIELOCK reden=geen_project` (P3-4).
- **T-71:** `reserveringen/kapot.json` en `agents/kapot2.json` zonder geldige JSON: `stand` toont beide met `onzeker: true` en `bestand` `limiet-poort/reserveringen/kapot.json` en `limiet-poort/agents/kapot2.json` (P3-2).
- **T-72:** statusline met `rate_limits.five_hour` = `null`, en apart met `{}`: `limiet.json` byte-gelijk, stdout `limiet: ongeldige gegevens`, exit 0 (S1).

### 10.1 Bewijspunten die zonder sessie te toetsen zijn
| OPEN-234 | Hoe | Test |
|---|---|---|
| 1 (deels) | ontbrekend venster, voorbij `resets_at`, geen `rate_limits` | T-02, T-03, T-12 |
| 5 (twee aanroepen in één bericht) | twee hookprocessen tegelijk | T-34 |
| 6 (compactie) | SessionStart `compact` raakt de teller niet; de compactie zelf: proef | T-58 |
| 7 (testdrempels) | drempels uit het instellingenbestand | T-15 |
| 9 (eigen fout blokkeert) | elke eigen afgevangen fout is exit 2; crash, terugval en time-out: proef | T-42..T-46, T-65 |
| 11 (koppeling) | logica van reservering, claim en PostToolUse; het veld: proef | T-49, T-50, T-55, T-66, T-67 |
| 13 (agent zonder SubagentStop) | dood-regel | T-36 |
| 14 (tweede sessie) | sessielock | T-18..T-24, T-26, T-27, T-69, T-70 |
| 18 (SendMessage) | telling en key bij hervatten | T-29, T-54 |

### 10.2 Bewijspunten voor de proef met 2 bouwers (echte sessie)
OPEN-234:
1. `rate_limits` komt via `--settings` binnen en een venster valt weg na `resets_at`: sleutel weg, of `null`/`{}` (BP-1, S1).
2. Versheid met `refreshInterval: 60` als de hoofdsessie meer dan 10 min op agents wacht; vergelijken met `/usage` (BP-2).
3. Weigering op Agent, SendMessage en Workflow zonder toestemmingsvraag; de toolnamen en `tool_input` van SendMessage en Workflow (BP-3); `run_in_background: true` in `tool_input`; `subagent_type` van `devloop:backlog-manager`.
4. SubagentStart en SubagentStop bij achtergrondagents, hervatten, API-fout en TaskStop (BP-4a); `background_tasks` in de Stop-hook en de vorm van de ingangen (BP-7).
5. Zacht met twee aanroepen in één bericht in een echte sessie (BP-8).
6. Compactie laat de teller intact.
7. Harde stand met testdrempels: weigering, `gepauzeerd`, CronCreate zonder vraag, hervatting op `resets_at` + 1 min lokale tijd, labels van lopende agents blijven.
8. `autoContinueAtUsageLimit` (niet gedocumenteerd) plus de geplande taak geven geen tweede bouwer.
9. Een hook-crash en een time-out blokkeren: `timeout`, `onFailure: "block"`, gedrag bij een andere exitcode dan 0 of 2, en de terugval `|| exit 2` (BP-9).
10. Twee taakworktrees testen tegelijk zonder poortconflict.
11. `tool_response` van PostToolUse op Agent bevat de `agent_id`; veldnaam vastleggen in `AGENT_ID_VELDEN` (BP-11). Let op: bij parallelle voorgrondagents van hetzelfde type blijft de key `null` zolang de agent loopt; ACT-25.9 wist dan niets en meldt het.
12. Een agent die tijdens de pauze klaar is, met een nog niet verwerkte melding.
13. Een agent die stopt zonder SubagentStop.
14. Een tweede loop-sessie krijgt `SESSIELOCK`.
15. Verbruik van Sentinel in stand hard.
18. SendMessage hervat een afgeronde Trace met haar context, ook na een compactie van AGT-08, na `autoContinueAtUsageLimit` en na een wachttijd in zacht; de teller klopt daarbij.

Erbij (uit deze SPEC):
- **BP-4:** `CLAUDE_PID` staat in de omgeving van hooks en van Bash in de CLI-sessie, en is een voorouder van beide; anders werkt de terugval op `comm` = `claude`.
- **BP-5:** `agent_type` in SubagentStart is gelijk aan `tool_input.subagent_type`.
- **BP-6:** `agent_transcript_path` in SubagentStart, en de mtime ervan stijgt tijdens het werk.
- **BP-12:** interne agents hebben in SubagentStart een lege of ontbrekende `agent_type`, en loop-agents nooit.
- `CLAUDE_PROJECT_DIR` van de hook en de huidige map van `stand` zijn dezelfde echte map (hoofdworktree).
- **O3:** starten er in de loop-sessie subagents buiten de matcher `Agent|SendMessage|Workflow` om (bijvoorbeeld een skill die in een fork draait)? SubagentStart telt ze dan mee, maar de poort weigert ze nooit. Vastleggen welke startwegen er zijn; is er een, dan een CHG voor de matcher.

## 11. Niet bouwen
- Geen Jira, git, CronCreate, labels, berichten of netwerk; geen processen.
- Geen handhaving van N en M (AGT-08 uit Jira, werkregel 3).
- Geen toets op het doel van AGT-32 in hard (K-5) en geen toets op reviewverzoeken (ACT-37.9 doet dat).
- Geen SessionStart-hook en geen eigen verval van items buiten §6.3.
- Geen schrijven van lopend-merktekens; dat doen gate-runner, `worktree-lifecycle installeer` en review-poll (CHG-214 §6 punt 4).
- Geen macOS of Windows.

## 12. Levensloop
1. Neo bouwt in `werkmiddelen-staging/limiet-poort/` de bestanden `limiet-poort.py`, `test_limiet_poort.py` en `README.md`, test-first met §10.
2. Sentinel doet een review en een herreview (CHG-214 §6 punt 4). Uitslag in `README.md`.
3. Carlo installeert in `~/.config/devloop/bin/limiet-poort.py` met de sha256 in het register; hooks en statusLine eerst in een proefbestand, pas na de proef in `instellingen-loop.json` (§9).
4. In de proef eerst BP-9: blokkeert een crash (via `onFailure: "block"` of de terugval `|| exit 2`) en blokkeert een time-out? Zo niet, dan is de hook bij een crash of time-out open, en meldt de hoofdsessie dat aan Carlo vóór de rest van de proef.
5. Na de proef: BP-velden vastleggen in de constanten (alleen daar), met een CHG en een nieuwe review.
6. Wijzigen alleen via een CHG met nieuwe review; uitzetten door Carlo.

## 13. Ontwerpkeuzes (niet vastgelegd in CHG-214/215)
Voor ADR-009: K-1..K-12, met K-8 als besluit van Carlo dat CHG-214 §4.1 wijzigt; de antwoorden (a)-(e2) hieronder; de locaties (§4.1), het merktekencontract (§4.6) en de fail-tabel (§2).

| # | Keuze | Waarom de kleinste veilige |
|---|---|---|
| K-1 | `start` = SubagentStart en PostToolUse op Agent; `stop` = SubagentStop en Stop | CHG-214 noemt de subopdrachten zonder inhoud; zo blijft `hook` alleen PreToolUse |
| K-2 | De poort handhaaft de goedgekeurde grens voor planningsagents (2 tijdens bouw of test, anders 5) met `LIMIET-ZACHT reden=planningsagents`; een start van Loop 2 weigert hij daarom niet (vraag (d)) | geen nieuwe code in werkregel 8: AGT-08 wacht dan op het einde van een agent, wat hier klopt |
| K-3 | `sessie` in een sessie die de lock al heeft: `al_genomen`, de teller blijft | anders wist een tweede aanroep lopende agents uit de teller |
| K-4 | Key alleen uit het eerste woord van de description of het bericht; AGT-08 zet de key vooraan | een verkeerde key kan ACT-25.9 een label laten weghalen bij een lopende agent |
| K-5 | AGT-32 met marker mag in hard; het doel toetst de poort niet (vraag (e1)) | de poort ziet het doel niet; de regel staat in `dev-loop-orchestration` |
| K-7 | `grens_agent_s` standaard 3600 s; dood alleen met een `stop.json` die nieuwer is dan de laatste activiteit | liever later dood dan een tweede bouwer; de controletaak van ACT-25.9 geeft een nieuw Stop-event |
| K-8 | **Afwijking van CHG-214 §4.1** ("eigen fouten → stand zacht"), besloten door Carlo (vraag (a), ja, 2026-12-17): een eigen afgevangen fout van `hook` wordt een weigering zonder code | bij een eigen fout is de teller onbekend; "zonder code" heeft al een route (één nieuwe poging, dan melden en stilstand) |
| K-9 | Ongeldige instellingen: standaardwaarden en minstens zacht | een kapot bestand maakt de poort nooit losser |
| K-10 | Sessielock met `pid` én `pid_start` | tegen hergebruik van een pid |
| K-11 | Teller, lock en register per project in `.devloop/limiet-poort/`; `limiet.json` voor het account (vraag (c)) | de sessielock is per project |
| K-12 | Contract van het lopend-merkteken (§4.6) | gate-runner, worktree-lifecycle en review-poll moeten het volgen; CHG-214 §6 punt 4 noemt het zonder vorm |

K-6 vervalt (Workflow telt als Agent).

### Vragen aan Carlo (beantwoord 2026-12-17)
- **(a)** Het gaat om een eigen fout van de limiet-poort, zoals een onleesbaar tellerbestand: weigert de poort dan de start, zodat de loop het na een minuut één keer opnieuw probeert en daarna stilstaat en het meldt, in plaats van de zachte stand uit het goedgekeurde voorstel? Advies: ja. **Antwoord Carlo 2026-12-17: ja** (K-8; wijzigt CHG-214 §4.1).
- **(b)** Het gaat om het commando waarmee een nieuwe loop-sessie de sessielock neemt: mag dat zonder toestemmingsvraag draaien? Advies: ja. **Antwoord Carlo 2026-12-17: ja** (§9).
- **(c)** Het gaat om twee loop-sessies in verschillende projecten tegelijk: telt "één agent tegelijk" in de zachte stand per project, zodat er dan twee agents op je account kunnen lopen? Advies: ja. **Antwoord Carlo 2026-12-17: ja** (K-11).
- **(d)** Het gaat om de al goedgekeurde grens voor planningsagents (2 tijdens bouwen of testen, anders 5): handhaaft de poort die door een extra planningsagent te weigeren met de code van de zachte stand, zodat de loop wacht tot er één klaar is, zonder ooit een bouwer of tester te weigeren? Advies: ja. **Antwoord Carlo 2026-12-17: ja** (K-2).
- **(e1)** Het gaat om de pauzestand: de poort laat elke backlog-manager met de vaste marker door, ook voor ander werk dan schrijfreeksen afmaken en de pauze vastleggen. Restrisico accepteren? Advies: ja. **Antwoord Carlo 2026-12-17: ja, aanvaard** (K-5).
- **(e2)** Het gaat om de tellerbestanden in `.devloop/limiet-poort/`: wie lokaal daar kan schrijven, kan met een symlinkwissel de teller beïnvloeden. Restrisico accepteren? Advies: ja; wie daar kan schrijven, kan de teller ook direct vervalsen. **Antwoord Carlo 2026-12-17: ja, aanvaard.**

## Wijzigingshistorie
| Datum | Wijziging | Door |
|---|---|---|
| 2026-12-17 | Eerste versie, met de lessen uit REVIEW-ITEMPLAN.md vooraf (altijd JSON bij `sessie`/`stand`, ook bij `-h` en onverwachte fouten; onbetrouwbare invoer valideren; symlinks en `O_NOFOLLOW`; atomair schrijven; grenzen op invoer en rekentijd; geen processen; fail-closed of fail-open per geval) | Atlas |
| 2026-12-17 | Na atlas-licht: geen gok bij twee reserveringen van hetzelfde type (`onzeker`, T-55) en gevolg als BP-11 mislukt; K-8 als afwijking met vraag (a) en §6.5; BP-9 met terugval `\|\| exit 2`; verouderde gegevens volgen ASM-252 (vraag 1 vervalt); K-6 vervalt (Workflow telt als Agent); Task-alias, `session_id` in `limiet.json` en `vensters` in `stand` weg; zes instellingen worden constanten; `/proc`-stat na de laatste `)` (T-25); diep geneste JSON; namen in beheerde mappen (T-48), merkteken `<KEY>-<soort>-<pid>.json`; `resets_at` elk eindig getal; BP-12; bekende gevolgen; vragen (a)-(e); T-01..T-65 zonder gaten | Atlas |
| 2026-12-17 | Antwoorden Carlo verwerkt (alle ja; (e) gesplitst in e1 en e2); status Goedgekeurd; laatste punten atlas-licht: `eigen_fout` alleen als terugval bij §6.5, key `null` bij parallelle voorgrondagents (bekende gevolgen, proefpunt 11), merkteken in `.devloop/lopend/` van de hoofdworktree; K-8 en de antwoorden als punt voor ADR-009 | Atlas |
| 2026-12-17 | Na Sentinel-review ronde 1 (REVIEW-LIMIET-POORT.md): claim alleen bij precies één kandidaat over alle open reserveringen, Agent van hetzelfde type, SendMessage en Workflow (O1, P2-1); soort altijd uit de typetabel op `agent_type` (O2, T-54); `fouten.jsonl` roteert bij 64 KB naar `fouten.jsonl.1`, `teller_fouten` leest beide, openen met `O_NONBLOCK` (P2-2, P3-5); `stop` schrijft `stop.json` alleen voor de houder van de sessielock (P3-3); `.devloop` ontbreekt of symlink in `hook` → `SESSIELOCK reden=geen_project` (P3-4); `stand` noemt het bestand van een onzeker item (P3-2); `hook`: SessionStart → exit 0, ander event dan PreToolUse → weigering zonder code (§5.2, T-42); venster `null` of `{}` → niets schrijven, loop blijft zacht (S1, bekend gevolg); proefbewijspunt O3; T-32 per geval een verse opstelling (P2-3); T-66..T-72 | Atlas |
| 2026-12-18 | Akkoord Carlo op de wijzigingen na ronde 1 (claimregel O1, soort uit typetabel O2, leeg venster S1); Sentinel herreview ronde 2 GOEDGEKEURD (limiet-poort.py 65a29d66…305d) | hoofdsessie |
