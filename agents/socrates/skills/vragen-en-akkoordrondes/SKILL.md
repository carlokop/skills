---
name: vragen-en-akkoordrondes
description: Shared rules for submitting and approving via open questions in the final message, check and follow-up check (nacontrole), the session between agents with a running context report, product questions to the user, counting rejections and escalating via the caller. Use at every user approval, every question between agents, every step with a grill moment and every rejection.
---

# Vragen en akkoordrondes

Shared skill for Socrates, Atlas and Morpheus (and for client projects). Output to the user is Dutch.

## Purpose
One place for four parts: submitting and approving, questions and grill sessions between agents, rejection, and the grill session with the user at the initial steps.

## The mechanism
You work as subagent: you cannot ask the user or other agents anything in between. Everything goes via your final message and the caller (the main session). If the assignment names a plan work folder (plan-werkmap), write your documents and the context report (contextverslag) there, at the absolute path from the assignment:
1. **The maker** puts the questions in his final message: numbered, one sentence each, advice and what happens on no, and stops (status "wacht op antwoorden").
2. **The caller** first has the work checked by the gate's checker: the light variant (socrates-licht / atlas-licht), or Atlas for Morpheus' item concepts. Findings go back to the maker until the result is "volledig gecontroleerd". After 2 check rounds in a row without progress (no finding resolved), the caller puts it to the user; after his decision the count restarts. For the item concepts Atlas has the last word on technical points; after 2 check rounds, or on a non-technical conflict, the user decides.
3. **The caller** asks the user the questions in a question dialog (vragendialoog): at most 4 per dialog, recommended option first. If the dev-loop runs (build or test), he asks them as a message and the planning of that slice waits for the answer.
4. **The caller** returns the answers literally to the maker, with the date, and reports an approval explicitly.
5. **The maker** processes the answers. If an answer deviated from your advice, the caller has the processing checked first by the gate's checker (nacontrole: is each deviating answer processed well, and was no new choice overlooked?), with the same exit as in step 2. If the processing yields a new choice, that becomes a new question, not a rejection. Set status to `Goedgekeurd` only after the explicit approval and, if there was one, the nacontrole.

A question to another agent works the same: a **request to the other** in your final message; the caller starts the other and returns the outcome. A session between Socrates and Atlas is one fixed session with one running report; the caller passes each message literally. The caller keeps the counts of rounds, rejections and blockades in the chain state (`docs/stand-van-de-keten.md`, in the plan-werkmap if present).

## De grill-momenten
A session occurs where context first passes from one party to the other and nothing is recorded that can serve as contract. One session per moment; it also covers the next steps of the same executor building on the same context.

| Moment | Executor with | About | Also covers | Via |
| --- | --- | --- | --- | --- |
| at the analysis (new project) | Socrates with the user | plan, business, domain, vision, project type, "nu" and "later", core | vision, page list, core | open questions in final message |
| at the use cases (new project) | Socrates with the user | use cases and acceptance criteria | | open questions in final message |
| at Atlas' review (new project) | Atlas with Socrates | enough to design on? | | request to the other |
| at the architecture choice | Atlas with the user | stack, hosting, budget, growth | | open questions in final message |
| at analysis of a wish | Socrates with the user | requirements of the wish, design need | page briefs of the wish | open questions in final message |
| at use cases of a wish | Socrates with the user | use cases of the wish | | open questions in final message |
| at review of a wish | Atlas with Socrates | use cases and briefs of the wish | | request to the other |
| at architecture change, only if architecture or profile changes | Atlas with the user | why the architecture or profile changes | the new profile ADR | open questions in final message |
| at working out the tasks (per slice) | Morpheus with Atlas | work packages, classes and methods, dependencies | the item concepts and processing of Atlas' review | request to the other; the caller bundles the questions |

Steps of the user himself, passing on and reporting, checking, counting and keeping lists are no fixed session. If a question still arises there, it goes as question between agents (werkwijze 3) and is a grill session.

