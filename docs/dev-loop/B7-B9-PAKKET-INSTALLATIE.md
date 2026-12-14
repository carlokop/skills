# B7, B8 en B9: het pakket voor de werkmiddelen en de plugin (versie 1.0)

Dit is het stap-voor-stap pakket waarmee jij zelf de werkmiddelen (B7, B8) op de plek zet waar de loop ze verwacht, de plugin `devloop` (B9) kunt proberen en weet wanneer de wijzigingen van B6 bij jou actief zijn. **Ik heb niets op jouw computer gezet of veranderd**: niet in `~/.claude`, niet in `~/.config`, niet in een plugin of marketplace, en niets gecommit. Alles wat ik deed was lezen, plus een proef op een tijdelijke map.

De lijst van alles wat jij nog moet doen staat op één plek: bovenaan [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md). Dit document werkt de punten "Werkmiddelen (B7, B8)" en "Plugin (B9)" uit, en legt uit wat er met punt 5 (B6) gebeurt.

## 1. Wat dit pakket is

1. **B7 en B8:** zes losse scripts: `integrity-check`, `worktree-lifecycle`, `state-and-event-log`, `gate-runner`, `decision-inbox` en `regels-opruimen`. Ze doen niets zelf; de hoofdsessie roept ze aan. Ze komen in `~/.config/devloop/bin/`.
2. **`rebase-push` komt er bewust niet bij.** De huidige vorm gebruikt altijd `--force-with-lease` en is niet bruikbaar in de pilot; wacht op B8b (pre-push-modus, jouw goedkeuring).
3. **B9:** de plugin `devloop` (2 agents, 14 skills), nog zonder dat iets is geïnstalleerd.
4. Het hulpscript staat in `docs/dev-loop/werkmiddelen-staging/b7-b9-pakket/` (hierna: de pakketmap).

**Stand van B4 (alleen gelezen):** `~/.config/devloop/bin/hook.py` staat er en is gelijk aan `padhook/hook.py`; in `~/.claude/settings.json` staat de hook-regel. Dit pakket sluit daarop aan en verandert niets aan de hook.

## 2. De plek

Alles komt vlak in `~/.config/devloop/bin/` (naast `hook.py`), zonder submappen. Dat is al besloten (vraag 14, BOUWPLAN) en de toestemmingsregel `Bash(python3 -I ~/.config/devloop/bin/*:*)` in `instellingen-asp-facturen.json` past erop. De scripts zijn zelfstandig (ze importeren niets van elkaar), dus los kopiëren volstaat. **Er is hier dus geen open punt over de plek.**

## 3. Stap voor stap: de werkmiddelen (B7, B8)

Doe dit in een gewone terminal, niet in een sessie van de loop. Het bestand `instellingen-asp-facturen.json` hoeft niet te veranderen.

**Stap 1. Kijk eerst wat het script zou doen (er wordt niets geschreven).**
```
python3 -I /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b7-b9-pakket/zet-werkmiddelen.py
```
Controle: je ziet "Doel : /home/carlo/.config/devloop/bin (bestaat al)", zes regels die met "NIEUW" beginnen (één per script, met het begin van de sha256) en onderaan "Niets geschreven". Staat er "FOUT", "WIJKT AF" of "symlink", stop dan en vraag het na.

**Stap 2. Zet ze echt neer.**
```
python3 -I /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/b7-b9-pakket/zet-werkmiddelen.py --toepassen
```
Controle: onder "Controle (sha256 en byte-voor-byte)" staan zes regels met "gelijk" en onderaan "Klaar". Een bestand dat er al stond en afwijkt krijgt eerst een back-up (`.bak-voor-devloop-<tijd>`); `hook.py` blijft ongemoeid.

**Stap 3. Controleer dat ze starten.**
```
ls ~/.config/devloop/bin
python3 -I ~/.config/devloop/bin/integrity-check.py --help
python3 -I ~/.config/devloop/bin/gate-runner.py --help
```
Controle: `ls` toont `hook.py` en de zes scripts; elke `--help` toont een lijst met opdrachten (bij `integrity-check`: snapshot, vergelijk, schoon, head, pad-vrij, rapport) en geen foutmelding. Hetzelfde kun je doen voor de andere vier (`decision-inbox` toont bij `--help` niets; dat is normaal en geen fout).

