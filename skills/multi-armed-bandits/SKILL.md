---
name: multi-armed-bandits
version: "0.1.7"
description: "Plan a test that shifts traffic to better versions while it runs, after Scott and Russo. Use when there are several versions and you want to lose less during the test. For a clean comparison, use ab-testing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Multi-Armed Bandits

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

Canonical slug: multi-armed-bandits | Framework: Multi-Armed Bandits | Author credit: Scott (2010) and Russo et al. (2018), in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.1.7 (first skill for this line) | Master: multi-armed-bandits Master v1.0 (2026-12-20), local record a working file) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the seven fields specified at F3. The Master limits the framework to adaptive allocation among live arms under one covered policy. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container after the framework output in the reader order set by F8, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: Scott, S. L. (2010), "A modern Bayesian look at the multi-armed bandit", Applied Stochastic Models in Business and Industry 26, pp.639-658, DOI 10.1002/asmb.874, held PDF verified first-hand (title page, readable text, printed pages 639-658). Russo, D. J. et al., "A Tutorial on Thompson Sampling", Foundations and Trends in Machine Learning 11(1), pp.1-96 (2018), DOI 10.1561/2200000070; held version is the authors' preprint of November 18, 2017, verified first-hand (title page, 43 pages, readable text). Thompson (1933) is origin only, cited inside both held sources; it is not held and nothing is quoted from it.
- Evidence labels: [A] held primary, [I] inference, [Local] local design choice. Absent evidence is written "not supplied", never filled in.
- Direct quotes appear only where the Master records them with locators from the held PDFs.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Multi-Armed Bandits** (`multi-armed-bandits`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Plan a test that shifts traffic to better versions while it runs, after Scott and Russo. Use when there are several versions and you want to lose less during the test. For a...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
Field 1. Decision and reward: the decision the run serves, the one reward measure with its numerator, denominator and observation window, the run horizon or stopping rule fixed before the run, and why adaptive allocation is used instead of equal allocation (the reward expected to be lost by showing worse arms while learning).
Field 2. Arms: every arm listed, what differs between arms, what is held the same across arms, and any parameter shared across arms, or "none shared" stated.
Field 3. Policy: exactly one named policy from the covered set (Thompson sampling, also called randomized probability matching; epsilon-greedy; or an upper confidence bound policy), with its setting (prior for Thompson sampling, epsilon value or schedule for epsilon-greedy, confidence form for the upper confidence bound policy). A purely greedy rule may be named only as a comparator, never as the run policy.
Field 4. Model and prior: the reward distribution family for one allocation (for example success or failure, a count, or a measured amount), the prior placed on each arm before the run, and where the prior came from (earlier data, or the stated default of equal ignorance).
Field 5. Allocation and update rule: how the next allocation is chosen under the named policy, whether the update is after each unit or in batches and the batch size, any minimum share floor kept for a non-leading arm and its value or "none", fixed before the run.
Field 6. Reporting quantities: for each arm, units allocated, rewards observed and observed reward rate; the current allocation share per arm; for Thompson sampling, the current probability that each arm is the best; the estimated lost reward so far against always showing the currently best-looking arm, with its unit; or "not yet available" per quantity before the run starts.
Field 7. Stopping and decision: the stopping state reached or not reached, one decision (adopt a named arm, keep running to the fixed horizon, or stop with no arm adopted), and one sentence on what the run does not show, which always includes that the run gives no significance level and no unbiased effect size for the adopted arm.
Credit line, written exactly as the last line of every output: 出典：Scott, S. L. (2010) "A modern Bayesian look at the multi-armed bandit", Applied Stochastic Models in Business and Industry 26, pp.639-658、および Russo, D. J. et al. (2018) "A Tutorial on Thompson Sampling", Foundations and Trends in Machine Learning 11(1), pp.1-96 に基づく。
END OUTPUT SPEC
Where F5 names this skill beside another method, use `ab-testing` for fixed equal-allocation tests and `sequential-testing-msprt` for sequential testing.

The seven fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)

