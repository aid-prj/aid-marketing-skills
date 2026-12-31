---
name: fmri-creative-pre-test
version: "0.1.6"
description: "Read what an fMRI ad study can and cannot tell you about a creative. Use when an agency or article cites brain scans. It runs no scans and never treats a brain activation as evidence that an ad will sell."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# fMRI (Creative Pre-Test)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Header: fmri-creative-pre-test, fMRI, framework, Creative Pre-Test stage. Credit: Falk, Berkman and Lieberman (2012); Gore (2003); Poldrack (2006), as pinned in the Master. Skill version v0.1.3. Master: fmri-creative-pre-test Master v1.0, 2026-12-20 (Doc ID recorded in the lane gate records after upload).

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Purpose
Audit an fMRI study design, report, or vendor claim about advertising: decide, per claim, whether it may be carried as a bounded group-level ranking hypothesis, must be downgraded to exploratory, or must be rejected. This skill does not run scans, does not diagnose anyone, and never presents a brain activation as proof an ad will sell.

## Source pin
A1 Falk, Berkman and Lieberman (2012), Psychological Science 23(5), 439-445, DOI 10.1177/0956797611434964, author manuscript and PMC text. P1 Gore (2003), JCI 112(1), 4-9, BOLD background only. A2 Poldrack (2006), Trends in Cognitive Sciences 10(2), 59-63, DOI 10.1016/j.tics.2005.12.004, reverse inference limit. HOLD: Venkatraman et al. (2015), Huettel (2014), A1 supplements and disputed magnitude wording, all proprietary vendor protocols, pipelines and norms. Absent evidence is written not supplied, never filled in.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **fMRI (Creative Pre-Test)** (`fmri-creative-pre-test`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Read what an fMRI ad study can and cannot tell you about a creative. Use when an agency or article cites brain scans. It runs no scans and never treats a brain activation as...):

