# gate-runner (B8)

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: 04 G-05 en par. 7 (time-out 30 minuten per stap, infrastructuurfout is geen herstelronde), skill `dev-loop-orchestration` stap 4 en validatie van `controlecommando` (alleen standaard .NET-commando's of scripts uit `package.json` **van de basis**).

Python 3, alleen standaardbibliotheek, `python3 -I gate-runner.py run|valideer --worktree W --log-dir L ...`. Geen shell (`shlex` + argv), geen netwerk door het script zelf.

**Invoer:** `--gate label=commando` (herhaalbaar) en/of `--brief task-brief.md` (veld `controlecommando`, tekst of lijst; `&&` splitst in meerdere commando's). Opties: `--basis SHA` (de `package.json`-scripts worden met `git show SHA:package.json` uit de basis gelezen, niet uit de werkmap), `--allowlist FILE` (JSON `{"exact": ["commando", ...]}` voor extra toegestane commando's, zoals een secret-scan; bewaar dit bestand buiten de worktree en neem het op in de omgevingshash), `--timeout 1800`, `--home DIR`, `--env-behoud NAAM`. `valideer` doet alleen de allowlist-controle.

**Allowlist (ingebouwd):** `dotnet build|test|format` met alleen `-warnaserror`, `--no-restore`, `--no-build`, `--verify-no-changes`, `--nologo`, `-p:TreatWarningsAsErrors=true`, `-c|--configuration|-v|--verbosity <woord>` en relatieve `.sln/.slnx/.csproj`-paden; `npm|pnpm test` en `npm|pnpm run <script>` alleen als **de inhoud** van het script, van `pre<script>` en `post<script>` (bij `test`: `test`, `pretest`, `posttest`) en de aan- of afwezigheid en inhoud van `.npmrc` in de werkmap gelijk zijn aan de basis (`git show <basis>:package.json`). Bij een verschil: uitslag `AFWIJKING`, exit 2, niets uitgevoerd, nooit groen. `--basis` moet een commit-sha zijn (7 tot 64 hex-tekens). Elk woord moet `[A-Za-z0-9_./:=,@+-]` zijn; geen absoluut pad, geen `..`, geen `~`. **Een geweigerd commando betekent dat niets wordt uitgevoerd** (exit 2, `uitgevoerd: false`).

**Uitvoer (JSON), exitcode:** `GROEN` (0), `ROOD` (1), `GEWEIGERD` of `FOUT` (2), `INFRASTRUCTUUR` (3). Per commando: `uitslag` PASS, FAIL of INFRA, `exitcode`, `reden`, `seconden`, `log` (`<log-dir>/NN-<label>.log`, wordt niet overschreven) en `log_sha256`. Vertaling G-05: groen geeft `volgende: toetsing (G-06)`; rood geeft `terug naar de bouwer` met `telt_als_herstelronde: true`; time-out, signaal (crash, geheugen, exit 137) of programma niet gevonden is INFRA: `herplannen`, `telt_als_herstelronde: false`. Bij FAIL en INFRA door elkaar wint rood. PASS vereist exitcode 0; bij `suite` of `test` is "No test is available" of "Total tests: 0" in het log een FAIL ("geen tests gedraaid").

**Omgeving en geheimen (wat dit wel en niet doet):** het commando start met een kleine omgeving (PATH, HOME, LANG, LC_ALL, TERM, TMPDIR, DOTNET_ROOT, DOTNET_CLI_HOME, NUGET_PACKAGES plus `CI=1`, `DOTNET_NOLOGO`, `DOTNET_CLI_TELEMETRY_OPTOUT`), dus `GH_TOKEN`, `ANTHROPIC_API_KEY` e.d. gaan niet mee. Dit is **geen sandbox**: `dotnet build` en `npm run` draaien projectcode (MSBuild-targets, testcode, npm-scripts) met de rechten van de gebruiker, en kunnen `~/.ssh`, `~/.config/gh` en `.env`-bestanden lezen en het netwerk gebruiken. Daarom: geheimen horen niet in de omgeving of in `.env` van de worktree; de code die draait is door Neo/Trace geschreven en eerst door Sentinel te lezen; echt afschermen kan alleen een sandbox of andere gebruiker (keuze C1). `--home` met een lege map beperkt het lezen van `~`, maar breekt caches.

**Niet gebouwd:** coverage-delta (vergelijking met een basislijn), secret-scan als ingebouwde gate (alleen via de extra allowlist), pakketten installeren (is `worktree-lifecycle`), het geheugen-check (G-03).

**Testen:** `cd gate-runner && python3 -I test_gate_runner.py` (testcommando's zijn `python3 -I x.py` via de extra allowlist; `dotnet` en `npm` zijn niet uitgevoerd).

**Niet bewezen:** echte `dotnet build -warnaserror` en `dotnet test` op asp-facturen (de detectie van "geen tests" is een gok op de uitvoertekst); `npm`-scripts; dekking.

## Herstel na Sentinel-review

Zie `../HERSTEL-NA-REVIEW.md` (per bevinding: opgelost, deels of niet; test; wat niet gedekt blijft). Kern voor dit werkmiddel staat hierboven in de beschrijving.
