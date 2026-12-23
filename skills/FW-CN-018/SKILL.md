# FW-CN-018 Copy Editing, skill v0.1.3

Header: FW ID FW-CN-018. Framework name: Copy Editing. Author credit: The Chicago Manual of Style on manuscript editing and Amy Einsohn, The Copyeditor's Handbook (levels of edit), as prescribed by Master FW-CN-018 v1.1. Skill version: v0.1.3. Master: local settled Master v1.1, 2026-12-21 (Drive Doc ID recorded with the upload record).

## Source pin
The held basis is the secondary and practitioner basis pinned in Master section 0: the Chicago Manual range of manuscript editing and Einsohn's mechanical list, levels (Handbook page 12 as cited), and four basic procedures, all held through the Copy editing article on Wikipedia retrieved 2026-12-20. Evidence labels follow the Master: [A] author source, [C] author case, [I] interpretation, [P] practitioner or secondary, [AID] local design. Absent evidence is written not supplied, never filled in.

## Mandatory output rules
BEGIN OUTPUT SPEC (Master section 2S, verbatim in the skill)
Output order in every run: first the 1 box (section 16 layer 1), then the full framework output (layer 2), then the plain-explanation block (layer 3). The framework output carries exactly these fields, in this order:
1. Edit decision line: the level chosen (light, medium, or heavy), the style basis named for this text (a named style guide, a house style sheet supplied with the brief, or internal consistency only), and what this run will not do.
2. Edited text: the full text after editing, with every change at the chosen level applied. No partial text.
3. Change log: a table with one row per change, columns Location, Category, Before, After, Reason. Category is one of: mechanical, grammar and usage, consistency, clarity at the chosen level.
4. Query list: every point the editor must not fix alone, numbered, each written as a question to the author. Facts, numbers, names, and unclear meaning always go here, never into the edited text as a silent change.
5. Style sheet entries: each consistency decision made in this run, written as the form to use from now on in this text, with the place it was decided from.
6. Remaining risks: each fact, number, or name that could not be confirmed from the brief, marked as unconfirmed, or the single line: none beyond the query list.
7. Credit line, exactly: Framework: Copy Editing, after The Chicago Manual of Style on manuscript editing and Amy Einsohn, The Copyeditor's Handbook (levels of edit).
END OUTPUT SPEC

## How to run
1. Read the brief: reader, purpose, deadline, style basis. No style basis named means internal consistency only, stated in the edit decision line.
2. Read the whole draft once without editing. Choose light, medium, or heavy from the draft's condition and the brief, and record the choice before editing. No instruction on level means light, stated as a default.
3. Edit in passes at the chosen level only: mechanical (spelling, punctuation, capitalization, numbers form, abbreviations, hyphenation), grammar and usage (rules that are not open to preference, while respecting the author's correct choices), consistency against the style sheet built during the run, and at medium or heavy a clarity pass (sentences a first reader could take two ways, overlong sentences, words carrying no meaning).
4. Log every change in the change log as it is made. The moment a point can only be settled by the author (a fact, a number, a name, an unclear meaning), stop on that point and write it as a numbered query. Never guess it into the text.
5. Finish the style sheet entries and the remaining risks, add the credit line exactly as prescribed, and run the runtime self-check. The self-check runs and its result is recorded with the build records; it is never reproduced in any output.

## Elements in brief
Level of edit; mechanical editing; grammar and usage; clarity at the chosen level; queries; style sheet. Full definitions, edges, and failure modes are in the Master, sections 3, 6, and 9.

## Exclusions, named (Master section 13.3)
Developmental and substantive restructuring of argument or structure; proofreading of laid-out pages; line editing as a separate creative pass beyond the chosen level; ghostwriting or writing new material; fact verification against outside sources; the detailed rules of any named style guide. Output may not import anything on this list. Excluded work (developmental restructuring, proofreading, new writing) is named as not done in the edit decision line. Where a case asks for other excluded work, the edit decision line names it as not done and the framework output still delivers the copy edit at the chosen level.

## No additions rule
The skill produces only the output in the mandatory output rules. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The plain layers are the chartered explanatory layer of the AID template: they sit in their own bounded containers, they are explanatory and not the Master's framework content, nothing in them is presented as the Master's content, they do not distort the framework output, and their next steps stay inside the Master's scope as checks and author answers.

## Plain layer drafting rules
Layer 1 opens with the decision. Layer 3 (結論, なぜ, 次にやること, スタッフへの伝え方) claims no more than layer 2: no upgraded certainty, no added fact or number, no added cause, no promised outcome. Every hard term is explained in its sentence at first use. No placeholder survives. A word whose everyday meaning in the reader's own trade could reverse the intended meaning is written out as the event itself. Next steps in the plain layer are only checks, log reviews, and author answers that the framework itself calls for; where a step names a decision only the owner can make, it is named as the owner's decision and later steps wait on it.

## Deviation classes checked in the build sweep
D1 to D21 from the prevention pack were checked against this skill and its outputs at build time; the result is recorded in the gate record. Particular care on this line: D7 credit line exact, D9 excluded imports, D10 and D11 the prescribed fields complete, D19 no invented facts, D21 no internal tags or self-check text in any output.

## Custody
Every change is a new version saved as a new Doc beside the old. This is v0.1.0, the first skill for this line.

## Runtime self-check list (Master section 13.1, reproduced for the builder; run at the end of every output, recorded with the build records, never reproduced in any reader facing output)
SC1. The level was chosen and named before editing, and no change exceeds that level.
SC2. Every change appears in the change log with its category, before, after, and reason.
SC3. No fact, number, name, or meaning was changed silently; each such point is in the query list.
SC4. The author's wording and voice are preserved wherever the chosen level does not require a change.
SC5. Consistency decisions are recorded in the style sheet entries, and the same form is used throughout the edited text.
SC6. Excluded work (developmental restructuring, proofreading, new writing) was not done; each is named in the edit decision line as not done.

Fix note, 2026-12-21 (governing reader order pass): this version follows FW-CN-018 Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 1, of which 1 are [AID] labels; Japanese name 1). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-CN-018-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
