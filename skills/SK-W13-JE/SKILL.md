# SKILL: SK-W13-JE Line Editing and AI-Tell Removal (Japanese-writer variant) v0.1.2

## F1 Header block
FW ID: SK-W13-JE | Framework: Line editing and AI-tell removal | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.2 | Master: SK-W13-JE Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/SK-W13-JE/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field editing output at F3 (claims record, tell and drift inventory, edited text, claim preservation check, defendability pass and flags, decision). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as editing and checking steps. JE variant only: the translationese classes and the defendability pass live in this file; the EN variant is a separate line and file with none of that material. The drift classes and the defendability pass are referenced from SK-W36 and SK-W18, both passed lines, and are not rebuilt here.

## F2 Source pin
Pin: channel drafting plan 2026-12-20, Section 5.5, SK-W13 entry; Natural Japanese Gate, internal/custom-skills/natural-japanese/SKILL.md; SK-W36 lane files (passed); SK-W18 master.md (passed); all read first-hand in this lane, passages in Master source-gate. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Source and claims record: the draft as received, copied in full, and, where a source text exists (the writer's Japanese note or an earlier draft), that source copied beside it. Every claim in the draft is listed with its strength as written (settled, cautious, or unsure), every number and date, and every commitment (a promise, a price, a date, a quantity). Where no source text exists, the source is written "not supplied" and the draft itself is the claim record. Nothing is edited before this field is complete.
Field 2. Tell and drift inventory: every candidate edit listed before any edit is made, each tied to its line and classified as one of: AI tell (generic hype, empty transition, over-smooth parallelism, filler intensifier, vague booster with no named source, stock closing), translationese drift (strength upgrade, generalization, invented detail, subject shift, register shift, referenced from SK-W36 and SK-W18 and not rebuilt here), or wording only (meaning, strength, and subject unchanged). An item that fits no class is not edited.
Field 3. The edited text: AI tells removed or rewritten in plain words, translationese drift restored to the Field 1 source wording, wording-only edits made. Claims are never changed by an edit: strength, numbers, dates, and commitments stay exactly as Field 1 records them. A sentence whose only clean edit would change its claim is left in its source wording and carried to Field 5 as a flag.
Field 4. Claim preservation check: the edited text compared with Field 1 claim by claim. For each claim: strength equal, numbers and dates equal, commitments equal, subject equal. Any difference found is classified by the Field 2 classes, restored to the source, or, where restoration is not possible without the writer, flagged in Field 5. The check result is stated per claim, never as a general pass.
Field 5. Defendability pass and flags: each remaining sentence is one the writer can defend, meaning the writer can say in Japanese where it came from (their own experience or a checked source) and what it does and does not claim (the pass referenced from SK-W36, not rebuilt here). A sentence the writer cannot defend, and every sentence carried from Field 3 or Field 4 whose clean edit would change its claim, is flagged here for the writer with the reason and the exact wording at stake. A flagged sentence is never edited silently, sharpened, softened, or cut by this skill; the writer decides.
Field 6. Result and decision: one decision (release, release with flags for the writer to settle, or return to the writer), the tells removed and the drift restored stated in one line, the flags from Field 5 listed or stated as none, and one sentence on what this edit did not change.
Credit line, written exactly as the last line of every output: 出典：AID
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- LE1. Is Field 1 complete (draft copied, claims with strengths, numbers, dates, commitments; source copied or "not supplied") before any editing?
- LE2. Is every edit in Field 3 inventoried in Field 2 under a named class, with no unclassed edit made?
- LE3. Does the edited text pass the read-aloud standard (no re-read phrase, subjects present, sounds like a person)?
- LE4. Is every drift item restored to the Field 1 source wording, with no invented detail kept?
- LE5. Does Field 4 prove claim preservation per claim (strength, numbers, dates, commitments, subject equal)?
- LE6. Is every claim-changing edit flagged in Field 5 with its reason and exact wording, and none made silently?
- LE7. Was the defendability pass run sentence by sentence, and does Field 6 list every flag or state none?

## F5 Exclusions
Structural revision and reordering of sections; drafting a new text (SK-W36); glossary and register decisions as a standing record (SK-W18); strengthening, softening, or completing a claim for effect; cutting a claim-carrying sentence to remove a tell; settling a flag in the writer's place; growth, posting, and scheduling; EN variant material; any presentation of the sibling lines' methods as this line's invention.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A flag list is part of Field 5 and Field 6, never a separate advice section.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any release decision, D19 on every claim, number, and commitment (must trace to Field 1).

## F8 Reader layers
Order: layer 1, layer 2, layer 3, credit line exact and last. Layer 1: three lines in plain Japanese (conclusion, this week's action, today's decision), at most 2 numbers. Layer 2: the six fields in order. Layer 3: plain block in plain English for English readers: Conclusion / Why / Next steps (up to 3, this week, in scope, with who, when, what, effort and money) / How to say it. At most 3 jargon terms in layers 1 and 3, explained at first use. Plain wording: a tell is a set phrase that marks the text as machine written; drift is a place where the English moved away from the Japanese source; a flag is a mark asking the writer to decide.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: record the claims, inventory by class, edit and restore, prove preservation claim by claim, run the defendability pass and raise flags, decide.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 3 (AID 3, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/SK-W13-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 3 (MRKTR 3, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