**Stap 4. (Eenmalig, bij de eerste run) wat de hoofdsessie nog moet meegeven.** `integrity-check` hasht alleen wat de aanroeper meegeeft. De voorgestelde `--extra`-lijst (instellingen, agents, skills, `hook.py`, regelmap) staat in `werkmiddelen-staging/integrity-check/README.md`; de hoofdsessie vult hem in bij de eerste snapshot. Dat is dus niets dat jij nu hoeft te doen.

**Terugdraaien:** verwijder de zes bestanden uit `~/.config/devloop/bin/` (of zet een `.bak-voor-devloop-...` terug). Er is verder niets aangepast.

## 4. De plugin `devloop` (B9)

**Wat ik vond met `claude plugin --help` (alleen lezen):** er zijn drie manieren om een plugin te laden.
- `claude --plugin-dir <map>`: laadt de plugin alleen in die ene sessie. Er wordt niets geïnstalleerd en niets in je instellingen gezet. Dit is de veiligste manier.
- `claude plugin install devloop@<marketplace> --scope user|project|local`: blijvend, vanuit een marketplace. `local` hoort volgens de naam alleen bij jou en alleen bij dat project; dat is niet getest. De installatie schrijft in je instellingen (`enabledPlugins`).
- `claude plugin validate <map>`: alleen controleren, installeert niets.

**Aanbeveling:** eerst valideren en proberen met `--plugin-dir`; pas blijvend installeren als de eerste run laat zien dat de agents en skills werken. Dan hoef je ook niets terug te draaien.

**Stap 1. Valideer de plugin.**
```
claude plugin validate /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/devloop-plugin
```
Controle: onderaan staat "Validation passed". Een advies over een ontbrekende installatieregel in de README mag je negeren (ik heb dit zelf gedraaid: geslaagd).

**Stap 2. Proef in één sessie, zonder installatie.** Open een terminal in een wegwerpmap (niet in een echt project):
```
claude --plugin-dir /home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/devloop-plugin
```
Controle: typ `/agents`; je ziet `devloop:task-planner` en `devloop:simplicity-guard`. Typ `/` en `devloop`; je ziet de 14 skills (`devloop:task-brief`, `devloop:decision-log`, enzovoort). Sluit je het venster, dan is alles weg.

**Stap 3. Blijvend installeren (pas als stap 2 goed ging; dit is een eigen besluit).** Er is nog geen marketplace-regel voor `devloop`. De marketplace `carlokop` wijst op de repo zelf en kent alleen sentinel, neo, trace, socrates en atlas. Blijvend vraagt dus een wijziging in de repo (een map `agents/devloop/` of een regel in `.claude-plugin/marketplace.json`, en een commit). Die heb ik **niet** gedaan; zeg het als ik die moet voorbereiden. Daarna:
```
cp ~/.claude/settings.json ~/.claude/settings.json.bak-voor-devloop-plugin
claude plugin marketplace update carlokop
claude plugin install devloop@carlokop --scope user
claude plugin list
```
Controle: `claude plugin list` toont `devloop@carlokop`, versie 0.1.0, "enabled". **Terugdraaien:** `claude plugin uninstall devloop@carlokop` (of `claude plugin disable devloop@carlokop`); de back-up hierboven is voor het geval je instellingen vreemd lijken.

**Let op:** in de plugin zit bewust geen hook. De hook staat al in je gebruikersinstellingen (B4). Of die ook de agents van `devloop` ziet (naam `devloop:task-planner`) is niet gemeten; dat blijkt in B10.

## 5. De wijziging van B6: wanneer zijn Sentinel en Trace bij jou actief?

De gewijzigde bestanden (`sentinel.md`, `sentinel-review`, `trace.md`) staan in `/home/carlo/Development/skills/agents/` en **niet** in de plugin `devloop`. Zo staat het er nu bij jou voor (alleen gelezen):