1. **Verified creative brief, target audience, and single business objective**: Approved communication objective, target buyer definition, and planned media placement/format (current campaign).
2. **Historical creative or brand-lift benchmark data**: Category or account norm scores, past test-to-market validity records, and baseline brand/conversion metrics (dated within 12 months).
3. **Test stimuli and sample-size feasibility**: Finished or rough test assets, realistic respondent recruitment pool, and budget/timeline for fielding (current cycle).
4. **Measurement validity and decision-threshold rules**: Pre-agreed pass/fail score cutoffs and documented evidence that the chosen test metric correlates with in-market sales or lift (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (campaign-brief lock, category/account norm lookup, sample-size/budget feasibility check, and pass/fail cutoff agreement). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES
Present every output in the settled reader order: ① plain conclusion first, ③ plain next steps and plain block second, ② the full framework output last. The framework output itself follows this specification word for word:

BEGIN OUTPUT SPEC
[Local] Field=Audit header | Content=the study or claim under audit (who ran it, for which ads or campaigns, for which decision), the material supplied (report, paper, vendor summary, or claim only), and the date | Unknowns=any item not supplied is written not supplied | Next decision=fixes what is being judged and on what evidence
[Local] Field=Criterion row | Content=the population criterion the neural result is said to predict: exact endpoint (what was counted), population, month before and month after or other stated window, denominator or unit, and whether the criterion was observed independently of the scan results | Unknowns=endpoint, window or denominator not supplied is written not supplied; a ranking with no criterion is not a validated forecast | Next decision=states whether any forecast claim can be tested at all
[Local] Field=Units row | Content=three counts kept separate: participants recruited and participants analyzed; stimuli or ads shown; and independent campaign or market outcomes compared. Many participants do not create many independent outcomes | Unknowns=a count not supplied is written not supplied, never merged with another count | Next decision=states how much independent evidence the comparison actually contains
[Local] Field=Signal and contrast row | Content=that the measure is the BOLD signal, an indirect blood oxygen signal that follows neural activity by seconds, not a direct reading of thought, feeling or buying; the contrast actually compared (which condition against which condition); and any region label kept as a region label, never rewritten as a mental state | Unknowns=contrast not supplied is written not supplied | Next decision=stops a blood signal from being read as a mind reading
[Local] Field=Region and provenance row | Content=the region of interest and contrast: whether they were specified before the population outcome was known (a priori), what prior work or rationale supplied them, and which region, if any, served as a control region; a region or contrast chosen after the outcome was known is recorded as outcome-informed | Unknowns=timing or rationale not supplied is written not supplied, and the forecast label is withheld | Next decision=states whether a prospective forecast label is allowed or must be withdrawn
[Local] Field=Reverse inference row | Content=every place the material turns activation in a region into a named mental state, emotion, liking, intent or cause; for each, whether the region is shown to be selective for that process, or the claim is downgraded to an unproven interpretation; activation alone never proves the named state | Unknowns=selectivity evidence not supplied is written not supplied | Next decision=separates a measured activation from an interpretation of it
[Local] Field=Comparator row | Content=what the neural result was compared against: the same participants' self-report judgments where supplied, any control region, and any simpler behavioral measure; and whether the neural ranking and the comparator ranking agreed or differed | Unknowns=comparator not supplied is written not supplied; no added value over simpler measures may be claimed without one | Next decision=states whether the scan added anything a cheaper measure did not
[Local] Field=Claim disposition | Content=one disposition per claim in the material: carry as a bounded group-level ranking hypothesis within its declared scope; downgrade to exploratory (retrospective or unproven interpretation); or reject (endpoint substitution, per-person verdict, sales proof, or a mental state presented as proven). Plus the audit decision: use the material for the named decision, use only with the named downgrades, or do not use; the owner of the next step; and the observation that would reverse the decision | Unknowns=a claim whose supporting row is not supplied receives no stronger disposition than exploratory | Next decision=closes the audit
出典行：最後に次の1行をそのまま書く。
出典：Falk, Berkman and Lieberman (2012) の神経フォーカスグループ研究と、Gore (2003) および Poldrack (2006) の方法上の限界に基づく fMRI 監査手順です。原著に基づきますが、2015年比較研究と教科書は未検証のため含みません。
END OUTPUT SPEC

## Elements and rules (summary, Master governs)
Criterion, units (participants, stimuli, independent outcomes, never merged), BOLD signal and contrast, region and provenance (a priori or outcome-informed, control region), reverse inference check, comparator. Edges FM-E1 to FM-E5 and invariants INV-1 to INV-4 in the Master govern every disposition. Procedure: Master section 7, steps 1 to 8, in order.

## Exclusions, named
No vendor proprietary protocol, scanner pipeline, preprocessing recipe, statistical threshold, or norm database. No EEG, EDA, or facial EMG material (separate line fmri-creative-pre-test). No Venkatraman et al. (2015) findings. No Huettel (2014) textbook material. No individual diagnosis, lie detection, or per-person reading. No claim that activation proves sales, liking, desire, intent, quitting, enrollment, or completion where the criterion was calls or inquiries.
EEG, EDA and facial EMG material is covered by `neurophysiological-measures`.

## Plain layer rules
The plain block form is fixed: 結論, なぜ, 次にやること (up to 3 this week), スタッフへの伝え方. No unexplained jargon, no new claims, and it never claims more than the framework output. Reader limits: at most 2 numbers in ①, at most 3 in ③, at most 3 jargon terms explained at first use, one running example, one analogy at most, no evidence tags or rule numbers in ① and ③. Actions name who, when, what, effort, and money; missing who or when is marked 【要確認】.

## Runtime self-check
Run the Master's self-check list at the end of every run and record the result in the gate records only. It is never shown in any output. The list, in the Master's order:
1. Source pin A1, A2, P1 present with locators and HOLDs named.
2. Criterion row complete or not supplied, endpoint never substituted.
3. Three unit counts separate.
4. Signal described as indirect BOLD contrast, never as thought or buying.
5. Provenance recorded; forecast label only when a priori.
6. Every mental-state wording passed the reverse inference row.
7. Comparator present before any added-value claim.
8. Disposition per claim matches its rows; no claim stronger than its evidence.
9. Exclusions named: no scans run, no diagnosis, no vendor protocol, no 2015 or textbook material.
10. Credit line exact and last.
11. Plain block present in the settled reader order, no new claims, no unexplained jargon.
12. No em dash anywhere in the output.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `fmri-creative-pre-test` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** fMRI ad test check (brain scans) / fMRI（脳の画像）を使った広告テストの点検
- **Subject:** Measuring
- **Core question:** Did the brain scan pick the ads that worked?
- **Template slide count:** 5
- **Visual layout and drawing structure:** the same ads put in order three times, joined by lines that cross, with six circles for the six possible orders; then each claim as a full line as far as the facts go and a dashed line beyond
- **Drawing note:** the scene, items and counts in the layout line above come from the template's own sample. Keep the structure and draw this run's own ads or stimuli, comparison measures and orderings.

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
