---
name: geo-experiments
version: "0.1.7"
description: "Design a test that runs ads in some areas and not in others, after Vaver, Koehler and Au, with a check of precision before it starts. Use when people cannot be split one by one but regions can."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Geo Experiments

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

Canonical slug: geo-experiments | Framework: Geo Experiments | Author credit: Vaver and Koehler (2011), Kerman, Wang and Vaver (2017), and Au (2018), credited in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.7 (first skill for this line) | Master: geo-experiments Master v1.0 (settled 2026-12-20), local record a working file, Drive Doc ID not recorded in this local lane | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the six field geo experiment design, precision gate, validity check, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: Vaver, Jon, and Koehler, Jim, "Measuring Ad Effectiveness Using Geo Experiments," Google Inc., 2011, 8 pp.; Kerman, Jouni, Wang, Peng, and Vaver, Jon, "Estimating Ad Effectiveness using Geo Experiments in a Time-Based Regression Framework," Google, Inc., March 2017, 22 pp.; Au, Timothy C., "A Time-Based Regression Matched Markets Approach for Designing Geo Experiments," Google LLC, 2018, 23 pp. All three downloaded and verified first-hand on 2026-12-20 (title page, readable text layer, printed page numbers), record in source-gate.md in the line folder.
- Evidence labels: [A] the pinned papers, with page locators in the Master; [Local] local design choice. Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), never filled in.
- Vendor tooling is not a source: no platform's geo lift product, defaults, or interface appears as a rule anywhere in this skill.
- Short verbatim quotes appear only in the Master, each with its page locator; outputs use no quotes.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Geo Experiments** (`geo-experiments`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design a test that runs ads in some areas and not in others, after Vaver, Koehler and Au, with a check of precision before it starts. Use when people cannot be split one by one...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
Field 1. Decision question and response metric: the channel and the spend change to be tested (start, stop, increase, or decrease, with its size), the one response metric the decision rests on with its numerator, denominator or unit, and measurement window, and the direction of effect that would change the decision. One spend change only; campaign structure, bids, and creative stay the same in both groups unless one of them is the change named here.
Field 2. Geos and assignment: the non-overlapping geos that partition the market, confirmation of the two geo requirements (ads can be served by geography with reasonable accuracy, and spend and the response metric can be tracked at the geo level), and the assignment of geos to treatment and control, naming the method used: randomized assignment, constrained randomized assignment grouped by pretest size, or a matched markets assignment for a time-based regression design with the reason randomization alone was not used. Cross-boundary travel or shared media between treatment and control geos is named here as a spillover risk, or ruled out with its reason.
Field 3. Periods: the pretest period (no campaign differences across geos, all geos at the same baseline), the test period (only the treatment geos' campaigns change, producing the spend differential), and the cooldown extension, the number of days the reading window runs past the end of the spend change to capture delayed response, or zero with the reason no delay is expected.
Field 4. Precision prediction, completed before launch: the predicted confidence interval half width for the effect, computed from pretest data using pseudo pretest and test periods of the planned lengths across many random assignments, set against the effect size that would change the decision. If the predicted half width is larger than that effect, the output is a hold and the experiment does not launch as designed. The design choices this prediction covers (number of geos, test fraction, size of the spend differential, period lengths) are recorded here.
Field 5. Validity checks: the assignment was realized as designed (the spend differential actually appeared in the treatment geos and not in the control geos), no campaign difference other than the named change appeared in either group, spend and response were tracked at the geo level for both groups for all periods, and spillover into control geos was checked. Any failure voids the result.
Field 6. Result and decision: the estimated incremental effect and the return on the changed spend, each with its confidence interval, the incremental cost and the incremental response stated separately, and one decision, scale, stop, keep current spend, or hold and rerun, plus one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：Geo Experiments は Vaver and Koehler (2011)、Kerman, Wang and Vaver (2017)、Au (2018) の地域実験の研究に基づく（Master §0 参照）。
END OUTPUT SPEC

The six fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never shown in an output)

- INV1. Are the geos non-overlapping, and are both geo requirements confirmed: geo-targeted delivery with reasonable accuracy, and spend and response tracked at the geo level?
- INV2. Was the assignment randomized, constrained randomized, or matched under the matched markets conditions, with the method and reason recorded, and never hand picked for size or expected response?
- INV3. Is there exactly one spend change, in the treatment geos only, with campaign structure, bids, and creative otherwise the same in both groups?
- INV4. Were the response metric, the periods, and the cooldown fixed before launch, and does the reading window cover the response delay?
- INV5. Was the precision prediction computed from pretest data before launch, and is its half width smaller than the effect that would change the decision?
- INV6. Do the validity checks pass: realized differential in treatment only, no other campaign difference, complete geo level tracking, spillover checked?
- INV7. Does the analysis model match the geo count (geo-based regression for many geos, time-based regression for few), and does the decision match the interval: an interval straddling the decision point is a hold or a keep, never a scale?

Each item is answered yes or no against the finished output. Any "no" changes the affected decision to hold, or voids the reading, per the Master. The run of this check is recorded through the F9 gate, never printed inside an output. Per the F4 amendment (prevention pack section G, S5), this list is run and recorded with the build; it is never reproduced in a reader facing output.

## F5 Exclusions (named; from the Master, §13.3)

- Before and after comparisons presented as geo experiments: no assigned control group, no causal claim.
- Hand picked treatment regions presented as a matched design: matched markets is the systematic AU2018 search under named constraints, not convenience selection.
- Platform attributed conversions, last click reports, and media mix model outputs as substitutes for a run: they may motivate a spend change to test, they are not a test and cannot carry field 6.
- Media mix modeling itself, and multi-touch attribution: separate frameworks, not imported. A geo result may calibrate them downstream, outside this skill's output.
- Synthetic control and difference-in-differences as the analysis of record: held at Master §13.2. The analyses of record are geo-based regression and time-based regression.
- Survey-only outcomes with no geo level tracking as the response metric: excluded unless the survey is fielded per geo per period and recorded as such.
- Inventing pretest history, a predicted interval, or an effect size to complete field 4: not supplied means held, and no prediction means no launch.
- Vendor geo lift products and their automated assignment, minimum budget, and duration defaults: not adopted as rules (Master §13.2). A vendor tool may execute a design, it does not set one.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no media plan or tactic brief in front of or instead of the framework's own output. A hold is a complete output, not a missing one.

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

Line specific notes: D9 binds on the F5 list, above all media mix modeling, synthetic control, and vendor product defaults. D10 and D11 binds on the six F3 fields in order, with field 4 completed before any launch. D17 binds on any scale decision: it needs fields 1 to 5 complete, field 4 passing, and field 5 passing. D19 binds on numbers: every number in an output traces to the case sheet, or is a design number the output itself derives and shows the derivation for in field 4.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance; ③ the plain-explanation block, stated as not the Master's content. The prescribed credit line is placed as the exact last line of the output.
- ① まず3行: three lines only; at most 2 numbers, each a case fact or a design fact the point needs; no evidence tags or rule numbers; never claims more than ②.
- ② Framework output: the six F3 fields in order.
- ③ Plain-explanation block: placed in a separate bounded container after the framework output, stated as not the Master's content (e.g., "※このブロックは解説用であり、Masterのコンテンツではありません"). The fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, names nothing ② left unknown as if known, and its next steps are design, checking, and evidence gathering steps inside this framework's scope (write the regions and the split down, pull past sales by region, run the width calculation), never a decision to scale spend the test has not supported and never a media tactic.
- Credit line: the prescribed credit line must be the exact last line of the output, placed after ③.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in the same sentence at first use. Preferred plain wording from Master §15d: 広告を出す地域と出さない地域に分けて比べる (for the geo experiment itself), 広告がなかったら起きなかった分 (incremental), だいたいこの範囲に入るという幅 (the interval, with its width as the point), 広告を今まで通りにする地域 (control), 広告を変える地域 (treatment). Trap words: 設計 in a reader layer is written as 段取り or 進め方 where it means a plan; 離脱 is never used in a reader layer, the event is written out.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all seven items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, number caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A], [Local]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7 order)

