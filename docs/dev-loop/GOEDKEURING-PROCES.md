# Goedkeuring pakket 1: het procesmodel

**Wat je beoordeelt:** negen modellen (kijk naar de `.svg` of open de `.bpmn` in bpmn.io), de matrices en de gates. Uitleg per model: [03-proces/PROCES.md](03-proces/PROCES.md). Wat nog niet is gedaan, staat onderaan.

## Keuzevakje per model

| ☐ Goed | ☐ Aanpassen (commentaar) | Model | Waar het over gaat |
|---|---|---|---|
| ☐ | ☐ | [m01 Bedrijfsproces](03-proces/m01-bedrijfsproces.svg) | Van idee tot release op hoofdniveau, met de startpoort en jouw vier touchpoints |
| ☐ | ☐ | [m02 Samenwerking](03-proces/m02-samenwerking.svg) | Wie geeft welk bestand aan wie in één taak (hoofddiagram) |
| ☐ | ☐ | [m03 Feature-levenscyclus](03-proces/m03-feature-levenscyclus.svg) | Eén feature van worktree tot jouw merge |
| ☐ | ☐ | [m04 Herstelronde](03-proces/m04-herstelronde.svg) | Teller, drie rondes, escalatie, infrastructuurfouten buiten de teller |
| ☐ | ☐ | [m05 Orkestratie](03-proces/m05-orkestratie.svg) | Hervatten, toelating, wachtrij, geheugencheck, pauze en noodstop |
| ☐ | ☐ | [m06 Backlog-bewaking](03-proces/m06-backlog-bewaking.svg) | Voorraadgestuurd één verzoek in plaats van weekmoment en dagstart |
| ☐ | ☐ | [m07 Vragenstroom](03-proces/m07-vragenpakket.svg) | Gebundeld, asynchroon, met standaardantwoord en aannames |
| ☐ | ☐ | [m08 UI-route](03-proces/m08-ui-route.svg) | Ontwerp door jou goedgekeurd vóór bouwen |
| ☐ | ☐ | [m09 Release-handoff](03-proces/m09-release-handoff.svg) | Staging, smoke, jouw go, productie, rollback |
| ☐ | ☐ | [Matrices](03-proces/MATRICES.md) | Wie praat met wie, wie nooit; RACI |
| ☐ | ☐ | [Gates en rapportage](04-gates-rapportage-veiligheid.md) | 15 gates, DoR/DoD, sjablonen, technische grenzen |
| ☐ | ☐ | [Backlog en vragen](06-backlog-en-vragen.md) | Metrics, triggers, beslisladder, eenvoudscheck |
| ☐ | ☐ | [Loop 1-wijzigingsvoorstel](loop1-wijzigingsvoorstel.md) | Wat er aan het weekmoment en de dagstart verandert (voorstel) |

## Keuzes en aannames die je moet kennen

1. **Hoofdsessie met rol-subagents**, tmux pas als de pilot erom vraagt (jouw antwoord). Subagents kunnen subagents starten, dat veranderde de afweging (ADR-001).
2. **Geen cloudreview op GitHub**; de codereview loopt binnen Claude Code (jouw antwoord, ADR-005).
3. **Aannames die ik niet vroeg:** de parallelle eenheid is de feature, met 1 en later 2 tegelijk (ADR-002); drempels (runway 3 en 1 werkdag, rustige uren 20:00 tot 08:00 en weekend, maximaal 6 vragen per pakket); de draft-PR start na de eerste goedgekeurde taak (ADR-003); notificatie via GitHub met lokale push als fallback (ADR-004).
4. **Wijziging in Loop 1:** weekmoment, inhaalcheck en dagstart vervallen; vragen asynchroon. Eén vraag aan jou: statussen blijven in `state.json` (aanbevolen) of de orchestratie verplaatst taakbestanden.
5. **Vraag:** zitten UI-taken in de pilot (Next.js)? Zo ja, dan horen `ui-designer` en `design-reviewer` erbij.
6. **Verkleind roster in de pilot:** `build-fixer`, `loop-retro`, `release-manager`, `ui-designer`, `design-reviewer` en een eventuele `backlog-curator` komen later (zie CONTROLE.md §3).
7. **Impeccable:** binary na review; tot dan geen installatie.

## Wat nog niet is gedaan of gecontroleerd
- Pakket 2 (agentbestanden, skills, modelkeuzes, pilot) is **niet** gemaakt, op jouw regel.
- Modellen zijn gevalideerd als BPMN 2.0 XML (`bpmn-moddle`); **niet door jou in bpmn.io geopend**. De lay-out is handmatig; zie je een rommelige lijn, meld het als commentaar.
- Het ontwerp voor feature over twee stacks (.NET en Next.js, jouw pilot) en het laden van skills per taak zitten in pakket 2.
- Data-objecten, voorwaarde-expressies en `calledElement` zijn niet gemodelleerd (bewuste afwijking van §6, zie REVIEW-PROCES.md).
- De onafhankelijke review en wat ik ermee deed: [CONTROLE.md](CONTROLE.md) en [REVIEW-PROCES.md](REVIEW-PROCES.md).
- Mijn zelfcontrole van scenario's (a t/m p), traceerbaarheid R1 t/m R26: [CONTROLE.md](CONTROLE.md).

Na jouw antwoord verwerk ik je commentaar, lever de aangepaste modellen en vraag opnieuw goedkeuring. **Pakket 2 begint pas na je akkoord.**
