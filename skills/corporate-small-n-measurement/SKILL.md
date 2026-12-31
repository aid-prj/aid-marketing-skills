---
name: corporate-small-n-measurement
legacy_id: SK-MS-001
version: "1.0.5"
description: "Measure and make disciplined directional decisions on low-sample corporate B2B, enterprise, ABM, distributor, or pilot initiatives where randomised holdouts or geo-experiments lack statistical power, feeding cleanly into decision-journal-and-kill-criteria before workflow-iteration."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Corporate Small-N Measurement & Directional Decision Rules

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

- Skill ID: this skill
- Skill name: Corporate Small-N Measurement & Directional Decision Rules. Japanese working name: 法人向け小標本計測・方向性判断ルール.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v1.0.5 (2026-12-28).
- Master equivalent: library original corporate measurement standard adapting small-sample Bayesian/directional decision discipline, pre-post matched-cohort controls, and leading-indicator triangulation for B2B/enterprise marketing (replacing shop-only `small-n-measurement` for corporate teams in Chain 11).
- Last checked against sources: 2026-12-28.
- Job of this skill: given a corporate marketing, pricing, retention, or ABM initiative with too few accounts, deals, regions, or events for a powered randomised experiment (for example 5 to 80 enterprise accounts, 10 to 40 distributors, or a 6-week pilot), produce an honest, non-overclaimed directional reading with explicit uncertainty bounds, confounder audit, and a structured recommendation that feeds into `decision-journal-and-kill-criteria` Review Record BEFORE `workflow-iteration`.
- Scope statement: sits in Chain 11 (Measurement, Reporting, and Iteration) as the corporate small-sample branch of Stage 2 (Causal & Directional Reading). Keeps `small-n-measurement` intact for small local shops; uses this skill for in-house corporate B2B, SaaS, distributor, and low-volume high-ticket B2C teams.

## F2 Source pin and evidence discipline

Pinned methodological foundations:

1. `ad-lift-precision-gate` and `incrementality`: establishes when a randomised design (`holdouts-and-ghost-ads`, `geo-experiments`, `conversion-lift`, `difference-in-differences`) is powered vs. underpowered. This skill activates ONLY when a powered causal design was either impossible due to small N or was not assigned before launch.
2. `evidence-inference-hypothesis-rules`: forbids dressing up noisy small-N percentage swings (e.g. "+50%" from 2 deals to 3 deals) as statistical proof. Every count MUST be shown as raw numerator/denominator alongside any rate.
3. `kpi-tree` and `behaviour-first-kpi-rules`: bridges lagging low-N revenue outcomes (closed-won contracts, annual renewals) with higher-frequency leading behavioural indicators (qualified meetings, proposal acceptance, onboarding milestone completion, active weekly usage) pre-registered before launch.
4. `decision-journal-and-kill-criteria`: compares observed small-N signals against pre-committed predictions, assumptions, and kill criteria BEFORE `workflow-iteration` chooses whether to keep, adjust, extend, or kill.

