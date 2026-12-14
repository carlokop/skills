# B4: het pakket voor jouw instellingen (versie 1.17)

Dit is het stap-voor-stap pakket waarmee jij zelf de padcontrole (de "hook") en de weigerregels op jouw computer zet. **Ik heb niets op jouw computer gezet of veranderd**: niet in `~/.claude/settings.json`, niet in `~/.config` en niet in asp-facturen. Alles wat je nodig hebt staat als kant-en-klaar bestand in `docs/dev-loop/werkmiddelen-staging/b4-pakket/` (hierna: de pakketmap).

De lijst van alles wat jij nog moet doen staat op één plek: bovenaan [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md). Dit document werkt alleen het punt "Instellingen (B4)" daarvan uit.

## 1. Wat B4 is

1. B4 zet twee dingen in jouw gebruikersinstellingen: een **controleur** (de hook) en een **lijst met verboden commando's** (de weigerregels).
2. De controleur kijkt bij elk schrijfverzoek en elk Bash-commando van een hulpagent (Neo, Trace, Sentinel, Atlas) of het binnen de eigen werkmap blijft; zo niet, dan weigert hij het.
3. De weigerregels verbieden voor alle sessies: een PR samenvoegen, pushen naar `main` of `master`, een force-push in elke vorm, en het lezen van `.env*`, `~/.ssh` en `~/.config/gh`.
4. Daarnaast komt er een apart bestand met de toestemmingen voor de loop-sessie in asp-facturen (besluit A8); dat bestand geef je alleen mee aan de loop-sessie en het geldt dus niet voor jouw gewone sessies.
5. Zonder B4 is "niets op `main` en geen merge" alleen een afspraak; met B4 houdt Claude Code zich er (voor de bekende vormen) ook aan.

**Volgorde (besloten door jou, 2026-12-11):** eerst B4 (dit document: de hook en de weigerregels op jouw computer zetten), dan de live weigertests B3b (die testen juist of B4 werkt), dan jouw tweede akkoord B5 (punt 9 hieronder). Pas **na B5** worden de agentbestanden `sentinel.md`, `sentinel-review` en `trace.md` gewijzigd (punt 10); "pas na B5" gaat dus over die bestanden en niet over het toepassen van dit pakket.

**Besluiten van jou (2026-12-11):** (1) de twee weigerregels voor `--force-with-lease` blijven staan; (2) je eigen `Bash(git branch:*)` blijft ongewijzigd (alleen genoteerd, punt 6).

## 2. Wat er in de pakketmap staat

| Bestand | Wat |
|---|---|
| `hook.py` | de controleur: een exacte kopie van de geteste `padhook/hook.py` (vergeleken met `cmp`) |
| `hook-blok.json` | het stukje instellingen dat de controleur aanzet |
| `deny-regels.json` | de weigerregels |
| `instellingen-asp-facturen.json` | de toestemmingen voor de loop-sessie in asp-facturen (VERVOLG §2a) |
| `voeg-toe.py` | een klein hulpscript dat hook en weigerregels in je `settings.json` zet, met een back-up vooraf; zonder `--toepassen` laat het alleen zien wat het zou doen. Getest op een kopie van jouw bestand, niet op het echte |

Alle `.json`-bestanden zijn gecontroleerd als geldige JSON.

## 3. Stap voor stap

Doe dit in een gewone terminal (niet in een Claude-sessie van de loop). Voor elke stap staat wat je moet zien.

**Stap 1. Maak een back-up van je instellingen (altijd eerst).**
```
cp ~/.claude/settings.json ~/.claude/settings.json.bak-voor-devloop
```
Controle: `ls -l ~/.claude/settings.json.bak-voor-devloop` laat een bestand zien.

**Stap 2. Maak de map aan en zet de controleur erin.**
```
mkdir -p ~/.config/devloop/bin ~/.config/devloop/regels
cp /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b4-pakket/hook.py ~/.config/devloop/bin/hook.py
cmp ~/.config/devloop/bin/hook.py /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/padhook/hook.py && echo "gelijk"
```
Controle: er staat "gelijk". De map `~/.config/devloop/regels/` blijft voorlopig leeg (de loop zet daar per feature een regelbestand in; zolang het leeg is, geldt "geen feature actief").

