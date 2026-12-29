---
name: hierarchy-of-effects
description: "Diagnose and plan marketing communication across the stages of the Hierarchy of Effects model. Use when planning communication by the stages a buyer moves through."
version: "0.1.8"
---

# Hierarchy of Effects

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
Canonical slug: hierarchy-of-effects | Framework: Hierarchy of Effects | Author credit: Lavidge and Steiner, in the exact credit line at F3 | Skill version: v0.1.8 | Master: hierarchy-of-effects Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field stage placement, bottleneck, and stage-matched plan decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as evidence and checking steps.

## F2 Source pin
Pin: Lavidge and Steiner 1961, Journal of Marketing 25(6), pp. 59 to 62, on the grade A secondary basis in Master source-gate (treatments S1 and S2 read in full, passage cross-checked). Labels: [Secondary] cross-checked published treatments, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Hierarchy of Effects** (`hierarchy-of-effects`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose and plan marketing communication across the stages of the Hierarchy of Effects model):

1. **Target-buyer media-presence and reach data**: Verified audience reach, platform usage, and category-buyer media habits from credible industry or platform sources (dated within 6 months).
2. **Historical channel efficiency and effectiveness baselines**: Actual CPM, reach/frequency, incremental lift, or conversion performance across active channels (last 2 to 4 quarters).
3. **Confirmed total media budget and flighting calendar**: Approved spend envelope, seasonality peaks, and buying-cycle timing constraints (current planning cycle).
4. **Creative and operational production capacity**: Verified ability to supply platform-native creative at the required cadence without quality collapse (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (target-buyer channel-presence audit, historical channel efficiency/effectiveness review, and budget/creative-capacity check). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Audience, offer, and scope: the audience as defined in the brief, the single offer in scope, the alternatives the audience can choose instead (including doing nothing), and the time window for the reading. One offer and one audience per output.
Field 2. Stage placement, all six stages in order, each with its evidence state: awareness (the audience knows the offer exists), knowledge (the audience know what the product has to offer), liking (the audience holds a favourable attitude toward the offer), preference (that favourable attitude has developed to preference over all other possibilities), conviction (preference is coupled with a desire to buy and the conviction that the purchase would be wise), purchase (the attitude is translated into an actual purchase). For each stage: the evidence supplied, or "not supplied", and whether the stage is supported, weak, or not assessed. The starting point before awareness, completely unaware, is recorded where the evidence shows it; it is not counted as a seventh stage.
Field 3. Grouping and bottleneck: the six stages grouped as cognitive (awareness, knowledge), affective (liking, preference), and conative (conviction, purchase), and the single lowest stage where the evidence first breaks or is missing, named as the bottleneck. A later stage is never treated as the bottleneck while an earlier stage in the same output is weak or not assessed on the evidence supplied.
Field 4. Stage objective and measurement for the bottleneck: the objective stated as movement from the bottleneck stage to the next stage only, the measure that would show that movement (matched to the stage: recall or recognition for awareness, comprehension for knowledge, attitude for liking, comparative choice for preference, intention with reasons for conviction, completed transactions for purchase), and the evidence to collect before the next reading. No objective skips a stage.
Field 5. Limits and exclusions check: what this reading does not show, including that movement is not guaranteed to be linear or one-way for every buyer, that a stage measure is not a sales result, and that no stage from AIDA, DAGMAR, or any later variant has been substituted, merged, or added. Any stage assessed from a proxy that does not match Field 4 is named here and the dependent placement is held.
Field 6. Plan decision and next reading: one decision (work on the bottleneck stage, hold and collect the missing stage evidence, or proceed to the next stage because the bottleneck stage is supported), the owner of the next evidence step, and the condition that reopens this reading. A decision to work on a later stage while the bottleneck is an earlier weak or unassessed stage is never issued.
Credit line, written exactly as the last line of every output: 出典：Lavidge and Steiner, "A Model for Predictive Measurements of Advertising Effectiveness", Journal of Marketing 25(6), 1961, pp. 59-62.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- HE1. Are all six stages named exactly and in order, with the unaware starting point never counted as a stage?
- HE2. Is the grouping exact: cognitive (awareness, knowledge), affective (liking, preference), conative (conviction, purchase)?
- HE3. Does every stage carry its supplied evidence or "not supplied", with no rate invented or borrowed?
- HE4. Is the bottleneck the lowest weak or unassessed stage?
- HE5. Is the objective stated exactly as "movement from the bottleneck stage to the next stage only", with a measure matched to that stage?
- HE6. Is any AIDA, DAGMAR, or added-stage import absent, and is any mismatched proxy named in Field 5 with its placement held?
- HE7. Does the decision match the bottleneck, holding where evidence is missing, with liking never read as preference and intention never read as purchase?
- HE8. Are the short attributed phrases used exactly: "know what the product has to offer" (knowledge), "preference over all other possibilities" (preference), "the conviction that the purchase would be wise" (conviction)?

## F5 Exclusions
AIDA; DAGMAR and its goal apparatus; any post-purchase, loyalty, advocacy, or retention stage; loop or reversed-order readings as the 1961 model; sales-only judgments; unsupplied benchmarks or thresholds; tactics and media plans inside the output.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any stage decision, D19 on every stage rate (must trace to the case sheet).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 知っていること, 何がもらえるかわかっていること, ほかの品より選びたいこと.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix scope, place all six stages from supplied evidence only, group and name the bottleneck, set the next-stage objective with its matched measure, run limits and exclusions, decide or hold.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master-gemini-cure1.md). The previous version (skill-gemini-cure1.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/hierarchy-of-effects-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 個人事業主から「認知はあるはずなのに買われない」「投稿を見られているのに予約が入らない」といった相談を受けた場合、F3の前に次の4点だけを集める。欠けている項目は「未確認（not supplied）」と記して進める：
1. 商品・サービスと価格帯（初回利用のハードル）。
2. いま行っている告知と、そこで起きている反応（閲覧、保存、問い合わせ、購入）。
3. 比較対象になりやすい競合や代替手段（他店、自宅で済ませる等）。
4. お客さんから直接聞いた迷い・見送り理由（なければ「未確認」と明記）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 認知・理解・好意・選好・確信・購入のどこで止まっているかを裏づける調査データがない場合、ボトルネック段階を断定せず「仮説（未確認）」と明記する。次の一手として、直近の問い合わせ客または見送り客3〜5人に聞く短い確認質問を提示する。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Aligned stale title version (v0.1.0) and header version (v0.1.3) to v0.1.4, removed dead cross-reference not present in the Drive library, and added a 4-question Solo-Owner Minimum Intake plus an Unverified & Honesty Gate. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `hierarchy-of-effects` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Hierarchy of effects / 効果階層モデル
- **Subject:** How people come to buy
- **Core question:** On the way to buying, which step are people stuck on?
- **Template slide count:** 3
- **Visual layout and drawing structure:** six rising steps in three pairs, a mark under each, goal and decision below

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
