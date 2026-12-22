# Mermaid-preview van de BPMN-modellen

Automatisch gegenereerd door `bron/build.mjs` uit dezelfde bronnen als de `.bpmn`-bestanden. Snelle lezing zonder BPMN-viewer; het `.bpmn`-bestand is leidend.

### L0 Bedrijfsproces

```mermaid
flowchart LR
  subgraph LN_plan["Analyse en planning"]
    S_wens(["Wens of project"])
    S_drempel(["Nieuw slice-plan besloten (m06)"])
    T_loop1["Analyseren, plannen en slices maken (Loop 1)"]
    T_eenv["Plan op eenvoud toetsen"]
  end
  subgraph LN_bouw["Bouwen"]
    X_go{"Go?"}
    E_wacht(["Later of eerst aanpassen: alles blijft Ready, niets start"])
    T_bouw["Features bouwen (L1, per feature een worktree)"]
  end
  subgraph LN_carlo["Carlo"]
    T_slices{{"Slice-plan en eenvoudscheck goedkeuren"}}
    T_poort{{"Development starten?"}}
    S_zelf(["Carlo start zelf"])
    T_besluit{{"Besluit nemen (Decision Inbox)"}}
    T_pr{{"Pull request beoordelen en mergen"}}
    X_pr{"Akkoord?"}
  end
  subgraph LN_rel["Release"]
    T_rel["Releasen naar eigen server (release-handoff, m09)"]
    E_live(["Release klaar of afgehandeld via inbox"])
  end
  B_esc(["Escalatie"])
  S_wens --> T_loop1
  S_drempel --> T_loop1
  T_loop1 --> T_eenv
  T_eenv --> T_slices
  T_slices --> T_poort
  T_slices -->|aanpassen| T_loop1
  T_poort --> X_go
  S_zelf --> X_go
  X_go -->|ja| T_bouw
  X_go -->|later, eerst aanpassen| E_wacht
  T_bouw -->|PR ready| T_pr
  B_esc --> T_besluit
  T_besluit -->|doorgaan| T_bouw
  T_besluit -->|planwijziging| T_loop1
  T_pr --> X_pr
  X_pr -->|gemerged| T_rel
  X_pr -->|wijzigingen| T_bouw
  T_rel --> E_live
```

### Samenwerking van de agents (taakcyclus L2)

