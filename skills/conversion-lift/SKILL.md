---
name: conversion-lift
description: "Design and interpret a Conversion Lift experiment to measure true incremental conversions driven by advertising. Use when measuring the extra conversions an ad really caused."
version: "0.1.8"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Conversion Lift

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
Canonical slug: conversion-lift | Framework: Conversion Lift | Author credit: Gordon, Zettelmeyer, Bhargava and Chapsky, in the exact credit line at F3 | Skill version: v0.1.8 | Master: conversion-lift Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Conversion Lift design, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Gordon et al., Kellogg working paper April 12, 2018 (Marketing Science 2019), verified first-hand, pages in Master source-gate. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Conversion Lift** (`conversion-lift`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design and interpret a Conversion Lift experiment to measure true incremental conversions driven by advertising):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Campaign and conversion outcome: the campaign as a whole, the conversion outcome (purchase, registration, or key page view) with numerator, denominator, and measurement window, fixed before the run.
Field 2. Study population and random assignment: the targeting rules that define the study set, the split proportion, assignment at the individual user level tied to identity so a user stays in one group, and the opportunity set (users in the study set for whom the focal campaign entered at least one auction).
Field 3. Test, control, and counterfactual: test users are eligible to be shown the campaign; control users are never shown it; when the focal campaign would have won an auction for a control user, it is replaced at the last moment by the auction runner-up, so control users see the full distribution of ads they would have seen without the campaign.
Field 4. Estimands, stated separately: the intent-to-treat effect (test conversion rate minus control conversion rate, over all assigned users in the opportunity set), the effect on the exposed (the intent-to-treat effect divided by the share of test users actually exposed), lift (that effect divided by the exposed users' counterfactual conversion rate), and incremental conversions. Exposed versus unexposed comparisons are never reported as lift.
Field 5. Design numbers and validity, fixed or checked before any decision: split, window, smallest lift worth acting on and the sample or power basis or "not supplied", balance and randomization checks, exposure rate in test, zero exposure in control, no sharing or spillover between groups, and no mid-run change that touches one group only.
Field 6. Result and decision: each estimand with its uncertainty, the guardrail or cost figure if supplied, one decision (scale, do not scale, or hold and rerun), and one sentence on what the result does not show, including that it is conditional on the market conditions and other channels running during the study.
Credit line, written exactly as the last line of every output: 出典：Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science 2019 (Kellogg working paper, April 12, 2018).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CL1. Was assignment random at user level and identity-persistent?
- CL2. Was control exposure zero, with runner-up substitution?
- CL3. Is the opportunity set defined as fixed before reading?
- CL4. Is ITT computed over all assigned, never exposed versus unexposed?
- CL5. Is ATT, if reported, ITT divided by the true exposure rate, with exclusion and no-spillover assumptions stated?
- CL6. Is lift on the exposed counterfactual (control) rate, with uncertainty, validity, and limits?
- CL7. Does the decision match validity and power facts, holding where they fail?

## F5 Exclusions
Before-and-after comparisons; exposed versus unexposed as lift; attribution models as lift; geo experiments (conversion-lift); generic holdouts and ghost ads as substitutes (conversion-lift); brand lift surveys; platform product names, interfaces, defaults; invented baselines or power figures.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any scale decision, D19 on every rate (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: くじ引きのように分ける, 実際に広告を見た人, 分けられた全員で比べる.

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
Master section 7 order: fix outcome, population and split, substitution, formulas, design numbers and validity, run, compute ITT then ATT and lift if assumptions hold, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/conversion-lift-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 小規模事業者が「広告を出して本当に売上が増えたか確かめたい」と相談した場合、F3の実験設計に入る前に次の4点だけを短い1往復で確認する。欠けている項目は「未確認（not supplied）」として進める：
1. 検証したい広告・施策と月間予算（例：Instagram広告 月3万円）。
2. 増やしたい成果（予約数、来店数、購入数など1つ）と直近の月間件数。
3. 広告を出さない比較群（ホールドアウト）を媒体側で作れるか、またはオフ期間・別エリアで分けられるか。
4. すでに手元にある計測データ（媒体管理画面の数字、POSや予約台帳の実数）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 小規模店舗の広告件数では、統計的に有意なリフト検証に必要なサンプル数（検出力）を満たさないことが多い。検出力やリフト率を推測で計算して「効果あり」と断定してはならない。サンプル不足や比較群なしの場合は「未確認（検出力不足・検証条件未達）」と正直に宣言し、予算を溶かさずに確かめる現実的な代替案（例：2週間の広告停止前後比較や専用クーポンコードの追跡）を提示する。
[Local] 代替案は、この事業の買われ方（買う間隔、件数、買う場所）と、いま取れる記録から選ぶ。期間は、買う間隔が少なくとも一回りする長さにする。代替案の結果は「方向の目安」と記録し、リフトとは呼ばない。地域で分ける検証は `geo-experiments`、配信しない群を置く検証は `holdouts-and-ghost-ads` を使う。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Bumped title and header to v0.1.4, added a 4-question Solo-Owner Minimum Intake for small ad budgets, and added an Unverified & Honesty Gate requiring an honest underpowered/unverified call instead of fabricated lift estimates. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `conversion-lift` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Conversion lift / コンバージョンリフト
- **Subject:** Testing by comparing
- **Core question:** Would those orders have come without the ad?
- **Template slide count:** 5
- **Visual layout and drawing structure:** companies bid for one ad space; in the second group our ad is taken out and the next in line is shown; then the same extra orders as two areas of equal size, wide and low over everybody, narrow and high over those who saw the ad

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
