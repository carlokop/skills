# rebase-push (B8)

> **Vervallen (CHG-208, ADR-008, doorvoerstap 7, 2026-12-15).** Taken gaan met merge-commits (`--no-ff`) in de featurebranch, nooit rebase of force-push; zie het werkmiddel `taak-merge`. Niet activeren; de map blijft als archief.

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd. Pre-push-modus (B8b) gebouwd; Sentinel-review met opmerkingen verwerkt, wacht op een nieuwe controle.** Bron: skill `pr-lifecycle` regel 4, 04 par. 5 (geen merge, niets direct op `main`, de eerste push zonder lease; de oude push met `--force-with-lease` alleen met `--met-lease`), ADR-003, register `rebase-push`.

Python 3, alleen standaardbibliotheek, `python3 -I rebase-push.py rebase|push-eerste|rebase-push|push --worktree W --branch B [--default main] [--remote origin] [--onto REF] [--fetch] [--droog] [--vaste-remote R] [--branch-patroon REGEX] [--met-lease (alleen bij push)]`. Git via subprocess. **Geen netwerk, tenzij `--fetch` wordt meegegeven of de remote zelf een netwerk-url is.** De PR aanmaken, CI starten en `ready` zetten (`gh`) zijn bewust niet gebouwd.

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = OK, 1 = geweigerd of conflict, 2 = invoerfout.

| Opdracht | Gedrag |
|---|---|
| `rebase` | **Weigert als de branch al op de remote staat** (een lokale remote-ref van elke remote, `refs/remotes/*/<branch>`, of `branch.<B>.merge`), geen vlag om dat te omzeilen; er is geen netwerk voor nodig. Anders: rebase op `--onto`, anders `<remote>/<default>` als die ref bestaat, anders `<default>`. Al bijgewerkt: `status: al-bijgewerkt`. Conflict: `git rebase --abort`, `CONFLICT`, exit 1 (de worktree is weer zoals voorheen) |
| `push-eerste` | **De opdracht voor de pilot (A11).** `git push -u <remote> <branch>` (met `--no-verify` en `--`), zonder lease en zonder refspec. Alleen als de branch nog niet op de remote staat: eerst lokaal (remote-ref of upstream-config), dan `git ls-remote --heads --exit-code`. Bestaat hij al: geweigerd, gebruik gewone commits. Kan het niet worden vastgesteld (remote onbereikbaar, andere fout): geweigerd (fail-closed). `--droog` doet `push --dry-run`. De branchnaam wordt alleen gecontroleerd als `--branch-patroon` is meegegeven (zie Vastzetten); het script bevat zelf geen projectnaam. Tags gaan niet mee (`push.followTags=false`) |
| `push` | **Niet voor de pilot; alleen met `--met-lease`** (zonder die vlag: geweigerd, exit 1). Veiligste keuze: na de eerste push wordt niet meer gerebased, dus er is in de pilot geen use-case voor een lease-push. `git push --force-with-lease=refs/heads/B:<bekende remote-stand> <remote> refs/heads/B:refs/heads/B`; bij een nieuwe branch een lease op "bestaat niet". Geen `+` in de refspec, nooit `--force` of `-f`. Remote al gelijk: `al-gepusht` (idempotent). Als iemand anders de remote-branch wijzigde sinds jouw laatste `fetch`, weigert git (lease) en gebeurt er niets |
| `rebase-push` | `rebase` en dan `push-eerste` (niet meer `push`); stopt bij de eerste weigering |