```mermaid
flowchart LR
  subgraph LN_orch["Orchestratie"]
    S_o(["Taak aan de beurt"])
    T_gate["Gate-runner draaien"]
    G_split{"Toetsen"}
    G_join{" "}
    X_ver{"Verdict?"}
    W_ci(["CI-uitslag"])
    E_o(["Taak klaar (CI-uitslag naar L1, G-11)"])
  end
  subgraph LN_plan["task-planner"]
    T_pl["Taakbrief schrijven (DoR, skills_required)"]
  end
  subgraph LN_test["test-engineer"]
    T_tp["Testplan schrijven (vóór testcode)"]
    T_tst["Criteria toetsen (PASS of FAIL)"]
  end
  subgraph LN_simp["simplicity-guard"]
    T_ts["Testplan toetsen op overbodigheid"]
    T_smp["Eenvoud en scope toetsen"]
  end
  subgraph LN_dev["developer"]
    T_dev["Bouwen met TDD en atomaire commits"]
    C_l3["Herstelronde uitvoeren (L3)"]
  end
  subgraph LN_rev["code-reviewer"]
    T_rev["Code reviewen (frisse context)"]
  end
  subgraph LN_sec["security-reviewer"]
    T_sec["Security toetsen (bij risico-trigger)"]
  end
  subgraph LN_atl["atlas"]
    T_atl["Conformiteit met plan toetsen (bij trigger)"]
  end
  subgraph LN_pr["pr-manager"]
    T_pr["Committen, pushen, PR bijwerken"]
  end
  subgraph P_carlo_lane["Carlo"]
    S_c(["Escalatie ontvangen"])
    T_c{{"Escalatie beslissen"}}
    E_c(["Besluit vastgelegd"])
  end
  subgraph P_gh_lane["GitHub en CI"]
    S_g(["Push ontvangen"])
    T_g["CI draaien en draft-PR bijwerken"]
    E_g(["CI-uitslag"])
  end
  B_gate(["Gate rood"])
  S_o -->|opdracht| T_pl
  T_pl -->|task-brief.md| T_tp
  T_tp -->|testplan| T_ts
  T_ts -->|goedgekeurd plan| T_dev
  T_dev -->|dev-report.md| T_gate
  T_gate --> G_split
  G_split --> T_tst
  G_split -->|brief, diff| T_rev
  G_split --> T_smp
  G_split --> T_sec
  T_tst -->|test-report.md| G_join
  T_rev -->|review-report.md| G_join
  T_smp --> G_join
  T_sec --> G_join
  G_join --> X_ver
  X_ver -->|FAIL, REQUEST_CHANGES, of remarks in laatste taak| C_l3
  X_ver -->|PASS, APPROVE (remarks: carry-over)| T_atl
  C_l3 -->|hersteld en goedgekeurd| T_atl
  B_gate --> C_l3
  T_atl -->|atlas-verdict.md| T_pr
  T_pr --> W_ci
  W_ci --> E_o
  S_c --> T_c
  T_c --> E_c
  S_g --> T_g
  T_g --> E_g
  C_l3 -.->|Decision Inbox: escalatie (na ronde 3)| S_c
  T_atl -.->|DEVIATION_MAJOR of PLAN_GAP| S_c
  T_pr -.->|push, PR-tekst| S_g
  E_g -.->|CI groen of rood| W_ci
```

### L1 Feature-levenscyclus

```mermaid
flowchart LR
  subgraph LN_orch["Orchestratie"]
    S_f(["Feature toegelaten"])
    T_geh["Geheugen controleren"]
    X_geh{"Genoeg?"}
    T_wt["Worktree en branch feat/id-slug maken"]
    C_taak["Taak uitvoeren (L2), per taak"]
    W_bes(["Besluit van Carlo"])
    X_mrg{"Gemerged?"}
    E_ok(["Feature klaar, worktree opruimen"])
  end
  subgraph LN_atl["atlas"]
    T_atl["Feature toetsen aan plan"]
    X_atl{"Atlas?"}
    E_atl(["Naar Decision Inbox: planafwijking (hervatten via m01)"])
    T_rw["Rework-taak toevoegen (gelabeld, binnen scope)"]
  end
  subgraph LN_rev["reviewers"]
    E_pw(["Naar Loop 1 of stoppen (via m01)"])
    T_rev["Feature reviewen (code en security)"]
    X_rev{"Verdict?"}
  end
  subgraph LN_pr["pr-manager"]
    T_ci["Rebasen en CI draaien"]
    T_rdy["Draft-PR op ready zetten (Feature Brief van status-reporter)"]
    M_pr(["PR klaar melden"])
  end
  subgraph P_carlo_lane["Carlo"]
    S_c(["PR klaar"])
    T_c{{"PR beoordelen: mergen of wijzigingen vragen"}}
    E_c(["Gemerged of wijzigingen gevraagd"])
  end
  B_inf(["Infrastructuurfout"])
  B_esc(["Taak gestopt of planwijziging"])
  B_ci(["CI rood of rebase-conflict"])
  S_f --> T_geh
  T_geh --> X_geh
  X_geh -->|toelaten| T_wt
  X_geh -->|wachten| T_geh
  T_wt --> C_taak
  C_taak -->|alle taken klaar| T_atl
  B_inf -->|opnieuw inplannen| C_taak
  B_esc --> E_pw
  B_ci --> T_rw
  T_atl --> X_atl
  X_atl -->|CONFORM, DEVIATION_MINOR| T_rev
  X_atl -->|DEVIATION_MAJOR, PLAN_GAP| E_atl
  T_rev --> X_rev
  X_rev -->|APPROVE (geen open MINOR of NIT)| T_ci
  X_rev -->|REQUEST_CHANGES of open MINOR, NIT| T_rw
  T_ci -->|CI groen| T_rdy
  T_rdy --> M_pr
  M_pr --> W_bes
  W_bes --> X_mrg
  X_mrg -->|ja| E_ok
  X_mrg -->|nee| T_rw
  T_rw -->|nieuwe taak| C_taak
  S_c --> T_c
  T_c --> E_c
  M_pr -.->|notificatie: PR klaar| S_c
  E_c -.->|gemerged of wijzigingsverzoek| W_bes
```

