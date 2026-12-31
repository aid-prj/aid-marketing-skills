---
name: kano-model
version: "0.1.6"
description: "Sort features into must-have, more-is-better and delightful with Kano's paired questions. Use when deciding which parts of a product or service to keep, improve or add."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Kano Model

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- Framework: Kano Model (the theory of Attractive Quality), kano-model
- Authors: Noriaki Kano, Nobuhiko Seraku, Fumio Takahashi and Shin-ichi Tsuji, in the exact form the Master prescribes: 狩野紀昭ほか『魅力的品質と当り前品質』(1984年)
- Skill version: v0.1.6
- Master: kano-model Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, Kano, "Life Cycle and Creation of Attractive Quality", retrieved in full as a PDF, for the theory, the six patterns, the questionnaire style, the Others rules, the life cycle, and the documented cases [A]; the 1984 paper's abstract held via CiNii (DOI 10.20684/quality.14.2_147) [A]; cross-checked secondary for the paired question wording, the 5 by 5 evaluation table, the mode and tie rule, the Better and Worse coefficients, and the priority reading, from Berger and colleagues (Center for Quality of Management Journal, 1993) and independent method guides [SECONDARY]. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", never filled in.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## What this skill does

Given a named offering, its quality elements, and paired answers (or paired answer tallies) from a named respondent group, it converts every answer pair by the fixed evaluation table, counts A, O, M, I, R, Q per element, reads each element's category by the mode rule, computes the Better and Worse coefficients, and writes the priority reading in M, then O, then A order, ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (securing a Must-Be element, re-surveying, checking a flagged question).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Kano Model** (`kano-model`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Sort features into must-have, more-is-better and delightful with Kano's paired questions. Use when deciding which parts of a product or service to keep, improve or add):

1. **Decision question and falsifiable hypotheses**: Documented strategic or product decision the research must inform, with explicit criteria for what evidence would change the decision (current cycle).
2. **Verified participant recruitment criteria and sample frame**: Defined target-buyer screening rules, actual customer/non-customer lists, and minimum sample size (dated within 30 days).
3. **Existing internal behavioral and feedback baseline**: Summary of prior interviews, support tickets, churn notes, or usage logs so new research tests real gaps rather than repeating known facts (dated within 6 months).
4. **Research ethics, consent, and privacy compliance rules**: Confirmed participant consent wording, recording permissions, and data-handling rules (current policy).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (prior-feedback audit, decision-question and kill-criteria sign-off, and verified participant screening frame). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。品質要素は1つずつ分けて書く。分類は、回答の組の集計からだけ決める。

1. 対象行：対象の商品・サービスの名前と今の姿を一文で書く。決める人の名前。答えた人の集まり（誰が何人か）。品質要素の一覧を、要素ごとに番号を付けて書く。
2. 分類：要素ごとに、回答の組の数を評価表でA（魅力的）、O（一元的）、M（当り前）、I（無関心）、R（逆）、Q（疑わしい）に振り分けた数を書く。最も多い分類をその要素の分類とし、同数の場合は不満の危険が強い方（M、O、A、Iの順）を採り、同数だったことを書く。Rが1つでもあれば、その事実を書く。Qは集計から外し、質問の書き方を確認する対象として書く。
3. 係数：要素ごとに、良くなる度合い＝（A＋O）÷（A＋O＋M＋I）と、悪くなる度合い＝－（O＋M）÷（A＋O＋M＋I）を、小数第2位まで書く。RとQは分母に入れない。
4. 読みと順番：分類をもとに、まず落としてはいけない要素（M）、次に良くするほど効く要素（O）、その次に喜ばせられる要素（A）、お金をかけない要素（I）を、要素名で挙げる。分類は調査時点のもので、時間がたてば変わりうることを書く。
5. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、分類を平均して1つの満足度スコアにすること、魅力的と出た要素を永久の強みとして扱うこと、の2つは毎回挙げる。
6. 出典行：最後に次の行をそのまま置く。
出典：狩野紀昭ほか『魅力的品質と当り前品質』（1984年）のKanoモデルに基づく。

## Category definitions (Master section 3, binding)

- Attractive Quality (A, 魅力的): sufficient brings satisfaction; insufficient brings no dissatisfaction, because the element was not expected [A].
- One-Dimensional Quality (O, 一元的): satisfaction rises with sufficiency and dissatisfaction rises with insufficiency, in proportion [A].
- Must-Be Quality (M, 当り前): sufficient is taken for granted and brings no satisfaction; insufficient brings strong dissatisfaction [A].
- Indifferent Quality (I, 無関心): neutral feeling in both states [A].
- Reverse Quality (R, 逆): perception runs opposite to the producer's effort; any R count is reported, never discarded or folded away [A].
- Skeptical Quality (Q, 疑わしい): the answer pair is doubtful (like both states, or dislike both states); Q is excluded from the category counts and both coefficients, and the question wording is checked [A for the pattern; SECONDARY for the handling, S2 and S4].

## Evaluation table (Master section 3, E10) [SECONDARY, S2]

Rows are the functional answer (element present or sufficient), columns the dysfunctional answer (element absent or insufficient), each in the order: Like, Expect, Neutral, Tolerate, Dislike.

| Functional / Dysfunctional | Like | Expect | Neutral | Tolerate | Dislike |
|---|---|---|---|---|---|
| Like | Q | A | A | A | O |
| Expect | R | I | I | I | M |
| Neutral | R | I | I | I | M |
| Tolerate | R | I | I | I | M |
| Dislike | R | R | R | R | Q |

- Category decision rule [SECONDARY, S3]: the category is the most frequent letter; ties resolve toward M, then O, then A, then I, and the tie is recorded.
- Coefficients [SECONDARY, S4]: Better = (A + O) / (A + O + M + I); Worse = minus (O + M) / (A + O + M + I), to two decimal places. R and Q never enter the denominator.
- Others rule [A, Master section 3, E9]: the Others option stays in every questionnaire; a pilot item with Others over 10 percent of the pilot sample is investigated and reworded before counting; Others at or under 1 percent on every full survey item certifies high confidence.

## Exclusions (named, Master section 13.3)

- Single scale importance or satisfaction ratings, as a classification method.
- Averaging categories or coefficients into one overall satisfaction score for the offering.
- Herzberg's Motivator-Hygiene theory, as this skill's method (the author's stated influence, lineage only).
- Attractive Quality Creation (AQC) and latent requirement extraction, as outputs of this skill.
- Jobs to be Done, QFD, and other outside frameworks, as this skill's method.
- Demand forecasting, pricing, and sales prediction, as outputs.
- Presenting a category as a permanent property of an element, or as a promise of sales.
- Treating Reverse responses as errors and discarding them.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 9 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: securing a classified Must-Be element, re-surveying, checking a flagged question), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the category definitions, the evaluation table, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: Library maintainers.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `kano-model` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Kano model / 狩野モデル
- **Subject:** Offer and price
- **Core question:** What should we fix, and what will delight people?
- **Template slide count:** 3
- **Visual layout and drawing structure:** three curves on happy and unhappy by how well it is done, each tied to its box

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