**Weigert altijd:** branch `main`, `master`, gelijk aan `--default` of gelijk aan de echte default uit `refs/remotes/<remote>/HEAD`; HEAD staat niet op `--branch`; vuile worktree; branchnaam met `+`, `:`, `..` of beginnend met `-`; `--default`, `--remote` of `--onto` die met `-` beginnen of `..` bevatten (anders zouden ze als git-optie gelezen worden: `--onto=--output=...`, `--remote=--upload-pack=...`); een repo-config (scope local of worktree) met `core.fsmonitor`, `core.hooksPath`, `core.sshCommand`, `core.pager`, `credential.*`, `filter.*`, `include.path`, `url.*.insteadOf`, `remote.*.pushurl`, `core.alternateRefsCommand`, alle `http.*`-sleutels (proxy, TLS, resolve) en andere sleutels uit de lijst in `RISICO_CONFIG` in het script (de lijst is niet uitputtend; sleutels die er niet in staan worden niet geweigerd) (exit 1, `sleutels` in de uitvoer). Git draait altijd met `--no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null`; rebase en push met `--no-verify`; fetch en push met `--` voor de remote; `-c protocol.ext.allow=never`, en een config met `protocol.*` of een `remote.*.url` met `::` (ext::) wordt geweigerd. Het script bevat geen `merge`-commando (test controleert dat).

**Extra weigeringen bij `push-eerste` (na review B8b):** een config met `remote.<naam>.push` of `remote.<naam>.mirror` in elke scope (ook global en system) omdat die de push naar `main` kan omleiden, eventueel met force; en een proef `git push --dry-run --porcelain -u -- <remote> <branch>` die precies een regel `*` (nieuwe branch) met `refs/heads/B:refs/heads/B` moet geven, anders geweigerd. De rebase-weigering telt elke `refs/remotes/*/<branch>` en wordt na `--fetch` opnieuw gecontroleerd; een ontbrekende doel-ref is `GEWEIGERD` (geen `CONFLICT`); een losse HEAD wordt geweigerd; `afgebroken` in de uitvoer is waar alleen als `rebase --abort` slaagde.

**Vastzetten (besloten, Carlo 2026-12-11):** met `--vaste-remote R` weigert elke opdracht (`rebase`, `push-eerste`, `rebase-push`, `push --met-lease`) een andere remote; met `--branch-patroon REGEX` weigert elke opdracht een branchnaam die niet VOLLEDIG op het patroon past (`re.fullmatch`; exit 1). Zonder deze parameters is het gedrag ongewijzigd. Het script bevat zelf geen projectwaarden.

**Verplichte pilotaanroep (asp-facturen):** `python3 -I rebase-push.py <opdracht> --worktree W --branch task/<cijfers>-<slug> --default slice_1 --onto origin/slice_1 --vaste-remote origin --branch-patroon '^task/[0-9]+-[a-z0-9-]+$'`.

**Pilot:** geef `--default slice_1` mee (en/of `--onto origin/slice_1`); de standaard is `main`, en de pilotbranch rebaset op `slice_1`. Zonder dat rebaset het script op de verkeerde basis.

**Extra bescherming (tweede review B8b):** `commit.gpgSign=false`, `push.gpgSign=false`, `--no-gpg-sign` (rebase) en `--signed=no` (push), zodat een ssh- of gpg-programma uit de config niet draait (`gpg.ssh.defaultKeyCommand` staat bovendien op de weigerlijst); `push.recurseSubmodules=no`, `submodule.recurse=false`, `status --ignore-submodules=all` en een weigering als `.gitmodules` bestaat; een git-config die niet te lezen is of een `git status` die mislukt geeft GEWEIGERD (fail-closed). Een geannoteerde tag wordt niet meegepusht (`push.followTags=false`); anders zou de proefpush twee regels tonen en weigeren.

**Lokale remote-URL (P2-1, derde review):** git draait met `-c protocol.file.allow=never`, dus fetch, ls-remote, push en de proefpush naar een lokaal pad (file-transport, met bijvoorbeeld een `pre-receive`-hook in de doelrepo) worden geweigerd; in de pilot is de remote GitHub (https of ssh). Dit is een beperking, geen keuze over de URL. De tests geven de lokale bare remote een uitdrukkelijke toestemming van buiten (`GIT_ALLOW_PROTOCOL=file`, gaat boven de config) en testen apart dat een file-remote zonder die toestemming wordt geweigerd en geen hook start. Fail-closed zijn ook `for-each-ref`, `config --get`, `merge-base` en `rev-parse HEAD`: een mislukte aanroep geeft GEWEIGERD.