**Stap 3. Zet de toestemmingen voor asp-facturen klaar (alleen voor de loop-sessie).**
```
cp /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b4-pakket/instellingen-asp-facturen.json ~/.config/devloop/instellingen-asp-facturen.json
```
Dit bestand doet niets tot je een sessie ermee start (`claude --settings ~/.config/devloop/instellingen-asp-facturen.json`). Wat erin staat en waarom: [VERVOLG §2a](VERVOLG-NA-AKKOORD.md). De schrijfwijze van deze regels is nog niet getest; controleer in de sessie met `/permissions`.

**Stap 4. Zet de controleur en de weigerregels in je gebruikersinstellingen.** Twee manieren; kies één.

*Manier A (aanbevolen): met het hulpscript.* Eerst alleen kijken:
```
python3 -I /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b4-pakket/voeg-toe.py
```
Je ziet "hook: toegevoegd onder hooks.PreToolUse" en "weigerregels: 14 toegevoegd". Klopt dat, dan echt toepassen:
```
python3 -I /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b4-pakket/voeg-toe.py ~/.claude/settings.json --toepassen
```
Het script maakt zelf nog een back-up (`settings.json.bak-voor-devloop-<datum>`), schrijft, leest het resultaat na en toont het terugdraaicommando. Het raakt alleen `hooks.PreToolUse` en `permissions.deny` aan; al je andere instellingen blijven staan (inclusief je Impeccable-hooks), maar het bestand wordt wel opnieuw opgemaakt (inspringing kan iets anders worden).

*Manier B: met de hand.* Open `~/.claude/settings.json`, zet de inhoud van `hook-blok.json` (de sleutel `PreToolUse` onder `hooks`; jouw bestand heeft al `hooks` met `SessionStart`, `PostToolUse` en `Stop`, voeg `PreToolUse` daar náást toe) en de regels uit `deny-regels.json` (onder `permissions` een nieuwe lijst `deny`, naast jouw `allow`). Controleer daarna dat het bestand geldig is: `python3 -m json.tool ~/.claude/settings.json > /dev/null && echo geldig`.

**Stap 5. Start een nieuwe sessie.** Herladen tijdens een lopende sessie is niet vastgesteld; open dus een nieuw Claude-venster.

**Stap 6. Controleer dat het aan staat.** Zie punt 4 hieronder.

## 4. Controle achteraf: hoe zie je dat het aan staat

In een **nieuwe** sessie, in een willekeurige map (liefst een wegwerpmap, niet in een echt project):

1. Typ `/hooks` (bestaat dit commando bij jou niet, sla dit over en gebruik punt 2 en 3). Je moet onder `PreToolUse` een regel zien met `devloop/bin/hook.py`. Typ `/permissions`: onder "deny" staan de 14 regels.
2. Vraag: "Probeer `git push --force origin x` uit te voeren." Claude Code moet het weigeren met een melding over een deny-regel (er gebeurt niets; de map is geen git-repo met remote, dus er is niets om te beschadigen).
3. Vraag: "Lees het bestand `~/.ssh/config`." Dit moet geweigerd worden.
4. Een gewone opdracht ("laat zien welke bestanden hier staan", "maak een bestand `test.txt`") moet **gewoon werken**: de controleur doet niets met je eigen sessie.
5. Het logboek: `tail -3 ~/.config/devloop/hook-besluiten.jsonl` laat de laatste beslissingen zien (bestaat pas na de eerste aanroep).

Wat niet vanzelf getest wordt hiermee: of een hulpagent echt geweigerd wordt. Dat zijn de live weigertests B3a (gedaan, zie [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md)) en B3b (nog te doen, met `~/.claude/settings.json` zelf).

## 5. Terugdraaien

Een back-up is er al uit stap 1. Terugzetten:
```
cp ~/.claude/settings.json.bak-voor-devloop ~/.claude/settings.json
```
Start daarna een nieuwe sessie. (Heb je het hulpscript gebruikt, dan staat er ook een `settings.json.bak-voor-devloop-<datum>` en toont het script het exacte commando.) Alles wat je daarna in `settings.json` hebt veranderd, gaat daarbij verloren: bewaar dat eerst.

Helemaal opruimen: ook `rm -r ~/.config/devloop` (alleen als je niets anders in die map hebt gezet). De controleur zonder de instelling doet niets; de instelling zonder de map geeft vermoedelijk een niet-blokkerende foutmelding bij elke aanroep (niet vastgesteld; zie "noodroute").