### L3 Herstelronde

```mermaid
flowchart LR
  subgraph LN_orch["Orchestratie"]
    S(["Taak afgekeurd (FAIL, REQUEST_CHANGES)"])
    T_tel["Ronde tellen (state.json)"]
    X_max{"Ronde hoogstens 3?"}
    T_gate["Gate-runner draaien"]
    T_sam["Samenvatting en aanbeveling maken"]
  end
  subgraph LN_dev["developer"]
    T_fix["Bevindingen oplossen (ronde 3: zwaarder model binnen goedgekeurde grens)"]
  end
  subgraph LN_toets["testers en reviewers"]
    T_her["Opnieuw inplannen (telt niet mee)"]
    T_toets["Opnieuw testen en reviewen (dezelfde toetsers, niet de bouwer)"]
    X_ok{"Goedgekeurd?"}
    E_ok(["Terug naar taakcyclus"])
  end
  subgraph LN_carlo["Carlo"]
    T_besl{{"Escalatie beslissen"}}
    X_besl{"Besluit?"}
    E_plan(["Uitgang: planwijziging (Loop 1)"])
    E_stop(["Uitgang: taak gestopt"])
  end
  B_inf(["Crash, geheugen of tokens"])
  B_tim(["Time-out of budget"])
  S --> T_tel
  T_tel --> X_max
  X_max -->|ja| T_fix
  X_max -->|nee: ronde 4| T_sam
  T_fix -->|dev-report.md| T_gate
  B_inf --> T_her
  B_tim --> T_her
  T_her --> T_fix
  T_gate --> T_toets
  T_toets --> X_ok
  X_ok -->|ja| E_ok
  X_ok -->|nee| T_tel
  T_sam -->|Decision Inbox| T_besl
  T_besl --> X_besl
  X_besl -->|extra ronde met opdracht (buiten de teller)| T_fix
  X_besl -->|plan wijzigen| E_plan
  X_besl -->|stoppen| E_stop
```

### Orkestratie: toelating, hervatten, pauze en noodstop

```mermaid
flowchart LR
  subgraph LN_carlo["Carlo"]
    S_p(["Carlo pauzeert"])
    S_n(["Carlo drukt noodstop"])
  end
  subgraph LN_orch["Orchestratie"]
    S_hervat(["Loop hervat na onderbreking"])
    S_go(["Go gegeven (startpoort)"])
    T_stand["Stand lezen (state.json, event-log)"]
    T_laatste["Laatste voltooide stap bepalen"]
    T_kies["Ready-features kiezen (geen Draft)"]
    X_ov{"Overlap voorspeld?"}
    T_geh["Geheugen controleren"]
    X_geh{"Genoeg?"}
    C_l1["Feature starten (L1), parallel per feature"]
    E_l1(["Feature gestart; volgende feature via nieuwe toelating"])
  end
  subgraph LN_beh["Wachtrij en beheer (script)"]
    T_ser["In wachtrij zetten (serialiseren)"]
    W_vrij(["Lopende feature klaar"])
    W_wacht(["Wachten"])
    T_pz["Lopende stap afronden en stand bewaren"]
    E_p(["Gepauzeerd, hervatten op commando"])
    T_nd["Alle sessies en processen stoppen"]
    E_n(["Alles gestopt"])
  end
  S_hervat --> T_stand
  T_stand --> T_laatste
  T_laatste --> T_kies
  S_go --> T_kies
  T_kies --> X_ov
  X_ov -->|ja| T_ser
  X_ov -->|nee| T_geh
  T_ser --> W_vrij
  W_vrij --> T_kies
  T_geh --> X_geh
  X_geh -->|toelaten| C_l1
  X_geh -->|wachten| W_wacht
  W_wacht --> T_geh
  C_l1 --> E_l1
  S_p --> T_pz
  T_pz --> E_p
  S_n --> T_nd
  T_nd --> E_n
```

