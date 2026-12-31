---
name: switchback-experiments
description: "Design and analyze Switchback Experiments to measure causal lift in marketplaces and network-effect environments. Use when measuring lift where users affect each other."
version: "0.1.9"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Switchback Experiments

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: switchback-experiments | Framework: Switchback Experiments | Author credit: Bojinov, Simchi-Levi and Zhao, in the exact credit line at F3 | Skill version: v0.1.9 | Master: switchback-experiments Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Switchback Experiments design, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Bojinov, Simchi-Levi and Zhao, Harvard Business School Working Paper 21-034 (2020), verified first-hand, pages in Master source-gate. Labels: [A] primary, [P] practitioner secondary for application context only, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Switchback Experiments** (`switchback-experiments`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design and analyze Switchback Experiments to measure causal lift in marketplaces and network-effect environments):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Unit, interference, and outcome: the single experimental unit (a market, city, platform, store network, or other whole system) named explicitly, the shared resource or channel through which units or users would interfere under a user-level split, and the one outcome with numerator, denominator or unit, and measurement window, fixed before the run.
Field 2. Horizon, period length, and carryover: the total horizon T and the period length, the assumed carryover order m stated as a length of time with its basis (domain knowledge, prior data, or not supplied), and the washout rule that follows from m (which periods after a switch are excluded or never counted as sustained exposure). A design with no stated m, or with periods shorter than m and no washout rule, is held and no effect is claimed.
Field 3. Randomization schedule: the randomization points fixed before the run, a fair coin flip (probability one half) at each randomization point with the assignment held constant between points, the resulting assignment path recorded in full, and balance of treated and control time across times of day and days of week checked. Deterministic alternation is not a switchback schedule.
Field 4. Estimand and estimator, stated separately: the average lag-p causal effect of consecutive treatments with p set equal to m unless a different p is named and justified (the sustained treatment versus sustained control contrast the design can estimate), estimated only from periods whose full carryover window is all treated or all control, using the Horvitz-Thompson estimator weighted by the known assignment probabilities, or a stated design-based equivalent. A raw difference over all periods, including periods just after a switch, is never reported as the switchback effect.
Field 5. Design numbers, inference, and validity, fixed or checked before any decision: number of randomization points and assignments (precision is governed by the number of assignments, not by the number of users or orders), the inference method (exact randomization based p-values, or the finite population central limit theorem with conservative intervals), non-anticipation, no second version of the treatment and no non-compliance, time trends and seasonality handled by the randomized schedule and stated checks, carryover misspecification stated as raising variance and reopening the design if m may be larger, and no mid-run change to the schedule, period length, or outcome.
Field 6. Result and decision: the estimand with its uncertainty, the guardrail or cost figure if supplied, one decision (deploy, do not deploy, or hold and rerun), and one sentence on what the result does not show, including that it estimates the effect of sustained deployment over this horizon and these conditions, not a per-user effect and not an effect under different carryover or market conditions.
Credit line, written exactly as the last line of every output: 出典：Bojinov, Simchi-Levi and Zhao, "Design and Analysis of Switchback Experiments", Harvard Business School Working Paper 21-034 (2020).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SB1. Is the whole unit on one arm at a time, with the interference named?
- SB2. Is the carryover order m stated with a basis, and does the washout or sustained-window rule follow from it?
- SB3. Were randomization points fixed in advance with fair coin flips and the full path recorded?
- SB4. Is the estimand the lag-p sustained contrast with p set to m, estimated only from sustained windows?
- SB5. Is inference design-based, with precision tied to the number of assignments?
- SB6. Are non-anticipation, single treatment version, and no mid-run change checked?
- SB7. Does the decision match the carryover, schedule, and power facts, holding where they fail?

## F5 Exclusions
Deterministic ABAB alternation as randomization; user-level A/B tests under interference; geo experiments (switchback-experiments); conversion lift user-level RCTs (switchback-experiments); before-and-after comparisons; raw all-period differences as the effect; user-level or order-level standard errors; platform product names, interfaces, defaults; invented carryover lengths, power figures, or baselines.
Where this list puts this skill's own name behind geo experiments and conversion lift, it means the separate skills `geo-experiments` and `conversion-lift`.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any deploy decision, D19 on every number (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 時間で切り替えて比べる, 前の時間の影響が残ること, ずっと続けた場合の増え方.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix unit and outcome, horizon, period and m with washout, randomization points and path, estimand and estimator, inference and validity, run, estimate from sustained windows only, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/switchback-experiments-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 1店舗オーナーや小規模サービスが「曜日や週ごとに施策をオン・オフして効果を比べたい」と相談した場合、F3に入る前に次の4点だけを確認する。不足は「未確認（not supplied）」として進める：
1. オン・オフを切り替える施策（店頭POP、タイムセール、配達料設定など）。
2. 切り替え単位と期間（日ごと・週ごと、何週間続けられるか）。
3. 1期間あたりの取引件数と、天気・給料日・連休などの大きな変動要因。
4. 前の期間の効果が次の期間に残るか（常連のまとめ買い・持ち越し効果の有無）。
この4点は、規模や業種にかかわらず、ひとつのまとまり（市場、サービス全体、拠点など）を時間で切り替えるときにも同じように確かめる。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 切り替え回数（期間数）が少ない場合や持ち越し効果（キャリーオーバー）が未確認の場合、統計的な有意差を捏造して断定しない。未測定の分散や持ち越しリスクは「未確認（not supplied）」と明記し、まずは最低限の記録表（日付・オン/オフ・客数・売上・天気メモ）を2〜4週間つける現実的な次の一手を提示する。
記録をつける長さと項目は、その事業の売れ方の周期、前の期間の影響が残る長さ、必要な切り替え回数から決める。上の2〜4週間と項目の並びは一例である。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Aligned stale title version (v0.1.0) and header version (v0.1.3) to v0.1.4, added a 4-question Solo-Owner Minimum Intake, and added an Unverified & Honesty Gate addressing small-shop carryover and low period counts honestly. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `switchback-experiments` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Switchback experiment / スイッチバック実験
- **Subject:** Testing by comparing
- **Core question:** Can we run a fair test with only one store?
- **Template slide count:** 5
- **Visual layout and drawing structure:** actual time blocks, marking randomized switches and washout periods; then the outcome in every block as bars, with two average lines and the gap between them

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
