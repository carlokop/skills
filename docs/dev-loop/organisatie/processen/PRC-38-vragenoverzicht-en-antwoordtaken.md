# PRC-38 – Vragenoverzicht en antwoordtaken
Status: **Vervallen vóór de doorvoer (CHG-219, akkoord 2026-12-21, B-210): bundel vragen na elke run in [PRC-39](PRC-39-slice-build.md) (ACT-39.17, GOV-45).** Was Goedgekeurd (2026-12-17, Carlo; voorstel CHG-214, geldt vanaf de doorvoer) · Versie: 0.9

**Legenda:** zie [PRC-37](PRC-37-parallelle-taakstroom.md). XO = beslispunt in dit proces (eigen reeks). VR = vraag in Jira op het epic, met advies, toegepaste keuze, taak en gevolg bij een ander antwoord (ACT-27.9). BES = besluit in Jira op het epic en in `.devloop/besluiten.md` (decision-log; enige schrijver AGT-08). Antwoordtaak = taak "Antwoord VR-n" onder het epic die een ander antwoord van Carlo doorvoert. Vraag n = vraag n in [voorstel-chg-214.md](../voorstel-chg-214.md) §7. Bron: voorstel v0.10 (met de antwoorden van Carlo van 2026-12-16, ook op vragen 52 en 53); controles socrates-licht en toetsen Atlas tot en met v0.6. Visueel: [eindontwerp-voorstel-chg-214.html](../eindontwerp-voorstel-chg-214.html) (loopt achter).

## Doel en uitkomst
Carlo beoordeelt in één overzicht alles wat de loop zonder hem besliste of liet liggen. Uitkomst: elke VR gesloten met een BES, een antwoordtaak bij elk afwijkend antwoord, elke geparkeerde taak vrijgegeven naar de stap die bij zijn reden hoort, of gestopt. Daarna mag ACT-34.8 (Klaar voor merge).

## Trigger, start- en eindconditie
Start (vraag 15), niet bij elke parkering:
1. einde slice (PRC-37 XP18 "nee"), tegelijk met PRC-34; ook als ACT-34.8 aan de beurt is en er een nieuw punt is;
2. stilstand (PRC-37 XP17), met een melding;
3. Carlo vraagt het overzicht.

Het overzicht is een bericht in de sessie, geen blokkerende vraagdialoog (PRC-37 werkregel 9). Eind: alles afgehandeld → ACT-34.8 mag; of wachten.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-01 (GOV-49, GOV-47, GOV-46), ROL-02 (AGT-08), ROL-20 (AGT-22), ROL-30 (AGT-32). Systemen: Jira, `.devloop/besluiten.md`, de sessie.

## Input en output
Input: VR's met status `aangenomen`; geparkeerde taken en epics; taken met `wacht-op-akkoord`; taken die op Loop 1 wachten (terug naar Atlas, gestopt); vastzittende reviewverzoeken; storingen; pauze voor de limiet. Output: overzicht; BES per antwoord; gesloten VR's; antwoordtaken; vrijgegeven of gestopte taken.

## Relatie met andere processen
Ontvangt van PRC-27 en PRC-37. Antwoordtaken en vrijgegeven taken gaan naar PRC-37 of naar de stap uit de vervolgtabel. Gebruikt ACT-27.6. Loopt tegelijk met PRC-34; voorwaarde voor ACT-34.8 (GOV-49 houdt ACT-34.8 vast). PRC-34 opnieuw alleen via PRC-37 XP18. Vervangt ACT-27.2..27.5, GOV-45 en het wachten bij GOV-37 (behalve storingen van de hele loop), GOV-38, GOV-46 en GOV-47.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-38.1 | Vragenoverzicht samenstellen | AGT-08 (question-pack, status-report), AGT-32 (commentaar op het epic) | alle punten uit "Input"; eerder gesloten VR's niet | overzicht gesorteerd op gevolg, per punt de keuzes uit de vervolgtabel; bericht in de sessie | XO0 |
| ACT-27.6 | Besluit vastleggen (PRC-27, gewijzigd) | AGT-08 (decision-log), AGT-32 (Jira) | antwoord van Carlo | BES `besloten`; een BES `aanname (open)` uit ACT-27.9 wordt `besloten` | XO1 |
| ACT-38.2 | VR sluiten | AGT-32 | BES bij de VR | VR beantwoord via de BES (een VR krijgt geen label); `wacht-op-carlo` weg als er geen open VR meer is | XO2 |
| ACT-38.3 | Antwoordtaak beschrijven | AGT-22 (task-brief) | ander antwoord, VR met gevolg | taaktekst | ACT-38.4 |
| ACT-38.4 | Antwoordtaak in Jira zetten | AGT-32 (jira-taakstroom) | taaktekst | eerst zoeken op de marker "Antwoord VR-n" (bestaat hij al, dan niets nieuws, ASM-242); anders "Antwoord VR-n" onder het epic, koppeltype `Antwoord`, In Progress, op Carlo, `devloop`, `herstel-voorrang`; taak met de keuze nog niet gemerged: voorganger (`wacht-op-voorganger`); telt niet mee in de grens van 3 (ASM-245) | PRC-37 (ACT-37.1); XO4 |
| ACT-38.5 | Geparkeerde taak vrijgeven of stoppen | AGT-32 | besluit, vervolgtabel | vrijgeven: `geparkeerd` weg, besluit en startstap in het commentaar, teller opnieuw (rondenummer loopt door), naar de vervolgstap; stoppen of planwijziging: `geparkeerd` en `herstel-voorrang` weg, `geblokkeerd` met de reden, opvolgers `geparkeerd` met reden "voorganger gestopt" (vraag 21), feature wacht op een planwijziging (vraag 22) | XO4 |

