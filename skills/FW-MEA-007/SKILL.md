# SKILL: FW-MEA-007 After-Action Review (AAR) v0.1.2

## F1 Header block
FW ID: FW-MEA-007 | Framework: After-Action Review (AAR) | Author credit: United States Army, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.2 | Master: FW-MEA-007 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4 (the Framework Study Master template)
Scope statement, on the skill's face: this skill produces only the Master's own output, an after-action review record for one finished event, specified at F3. The Master limits the framework to that scope. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the checks and carried items the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: US Department of the Army, Training Circular 25-20, A Leader's Guide to After-Action Reviews, 30 September 1993. PDF verified on the title plus pdf route on 2026-12-20 (title page, readable text layer, printed page numbers, 35 PDF pages, whole circular).
Evidence labels: [A] author statement in the pinned circular, [C] author's case, [I] interpretation, [P] named secondary material, [AID] local completion. Every sourced rule carries its locator. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない, or わからない, never filled in. The four question compression of the AAR is [P] secondary summary form and is never presented as the circular's own wording. Direct quotes need the pinned circular and stay under 15 words.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
Field 1 Event and intent: the event reviewed (name, dates), what was supposed to happen (the objective, the plan, and the standard or target set before the event, with its source: plan document, brief, or not supplied), and who took part in the event and in the review.
Field 2 What happened: a summary of the event in the order it happened, facts only, each fact tied to a record (sales record, post log, booking book, or a named participant's observation). Opinions and reasons do not appear in this field.
Field 3 Key issues: for each important difference between Field 1 and Field 2, the difference stated plainly, why it happened as the discussion established it (marked as agreed, or as one view where the discussion did not agree), and whether it is a strength to sustain or a weakness to improve. Differences with no established reason are written as reason not established.
Field 4 Sustain list: each strength to keep, stated as the specific behaviour or step to repeat, not as praise.
Field 5 Improve list: each weakness to fix, stated as the specific change, with a named owner and the next event or date where it will be applied and checked.
Field 6 Excluded and unresolved: points raised but not established, facts not supplied, and what this review does not decide (including any grading of a person, which an AAR never produces).
Credit line: the last element of every output is the exact credit line below.
出典：United States Army, Training Circular 25-20, A Leader's Guide to After-Action Reviews, 30 September 1993.
<!-- END OUTPUT SPEC -->
The six fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
INV1 Is the intent in Field 1 the one set before the event, or marked not supplied with the limit stated in Field 6?
INV2 Does Field 2 contain facts only, in order, each tied to a record or a named observation, with no reasons inside it?
INV3 Does every Field 3 issue state a difference between Field 1 and Field 2, with its reason marked agreed, one view, or not established?
INV4 Are strengths and weaknesses both covered, with each strength stated as a repeatable behaviour in Field 4?
INV5 Does every Field 5 improve item trace to a Field 3 issue and carry a named owner and a next event or date?
INV6 Does the output grade no person, assign no blame, and present nothing as the circular's wording except short quotes with locators?
INV7 Does the output import no excluded framework, and does the credit line close the framework output character exact?
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Scrum or sprint retrospective presented as this framework; Kaizen or PDCA presented as this framework; a one person written postmortem presented as this framework; grading, ranking, or blaming a person inside the review; the four question compression presented as the circular's own wording; root cause tools (five whys, fishbone diagrams) presented as part of this framework; any claim that holding an AAR guarantees improvement.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions; D10 and D11 bind on the six F3 fields in order; D17 binds on any reason declared agreed without the discussion state marked; D19 binds on invented intents, facts, or reasons; D5 and D13 bind on layer order and on keeping the output a review record, not a promotion plan.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: the full framework output first, unchanged in substance, ending with the prescribed credit line. Then, in a separate bounded container stated as not the Master's content, the 3 line box and the plain explanation block.
The framework output: the six F3 fields in order, then the credit line character exact as the last element.
The 3 line box: three lines only, the decision or conclusion first, what not to do stated early, at most 2 numbers.
The plain explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear. A word whose everyday meaning in the reader's trade differs from the intended meaning is written out as the event itself.
Exclusions are surfaced early: what the framework says not to do for this case appears in the reader layers or in the opening of the framework output, as guidance for this case.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, invariant numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7 order)
Confirm the event is finished; if nothing has finished, stop. Introduction and rules: state that this is not a critique, no one is graded, everyone who did the work may speak. Review the objective and intent from the pre event record, or mark it not supplied and carry the limit. Summarise what happened in order, facts only, each tied to a record or a named observation. Discuss the key issues: for each difference, establish why, mark agreed, one view, or not established, and sort strength or weakness. Agree the sustain list as repeatable behaviours and the improve list with an owner and a next event for each item. Close with the summary linking both lists to the next event, and name the follow up check at that event. Conflicting accounts of a fact stay both in Field 2, marked as not agreed.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill-gemini-cure2.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-MEA-007-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill_v011.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
