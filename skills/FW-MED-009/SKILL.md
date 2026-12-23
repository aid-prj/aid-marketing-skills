# SKILL: FW-MED-009 Marginal ROAS v0.1.2

## F1 Header block
FW ID: FW-MED-009 | Framework: Marginal ROAS | Author credit: no originating author; the exact credit line at F3 carries the SECONDARY basis mark | Skill version: v0.1.2 | Master: FW-MED-009 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/FW-MED-009/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's five-field Marginal ROAS budget change decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation and checking steps.

## F2 Source pin
Pin: SECONDARY basis, cross-checked 2026-12-20: Aluminar, "Incremental ROAS and Marginal ROAS", Measurement Field Manual (S-S1); Vexpower, "Marginal ROAS (mROAS) vs Average ROAS, Explained" (S-S2); Plaid Testing, "Marginal ROAS: When the Next Ad Dollar Stops Paying" (S-S3). Full record in source-gate-v2.md. No originator primary held or claimed; no page numbers claimed. Labels: [secondary] for all framework rules, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Current spend and revenue basis: the channel, the current spend amount and the period it covers, the revenue figure that goes with that spend, and the revenue basis stated exactly as supplied (incremental revenue measured against a holdout or a model, or attributed or store revenue, which is not incremental), each with its evidence state (supplied in the brief, or "not supplied"). An average ROAS (revenue divided by spend at the current level) may be shown here for contrast only; it never decides Field 5.
Field 2. Marginal ROAS and its method: the marginal figure, and how it was obtained on the supplied facts, in one of three stated forms: (a) the finite difference between two spend levels, (revenue at the higher level minus revenue at the lower level) divided by (higher spend minus lower spend), with both levels, both revenue figures, and the arithmetic shown; (b) a response curve slope or an elasticity multiplied by the average incremental return, with the curve or elasticity source the brief supplies named; or (c) "not supplied", where the brief gives only one spend level and no curve or elasticity. A marginal figure may never be replaced by the average ROAS, invented, or read at a spend level far from the levels the brief supplies without that distance being stated.
Field 3. Break-even ROAS: 1 divided by the contribution margin before advertising, with the margin stated as supplied in the brief and the arithmetic shown (for example a margin of 0.40 gives a break-even of 2.5). Where the margin is not supplied, Field 3 records "not supplied" and no comparison is made; the rule that a marginal ROAS below 1.0 loses money is never used as the comparison line, because it holds only at a margin of 100 percent.
Field 4. Validity check: three flags, each stated present or absent on the supplied facts. Flag A, average used as marginal: the brief offers only an average ROAS (or a platform reported ROAS) for the change decision, with no marginal figure of any stated form. Flag B, basis mismatch: the revenue behind the marginal figure is attributed or total revenue while the figure is presented as incremental, or the two spend levels mix channels, periods, or revenue bases. Flag C, stale or out of range: the marginal figure is read far outside the spend levels actually observed, or the curve or step it came from predates a change the brief states (new creative, a new offer, a new product, a fresh audience, or a peak or sale period inside the measurement window), so it describes a curve the channel may no longer sit on. Any flag present is carried into Field 5, never dropped.
Field 5. Decision: one decision only (raise the budget in one stated step of the size the evidence supports, where the Field 2 marginal figure is above the Field 3 break-even and no Field 4 flag is present; keep the budget at the current level, where the marginal figure is at about break-even and no flag is present; lower the budget toward the last spend level whose marginal return was at or above break-even, where the marginal figure is below break-even and no flag is present; or hold, where the marginal figure or the margin is not supplied, or any Field 4 flag is present), what is explicitly not done and why, and the next evidence step inside this framework's scope (supplying the second spend level by a step change, supplying the margin, or re-measuring at the current spend range). A budget may never be raised on an average ROAS alone, and a marginal figure below break-even may never be presented as a reason to raise.
Credit line, written exactly as the last line of every output: 出典：Marginal ROAS（限界ROAS）。本スキルは二次資料に基づきます（SECONDARY basis: cross-checked measurement sources, 2026-12-20）。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SP1. Does Field 1 state the channel, current spend, period, revenue, and its basis exactly as supplied, with the average shown for contrast only or its absence stated?
- SP2. Does Field 2 state the marginal figure with its form and arithmetic shown, or record "not supplied", with no average substituted?
- SP3. Does Field 3 compute break-even as 1 divided by the supplied margin with arithmetic shown, or record "not supplied", with no comparison against 1.0 as the line?
- SP4. Does Field 4 state Flags A, B, and C each present or absent, and is any stale or out-of-range figure flagged rather than used silently?
- SP5. Does Field 5 give one decision only, under the flag and comparison rules, with what is not done and the next evidence step inside scope?
- SP6. Does the output decide no excluded question (keep-or-stop verdict, model fitting, bidding target, creative change) inside any field?
- SP7. Is a hold, where it occurs, delivered as a complete output with its evidence steps?
- SP8. Is the credit line exact, carrying the SECONDARY basis mark, and the last line of the output?

## F5 Exclusions
Keeping or stopping a whole channel; platform reported ROAS as a decision figure; media mix modelling and curve fitting itself; bidding targets and platform automation settings; creative, offer, product, or audience changes as the decision; budget splits across channels decided inside one output; any universal benchmark for a good marginal ROAS; success guarantees.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the five fields, D17 on any raise decision, D19 on every marginal figure (must carry its two levels and basis, or be held).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② five fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording from Master section 15d.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive upload is the coordinator's batch worker.

## Procedure
Master section 7 order: fix the current level and its basis, fix the marginal figure and its form, compute break-even, run the three flags, decide under the flag and comparison rules with exclusions named and the next evidence step.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-MED-009-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
