# Proef Jira-koppeling (doorvoerstap 4), 2026-12-15

**Opzet:** Haiku-subagent op de achtergrond (general-purpose), Atlassian-connector van deze sessie (`mcp__plugin_engineering_atlassian__*`), site `websitediewerkt.atlassian.net`, testproject `TEST` (aangemaakt door Carlo). Aangemaakt: TEST-1 (epic), TEST-2 en TEST-3 (taken); niets verwijderd.

**Uitkomst:** de koppeling werkt in een subagent; **geen terugvalscript nodig** (REST of `acli` vervalt voorlopig).

| Punt | Uitkomst |
|---|---|
| ToolSearch (uitgestelde tools) | één `select:` met 13 tools, zonder fout |
| Haiku | voerde alle 9 stappen foutloos uit |
| Toestemmingsvragen op de achtergrond | geen |
| Schrijven | issue aanmaken (epic, taak met parent en labels), toewijzen, transities (ook terug Tests → In Progress), comment in markdown (komt goed terug), labels zetten en weghalen, koppeling |
| Servernaam in een klantsessie | **niet getoetst**; de skills noemen geen vaste servernaam maar zoeken de Atlassian-tools op |
| Vaste tools-lijst in een agentdefinitie | **niet getoetst**; controlepunt bij de definitie van de backlog-manager (stap 9) |

**Statussen in TEST** (alle transities globaal):

| Model | Naam in Jira | Status-id | Transitie-id |
|---|---|---|---|
| To Do | Nog doen (To Do) | 10004 | 11 |
| In Progress | in-progress | 10199 | 21 |
| Tests | tests | 10200 | 31 |
| In Review | in-review | 10201 | 41 |
| Klaar voor merge | klaar voor merge | 10202 | 51 |
| Done | Gereed (Done) | 10005 | 61 |

**Gevolgen voor de skills (stap 8):**
- Zoek in JQL op **status-id of `statusCategory`**, niet op een (vertaalde) statusnaam: `status = "Gereed"` en `status = "Nog doen"` gaven 0 resultaten, `status = "To Do"`, `status = 10005` en `statusCategory = Done` werkten. Per project een kleine tabel model-status → status-id en transitie-id.
- Taken onder een epic: `parent = <epic>` (werkt; `"Epic Link"` werkt nu ook, maar is verouderd).
- Branchnaam: er is geen apart veld; de loop zet hem in een comment (`Branch: …`).
- Koppeltype "herstel van": door Carlo aangemaakt op 2026-12-15 (naam `Herstel`, id 10075; uitgaand "is herstel van", inkomend "wordt hersteld door").

**Voor Carlo:** koppeltype "herstel van" aanmaken; eventueel de statusnamen gelijk maken aan het model (In Progress, In Review; niet nodig als de loop op id zoekt); Atlassian-connector naar het v2-endpoint (v1 stopt 2027-03-01).

## Aanvulling: vaste tools-lijst (stap 9), 2026-12-15

De agent `devloop:backlog-manager` (Haiku, `tools: Bash, Read, ToolSearch, mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*`) is in deze sessie gestart met een leesopdracht op TEST-3.
- De agent start zonder fout, ook al bestaan twee van de drie servernamen niet in deze sessie.
- ToolSearch ("jira issue") vond de Atlassian-tools onder `mcp__plugin_engineering_atlassian__`; laden met `select:` ging zonder fout.
- `getJiraIssue` (TEST-3: status-id 10004, labels, parent TEST-1, comments) en `searchJiraIssuesUsingJql` (`parent = TEST-1`: 2) werkten.
- Geen toestemmingsvragen. Daarmee is het open punt "vaste tools-lijst" van stap 4 afgedekt; de servernaam in een klantsessie blijft te toetsen bij stap 12.