1. Field 1: the one spend change, its size, the response metric with unit and window, and the effect size that would change the decision.
2. Field 2: list the geos, check the two geo requirements, name the spillover risk, choose the assignment method (randomized or constrained randomized for many geos; matched markets for a time-based regression design where geos are few, very unequal, or constraints bind, with the reason recorded).
3. Field 3: pretest, test, and cooldown lengths, with the delay reason for the cooldown.
4. Field 4: precision prediction from pretest data (pseudo pretest and test periods of the planned lengths, many random assignments, average variance of the effect coefficient). If the predicted half width exceeds the effect that would change the decision, stop: output the design with a hold, naming which design change would narrow it. Never launch an unreadable design under this framework's name.
5. Run: change nothing but the named spend change, in the treatment geos only, for the full test period.
6. Field 5: realized differential per group, other campaign differences, geo level tracking completeness, spillover check. Any failure voids the result.
7. Field 6: analysis model by geo count (geo-based regression for many geos, time-based regression for few); incremental effect and return on changed spend with confidence intervals; incremental cost and response separately; one decision (scale, stop, keep current spend, or hold and rerun); what the result does not show.
Missing input rule: an unfilled field is written "not supplied" and every dependent field is held. No field is filled from a result seen before the design and the precision prediction were fixed.

## Elements (labels and definitions carried from the Master §3)

Geos; assignment; spend differential; response metric; pretest period; test and cooldown periods; precision prediction; analysis model (geo-based regression, time-based regression). Definitions, evidence needs, and missing input actions are as recorded in the Master §3 table, which is the record.

## Changelog

- v0.1.0 (2026-12-20): first skill for geo-experiments, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block by script and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `geo-experiments` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Geo experiment / 地域実験（ジオ実験）
- **Subject:** Testing by comparing
- **Core question:** Does the ad work? Test it town by town
- **Template slide count:** 5
- **Visual layout and drawing structure:** a map of sampled areas, marking the randomized ad group, with the weeks before, during and after to scale, and luck against the gap needed; then one dot for each area and the gap between the two averages measured from zero
- **Drawing note:** the scene, items and counts in the layout line above come from the template's own sample. Keep the structure and draw this run's own areas, assignment, periods and results.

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
