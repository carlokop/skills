# Voorstel fase 4: `agents/neo/agents/neo-diep.md` (B6, beschermd)

Status: ter goedkeuring door Carlo · Datum: 2026-12-20 · Door: hoofdsessie (subagent fase 4 groep C)

## Toets (214-6.6, alleen waar een regel botst)
| Punt | Uitkomst | Bron |
| --- | --- | --- |
| Werkmap met absoluut pad (r.43) | staat er; "hoofdworktree" is achterhaald maar botst niet, want de opdracht geeft altijd het pad | 214-6.6 |
| `cd <absoluut pad> && …` | niet genoemd; kan via de opdracht | 214-6.5 |
| Onafgemaakt werk van de eigen taak | geen botsing ("niet van de loop"); de zin van werkregel 10 komt via de opdracht | PRC-37 werkregel 10 |
| ACT-33.12 merge in de taakworktree | klopt (alleen bij een taak die Neo-diep bouwde) | 214 §4 |
| Conflict bij ACT-30.12 | geen botsing: de bron noemt Neo, niet Neo-diep | 215 §9.1, stappen van ACT-30.12 punt 3 |
| Commit per TDD-stap | geen botsing ("commit klein") | 214 vraag 48 |

## Uitkomst
**Geen wijziging nodig.** Wil Carlo de dev-loopregels van de drie Neo-varianten gelijk houden, dan kunnen punt 1 en 3 van het voorstel voor `neo.md` hier letterlijk mee; dat is een keuze, geen botsing.
