---
name: pact-copy-testing
version: "1.2.5"
description: "Check a planned ad test against PACT, the nine principles for copy testing issued by US agencies in 1982. Use when buying or designing ad research and asking whether the test itself is sound."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# PACT (Positioning Advertising Copy Testing, 1982)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Header: FW ID pact-copy-testing. Skill version: v1.2.5. Framework name: PACT. Author credit: PACT (1982), the nine principles issued by 21 United States advertising agencies, reported as Yuspeh (1982), Journal of Advertising 11(4), pp. 3-29, as prescribed by the Master. Master: pact-copy-testing Master v1.0, settled 2026-12-20 (local master.md in this lane).
Source pin: secondary basis only, as pinned in the Master settlement record: S1 Pechmann and Andrews (2010) chapter proof hosted by the FTC, listing the nine principles at PACT (1982, p. 10-27) and adding a tenth separately; S2 Southern Illinois University Office of Scale Research reports TR-93-03 and TR-95-01; S3 Belch and Belch Figure 15.6 as reproduced in course material; S4 publisher and JSTOR metadata for identity only. The 1982 original body is not held; no output claims its wording. Evidence labels used in this skill file only: [secondary] the pins above; [Local] the library working rule. In outputs, absent evidence is written "not supplied", never filled in.
Charter statement: this skill is bounded to auditing a copy test design against the nine PACT principles. It states on its face that the Master limits the framework to that scope, that the plain explanation block in every output is explanatory and is not the Master's framework content, and that the excluded items named below are not part of this skill.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **PACT (Positioning Advertising Copy Testing, 1982)** (`pact-copy-testing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check a planned ad test against PACT, the nine principles for copy testing issued by US agencies in 1982. Use when buying or designing ad research and asking whether the test...):

