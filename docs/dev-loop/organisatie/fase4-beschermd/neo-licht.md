# Voorstel fase 4: `agents/neo/agents/neo-licht.md` (B6, beschermd)

Status: ter goedkeuring door Carlo · Datum: 2026-12-20 · Door: hoofdsessie (subagent fase 4 groep C)

## Toets (214-6.6, alleen waar een regel botst)
| Punt | Uitkomst | Bron |
| --- | --- | --- |
| Werkmap met absoluut pad (r.46) | staat er; "hoofdworktree" is achterhaald maar botst niet, want de opdracht geeft altijd het pad | 214-6.6 |
| `cd <absoluut pad> && …` | niet genoemd; kan via de opdracht | 214-6.5 |
| Onafgemaakt werk van de eigen taak | geen botsing: de stopregel geldt alleen voor wijzigingen "die niet van de loop zijn"; de zin van werkregel 10 komt via de opdracht | PRC-37 werkregel 10 |
| ACT-33.12, ACT-30.12 | geen botsing: Neo-licht merget nooit; een conflict gaat naar Neo | 215 §9.1 |
| Commit per TDD-stap | geen botsing; Neo-licht commit per mechanische stap | 214 vraag 48 |

## Uitkomst
**Geen wijziging nodig.** Wil Carlo de dev-loopregels van de drie Neo-varianten gelijk houden, dan kan de werkmapregel van het voorstel voor `neo.md` (punt 1) hier letterlijk mee; dat is een keuze, geen botsing.
