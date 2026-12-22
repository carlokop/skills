# limiet-poort

**Status: geïnstalleerd in `~/.config/devloop/bin` (2026-12-18; review-poll en worktree-lifecycle bijgewerkt 2026-12-20, fase 4E), na Sentinel-review.** Bouwspecificatie: `SPEC.md` (goedgekeurd 2026-12-17). Invoer van Claude Code: `FEITEN-CLAUDE-CODE.md`.

Python 3, alleen standaardbibliotheek, een bestand: `python3 -I limiet-poort.py <opdracht>`. Geen andere argumenten. Geen proces, geen shell, geen netwerk; schrijft nooit in Jira of git. Leest `/proc` (alleen Linux).

## Opdrachten

| Opdracht | Aangeroepen door | Uitvoer | Doel |
|---|---|---|---|
| `statusline` | statusLine (`refreshInterval: 60`) | een regel `limiet: <stand> · 5u <p>% · week <p>%` | `rate_limits` met waarneemtijd atomair naar `~/.config/devloop/limiet.json` |
| `hook` | PreToolUse op `Agent\|SendMessage\|Workflow` | stdout leeg; weigering: regel op stderr | toestaan of weigeren (hard, zacht, sessielock); bij toestaan een reservering |
| `start` | SubagentStart; PostToolUse op `Agent` | stdout leeg | agentbestand maken; reservering koppelen |
| `stop` | SubagentStop; Stop | stdout leeg | agentbestand wissen; `background_tasks` naar `stop.json` |
| `sessie` | AGT-08 (Bash) | JSON | sessielock nemen, teller op nul |
| `stand` | AGT-08 (Bash) | JSON | alleen lezen: stand, reden, `resets_at`, sessielock, lopende items |

`sessie` en `stand` geven altijd JSON met `opdracht`, `uitkomst` en `uitslag` (`GROEN`, `ROOD`, `FOUT`), ook bij `-h`, een onbekende optie of een onverwachte fout (`invoerfout` of `interne_fout`, bij het laatste alleen het type van de fout als `reden`).

## Exitcodes

| Opdracht | 0 | 1 | 2 |
|---|---|---|---|
| `hook` | toestaan | nooit | weigeren: `LIMIET-HARD ...`, `LIMIET-ZACHT ...`, `SESSIELOCK ...` of `limiet-poort: interne fout <Type>` (eigen fout, fail-closed, K-8) |
| `start`, `stop` | altijd (ook bij een fout; die komt in `.devloop/limiet-poort/fouten.jsonl`) | nooit | nooit |
| `statusline` | altijd | nooit | nooit |
| `sessie` | `genomen`, `al_genomen` | `bezet` | FOUT (`geen_claude_proces`, `sessie_onleesbaar`, `register_onleesbaar`, `project_ongeldig`, `invoerfout`, `interne_fout`) |
| `stand` | gelezen (`uitkomst` = `normaal`, `zacht` of `hard`) | nooit | FOUT (`register_onleesbaar`, `project_ongeldig`, `invoerfout`, `interne_fout`) |

## Bestanden

`~/.config/devloop/limiet.json` (statusline; account), `~/.config/devloop/limiet-poort.json` (optionele drempels: `zacht_pct`, `hard_pct`, `reset_marge_s`, `grens_agent_s`), en per project onder `.devloop/limiet-poort/`: `lock`, `sessie.json`, `agents/`, `reserveringen/`, `stop.json`, `fouten.jsonl`. Het werkmiddel leest verder `.devloop/lopend/` (merktekens van gate-runner, `worktree-lifecycle installeer` en review-poll). Schrijven gaat atomair (tijdelijk bestand, `fsync`, `os.replace`); lezen met `O_NOFOLLOW`, alleen gewone bestanden, strikt UTF-8, met grenzen (stdin 4 MB, bestanden 64 KB, 200 bestanden per map).

## Installatievoorbeeld (SPEC par. 9; nog niet toepassen)

Pas na de proef in `stap6-toestemmingen/instellingen-loop.json`; voor de proef in een apart `--settings`-bestand. Kopieer naar `~/.config/devloop/bin/limiet-poort.py` met de sha256 in het register.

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

## Bekende beperkingen

- Bewijspunten (BP-1..BP-12, SPEC par. 10.2) zijn niet aangetoond; de velden `BERICHT_VELDEN` (BP-3) en `AGENT_ID_VELDEN` (BP-11) staan als constante bovenaan het script en worden na de proef alleen daar aangepast. Zonder koppeling (BP-11) blijft `key` bij parallelle voorgrondagents `null`.
- Een time-out van de hook is alleen een weigering als `onFailure: "block"` werkt (BP-9); de terugval `|| exit 2` dekt een crash, geen time-out.
- Een venster `null` of `{}` in `rate_limits` laat de statusline niets schrijven; de loop komt dan na 10 min in zacht en blijft daar (S1).
- Een agent die stopt zonder SubagentStop telt mee tot de dood-regel (par. 6.3); een SendMessage-reservering zonder SubagentStart telt 120 s mee; twee gelijktijdige reserveringen van hetzelfde type tellen dubbel tot de koppeling.
- Symlinks hoger in het pad (boven `.devloop`) worden niet gezien; wie in `.devloop/limiet-poort/` kan schrijven kan de teller ook direct vervalsen (geaccepteerd, vraag e2).
- Alleen Linux; geen handhaving van N en M (AGT-08), geen toets op het doel van AGT-32 in hard (K-5).

## Review

Ronde 1 (Sentinel, `REVIEW-LIMIET-POORT.md`): OPMERKINGEN, geen P0/P1. Hersteld: P2-1 (claim alleen bij precies een kandidaat, T-66/T-67), P2-2 (`fouten.jsonl` roteert naar `fouten.jsonl.1`, T-68), P2-3 en P3-1 (T-32 per geval schoon; testen voor de 12 groene mutaties), P3-2 (`bestand` bij onzekere items, T-71), P3-3 (`stop` schrijft `stop.json` alleen voor de houder van de sessielock, T-69), P3-4 (`.devloop` symlink of ontbrekend: `SESSIELOCK reden=geen_project`, T-70), P3-5 (`O_NONBLOCK`). P3-6/S1: `null` of `{}` als venster schrijft niets (T-72). Opnieuw te reviewen (SPEC par. 12).

## Testen

`cd limiet-poort && python3 -I test_limiet_poort.py`

Tests T-01..T-72 uit SPEC par. 10 (plus extra mutatietests voor de reviewgaten) (het T-nummer staat in de testnaam). Ze draaien het script als proces via een wrapper die `devloop_map()` naar een tijdelijke map wijst en waar nodig `nu()` of een interne functie vervangt; de tests schrijven nooit in de echte `~/.config` of `/proc`. Niet gebouwd, dus niet getest: SPEC par. 6.5 (`eigen_fout`) en de bewijspunten voor een echte sessie (par. 10.2).
