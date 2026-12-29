---
name: ad-lift-precision-gate
version: "0.1.6"
description: "Check before an ad lift study whether it can detect anything at its size and budget, and what to change if it cannot. Use before paying for a test or when a small test shows no effect."
---

# Ad-lift precision and power gate

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: ad-lift-precision-gate | Framework: Ad-lift precision and power gate | Author credit: Library maintainers synthesis, in the exact credit line at F3 | Skill version: v0.1.6 | Master: ad-lift-precision-gate Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field precision and power gate at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as checking and redesign steps.

## F2 Source pin
Pin: Google Ads Help, "Set up Conversion Lift based on users", read first-hand 2026-12-20 [A]; secondaries [S] as in Master source-gate (Meta summaries, Cohen power treatment, geo design sources). Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Ad-lift precision and power gate** (`ad-lift-precision-gate`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check before an ad lift study whether it can detect anything at its size and budget, and what to change if it cannot. Use before paying for a test or when a small test shows no...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Study claim and decision: the campaign or campaign group, the one conversion outcome with numerator, denominator and window, the smallest lift worth acting on stated both as an absolute difference and as a relative lift on the baseline, and the decision the result will inform (launch the study, scale, hold, or stop), fixed before any power figure is read.
Field 2. Design identification: user-level randomised or geo-level, the randomisation unit in one line, the split or holdback share, the number of units per arm (users per arm, or geos per arm and periods), and the estimand (intent-to-treat over all assigned, or the geo-level average effect); a design whose unit cannot be named is held.
Field 3. Precision inputs, each stated or marked not supplied: baseline rate or baseline mean and its variance, alpha and sidedness, target power, expected exposure share in the test arm if the claim is about the exposed, and for a geo design the between-geo variance, the number of geos, the pre-period length and the pre-period fit or correlation, or the simulation basis.
Field 4. Computation matched to the design: for a user-level binary outcome, required users per arm n equals (z for alpha plus z for power) squared times [p1 times (1 minus p1) plus p2 times (1 minus p2)] divided by (p2 minus p1) squared, or the inverted MDE from the available n, with every input substituted and the arithmetic shown; for a user-level continuous outcome, n per arm equals 2 times variance times (z for alpha plus z for power) squared divided by delta squared; for a geo design, no user-count formula is used, and the MDE or power is taken from the geo-level variance, geo counts and pre-period basis in Field 3, by pre-period simulation, time-based regression residuals, or the design effect DE equals 1 plus (m minus 1) times rho applied to state the effective sample size, with the method named.
Field 5. Feasibility verdict, one of three, with the gap stated as a number: PASS TO LAUNCH (the design detects the Field 1 smallest lift at the stated power, and the platform feasibility signal, where one exists, is at or above the level the brief requires), REDESIGN (a named lever in Field 6 closes the gap within the stated window and budget), or DO NOT LAUNCH (the detectable effect exceeds the smallest lift worth acting on, or a Field 3 input is missing and cannot be supplied before launch); post-hoc power on an observed result is never a verdict.
Field 6. Redesign levers and limits: levers ranked by precision gained per cost (longer window, larger holdback or more geos, broader campaign scope or a more frequent outcome, better geo matching or a longer pre-period, a larger smallest lift worth acting on only if the decision in Field 1 still makes sense), each with its cost, and the limits line: what this gate does not show, including that passing the gate does not show the campaign works, only that the study can detect the stated effect if it is there.
Credit line, written exactly as the last line of every output: 出典：ライブラリによる編集, "Ad-lift precision and power gate", built from Google Ads Help, "Set up Conversion Lift based on users" (feasibility and study power), standard statistical power analysis after Cohen (1988), and geo-experiment design sources marked secondary in the Master; no single author text.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- PG1. Is the smallest lift stated absolute and relative, and was it fixed before the computation?
- PG2. Is the randomisation unit named, and does the formula match that unit?
- PG3. Are baseline and variance stated, or is the verdict held?
- PG4. Is the arithmetic shown with inputs substituted, and recomputed?
- PG5. Are alpha, sidedness and power stated?
- PG6. For a geo design, does the MDE rest on a geo basis only, never on user counts?
- PG7. Is the verdict one of the three, with a numeric gap, ranked levers, and limits?

## F5 Exclusions
Post-hoc or observed power; threshold, alpha, sidedness or outcome changed after seeing data; user-level formula on geo, store or time-cluster designs; platform product names, interfaces and defaults as rules; brand lift survey outcomes; invented baselines, variances or pre-period fits.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A DO NOT LAUNCH verdict is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any launch verdict, D19 on every number (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ② six fields in order. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. Credit line exact and last. Limits: at most 3 numbers in ③, at most 3 jargon terms in ① and ③ explained at first use, no tags or rule numbers in ① or ③. Plain wording: 見つけられる一番小さい増え方, 本当にある増え方を見つけられる見込み, 広告なしで普段ある割合.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix threshold, name unit, state inputs, compute with matched method, verdict with gap, rank levers.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `ad-lift-precision-gate` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Ad test size check / 広告テストの、人数の関所
- **Subject:** Testing by comparing
- **Core question:** Before we pay: can this ad test show anything?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a curve of the smallest gap a test can see by number of people, the gap we care about as a dashed line, and under it one bar: people we have and people missing; then one bar for each fix against the line of people needed

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
