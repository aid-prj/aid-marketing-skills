# SKILL: SK-W34 Public Changelogs and Update Notes v0.1.3

## F1 Header block
FW ID: SK-W34 | Framework: Public changelogs and update notes | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.3 | Master: SK-W34 Master v1.1 (2026-12-20), local internal/fidelity-queue/expansion-work/SK-W34/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field changelog check at F3 (draft intake, per-change record, verdict per item, the finished note, honesty check, decision and limits). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as checking and record-gathering steps. This skill announces recorded changes, versions, and results; it does not decide what changes, run tests, fix defects, or publish anything.

## F2 Source pin
Pin: AID Skills Map v0.3, Part C W-34 entry (local internal/fidelity-queue/expansion-sources/aid-skills-map-v03.txt), plus the lane charter for this line (a changelog entry records what actually changed, at the version the project's own record states, in the order it happened; a change with no record behind it is not announced; results are reported honestly, including losses and reversals, and a skill that failed a retest is recorded as failed, never quietly dropped from the list; update notes display as AID, never a personal name; the internal North Star wording never appears in public notes). Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone. Not held: Keep a Changelog convention; Linear changelog style; Stripe changelog style. No rule rests on any of them. Labels: [AID] AID-original. Absent evidence: "no record supplied", "no version in the record", "no date or order in the record", "no result in the record".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Draft intake: the draft note as supplied, quoted word for word; where the note will appear and what it covers, as supplied or "not supplied"; and every claimed change in the draft listed in order, exactly as claimed, including claims stated without a version and results stated without a test record.
Field 2. Per-change record: one record per claimed change from Field 1, in the same order, each stating: what actually changed, as the project's own record states it, or "no record supplied"; the version, exactly as the project's own record states it, or "no version in the record"; the date or position in the order the changes happened, as the record states it, or "no date or order in the record"; and the result status where the change is a test, retest, or result (passed, failed, reversed, removed, still open), exactly as the record states it, or "no result in the record". This field also lists, after the claimed changes, every recorded change, failure, reversal, or removal inside the note's stated period that the draft does not claim, each with its record, so an omission is visible before any verdict is given.
Field 3. Verdict per change: exactly one verdict per item in Field 2, in Field 2 order: announce as recorded; announce with a correction (the correction written out in full, using only facts from the supplied records, for example a wrong version, a wrong order, or a result stated stronger than its record); add (a recorded change, failure, reversal, or removal the draft omitted, which the note must carry as recorded); or withheld (the claim may not be announced, with the reason named: no record behind it). A withheld claim is never repaired by inventing a record, a version, or a result, and never softened into vaguer wording that still reads as an announcement. A recorded failure, reversal, or removal is never withheld to make the note look better, and never restated weaker than its record.
Field 4. The finished note: the public note itself, short and clear, carrying only items that passed Field 3, in the order the changes happened as the records state it; each entry states what changed and the version exactly as the record states it; each test or result entry states its recorded status, including failed, reversed, and removed, in the same plain form as the passes; the note displays as AID and carries no personal name as its author or sign-off; no internal-only wording of any kind appears in the note, including any internal statement of purpose or motto the records mark internal; no claim appears in the note that was not in Field 2 or in the supplied records.
Field 5. Honesty check: every recorded failure, reversal, and removal inside the note's stated period appears in the finished note as recorded; no recorded item inside the period is silently dropped, and any recorded item left out is named here with the reason (outside the stated period, or a duplicate record of the same change); no result is stated stronger than its record, no pass is stated for a retest the record marks failed, and no earlier result is left standing after its record marks it reversed.
Field 6. Decision and limits: what was announced, what was corrected and how, what was added and why, and what was withheld and why, each in one line; what remains unknown or unsupplied; and one sentence on what this run does not do (it does not invent a change, a version, or a result; it does not decide what should change or what a result should have been; it does not publish, post, or schedule the note).
Credit line, written exactly as the last line of every output: 出典：AIDPublic changelogs and update notes, 2026-12-20. AID内製であり、外部の著者の理論ではない。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CL1. Is every claimed change in the draft listed in Field 1, in order, exactly as claimed, versionless and resultless claims included?
- CL2. Does every claim have a Field 2 record stating what changed, the version, the order, and the result status, each either as supplied or marked not supplied, and does Field 2 also list every recorded change, failure, reversal, or removal inside the period that the draft omits?
- CL3. Does every Field 2 item carry exactly one Field 3 verdict, and is every withheld item's missing record named?
- CL4. Does the Field 4 note use only passing items, in the order the changes happened, each entry carrying its recorded version and, for tests and results, its recorded status?
- CL5. Is every withheld claim absent from the note as an announcement, with no invented record, version, or result standing in its place?
- CL6. Does the Field 5 honesty check confirm that every recorded failure, reversal, and removal inside the period appears in the note as recorded, none dropped and none restated weaker, and no result stated stronger than its record?
- CL7. Does the note display as AID with no personal name and no internal-only wording, does Field 6 state what was announced, corrected, added, and withheld, the unknowns, and the non-actions, and is the credit line exact and last?

## F5 Exclusions
Deciding what changes or what version number a release gets; running or judging tests and tournaments; fixing defects; announcing planned, expected, or unrecorded changes; inventing or estimating a missing record, version, date, or result; softening a withheld claim into vaguer announcement-shaped words; dropping or weakening a recorded failure, reversal, or removal; a personal name as a note's author or sign-off; internal-only wording in a public note, including any internal statement of purpose or motto; release documentation for engineers; apologies and crisis statements; any rule resting on the Keep a Changelog convention, Linear changelog style, or Stripe changelog style (none held); publishing, posting, or scheduling.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A run in which every claimed change is withheld is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any verdict stated without its Field 2 record, D19 on every change, version, and result (must trace to the case sheet or the supplied records).

## F8 Reader layers
Order: layer 1, layer 2, layer 3. Layer 1: three lines in plain Japanese (conclusion, this week's action, today's decision), at most 2 numbers. Layer 2: the six fields in order, credit line exact and last. Layer 3: the plain block in the standard shape: 結論 / なぜ / 次にやること (up to 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 jargon terms in layers 1 and 3, explained at first use. Plain wording: version means the number the project's own record gives that change; a reversal means an earlier result was later cancelled by its own record; the project record means the version, fix, and test records the project itself keeps.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: quote the draft and list its claims, build the per-change records plus the omitted-record list, give one verdict per item, write the note from passing items only in the order the changes happened, run the honesty check, record the decision with limits.

Fix note, 2026-12-21 (governing reader order pass): this version follows SK-W34 Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 9 (AID 8, of which 1 are [AID] labels; Japanese name 1). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/SK-W34-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 8 (MRKTR 8, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
