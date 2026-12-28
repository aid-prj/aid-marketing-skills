---
name: workflow-reporting
legacy_id: WF-07
version: "0.1.3"
description: "Step 7 of the AID campaign workflow: report results against what was expected before launch, with limits. Use after a campaign has run."
---

# Workflow: Reporting

## F1 Header block
FW ID: WF-07 | Framework: 07 Reporting (AID-original workflow skill) | Author credit: AID, in the exact credit line at F3 | Skill version: v0.1.3 (closed-loop Chain 1 return routing, 2026-12-28) | Master: WF-07 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field report at F3 (decision and route, results against the pre-launch observables, main page numbers, stuck points and behaviour measures, limits, recommendations as inputs to 08 Iteration). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observations and checks plus naming the owner's decision at 08 Iteration as the owner's. The three-route ending is this line's chartered multiple-choice ending, tied to the chain. Boundaries: WF-02 sets observables and strategy; WF-06 launches and records; 08 Iteration decides and approves changes. This skill does none of those jobs.

## F2 Source pin
Pin: the WF-07 row recorded as approved on 2026-12-20 with amendments, an AID authoring record (approval record and drafted row, local, see source-gate.md). AID-original: no external author, book, or framework. Labels: [APPR] approved row, [AID] AID-original design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Decision and route: the decision first, in one sentence, then exactly one ending route, chosen from keep, adjust the plan, or reopen the strategy (back to WF-02), and what that route hands on and to which step. No second route is chosen, and no change is decided in this field or anywhere in the report.
Field 2. Results against the pre-launch observables: every observable exactly as written down before launch in the launch record, each with its target or predicted value stated separately from its observed value, its numerator and denominator or unit, its comparator or reference, its measurement window, and its result (met, not met, or not measurable, with the reason). No number, measure, or target first chosen after launch appears in this field or anywhere in the report; a request to use one is refused in this field, with the refusal and the requested number's exclusion both stated.
Field 3. Main page numbers: at most 3 numbers, each drawn from Field 2 or Field 4, each with its unit and window, chosen because each one changes the decision in Field 1. Every other number stays in Field 2 or Field 4.
Field 4. Stuck points and behaviour measures: the stuck points readers reported, in the readers' own topics, with the count of reports for each topic where the launch record gives one; and, for AID's own channels, the behaviour measures from the launch record: completed skill runs as one count and reader stuck-point reports as a separate count. Completion and comprehension are kept as separate counts and are never merged, averaged, or presented as one figure; a completed run is never reported as understood.
Field 5. Limits and what was not measured: each observable that could not be measured and why, each deviation from the plan named in the launch record and what it does to the comparison, and each confound or unknown that limits what Field 2 can claim. A claim Field 2 cannot support is withheld here, not softened.
Field 6. Recommendations as inputs to 08 Iteration: each recommendation stated as an input for 08 Iteration to decide, tied to the Field 2 result or Field 4 stuck point it rests on. The report recommends; it does not approve, schedule, or enact any change. The owner receives the report; changes are approved at 08 Iteration, not inside the report.
Credit line, written exactly as the last line of every output: Credit: AID.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- RP1. Is Field 1 first, with the decision in one sentence and exactly one route, its hand, and its receiving step?
- RP2. Does Field 2 report every pre-launch observable exactly as written, target and observed separate, with unit or numerator and denominator, comparator, and window?
- RP3. Is every number first chosen after launch absent from the whole report, and is any request to use one refused in Field 2 with the exclusion stated?
- RP4. Does Field 3 carry at most 3 numbers, each from Field 2 or Field 4, each with unit and window?
- RP5. Does Field 4 carry the stuck points as reported, and, on AID channels, completed runs and stuck-point reports as two separate counts, never merged, with completion never presented as comprehension?
- RP6. Does Field 5 state every not measurable result and reason, every named deviation and its effect, and withhold every claim Field 2 cannot support?
- RP7. Does Field 6 state recommendations only as inputs to 08 Iteration, with nothing approved, scheduled, or enacted in the report?
- RP8. Does the output end with the plain block, then the three-route ending with exactly one route marked, then the credit line exact and last?

## F5 Exclusions
Setting or changing observables after launch; reporting against any number first chosen after launch; merging completed runs and stuck-point reports into one figure; presenting completion as comprehension; approving, scheduling, or enacting changes inside the report; setting strategy; more than 3 numbers on the main page; any personal name or internal ID in the credit line; any rule resting on the measurement skills' own Masters (they supply method, not this output shape).

## F6 No additions rule
Only the F3 output in F8 order. No extra sections, no dashboard, no change plan. A refusal of a post-launch number sits inside Field 2, not in an added note.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on the route choice (it must rest on Fields 2, 4, and 5 together), D19 on every number (must trace to the launch record).

## F8 Reader layers
Order in every output: Fields 1 to 6 in order (Field 1 is the decision, first), then the plain block as a separate closing container, then the three-route ending with exactly one route marked as the report's route, then the credit line exact and last. Plain block shape, standard form: 結論 / なぜ / 次にやること (up to 3, this week, in scope as observations and checks, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 numbers in the plain block. Plain block claims nothing Fields 1 to 6 do not support.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, gate language, rule numbers, or builder commentary in reader output. Internal step codes appear only where the chain hand itself requires them (the receiving step of a route), never as apparatus.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: read the observables exactly as written before launch, measure each in its own unit and window, write Field 2 with any refusal inside it, write Field 4 with the counts kept separate, write Field 5, choose at most 3 main page numbers, set exactly one route in Field 1, write Field 6 as inputs, close with the plain block, the three-route ending, and the credit line.

## Post-Decision Feedback Loop (AID routing layer, v0.1.3, 2026-12-28)

This section is an AID routing layer added in v0.1.3. It does not add to, remove from, or reorder the F3 six-field output, F4 self-check, or F5 exclusions, which stand as issued.

When reporting campaign or strategy outcomes in Chain 1:
1. Cross-check the pre-launch observables in Field 2 against the locked Commitment Record in decision-journal-and-kill-criteria (predictions, load-bearing governing assumptions, leading indicators, and pre-agreed kill/rollback criteria), supported by after-action-review and pdca-pdsa-cycle where the case needs structured learning.
2. Whenever observed results invalidate a load-bearing governing assumption or trigger a pre-agreed kill/rollback criterion, set the Field 1 ending route to reopen the strategy (back to workflow-strategy) and explicitly flag the broken governing assumption and triggered criterion in Field 6 (inputs to workflow-iteration) for immediate return to decision-journal-and-kill-criteria (Review Record) and Stage 0 double-loop-learning.

## Changelog

- v0.1.2: settled WF-07 skill against WF-07 Master v1.0.
- v0.1.3 (2026-12-28): added frontmatter version field in parity with F1, replaced the reviewer seat name in the F2 source pin with "recorded as approved" so the file passes the document check, and added the Post-Decision Feedback Loop routing layer linking outcome reviews that invalidate governing assumptions or trigger kill criteria directly to decision-journal-and-kill-criteria and Stage 0 double-loop-learning via workflow-iteration. F3, F4, and F5 unchanged; no earlier content removed.
