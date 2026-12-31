---
name: sequential-testing-msprt
description: "Apply Sequential Testing with Always-Valid P-Values (mSPRT) to monitor experiments continuously without inflating false positives. Use when an experiment must be checked continuously while it runs."
version: "0.1.9"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Sequential Testing and Always-Valid P-Values (mSPRT)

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
Canonical slug: sequential-testing-msprt | Framework: Sequential Testing and Always-Valid P-Values (mSPRT) | Author credit: Johari, Koomen, Pekelis and Walsh, in the exact credit line at F3 | Skill version: v0.1.9 | Master: sequential-testing-msprt Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field sequential testing design, look-by-look computation, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Johari, Pekelis and Walsh, arXiv:1512.04922, verified first-hand (published as Johari, Koomen, Pekelis and Walsh, Operations Research 70(3), 2022), equations and pages in Master source-gate. Labels: [A] primary, [Local] local design. The Gaussian closed form and group-sequential background are marked SECONDARY in the Master. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Sequential Testing and Always-Valid P-Values (mSPRT)** (`sequential-testing-msprt`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Apply Sequential Testing with Always-Valid P-Values (mSPRT) to monitor experiments continuously without inflating false positives):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Question, streams, and outcome: the experiment, the null hypothesis (no effect, theta = 0) and the alternative (theta not 0), the streams compared, the single outcome counted the same way in both streams, and the effect measure (difference in means or in conversion rates).
Field 2. Design fixed before data: alpha; the mixing distribution H over effect sizes, in the normal case its variance tau^2 and the basis for it in the effect sizes considered plausible before the run; the data model (single-parameter exponential family, two-stream normal with known common variance, or two-stream Bernoulli under the paper's asymptotic form); the truncation cap if one is set, or "no cap set"; and the decision rule, stop and reject the first time the mixture likelihood ratio reaches 1/alpha.
Field 3. At the current look, computed by the stated formulas only: observations per stream, the observed effect (sample average or difference D), the variance V of that effect estimate, the mixture likelihood ratio Lambda = integral over Theta of (f_theta(s_n) / f_theta0(s_n))^n dH(theta), which for normal data with H = N(0, tau^2) is Lambda = sqrt(V / (V + tau^2)) times exp(tau^2 D^2 / (2 V (V + tau^2))), and the always valid p-value, the smallest value of 1/Lambda seen at any look so far (it never rises). An ordinary fixed-horizon p-value is never reported as this test's p-value.
Field 4. Validity conditions, checked at this look: observations independent within and across streams; group assignment and outcome definition unchanged since the start; alpha and H unchanged since they were fixed; no data excluded after seeing results. Any failed condition is named and the run's readings are marked not valid until it is resolved.
Field 5. Alternatives kept separate, named and not used: a fixed-horizon test (valid only at its one planned sample size, never at a peek); a group-sequential design with alpha spending or O'Brien-Fleming boundaries (a planned set of looks with a planned maximum sample size; a different design that yields no always valid p-value). Neither is merged with, substituted for, or averaged into the mixture likelihood ratio.
Field 6. Decision and limits: one decision (reject and ship, continue collecting, or stop at the cap as inconclusive), the current always valid p-value and Lambda against the 1/alpha threshold, and one sentence on what the result does not show, including that failing to reject is not proof of no effect (the test never accepts the null in finite time) and that validity is bought with power and run time compared with a fixed-horizon test at its planned size.
Credit line, written exactly as the last line of every output: 出典：Johari, Koomen, Pekelis and Walsh, "Always Valid Inference: Continuous Monitoring of A/B Tests", Operations Research 70(3), 2022 (arXiv:1512.04922).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- MS1. Were alpha and the mixing distribution H (tau^2 in the normal case) fixed before data, with the tau^2 basis stated?
- MS2. Is Lambda computed by the mixture formula as stated in Field 3, and by nothing else?
- MS3. Is the always valid p-value the running minimum of 1/Lambda over all looks so far?
- MS4. Is rejection claimed only where Lambda first reached 1/alpha?
- MS5. Is every ordinary fixed-horizon p-value kept out of the decision and out of the report as this test's result?
- MS6. Are group-sequential methods (alpha spending, O'Brien-Fleming) named only as the separate Field 5 alternative, never merged into the computation?
- MS7. Does the decision match the threshold and cap state, with the power and run-time cost and the no-acceptance property stated?

## F5 Exclusions
Ordinary fixed-horizon p-values at peeks; group-sequential designs, alpha spending, and O'Brien-Fleming or Pocock boundaries inside the computation; the simple SPRT against one point alternative; Bayesian posterior probabilities and Bayes factors as the decision statistic; mid-run refitting of alpha, H, outcome, or groups; an inconclusive capped run relabelled as proof of no effect; invented thresholds, baselines, or power figures; platform product names and dashboard defaults.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or an inconclusive close is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any reject decision, D19 on every number (must trace to case sheet or a shown derivation from the Field 3 formulas).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 何度見ても間違えにくい確かさの数字, ありそうな効果の大きさをまとめて平均すること.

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
Master section 7 order: fix question and streams, fix alpha, H, model, and cap before data, compute Lambda and the running-minimum p-value at each look by the stated formulas, check validity conditions, keep alternatives separate, decide at the threshold or close at the cap as inconclusive.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/sequential-testing-msprt-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 個人事業主が「LPやメール文面のA/Bテストを毎日見ているが、いつ勝ち負けを決めて止めてよいか分からない」と相談した場合、F3に入る前に次の4点だけを確認する。不足は「未確認（not supplied）」と明記して進める：
1. 比べている2案（A案とB案の違い）と見る指標（クリック数、予約数など1つ）。
2. これまでの配信数・閲覧数と成果数（A案・B案それぞれの実数）。
3. 結果を見る頻度（毎日見るか、週1回か）と最大で待てる期間。
4. 負け案を早く止めたい理由（広告費の無駄を防ぎたい等）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] A/Bそれぞれの母数（n）や成果数が未提供の場合、p値や信頼区間を推測で計算してはならない。未提供の数値は「未確認（not supplied）」と明記し、数件の差で早とちりしないための事前停止ルール（最低サンプル数・最大期間・判断基準）を平易な日本語で提示する。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Aligned stale title version (v0.1.0) and header version (v0.1.3) to v0.1.4, added a 4-question Solo-Owner Minimum Intake, and added an Unverified & Honesty Gate forbidding invented p-values when A/B counts are missing. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `sequential-testing-msprt` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Sequential testing (always-valid p-values) / 逐次検定（いつ見てもよいp値）
- **Subject:** Testing by comparing
- **Core question:** Can we check a test every day and not get fooled?
- **Template slide count:** 5
- **Visual layout and drawing structure:** days across, strength of evidence up, the pre-set evidence threshold and a last day; mark any subthreshold high and the stopping day; then the observed days in the same frame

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
