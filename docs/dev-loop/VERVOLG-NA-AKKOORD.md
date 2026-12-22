# Vervolg na het akkoord van Carlo (pakket 2, versie 1.17)

**Uitgewerkt in [BOUWPLAN.md](BOUWPLAN.md)** (per stap: wat, waar, wie, tijd, controle, risico's; minimale route naar run 1).

Carlo heeft op 2026-12-10 de vragen 1 t/m 14 van [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md) beantwoord. Dit document zegt wat nu gedaan kan worden en door wie. **Stand van de bouw en de tests: zie [BOUWPLAN.md §Stand](BOUWPLAN.md#stand).** Niets is geïnstalleerd, geactiveerd, ingesteld, doorgevoerd of gecommit. **Wat Carlo nog moet doen staat op één plek: bovenaan [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md); wat getest is en wat niet: BOUWPLAN §Stand.**

**Algemeen en pilot (1.9):** de stappen gelden voor elk project; wat alleen voor het pilotproject asp-facturen geldt (F1-001, V14 t/m V21, de pilotplek van de worktrees, het `AGENTS.md`-voorstel) staat in 09 §10 en in BOUWPLAN §2 (Pilotstappen).

## 1. Te bouwen, in deze volgorde

De nummers V1 t/m V13 en V22 staan in [09 §3](09-pilot-en-bediening.md#3-wat-nodig-is-voordat-de-pilot-kan-starten), V14 t/m V21 (pilot) in 09 §10.2.

| Stap | Wat | Wie | Blokkeert de pilot? |
|---|---|---|---|
| 1 | **De hook** (padcontrole) in de gebruikersinstellingen, script en regels buiten de projectmap (02 §3.1 en §3.2): `~/.config/devloop/bin/` en `~/.config/devloop/regels/<project>/<feature>.json` (besloten in vraag 14, 2026-12-10; de scripts nemen de plek als parameter). De hook is als concept gebouwd (stand: BOUWPLAN.md §Stand); B1 liet zien dat `agent_id`, `agent_type` (volledige pluginnaam) en het absolute `file_path` in de invoer zitten en dat hij voor plugin-subagents werkt. Nog te doen: de activering en de live weigertests die in 09 §4.2 als open staan (B3b, B10). Buiten de loop weigert hij Sentinel en simplicity-guard, en doet hij iets meer (GOEDKEURING vraag 8, aanvulling) | aanroeper; Carlo activeert | ja (V1) |
| 2 | **De weigertests** van 09 §4.2 live draaien en de uitslag per test aan Carlo melden, in twee delen (BOUWPLAN B3a en B3b): (a) t/m (q), (s) V22 met een echte worktree buiten `.claude/` op de nieuwe plek en (t) Sentinel-Write via een proefagent vóór de weigerregels; de deny-regels (force-push, `.env*`, `~/.ssh`, `~/.config/gh`) na het toepassen ervan (B4). (r) (UI-gates) hoort bij L1 en valt niet in de poort voor run 1 (besloten, A3) | aanroeper | ja (V1) |
| 3 | **Tweede akkoord van Carlo** op die uitslag. Pas daarna, en alleen als ook de weigerregels van §2 staan (voorwaarde c): `sentinel.md`, `sentinel-review` en `trace.md` doorvoeren (02 §5.1, §5.4), `Write` voor Sentinel aan. Slaagt een test niet, dan blijft `Write` uit en geldt de terugval van V1 | Carlo, daarna de aanroeper | ja (V1) |
| 4 | **`integrity-check`** (nieuw werkmiddel, als concept gebouwd; stand: BOUWPLAN.md §Stand): omgevingshash, schone worktree, head-sha, letterlijke vergelijking van rapportkop en eindbericht (02 §3.1). De hoofdsessie draait op Sonnet; daarom een script (vraag 5) | aanroeper | nee voor stap-modus met handwerk, wel voor betrouwbare controle |
| 5 | De andere minimale werkmiddelen, als concept gebouwd: `worktree-lifecycle` (installeert nooit zelf; geeft een lijst commando's bij een lockfile; de hoofdsessie voert ze uit na toestemming van Carlo, met `--ignore-scripts` waar dat bestaat; GOEDKEURING vraag 9), `gate-runner`, `state-and-event-log`, `rebase-push` (in de pilot nog niet bruikbaar: het pusht altijd met `--force-with-lease` en een refspec en het project-hook blokkeert dat; een modus voor de eerste push is BOUWPLAN B8b, besloten in A11; tot dan doet de hoofdsessie rebase en push met de hand), `decision-inbox` (V4). Opruimen van het regelbestand van een afgeronde feature: `regels-opruimen`, een concept dat niet geactiveerd is en nog niet tegen de echte hook is gelegd (B3b of B10) | aanroeper | ja (V4) |
| 6 | **Plugin `devloop`** aanmaken uit `agents-staging/` en `skills-staging/`; eerst de externe skill `planning-and-task-breakdown` (voorstel U7) laten beoordelen; daarna installeren en controleren of de agents de skills vinden (V5) | aanroeper; Carlo installeert | ja (V5) |
| 7 | `.devloop/` buiten versiebeheer (`.gitignore` of `.git/info/exclude`) en bij Atlas `docs/architecture/verdicts/` (beide in `.gitignore` of `.git/info/exclude` van de hoofdcheckout van asp-facturen; de regel voor `docs/architecture/verdicts/` is een actie van Carlo; voor de worktrees is geen regel nodig, ze staan buiten de repo-map); een genegeerde `.devloop/` blokkeert `git worktree remove` niet: op deze machine getest (`worktree-lifecycle/README.md`), in Claude Code niet (V2) | Carlo of de aanroeper | ja (V2) |
| 8 | **Afgesloten omgeving of andere gebruiker** voor toetsers en bouwers: pas vóór de modus waarin de loop zonder Carlo doorloopt (vraag 5, A); niet nodig voor de eerste twee proefruns | aanroeper | nee voor run 1 en 2 |

## 2. Voorgestelde regels voor je instellingen (tekst ter beoordeling)

**Kant-en-klaar pakket met uitleg, voorbeeldbestanden en terugdraaien: [B4-PAKKET-INSTELLINGEN.md](B4-PAKKET-INSTELLINGEN.md).**

Niets is ingesteld. Carlo keurt de exacte regels goed of af; een instelling zetten is een activering. De syntaxis is **niet geverifieerd en niet getest**: controleer eerst met `/permissions` of de documentatie van Claude Code.

```json
{
  "permissions": {
    "deny": [
      "Bash(gh pr merge:*)",
      "Bash(git push origin main:*)",
      "Bash(git push origin master:*)",
      "Bash(git push --force *)",
      "Bash(git push * --force *)",
      "Bash(git push * --force)",
      "Bash(git push -f *)",
      "Bash(git push * -f *)",
      "Bash(git push * -f)",
      "Bash(git push --force-with-lease*)",
      "Bash(git push * --force-with-lease*)",
      "Read(**/.env*)",
      "Read(~/.ssh/**)",
      "Read(~/.config/gh/**)"
    ]
  }
}
```

Wat de regels wel en niet doen (de vormen met `* --force`, `* -f` en `Read(**/.env*)` zijn zelf niet getest; B3 krijgt daar regeltests voor; de vorm van een absoluut pad is `Read(//home/...)`, `./` is relatief aan de werkmap):
- Ze gelden voor de hele sessie, niet per agent (niet getest); dat past hier, want ze gelden voor alle agents in de loop.
- **Getest in B1** (Claude Code 2.1.341, zie [B1-UITKOMST.md](B1-UITKOMST.md)): `Bash(git push --force *)` met een spatie voor `*` is een prefix op woordgrens; `--force-with-lease` wordt dus door die regel **niet** geraakt, en `git push origin master --force` (vlag achteraan) ook niet geweigerd. Sinds het besluit van 2026-12-10 (geen lease na de eerste push) staan er twee eigen regels voor lease bij (niet getest). Daarom de extra vormen met `* --force *` en `-f` hierboven; die vormen zijn zelf niet getest. Zet geen `*` direct achter `--force` (dan raakt het ook `--force-with-lease`).
- Na elke wijziging van de instellingen of hook-configuratie een nieuwe sessie starten; herladen tijdens een sessie is niet vastgesteld.
- Omzeilbaar via `git push origin HEAD:main`, `gh api` en een git-hook; echte afdekking van `main` is de GitHub-instelling (zie de invulplek).
- De Read-regels gelden voor het Read-tool, niet voor `cat` via Bash.
- Voor **Impeccable komt geen regel**: Carlo aanvaardde het risico (vraag 7).

## 2a. Toestemmingen voor de loop-sessie in asp-facturen (pilot; besluit A8, 2026-12-10; tekst ter beoordeling)

Carlo besloot dat de loop-sessie haar eigen toestemmingen krijgt **buiten het getrackte projectbestand**; `.claude/settings.json` van asp-facturen blijft ongewijzigd. Voorstel voor de plek: een apart bestand buiten het project, `~/.config/devloop/instellingen-asp-facturen.json`, dat jij de sessie meegeeft (`claude --settings <bestand>`, zoals de proeven B1 en B3a); alternatief: je gebruikersinstellingen (die gelden dan voor al je projecten, dus minder gericht). Niets is ingesteld; de syntaxis is **niet geverifieerd en niet getest** (controleer met `/permissions`). Een instelling zetten is een activering en dus aan jou.

```json
{
  "permissions": {
    "allow": [
      "Bash(git worktree add:*)",
      "Bash(git worktree list:*)",
      "Bash(git worktree remove:*)",
      "Bash(git fetch origin:*)",
      "Bash(git checkout -b:*)",
      "Bash(git rebase:*)",
      "Bash(git branch --list:*)",
      "Bash(git show:*)",
      "Bash(git rev-parse:*)",
      "Bash(git merge-base:*)",
      "Bash(gitleaks git --pre-commit --staged --config .claude/hooks/gitleaks.toml:*)",
      "Bash(gitleaks dir:*)",
      "Bash(dotnet --list-sdks)",
      "Bash(dotnet --version)",
      "Bash(gh pr list:*)",
      "Bash(gh pr view:*)",
      "Bash(gh pr checks:*)",
      "Bash(gh pr ready:*)",
      "Bash(gh pr edit:*)",
      "Bash(python3 -I ~/.config/devloop/bin/*:*)"
    ]
  }
}
```

| Toestemming | Waarvoor | Nodig voor |
|---|---|---|
| `git worktree add`, `list`, `remove` | de worktree van de feature maken, tonen en opruimen (`worktree-lifecycle`) | F1-001 |
| `git fetch origin` | `origin/slice_1` bijwerken voor de lokale rebase | F1-001 |
| `git mv docs/backlog/*` (staat al in de project-allowlist) | Neo verplaatst het taakbestand in zijn commit (A13). Niet getest of de padhook en de project-allow dit voor Neo in de worktree doorlaten (B10, eerste keer in B11) | F1-001 |
| `git checkout -b` | alleen een nieuwe branch maken; breder (`git checkout`) is niet nodig en kan wijzigingen weggooien | F1-001 (als een script of de sessie het gebruikt) |
| `git rebase` | alleen vóór de eerste push; de rest van de sessie rebaset niet (`pr-lifecycle` regel 4). Een toestemming kan dat niet beperken: de project-hook blokkeert elke latere force-push | F1-001 |
| `git branch --list` | branches tonen; zonder `-D` of `-d`, dus geen branch verwijderen (de project-hook staat dat ook niet toe) | F1-001 |
| `git show`, `git rev-parse`, `git merge-base` | alleen lezen: commits, shas en de gemeenschappelijke basis (nodig voor `integrity-check` en de controle van de basis) | F1-001 |
| `gitleaks ...` met `.claude/hooks/gitleaks.toml` | de secret-scan van de hoofdsessie met dezelfde regels als de commit-hook van het project | F1-001 |
| `dotnet test` met dekking | de dekking van minstens 80 procent op gewijzigde regels (definition of done) staat in de gatelijst van `pr-lifecycle`; `dotnet test` staat al in de project-allowlist | F1-001 |
| `dotnet --list-sdks`, `--version` | versie controleren (V17); `dotnet restore/build/test/format` staan al in de project-allowlist | F1-001 |
| `gh pr list`, `view`, `checks` | de PR opzoeken en de CI-uitslag lezen; `gh pr create --draft` staat al in de project-allowlist | F1-001 |
| `gh pr ready`, `gh pr edit` | de PR op ready zetten en de beschrijving bijwerken. Besloten in A12 (2026-12-10): de loop zet de draft-PR op ready na groene lokale gates; jij keurt goed en merget. Nog niet getest (eerste keer in B11) | F1-001 |
| `python3 -I ~/.config/devloop/bin/*` | de werkmiddelen van de loop (pad en vorm niet geverifieerd) | F1-001 |
| `npm ci`, `npm --prefix app ...` | frontend bouwen en testen | pas bij F1-003; nu niet toevoegen |
| `docker compose ...` | lokale omgeving per worktree (`deploy/compose.dev.yml`, `scripts/dev/init-worktree` bestaan nog niet) | pas bij F1-004; nu niet toevoegen |

**Wat blijft gelden:** de deny-regels en de hooks van het project (`guard-git-push.sh`, `guard-git-commit.sh`, de ask-regels op `.claude/settings.json`, hooks en `AGENTS.md`) werken naast deze toestemmingen en worden er niet door opgeheven; een deny gaat voor een allow. Dat geldt ook voor de weigerregels van §2 hierboven en voor onze padhook. Namen met `WT2` of `WT3` worden door de project-deny geweigerd. Zo'n bestand buiten het project wordt door `integrity-check` niet gehasht tenzij je het met `--extra` meegeeft (voorstel: wel meegeven).

## 3. Wijzigingsvoorstellen voor pakket 1 en organisatie/

Alleen voorstellen; ik heb niets gewijzigd. De volledige lijst staat in [08 §3](08-bestaande-agents.md) en de doorvoerlijst in `organisatie/doorvoerlijst.md`. Wat uit de antwoorden volgt:
- **Pakket 1, 04 §5:** "in de loop schrijft Atlas alleen zijn verdict" (vraag 6); een uitzondering voor het testrapport van Trace (vraag 2).
- **Pakket 1, 04 §4:** plek van `state.json` en `.devloop/`, rapporten met de namen van 02 §3.1, `diff.patch` en `plan-uittreksel.md`, pad van het verdict van Atlas, inbox-typen modelkeuze en open securityrisico.
- **Beschermde bestanden:** alleen `sentinel.md`, `sentinel-review` en `trace.md`, en pas na stap 3. Atlas, Neo, Neo-licht en Neo-diep blijven ongewijzigd.
- **Skills van Socrates en Atlas** (vraag 4: inhoud akkoord, niet nu doorvoeren): wachten op de wijziging van `organisatie/` door Carlo (05 §3).
- **Atlas (conventiebestand):** voorstel dat de regels `.http`-bestand per endpoint, interface per service en `TypedResults` in het conventiebestand van het pilotproject komen (algemene regel voor .NET-projecten; zijn eigen document, niet zijn agentbestand). Niet voorgelegd of doorgevoerd.
- **Projectbestand van Carlo (asp-facturen):** `agentRules: false` zodra de Next.js-app bestaat, zodat `next dev` `AGENTS.md` niet wijzigt. Niet uitgevoerd; in dat project is niets gewijzigd.
- **UI-gates:** het werkmiddel `ui-gates` (stap 5, nog te bouwen) schrijft `--isolated` voor en verbiedt `--autoConnect` (09 §4.2 (r)).
- **Wijzigingsvoorstel WV-A13 (afwijking van PRP-226/besluit 32 en vraag 36b van het goedgekeurde model; besloten door Carlo, 2026-12-11; niet doorgevoerd).** *Wat het model nu zegt* (PRP-226, nog een voorstel, en besluit 32/36b): de hoofdsessie verplaatst een taakbestand naar `in-progress/` als de bouw begint en naar `done/` **na de merge**, en het epic-bestand naar `done/` als al zijn taken in `done/` staan. *Nieuwe tekst:* een bouwagent (Neo en zijn varianten) verplaatst het taakbestand met `git mv` als onderdeel van zijn commit: naar `in-progress/` in de eerste commit van de taak, naar `done/` in de afrondende commit van de PR, **vóór de merge** (nadat de gebruiker de taak heeft goedgekeurd en vóór de PR op ready gaat); de hoofdsessie verplaatst taakbestanden niet; `done/` betekent dan "goedgekeurd en klaar voor de merge" en niet "gemerged" (het epic-bestand volgt de taken: naar `done/` in de afrondende commit van de laatste taak van de slice, voor zover de PR die bevat). *Reden:* het bestand reist mee in de PR en er is geen losse commit na de merge nodig (de hoofdsessie mag niet committen, en een verplaatsing in de hoofdcheckout maakt die vuil). *Geraakt in het model:* PRP-226 (`organisatie/voorstellen.md`), besluit 32 en vraag 36b (`organisatie/open-vragen.md`/besluitenlijst), ASM-100 en ASM-101 (wie verplaatst, wanneer `done`) en ASM-89 (de telling van wat niet in `done` staat) in `organisatie/ORGANISATIE.md` en `register.yaml`, de rij "taak klaar" (communicatiemodel K5, regel 22), `ACT-07.4`, het eindontwerp; buiten het model: werkregel 1 in `AGENTS.md` van klantprojecten (B-55, VOORSTEL-AGENTS-MD wijziging 2) en de skills `backlog-regie` en `regelbestanden-en-kwaliteitslat`. *Route:* via Socrates (wijziging van goedgekeurd werk); Carlo voert door. Pakket 2 past `organisatie/` niet aan; de pilot werkt er alvast naar in de eigen documenten.
- **organisatie/:** de wijziging die al bij Carlo ligt (runway-variant, `draft/`, taakbestanden, vragenpakket) blijft zijn werk.

## 4. Wat Carlo nog moet doen

De lijst staat op één plek: bovenaan [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md#wat-jij-nog-moet-doen), (er zijn geen open vragen meer). Hier staan alleen de pilotbesluiten die al genomen zijn, zodat ze niet op twee plekken staan:

- Project `/home/carlo/Development/docker/asp-facturen` (één repo), .NET 10; het skelet wordt nieuw gebouwd op `slice_1` (de oude branch `task/110-solution-skelet` blijft ongemoeid). Ready-feature F1-001 (daarna F1-002 en F1-003).
- V14 t/m V22: beantwoord of besloten, zie hierboven en 09 §10. Het tekstvoorstel voor `AGENTS.md` staat in [VOORSTEL-AGENTS-MD-ASP-FACTUREN.md](VOORSTEL-AGENTS-MD-ASP-FACTUREN.md); Carlo voert het zelf door.
- V14 t/m V21 (voorwaarden voor de pilot): de besluiten en uitkomsten staan in [09 §10.2](09-pilot-en-bediening.md#102-voorwaarden-voor-het-pilotproject-v14-t-m-v21) en niet hier (een tweede kopie liep uit de pas). Kort: V14 het `AGENTS.md`-voorstel (Carlo voert het zelf door), V15 de pakketlijst (Carlo keurt haar goed vóór de bouw), V16 vergelijking van contract en ontwerp vóór F1-002, V17 voldaan (`dotnet` 10.0.404), V18 Ready en verplaatsen van taakbestanden, V19 definition of done, V20 AC voor F1-001 door de planner en goedkeuring door Carlo (B0c), V21 projecthooks onderzocht ([V21-UITKOMST.md](V21-UITKOMST.md)).
- V22: de worktrees staan buiten `.claude/` en buiten de repo-map, in `/home/carlo/Development/docker/asp-facturen-worktrees/<feature>/`; de sessie draait in de worktree; `isolation: worktree` is niet bruikbaar; `EnterWorktree` met een bestaand pad is bewezen; `CLAUDE.md`-laden in de worktree en Neo/Trace met de hook zijn open (B10). B2c is gedaan (stand: BOUWPLAN §Stand). Details: [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md), [INTERACTIEVE-PROEF.md](INTERACTIEVE-PROEF.md), 09 §10.2.
- De Next.js-versie is nog niet gekozen (pas relevant voor F1-003).
- Uitstelpunten: U1 (versies pinnen en plugins opruimen), U2 (ochtendbericht), U3 (pushmelding) en U7 (beoordeling van `planning-and-task-breakdown`); zie bijlage D.
