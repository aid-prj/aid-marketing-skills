---
name: trimmed-match
description: "Run a Trimmed Match geo-experiment to estimate incremental marketing lift across matched geographic markets. Use when estimating lift by comparing matched regions."
version: "0.1.9"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Trimmed Match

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
Canonical slug: trimmed-match | Framework: Trimmed Match | Author credit: Chen and Au, in the exact credit line at F3 | Skill version: v0.1.9 | Master: trimmed-match Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Trimmed Match design, estimate, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Chen and Au, arXiv:1908.02922 (Annals of Applied Statistics 2022), verified first-hand, pages in Master source-gate; design-stage items only from Chen, Longfils and Remy, arXiv:2105.07060. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Trimmed Match** (`trimmed-match`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Run a Trimmed Match geo-experiment to estimate incremental marketing lift across matched geographic markets):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Strategy, response, and spend: the advertising strategy as a whole, the response metric (sales, orders, or sign-ups) and ad spend, each counted per geo over the same measurement window, fixed before the run, with numerator, denominator, and window stated.
Field 2. Pairing and random assignment: the geos matched into pairs before the run on pre-period size and response behaviour, one geo in each pair randomly assigned to the strategy and the other to control, the number of pairs, and the assignment record. Pairing or assignment changed after seeing results voids the design.
Field 3. Pair differences and residuals: for each pair, the spend difference (treatment minus control) and the response difference (treatment minus control), and the pair residual, defined as the response difference minus the candidate iROAS times the spend difference. Trimming is judged on these residuals, never on response or spend differences alone.
Field 4. Trimmed Match estimate: the iROAS value that sets the trimmed mean of the pair residuals to zero, equivalently the summed response differences divided by the summed spend differences over the untrimmed pairs only; the trim rate used, how it was chosen (the data-driven rule that minimises the width of the 50 percent interval, or a fixed rate fixed before the run), which pairs were trimmed and from which tail, and the untrimmed empirical ratio shown beside it for contrast. Pairs are never trimmed by eye, and response and spend are never trimmed separately.
Field 5. Assumptions and validity, checked before any decision: Assumption 0 (each geo's uninfluenced response, its response apart from its own ad spend effect, does not depend on its own or other geos' assignment; budget interference is allowed only in the forms the design specifies, such as pre-specified control spend), Assumption 1 (one common iROAS across geos, with any sensitivity check stated), spillover between paired geos checked and treated as ignorable only with larger clustered geos, pairs remaining after trimming, and no mid-run change that touches one side of pairs only.
Field 6. Result and decision: the Trimmed Match iROAS with its interval (built from the studentized trimmed mean, with the warning that a data-driven trim rate can make the interval too narrow), the pairs trimmed, one decision (scale, do not scale, or hold and rerun) against the needed-return threshold if supplied, and one sentence on what the result does not show, including that it is one overall iROAS and says nothing about any single geo's return.
Credit line, written exactly as the last line of every output: 出典：Chen and Au, "Robust Causal Inference for Incremental Return on Ad Spend with Randomized Paired Geo Experiments", The Annals of Applied Statistics, 16(1), 2022, pp. 1-20. DOI: 10.1214/21-AOAS1493 (arXiv:1908.02922).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- TM1. Were geos paired before the run, on pre-period data?
- TM2. Was assignment random within each pair, with a record?
- TM3. Are pair differences treatment minus control, and residuals response difference minus iROAS times spend difference?
- TM4. Does the estimate set the trimmed mean of residuals to zero, equivalently the ratio over untrimmed pairs only?
- TM5. Was trimming from both residual tails at a stated rate, never by eye and never on response or spend separately, with trimmed pairs named?
- TM6. Are Assumption 0, Assumption 1, and spillover stated and checked, with the interval and its undercoverage warning where the trim rate is data-driven?
- TM7. Is the result stated as one overall iROAS with no per-geo claim, and does the decision match the validity and threshold facts, holding where they fail?

## F5 Exclusions
Unpaired or non-randomised geo comparisons as Trimmed Match; untrimmed ratio as headline; trimming by eye, one tail only, or on response or spend separately; synthetic control and Meta GeoLift; difference-in-differences, GBR, TBR; user-level lift (trimmed-match); per-geo iROAS claims; invented pair counts, trim rates, or intervals.
Where this list puts this skill's own name behind user-level lift, it means the separate skill `conversion-lift`; difference-in-differences and synthetic control are `difference-in-differences` and `synthetic-control`.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any scale decision, D19 on every number (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 似た地域のペア, 広告費1円あたり増えた売上, 組み合わせの悪いペアを両端から除く.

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
Master section 7 order: fix strategy and window, pair on pre-period data, assign randomly within pairs, run and count per geo, compute differences and residuals, choose trim rate, solve for the estimate, build the interval, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/trimmed-match-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 地域ビジネスや小規模ECが「エリア別テストで施策の効果を測りたい」と相談した場合、F3に入る前に次の4点だけを確認する。不足は「未確認（not supplied）」と記して進める：
1. テストしたい施策（地域広告、ポスティング、価格変更など）と期間。
2. 比較できる地域・店舗の数（何エリアまたは何店舗あるか）。
3. 各エリアの事前期間の売上・来店データ（週次または日次が何週分あるか）。
4. エリア間で客層や季節イベントが混ざる恐れ（隣接商圏の行き来など）。
この4点は、規模や業種にかかわらず確かめる。売上や来店がその事業の成果でないときは、項目1で決めた成果（注文、申込、契約など）で数える。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] Trimmed Match は複数地域の事前データによるペアリングを前提とするため、1店舗のみ・地域数が極端に少ない・事前データがない場合は成立しない。欠損データや地域ペアを創作せず「未確認（地域実験の前提未達）」と正直に宣言し、小規模オーナーが取れる安全な検証手順（例：事前記録の蓄積や単店での時間帯・週次比較の注意点）を示す。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Aligned stale title version (v0.1.0) and header version (v0.1.3) to v0.1.4, added a 4-question Solo-Owner Minimum Intake, and added an Unverified & Honesty Gate preventing fabricated geo-pairs when an SMB lacks multi-region history. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `trimmed-match` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Trimmed Match / トリムド・マッチ
- **Subject:** Testing by comparing
- **Core question:** How do we test an ad in some places and not others?
- **Template slide count:** 5
- **Visual layout and drawing structure:** pairs of like places as twin bars, the coin's pick highlighted; then one dot for each pair, with the return as the slope of the line, the farthest pair above and below hollow, and the return with its range against what is needed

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