**Omgeving van de aanroeper:** het script weigert niet op omgevingsvariabelen, maar de omgeving waarin het draait moet vrij zijn van `GIT_ALLOW_PROTOCOL`, `GIT_SSH_COMMAND`, `GIT_CONFIG_PARAMETERS`, `GIT_CONFIG_COUNT` (met `GIT_CONFIG_KEY_n` en `GIT_CONFIG_VALUE_n`), `GIT_EXEC_PATH` en `GIT_DIR`: die gaan boven de config en boven `protocol.file.allow=never` en kunnen dus code of verkeer omleiden. De tests zetten `GIT_ALLOW_PROTOCOL=file` bewust voor de lokale bare remote. De config wordt gelezen met `git config --list --show-scope -z`, zodat een `=` in een subsectienaam (`[filter "f=g"]`) de sleutel niet verschuift.

**Race (TOCTOU):** tussen `ls-remote` en de echte push, en tussen de proefpush en de echte push, kan de remote of de lokale config veranderen; de proefpush is een controle, geen slot. Iemand kan de branch aanmaken; een gewone push (geen lease) kan dan alleen slagen als het een fast-forward is, en git weigert non-fast-forward. Dat is niet te vermijden zonder lease en hier aanvaard.

**Let op:** de lease is zo sterk als de bekende remote-stand: draai na een lange pauze `git fetch` (of `--fetch`), anders vergelijkt de lease met een oude stand en weigert hij terecht. Dit script beschermt `main` niet tegen een ander pad; dat doen branch protection en de deny-regels (B4).

**Let op (1.14, pilot asp-facturen):** de push-hook van het project (`guard-git-push.sh`) staat alleen `git push [-u] origin task/<cijfers>-<slug>` toe. Besloten (Carlo, 2026-12-10, A11): rebasen alleen lokaal vlak voor de eerste push, daarna alleen gewone commits. Gebouwd in B8b: `push-eerste` en de weigering om na de eerste push te rebasen (het script weet alleen wat lokaal bekend is: een remote-branch die jij nooit gefetcht hebt blokkeert `rebase` niet, maar wel `push-eerste` via `ls-remote`). **Niet bewezen:** dat het project-pushhook het commando zoals dit script het uitvoert (`git --no-optional-locks -c ... push --no-verify -u -- origin B`) doorlaat; het hook ziet bij gebruik via dit script alleen de aanroep van het script zelf.

**Testen:** `cd rebase-push && python3 -I test_rebase_push.py` (remote is een lokale bare repo).

**Niet bewezen:** een echte GitHub-remote, hooks aan de remote-kant, een rebase met merge-commits of `--rebase-merges`, signering.

## Open punten

- **Open: `--vaste-remote` zet de NAAM vast, niet de URL (keuze van Carlo; `protocol.file.allow=never` sluit alleen lokale paden uit).** `remote.origin.url` (of een `url.*.insteadOf` in de globale config) kan nog naar een andere repo wijzen. Het project-pushhook controleert dat ook niet. Voorstel: de URL als derde vaste waarde (`--vaste-url`) of door Carlo controleren bij de start van de pilot. Niet door de bouwer beslist.
- **Besloten (Carlo, 2026-12-11):** vastzetten in de pilot met `--vaste-remote` en `--branch-patroon` (zie boven); het script wordt geen wrapper om het project-pushhook.

## Herstel na Sentinel-review

Zie `../HERSTEL-NA-REVIEW.md` (per bevinding: opgelost, deels of niet; test; wat niet gedekt blijft). Kern voor dit werkmiddel staat hierboven in de beschrijving.
