# SKILL: FW-MEA-017 Customer Equity (CLV-CAC cohort payback) v0.1.2

## F1 Header block
FW ID: FW-MEA-017 | Framework: Customer Equity (the customer equity test) | Author credit: Robert C. Blattberg and John Deighton, in the exact credit line at F3 | Skill version: v0.1.2 | Master: FW-MEA-017 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/FW-MEA-017/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field customer equity and cohort payback reading at F3. The plain block at F8 is a chartered explanatory layer: separate container, stated on its face as explanatory and not the Master's framework content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as measurement and checking steps. The cohort payback computation is an AID derivation from the primary's contribution and retention structure, marked as such; the Rust, Zeithaml and Lemon three driver model is excluded, never imported.

## F2 Source pin
Pin: Blattberg and Deighton, "Manage Marketing by the Customer Equity Test", Harvard Business Review, July-August 1996, Reprint 96402 (held primary: definition page 137, curves and closed form inserts pages 139 and 142, worked example pages 138 to 140, guidelines pages 140 to 144), held as recorded in source-gate-record.md; marked secondary: the aggregate sum of lifetime values definition and CAC payback practice points, each marked SECONDARY wherever used; the cohort payback computation marked [AID] derivation. Labels: [A] primary, [P] secondary, [I] inference, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Cohort and acquisition cost: the cohort definition (acquisition period and channel or program), the number of prospects targeted and the number acquired, the total acquisition spend for the cohort, and the acquisition cost per acquired customer (total acquisition spend divided by customers acquired, shown as a division). Where the case gives spend per prospect $A and an acquisition rate a instead, the cost per acquired customer is $A divided by a, shown. Any of these the case does not supply is written "not supplied", and no later field may silently use it.
Field 2. Per period contribution: the per period margin per surviving customer (contribution toward fixed costs, never revenue), the per period retention spend per surviving customer where the case separates it, and the net contribution per surviving customer per period (margin minus retention spend per surviving customer), each with its source in the case. A figure stated in revenue is refused here and the run holds until a contribution figure is supplied.
Field 3. Retention: the retention rate per period, stated either as the cohort's observed survival from period to period as the case supplies it, or as one constant rate, in which case it is marked as an assumption, not an observation; plus, where a spending balance reading is made, the retention ceiling and the acquisition ceiling as supplied, or "not supplied".
Field 4. Cumulative payback (AID derivation from the primary's contribution and retention structure): the expected contribution per acquired customer in each period (the Field 2 net contribution multiplied by the share of the cohort still present in that period, the first period counted at the full acquired cohort), the cumulative sum per acquired customer after each period, and the payback period: the first period in which the cumulative sum reaches or passes the Field 1 acquisition cost per acquired customer. Where retention is a constant r below 1, the lifetime sum is the net contribution divided by (1 minus r); if that lifetime sum is at or below the acquisition cost, the verdict is NEVER, stated as such, with the lifetime sum shown. A payback figure computed without retention, as net contribution multiplied by a period count, is not a cohort payback and is refused.
Field 5. Discounted value and customer equity: the discount rate d, or "not supplied", in which case every discounted figure in this field is held and only Fields 1 to 4 are reported. With d supplied: the discounted cumulative contribution per acquired customer after each period (each period's expected contribution divided by (1 plus d) raised to that period's number, the first period counted as period 1), the discounted payback period on the same first crossing rule, the discounted lifetime value per acquired customer (for constant r, the net contribution divided by (1 plus d minus r)), the customer equity per acquired customer (discounted lifetime value minus the Field 1 acquisition cost), and the cohort customer equity (the per acquired figure multiplied by the number acquired, shown as a multiplication).
Field 6. Balance reading and decision: which single lever, among lowering the acquisition cost, raising retention, and raising the net contribution, changes the payback period or the customer equity most on this case's own numbers, with the recomputation shown for at least two levers; then one decision (keep acquiring cohorts of this kind at this cost, hold acquisition of this kind and gather the named evidence, or stop acquiring this kind because it never pays back or its customer equity is negative); and the next evidence step. No spending level beyond the case's supplied figures is recommended as a number; a new spending level is the owner's decision, gated on this reading.
Field 7. What this does not show: one or two sentences naming what this run cannot establish, drawn from the case: why customers stayed or left, the value of customers never acquired, proof that the acquisition program caused the contribution, or any figure for a period beyond the supplied retention evidence where retention was observed rather than assumed.
Credit line, written exactly as the last line of every output: 出典：Robert C. Blattberg and John Deighton, "Manage Marketing by the Customer Equity Test", Harvard Business Review, July-August 1996, Reprint 96402 (primary: customer equity definition, the acquisition and retention curves, the closed form, and the worked example); cohort payback computation marked as an AID derivation, and the aggregate lifetime value definition marked secondary, as recorded in FW-MEA-017 Master v1.0.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CE1. Are cohort, counts, spend, and the cost per acquired customer stated as a shown division, with gaps written "not supplied"?
- CE2. Is the contribution margin minus retention spend on one stated basis, and is any revenue figure refused?
- CE3. Is retention stated as observed survival, or as a constant rate marked as an assumption, with ceilings carried where a balance reading is made?
- CE4. Is the cumulative payback built period by period with the cohort shrinking by retention, and read at the first crossing?
- CE5. Where the lifetime sum is at or below the acquisition cost, is the verdict NEVER, with the lifetime sum shown?
- CE6. Are discounted figures stated only where the discount rate is supplied, and is the discounted payback never earlier than the undiscounted one on the same stream?
- CE7. Are customer equity per acquired customer and per cohort shown as their arithmetic?
- CE8. Are at least two levers recomputed on the case's own numbers, and does the decision match the payback and equity fields?

## F5 Exclusions
The Rust, Zeithaml and Lemon three driver model (value equity, brand equity, relationship equity) as this framework's content; brand equity valuation; the lifetime value to acquisition cost ratio presented as a payback period; payback computed on revenue; payback computed without retention; blended acquisition cost folding returning or reactivated customers into a new cohort's CAC without stating it; individual customer level prediction models (Pareto/NBD, BG/NBD) presented as this framework; any universal payback benchmark in months; firm valuation beyond the customer base.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections, no marketing plan, no tactic brief. A hold or a NEVER verdict is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the seven fields, D17 on any keep decision for a NEVER or negative equity cohort, D19 on every figure (must trace to case facts or a shown division, multiplication, or period sum).

## F8 Reader layers
Order ①, ②, ③. ① three lines: conclusion in one sentence, one action this week, what to decide today; at most 2 numbers. ② the seven fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方, plus the reader's likely worry answered; at most 3 numbers, at most 3 jargon terms explained at first use. Plain wording: お客さん一人を連れてくるのにかかったお金, 残してくれる利益, 翌年も残ってくれる割合, 元を取るまでの年数.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive upload owed to the coordinator's batch worker.

## Procedure
Master section 7 order: fix the cohort and cost per acquired customer, fix the contribution on one basis, state retention, build the cumulative payback period by period, discount only where the rate is supplied, recompute two levers and decide, state the limits.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 5 (AID 5, of which 2 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-MEA-017-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 5 (MRKTR 5, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