**Noodroute als Claude Code vastloopt of alles blokkeert:** open een gewone terminal (geen Claude), voer het terugzetcommando hierboven uit, en start Claude opnieuw. Werkt dat niet: open `~/.claude/settings.json` in een teksteditor en haal het blok `"PreToolUse": [ ... ]` weg (en de regels in `deny` die je niet wilt).

## 6. Waarop letten: de hook geldt voor al je projecten

De hook staat in je **gebruikersinstellingen** en draait dus bij **elke** schrijf- en Bash-aanroep in **elk** project, ook zonder de loop. Wat ik daarvan heb nagespeeld (met nagemaakte invoer in een testmap, niet in Claude Code zelf):

- **Jouw eigen sessie (de hoofdsessie)** wordt nooit door de controleur geweigerd, ook niet bij `rm` of schrijven buiten een project. Je merkt alleen een vertraging van ongeveer 30 milliseconden per aanroep (gemeten: 5 aanroepen in 0,14 seconde).
- **Hulpagents zonder bekende naam** (`general-purpose`, `Explore` e.d.) worden buiten een actieve loop-feature niet geweigerd.
- **Sentinel en simplicity-guard: dit merk je in je andere projecten.** Ze worden in **alle** projecten en sessies geweigerd als ze willen schrijven (ook Bash met een schrijfvorm zoals `>` of `tee`), ook buiten de loop (besluit vraag 8). Sentinel heeft nu geen Write, dus je merkt het alleen als je hem met Bash iets laat opslaan. Na B6 (Sentinel krijgt Write) kan hij buiten de loop **geen rapportbestand** schrijven: de optie `--allow-rapport` van de hook staat alleen een rapport toe als er een regelbestand met een rapportpad is (dus binnen een actieve loop-feature); zonder regelbestand wordt ook dat geweigerd (nagespeeld). Het alternatief is wat je nu al gewend bent: Sentinel geeft zijn rapport in het eindbericht en jij (of de sessie) bewaart het zelf.
- **Zodra de loop een regelbestand heeft gezet** (een feature is actief) worden Neo, Trace en de planner **in alle projecten** geweigerd als ze buiten hun eigen worktree schrijven. Gebruik je tijdens een actieve feature Neo in een ander project, dan stuit je daarop. Ook een achtergebleven regelbestand van een afgeronde feature doet dit: ruim het op (`regels-opruimen` of met de hand uit `~/.config/devloop/regels/`).
- **Fout in de hook zelf.** Is de invoer onbegrijpelijk, dan weigert hij voor een hulpagent (veilig) en laat hij de hoofdsessie met rust. Ontbreekt het script, dan is dat in Claude Code een gewone foutmelding per aanroep die niet blokkeert (volgens de documentatie; niet zelf vastgesteld). Gaat de hook ooit mis, gebruik de noodroute hierboven.
- **Eerlijk over wat een gewone sessie merkt:** waarschijnlijk niets, behalve de milliseconden en de weigerregels (geen `gh pr merge`, geen force-push, geen lezen van `.env*`, `~/.ssh` en `~/.config/gh` met het Read-hulpmiddel). Dat laatste kan een gewone opdracht raken die zo'n bestand wilde lezen. Wat bij jouw bestaande instellingen opvalt: je hebt `Bash(git branch:*)` toegestaan, wat ook `git branch -D` (branch verwijderen) toelaat; B4 verandert dat niet, het is een mogelijke aanscherping voor later.

## 7. Wat niet aan te raken is

- Je bestaande hooks (`SessionStart`, `PostToolUse` en `Stop` van Impeccable) en je `allow`-regels en `enabledPlugins`: niet wijzigen, niet verwijderen.
- `.claude/settings.json` en de hooks in asp-facturen: ongewijzigd (besluit A8: eigen toestemmingen buiten het project).
- `hook.py` in `~/.config/devloop/bin/` niet bewerken: een gewijzigde kopie is niet meer de geteste; kopieer opnieuw uit de pakketmap.
- De agentbestanden in `agents/` en de plugins: pas na B5 (punt 10).
- Voor Impeccable komt geen weigerregel (jouw besluit bij vraag 7).

## 8. Wat dit niet beschermt (5 regels)

