---
name: documenten-bijwerken
description: Change a document without a copy, read only what you need, and notice when a document your work rests on has changed. Use for every document change and at the start of every step that builds on a document.
---

# Documenten bijwerken

Goal: one valid version per document, less writing and reading. Git keeps every version, so no copy next to the document. Output to the user is Dutch.

## Reading
1. Read only a document's header first: status and version.
2. Read only the rows or sections your step needs: find them by ID or heading (Grep) and read only that part. Read the whole document only if your step judges the whole.
3. Note in your work (final message or contextverslag) the version it rests on: `<bestand> v<versie>`, e.g. "requirements.md v1.3".

## At the start of every step
1. For each document your work rests on, read only the version.
2. Equal to your note: continue.
3. Higher: look only at the difference: wijzigingshistorie lines since your version, or `git diff` / `git log -p` on the file if you have Bash. If it touches your work, process it or ask a question. Update your note.

## Changing an approved document
1. **Find affected rows.** Read the whole document and linked documents. Find all rows the change touches, with their ID.
2. **Voorstel.** Put only those rows in one file `voorstel-<document>-<korte naam>.md` next to the document. Per row: ID, current text, new text; also new and obsolete rows. At the top: the version of the valid document the voorstel rests on.
3. **Akkoord.** The user's open questions belong to the voorstel (`vragen-en-akkoordrondes`). Until akkoord the valid document doesn't change.
4. **Apply after akkoord.** The owner replaces only the voorstel's rows, row by row (Edit), raises the version and adds one wijzigingshistorie line: "<korte naam> (voorstel, akkoord <datum>)". Never rewrite the whole document.
   - If the document changed after the voorstel (other version than at the top of the voorstel), stop and compare. If that change touches the same rows, it becomes a question.
5. **Check.** In your final message ask for a check by the light variant (socrates-licht / atlas-licht); the caller starts it. It compares old and new: only the voorstel's rows changed, exactly as approved. If it deviates, repair.
6. **Rejection.** The valid document stays as is. Adjust the voorstel and submit new open questions.
7. **Report.** One line in your final message: "<document> v<oud> → v<nieuw>: <korte naam>". If another agent now has work depending on those rows, name that agent; the caller passes it on.
8. The voorstel gets status `Verwerkt in <document> v<versie>`.

## A concept
Edit a concept in the same file. Note: a change voids open questions about that document; resubmit them.

## Don't
- Make a copy next to the valid document (`v0xx-`, `-v2`).
- Put history in the document: it's in git, plus one wijzigingshistorie line per change.
- Change the valid document before akkoord.
- Write in another agent's document; put it as a one-line request to the owner in your final message.

## Existing copies
Put at the top: `Vervallen – geldend is <document> v<versie>`. Don't delete: other documents may refer to them.