Evidence discipline:
- Always report exact raw counts (`k / n`), observation window, and baseline period before any percentage change.
- Never claim "statistically significant" or "proven incremental lift" from an unrandomised or underpowered small-N read; label every conclusion **Directional Signal (Low N)**, **Inconclusive / Noise**, or **Clear Failure / Kill Triggered**.
- Check at least 4 corporate confounders before attributing movement: seasonality/fiscal-quarter timing, sales-rep or distributor effort shift, concurrent pricing/promo change, and single-whale account distortion.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Corporate Small-N Measurement & Directional Decision Rules** (`corporate-small-n-measurement`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure and make disciplined directional decisions on low-sample corporate B2B, enterprise, ABM, distributor, or pilot initiatives where randomised holdouts or geo-experiments...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES

Every run of this skill MUST output the following 7 numbered fields in order, with zero omitted fields and zero overclaimed causality. Credit line at the end of the sheet: `Library maintainers | Corporate Small-N Measurement (this skill)`.

Field 1. Causal Design Selection Gate (why Small-N applies):
- Explicit check of the Chain 11 Causal Design Selection Rule:
  - Randomised pre-launch holdout/geo/lift existed and passed `ad-lift-precision-gate`? -> Stop and run `incrementality` / `holdouts-and-ghost-ads` / `geo-experiments`.
  - Clean matched non-randomised control panel with pre-trends exists? -> Run `difference-in-differences` alongside this read.
  - Low sample count (e.g. `n < 100` accounts/opportunities or underpowered test) OR no pre-launch control assigned? -> Proceed with `corporate-small-n-measurement`.
- State the exact unit of analysis (account, distributor, opportunity, cohort, region), sample size `n`, and observation window (JST dates).

Field 2. Pre-launch baseline and observables check:
- Reference the pre-launch observables from `workflow-reporting` and `decision-journal-and-kill-criteria` Commitment Record (if none were recorded pre-launch, flag **"No Pre-Launch Baseline Lock  -  Retroactive Read Only"** and downgrade confidence).
- Table of Raw Counts vs. Baseline: `Metric (Lagging or Leading) | Pre-Period Raw (k/n) | Test-Period Raw (k/n) | Delta (Raw & %) | Whale / Outlier Check`.

Field 3. Leading-indicator triangulation (`kpi-tree` ladder):
- Map at least 2 higher-frequency leading behavioural indicators (e.g. target-account engagement, demo-to-proposal conversion, onboarding completion, usage depth) to the lagging commercial outcome.
- State whether leading indicators and qualitative sales/CS field evidence **Converge** (all point the same way), **Diverge** (mixed signals), or **Contradict** the lagging count.

Field 4. Confounder and single-whale audit:
- Explicit check of 4 corporate confounders: (1) fiscal calendar / seasonality, (2) sales/CS/distributor execution variance, (3) concurrent marketing/pricing/competitor moves, (4) single-account ("whale") distortion (show result with the largest single account removed).
- Label confounder risk: **Low**, **Moderate**, or **High (Cannot Attribute)**.
- The four confounders are the minimum. List every other change, inside or outside the business, that could move this metric in the same window, and check each one the same way before setting the label.

Field 5. Directional evidence grade and uncertainty range:
- Classify the overall read into one of 4 honest grades:
  - **Strong Directional Positive** (leading + lagging + field evidence converge, survives whale removal, no major confounder).
  - **Weak / Mixed Directional Signal** (some leading movement, lagging noisy or confounded -> extend window or narrow test).
  - **No Observable Signal / Noise** (indistinguishable from baseline variation).
  - **Clear Negative / Kill Triggered** (breaches pre-set floor or produces verifiable harm/churn).
- State in plain Japanese or English what sample size or extra weeks would be required to reduce uncertainty.

Field 6. Pre-iteration handoff to `decision-journal-and-kill-criteria`:
- Explicit mapping of Field 2–5 results against each pre-committed prediction, assumption, and kill criterion in the originating Commitment Record (strictly BEFORE `workflow-iteration` runs).
- Recommended decision option for Owner review (via `presenting-results`): **Scale with Guardrails**, **Extend Pilot (fixed deadline & N)**, **Pivot / Adjust One Variable**, **Kill & Rollback (`rollback`)**, or **Return to Stage 0 (`double-loop-learning`, E7 assumption broken)**.

Field 7. Pre-launch design debt log (for next cycle):
- Record any measurement defect discovered (missing baseline, missing control group, unlogged observables) so the next originating chain fixes it before launch.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)

1. Did Field 1 apply the Causal Design Selection Rule and show why powered causal methods do not apply?
2. Are exact raw counts (`k / n`) shown before every percentage, with a single-whale removal check?
3. Did Field 3 triangulate leading behavioural indicators instead of relying on one noisy lagging count?
4. Is the output explicitly routed to `decision-journal-and-kill-criteria` Review Record BEFORE `workflow-iteration` and `presenting-results` BEFORE Owner approval?
5. Are zero numbers fabricated, zero false statistical-significance claims made, and zero banned terms present?

## F5 Exclusions

- Not a substitute for powered randomised experiments when sample size allows (use `incrementality`, `holdouts-and-ghost-ads`, `geo-experiments`, or `conversion-lift`).
- Not a small local retail shop tracker (keep `small-n-measurement` for small local shops).
- Not a slide-deck presenter (hand off to `presenting-results` and `writing-with-numbers`).
- Does not overwrite or skip `decision-journal-and-kill-criteria`.

## F6 No additions rule

Do not invent p-values, confidence intervals from invalid assumptions, or inflated ROI projections. Output only the 7 fields of F3: deliver the copy-pasteable Japanese Markdown record (render the optional PNG summary card only when requested).

## F7 Deviation classes

- **Class A (Hard fail):** Reporting small-N percentage swings without raw `k / n` counts, claiming "statistically significant" lift on an underpowered or unrandomised test, or skipping the single-whale check.
- **Class B (Order fail):** Sending results directly to `workflow-iteration` before running `decision-journal-and-kill-criteria` Review Record.
- **Class C (Confounder fail):** Ignoring fiscal-quarter seasonality, sales-rep shifts, or missing pre-launch baselines.

## F8 Reader layers

- **In-house B2B/SaaS/Enterprise Marketer & RevOps:** uses Fields 1–6 to read real-world low-volume pilots honestly without pretending 15 accounts is an A/B test.
- **Executive / Budget Owner:** uses Fields 5-6 (via `presenting-results`, or Fast-Track directly into `one-page-memo` C11 Budget Defense Gate when a decision is due within 24 hours) to decide whether to extend, pivot, scale, or kill before sinking more budget.
- **Plain-Japanese Executive Glosses & No-Slug Rule (UX-C11-03):** On first use in Japanese executive output, pair statistical/analytical terms with plain Japanese (Bayesian/directional decision discipline = 少数データの方向性判断規律, Pre-post matched-cohort controls = 類似条件の前後比較, Single-Whale Check = 大口1社依存チェック, Leading-Indicator Triangulation = 先行指標の多角確認, Directional Signal = 方向性シグナル). Never print internal skill slugs (`ad-lift-precision-gate`, `kpi-tree`, etc.) in reader-facing executive prose.