## Vervolg per parkeerreden en keuze
"Via ACT-37.6 (startstap)" = de taak krijgt `herstel-voorrang`, wacht op een bouwplek en begint bij de startstap (PRC-37 XP4). Andere vervolgstappen hebben geen bouwer nodig.

| Parkeerreden (was) | Keuze van Carlo | Vervolg na ACT-38.5 |
| --- | --- | --- |
| Gates 3 keer rood, tests 3 keer gezakt, Trace 3 keer uitgevallen, 3 keer herpland of Neo-diep gestopt (GOV-37, vraag 46) | extra ronde | via ACT-37.6 (bouwronde): ACT-31.3, Neo-diep (C1); bij Trace-uitval: ACT-37.13 |
| | stoppen; planwijziging | gestopt; Loop 1 |
| Design review of GOV-48 3 keer niet akkoord, frontendtaak (PRC-36 X2) | extra ronde | via ACT-37.6 (niet akkoord): ACT-36.4 |
| Design review 3 keer gezakt, backendtaak (PRC-36 X4) | extra ronde | via ACT-37.6 (hervatten met besluit): ACT-31.5 |
| | stoppen; planwijziging (beide) | gestopt; Loop 1 |
| Gate-runner exit 2 (GOV-37) | gewijzigd script goedgekeurd of oorzaak opgelost | ACT-31.6 opnieuw, zonder bouwronde |
| | extra ronde; stoppen | via ACT-37.6 (bouwronde); gestopt |
| Secret-scan-vondst (GOV-37) | extra ronde; stoppen | via ACT-37.6 (bouwronde): geheim uit de commits; gestopt |
| Bouwer stopt op schema, contract of pakket (GOV-38) | afwijking aanvaard; code terug | via ACT-37.6 (hervatten met besluit): ACT-31.5 |
| | planwijziging of stoppen | gestopt; Loop 1 |
| Grote afwijking na de test (GOV-38, ACT-32.5) | aanvaard; code terug | ACT-32.6; via ACT-37.6 (bouwronde) |
| | planwijziging of stoppen | gestopt; Loop 1 |
| Grote afwijking uit de review (GOV-38, ACT-33.11) | aanvaard; code terug | PRC-33 X2; ACT-33.6 |
| | planwijziging of stoppen | gestopt; Loop 1 |
| P0 of P1 na 2 rondes, taak-PR (GOV-37 b) | extra ronde met Neo-diep | ACT-33.6 |
| | securitybevinding houden | GOV-47: akkoord → ACT-33.9, dan PRC-33 X13; afwijzing → ACT-33.6 |
| | stoppen | gestopt |
| Review mislukt of 180 min (GOV-37 a, vraag 16) | opnieuw vragen; planwijziging (Atlas deelt op); stoppen | ACT-37.9; gestopt, Loop 1; gestopt |
| Taak-PR te groot (`too_big`, vraag 52) | opnieuw in meer delen (alleen als n hoogstens 12 is); opsplitsen via Atlas; doorgaan zonder deze review | ACT-37.9 met `parts=<n>` (vraag 53); planwijziging (taak gestopt, Loop 1); ACT-33.9 (telt voor deze head als gedaan, risico voor Carlo), dan PRC-33 X13 |
| Worktree maken twee keer mislukt (PRC-37 XP19) | opnieuw na herstel; stoppen | ACT-37.4; gestopt |
| Zwaarder model boven de grens (GOV-46, vraag 28) | akkoord; afwijzing | via ACT-37.6 (bouwronde) met het zwaardere model; standaardmodel: extra ronde of stoppen |
| Tweede mergeconflict (vraag 36) | extra ronde; stoppen | via ACT-37.6 (mergeconflict): ACT-33.12; gestopt |
| Harde vraag bij een taak (PRC-27) | antwoord | tijdens de bouw via ACT-37.6 (bouwronde, telt niet als ronde); bij een eisvraag uit de review PRC-33 X19 |
| Ontwerp ontbreekt (ACT-36.1) | ontwerp geleverd | via ACT-37.6 (ontwerp geleverd): ACT-36.8 |
| Installatie mislukt (vragen 26, 27) | opnieuw na herstel; pakket laten vallen; stoppen | via ACT-37.6 (installatie opnieuw): ACT-31.11; planwijziging (gestopt, Loop 1); gestopt |
| Voorganger gestopt (vraag 21) | vrijgeven na de planwijziging; stoppen | ACT-37.1 met het nieuwe plan; gestopt |
| Nacontrole taakworktree wijkt af (vraag 40) | hersteld; stoppen | terug naar de stap waar de taak stond; gestopt |
| Planwijziging na kring of gat (PRC-37 XP2) | Atlas past het plan aan (Loop 1) | ACT-37.1 |
| Terug naar Atlas (C2, `geblokkeerd`) en gestopte taak (wachten op Loop 1; bewust wachtmoment, voorstel §4.4) | Carlo laat Atlas het plan aanpassen in Loop 1 | na de planwijziging ACT-37.1; tot dan alleen ter info in het overzicht |
| Epic: basis rood, exit 2 of twee keer storing bij de basisgates (PRC-37 XP0, vraag 39) | opnieuw na herstel, of gewijzigd script goedgekeurd; stoppen | ACT-37.15; feature gestopt |
| Epic: harde vraag op featureniveau (vraag 30) | antwoord | PRC-34 hervat bij de stap waar het stopte (via XP18 bij een nieuwe head) |
| Epic: featuretest, CI of conflict met main 3 keer (vraag 31), of integratieherstel 3 keer (vraag 38) | extra ronde; stoppen | ACT-34.4 (teller opnieuw); feature gestopt, Loop 1 |
| Epic: integratiegates twee keer storing of exit 2 (PRC-37 XP16) | opnieuw, of gewijzigd script goedgekeurd; stoppen | ACT-37.11; feature gestopt |
| Epic: grote afwijking bij de featuretoets (GOV-38, vraag 32) | aanvaard; code terug; planwijziging of stoppen | ACT-34.6; ACT-34.4; feature gestopt, Loop 1 |
| Epic: P0 of P1 na 2 rondes bij de feature-PR (vraag 33) | zoals bij de taak-PR | ACT-33.6 of GOV-47; daarna PRC-34 ACT-34.11 |
| Epic: feature-PR opnieuw te groot na de override, of meer dan 12 delen (vragen 16, 53) | planwijziging (Atlas deelt de feature in twee feature-PR's); doorgaan zonder deze review (ADR-007 vraag 8); stoppen | feature gestopt, Loop 1; ACT-33.9 (telt voor deze head als gedaan, risico voor Carlo), dan PRC-33 X13; feature gestopt. Geen "opnieuw vragen": dat zou het antwoord op vraag 53 omzeilen |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| XO0 | Iets te beoordelen? | nee → XO5 (geen GOV-49); ja → GOV-49 | — |
| GOV-49 | Vragenoverzicht beoordelen (per punt) | antwoord of besluit → ACT-27.6; punt overgeslagen → XO4 | geen afwijzing: een ander antwoord is een uitkomst |
| XO1 | Soort punt | VR → ACT-38.2; geparkeerde taak of epic → XO3; `wacht-op-akkoord` → GOV-48 in PRC-37 (het antwoord gaat daarheen), dan XO4; melding zonder keuze (vastzittend verzoek, open storing, terug naar Atlas, gestopt, pauze) → XO4 | — |
| XO2 | Wijkt het antwoord af van de toegepaste keuze? | nee → XO4; ja → ACT-38.3 | — |
| XO3 | Besluit over de geparkeerde taak of epic | securitybevinding houden → GOV-47; zwaarder model → GOV-46; andere keuze → ACT-38.5 | — |
| GOV-47 | Open securityrisico accepteren | akkoord → ACT-38.5 (naar ACT-33.9) | afwijzing → ACT-38.5 (naar ACT-33.6) |
| GOV-46 | Model boven grens goedkeuren | akkoord → ACT-38.5 (zwaarder model) | afwijzing → ACT-38.5 (standaardmodel) |
| XO4 | Alle punten beantwoord of overgeslagen? | nee → GOV-49 (volgende punt); ja → XO5. Een overgeslagen punt is klaar voor dit overzicht en blijft open voor het volgende | — |
| XO5 | Alles afgehandeld: geen open VR, geen geparkeerde taak of epic, geen open antwoordtaak? | ja → ACT-34.8 mag; nee → wachten; XO5 opnieuw na elke merge (ACT-33.13) | — |

## Uitzonderingen en loops
1. **Afwijkend antwoord terwijl de feature-PR open staat.** De antwoordtaak mergt; de head verandert; PRC-37 XP18 laat PRC-34 de lopende stap afmaken en opnieuw beginnen bij ACT-34.1. Zolang een antwoordtaak open is, wacht PRC-34 vóór de securityreview (PRC-34 X7, vraag 24).
2. **Afwijkend antwoord na de merge van de feature.** Kan in de gewone gang niet (GOV-49 houdt ACT-34.8 vast). Een later gewijzigd besluit is een nieuwe wens via Loop 1.
3. **Antwoordtaak op een taak die nog niet gemerged is.** Die taak wordt voorganger (ACT-38.4).
4. **Nieuw punt na een afgerond overzicht.** ACT-34.8 start dit proces opnieuw; alleen nieuwe punten.
5. **Carlo beantwoordt een punt niet.** Klaar voor dit overzicht (XO4), blijft open; ACT-34.8 wacht. Geen termijn.
6. **Antwoordtaak die vastloopt.** Dezelfde grenzen als elke taak; elke nieuwe ronde vraagt een besluit van Carlo.
7. **Leeg overzicht.** Geen GOV-49; ACT-34.8 mag meteen.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G49{{"GOV-49 Vragenoverzicht beoordelen"}}
    G47{{"GOV-47 Open securityrisico accepteren"}}
    G46{{"GOV-46 Model boven grens goedkeuren"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A1["ACT-38.1 Vragenoverzicht samenstellen"]
    XO0{"XO0 iets te beoordelen?"}
    A276["ACT-27.6 Besluit vastleggen"]
    XO1{"XO1 soort punt"}
    XO3{"XO3 besluit over de geparkeerde taak of epic"}
    XO4{"XO4 alle punten beantwoord of overgeslagen?"}
    XO5{"XO5 alles afgehandeld?"}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A2["ACT-38.2 VR sluiten"]
    XO2{"XO2 antwoord wijkt af van de toegepaste keuze?"}
    A4["ACT-38.4 Antwoordtaak in Jira zetten"]
    A5["ACT-38.5 Geparkeerde taak vrijgeven of stoppen"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A3["ACT-38.3 Antwoordtaak beschrijven"]
  end
  S1(["Einde slice (PRC-37 XP18), of ACT-34.8 met een nieuw punt"]) --> A1
  S2(["Stilstand (PRC-37 XP17), met melding"]) --> A1
  S3(["Carlo vraagt het overzicht"]) --> A1
  A1 --> XO0
  XO0 -->|"nee"| XO5
  XO0 -->|"ja"| G49
  G49 -->|"antwoord of besluit"| A276 --> XO1
  G49 -->|"punt overgeslagen: blijft open"| XO4
  XO1 -->|"VR"| A2 --> XO2
  XO2 -->|"nee"| XO4
  XO2 -->|"ja"| A3 --> A4
  A4 --> R37(["PRC-37: antwoordtaak met voorrang"])
  A4 --> XO4
  XO1 -->|"geparkeerde taak of epic"| XO3
  XO1 -->|"wacht-op-akkoord: antwoord naar GOV-48 (PRC-37)"| XO4
  XO1 -->|"melding zonder keuze"| XO4
  XO3 -->|"securitybevinding houden"| G47
  XO3 -->|"zwaarder model"| G46
  XO3 -->|"andere keuze uit de vervolgtabel"| A5
  G47 -->|"akkoord of afwijzing"| A5
  G46 -->|"akkoord of afwijzing"| A5
  A5 -->|"vrijgegeven"| RV(["Vervolgstap uit de tabel"])
  A5 -->|"gestopt"| ES(["Taak gestopt; opvolgers geparkeerd; feature wacht op planwijziging"])
  A5 --> XO4
  XO4 -.->|"nee: volgende punt"| G49
  XO4 -->|"ja"| XO5
  XO5 -->|"ja"| E(["PRC-34: ACT-34.8 mag"])
  XO5 -->|"nee"| EW(["Wachten op antwoordtaken, vrijgegeven taken of open punten"])
  EW -.->|"na een merge (ACT-33.13)"| XO5
```

## Aannames en open vragen
- ASM-239 (uitgangspunt §2a punt 3; vragen 10, 11), ASM-245 (vragen 12-14, beantwoord met ja).
- Te grote review (ASM-255): bij de feature-PR vraagt de loop de review één keer opnieuw aan in hoogstens 12 delen, zonder parkering (vraag 34); pas bij opnieuw `too_big` of meer dan 12 delen wordt het epic geparkeerd (vragen 16, 53). Een te grote taak-PR wordt geparkeerd (vraag 52). De rij voor een mislukte merge bij "nee" op vraag 19 vervalt (vraag 19 is met ja beantwoord).
- Het parkeren van een vastgelopen taak in plaats van een directe vraag (eerste rijen van de vervolgtabel) is vraag 46.
- ASM-235 en GOV-45 vervallen.
- Door Socrates ingevuld, daarom in de vragen: keuzes bij installatie (vraag 27), tweede mergeconflict (vraag 36), nacontrole (vraag 40), harde vraag op featureniveau (vraag 30), gestopte voorganger (vraag 21); alle met ja beantwoord op 2026-12-16. Keuzes bij "worktree twee keer mislukt" en "basis rood": opnieuw of stoppen, zoals GOV-37.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-16 | Eerste uitwerking bij voorstel CHG-214 v0.2 | Socrates (AGT-02) |
| 0.2 | 2026-12-16 | Beslispunten XO; triggers; vervolgtabel; GOV-46; epics | Socrates (AGT-02) |
| 0.3 | 2026-12-16 | XO6 vervalt; XO4 overgeslagen punt; vervolgtabel sluitend | Socrates (AGT-02) |
| 0.4 | 2026-12-16 | Nacontrole op v0.4: XO1 met `wacht-op-akkoord` en meldingen; ACT-38.4 op Carlo en `devloop`; ACT-38.5 haalt `geparkeerd` weg bij stoppen; vervolgtabel: design review frontend en backend gescheiden, rijen voor Trace-uitval, worktree mislukt, basis rood, terug naar Atlas en gestopt; overzicht als bericht | Socrates (AGT-02) |
| 0.5 | 2026-12-16 | ACT-38.4 eerst zoeken op de marker (idempotent); vraagverwijzingen 46 en vervallen-regels; vraag 9 is uitgangspunt | Socrates (AGT-02) |
| 0.6 | 2026-12-16 | Vervolgtabel: rij voor basisgates met rood, exit 2 of twee keer storing (vervolg ACT-37.15) | Socrates (AGT-02) |
| 0.7 | 2026-12-16 | Antwoorden van Carlo: rijen voor een te grote taak- en feature-PR vervallen (vraag 34, ASM-255); rij voor een mislukte merge bij "nee" op vraag 19 vervalt; nee-regels van vragen 12 en 14 opgeruimd | Socrates (AGT-02) |
| 0.8 | 2026-12-16 | Vragen 52 en 53 en nacontrole op v0.9: rij "Taak-PR te groot" terug (vraag 52); rij voor een feature-PR die na de override opnieuw te groot is of meer dan 12 delen heeft (vragen 16, 53); keuze "planwijziging (Atlas deelt op)" bij een mislukte review | Socrates (AGT-02) |
| 0.9 | 2026-12-16 | Nacontrole op v0.10: epic-rij zonder "opnieuw vragen", met "doorgaan zonder deze review"; taak-PR "opnieuw in meer delen" alleen tot 12 delen | Socrates (AGT-02) |
| 0.9 | 2026-12-17 | Akkoord van Carlo op voorstel CHG-214 v0.11, status Goedgekeurd; inhoud ongewijzigd | Socrates (AGT-02) |
