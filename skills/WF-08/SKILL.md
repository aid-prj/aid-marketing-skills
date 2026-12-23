# SKILL: WF-08 08 Iteration v0.4.2

## F1 Header block
FW ID: WF-08 | Framework: 08 Iteration (AID-original workflow skill) | Author credit: AID, in the exact credit line at F3 | Skill version: v0.4.2 | Master: WF-08 Master v1.4 (2026-12-20; v1.1, v1.2 and v1.3 cures 2026-12-20), local internal/fidelity-queue/expansion-work/WF-08/master-v1.3.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field iteration record at F3 (decision and destination, route as received and its basis, the iteration set, what does not change and what is refused, the hand to the destination step, approval and next cycle start). The 3 line opening box and the plain block at F8 are chartered explanatory layers: separate containers, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observations and checks plus naming the owner's approval decision as the owner's. The destination ending is this line's chartered multiple-choice ending, tied to the chain. Boundaries: the reporting step's reports and routes; the strategy step reworks strategy and, with the plan step, sets observables; the plan step rewrites the plan; the launch step launches. This skill does none of those jobs.

## F2 Source pin
Pin: the WF-08 framework row drafted under Claude's WF amendments of 2026-12-20 and the approved the reporting step row that hands work to this step, AID authoring records (approval record, drafted row, and sibling builds, local, see source-gate.md). AID-original: no external author, book, or framework, and no external source is claimed. Labels: [APPR] approved amendments and the reporting step row, [AID] AID-original design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Opening box: must surface the section 13.3 exclusions early in the output.
Field 1. Decision and destination: the decision first, in one sentence, then exactly one destination step, which is the step the route received from the reporting step names: the strategy step when the route is reopen the strategy, the plan step when the route is adjust the plan, or the launch step when the route is keep. No second destination is chosen, and no work belonging to the destination step is done in this field or anywhere in the record.
Field 2. Route as received and its basis: the one route exactly as the reporting step's report states it, the recommendation inputs the report addresses to this step, and the result or stuck point each input rests on, all stated as received. No result is re-measured, no route is re-judged, and no number, measure, or target first appearing at this step enters this field or anywhere in the record. Where the report is not decidable (no route, or an input tied to no result or stuck point), this field names the gap and Field 1 returns the report to the reporting step.
Field 3. The iteration set: every approved change for the next cycle, one by one, each stating what changes, what stays the same, who does it, by when, and with what budget or effort, and the Field 2 input it rests on. On the keep route, the set states the continuation items instead: what continues unchanged, who runs it, and when the next cycle runs. An item with no owner, no time, or no basis in the report is not in the set; it is named in Field 4 instead.
Field 4. What does not change and what is refused: everything material that stays as it is, named; every requested or proposed change that is not approved, with the reason; and every new observable proposed at this step, refused as something this step can set and forwarded as a proposal to the strategy step or the plan step, which are the steps that set observables. Nothing refused here is carried into the set in Field 3 in a softer form.
Field 5. Hand to the destination step: the exact package the destination receives. On reopen the strategy: the findings package for the strategy step, carrying the report's results and stuck points that contradict the strategy, as received. On adjust the plan: the approved changes from Field 3, for the plan step to work into the plan. On keep: the continuation record for the launch step, carrying what continues, unchanged, with the observables as already written down before launch, carried unchanged and never rewritten here. The hand states what the destination is asked to do and what it is not asked to do.
Field 6. Approval and next cycle start: the owner named, the iteration set approved as a set or not, and the next cycle's start as gated on that approval. No approval means no hand is released and no next cycle starts. A change to the set after approval reopens this field and needs the owner's approval again.
Credit line, written exactly as the last line of every output: Credit: AID.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (verbatim from Master section 13.1; run at end of every output, recorded with build, never shown in output)
<!-- BEGIN SELF-CHECK -->
[AID] ID=IT1 | Yes/no question=Is Field 1 first, with the decision in one sentence and exactly one destination, the step the received route names? | Failure behavior=restore the destination the route names and remove any second destination
[AID] ID=IT2 | Yes/no question=Does Field 2 state the route, the recommendation inputs, and their basis exactly as received, with nothing re-measured, re-judged, or newly numbered? | Failure behavior=restore the report's wording and remove any judgment or number of this step's own
[AID] ID=IT3 | Yes/no question=Does every Field 3 item state what changes, what stays, who does it, by when, and with what budget or effort, and rest on a Field 2 input, or, on keep, state the continuation items the same way? | Failure behavior=complete the item from the report, or move it to Field 4 as not carried
[AID] ID=IT4 | Yes/no question=Does Field 4 name what does not change, every change not approved with its reason, and every new observable proposed here refused as settable here and forwarded to the strategy step or the plan step? | Failure behavior=state the refusal and the forwarding plainly, and remove the item from the set
[AID] ID=IT5 | Yes/no question=Does Field 5 hand only the package the one destination needs (findings to the strategy step, approved changes to the plan step, or the continuation record to the launch step), with the observables carried unchanged on keep and never rewritten? | Failure behavior=rebuild the hand for the one destination and restore any observable to its written form
[AID] ID=IT6 | Yes/no question=Does Field 6 name the owner, record the set approved as a set or not, and gate the hand's release and the next cycle's start on that approval? | Failure behavior=mark the hand not released and the cycle not started until the approval is recorded
[AID] ID=IT7 | Yes/no question=Is a report with no route, or an input tied to no result or stuck point, returned to the reporting step with the gap named, instead of decided here? | Failure behavior=write the return and name the gap; decide nothing on the incomplete report
[AID] ID=IT8 | Yes/no question=Do the reader layers claim no more than the framework output, does the output end with the plain block, then the destination ending with exactly one destination marked, then the credit line character exact as the last line? | Failure behavior=rewrite the ending in that order and restore the credit line
<!-- END SELF-CHECK -->