- SC1. Is there exactly one reward measure, with numerator, denominator and window, fixed before the run?
- SC2. Is exactly one covered policy named, with its setting, and is any greedy rule present only as a comparator?
- SC3. Do allocation shares follow the named policy's rule from the current posterior or counts, with no hand-set share anywhere in the record?
- SC4. Are field 6 quantities only ones the named policy actually computes, each with units and counts?
- SC5. Was the stopping state reached before any adoption, and does field 7 carry the does-not-show sentence with no significance or unbiased effect claim anywhere in the output?
- SC6. Is every number in the output either a case fact, a design setting fixed before the run, or a field 6 quantity from the run record?

Each item is answered yes or no against the finished output. Any "no" on SC1 to SC3 stops the run design; any "no" on SC5 voids an adoption. Per the F4 amendment (prevention pack section G, S5), this list is run and recorded with the build; it is never reproduced in a reader facing output.

## F5 Exclusions (named; from the Master, section 13.3)

- Fixed equal-allocation A/B testing and RCT design (multi-armed-bandits): a different framework, not a bandit policy.
- Sequential testing and always-valid p-values including mSPRT (multi-armed-bandits): error-controlled continuous reading, not adaptive allocation.
- Contextual bandits (allocation depending on visitor context): excluded; this skill covers the non-contextual problem only.
- Adversarial bandits and EXP3: excluded.
- Gittins index policies: named as a literature comparator only, excluded from the operational policy set.
- Restless and nonstationary bandits: excluded; drift during a run is a stop condition.
- Multi-play, cascade and assortment bandits, and full reinforcement learning on Markov decision processes: excluded.
- Pure greedy allocation as a run policy: comparator only, never the policy.
- Significance levels, p-values and unbiased effect sizes as bandit outputs: excluded claims.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A held design (a field marked not supplied, decision held) is a complete output, not a missing one.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

Line specific notes: D9 binds on the F5 list, above all fixed A/B imports and sequential testing imports. D10 and D11 bind on the seven F3 fields in order. D17 binds on any adoption in field 7: it needs the stopping state reached and field 6 complete. D19 binds on numbers: every number traces to the case sheet, a pre-run design setting, or the run record.

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers; no evidence tags or rule numbers; never claims more than ②.
- ② Framework output: the seven F3 fields in order, then the credit line character exact as the last element.
- ③ Plain-explanation block: the fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方, plus よくある心配と答え. At most 3 numbers. It is explanatory and is not the Master's framework content. Its next steps are design, checking and evidence gathering steps inside this framework's scope (write the design down, check the counts, confirm the update is running), never an adoption the run has not supported and never a marketing tactic.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in the same sentence at first use. Plain wording from Master section 15d: 案 (for arm), 反応の数字 (for reward), その案がいちばんである可能性 (for probability of being best). The word for regret is always written out as いちばんよい案だけを見せていた場合との差 (flagged, not fudged). Trap rule: no abstract noun is left where the reader's trade gives it a different concrete meaning; the event is written out.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all six items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, number caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A], [I], [Local]), element IDs, edge IDs, self-check numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs. Other frameworks are named in ② only where field 1 or field 7 must state the boundary, and there by the Master's own exclusion wording.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master section 7 order)

1. Field 1: decision, one reward with numerator, denominator and window, horizon or stopping rule, and the lost-reward reason for adaptive allocation.
2. Field 2: arms, differences, what is held the same, shared parameters or "none shared".
3. Field 3: exactly one covered policy with its setting. Default Thompson sampling.
4. Field 4: reward distribution family and prior per arm, with the prior's origin or the stated equal-ignorance default.
5. Field 5: update cadence (per unit or batch and batch size), allocation rule under the policy, any floor share or "none".
6. Run: allocation follows the policy only. A manual share change ends the run.
7. Field 6 at the fixed cadence, then field 7 at the stopping state, with the does-not-show sentence.
Missing input rule: an unfilled field is written "not supplied" and every dependent decision is held. Drift in reward rates during a run stops the run; the design is redone, not continued.

## Elements (labels carried from the Master section 3)

Arm; Reward; Policy; Posterior belief; Allocation share; Regret (lost reward); Horizon and stopping rule. Definitions are the Master's section 3 text; the skill adds none.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `multi-armed-bandits` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Multi-armed bandit / 多腕バンディット
- **Subject:** Testing by comparing
- **Core question:** How do we show the best one more while we test?
- **Template slide count:** 5
- **Visual layout and drawing structure:** one row per variant: the same people on day 1, the calculated chance of being best, an arrow, the people on day 2; then one bar a day per variant over the observed period, any winner highlighted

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