## Open vragen voor de gebruiker (akkoordvorm)
Applies to all agents and client projects.
1. **Choices, not documents.** The user gets short questions. Per question: one sentence, your advice, and what happens on no. Phrase so that "ja" accepts your advice. No maximum number of questions; the caller divides them over dialogs of at most 4.
2. **Complete.** Every choice and assumption you filled in yourself becomes a question in your final message. Before submission the caller has your work checked by the gate's checker; by the questions only "volledig gecontroleerd" stands, or what is still missing.
3. **Not in the questions or messages to the user:** which skills do what, evidence, check rounds, counts, revisions, and codes (FR, UC and the like) without explanation. Add a code only if explained in plain words.
4. **No approval on views** (page, overview, diagram) of content already approved. You do check them. If a view deviates from the content, that becomes a question.
5. **At most one screen** per message to the user. Full documents remain, for the agents and reference; refer to them by path, do not paste them.

The rounds and rejection count (werkwijze 9) and the context report stay internal: not in what the user reads.

## Trigger
A maker submits a document or package (analysis package, direction, technical design, page design); an agent has a question; an agent starts a step with a grill moment and has open points after reading; or the user rejects a document.

## Input
The document or question, the step's context with the documents it builds on, and the earlier answers the caller returned.

## Output
A submitted document or package with numbered open questions per choice in the final message; a request to the right receiver with the rounds; a confirmed context report (only if something was discussed); a count of rounds without progress or rejections per document; or an escalation to the caller.

## Werkwijze
1. **Submit.** The document is a file at the project's document location, for agents and reference; give the path in your final message. The user does not get it to judge: he gets **short questions about the choices** you filled in yourself (see "Open vragen voor de gebruiker"). Each approval is a series of numbered open questions in your final message, one per choice. Approval of all questions of a document is approval of that document: the caller reports it explicitly and then you set status `Goedgekeurd`. Approval of the **direction** and the **page design** has several makers: each maker puts his own questions in his final message; the caller reports the package approved only when every question has an answer. A design the user made himself gets no questions; only the questions about the briefs go along. The context report does not belong with the questions. For a change to an approved document the questions belong to the proposal, not the current document (`documenten-bijwerken`). Approval of all questions approves the proposal, after which the owner carries it through.
2. **Start of a step with a grill moment.** Read the input first. If you then have no open points, there is no session, no question and no context report.
3. **Ask questions.** Determine the receiver with the routing table: requirements and page briefs → Socrates; (technical) design → Atlas; order → the user; design of a page or pattern → the designer (now the user), as open question in your final message. The main session is also asker: a question about a work package at the check of the concepts (ACT-02.54 and ACT-02.61) goes to Atlas. Morpheus is asker when making the items (ACT-02.11): his questions about a work package go to Atlas, in one session per slice; the caller bundles them. If an answer of Atlas changes the model, Atlas first updates the implementation plan. Developers, testers and reviewers are also askers: an implementation question goes to Atlas; a design deviation the reviewer sees goes to Atlas; a new component without design goes to the designer (now the user). In each round ask **all questions answerable now**, numbered, each with a recommended answer; look up facts yourself. Put them as request to the receiver in your final message and stop (status "wacht op antwoorden"); the caller starts the receiver and returns the answers. A review by Atlas works this way too.
4. **Answer and decide.** The receiver answers every question and decides only in his own field: Socrates on the intent of the requirements, Atlas on the design. A choice neither may make goes to the user:
   - **Product choice** that changes nothing approved yet: ask it directly as question to the user in your final message (the receiver who must give the answer, or the asker at his own point). The caller asks it at once and resumes you with the answer; the session continues. Such a question gets no check beforehand and does not count as round. The answer becomes binding in the approval of the document it goes into.
   - **Change of something approved:** the owner of that document drafts a change request (wijzigingsverzoek); it goes with check beforehand along a separate approval.

   Whether an answer asks a product choice or a change is decided by the receiver; if the user is the receiver, by the asker.
