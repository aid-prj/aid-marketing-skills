# SKILL: FW-EXP-007 Conversion Lift v0.1.4

## F1 Header block
FW ID: FW-EXP-007 | Framework: Conversion Lift | Author credit: Gordon, Zettelmeyer, Bhargava and Chapsky, in the exact credit line at F3 | Skill version: v0.1.4 | Master: FW-EXP-007 Master v1.0 (2026-12-20), local ~/workspace/fidelity-queue/expansion-work/FW-EXP-007/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Conversion Lift design, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Gordon et al., Kellogg working paper April 12, 2018 (Marketing Science 2019), verified first-hand, pages in Master source-gate. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Campaign and conversion outcome: the campaign as a whole, the conversion outcome (purchase, registration, or key page view) with numerator, denominator, and measurement window, fixed before the run.
Field 2. Study population and random assignment: the targeting rules that define the study set, the split proportion, assignment at the individual user level tied to identity so a user stays in one group, and the opportunity set (users in the study set for whom the focal campaign entered at least one auction).
Field 3. Test, control, and counterfactual: test users are eligible to be shown the campaign; control users are never shown it; when the focal campaign would have won an auction for a control user, it is replaced at the last moment by the auction runner-up, so control users see the full distribution of ads they would have seen without the campaign.
Field 4. Estimands, stated separately: the intent-to-treat effect (test conversion rate minus control conversion rate, over all assigned users in the opportunity set), the effect on the exposed (the intent-to-treat effect divided by the share of test users actually exposed), lift (that effect divided by the exposed users' counterfactual conversion rate), and incremental conversions. Exposed versus unexposed comparisons are never reported as lift.
Field 5. Design numbers and validity, fixed or checked before any decision: split, window, smallest lift worth acting on and the sample or power basis or "not supplied", balance and randomization checks, exposure rate in test, zero exposure in control, no sharing or spillover between groups, and no mid-run change that touches one group only.
Field 6. Result and decision: each estimand with its uncertainty, the guardrail or cost figure if supplied, one decision (scale, do not scale, or hold and rerun), and one sentence on what the result does not show, including that it is conditional on the market conditions and other channels running during the study.
Credit line, written exactly as the last line of every output: 出典：Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science 2019 (Kellogg working paper, April 12, 2018).
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CL1. Was assignment random at user level and identity-persistent?
- CL2. Was control exposure zero, with runner-up substitution?
- CL3. Is the opportunity set defined as fixed before reading?
- CL4. Is ITT computed over all assigned, never exposed versus unexposed?
- CL5. Is ATT, if reported, ITT divided by the true exposure rate, with exclusion and no-spillover assumptions stated?
- CL6. Is lift on the exposed counterfactual (control) rate, with uncertainty, validity, and limits?
- CL7. Does the decision match validity and power facts, holding where they fail?

## F5 Exclusions
Before-and-after comparisons; exposed versus unexposed as lift; attribution models as lift; geo experiments (FW-EXP-002); generic holdouts and ghost ads as substitutes (FW-EXP-003); brand lift surveys; platform product names, interfaces, defaults; invented baselines or power figures.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any scale decision, D19 on every rate (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: くじ引きのように分ける, 実際に広告を見た人, 分けられた全員で比べる.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix outcome, population and split, substitution, formulas, design numbers and validity, run, compute ITT then ATT and lift if assumptions hold, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-007-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[AID] 小規模事業者が「広告を出して本当に売上が増えたか確かめたい」と相談した場合、F3の実験設計に入る前に次の4点だけを短い1往復で確認する。欠けている項目は「未確認（not supplied）」として進める：
1. 検証したい広告・施策と月間予算（例：Instagram広告 月3万円）。
2. 増やしたい成果（予約数、来店数、購入数など1つ）と直近の月間件数。
3. 広告を出さない比較群（ホールドアウト）を媒体側で作れるか、またはオフ期間・別エリアで分けられるか。
4. すでに手元にある計測データ（媒体管理画面の数字、POSや予約台帳の実数）。

## Unverified & Honesty Gate（未確認データの扱い）
[AID] 小規模店舗の広告件数では、統計的に有意なリフト検証に必要なサンプル数（検出力）を満たさないことが多い。検出力やリフト率を推測で計算して「効果あり」と断定してはならない。サンプル不足や比較群なしの場合は「未確認（検出力不足・検証条件未達）」と正直に宣言し、予算を溶かさずに確かめる現実的な代替案（例：2週間の広告停止前後比較や専用クーポンコードの追跡）を提示する。
## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-007-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.

## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Bumped title and header to v0.1.4, added a 4-question Solo-Owner Minimum Intake for small ad budgets, and added an Unverified & Honesty Gate requiring an honest underpowered/unverified call instead of fabricated lift estimates. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
