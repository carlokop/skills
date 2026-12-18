---
feature: sentinel fix/sha256-checkout
type: code
besluit: OPMERKINGEN
bereik: aba644b4f5ae44c38cebaf7243c8c4f007f5cea3fb773ba304c7fe68db1db653..066ac0b289404bc9c82fbbc4ef706a7fc90f9c96cb03c26ef2823e9f16e5e485
hoogste_ernst: P2
ci: ontbreekt (branch niet gepusht; lokaal equivalent gedraaid, zie Verificatie)
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - fetch over HTTPS tegen een echte sha256-repo op GitHub (alleen file:// getest)
  - npm run build (schrijft dist/ in de werkmap)
  - dependency-audit (geen dependency-wijziging in bereik)
---

# Review Sentinel fix/sha256-checkout

## Besluit
OPMERKINGEN. De fix zelf is correct en getest; geen P0/P1 in het bereik. Geen GOEDGEKEURD omdat verplichte CI niet gedraaid heeft (branch niet gepusht) en de HTTPS-fetch tegen GitHub niet getest is. De consumenten in de dev-loop (P2-1) weigeren sha256-heads nog.

## Gereviewd bereik
`aba644b4f5ae44c38cebaf7243c8c4f007f5cea3fb773ba304c7fe68db1db653..066ac0b289404bc9c82fbbc4ef706a7fc90f9c96cb03c26ef2823e9f16e5e485`, 1 commit, basis door aanroeper opgegeven (gelijk aan origin/master en merge-base).
- 066ac0b fix(checkout): init with the source repo's object format so sha256 repos can be reviewed

## Methode
Codereview. Assen Standards, Spec en Security na elkaar zelf uitgevoerd (geen subagents), met `code-review-and-quality` als leidraad. Hulpcontroles: secrets (gitleaks over het bereik), dependencies (geen wijziging), RLS (n.v.t.: geen multi-tenant code), design-drift (n.v.t.: geen klasse-, tabel-, endpoint- of pakketwijziging), aanvalsvlak (ongewijzigd). Spec-as beperkt tot commitbericht en opdracht (geen AC's).

## Samenvatting
- Afleiding uit headlengte klopt: `refs/pull/N/head` en `refs/heads/<base>` staan in dezelfde (base-)repo, die één object-format heeft; forks delen het netwerk en dus het formaat. Head komt van de GitHub-API (vertrouwd, altijd volledige sha); een onverwachte lengte valt terug op sha1 en faalt dan luid bij fetch, niet stil.
- Geen andere sha1-aanname in `src/`: marker-regex accepteert al `[0-9a-f]{7,64}`, range/ancestry/merge-base/diff werken op door git geleverde sha's, weergave gebruikt `slice(0, 7)`. `--object-format` wordt alleen uit vaste strings opgebouwd: geen injectie.
- `git init --object-format` bestaat sinds git 2.29; het image (node:24-bookworm-slim, apt git) heeft 2.39.5 en de volledige checkoutPull-reeks slaagt daarin voor sha1 en sha256 (file://).

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P2] Dev-loop-consumenten weigeren sha256-heads: review-poll.py:559, worktree-lifecycle.py:111** (buiten bereik, bestaand, geverifieerd)
- Probleem: `review-poll.py` eist `re.fullmatch(r"[0-9a-f]{40}", a.head)` en `worktree-lifecycle.py` (`eis_sha`) idem; zowel in `docs/dev-loop/werkmiddelen-staging/` als in de geïnstalleerde kopieën in `~/.config/devloop/bin/`.
- Impact: voor een project-repo in sha256 stopt de loop met een invoerfout vóór het pollen; Sentinel kan dan wel reviewen, maar de loop leest de uitslag niet. Faalt gesloten, geen fout oordeel.
- Rest van review-poll is sha256-bestendig: markervelden worden als string vergeleken met `--head`, `SKIP_TEKST` matcht de 7-tekens-prefix.
- Aanbeveling: `[0-9a-f]{40}|[0-9a-f]{64}` in beide, met test; via de gewone wijzigingsroute (CHG) van de werkmiddelen.

**[P3] Alleen file:// getest, niet HTTPS/GitHub (protocol v2 + partial clone + lazy blob-fetch bij checkout)**
- De vitest-test en mijn reproductie in het image gebruiken file://, waar de server `--filter` negeert ("filtering not recognized by server"). Het lazy ophalen van blobs uit de promisor-remote in sha256 is dus niet gedekt. git 2.39 ondersteunt de `object-format`-capability; geen reden tot twijfel, maar pas na de herdeploy op de PR die eerder faalde bevestigd.
- Aanbeveling: na deploy de mislukte PR opnieuw laten reviewen als rooktest.

## Ontwerpvragen
Geen.

## Specvragen
Geen.

## Verificatie
- vitest (alle): geslaagd, 19 bestanden, 252 tests (env zonder secrets).
- typecheck `tsc --noEmit`: geslaagd (rc 0).
- lint `eslint .`: 0 errors, 20 warnings, alle bestaand; gewijzigde bestanden zonder meldingen.
- test:security: geslaagd, 9 bestanden, 117 tests.
- Mutatietest (kopie in scratchpad): init vast op sha1 -> sha256-test faalt met "mismatched algorithms"; de test vangt de regressie.
- Image `sentinel:local` (git 2.39.5, `--network none`): init/fetch/checkout/merge-base/diff geslaagd voor sha1 en sha256.
- gitleaks over het bereik: geen lekken.
- CI: niet gedraaid (branch niet op origin).
- Niet uitgevoerd: `npm run build`, `npm audit` (geen dependency-wijziging), image-scan.

## Beperkingen
Geen HTTPS-test tegen GitHub; de image-check gebruikte het lokaal gebouwde `sentinel:local` (2026-12-11), niet een rebuild van deze commit (git-versie hangt alleen van het basisimage af, ongewijzigd).