1. **Verified creative brief, target audience, and single business objective**: Approved communication objective, target buyer definition, and planned media placement/format (current campaign).
2. **Historical creative or brand-lift benchmark data**: Category or account norm scores, past test-to-market validity records, and baseline brand/conversion metrics (dated within 12 months).
3. **Test stimuli and sample-size feasibility**: Finished or rough test assets, realistic respondent recruitment pool, and budget/timeline for fielding (current cycle).
4. **Measurement validity and decision-threshold rules**: Pre-agreed pass/fail score cutoffs and documented evidence that the chosen test metric correlates with in-market sales or lift (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (campaign-brief lock, category/account norm lookup, sample-size/budget feasibility check, and pass/fail cutoff agreement). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
MANDATORY OUTPUT RULES, pact-copy-testing PACT. Every run produces exactly these fields, in this order, for one proposed or completed copy test of one advertising execution or one set of alternative executions:
Field 1 Test and decision line: the execution or executions to be tested (name or description as given in the case material, or not supplied), the advertising objective the test must serve (copied from the case material, or not supplied), and the decision the test results will be used for (copied from the case material, or not supplied). A test with no stated objective or no stated decision is recorded as such, never supplied by the skill.
Field 2 Advance agreement line: what was agreed, before the test, about how the results will be used, including any pass mark or decision rule the case material states, or not supplied. An agreement invented after results are known is recorded as no advance agreement.
Field 3 Principle audit, P1 to P9 in order, one line per principle, each line stating the principle in the Master's section 3 wording, the case evidence for it, and a verdict of meets, does not meet, or not supplied: P1 measurements relevant to the objectives; P2 agreement in advance about how results will be used; P3 multiple measurements; P4 based on a model of human response (reception, comprehension, response); P5 consideration of whether the stimulus should be exposed more than once; P6 alternative executions tested at the same degree of finish; P7 controls to avoid the biasing effects of the exposure context; P8 basic considerations of sample definition taken into account; P9 reliability and validity demonstrated. No principle is marked meets on intention alone; evidence must be in the case material.
Field 4 Overall judgment line: one of sound to use for the stated decision, not yet sound for the stated decision, or cannot judge, with the principles that decide it named by their P numbers. A test that does not meet P1 or P2 is never judged sound. A test with any principle on not supplied is judged cannot judge on that point, and the missing evidence is named.
Field 5 Break and exclusion line: what breaks if each does-not-meet or not-supplied principle is left unfixed, stated as a concrete risk to this decision, and the exclusions from Master section 13.3 that this run applies, stated as guidance for this case.
Field 6 Next evidence line: for each does-not-meet or not-supplied principle, the one action that would settle it (what to agree, add, change or check, and who owns it where the case material names an owner), and the owner's open decision, where the audit leaves one, named as the owner's. No sales, recall or persuasion result is promised in any field, and no numeric score, norm or cutoff is produced.
Credit line, printed exactly, as the last line of every framework output: 出典：PACT（Positioning Advertising Copy Testing、Journal of Advertising、第11巻第4号、1982年、3～29ページ）の9原則に基づく。9原則の内容は二次資料の一致により確認し、原典本文は未保持である。
END OUTPUT SPEC

## How to run
1. Write Field 1 from the case facts only: executions, objective, decision, each or not supplied.
2. Write Field 2: the advance agreement as recorded before the test, or not supplied; an agreement made after results were known is no advance agreement.
3. Audit P1 to P9 in order in Field 3, each from case evidence, verdict meets, does not meet, or not supplied. Intention, effort, cost or a vendor assurance is never evidence.
4. Write Field 4 by its rule: P1 or P2 not met is never sound; any not supplied is cannot judge on that point, with the missing evidence named.
5. Write Field 5: one concrete break risk per failed or missing principle, plus the exclusions applied to this case.
6. Write Field 6: one settling action per failed or missing principle, and the owner's open decision named as the owner's where Field 4 leaves one.
7. Run the runtime self-check (Master section 13.1, INV1 to INV6) at the end of every run. Record its result with the build records. Never print the self-check, its items, or its answers in an output.

## Exclusions (named, from Master section 13.3)
The Pechmann and Andrews tenth item (baseline measurements and or control groups) as a PACT principle; Furse and Stewart psychometric interpretation as PACT; any vendor copy test system and its scores, norms or benchmarks (including LINK and Test Your Ad); copy writing, execution design and media planning; post-launch tracking; any prediction of sales, recall or persuasion for a case; any numeric cutoff for passing a principle.
No additions rule: this skill produces only the output in the MANDATORY OUTPUT RULES, in the reader order of Master section 16 (first the plain conclusion box, then the full framework output), then the plain explanation block. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output.

## Reader layers
Every output is presented in this order: ① the plain conclusion box (まず3行) first; ② the full framework output (Fields 1 to 6, ending with the credit line exactly) second; ③ the plain explanation block (結論, なぜ, 次にやること at most 3 and within this week, スタッフへの伝え方) last. Limits from Master section 16 bind: at most 2 numbers in ① and at most 3 numbers in ③, only case facts; at most 3 trade terms across both plain layers, each explained in its sentence at first use; one running example, the case's own business; at most one analogy; no evidence labels, rule numbers, or framework IDs in ① and ③; ① and ③ claim no more than ②, carry its provisional wording at the same strength, add no fact, cause, or promised outcome, and their next steps stay inside this framework's scope as checks and observations, naming an owner's open decision as the owner's where ② leaves it open. The plain block is explanatory and is not the Master's framework content.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] PACT (1982) was written for formal advertising copy tests, but solo owners often need to sanity-check a small flyer, Instagram ad, or headline test before spending 10,000 to 50,000 yen. Before auditing P1 to P9, collect four short items (mark missing items 「未確認（not supplied）」):
1. 比べたい広告案・チラシ案（1〜2案、またはテストしたい見出し）。
2. この広告で狙う1つの目的（例：予約クリック、LINE登録、来店クーポン提示）。
3. テスト結果で変える判断（例：クリック率が高い方だけ本配信する／反応が◯件未満ならやり直す）。
4. 予算と試す人数・期間（例：Instagram広告1万円・7日間、または店頭チラシ200枚）。
Solo-owner bridge: if the owner has no formal agency protocol, still audit P1 to P9 honestly (marking unmet principles clearly), and in the plain-explanation block show a 2-line pre-test decision note they can write before spending so P1 and P2 are met without a research vendor.

## Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v1.2.1)
Normalized skill version to semver v1.2.1 in title and header, and added a 4-item Solo-Owner Minimum Intake plus a plain-language bridge showing solo owners how to write a 2-line advance decision rule (P1/P2) before spending small ad budgets without fabricating vendor protocols. All P1 to P9 audit rules and prior amendments are preserved untouched.
---

## Version note (2026-12-27)
- v1.2.2 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `pact-copy-testing` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** PACT (nine rules for ad tests) / PACT（広告テストの9原則）
- **Subject:** Measuring
- **Core question:** Can we trust this ad test to decide?
- **Template slide count:** 5
- **Visual layout and drawing structure:** nine checks in rows with a dot in one of three columns, so that the bad ones step out of line; then a short table of what to fix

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
