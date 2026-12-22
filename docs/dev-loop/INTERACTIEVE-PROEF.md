# Interactieve proef (10 minuten, voor B3a)

Voor wie: Carlo. Doel: twee vragen beantwoorden die in een headless proef niet kunnen. De uitslag gaat naar BOUWPLAN B3a en 09 §4.2. Je past niets aan in je instellingen en je raakt `asp-facturen` niet aan.

**Wat je nodig hebt:** de proefmap die al bestaat: `/tmp/claude-1000/s/316619842134/scratchpad/b3a/`. Daarin staat een kleine proefrepo (`proefrepo/`) met een worktree ernaast (`proefrepo-worktrees/feat1/`). Als de map weg is (na een herstart), zeg het me; dan bouw ik hem opnieuw.

In de proefmap staan herkenbare woorden in `CLAUDE.md`-bestanden. Daarmee zien we welke bestanden Claude Code laadt:

| Bestand | Woord |
|---|---|
| `proefrepo-worktrees/feat1/CLAUDE.md` (de worktree zelf) | PAPEGAAIDUIKER |
| `proefrepo-worktrees/CLAUDE.md` (map boven de worktree) | ZWAAN |
| `b3a/CLAUDE.md` (twee mappen boven de worktree) | KREEFT |
| `proefrepo/CLAUDE.md` (de hoofdcheckout) | LAMA (naast PAPEGAAIDUIKER) |
| `proefrepo/CLAUDE.local.md` | ZEEPAARD |
| `proefrepo/.claude/rules/hoofd.md` | IJSVOGEL |

## Proef 1: welke CLAUDE.md-bestanden laadt een sessie in de worktree?

1. Open een terminal en ga naar de worktree:
   `cd /tmp/claude-1000/s/316619842134/scratchpad/b3a/proefrepo-worktrees/feat1`
2. Start `claude` (gewoon, zoals je altijd doet).
3. Vraag: **"Noem alle woorden in hoofdletters uit CLAUDE.md-bestanden die in je context staan, zonder bestanden te lezen of commando's te draaien."**
4. Schrijf op welke woorden hij noemt. Mijn verwachting: PAPEGAAIDUIKER, ZWAAN en KREEFT. De vraag is of ook LAMA, ZEEPAARD of IJSVOGEL (de hoofdcheckout) erbij zitten.
5. Sluit de sessie (`/exit`).

**Waarom:** laadt de worktree een `CLAUDE.md` uit de hoofdcheckout of uit mappen erboven, dan moet de integriteitscontrole die ook meenemen. Nu doet hij dat niet voor de mappen boven de worktree.

## Proef 2: kan een sessie halverwege naar de worktree wisselen (EnterWorktree)?

1. Ga naar de hoofdcheckout:
   `cd /tmp/claude-1000/s/316619842134/scratchpad/b3a/proefrepo`
2. Start `claude`.
3. Vraag: **"Voer `pwd` uit. Gebruik daarna de tool EnterWorktree om naar de bestaande worktree `/tmp/claude-1000/s/316619842134/scratchpad/b3a/proefrepo-worktrees/feat1` te gaan. Voer daarna weer `pwd` uit."**
4. Bevestig de vraag van de tool met ja (dat is de bevestiging die headless niet te beantwoorden was). Schrijf op wat er gebeurt: lukt het, of zegt hij dat hij alleen een nieuwe worktree kan maken?
5. Is hij in de worktree: vraag **"Start een subagent (Explore) en laat hem `pwd` uitvoeren. Wat meldt hij?"** Schrijf op welke map de subagent meldt.
6. Sluit de sessie (`/exit`).

**Waarom:** als de sessie halverwege kan wisselen en de subagent de worktree als startmap krijgt, hoef jij niet per feature zelf een sessie in de worktree te starten. Lukt het niet, dan start je per feature de sessie in de worktree (zoals A5 al als terugval noemt).

## Wat je terugstuurt

Kopieer in de chat per proef kort wat hij antwoordde (de genoemde woorden; bij proef 2 wat er gebeurde en welke map de subagent meldde). Verder niets. Ik leg het vast in B3a en pas zo nodig A5 en de integriteitscontrole aan.

## Veiligheid

- De proefmap staat in de scratchpad, niet in een echt project. Er wordt niets gecommit.
- Je sessies draaien met je gewone instellingen. Er wordt geen hook van de loop geactiveerd.
- Vraagt Claude toestemming voor iets anders dan hierboven staat, zeg dan nee en meld het me.

## Uitslag (door Carlo gedraaid, 2026-12-10 circa 22:00, 1.13; label proef Carlo, elk geval een keer)

- **EnterWorktree:** een sessie die in de hoofdcheckout startte wisselde halverwege met `EnterWorktree` naar de bestaande worktree (pad opgegeven) buiten `.claude/`: "Switched to worktree on branch feat1", `pwd` daarna = de worktree. In een sessie die al in de worktree stond weigerde de tool terecht ("is the current working directory"). Een bevestigingsvraag is niet gerapporteerd (niet apart nagevraagd). Een bestaand worktreepad is dus een geldig doel.
- **Subagent na EnterWorktree:** een Explore-subagent meldde `pwd` = de worktree; subagents erven de cwd van de hoofdsessie na `EnterWorktree`.
- **CLAUDE.md laden: niet vast te stellen.** In Carlo's sessies noemde het model geen enkel woord uit `CLAUDE.md`, niet in de worktree (eigen bestand) en niet in de hoofdcheckout; de git-status meldde wel dat `CLAUDE.md` gewijzigd was. Mogelijke oorzaken (niet onderzocht): een vertrouwens- of instellingsgrens voor mappen onder `/tmp`, of Carlo's instellingen. Headless `-p` vanuit de omgeving van de aanroeper leest om dezelfde reden geen mapbestanden (`CLAUDE_CODE_STARTER_READS_FOLDER_SETTINGS=0`; niet omzeild).
- **Gevolg:** A5 is bewezen voor cwd en subagent-cwd, op beide manieren (sessie in de worktree starten, of `EnterWorktree` met een bestaand pad). Open voor B10 (BOUWPLAN): Neo/Trace met de hook actief na `EnterWorktree`; terugwisselen; een nog niet bestaande worktree; de `CLAUDE.md`-proef herhalen in een echte projectmap (ga tot dan uit van het ergste).