5. **Judge and count.** The asker judges per point whether it is decided and whether the round had progress (at least one point decided). Whether open points remain and whether there were 2 rounds without progress is decided by the asker. If open points remain, a next round follows: a new request via the caller. Only a round **without** progress counts; the caller records the count in the state. After 2 rounds in a row without progress the asker escalates via the caller to the user: in his final message the open points, both positions and his advice. If the receiver does not respond, it is a blockade: report to the caller (status "geblokkeerd").
6. **Context report (contextverslag).** The asker keeps one running report per session in `contextverslag.md` at the project's document location (in the plan-werkmap if the assignment names it), updated after each round. When no open points remain, he finishes it. Per session one section with: (1) what is established and the source, (2) what was decided in the session and by whom, (3) what went to the user and the outcome, (4) the documents with version. The receiver confirms the report or adds: the asker asks that in his final message, the caller puts it to the receiver and returns the answer. That the receiver is the checker is deliberate: his confirmation is the check, no separate checker is added. Whether the report is correct is decided by the receiver. An addition is a new round: a "nee" counts in the count (werkwijze 5); the asker judges the addition and if he adopts it, there is progress. The next step reads the report as input.
7. **Session with the user.** In the form of `grilling` and with the same rules. As subagent you prepare the round: all questions answerable now, numbered, each with a recommended answer, in your final message; the caller asks them. The last question is: "Klopt dit contextverslag?". That is **not an approval**. With the user nobody counts rounds. If he does not answer, your status stays "wacht op antwoorden".
8. **Review by Atlas.** One fixed session of Atlas with Socrates, with the same running report (werkwijze 6). Each review round is a new assignment to Atlas, with the report as input. Within a review round the caller resumes the same Atlas with Socrates' answers; Atlas judges them and updates the report. The caller resumes Socrates per round with Atlas' remarks. At most 2 review rounds; then the user decides.
9. **Count rejections.** Count rejections per document, also within a package. The caller records the number in the state. At the 3rd rejection of a document you stop and report an escalation to the caller, who puts the options to the user. In a package a document that is only updated along counts no round; if you then reject it, that does count.
10. **After an escalation decision** the count restarts.

## Quality criteria
- The open questions are only about choices, each with one sentence, advice and consequence on no; the gate's checker has checked completeness before submission; the message fits one screen.
- After the 2nd rejected revision of a document an escalation follows; in a question loop or grill session also after 2 rounds in a row without progress.
- Each question has one receiver and blocks the asker's work.
- Each round contains all questions answerable now, each with a recommended answer.
- A remark without decision does not count as rejection.
- Each session ends with a confirmed context report or an escalation; without open points no session and no report. The report is updated after each round.
- After an answer that deviates from the advice the processing is checked before status Goedgekeurd.
- A product choice is not decided by agents; it goes directly as question to the user.

## Tools and templates
The routing table from werkwijze 3; a final message of at most one screen; the context report template (four parts); for each approval numbered open questions, one per choice.

## Dependencies
`grilling` (the form of the session with the user). `grilling` itself does not change: per round all questions whose conditions are established, numbered and each with a recommended answer; done when the user confirms agreement. Context report and count come from this skill.

## Example
The user answers the questions about the domain model with no for the third time. Atlas does not revise again but reports an escalation in his final message to the caller, with the three rejections; the caller puts the options to the user. Example question: "Mag een klant meerdere adressen hebben? Advies: ja. Bij nee: één adres per klant en een extra adres vraagt een nieuwe klant."
Grill session: Atlas reviews the webshop use cases and asks Socrates in round 1 five numbered questions, each with a recommendation, e.g. "1. Wat gebeurt er in UC-03 als de betaling mislukt? Aanbeveling: de bestelling blijft open en de klant ziet een foutmelding." Question 4 ("mag een klant korting krijgen?") is a product choice and goes via the caller to the user. When all points are decided, Atlas writes the context report; Socrates confirms it via the caller.