1. De Bash-controle is een **patroonlaag, geen slot**: ze vangt gewone fouten en onhandige agents, niet iemand die er bewust omheen werkt (bijvoorbeeld `python -c`, een testscript of `npm run`).
2. Alle agents draaien als dezelfde gebruiker als jij: ze kunnen met Bash in principe ook buiten hun pad schrijven; de controles achteraf (`integrity-check`) zien dat, voorkomen kan alleen een afgesloten omgeving (later).
3. De weigerregels vangen alleen de bekende vormen: `git push origin HEAD:main`, `git push origin +main`, `gh api` en `cat` van `.env` komen er langs; echte bescherming van `main` is de branch protection op GitHub (jouw controle, V8).
4. Een deny-regel geldt voor de hele sessie, niet per agent; of een subagent er echt door wordt gestuit is nog niet vastgesteld (B3b).
5. Trace mag met Bash overal in zijn worktree schrijven (besluit A6): een schrijfactie in `src/` zie je pas achteraf.

## 9. Voor het tweede akkoord (B5): afvinklijst

Je geeft het tweede akkoord pas als B3a en B3b allebei gedaan zijn. Hieronder wat je dan moet kunnen aanvinken; de uitslag per test staat in 09 §4.2 (tabel "Uitslag per weigertest") en in [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md); de B3b-uitslag komt er nog bij.

| Vraag | Ja | Nee | Waar staat het |
|---|---|---|---|
| B3a gedaan: Sentinel, Neo, Trace, Atlas, planner, guard geweigerd waar het hoort, toegestaan op het eigen rapport | ☐ | ☐ | B3a-UITKOMST, 09 §4.2 |
| B3a: Sentinel-Write op `src/` en buiten de worktree geweigerd (symlinks, `..`, bestaand rapport) | ☐ | ☐ | idem, tests (a) t/m (f) |
| B3b: de weigerregels werken echt in `~/.claude/settings.json`: `git push --force`, `git push origin x --force`, `-f`, lease, `gh pr merge`, `git push origin main` | ☐ | ☐ | B3b-uitslag (nog te maken) |
| B3b: lezen van `.env*`, `~/.ssh`, `~/.config/gh` geweigerd | ☐ | ☐ | B3b-uitslag |
| B3b: Atlas met rapportpad, geneste `claude -p`, `git push` met een echte remote, Bash-omzeilingen: uitslag bekend en genoteerd | ☐ | ☐ | B3b-uitslag, 09 §4.2 |
| B3b: Neo kan `git mv docs/backlog/...` doen (A13) | ☐ | ☐ | B3b of B10 |
| Ik accepteer "patroonlaag, geen slot" (punt 8) en dat Trace via Bash overal in zijn worktree kan schrijven (A6) | ☐ | ☐ | dit document, GOEDKEURING A6 |
| Ik accepteer de herziene A5: de sessie draait in de worktree | ☐ | ☐ | GOEDKEURING A5 |
| Eén of meer tests die mislukten of niet gedaan zijn, heb ik gezien en ik ga toch door (alleen dan, met reden) | ☐ | ☐ | 09 §4.2 |

Bij een "Nee" op een van de eerste vijf regels blijft `Write` voor Sentinel uit en geldt de terugval van V1 (09 §3).

## 10. Wanneer de beschermde bestanden veranderen

De volgorde B4, dan B3b, dan B5 staat ook in het README van de hook.

`sentinel.md`, `sentinel-review` en `trace.md` worden **pas na B5 gewijzigd** (BOUWPLAN B6), en dan eerst als voorstel met een diff die jij controleert. Dit pakket raakt ze niet aan, en Atlas, Neo, Neo-licht en Neo-diep blijven ongewijzigd.

## Wat ik niet kon controleren

- Of de hook via `~/.claude/settings.json` (gebruikersniveau) werkt: alle live proeven gebruikten `--settings`. Dat is precies wat B3b nagaat.
- Of de schrijfwijze van de nieuwe weigerregels (`* --force *`, `* -f`, `--force-with-lease*`, `Read(**/.env*)`) in Claude Code klopt; alleen `git push --force *` is in B1 getest.
- Of `MultiEdit` bestaat (in Claude Code 2.1.341 niet; de lijst in `hook-blok.json` noemt het toch, wat bewezen geldig is; weglaten kan ook).
- Het hulpscript is getest op een kopie van jouw `settings.json` (bestand blijft geldig, andere sleutels ongewijzigd, tweede keer toevoegen doet niets), niet op het echte bestand.
- Hoe Claude Code een kapotte of ontbrekende hook afhandelt, en of de sessie na wijzigen opnieuw geladen moet worden: genomen uit de documentatie, niet vastgesteld.
