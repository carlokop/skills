# Goedkeuring pakket 2: agents, skills, pilot

**Versie 1.17 (A11 t/m A13 besloten in 1.17; A5 herzien in 1.11; proeven B3a en Carlo's interactieve proef in 1.12 en 1.13; V21-onderzoek in 1.14; A7 t/m A10 besloten in 1.15; controle van 1.15 verwerkt in 1.16). Status: alle vragen 1 t/m 14 en A1 t/m A13 zijn door Carlo beantwoord op 2026-12-10; er zijn geen open vragen meer.** Niets is geactiveerd, geïnstalleerd of gewijzigd. Wie wat onafhankelijk heeft getoetst staat in [CONTROLE-PAKKET-2.md](CONTROLE-PAKKET-2.md); de stand van de bouw en de tests in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand). Codes en details staan in de [bijlage](GOEDKEURING-PAKKET-2-bijlage.md).

De algemene regels en vragen van de loop staan eerst (geldig voor elk project, ook zonder .NET); alles wat alleen voor het pilotproject asp-facturen geldt staat gebundeld in het blok **Pilot: asp-facturen** onderaan. Wat jouw aandacht vraagt (de lijst "Wat jij nog moet doen") staat direct hieronder, bovenaan.

## Open vragen

**Geen.** A11 t/m A13 zijn op 2026-12-10 besloten (hieronder in het pilotblok); wat Carlo nog moet doen staat in de lijst hieronder.

## Wat jij nog moet doen (de enige lijst; andere documenten verwijzen hiernaar)

Niets hiervan is door ons gedaan of ingesteld. De stap tussen haakjes is die uit [BOUWPLAN.md](BOUWPLAN.md).
1. **Asp-facturen (B0):** `.devloop/` en `docs/architecture/verdicts/` in `.git/info/exclude` van de hoofdcheckout zetten (A10); het tekstvoorstel voor `AGENTS.md` doorvoeren ([VOORSTEL-AGENTS-MD-ASP-FACTUREN.md](VOORSTEL-AGENTS-MD-ASP-FACTUREN.md)); de GitHub-instellingen controleren (V8: branch protection, required checks, agentgebruiker zonder merge-rechten); de Next.js-versie invullen (pas nodig voor F1-003).
2. **Instellingen (B4, activeren):** Stap voor stap, met kant-en-klare bestanden, controle en terugdraaien: [B4-PAKKET-INSTELLINGEN.md](B4-PAKKET-INSTELLINGEN.md). Besloten (2026-12-11): de weigerregels voor `--force-with-lease` blijven; je eigen `git branch:*` blijft ongewijzigd; volgorde B4, dan B3b, dan B5, en pas na B5 worden `sentinel.md`, `sentinel-review` en `trace.md` gewijzigd. de plek `~/.config/devloop/` aanmaken en de hook-regel plus de weigerregels in `~/.claude/settings.json` zetten ([VERVOLG §1 en §2](VERVOLG-NA-AKKOORD.md)); het bestand met de toestemmingen voor de loop-sessie aanmaken en de sessie meegeven ([VERVOLG §2a](VERVOLG-NA-AKKOORD.md)), en het bij `integrity-check` met `--extra` laten meehashen.
3. **Live sessies (B3b, B10):** zelf draaien of de aanroeper opdracht geven; wat open is staat in de tabel van 09 §4.2.
4. **Tweede akkoord (B5)**, pas na de rest van B3a en B3b: de uitslag per test (09 §4.2), de herziene A5 (de sessie draait in de worktree) en dat A6 (Trace en Bash) zo blijft.
5. **Beschermde bestanden (B6):** de diff van `sentinel.md`, `sentinel-review` en `trace.md` controleren; en de scriptwijziging van `rebase-push` (pre-push-modus, B8b, A11) goedkeuren zodra die gebouwd en gereviewd is.
5a. **Werkmiddelen (B7, B8):** de zes scripts op `~/.config/devloop/bin/` zetten (`rebase-push` niet; wacht op B8b). Stap voor stap, met een hulpscript dat eerst alleen laat zien wat het doet: [B7-B9-PAKKET-INSTALLATIE.md](B7-B9-PAKKET-INSTALLATIE.md) §3.
6. **Plugin (B9):** de plugin `devloop` installeren: eerst proberen met `--plugin-dir`, dan blijvend; uitleg in [B7-B9-PAKKET-INSTALLATIE.md](B7-B9-PAKKET-INSTALLATIE.md) §4. Daar staat ook wanneer de wijziging van B6 bij Sentinel en Trace actief wordt (§5: Trace en Neo zijn nu niet geïnstalleerd).
7. **Run 1 (B11):** in de eerste stap (B0c) de acceptatiecriteria en de pakketlijst van F1-001 goedkeuren en toestemming geven voor de eerste restore; daarna elk akkoord op een poort (stap-modus); de PR goedkeuren en zelf mergen.
8. **Na run 1:** B12 (bijstellen of stoppen), en vóór F1-002 het verschillenrapport van Atlas-licht over het contract beoordelen (B12a, V16).
9. **Later:** de afgesloten omgeving kiezen en bouwen vóór de modus zonder jou (vraag 5, A).

## Vraag A5 (gesteld in 1.8, besloten door Carlo op 2026-12-10, herzien in 1.11 na de proef)

**Besloten (herzien, optie 2): de sessie draait in de worktree.** De hoofdsessie van een feature werkt vanuit de worktree (`<repo>-worktrees/<feature>/`). Een subagent zonder `isolation` erft die werkmap; Neo en Trace schrijven en committen dan zonder `cd` (relatief of met absolute paden in de worktree). De cwd-weigering van de hook blijft: zij bewijst juist dat de sessie in de worktree draait. `isolation: worktree` wordt voor Neo en Trace niet gebruikt (de loop maakt de worktree zelf met `worktree-lifecycle`). Verwerkt in de skill `dev-loop-orchestration` (opdracht punt 11, stap 1), 02 §3.2, 09 V22 en §3.1, BOUWPLAN, VERVOLG en CONTROLE §0s en §0p.

**Hoe het zo kwam.** Eerst besloot je optie 1 (hoofdsessie vanuit de hoofdcheckout; Neo en Trace beginnen met een aparte `cd <worktree>`, onder voorbehoud van de proef). De live proef B3a deel 1 (12 aanroepen, circa 1,16 dollar; [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md)) liet zien dat die aanname niet klopt: een subagent begint elke Bash-aanroep opnieuw in de hoofdcheckout, ook na een eigen `cd`. Daarna besliste je optie 2. De proef liet voor die opstelling zien: relatief schrijven, `git add` en `git commit` en `python3 --version > v.log` werken zonder `cd`; schrijven naar de hoofdcheckout, naar `.claude/settings.json` en `git -C <hoofdcheckout> commit` worden geweigerd; de hoofdsessie zelf wordt niet geweigerd.

**Bewezen in jouw interactieve proef (1.13):** de hoofdsessie kan halverwege met `EnterWorktree` (bestaand worktreepad buiten `.claude/`) van de hoofdcheckout naar de worktree wisselen, en een subagent erft daarna die cwd; je kunt de sessie ook zelf in de worktree starten. **Nog niet vastgesteld:** Neo en Trace met de hook actief na `EnterWorktree`, terugwisselen, en `EnterWorktree` met een nog niet bestaande worktree (de loop maakt de worktree zelf). Ook niet vastgesteld: of Claude Code een `CLAUDE.md` of `rules/` van de hoofdcheckout of van bovenliggende mappen laadt (ook jouw interactieve proef was niet te beoordelen: het model noemde niets uit `CLAUDE.md`; open naar B10 in een echte projectmap, ga uit van het ergste).

- ☐ Optie 1 (vervallen: de cwd blijft na een eigen `cd` niet bewaard)  ☒ Optie 2 (besloten): hoofdsessie in de worktree  ☐ Anders: ……

## Vraag A6 (gesteld in 1.12, besloten door Carlo op 2026-12-10: bevestiging van vraag 13)

**Vraag A6 (besloten, optie 1). Het gaat om Trace, de tester: Write en Edit mogen alleen in de testmappen en op zijn eigen testrapport, maar met Bash kan hij overal in de worktree schrijven (`echo x > src/...` omzeilt wat Write weigert). Is dat zo bedoeld?**
De proef B3a deel 2 ([B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md), Deel 2) bevestigt het: Write en Edit op `src/` zijn voor Trace geweigerd, Write in `tests/` en `src/App.Tests/` en op het eigen rapport toegestaan, en Bash `echo x > src/t2.txt` in de eigen worktree werd toegestaan. Je besloot dit al bij vraag 13 (optie 1: zo laten voor de eerste twee proefruns, want Trace schrijft tests en maakt commits en heeft Bash nodig voor testruns). Wat nieuw is: het gat is nu live gezien en niet alleen offline getest. Een formulering als "Trace schrijft alleen in de testmappen" in een document geldt dus voor Write en Edit, niet voor Bash.
**Besloten:** laat het zo en documenteer het (gedaan: 02 §3.2, 09, README van de hook). De schone-werkmapcontrole en de diffcontrole van Sentinel vangen een schrijfactie in `src/` achteraf op; een echt slot komt pas met de afgesloten omgeving (vraag 5, optie A, later). Alternatieven: Trace Bash alleen laten lezen en testruns (niet met patronen af te dwingen) of de hoofdsessie laten committen (haalt het gat niet weg).
- ☒ 1. Zo laten, gedocumenteerd (advies; bevestigt vraag 13)  ☐ 2. Trace gebruikt Bash alleen om te lezen en tests te draaien (alleen af te dwingen met de afgesloten omgeving)  ☐ Anders: ……

**Geen vraag, wel gecontroleerd:** de task-planner heeft in de hook helemaal geen Bash (ook `ls` is geweigerd). Dat klopt met het ontwerp: zijn agentdefinitie (`agents-staging/task-planner.md`) heeft alleen `Read, Grep, Glob`, en 02 §3.2 zegt dat hij geen Bash heeft.

**Ter kennisname (1.8, besluit van de maker, geen vraag aan jou):** `integrity-check` hasht een worktree van Claude Code zelf onder `<hoofdcheckout>/.claude/worktrees/<naam>` alleen op zijn instructiebronnen (zijn `.claude/`, `CLAUDE.md`, `AGENTS.md`, `CLAUDE.local.md`, `.mcp.json` op elke diepte), niet op zijn code. Redenen en alternatieven staan in 09 V22. Een bereikte hash-grens is vanaf nu een FOUT en geen stil OK. **Ook ter kennisname (1.9):** na de Sentinel-review B2c besloot Carlo te stoppen met het aanscherpen van de Bash-patroonlaag van de hook; die laag houdt gewone fouten en onhandige agents tegen, geen kwade opzet (09 §3.1, Blijvend risico). Branch protection op de remote en de weigerregels van B4 blijven de afdekking van merge en `main`.

**Overzicht**
- **Beantwoord:** vraag 1 t/m 11, de aanvulling bij vraag 8, vraag 9 (opnieuw), 12a, 12b, 13 en 14. Bij alles koos Carlo het advies, behalve vraag 7 (Impeccable: risico aanvaard); bij V22 koos hij eerst `.claude/worktrees/` (anders dan ons advies) en kwam daar in 1.7 (A4) op terug: de worktrees staan nu buiten `.claude/`, zoals ons advies was.
- **Pilotspecifiek** (A1 t/m A4, A7 t/m A13, V14 t/m V21 in 09 §10.2, de pilotplek van V22, het pilotproject en de bronbeoordeling): zie het blok "Pilot: asp-facturen" onderaan.
- **Nog open voor Carlo:** geen vragen; alleen de lijst "Wat jij nog moet doen" bovenaan (de enige plek).

**Wat een kruisje nu betekent:** ☒ is het antwoord van Carlo. Onder elke vraag staat "Daarna" met wat er gebeurt. Het doorvoeren zelf is nog **niet** gedaan en volgt de stappen in [VERVOLG-NA-AKKOORD.md](VERVOLG-NA-AKKOORD.md).

**Voor `sentinel.md`, `sentinel-review` en `trace.md` is het voorstel akkoord, maar het doorvoeren volgt pas na twee dingen:** (a) de padcontrole bestaat en de proeven ervan zijn gedaan, (b) Carlo geeft een tweede akkoord op de uitslag van die proeven, en (c) de weigerregels van vraag 7 staan in je instellingen. **Voor Atlas, Neo, Neo-licht en Neo-diep, en voor de skills van Socrates en Atlas, verandert nu niets.**

## Beschermde bestanden: één vakje per bestand

**Vraag 1. Het gaat om Sentinel, de reviewer: mag hij zijn eigen rapport als bestand schrijven in plaats van alleen in zijn antwoord?**
Nu moet de hoofdsessie (de sessie die de loop aanstuurt) zijn rapport overschrijven; jij wees dat eerder af. Daarvoor krijgt Sentinel het recht om één bestand te schrijven, op het pad dat de loop opgeeft. Dat recht zet ik pas aan als een controle bestaat die schrijven buiten dat pad weigert, en nadat de proeven daarvan zijn gedaan (de aanroeper draait ze, meldt de uitslag aan jou en jij geeft dan een tweede akkoord).
- `sentinel.md` (de agent): ☒ Ja, alles in één keer na de controle en jouw tweede akkoord (advies)  ☐ Alleen de ene regel over de automatische tests op GitHub nu doorvoeren, de rest later  ☐ Geen wijziging (de pilot blijft dan geblokkeerd)  ☐ Aanpassen: ……
- `sentinel-review` (zijn skill, het rapportformat): ☒ Ja, samen met `sentinel.md` (advies)  ☐ Geen wijziging  ☐ Aanpassen: ……
- Daarna: niets wordt nu doorgevoerd. Eerst bouwt de aanroeper de padcontrole en draait de weigertests; jij krijgt de uitslag per test en geeft dan het tweede akkoord; pas dan gaan beide bestanden in één keer door en gaat `Write` aan. Slaagt een test niet, dan blijft `Write` uit.

**Vraag 2. Het gaat om Trace, de tester: mag hij zijn eigen testrapport als bestand schrijven?**
Zijn definitie zegt "je schrijft alleen testcode"; een rapport staat daar strikt genomen tegenin. Met een kleine aanvulling mag hij één rapportbestand op het pad van de loop schrijven.
- `trace.md`: ☒ Ja, de regel aanvullen (advies)  ☐ Geen wijziging, alleen via de opdracht  ☐ Aanpassen: ……
- Daarna: de aanvulling van `trace.md` gaat pas door na dezelfde twee voorwaarden als bij Sentinel (padcontrole getest en jouw tweede akkoord).

**Vraag 3. Het gaat om Atlas en de drie bouwers (Neo, Neo-licht, Neo-diep): moet hun bestand veranderen om hun rapport te kunnen schrijven?**
Ik adviseer bij alle vier: niets wijzigen. Atlas schrijft zijn verdict in een map onder `docs/` waar hij al mag schrijven. De bouwers hebben alle rechten en schrijven hun rapport op verzoek in de opdracht.
- `atlas.md`: ☒ Geen wijziging (advies)  ☐ Eén regel toevoegen (kleinste wijziging)  ☐ Aanpassen: ……
- `neo.md`: ☒ Geen wijziging (advies)  ☐ Eén regel toevoegen  ☐ Aanpassen: ……
- `neo-licht.md`: ☒ Geen wijziging (advies)  ☐ Eén regel toevoegen  ☐ Aanpassen: ……
- `neo-diep.md`: ☒ Geen wijziging (advies)  ☐ Eén regel toevoegen  ☐ Aanpassen: ……
- Daarna: er verandert niets aan deze vier bestanden. De loop vraagt het rapport in de opdracht; voor Atlas komt het verdict onder `docs/architecture/verdicts/` (ignore-regel in de klantrepo, zie het vervolgdocument).

**Vraag 4. Het gaat om twee skills die Socrates en Atlas zelf gebruiken: mag de inhoud van mijn voorstel, zonder dat het nu wordt doorgevoerd?**
Het gaat om `vragen-en-akkoordrondes`, de skill die bepaalt hoe vragen en akkoorden lopen; hij staat in twee kopieën, één per agent. Mijn voorstel: vragen tijdens het voorbereiden van een slice gaan gebundeld naar jou via het vragenpakket; akkoorden op documenten blijven gewone vragen in de sessie. Dit verandert hun gedrag, ook al verandert hun bestand niet. Doorvoeren kan pas nadat jij de organisatiebestanden hebt aangepast.
- Kopie in de plugin van Socrates: ☒ Ja, inhoud akkoord (advies)  ☐ Niet doorvoeren  ☐ Aanpassen: ……
- Kopie in de plugin van Atlas: ☒ Ja, inhoud akkoord (advies)  ☐ Niet doorvoeren  ☐ Aanpassen: ……
- De overige skills van Socrates en Atlas die ik wil aanvullen (geen beschermde bestanden): ☒ Ja, inhoud akkoord (advies)  ☐ Niet doorvoeren  ☐ Aanpassen: ……
- Daarna: de inhoud is akkoord, **niets wordt nu doorgevoerd**; dat kan pas nadat jij de organisatiebestanden hebt aangepast.

## Veiligheid: wat een controle kan en wat niet

Alle agents draaien onder jouw gebruiker. Wie in een agent een opdracht kan uitvoeren (Bash), kan daarmee ook controle-bestanden aanpassen. Mijn controles zijn daarom **detectie** (de hoofdsessie ziet dat iets veranderde), geen slot. Een echt slot is alleen een afgesloten omgeving of een andere gebruiker. In versie 0.2 stond dit onjuist.

**Vraag 5. Het gaat om de vraag of agents echt afgesloten worden of alleen achteraf gecontroleerd: welke weg kiezen we voor de eerste twee proefruns?**
- A: de toetsers en bouwers draaien in een afgesloten omgeving (of onder een andere gebruiker), zodat ze buiten hun eigen map niets kunnen schrijven. Dat is het enige echte slot; het bestaat nog niet en is niet getest.
- B: je aanvaardt het risico en de hoofdsessie controleert achteraf: hij kijkt of instructiebestanden, instellingen en controle-scripts veranderd zijn, of de werkmap schoon is, en vergelijkt elk rapport letterlijk met wat de agent zei. Dat ziet een wijziging, voorkomt hem niet, en mist een wijziging die zichzelf binnen één stap terugdraait.
- Advies: B voor de eerste twee proefruns, A vóór de modus waarin de loop zonder jou doorloopt.
- Hoe de controle werkt: ☐ A, afgesloten omgeving  ☒ B, controle achteraf voor de eerste twee proefruns (advies)  ☒ A, afgesloten omgeving vóór de modus waarin de loop zonder jou doorloopt  ☐ Anders: ……
- Wie de controle uitvoert: de hoofdsessie draait op een eenvoudig model en kan dit verkeerd doen. ☒ Een klein script doet het (advies)  ☐ De hoofdsessie doet het zelf  ☐ Anders: ……
- Daarna: het script `integrity-check` is als concept gebouwd en getest met nagemaakte invoer (stand: BOUWPLAN.md §Stand); het is nog niet geactiveerd, en tot dan is de controle gedrag van de hoofdsessie en dat ziet minder.

**Vraag 6. Het gaat om Atlas in de loop: pakket 1 noemt hem "alleen lezen", maar zijn definitie laat schrijven toe. Welke van de twee past je aan?**
Atlas moet blijven kunnen schrijven, want Loop 1 gebruikt dat.
- ☒ De tekst in pakket 1 aanpassen: "in de loop schrijft Atlas alleen zijn verdict" (advies)  ☐ Laten zoals het is, "alleen het verdict" is dan een afspraak  ☐ De definitie van Atlas zelf aanpassen (dan maak ik eerst een apart voorstel): ……
- Daarna: alleen als wijzigingsvoorstel voor pakket 1 (08 §3); pakket 1 en `atlas.md` blijven ongewijzigd tot jij het doorvoert.

**Vraag 7. Het gaat om drie dingen die nu alleen een afspraak zijn: mag een agent mergen of naar `main` pushen, mag hij de skill Impeccable laden, en mag hij geheimen lezen?**
Een weigerregel in je instellingen kan elk van de drie blokkeren. Dat is een wijziging van je instellingenbestand, door jou of de aanroeper, en gebeurt niet zonder jouw akkoord. Regels zijn te omzeilen; echte afdekking van merge en `main` is de GitHub-instelling die dat verbiedt (zie de invulplek).
- Mergen en pushen naar `main` of `master` (en een gewone force-push) weigeren: ☒ Ja (advies)  ☐ Nee, risico aanvaarden  ☐ Anders: ……
- Impeccable (een externe ontwerpskill die al op je machine staat en zelf reageert op frontendwerk) weigeren: ☐ Ja (advies)  ☒ Nee, risico aanvaarden (anders dan mijn advies)  ☐ Anders: ……
- Lezen van `.env`-bestanden, `~/.ssh` en `~/.config/gh` weigeren voor alle agents (geheimen mogen ook niet in een rapport of in de PR-tekst): ☒ Ja (advies)  ☐ Nee  ☐ Anders: ……
- Daarna: ik schrijf de exacte regels als tekst ter beoordeling in het vervolgdocument; jij keurt ze goed of af en zet ze zelf (of via de aanroeper) in je instellingen. Voor Impeccable komt geen regel: hij mag in de pilot reageren op frontendwerk, maar staat niet op de lijst skills van een taakbrief. Het risico (hij kan een programma downloaden en een update-check doen) staat in het ontwerpdocument voor de stacks.

**Vraag 8. Het gaat om de controle die vóór elk schrijven kijkt of de agent dat bestand mag schrijven (de "hook"): waar staat hij en wanneer werkt hij?**
Een hook in een agentbestand werkt waarschijnlijk niet bij plugin-agents en zou beschermde bestanden raken; ik leg hem daarom in je instellingen. De proef B1 (2026-12-10) toonde dat een hook voor een plugin-agent en in een worktree werkt; de rest is alleen met nagemaakte invoer getest.
- Plek: ☒ In je gebruikersinstellingen, met script en regels buiten de projectmap (advies)  ☐ In de projectmap, zwakker  ☐ Anders, eerst een apart voorstel: ……
- Buiten de loop (je gewone sessies): een hook in je gebruikersinstellingen geldt overal. ☒ Zonder regelbestand weigert hij alleen schrijven door Sentinel en door de eenvoudscontrole; Atlas, Neo en Trace blijven buiten de loop ongemoeid (advies)  ☐ Hij doet alleen iets als er een regelbestand voor de loop bestaat (nadeel: een gewist regelbestand zet de controle uit)  ☐ Anders: ……
- **Aanvulling (1.2): de hook doet nu iets meer dan je goedkeurde.** Buiten de loop weigert hij voor elke agent een opdrachtregel van meer dan 4096 tekens en elk schrijven naar het hookscript of de regels. Zodra er voor een project een regelbestand van een actieve feature bestaat, weigert hij Neo, Neo-licht, Neo-diep, Trace en de planner te schrijven buiten hun werkmap, ook in andere projecten. Daarom moet het regelbestand van een afgeronde feature worden opgeruimd; dat werkmiddel bestaat nog niet (zie BOUWPLAN): tot dan doet de hoofdsessie het met de hand, het werkmiddel komt later. ☒ Akkoord (advies)  ☐ Alleen binnen de loop  ☐ Anders: ……
- Daarna: de hook is als concept gebouwd en getest (stand: BOUWPLAN §Stand); hij wordt pas geactiveerd na jouw akkoord op de uitslag.

**Vraag 9. Het gaat om de omgeving waarin Sentinel zijn tests draait en waarin een nieuwe werkmap zijn afhankelijkheden krijgt: wat wordt toegestaan?**
- Sentinel mag volgens zijn skill tests en scans draaien, maar zijn definitie verbiedt code uit een PR uit te voeren met toegang tot je geheimen, en in jouw sessie zijn die er. Zonder keuze is zijn toets steeds "niet uitgevoerd" en moet jij beslissen. ☒ Sentinel gebruikt de uitslag van de testrun van de loop (het werkmiddel `gate-runner`) en draait zelf geen projectcode (advies)  ☐ Een omgeving zonder geheimen voor de toetsers  ☐ Eerst een apart voorstel om zijn regel te wijzigen
- Een nieuwe werkmap heeft pakketten nodig (`npm ci`, `dotnet restore`). Daarbij kunnen installatiescripts van pakketten draaien, dus code van buiten met jouw rechten. Je koos eerst: ☐ Alleen een script van de loop installeert, vanuit een vastgezet pakketoverzicht  ☐ Een agent mag het zelf  ☐ Jij doet het met de hand per feature. **Dat bleek anders uit te pakken (1.2), en je koos opnieuw:** het gebouwde `worktree-lifecycle` installeert nooit zelf; het geeft een lijst commando's en geeft die alleen bij een pakketoverzicht (lockfile). ☒ De hoofdsessie voert die lijst uit, met `--ignore-scripts` waar dat bestaat, na jouw toestemming; geen agent installeert zelf (advies)  ☐ Een script installeert zelf (nog te bouwen)  ☐ Jij doet het met de hand. Eerlijk over F1-001: dat heeft geen lockfile, dus er komt geen lijst; `dotnet restore` loopt dan impliciet mee in build en test, en kent geen `--ignore-scripts`. Besloten: een NuGet-lockfile aan de solution toevoegen (door jou of als eerste stap van F1-001) en daarna met `--locked-mode` herstellen. ☒ Akkoord  ☐ Zonder lockfile starten, risico aanvaard
- Installatiescripts van pakketten uitzetten bij die installatie (`--ignore-scripts`): ☒ Ja, behalve waar een project ze nodig heeft (advies)  ☐ Nee  ☐ Anders: ……
- Secret-scan en dekking: de `gate-runner` doet alleen build met waarschuwingen als fout, format en tests; een secret-scan, de dekking en lint zijn niet gebouwd. In run 1: ☒ De hoofdsessie draait `gitleaks` en de dekking als aparte stap en geeft de uitslag aan Sentinel, die ze overneemt zonder herreview (advies)  ☐ Je accepteert "niet gemeten" in run 1
- Daarna: dit komt in de opdracht van de loop en in het script voor nieuwe werkmappen; er verandert geen beschermd bestand.

**Vraag 10. Het gaat om de skills van buiten die de bestaande agents al noemen, en om de lijst skills die de loop in de pilot mag gebruiken: akkoord?**
Ik heb de 21 externe skills niet gelezen of beoordeeld en niets gekopieerd. De lijst voor de pilot is dicht (vijftien skills, zonder Impeccable) en staat in de bijlage.
- ☒ Ja, de externe skills blijven zoals de agents ze noemen en de lijst van de bijlage geldt (advies)  ☐ Anders: ……
- Daarna: de lijst van vijftien skills geldt voor de taakbrieven; er wordt niets gekopieerd of geïnstalleerd.

**Vraag 11. Het gaat om de rest: eenendertig eigen keuzes van mij (P2-1 tot en met P2-31) (regels voor rondes, oordelen, bewaren, modellen en bediening) en vier punten die nog uitstel of open zijn (U1 tot en met U3, U7; U4 tot en met U6 zijn besloten): hoe wil je ze doorlopen?**
Geen besluit van jou dekt deze keuzes. Ze staan met mijn advies in de bijlage. Voorbeelden: een eenvoudscontrole die "schrappen" meldt blokkeert de taak; het testplan krijgt maximaal twee rondes; de runs van de pilot (pilot: eerst F1-001, dan F1-002, dan F1-003). Jouw antwoord was een algemeen "advies volgen"; je hebt de punten niet apart bekeken.
- ☒ Ik volg het advies bij alles (advies)  ☐ Ik loop de bijlage langs en kruis daar af  ☐ Ik volg het advies, behalve: ……
- Daarna: alle eigen keuzes van mij (P2-1 t/m P2-31) gelden als akkoord, behalve P2-5 (pilot: het pilotproject), dat deels nog open is (Next.js-versie). De punten U1 tot en met U3 en U7 blijven uitstel of open, U4 tot en met U6 zijn besloten; wat "advies volgen" per punt betekent staat in bijlage D (kolom "Gevolg van het advies").

## Nieuw in 1.2, beantwoord voor 1.3: punten die raken wat je eerder goedkeurde

De scripts zijn na twee reviews door Sentinel hersteld (stand: BOUWPLAN §Stand). Er is niets geactiveerd. Technische uitleg (waarom, wat niet gedekt is) staat in de [bijlage](GOEDKEURING-PAKKET-2-bijlage.md), onderdeel H.

**Vraag 12a. Het gaat om de sessie die de loop aanstuurt (de hoofdsessie): mag de controle haar nog weigeren om buiten haar eigen lijst te schrijven?**
Weigeren blokkeerde gewoon werk. In het herstelde concept staat bij zo'n schrijfactie alleen een waarschuwing in het logboek van de controle; dat logboek leest niemand vanzelf.
- ☒ Alleen loggen, niet weigeren (advies)  ☐ Blijven weigeren (strenger, blokkeert gewoon werk)  ☐ Anders: ……

**Vraag 12b. Het gaat om de instructiebestanden (`CLAUDE.md`, `AGENTS.md`, `CLAUDE.local.md`, `.mcp.json`): mogen Neo en Trace die nog schrijven?**
Met die bestanden kan een bouwer de instructies van de toetsers wijzigen. Het concept verbiedt dat voor Neo en Trace, op elke diepte, en de omgevingscontrole kijkt er ook naar.
- ☒ Verbieden (advies)  ☐ Toestaan  ☐ Anders: ……

**Vraag 13. Het gaat om Trace, de tester: mag hij via de opdrachtregel overal in de werkmap schrijven, ook buiten de testmappen?**
Trace schrijft tests en maakt commits, dus hij mag schrijven in de opdrachtregel; alleen beschermde plekken en herkende verboden vormen worden geweigerd. Dat past niet bij "Trace schrijft alleen tests" en wijkt af van Sentinel.
- ☒ 1. Zo laten voor de eerste twee proefruns, later strenger met een afgesloten omgeving (advies; de schone-werkmapcontrole en de diffcontrole van Sentinel vangen het op)  ☐ 2. Trace gebruikt de opdrachtregel alleen om te lezen en tests te draaien (niet met patronen af te dwingen, alleen met een afgesloten omgeving; advies pas samen met vraag 5, A)  ☐ 3. Trace commit niet, de hoofdsessie doet dat (haalt het risico niet weg: schrijven in `src/` blijft mogelijk)  ☐ Anders: ……
- Daarna: Trace behoudt zijn Bash-schrijfrecht in de eerste twee proefruns; de afgesloten omgeving van vraag 5, A volgt vóór de modus zonder jou. `trace.md` verandert hierdoor niet; de aanvulling van vraag 2 volgt na het tweede akkoord.

**Vraag 14. Het gaat om twee kleine instellingen bij het activeren.**
- Waar staan het hookscript en de regelbestanden? ☒ `~/.config/devloop/` (advies; buiten de projectmap en buiten `~/.claude`)  ☐ `~/.claude/devloop/`  ☐ Anders: ……  (De scripts nemen de plek als instelling; dit is dus een keuze bij het activeren.)
- Mag de hook het exacte rapportbestand van Sentinel zelf toestaan (de optie `--allow-rapport`)? ☒ Ja, exact het rapportpad (advies; zonder dit kan elke rapport-Write een toestemmingsvraag geven, of dat zo is, is niet vastgesteld)  ☐ Nee, elke Write krijgt de gewone toestemmingsvraag  ☐ Anders: ……

## Wat niet getest is en wat openblijft
De stand van de bouw, de tests en de reviews staat op één plek: [BOUWPLAN.md §Stand](BOUWPLAN.md#stand). Wat live is gedaan en wat nog open staat: [BOUWPLAN.md §Stand](BOUWPLAN.md#stand) en de tabel in 09 §4.2; het tweede akkoord (B5) komt pas daarna. Wat niet getest is en wat de scripts niet dekken staat in de [bijlage](GOEDKEURING-PAKKET-2-bijlage.md) (onderdelen F en G). Wat er nog nodig is vóór de pilot staat in [09 §3](09-pilot-en-bediening.md#3-wat-nodig-is-voordat-de-pilot-kan-starten).

## Pilot: asp-facturen

Wat hieronder staat geldt voor het pilotproject asp-facturen (F1-001, .NET 10 en Next.js, de worktreeplek, `AGENTS.md`, de ignore-acties). De loop zelf is niet aan dit project of aan .NET gebonden; zie de algemene regels hierboven en 09 §3.1.

### Vragen A1 t/m A4 (gesteld in 1.6, beantwoord door Carlo in 1.7)

Carlo koos bij A1, A2 en A3 het voorstel (advies) en bij A4 optie (3): de worktrees buiten `.claude/`. Verwerkt in 1.7 (CONTROLE-PAKKET-2.md §0x).

**Vraag A1 (besloten, 1.7). Het gaat om F1-001: wie levert de lijst met testpakketten (met versies) en wie maakt de NuGet-lockfile, en in welke volgorde?**
Nu staat verspreid dat jij de lockfile toevoegt, dat het "jij of de eerste stap van F1-001" is, dat de hoofdsessie installeert en dat de bouwer niets installeert; de solution bestaat bovendien nog niet. De planner kan geen versies opzoeken en heeft een stopregel "nieuwe dependency = planwijziging". Voorstel: (1) de hoofdsessie levert de lijst met versies in het uittreksel en de planner neemt hem letterlijk over (uitzondering op de stopregel, alleen voor pakketten op jouw goedgekeurde lijst); (2) jij keurt AC en lijst goed bij de Ready-poort van de eerste "next" (B0c); (3) Neo maakt de solution en de projecten met precies die pakketten; (4) de eerste restore, die de lockfile maakt, is een eigen stap van F1-001 die de hoofdsessie met jouw toestemming draait (die eerste restore draait niet gelockt: het vertrouwen zit in jouw goedgekeurde lijst); (5) daarna `--locked-mode`.
- ☒ Voorstel hierboven (advies)  ☐ Jij voegt de lockfile zelf toe zodra `api/` bestaat, vóór de bouw  ☐ Anders: ……

**Vraag A2 (besloten, 1.7). Het gaat om `AGENTS.md` van asp-facturen: wie schrijft het tekstvoorstel en hoe gaan we om met de regel dat alleen de gebruiker of zijn bouwsessie taakbestanden verplaatst?**
Je liet toe (V14) dat de beperking "alleen documenten" wordt opgeheven, en (V18) dat de hoofdsessie taakbestanden van `todo/` naar `in-progress` verplaatst. De projectregel noemt de hoofdsessie niet, en 02 zegt dat de hoofdsessie pas verplaatst zodra `backlog-regie` en `organisatie/` dat dragen. Voorstel: de maker van pakket 2 schrijft het tekstvoorstel als stap in B0, met beide wijzigingen; jij voert het door. Tot je dat hebt gedaan gaat de projectregel voor en verhuist jij de bestanden. De regel in `organisatie/` (pakket 1, V10) blijft ongewijzigd.
- ☒ Voorstel hierboven (advies)  ☐ Het voorstel past alleen V14 aan; jij verhuist de bestanden gedurende de hele pilot  ☐ Anders: ……
- Daarna: het voorstel staat in [VOORSTEL-AGENTS-MD-ASP-FACTUREN.md](VOORSTEL-AGENTS-MD-ASP-FACTUREN.md); `AGENTS.md` is niet aangeraakt. Tot jij het doorvoert verhuis jij de taakbestanden zelf.

**Vraag A3 (besloten, 1.7). Het gaat om de poort voor run 1: mag test (r) (UI-gates) eruit, en hoe testen we Sentinel-Write live voordat `sentinel.md` verandert?**
Test (r) hoort bij `ui-gates` (L1) en F1-001 heeft geen UI. De live tests zijn nu één blok vóór en ná de weigerregels. Voorstel: (r) valt niet in de poort voor run 1; B3 wordt twee delen (B3a vóór de weigerregels: (a) t/m (q), de V22-proef en Sentinel-Write via een proefagent in een proefmap met een proefregelbestand, zoals B1; B3b ná B4: de deny-regels). De echte `sentinel.md` blijft tot B6 onaangeroerd. Niet vastgesteld: of een proefagent de volledige naam `sentinel:sentinel` kan dragen; de hook beslist op `agent_type` en de regels.
- ☒ Voorstel hierboven (advies)  ☐ (r) blijft in de poort  ☐ Anders: ……

**Vraag A4 (besloten, 1.7). Het gaat om V22 (worktrees binnen `.claude/worktrees/`): Sentinel vond dat de uitzondering te ruim was; wat doen we met het blijvende risico?**
De review van de V22-wijziging gaf besluit OPMERKINGEN, geen P0 of P1, vijf bevindingen (F1 t/m F5). Ik heb de code aangescherpt (de uitzondering geldt nu alleen voor eenvoudige commando's zonder aanhalingstekens, `$`, `cd` of `..`; de hoofdcheckout is weer padgrens; `..` in een schrijfvorm en bestanden met meerdere harde links worden geweigerd; `.claude` wordt ook zonder slash herkend; `integrity-check` slaat alleen door git geregistreerde worktrees over). Wat blijft: de V22-plek maakt de Bash-controle structureel zwakker (de hoofdcheckout en `../../` liggen in of naast `.claude/`), een pad dat pas tijdens het commando ontstaat blijft een gat, Neo en Trace moeten relatieve paden gebruiken, en een geregistreerde andere worktree valt buiten de hash. Onbekend: of Claude Code in een worktree een `CLAUDE.md` of `rules/` uit de bovenliggende `.claude/` laadt (live proef in B3a). Opties: (1) de aangescherpte code houden en het risico in de documenten eerlijk laten staan (advies, met een nieuwe Sentinel-review B2b vóór activeren); (2) de uitzondering zo laten en alleen het risico opschrijven; (3) de worktrees toch buiten `.claude/` zetten (ons eerste advies): F2, F3 en F4 verdwijnen dan grotendeels en de uitzondering is niet nodig, de plek is een parameter van `worktree-lifecycle`. Ook jouw keuze: welke mappen onder `worktrees/` buiten de hash mogen; voorstel (nu gebouwd): alleen worktrees die `git worktree list` meldt en waarvan de naam niet met een punt begint.
- ☐ (1) houden en risico eerlijk noemen (advies)  ☐ (2) zo laten  ☒ (3) toch buiten `.claude/`  ☐ Anders: ……
- Daarna: je eerdere V22-keuze (binnen `.claude/worktrees/`) vervalt. Plek: zie 09 §10.3 (door jou bevestigd, 2026-12-10). De uitzondering is uit `hook.py` en `integrity-check.py` gehaald; de ignore-regel voor `.claude/worktrees` is niet meer nodig (die voor `docs/architecture/verdicts/` blijft). Niet getest in Claude Code: de proef (s) in B3a.


### Vragen A7 t/m A10 (pilot asp-facturen; gesteld in 1.14 uit het V21-onderzoek, alle vier besloten door Carlo op 2026-12-10: het advies)

Bron: [V21-UITKOMST.md](V21-UITKOMST.md) (onderzoek, alleen lezen: de hoofdcheckout van asp-facturen is gelezen, niets is uitgevoerd of gewijzigd) en 09 §10.6. Al besloten door jou op 2026-12-10: de branch van de loop heet `task/<nummer>-<naam>`, de basisbranch en het doel van de draft-PR is `slice_1`, en de loop rebaset niet meer na de eerste push (eerst lokaal rebasen, dan pushen, daarna alleen gewone commits).

**Vraag A7 (besloten, optie 1). Het gaat om de naam van de feature-branch van F1-001: de push-hook van het project laat alleen `task/` gevolgd door cijfers toe, dus `task/f1-001-api-solution-modules` wordt geweigerd. Welke vorm krijgt het nummer?**
`guard-git-push.sh` (en de allowlist in `.claude/settings.json`) staan alleen `git push [-u] origin task/<cijfers>-<naam>` of `sprint/<cijfers>[a-z]-<naam>` toe, met kleine letters, cijfers en koppeltekens in de naam. Het nummer van F1-001 is geen getal. Voorstel (advies): `task/1001-api-solution-modules`: slice en taaknummer aan elkaar (F1-001 wordt 1001; F1-002 wordt 1002; F2-001 wordt 2001), zodat de hook en de settings niet gewijzigd hoeven te worden; het past bij het bestaande patroon (`task/110-solution-skelet`). Nadeel: een afspraak die nergens staat, tot ze in `AGENTS.md` komt (het voorstel is aangevuld). Alternatief: de hook en de settings aanpassen zodat `task/f1-001-...` mag (dat is een wijziging van `.claude/hooks/*.sh` en `settings.json`, met jouw akkoord en door jou; de loop raakt die bestanden niet aan).
- ☒ 1. `task/1001-<naam>` (advies)  ☐ 2. De hook en de settings aanpassen (door Carlo)  ☐ Anders: ……

**Vraag A8 (besloten, optie 1). Het gaat om de toestemmingen van de sessie die de loop draait in asp-facturen: de allowlist van het project laat `git checkout`, `git worktree add`, `git rebase`, `git fetch`, `npm` en `docker` niet toe, dus een sessie die niet interactief draait strandt daarop. Hoe krijgt de loop-sessie die rechten?**
Toegestaan zijn nu o.a. `git commit`, `git push (-u) origin task/*`, `gh pr create --draft`, `git mv docs/backlog/*` en `dotnet restore/build/test/format`. De deny-regels `Bash(*WT2*)` en `Bash(*WT3*)` raken ook feature-namen met die tekens (de loop kiest namen zonder). **Besloten, uitgewerkt in [VERVOLG §2a](VERVOLG-NA-AKKOORD.md) als concrete lijst (project en zijn deny-regels en hooks blijven gelden):** geef de loop-sessie de extra commando's in je eigen instellingen (een apart bestand buiten het project, dat jij de sessie meegeeft; `.claude/settings.local.json` valt af: het is persoonlijk en zit niet in een worktree), alleen wat nodig is (`git worktree add/list`, `git fetch`, `git rebase` vóór de eerste push, `git status`), zodat het getrackte `.claude/settings.json` van het project niet verandert; de worktree-sessie start dan in de worktree met die rechten. Alternatief: de project-allowlist uitbreiden (een ask-regel op `.claude/settings.json`, jouw wijziging). Dit is een instelling zetten en dus aan jou.
- ☒ 1. Eigen instellingen buiten het getrackte project-bestand (advies)  ☐ 2. De allowlist van het project uitbreiden  ☐ Anders: ……

**Vraag A9 (besloten, optie 1). Het gaat om de controles (gates) in run 1: de opmaakhook van het project doet voor `api/` niets en de CI draait niet op een draft-PR. Wat tellen we in run 1 als bewijs?**
(1) `post-dotnet-format.sh` reageert alleen op `*/dotnet/*.cs`; het plan gebruikt `api/`. Voorstel: de loop draait `dotnet format api --verify-no-changes` zelf als gate. (2) De secret-scan van vraag 9 (de hoofdsessie draait gitleaks) kan hetzelfde `.claude/hooks/gitleaks.toml` gebruiken als de commit-hook van het project; de CI scant zonder die config. (3) De verzamelcheck `CI` draait niet op draft-PR's, alleen na goedkeuring van de PR, bij push naar `master` of handmatig: "ready alleen met groene CI" kan dus pas na jouw goedkeuring. Ook ontbreken de contractcontrole (`oasdiff`) en de licentiecontrole tot F1-005. Voorstel (advies): in run 1 zijn de lokale gates (build met waarschuwingen als fout, tests met een test per AC, `dotnet format`, gitleaks met het toml van het project) het bewijs; de loop meldt bij de draft-PR "CI niet gedraaid (draft)"; de loop zet de PR op ready voor review (zie vraag A12), jij keurt goed, waarna de CI loopt; de contractcontrole voor F1-001 is niet van toepassing (geen endpoint) en de licentiecontrole ontbreekt tot F1-005. **Besloten, verwerkt in 1.15:** `pr-lifecycle` regel 5 is aangepast (ready voor review = lokale gates groen; de project-CI volgt na jouw goedkeuring; staging en plugin-kopie gelijk).
- ☒ 1. Zo (advies)  ☐ 2. Eerst de project-hooks of de CI aanpassen (door Carlo)  ☐ Anders: ……

**Vraag A10 (besloten, optie 1). Het gaat om `.devloop/` en `docs/architecture/verdicts/`: die staan nergens in `.gitignore` of `.git/info/exclude` van asp-facturen. Waar zetten we de ignore-regels?**
Zonder regel verschijnen ze als ongetrackt in `git status`, scant `guard-git-commit.sh` ze mee (ongetrackte bestanden) en kan `git add -A` ze meenemen. **Besloten (jouw actie, de loop raakt het project niet aan):** `.git/info/exclude` van de hoofdcheckout (geen commit nodig, geldt voor alle worktrees van die repo, en `**/.claude/worktrees/` staat daar al); alleen als je ze ook voor andere clones wilt, `.gitignore` (een commit op `slice_1`). Het is jouw actie; de loop raakt het project niet aan. `.claude/worktrees` hoeft er niet meer in.
- ☒ 1. `.git/info/exclude` (advies)  ☐ 2. `.gitignore`  ☐ Anders: ……

### Vragen A11 t/m A13 (pilot asp-facturen; gesteld in 1.16 uit de onafhankelijke controle van 1.15, alle drie besloten door Carlo op 2026-12-10: het voorstel)

**Vraag A11 (besloten, 2026-12-10). Het gaat om de eerste push van de feature en hoe de branch daarna bij blijft met `slice_1`: wanneer pusht de loop voor het eerst, en wat gebeurt er als `slice_1` intussen verder gaat?**
Je besloot al: eerst lokaal rebasen, dan pushen, daarna alleen gewone commits (de project-hook blokkeert `--force-with-lease`). Wat niet vastligt: de draft-PR volgt na de eerste goedgekeurde taak, maar in de stappen van de skill stond de rebase pas ná de feature-review, dus die kon dan nooit meer; en bij meerdere taken kan de branch niet meer bijtrekken met `slice_1`. Ook past het script `rebase-push` niet bij zo'n project (het pusht altijd met `--force-with-lease`).
**Besloten (Carlo, 2026-12-10): het voorstel. De eerste push is direct na de eerste goedgekeurde taak; vlak ervoor haalt de loop `origin/slice_1` op en rebaset lokaal; daarna alleen gewone commits en gewone pushes (geen rebase, geen force). Bijtrekken met `slice_1` kan later alleen via een merge of een besluit van Carlo; de loop meldt dat `slice_1` verder is. `rebase-push` krijgt een pre-push-modus (stap B8b, scriptwijziging met agent als bouwer, Sentinel als reviewer en Carlo's akkoord); tot dan doet de hoofdsessie rebase en push met de hand (`pr-lifecycle` regel 4) en hoort `rebase-push` niet bij de minimale route voor run 1.**
- ☒ 1. Zo (advies)  ☐ 2. De eerste push aan het einde van de feature  ☐ Anders: ……

**Vraag A12 (besloten, 2026-12-10). Het gaat om wie de pull request op "ready for review" zet: de loop of jij?**
**Besloten (Carlo, 2026-12-10): het voorstel. De loop zet de draft-PR op ready zodra de lokale gates groen zijn (build met waarschuwingen als fout, tests, `dotnet format`, gitleaks met het project-toml, dekking minstens 80 procent op gewijzigde regels) en feature-review en Atlas-toets goed zijn; Carlo keurt de PR goed en merget (GOV-42). `gh pr ready` en `gh pr edit` staan in de toestemmingslijst (VERVOLG §2a) en de dekking in de gatelijst van `pr-lifecycle` regel 5. Beide `gh`-toestemmingen zijn nog niet getest (B10).**
- ☒ 1. De loop zet op ready (advies)  ☐ 2. Jij zet op ready  ☐ Anders: ……

**Vraag A13 (besloten, 2026-12-10). Het gaat om het verplaatsen van het taakbestand (`todo/` naar `in-progress/` naar `done/`) nu de sessie in de worktree draait: wie doet dat?**
**Besloten (Carlo, 2026-12-10): het voorstel. Neo verplaatst het taakbestand met `git mv` als onderdeel van zijn commit; de hoofdsessie verplaatst niets zelf. Exacte momenten: `todo/` naar `in-progress/` in de eerste commit van de taak (na Carlo's goedkeuring van AC en pakketlijst bij B0c); `in-progress/` naar `done/` in de afrondende commit van de feature, nadat de hoofdsessie meldt dat Carlo de taak heeft goedgekeurd en vóór de PR op ready gaat (het bestand reist dus mee in de PR en staat bij de merge al in `done/`; **door Carlo besloten op 2026-12-11** als afwijking van "na de merge" in PRP-226/besluit 32 en 36b van het model; het wijzigingsvoorstel voor het model staat in VERVOLG §3 (WV-A13)). Nog niet getest: of de padhook en de project-allow `git mv docs/backlog/...` door Neo in de worktree doorlaten (B3b of B10; zie 09 §10).**
- ☒ 1. Neo verplaatst bij de commit (advies)  ☐ 2. Jij verplaatst het  ☐ Anders: ……

### Besloten of voldaan op 2026-12-10 (pilotvoorwaarden, 09 §10)
  - V14: de beperking "alleen documenten" in `AGENTS.md` van asp-facturen mag worden opgeheven; de loop schrijft een tekstvoorstel, Carlo voert het zelf door, de loop raakt het bestand niet aan;
  - V17: .NET 10 is aanwezig (`dotnet --list-sdks`: 10.0.404, alleen lezend gecontroleerd);
  - V20: de planner stelt acceptatiecriteria voor F1-001 voor uit NFR-036, NFR-037 en ADR-0001; Carlo keurt ze goed vóór de bouw van run 1;
  - V15: de taakbrief noemt de testpakketten met versie, Carlo keurt de lijst goed vóór de bouw, daarna installeert de hoofdsessie ze (na toestemming, `--ignore-scripts` waar mogelijk, lockfile); eigenaar van de lijst en volgorde van de lockfile: besloten bij A1 (de hoofdsessie levert de lijst, de planner neemt hem over, Neo maakt de projecten, de hoofdsessie draait de eerste restore met toestemming, daarna `--locked-mode`);
  - V16: vóór F1-002 vergelijkt Atlas-licht het contract met de leesbare versie en de keten en meldt verschillen, Carlo besluit (niet nodig voor F1-001);
  - V18 en V19: akkoord (Ready = in `todo/` en de keten zegt goedgekeurd; de hoofdsessie mag taakbestanden van `todo/` naar `in-progress` verplaatsen (besluit 32), tekstvoorstel voor `AGENTS.md` (A2): [VOORSTEL-AGENTS-MD-ASP-FACTUREN.md](VOORSTEL-AGENTS-MD-ASP-FACTUREN.md); de definition of done geldt volledig, met vooraf lezen van `AGENTS.md`, `conventies.md` en `CONSTRAINTS.md`, niet van `docs/archive/`);
  - V21: beantwoord door het onderzoek (alleen lezen, 1.14): geen git-hooks in het project, `--no-verify` is neutraal; de branch is `task/<nummer>-<naam>` (vorm: A7), basis en doel van de draft-PR `slice_1`, geen rebase na de eerste push (09 §10.6);
  - V22: de worktrees staan **buiten `.claude/`** en buiten de repo-map (A4, 1.7; plek: 09 §10.3, door jou bevestigd); de eerdere keuze voor `.claude/worktrees/` en de uitzondering in hook en `integrity-check` zijn vervallen; offline getest, niet geactiveerd, niet in Claude Code geprobeerd (09 V22).

### Nog open voor Carlo (pilot)

Zie "Wat jij nog moet doen" bovenaan; daar staat de enige lijst. Niet vast te stellen (ook niet door het V21-onderzoek): branch protection en required checks op GitHub (V8).

### Invullen: het pilotproject (deels beantwoord op 2026-12-10)
Beantwoord door Carlo; wat hij zegt over GitHub heb ik **niet geverifieerd**. De stackskills blijven skeletten tot de open punten zijn ingevuld en een aparte opdracht de bronnen leest.
- Project en repo: ☒ één repo  ☐ twee. Project: ☒ `/home/carlo/Development/docker/asp-facturen` (repo "Factuurverstuurd").
- .NET-versie: ☒ 10 (volgens het plan: .NET 10 solution in `api/`; op `slice_1` bestaan `api/`, `app/`, `deploy/compose.*` en `scripts/dev/` nog niet). De SDK op je machine: 10.0.404 (lezend gecontroleerd, V17)   Next.js-versie: **OPEN** (de applicatiefrontend bestaat nog niet; `marketing/` is read-only en gebruikt next ^16.4.6)   Dotnet-plugins: ☒ geen gevonden in `.claude/`
- Design system aanwezig en goedgekeurd? ☒ ja ☐ nee. Daarna: het design system wordt gebruikt voor de UI-taak F1-003 (een latere run; run 1 heeft geen UI) en is door ons niet gecontroleerd
- Staat op GitHub de instelling aan die direct pushen naar `main` verbiedt, en een aparte gebruiker voor agents zonder merge-rechten? ☒ ja ☐ nee ☐ weet niet. Beide staan volgens Carlo aan; **niet door ons geverifieerd**
- Een Ready-feature met goedgekeurd werkpakket en contract: ☒ **F1-001** (`docs/backlog/todo/F1-001-api-solution-modules.md`; werkpakket WP-F1-1 in `docs/architecture/implementation-plans/f1-project-ci-omgevingen.md`). `docs/archive/` wordt niet gelezen.
- Mag ik de bronnen van de stackskills lezen om de skeletten af te maken? ☒ ja (alleen lezen: niets installeren of uitvoeren) ☐ nee. **Nog niet gedaan:** de bronnen worden pas gelezen en de skeletten pas afgemaakt na een aparte opdracht

### Besluiten over de bronbeoordeling (Carlo, 2026-12-10; [BRONNEN-STACKSKILLS.md](BRONNEN-STACKSKILLS.md) §5)
1. ☒ Pilotproject is asp-facturen (zie boven). **Correctie (0.8):** in 0.6 en 0.7 stond dat .NET 10 op de branch `task/110-solution-skelet` het skelet voor de pilot was. Dat klopt niet: die branch is een oud WEB-110-skelet ("DCD v7", `dotnet/` met `App.slnx`, `src/Api` en `src/Modules/...` met de modules Api, Audit, Billing, Home, gesplitst in `*.Contracts` en `Internal`; 15 commits die niet op `slice_1` zitten, merge-base b851031f) uit de oude architectuur, en niet het skelet van de goedgekeurde backlog (`Fv.Api`, `Fv.Modules` met `Public` en `Internal`). Het skelet wordt nieuw gebouwd op `slice_1` volgens het implementatieplan; de oude branch blijft ongemoeid. De .NET-versie voor de pilot blijft 10 (plan: .NET 10 solution in `api/`), maar de bron is het plan en de ADR's, niet die branch.
   Eerste pilottaak: F1-001, met daarna F1-002 en F1-003 in latere runs; de omschrijving staat op één plek, in 09 §10.4. Versies in `stack-nextjs` blijven plaatshouders; `stack-dotnet` kan op .NET 10; dat invullen is een aparte opdracht.
2. ☒ De Next.js-optimalisatieskills en de dotnet-test-skills komen niet in de pilot.
3. ☒ `agentRules: false` in het Next.js-project: **voorstel** voor Carlo's projectbestand (niet uitgevoerd; er is nog geen Next.js-app).
4. ☒ Verder lezen van de dotnet-test-bronnen is niet nodig.
5. ☒ De .NET-regels (een `.http`-bestand per endpoint, een interface per service, `TypedResults`) gaan als **voorstel** aan Atlas voor het conventiebestand van het project; het is zijn eigen document, niet zijn agentbestand.
6. ☒ De UI-gates schrijven `--isolated` voor en verbieden verbinden met je eigen browser (`--autoConnect`).
**Dit wijkt af van mijn eerdere pilotplan** ("run 1 bevat een UI-taak"): run 1 is nu F1-001 (alleen backend); de UI-taak komt met F1-003 later. Voorwaarden V14 t/m V21 in 09 §10.2 (V1 t/m V13 en V22 in 09 §3; de vragen A1 t/m A4 staan in dit blok): de stand per voorwaarde staat daar en in het overzicht bovenaan; niets daarvan is door ons uitgevoerd.
Daarna: niets is doorgevoerd; 07 en 09 en het vervolgdocument beschrijven het. Het pilotplan leest `docs/archive/` van asp-facturen niet.

**Eerlijk over de bronnenverkenning:** daarbij zijn per ongeluk de mapnaam `docs/archive/.../dotnet-transition` en de mapnamen onder `.claude/worktrees` van asp-facturen opgesomd (geen inhoud gelezen), terwijl de `AGENTS.md` van dat project `docs/archive/` niet te lezen verbiedt.