### Backlog-bewaking

```mermaid
flowchart LR
  subgraph LN_scr["Script"]
    S(["Taak afgerond of Ready-voorraad gewijzigd"])
    T_met["Metrics berekenen (runway, dekking, afwijkingen)"]
    X_dr{"Drempel overschreden?"}
    E_geen(["Niets doen"])
    X_open{"Verzoek al open?"}
    E_afk(["Afkoeling: wachten (stijgt de urgentie, dan werkt het script het open item bij)"])
  end
  subgraph LN_pl["atlas en task-planner"]
    T_cov["Plandekking beoordelen"]
    T_dor["Omvang en Definition of Ready beoordelen"]
  end
  subgraph LN_rep["status-reporter"]
    T_br["Advies bundelen in één Decision Inbox-item"]
    X_urg{"Urgentie rood?"}
    T_push["Actief melden (buiten rustige uren niet)"]
  end
  subgraph LN_carlo["Carlo"]
    T_besl{{"Beslissen (niet-blokkerend, met aanbeveling)"}}
    X_bes{"Besluit?"}
    E_niets(["Niets, verfijnen of binnen plan uitbreiden"])
    E_l1(["Nieuw slice-plan: Loop 1 starten"])
    E_pz(["Loop pauzeren"])
    W_cond(["Voorwaarde bereikt"])
  end
  S --> T_met
  T_met --> X_dr
  X_dr -->|nee| E_geen
  X_dr -->|ja| X_open
  X_open -->|ja| E_afk
  X_open -->|nee| T_cov
  T_cov --> T_dor
  T_dor --> T_br
  T_br --> X_urg
  X_urg -->|ja| T_push
  X_urg -->|nee| T_besl
  T_push --> T_besl
  T_besl --> X_bes
  X_bes -->|niets| E_niets
  X_bes -->|plan| E_l1
  X_bes -->|pauze| E_pz
  X_bes -->|later| W_cond
  W_cond --> T_met
```

### Vragen aan Carlo: gebundeld en asynchroon

```mermaid
flowchart LR
  subgraph LN_ag["Agent"]
    S(["Vraag of onduidelijkheid"])
    T_zelf["Zelf beantwoorden uit code, docs en logboek"]
    X_rest{"Nog vragen over?"}
    E_geen(["Doorgaan zonder vraag"])
  end
  subgraph LN_orch["Orchestratie, reporter"]
    T_pak["Vragenpakket maken: vraag, waarom, standaardantwoord, blokkerend?"]
    T_post["In Decision Inbox plaatsen (vragenbudget)"]
    X_risk{"Risicovol of onomkeerbaar? (per vraag)"}
    E_blok(["Blijft blokkeren, rood melden"])
    T_aan["Doorgaan op standaardantwoord, markeren als aanname"]
    T_log["Besluit in besluitenlogboek vastleggen"]
    E_ok(["Niets wordt twee keer gevraagd"])
  end
  subgraph LN_carlo["Carlo"]
    T_ant{{"Pakket beantwoorden of laten staan"}}
    X_ant{"Beantwoord?"}
    S2(["Carlo start zelf een sessie"])
    C_grill["Interactief grillen (design system, slice-plan)"]
  end
  S --> T_zelf
  T_zelf --> X_rest
  X_rest -->|nee| E_geen
  X_rest -->|ja| T_pak
  T_pak --> T_post
  T_post --> T_ant
  T_ant --> X_ant
  X_ant -->|ja| T_log
  X_ant -->|nee, geen reactie| X_risk
  X_risk -->|ja| E_blok
  X_risk -->|nee| T_aan
  T_aan --> T_log
  T_log --> E_ok
  S2 --> C_grill
  C_grill --> T_log
```