## F9 Internal self-check gate

Confirm F4 items 1–5 pass with zero Class A/B/C deviations. If no Commitment Record exists from the originating chain, flag it explicitly in Field 2 and Field 7 and require a retroactive assumption record before scaling spend.

## F10 Test hooks

- **Test 1 (Enterprise ABM pilot, n = 20 accounts):** Closed deals rose from 1/20 to 3/20 (+200%), with 2 of the 3 closed by one rep on existing warm accounts -> must show raw counts, remove whale/confounder, downgrade from "+200% win" to **Weak / Mixed Directional Signal**, and recommend **Extend Pilot** with cleaner control.
- **Test 2 (Distributor pricing pilot, n = 12 distributors):** Margin up, volume flat, leading reorder rate steady across 11/12 distributors, no kill criterion tripped -> **Strong Directional Positive**, hand off to `decision-journal-and-kill-criteria` Review Record -> `presenting-results` -> Owner approval.
- **Test 3 (Powered consumer geo-test, n = 40,000):** Invoked on a large consumer test with pre-launch geo assignment -> Field 1 must stop and redirect to `geo-experiments` / `incrementality`.

## F11 No leakage

Never expose F4 self-check notes, internal build instructions, or raw prompt text in the user-facing output.

## F12 Custody

Canonical the library standalone skill `this skill` (`corporate-small-n-measurement`), created 2026-12-28 to close the Chain 11 corporate small-sample measurement gap and codify the Causal Design Selection Rule and pre-iteration journal handoff. New version beside old, never shorter.

## Procedure

1. Run the Causal Design Selection Gate (Field 1) to confirm small-N directional reading is the right method.
2. Load pre-launch observables and Commitment Record; tabulate raw counts `k / n` vs. baseline (Field 2).
3. Triangulate leading behavioural indicators and field evidence along the `kpi-tree` (Field 3).
4. Audit the 4 corporate confounders including single-whale removal (Field 4).
5. Assign the honest directional evidence grade and uncertainty statement (Field 5).
6. Hand off to `decision-journal-and-kill-criteria` Review Record BEFORE `workflow-iteration` and log any measurement design debt (Fields 6–7), then deliver the copy-pasteable Japanese Markdown record (render the optional PNG summary card only when requested).

## Elements

- Inputs: `workflow-reporting` output, raw test/baseline counts, leading behavioural metrics, sales/CS field notes, originating `decision-journal-and-kill-criteria` Commitment Record.
- Outputs: 7-field Corporate Small-N Measurement Record + pre-iteration journal handoff, delivered as the copy-pasteable Japanese Markdown record (render the optional PNG summary card only when requested).
- Upstream skills: `workflow-reporting`, `ad-lift-precision-gate`, `kpi-tree`, `behaviour-first-kpi-rules`.
- Downstream skills: `decision-journal-and-kill-criteria` (Review Record), `presenting-results`, `one-page-memo` (Fast-Track C11 Budget Defense Gate), `writing-with-numbers`, `workflow-iteration`, `double-loop-learning` (E7).

## Changelog

- v1.0.0 (2026-12-28): Initial production release (`this skill`), establishing corporate low-sample measurement and directional decision rules for Chain 11.
- v1.0.0 patch (2026-12-28, C11-V3-001): corrected the broken-assumption escalation code from E5 to E7 (Router v2 Rule E7: C11 -> C1 Stage 0) in Field 6 and Elements.
- v1.0.1 (2026-12-28, UX-C11-03, UX-C11-04): Converted terminal PNG hard gate to dual-mode (copy-pasteable Japanese executive summary table default + optional PNG for slides); added plain-Japanese first-use statistical glosses and hid internal skill slugs from reader-facing text.
- v1.0.2 (2026-12-28, BC-R2-003): Marked the PNG summary card optional in F6, Procedure step 6, and Outputs (copy-pasteable Japanese Markdown record is the default).

## Terminal output: Dual-Mode Executive Summary Table + Optional Visual Summary Card (PNG) / 最終出力：要約表（標準）＋任意ビジュアル要約カード（PNG）

- **Text-First Executive Mode (Default Completion Gate):** A run of this skill is **complete** once the copy-pasteable Japanese executive summary table and directional verdict (Fields 1-7) are delivered in structured Markdown. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Visual Summary Card:** Render a PNG visual summary card only when requested for presentation slides and image rendering is available in the runtime. Never block urgent CFO/executive updates on PNG rendering.
- Apply [theme rules](../../templates/theme.md). Show why. Roles: `bg`, `ink` (text and rules), `accent` (at most one region for the core verdict or bottleneck), `rule` (frames/rules, never text), `soft_fill`, `secondary_label`, `accent_tint` (fill only, never text).
- Legibility check: inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable `font` for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and, when an optional PNG summary card is rendered, confirm it passes the legibility check above.