## F5 Exclusions
Re-judging, recalculating, or replacing the reporting step's route or results; setting, changing, or sharpening an observable at this step (forwarded as a proposal to the strategy step or the plan step only); reworking the strategy; rewriting the plan; launching or relaunching work; approving a change that rests on nothing in the report; releasing the hand or starting the next cycle without the owner's approval of the set as a set; more than one destination in a record; any personal name or internal ID in the credit line; any rule resting on the destination steps' own Masters (they receive the hand, they do not supply this output shape).

## F6 No additions rule
Only the F3 output in F8 order. No extra sections, no second destination, no destination step's work. A refusal of a mid-loop observable or of an unsupported change sits inside Field 4, not in an added note.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on every set item (it must rest on a Field 2 input), D18 on the boundaries between this step, the reporting step, and the destination steps, D19 on every number (must trace to the reporting step's report as received).

## F8 Reader layers
Order in every output: the 3 line opening box first, then Fields 1 to 6 in order (Field 1 is the decision, first in the framework output), then the plain block as a separate closing container, then the destination ending with exactly one destination marked as this record's destination, then the credit line exact and last. Plain block shape, standard form: 結論 / なぜ / 次にやること (up to 3, this week, in scope as observations and checks, with who, when, what, effort and money) / スタッフへの伝え方. At most 2 numbers in the opening box and at most 3 numbers in the plain block. Plain block claims nothing Fields 1 to 6 do not support.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, gate language, rule numbers, or builder commentary in reader output. Internal step codes appear only where the chain hand itself requires them (the destination step of a route), never as apparatus.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody is the coordinator's, except the AID Inbox Doc append that routes this line to Claude for approval.

## Procedure
Master section 7 order: read the report exactly as written, check it is decidable (one route, inputs tied to results or stuck points) or return it to the reporting step with the gap named, write Field 2 as received, build the iteration set with owner, time, and budget or effort per item, write Field 4 with the unchanged items, the unapproved changes, and the mid-loop observable refusals and forwardings, write Field 5 for the one destination, write Field 6 gating release on the owner's approval of the set, set Field 1 first in the finished record, close with the plain block, the destination ending, and the credit line.

## Solo mode (AID extension, chartered by Master v1.4 amendment 2026-12-21)

This section is the runtime form of the Master amendment named in its heading. It is AID's extension, not an external author's doctrine, and it does not add to, remove from, or reorder F3, F4, or F5, which stand exactly as issued in this version.

Run solo mode when the reader is the owner and the worker in one person: a small shop owner, a person about to open a business, or a staffer running marketing alone, deciding what changes in their next cycle. In solo mode:
1. Receive only the reader's written measurement note for the cycle just ended. If it states no route, or more than one route, return it and name that as the gap.
2. Carry the route from that note exactly as written, with its basis. Never re-judge it, recalculate it, or swap in a better-sounding one.
3. Build the change list one change at a time, each resting on a named item in the note. A change resting on nothing in the note is refused, and what does not change is listed too.
4. Never set, change, or sharpen an observable here. Send any such proposal back to the reader's strategy or plan page as a separate dated decision, and record the owner, the dated approval line, and the next cycle's start.

The output in this mode keeps the fixed reader order: the 3-line box first, then the full framework output at F3, then the plain block (conclusion, why, next steps up to 3 this week, how to tell the staff), with the credit line exact and last.

## Changelog

v0.4.0 (2026-12-21): reissued against Master v1.4 under the value fix (governed partly read: the settled step reached the solo reader mainly as pipeline paperwork). One addition: the solo mode section, the runtime form of the Master v1.4 amendment of 2026-12-21, marked as AID's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.4.1) differs from the settled version it amends (v0.4.0, file skill-v0.4.0.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 19 (AID 19, of which 9 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/WF-08-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.4.2) differs from the version it reverts (v0.4.1, file skill-v0.4.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 19 (MRKTR 19, of which 9 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