### UI-route: ontwerp goedkeuren vóór bouwen

```mermaid
flowchart LR
  subgraph LN_orch["Orchestratie en task-planner"]
    S(["Taak met ui_impact minor of major"])
    X_ds{"Design system goedgekeurd?"}
    E_blok(["Blocked: design system ontbreekt"])
    T_br["Design brief schrijven"]
    T_gate["UI-gates: a11y, 3 viewports, console, budget"]
  end
  subgraph LN_ui["ui-designer"]
    T_ont["Ontwerp maken binnen het design system"]
    X_maj{"major?"}
  end
  subgraph LN_carlo["Carlo"]
    T_goed{{"Ontwerp goedkeuren (screenshots per viewport)"}}
    X_ok{"Akkoord?"}
  end
  subgraph LN_dev["developer"]
    T_bouw["Bouwen volgens goedgekeurd ontwerp"]
  end
  subgraph LN_dr["design-reviewer"]
    T_dr["Design review en screenshots voor en na"]
    X_dr{"Verdict?"}
    E_ok(["Terug naar taakcyclus"])
  end
  S --> X_ds
  X_ds -->|nee| E_blok
  X_ds -->|ja| T_br
  T_br -->|design brief| T_ont
  T_ont --> X_maj
  X_maj -->|ja| T_goed
  X_maj -->|minor: voor en na in Feature Brief| T_bouw
  T_goed --> X_ok
  X_ok -->|ja| T_bouw
  X_ok -->|nee, hoogstens 3 rondes| T_ont
  T_bouw --> T_gate
  T_gate --> T_dr
  T_dr --> X_dr
  X_dr -->|APPROVE| E_ok
  X_dr -->|REQUEST_CHANGES (L3)| T_bouw
```

### Release-handoff naar eigen server

```mermaid
flowchart LR
  subgraph LN_rm["release-manager"]
    S(["Feature gemerged door Carlo"])
    T_rm["Release-readiness voorbereiden: migratie, rollback, smoke-plan"]
  end
  subgraph LN_carlo["Carlo"]
    T_gng{{"Go of no-go voor productie"}}
    X_gng{"Go?"}
    E_nogo(["No-go: staging terugdraaien, naar Decision Inbox"])
  end
  subgraph LN_dep["Deploy-script (eigen server)"]
    T_stg["Naar staging uitrollen"]
    T_sm["Smoke-test draaien"]
    X_sm{"Smoke geslaagd?"}
    T_rb1["Staging terugdraaien"]
    E_fail(["Naar Decision Inbox: smoke mislukt"])
    T_prod["Naar productie uitrollen (feature flag bij risico)"]
    T_mon["Monitoren in afgesproken periode"]
    X_mon{"Gezond?"}
    E_ok(["Release klaar"])
    T_rb2["Rollback uitvoeren"]
    E_rb(["Teruggedraaid, naar Decision Inbox"])
  end
  B_stg(["Uitrol mislukt"])
  B_prod(["Uitrol mislukt"])
  S --> T_rm
  T_rm -->|release-plan| T_stg
  T_stg --> T_sm
  T_sm --> X_sm
  X_sm -->|ja| T_gng
  X_sm -->|nee| T_rb1
  T_rb1 --> E_fail
  T_gng --> X_gng
  X_gng -->|go| T_prod
  X_gng -->|no-go| E_nogo
  B_stg --> T_rb1
  B_prod --> T_rb2
  T_prod --> T_mon
  T_mon --> X_mon
  X_mon -->|ja| E_ok
  X_mon -->|nee| T_rb2
  T_rb2 --> E_rb
```

