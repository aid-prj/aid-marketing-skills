---
name: branded-attribution
version: "0.1.7"
description: "Measure whether people link a logo, colour, character or sound to the right brand, by fame and uniqueness, after the Distinctive BAT guide. Use when deciding which brand assets are strong enough to use without the name."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Branded Attribution (Distinctive BAT cue measurement)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Header block: FW ID branded-attribution. Framework name: Branded Attribution (Distinctive BAT cue measurement). Author credit, exact form: 出典：Cathal Gillen / Distinctive BAT「The DNA of Distinctive Brands」の Asset Recognition、Brand Attribution、Misattribution と BAT スコア（R+A-M、最大200）、および Distinctive BAT「Distinctive Brand Asset Grid」の4象限に基づく。本マスター第0節に資料を記録。Romaniuk の原典は未検証。 Skill version v0.1.3. Master: branded-attribution Master v1.1, settled 2026-12-20 (Master Doc ID recorded in the lane record after upload.
The `version` field in the front matter is the current version, not the one printed in the line above.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Source pin
Basis: (b) the originator's own published primary, pinned: Cathal Gillen / Distinctive BAT, "The DNA of Distinctive Brands", owner-hosted PDF at the August 2024 URL path, https://www.distinctivebat.com/wp-content/uploads/2024/08/The-DNA-of-Distinctive-Brands-Distinctive-BAT-Guide-To-DBAs.pdf , no publication date in the text, re-verified by direct page fetch 2026-12-20. Kept separate as the same practitioner's own pages: "Distinctive Brand Asset Grid" (quadrant definitions and the Hero threshold) and "Owning A Colour, Difficult But Possible" (the explicit conditional attribution base and a measured example). HOLD: Jenni Romaniuk's 2018 book was not read; its Fame and Uniqueness framework is never used or attributed. HOLD: exact denominators and coding for the guide's own displays, and the guide's printed celebrity discrepancy (components sum to 59, printed score 58), are preserved as recorded, never repaired. Absent evidence is written as Unknown or Not assessed, never filled in.

## What this skill does
Given a cue-response study or study report for a specified non-name cue (a colour, shape, pattern, packaging, character, sound or similar cue with the brand name removed), a named audience and category, and a stated task, it records the protocol, separates Recognition, correct Brand Attribution and Misattribution with their bases, preserves any published BAT score apart from any recomputed sum, maps the grid under a named version, and states the diagnostic decision the record supports, with its holds and next observation.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Branded Attribution (Distinctive BAT cue measurement)** (`branded-attribution`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure whether people link a logo, colour, character or sound to the right brand, by fame and uniqueness, after the Distinctive BAT guide. Use when deciding which brand assets...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## Working procedure
Step 1. Pin the source and the decision: this practitioner guide, the exact cue or execution proxy, the audience, category, market, and the diagnostic question. The unread-book hold is retained in Field 1.
Step 2. Record the protocol before any number: sample and recruitment, exposure, debranding, prompt order and response coding, each as supplied or Unknown. A primed task is recorded as primed.
Step 3. Transcribe the components into separate rows: Recognition, Attribution, Misattribution, each with value, base, coding and status. The Attribution base is stated explicitly every time. A missing component is Not assessed. Zero recognizers leaves a conditional Attribution rate undefined.
Step 4. Preserve any source-published BAT score as published. Recompute Recognition + Attribution - Misattribution only where all three components carry compatible, documented definitions and bases; otherwise the recomputed score is HOLD with the blocker named. Any published-versus-recomputed difference is stated as a discrepancy and preserved.
Step 5. Map the grid under the named version (the guide's 50-point axis lines; the grid article's Hero at at least 50% on both axes where that clarification governs), then read competitor confusion, cue role and touchpoint context, and state the diagnostic decision with its exclusions.
Step 6. Complete the fact sheet and holds, name the next observation, and run the self-check before the output is finished.

## Rules
1. Recognition, Attribution and Misattribution are three different measures and are never collapsed into one percentage. Recognition is how many recognise the cue; Attribution is how many attribute it to the correct brand, on its stated base; Misattribution is wrong-brand naming, coded as the source or case codes it.
2. The Attribution base is stated explicitly in every run. A rate among recognizers is never restated as a rate of the whole sample.
3. A new BAT score is computed only from compatible, documented component definitions and bases. Missing or incompatible bases mean HOLD, with the components reported separately and unscored.
4. A source-published score and a recomputed sum are always separate fields. A discrepancy between them is preserved and never repaired, rounded away or explained.
5. No clamp or minimum is invented for the score. The source states a maximum of 200 and does not specify a minimum or truncation.
6. Misattribution is never plotted as a third grid axis, and never assumed to equal 100 minus Attribution.
7. The grid and the score frame a diagnostic question only. They never issue a keep-or-drop order on their own, and a cue serving reach or meaning is judged on that role separately.
8. No Romaniuk Fame or Uniqueness content, threshold or attribution appears anywhere in an output.
   This rule also governs the words "fame and uniqueness" in the front matter description. Measure and report Recognition, Attribution and Misattribution only.
9. No sales effect, legal ownership claim or complete-ad effectiveness conclusion is drawn from this measurement. Those questions are routed away, named in Field 5.
10. Nothing unassessed is scored, ranked or averaged into a total.

MANDATORY OUTPUT RULES (verbatim from the Master, section 16)
Every run produces exactly these parts, in this order, and no other parts.
Part 1, the 3-line box (reader layer): three lines only. Line 1, the diagnostic decision or conclusion for this case, in plain words, at the same certainty as Part 2. Line 2, one action this week, naming who does what. Line 3, what the reader decides today, or the words: today, nothing new is decided.
Part 2, the framework output: exactly these fields, in this order.
Field 1, Source and scope record: the pinned practitioner guide (Gillen / Distinctive BAT, The DNA of Distinctive Brands, August 2024 URL path, no publication date in the text), the grid version note (guide 50-point axis lines, or the grid article clarification where it governs), the unread-book hold in the words: Romaniuk original not read, Fame and Uniqueness not used, the cue or execution, the audience, category and market, and the diagnostic question.
Field 2, Protocol record: the sample and recruitment, exposure, debranding, prompt order and response coding, each as supplied, or the word Unknown for each item not supplied. A primed task is recorded as primed, never as spontaneous.
Field 3, Component ledger: one row per component, in this order: Recognition, Attribution, Misattribution. Each row states the value as supplied or published, its numerator and denominator or base in words, its coding, and its status: measured, published, or Not assessed. The Attribution row states its base explicitly (among recognizers, or the base the case documents). A component that was not measured reads: Not assessed. Zero recognizers leaves a conditional Attribution rate undefined, recorded as undefined, never as zero.
Field 4, Score and grid record: the source-published BAT score where one exists, stated as published, or the words: no published score in this case. Then the recomputed BAT score, computed as Recognition + Attribution - Misattribution only where Field 3 documents compatible definitions and bases for all three components, otherwise the words: recomputed score HOLD, with the blocking base or definition named. Any difference between the published and recomputed values is stated as a discrepancy and preserved, never repaired. Then the grid position under the named version: the quadrant (Hero, Watchout, Nurture or Amplify) where both coordinates are known and the version's thresholds apply, otherwise the words: grid position not mapped, with the reason.
Field 5, Diagnostic decision: the deficit pattern the record supports (recognition, attribution, misattribution, or no derived conclusion yet), the diagnostic priority question it hands on, and the exclusions for this case stated as guidance: what this record does not support doing, drawn from the Master's exclusions (no keep-or-drop decision on the score alone, no sales or legal claim, no transfer to a different audience, task or execution without a new measurement, as applicable to the case).
Field 6, Fact sheet and holds: every factual claim in the output with its source (case fact, B1, B3, B4, or the library guard) and its status, then every hold and unknown: each missing base, definition or protocol item, what confirming it would allow, and the one next observation that would most change the record, naming who could make it and what it would settle. Where nothing is unknown, this field reads: nothing unknown.
Credit line, printed once at the end of Part 2, exactly: 出典：Cathal Gillen / Distinctive BAT「The DNA of Distinctive Brands」の Asset Recognition、Brand Attribution、Misattribution と BAT スコア（R+A-M、最大200）、および Distinctive BAT「Distinctive Brand Asset Grid」の4象限に基づく。本マスター第0節に資料を記録。Romaniuk の原典は未検証。
Part 3, the plain-explanation block (reader layer): five headed parts in this order, with these Japanese headings: 結論. なぜ. 次にやること, at most 3 steps, each an observation, a check, or an evidence-gathering step this method itself calls for, naming who, when, and what. スタッフへの伝え方. よくある心配と答え, the reader's most likely worry in the reader's words, and the answer. This block is explanatory only. It is not the framework's own content, and it claims nothing Part 2 does not state.
Comprehension rules binding every run, from template sections 16 and 17: the reader layers come first (Part 1, then Part 2, then Part 3). In Parts 1 and 3: at most 2 numbers in Part 1 and at most 3 in Part 3, and only numbers Part 2 states; at most 3 hard terms, each explained in its sentence at first use and then used consistently; one running example, the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or handoff fields. Parts 1 and 3 never state more certainty than Part 2. Every next step names who, when, and what, and uses only what the reader already has first. Where who or when is not in the evidence, the step marks it as to be confirmed in plain words.

## Exclusions, named
The following are kept out of every run, with the Master's reason:
1. Romaniuk's Fame and Uniqueness framework, and any other edition's thresholds or denominator rules: the 2018 book was not read; the lineage is a background note in the guide and the grid article, not a source (Master section 0, HOLD 4).
2. Multi-touch attribution and marketing-mix sales attribution: a different job with different data; this measurement reads memory linkage of a cue, not channel credit (Master sections 1 and 10).
3. Complete-ad effectiveness testing: the unit here is the isolated or debranded cue; an execution in context is a different unit (Master sections 1 and 10).
4. Trademark and legal ownership opinions: survey attribution is not a legal title (Master section 10).
5. Aided preference, liking or agreement scores presented as recognition or attribution: a prompted or evaluative response is not the spontaneous naming this method reads (Master section 3).
6. Normative percentiles, benchmarks or category norms not printed in B1, B3 or B4: no normative database was held (HOLD 5).

## No additions rule
The skill produces only the output in the MANDATORY OUTPUT RULES above. No extra sections, no handoffs inside the output, no campaign, redesign or survey brief in front of or behind the framework output. The plain-explanation block (Part 3) is a chartered layer: it sits in its own bounded part after the framework output, last in the reader order set by the Master, it is labelled explanatory, nothing in it is presented as the framework's own content, it does not distort or replace the framework output, and its next steps are only the observations, checks, and evidence-gathering steps this method itself calls for.

Runtime self-check (run at the end of every run; the result is recorded with the build records and is never printed in an output):
1. Source, cue, audience, task and protocol are pinned, and the practitioner guide is kept separate from Romaniuk's unread book.
2. Recognition, Attribution and Misattribution are distinct fields, each with its base stated or marked Unknown, and a missing component is Not assessed with no score.
3. The Attribution base is stated explicitly, and no conditional rate is converted into an all-sample rate.
4. The source-published score and the recomputed sum are separate, any discrepancy is preserved, and no clamp, rounding or repair is invented.
5. The grid version and threshold source are named, Misattribution is not plotted as a third axis, and the score alone does not decide the cue's fate.
6. No sales, legal ownership or complete-ad effectiveness claim appears.
7. Every exclusion, hold and unknown travels into Field 6, and the next observation is named.

## Internal gate before judging
Before any output goes to judging, it is checked against the output specification, the self-check list, the exclusions, the no additions rule, and the reader-layer rules, and the result is recorded with the build. A failed or unrun gate never reaches a judge.

Fix note, 2026-12-21 (governing reader order pass): this version follows branded-attribution Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `branded-attribution` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Branded attribution (Distinctive BAT) / ブランド想起の測定（Distinctive BAT）
- **Subject:** Measuring
- **Core question:** Do people know it's ours without the name?
- **Template slide count:** 3
- **Visual layout and drawing structure:** one bar for everyone who was asked, the selected part opened out into a second bar by the name they gave, and a dot on a map of four fields

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (clear contrast, one accent, brand colours or neutral greys). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