| Agent | Hoe hij op jouw computer staat | Is de B6-wijziging actief? |
|---|---|---|
| **Sentinel** | geïnstalleerd als plugin `sentinel@carlokop` versie 0.3.0, aan, scope user. De marketplace `carlokop` is de map `/home/carlo/Development/skills` zelf. Claude Code heeft een kopie in `~/.claude/plugins/cache/carlokop/sentinel/0.3.0/`; die is **byte voor byte gelijk aan de laatste commit** (dus zonder de wijziging, met `tools: Read, Grep, Glob, Bash`) | **Nee.** De wijziging is niet gecommit en het versienummer is gelijk gebleven. Ook in deze sessie toont Sentinel nog de oude tools. |
| **Trace** | **niet geïnstalleerd.** Hij staat wel in de marketplace, maar niet onder `installed_plugins` en niet onder `enabledPlugins`; er is ook geen `trace.md` in `~/.claude/agents` | **Nee, en hij bestaat in je gewone sessies niet.** Dit geldt ook voor Neo. |

Dat de lijst van `claude plugin list` "Read from: /home/carlo/Development/skills/agents/sentinel" noemt, wijst erop dat de bron die map is. Welke van beide (kopie of bronmap) een nieuwe sessie precies laadt als je alleen het bestand wijzigt, heb ik niet vastgesteld. Ga er daarom van uit: **een wijziging werkt pas na commit, versieverhoging en bijwerken.**

**Wat jij doet, en wanneer.** Pas na B5 (je tweede akkoord) en nadat B3b de weigertests heeft laten slagen, want met de wijziging krijgt Sentinel het recht `Write`; de hook (B4) beperkt dat tot het rapportpad van een actieve feature en weigert hem buiten de loop. Dan, in deze volgorde:
1. Controleer de diff (punt 5 van de lijst): `git -C /home/carlo/Development/skills diff -- agents`. Controle: drie bestanden, 10 regels erbij en 8 eraf, precies de teksten die je in vraag 1 en 2 goedkeurde.
2. Commit de drie bestanden en verhoog de versie in `agents/sentinel/.claude-plugin/plugin.json` (0.3.0 naar bijvoorbeeld 0.3.1) en in `agents/trace/.claude-plugin/plugin.json` (0.1.0 naar 0.1.1). Zonder nieuw versienummer behoudt Claude Code vermoedelijk de oude kopie (niet getest).
3. Werk bij: `claude plugin marketplace update carlokop`, dan `claude plugin update sentinel@carlokop`, en voor Trace en Neo, die nog niet bestaan: `claude plugin install trace@carlokop` en `claude plugin install neo@carlokop`. Een gewijzigde plugin laadt pas in een **nieuwe sessie**.
4. Controleer: `diff ~/.claude/plugins/cache/carlokop/sentinel/<nieuwe versie>/agents/sentinel.md /home/carlo/Development/skills/agents/sentinel/agents/sentinel.md` geeft geen verschil en in een nieuwe sessie toont `/agents` bij `sentinel:sentinel` ook `Write`. Trace verschijnt dan als `trace:trace`.

**Terugdraaien:** `git revert` van de commit, versie weer omhoog, opnieuw bijwerken; of `claude plugin disable sentinel@carlokop`.

## 6. Open punten voor jou

1. **Blijvende installatie van `devloop` (stap 3 van punt 4):** waar komt de plugin in de repo te staan en wil je een eigen marketplace-regel? Tot dan werkt `--plugin-dir`.
2. **Trace en Neo zijn niet geïnstalleerd.** De loop kan ze pas aanroepen na `claude plugin install` (punt 5). Wil je dat nu al voor B3b/B10, of pas bij B6?
3. **Welke bron laadt een nieuwe sessie voor Sentinel** (kopie in de cache of de bronmap): niet vastgesteld; de volgorde in punt 5 dekt beide af.

## 7. Wat niet is getest

- `zet-werkmiddelen.py` is getest op een tijdelijke map (`.../scratchpad/b7b9-test/bin`): standaard niets schrijven, toepassen, tweede keer "gelijk", een gewijzigd bestand krijgt een back-up en wordt hersteld, een symlink wordt geweigerd. **Niet** tegen `~/.config/devloop/bin`.
- De zes scripts zijn alleen op `--help` gestart vanaf de kopie; hun tests (104) heb ik hier niet opnieuw gedraaid (stand: TESTUITSLAG-B7-B8.md). Geen proef in Claude Code, `dotnet` of `npm`.
- `claude plugin validate` is gedraaid; `--plugin-dir`, `install`, `update` en `--scope local` zijn alleen gelezen uit `--help`, niet uitgevoerd.
- Of de hook de agents van `devloop` ziet, en of Claude Code de oude kopie of de bronmap laadt, is niet vastgesteld.
