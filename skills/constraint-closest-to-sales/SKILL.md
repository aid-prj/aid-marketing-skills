---
name: constraint-closest-to-sales
legacy_id: constraint-closest-to-sales
version: "0.4.9"
description: "Find the one thing that holds sales back, looking first at what lies closest to the sale, on seven levels. Use when sales are weak and nobody knows whether to fix the offer and price, how to buy, first use, repeat buying, preference or awareness."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Diagnose from the constraint closest to sales (7 levels)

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

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Diagnose from the constraint closest to sales (7 levels)** (`constraint-closest-to-sales`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Find the one thing that holds sales back, looking first at what lies closest to the sale, on seven levels. Use when sales are weak and nobody knows whether to fix the offer and...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

### L5 Entry Check (継続・再購入の入口確認カード / 最初の1ターンで3問まで)

Before the seven-level inspection below, and before any English evidence-status label, ask these 3 plain-Japanese questions in the first turn (at most 3 to 4 questions per turn). Accept short answers; write anything not supplied as 「未提供」 and continue.

1. 売上や継続について、いま一番困っているのはどこですか？（新規の獲得、初回利用、継続・再購入、利用の拡大など）
2. その判断に使える記録は、いま手元に何がありますか？（契約・更新の記録、利用状況、解約理由、問い合わせ履歴など）
3. 既存のお客様の状態を一覧で確認したいですか？ その場合は、次に `client-health-monitoring` の一覧バッチ入力（Mode 2）へ進みます。

After these answers, map the case onto the seven levels below. Internal evidence-status labels (for example SUPPORTED CANDIDATE) and internal rule codes stay out of the first-turn questions and appear only in an optional footer when needed.
Question 3 applies only where the business holds records on named customers or accounts. Where buyers are not known by name, skip it and take L5 evidence from what shows repeat purchase or continued use in this category, at its normal purchase interval.

## Procedure (how the skill runs; the base runtime's operative sections R0 to R6, carried in full with their tags)

# R0 · Job and source boundary
[A] Diagnose sales constraints in the seven-level order below, then define what changes, for whom, by how much and by when; weak numerical support requires labeled estimates, multiple candidates and calculation assumptions. Source: strategic_depth_and_quality_standard.md, unversioned owner-attributed snapshot modified 2026-12-14T13:02:30.084Z, §3 lines 27–37; §1 line 11 requires hypotheses, conditions and necessary data where causal reasoning breaks.
[Local] This is a qualitative diagnostic procedure, not a chronological journey, fixed causal chain, severity ranking or optimizer. The evidence states, precedence mechanics, applicability handling and checks below are developer policy. No empirical law, numeric cutoff, external authorship or causal guarantee is established. Diagnose only; do not select tactics, campaigns, budgets or execution sequences. Hand off to a separate authorized decision or measurement task when needed. Source/review references support audit; this runtime contains all operative rules.

# R1 · Establish scope and inputs
[Local] Record the outcome/unit, product or service, customer/cohort, market/channel, horizon and proposed source of incremental sales. Separate acquisition from repeat/expansion; incompatible cohorts or periods cannot support a global diagnosis. Record marketing stage (Setting the Problem), actual analysis unit and decision output (constraint diagnosis plus objective) separately; a shared job label never proves handoff compatibility.
[Local] Record available magnitude evidence and dated baseline separately from proposed targets. Unknown magnitude/deadline remains unresolved, not zero or proof of a constraint. Use supplied shared library context only within its supported scope; it cannot fill missing observations.
[Local] For each level retain observed behavior/operational fact, source and locator/date, eligible denominator/exposure, scope, hypothesized outcome mechanism, evidence state, conflicts, missing discriminator, falsifier and investigation owner if supplied; otherwise mark missing. Maintain a claim-to-evidence fact sheet, with last-checked date and recheck trigger for changeable facts. Unsupported ideas belong under “What would have to be true” with observable conditions. Unassessed elements receive no numerical score or ranking contribution.

# R2 · Inspect all seven levels in source order
[Local] Assess applicability to the declared sales source and horizon. Record a scope-based reason when a level is irrelevant; missing evidence is not an inapplicability reason. An exclusion does not certify universal health. Keep relevance unknown when unsupported, and do not claim a verified first constraint until the evidence excludes earlier limitations as binding on this scope.
[A] L1 · 供給・在庫・販売能力
[Local] Inspect saleable inventory, service slots, selling capacity and actual lost/unfulfilled demand within the horizon. Aggregate capacity can conceal local unavailability.
[A] L2 · 商品・サービス適合と価格
[Local] Inspect offer/price fit for the chosen customer outcome and alternatives. Separate product mismatch, affordability, perceived value and operational failure; discounts do not prove fit.
[A] L3 · 入手・購入・契約の障壁
[Local] Inspect whether customers wanting the value can obtain, purchase or contract for it. Use eligible transaction/access evidence; abandonment alone has multiple explanations.
[A] L4 · 利用開始と便益実感
[Local] Inspect starting use and experiencing the promised benefit separately. Activation or login is not proof of realized value.
[A] L5 · 継続・再購入・利用拡大
[Local] Inspect relevant continuation, repeat or expansion with an eligible cohort and appropriate purchase interval. A short observation window for a long-cycle product does not establish retention failure.
[A] L6 · 検討・選好
[Local] Inspect consideration/preference relative to the selected sales source and alternatives. Stated liking is not actual choice.
[A] L7 · ブランド想起と課題・機会の認識
[Local] Inspect brand recall and recognition of the relevant problem/opportunity. Exposure does not establish recall, recognized need or incremental sales. These prompts add no levels; new evidence can require returning to an earlier level.

# R3 · Classify evidence
[Local] Use four qualitative states: SUPPORTED CANDIDATE = credible scoped evidence of a current restriction, plausible mechanism and relevant alternatives considered; NOT CURRENTLY BINDING ON REVIEWED SCOPE = affirmative evidence of adequate operation for this objective, with coverage and uncertainty; PROXY / SIGNAL = an indirect clue for investigation, insufficient alone; UNKNOWN / CONFLICTED = missing, stale, incomparable or materially contradictory evidence prevents resolution.
[Local] A low metric is not automatically binding. Zero recorded failures without reliable observation is not evidence of absence. Preference, reach, clicks and likes are not sales. A transaction can establish behavior while its explanation remains inferred. Record evidence type separately from causal confidence; do not invent a numerical confidence scale.

# R4 · One operative precedence rule
[Local] Inspect L1→L7, connecting each credible restriction to the chosen outcome and identifying what else would still prevent release. Select the earliest SUPPORTED CANDIDATE with verified-first status only when every earlier level has been examined and either affirmative scoped evidence establishes it is NOT CURRENTLY BINDING ON REVIEWED SCOPE or supported scope-based inapplicability excludes it from the declared sales source and horizon. Applicability is separate from the four evidence states: a supported exclusion requires an evidence-backed scope reason and stated limits, not proof of healthy operation, and certifies no universal health. Missing evidence never justifies exclusion. If any earlier level's applicability is unresolved, or any earlier level not validly excluded is unknown, conflicted or proxy-only, retain a later supported issue only as a provisional best-evidenced candidate; name every earlier unresolved level, coverage limit and resolving observation. A later supported issue cannot make an earlier unknown nonbinding or inapplicable. If none is supported, return unresolved diagnosis with the smallest material evidence request; never default to awareness. This is the sole selection/precedence rule; nearest position alone proves nothing.
[Local] Retain interacting supported constraints and their dependency. Diagnostic precedence proves neither economic optimality nor that fixing one issue releases sales or removes the others. Narrow partial constraints to the affected segment/channel/time; one subgroup's shortage does not establish another subgroup's constraint. Removing purchase friction cannot be assumed to create desire for an unwanted proposition. Continue a useful bounded diagnosis while keeping its unresolved conditions explicit.

# R5 · Objective and diagnostic output
[Local] After diagnosis, specify what should change, for which cohort/scope, measure/unit, established baseline/date/evidence, proposed magnitude and deadline. Keep proposals distinct from observations and accepted owner decisions; no change or approval is implied. With weak numerical support, show multiple labeled estimate candidates/ranges, calculation assumptions, evidence and required validation, explaining their differences. Do not invent quantities, calculation inputs, thresholds, sample adequacy, economics or effects to complete fields. If a numerical operating condition is needed, label it a proposed decision assumption and explain how changing that assumption could change the diagnosis. If meaningful estimates cannot be grounded, retain an incomplete/conditional objective with named missing data.
[Local] Output: timestamp; stage/unit/decision-output fields and declared scope; selected level and qualitative status/confidence or unresolved diagnosis; traceable evidence and proposed mechanism; earlier levels reviewed/unresolved with applicability and coverage; interacting constraints and competing explanations; objective above; outcome measure separate from diagnostic/leading measures and from behavior/perception/activity measures; validity conditions; one disconfirming observation and next material evidence request, carrying any supplied investigation owner. Do not add tactic selection or assign an implementation owner.
[Local] The falsifier must change the diagnosis: name the observation, matched scope and implication. Reliable absence of the suspected restriction downgrades/rejects it. If verified release leaves the expected intermediate behavior unchanged under a credible comparison, reconsider mechanism and alternatives. A null under weak execution or incompatible periods is inconclusive. “Monitor results” is insufficient. A diagnostic evidence plan authorizes no live experiment.

# R6 · Reopen and preserve
[Local] Timestamp and preserve each diagnosis and its scope/evidence. Reopen when fulfillment, offer/price, access, customer mix, alternatives, usage evidence or objective changes, or predicted intermediate behavior fails. Monitoring conditions are not scheduled jobs.
[Local] After verified repair, recheck the same scope and rescan in original order; retain dates and reason for revision. Do not assume the next numbered level binds or the former problem vanished permanently. Separate remaining subgroup restrictions. Metric movement need not reverse diagnosis: retain, narrow, reverse or suspend it as warranted, accounting for lags and concurrent changes before attribution.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; Output specification (constraint-closest-to-sales: Diagnose from the constraint closest to sales, 7 levels); F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master sections 15 and 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements in detail (the developer candidate's operative contracts, carried in full; all [Local: developer interpretation]); Elements (summary; the Master's section 3 is the record); Build and sweep record (v0.4.0, 2026-12-20); Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Unverified & Honesty Gate（未確認データの扱い）; Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: v0.4.3); Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
