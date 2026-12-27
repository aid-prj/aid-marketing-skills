---
name: google-brand-lift
legacy_id: FW-EXP-008
description: "Plan and interpret a Google Brand Lift study to measure incremental awareness, consideration, and brand preference."
version: "0.1.6"
---

# Google Brand Lift

## F1 Header block
FW ID: FW-EXP-008 | Framework: Google Brand Lift | Author credit: Google, in the exact credit line at F3 | Skill version: v0.1.5 | Master: FW-EXP-008 Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Google Brand Lift design, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Google Ads Help, About Brand Lift (G1), Set up Brand Lift (G2), Understand Lift measurement statuses and metrics in Google Ads (G3), read first-hand 2026-12-20; locators in Master source-gate. Labels: [A] Google primary documentation, [S] secondary cross-check, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Campaign, product or brand, and survey metrics: the campaigns grouped under one product or brand, up to three metrics chosen before launch from ad recall, awareness, association, consideration, favorability, purchase intent, and a custom metric, the survey question for each metric, the advertised brand entered as the preferred answer beside up to three competitor brands, and the positive response defined in advance for each metric.
Field 2. Exposed and baseline groups and survey responses: the exposed group (people who have seen the ads) and the baseline group (people who were eligible to see the ads but did not see them because the ad was not shown), both shown the same survey, with exposed responses, baseline responses, and total responses reported per metric.
Field 3. Lift figures, stated separately for each metric: baseline positive response rate, exposed positive response rate, absolute lift (exposed rate minus baseline rate), relative lift (absolute lift divided by the baseline rate), headroom lift (absolute lift divided by one minus the baseline rate), lifted users (the survey gap extended to the campaign reach; not necessarily unique users), and cost per lifted user (total campaign cost divided by lifted users), each with its confidence interval and certainty of lift where supplied.
Field 4. Response sufficiency and study status: total responses against Google's required response table for the detectable absolute lift claimed, the study status (a reported lift figure, not enough data, or no lift detected), and a hold on any lift claim while responses are below the required range for that lift size.
Field 5. Validity and contamination checks, before any decision: the baseline group could actually be built (no targeting of people who already viewed the ad, including video sequence audiences whose members already saw an earlier ad), no outside exposure to the same or similar creative that could contaminate the baseline group, competitor answers comparable to the advertised brand, the advertised brand entered as the preferred answer, the measured scope matching the creative (product creative measured at product level, not brand level), and targeting, geography, and survey language wide and matched enough to collect responses.
Field 6. Result and decision: each metric's lift figures with uncertainty, one decision (continue, adjust creative or targeting and rerun, or hold for more responses), and one sentence on what the result does not show, including that Brand Lift measures perception survey answers, not clicks, purchases, or sales.
Credit line, written exactly as the last line of every output: 出典：Google, "Brand Lift", Google Ads Help (About Brand Lift; Set up Brand Lift; Understand Lift measurement statuses and metrics), read 2026-12-20.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- BL1. Are the groups exposed versus eligible baseline, both shown the same survey?
- BL2. Were up to three metrics and the positive response for each fixed before launch, with the brand as preferred answer beside comparable competitors?
- BL3. Are absolute, relative, and headroom lift each computed with its own denominator and stated separately?
- BL4. Are lifted users marked as an estimate extended to reach, not necessarily unique, and cost per lifted user computed from total cost?
- BL5. Do total responses reach Google's required range for the lift size claimed, and is the study status named honestly?
- BL6. Was baseline buildability checked, with no prior-viewer targeting and no outside creative contamination?
- BL7. Does the decision weigh cost per lifted user and uncertainty, and state that perception answers are not purchases or sales?

## F5 Exclusions
Before-and-after surveys as lift; exposed-only reports as lift; clicks, impressions, views, purchases, or sales as outcomes; Conversion Lift (FW-EXP-007); Search Lift; holdout and ghost ad designs; re-engaging lifted users; invented response thresholds; menu paths, strength labels, and country budget minimums as rules.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any continue decision, D19 on every rate (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 広告を見た人, 広告を見られるはずだったのに見なかった人, 答えの差.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix metrics and survey, confirm baseline buildability, run, check response sufficiency, run validity checks, compute lift figures, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-008-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[AID] 小規模事業者が「YouTube広告で店名やブランドを覚えてもらえたか知りたい」と相談した場合、F3に入る前に次の4点だけを確認する。不足は「未確認（not supplied）」と明記して進める：
1. 実施予定または実施中の動画広告（YouTube等）の予算と配信期間。
2. 測りたい変化（認知、記憶、検討、指名検索のいずれか1つ）。
3. 対象エリアと想定リーチ規模（全国か、商圏内か）。
4. 手元にある指標（指名検索数、来店時アンケート、広告管理画面の数値）。

## Unverified & Honesty Gate（未確認データの扱い）
[AID] Google Brand Lift には最低出稿額・最低アンケート回答数の要件があり、個人店舗や小規模予算では実行条件を満たさない場合が多い。要件未達のときに架空のリフト数値やアンケート結果を書いてはならない。「未確認（最低出稿・サンプル要件未達）」と正直に伝え、小規模でも実行できる代替確認（Googleビジネスプロフィールの指名検索推移や来店時「どこで知りましたか」集計）を提案する。
## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-008-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.

## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Aligned stale title version (v0.1.0) and header version (v0.1.3) to v0.1.4, added a 4-question Solo-Owner Minimum Intake, and added an Unverified & Honesty Gate flagging minimum spend/survey thresholds honestly instead of fabricating Brand Lift results. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-EXP-008` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Google Brand Lift / ブランドリフト（Google）
- **Subject:** Testing by comparing
- **Core question:** Did our video ad change what people say?
- **Template slide count:** 5
- **Visual layout and drawing structure:** two groups get the same question on a phone, with the answer that counts marked before the start; then one bar of 100 people for each question: said so anyway, added by the video, room left

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
