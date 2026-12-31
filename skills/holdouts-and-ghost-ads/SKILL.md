---
name: holdouts-and-ghost-ads
legacy_id: holdouts-and-ghost-ads
version: "0.1.11"
description: "Measure what ads add by keeping a random group from seeing them and logging who would have seen them, after Johnson, Lewis and Nubbemeyer. Use for retargeting or display ads on a platform that can record ghost ads."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Holdouts and Ghost Ads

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

Before producing any final recommendation, diagnosis, or commitment with **Holdouts and Ghost Ads** (`holdouts-and-ghost-ads`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure what ads add by keeping a random group from seeing them and logging who would have seen them, after Johnson, Lewis and Nubbemeyer. Use for retargeting or display ads on...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
Field 1. Decision question and baseline design: the campaign, the audience, the outcome the decision rests on, and the baseline design chosen (plain holdout reading over all assigned users, substitute ad (PSA) design, intent-to-treat reading, ghost ads, or predicted ghost ads), with the reason for the choice stated from the platform facts.
Field 2. Random assignment and groups: the unit assigned, the assignment moment (before any exposure decision), the split, the eligibility rules applied before assignment, and confirmation that neither the user nor the operator could steer assignment.
Field 3. Counterfactual identification: how the control counterparts of the exposed users are identified. For a plain holdout, the withheld group itself, with no would-be exposure subset claimed. For ghost ads, the would-be impressions logged by the platform's simulated auction for control users. For predicted ghost ads, the prediction method and what it was trained or simulated on. For a substitute ad design, the substitute ad and its delivery terms. A design that cannot identify this set says so and does not borrow a stronger design's name.
Field 4. Primary measure and guardrails: the one primary measure with its numerator, denominator and measurement window, the lift form used (the exposed rate minus the identified control rate, divided by the identified control rate, for the identified subsets, or the assigned group form for a plain holdout reading), plus the guardrail measures that must not get worse. All fixed before the run starts.
Field 5. Validity checks: assignment balance on pre campaign facts, symmetry of the would-be impression logging or prediction between groups (including delivery optimization acting the same way on both sides), contamination (control users seeing the campaign through another route), pre campaign outcomes equal between the compared subsets, and no mid run change to targeting, bidding, or budget rules that touches one side only.
Field 6. Result and decision: the observed lift with its uncertainty, the cost of the design against the substitute ad alternative where relevant, the guardrail results, and one decision, continue, stop, scale, or hold and rerun, plus one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：Johnson, Lewis and Nubbemeyer (2017) "Ghost Ads: Improving the Economics of Measuring Online Effectiveness", Journal of Marketing Research 54(6), pp.867-884. Holdout design elements are marked secondary in Master §0.
END OUTPUT SPEC

The six fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## Procedure (how the skill runs; Master §7 order)

1. Field 1: campaign, audience, outcome, candidate designs. Establish the platform facts first: direct would-be impression logging, prediction from a simulated auction, or neither; and whether delivery is optimized per ad.
2. Choose the design by those facts (ghost, then predicted ghost, then plain holdout reading, then substitute ad only where delivery is not optimized per ad) and record the reason. Never choose by a product's name.
3. Field 2: unit, assignment moment, split, eligibility before assignment, unsteerability.
4. Field 3: how the control counterparts are identified, in the form for the chosen design. A design that cannot identify them says so and borrows no stronger name.
5. Field 4: primary measure with numerator, denominator, window, the lift form matching the design, at least one guardrail, all fixed before the run.
6. Run the flight with no mid run change touching one side only.
7. Field 5: assignment balance, logging or prediction symmetry with balance checks where predicted, contamination, pre campaign outcome equality, mid run changes. Any failure voids the lift.
8. Field 6: lift with uncertainty, design cost against the substitute ad alternative where relevant, guardrails, one decision (continue, stop, scale, or hold and rerun), and what the result does not show.
Missing input rule: an unfilled field is written "not supplied" and every dependent field is held. If field 3's identification cannot be stated, no lift figure exists.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named; from the Master, §13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master §15 and §16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (labels and definitions carried from the Master §3); Terminal output: Dual-Mode Markdown Default + Optional Framework Slide Image (PNG) / 最終出力：Markdown標準出力＋任意フレームワーク画像（PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); **14 Fidelity test pack (written first, from the first hand source; stays in the Master; never copied into the runtime skill)**; Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27); Version note (2026-12-28).
