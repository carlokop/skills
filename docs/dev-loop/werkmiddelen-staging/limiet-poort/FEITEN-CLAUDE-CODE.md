# Feiten uit de documentatie van Claude Code (2026-12-17)

Bron: https://code.claude.com/docs/en/statusline.md, https://code.claude.com/docs/en/hooks.md, hooks-guide.md, sub-agents.md. Alleen uit de tekst gelezen, niet live getest.

## statusLine (gedocumenteerd)
- stdin-velden o.a.: `session_id`, `session_name`, `prompt_id`, `model.id`, `cwd`, `workspace.*`, `cost.*`, `context_window.*`, `effort.level`.
- `rate_limits.five_hour.used_percentage` en `rate_limits.seven_day.used_percentage` (0-100), `rate_limits.five_hour.resets_at` en `rate_limits.seven_day.resets_at` (Unix epoch seconden).
  - Alleen voor claude.ai Pro/Max/Ultra (of gateway met bestedingslimiet), en pas na het eerste API-antwoord.
  - Elk venster kan los ontbreken; een venster valt weg zodra `resets_at` voorbij is.
  - Ook `rate_limits.spend_limit.*` (vanaf v2.1.251).
- `refreshInterval`: optioneel, gehele seconden, minimaal 1; draait extra op een vaste timer. Verder bij: sessiestart/hervatten, nieuw assistentbericht, einde /compact, wisselen permissiemodus, een venster dat `resets_at` bereikt. Debounce 300 ms; een lopend script wordt afgebroken bij een nieuwe trigger. Een stille sessie (hoofdsessie die op subagents wacht) kan stil vallen: reden voor `refreshInterval`.

## PreToolUse (gedocumenteerd)
- stdin: `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `tool_name`, `tool_input`, `tool_use_id`.
- `agent_id` en `agent_type` alleen als de hook binnen een subagent of teammate vuurt (of met `--agent`).
- Hooks vuren ook voor toolaanroepen binnen subagents.
- Naam van de spawntool: `Agent`. `Task` als alias: niet bevestigd. `SendMessage` en `Workflow` als toolnaam: niet gevonden in de documentatie (bewijspunt).
- Weigeren: exit 2 met reden op stderr, of exit 0 met `{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"..."}}`. Het model ziet de reden. Exit 2 blokkeert altijd, ook als JSON allow zegt.

## SubagentStart / SubagentStop
- Bestaan. SubagentStart kan niet blokkeren. SubagentStop met exit 2 voorkomt stoppen. Matcher op agenttype. `agent_id` en `agent_type` in de invoer; volledige veldenlijst niet gevonden (bewijspunt).

## Niet gedocumenteerd / onzeker
- `autoContinueAtUsageLimit`: niet gevonden. Wel Notification-matchers `quota_auto_resume_fired`, `quota_auto_resume_stale`, `quota_auto_resume_disabled` en StopFailure-matcher `rate_limit` (gedrag niet beschreven).
- Hook-time-out standaard 600 s en parallel draaien van hooks: gemeld, niet herbevestigd.
