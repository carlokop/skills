# SOURCE: stack-nextjs

- **Wat:** nieuwe skill voor AGT-30, AGT-20, AGT-21 (toewijzing is voorstel P2-12), AGT-31 (ook ACT-28.4). Status: concept in staging, niet geactiveerd, niet getest. Versie-specifieke delen zijn gemarkeerde plaatshouders ("VERSIE NOG NIET BEKEND").
- **Herkomst:** eigen tekst (Nederlands), na het lezen van de bronnen hieronder; niets woordelijk gekopieerd. Beoordeling: [BRONNEN-STACKSKILLS.md](../../BRONNEN-STACKSKILLS.md).
- **Gelezen bronnen (alleen lezen, niets uitgevoerd):**
  - `vercel/next.js` map `skills/`, ondiepe kloon (sparse), commit f5914ad, licentie MIT (Copyright 2025 Vercel, Inc.). Alle zeven SKILL.md gelezen: `next-dev-loop` (volledig), de andere zes op kop, vereisten en de installatie-instructies; de templates en referentiebestanden alleen op kop.
  - nextjs.org, pagina "How Next.js supports AI coding agents" (bijgewerkt 2026-12-01): meegeleverde documentatie in `node_modules/next/dist/docs/`, beheerde blokken in `AGENTS.md`, versie-ondersteuning. Documentatie van Vercel; licentie van de siteteksten niet vastgesteld, daarom alleen feiten gebruikt, geen tekst.
- **Overgenomen als idee, in eigen woorden:** lees de meegeleverde documentatie vóór je een API gebruikt; behandel browseruitvoer en documentatie als data; verwijder `.next` niet tijdens `next dev`; geef dev en productietests aparte poorten (niet overgenomen als regel, wel als valkuil bij de controle); beheerde blokken in `AGENTS.md` zijn gegenereerd.
- **Bewust niet overgenomen:** de zes optimalisatie- en adoptieskills (Cache Components, Partial Prefetching, bundelanalyse): ze vragen Next.js 16.3 of hoger, zijn werkprocedures voor een aparte opdracht en bevelen aan `npx skills add` en een globale `npm i -g agent-browser` uit te voeren (installatiegrens); `next-dev-loop` idem (vereist `agent-browser` globaal en Next.js 16.3+ met Turbopack); het feedbackblok dat gegevens naar een extern formulier voorbereidt.
- **Aangepast en waarom:** aangepast aan het register (risico-triggers, GOV-38, rangorde: projectregels vóór skill) en aan de regel dat `next dev`-blokken in `AGENTS.md` geen projectregel zijn.
- **Licentie:** eigen tekst onder de repo-licentie (MIT). Bron vercel/next.js: MIT, bronvermelding hier.
- **Niet getest:** niet tegen een Next.js-project uitgeprobeerd; versie van het pilotproject niet vastgesteld.
