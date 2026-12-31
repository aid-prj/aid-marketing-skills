---
name: decision-quality
version: "0.1.6"
description: "Build a good decision through the six links of decision quality: frame, options, information, values, reasoning and commitment. Use while making an important choice. To check a decision that is about to be signed, use strategic-decision-check."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Decision Quality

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

## F1. Header block

- Canonical slug: decision-quality
- Framework: Decision Quality, Carl Spetzler, Hannah Winter, and Jennifer Meyer, Decision Quality: Value Creation from Better Business Decisions (Wiley, 2016); developed in practice by Strategic Decisions Group.
- Skill version: v0.1.6 (2026-12-20)
- Master: decision-quality Master v1.0 (settled 2026-12-20); Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: Decision Quality (Wiley, 2016), verified through the publisher companion PDF pages listed in Master section Source gate record, plus the authors' ChangeThis summary (2016). Evidence labels: [A] the pinned book pages; [A2] the authors' summary; [C] an author's documented case; [I] interpretation; [P] named practitioner material; [Local] a local design choice.
- Locators: printed book pages from the companion PDF. Coverage HOLD for unretrieved passages: Master section 13.2.
- Absent evidence is written "not supplied" in working notes and 「未確認」 inside reader outputs, never filled in.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Decision Quality** (`decision-quality`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build a good decision through the six links of decision quality: frame, options, information, values, reasoning and commitment. Use while making an important choice. To check a...):

1. **Verified fact base on the problem or proposal**: Primary financial, operational, or customer data establishing the current baseline and why a decision is needed now (dated within 60 days).
2. **Named decision owners, stakeholders, and veto holders**: Confirmed list of who recommends, agrees, executes, and approves, plus their stated priorities and constraints (current cycle).
3. **Explicit alternatives and downside/risk evidence**: At least two concrete options with dated cost, timeline, and failure-mode evidence rather than a single pre-baked choice (current cycle).
4. **Pre-committed kill criteria and review milestones**: Measurable indicators and review dates that define success, course-correction, or stop conditions (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (primary fact-base verification, stakeholder/decision-rights mapping, and multi-option risk/kill-criteria review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 決めることと枠組み：決めることを一文で書く。目的、含める範囲と含めない範囲、決める人と期限も同じ項目に書く。最初に思いついた聞き方と違う言い方も1つ書き、どちらの枠組みで進めるかを書く。
2. 選び方（選択肢）の一覧：互いに大きく違う選び方を書く。今のまま続ける案も必ず入れる。案が似たものばかりの場合は、規模、時期、相手のどれかを変えた案を作り直す。決めることは、最もよい選び方よりよくはならないことを書く。
3. 分かっていることと分かっていないこと：選び方を選ぶのに効く材料だけを書く。材料ごとに、出どころと、確かか未確認かを書く。分からないことは「未確認」と書き、埋めない。各選び方で起きうる結果の幅がある場合は、その幅と根拠を書く。
4. 大切なことと譲ること：手に入れたいことを短い句で書き、順位の考え方を書く。選び方ごとに、何を得るために何を譲るかを一文で書く。譲ることを決めるのは決める人であり、点数の合計で決めない。
5. 考え方のつながり：2から4をどうつないで、どの選び方が大切なことに最も合うかを書く。不確かな材料が結論を左右する場合は、どの材料が左右するかを名前で書く。材料にない確率や計算を作らない。
6. 6つの輪の判定表：枠組み、選び方、材料、大切なことと譲ること、考え方、実行への約束の6つについて、1つずつ「足りている」か「足りていない」かを書き、その理由を case の事実で書く。足りているとは、これ以上直しても、かかる時間と費用に見合う得がもうない状態を指す。最も弱い輪を1つ名前で書く。
7. 決めたこと、または決めないこと：6で全部が足りている場合だけ、選んだ案を1つ書く。1つでも足りていない場合は「まだ決めない」と書き、最も弱い輪を直すための確認事項と、その確認が終わる期限を書く。選ばなかった案と理由も書く。
8. 実行への約束：決めた場合は、誰が、いつまでに、何をするか、最初にかける人とお金を書く。まだ決めない場合は、約束がまだないことを書き、決める人が約束する相手と場面を書く。
9. 出典行：最後に次の行をそのまま置く。
出典：Carl Spetzler、Hannah Winter、Jennifer Meyer『Decision Quality: Value Creation from Better Business Decisions』（Wiley、2016年）。Decision Qualityの6つの要件は、適切な枠組み、創造的な選択肢、関連性のある信頼できる情報、明確な価値観と譲ること、筋の通った考え方、実行への約束である。
END OUTPUT SPEC

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order 1: the 3-line box, 2: the framework output, 3: the plain-explanation block exactly as specified above. The plain layers are a chartered explanatory layer of the Minna no Marketer template, not the Master's framework content, and they claim no more than the framework output. Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in layers 1 and 3; the plain block's next steps are only observations, counts, and checks the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 10 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- PrOACT (decision-quality): not imported; no consequences table, no even swaps as output items.
- Value-Focused Thinking (decision-quality): not imported; values are one link of six, never the driver structure of the whole output.
- Weighted scoring, averaged percentages, and ranking formulas: never used to pass a decision.
- Decision trees and expected value as required techniques: never required, and no probability is invented to feed one.
- Outcome-based judging: a later result never changes a link rating.
- Bias and megabias catalogues: warning material, never output items.
- Strategy selection, negotiation, and implementation planning methods: outside this output.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Declare the decision. Write the frame (purpose, scope in and out, perspective, decider, deadline) and consider one reframe.
2. Generate genuinely different, doable alternatives, including the status quo. Vary scale, timing, or partner when the set is variants of one plan.
3. List material information with source and uncertainty. Mark unknowns unconfirmed and name how a load-bearing unknown could be obtained.
4. State values and the tradeoffs the decider accepts, in the decider's terms. Never substitute a score.
5. Reason from alternatives, information, and values. Name any unconfirmed item the conclusion depends on.
6. Judge all six links, name the weakest, and apply the readiness rule: all sufficient means choose; any not sufficient means hold and improve the weakest link first.
7. Record commitment with actor, timing, and first resources, or record its absence and whose acceptance is missing. Build layers 1 and 3 from layer 2 only, under the limits in F3. Run the F4 self-check and the shape check S1 to S5, and record both with the build.

## Elements (working summary; the Master governs)

Frame: purpose, scope, and perspective, agreed where others are involved; givens, current, and later decisions separated. Alternatives: genuinely different and doable, status quo included; a decision is only as good as its best alternative. Information: relevant to the choice and reliable in source, with uncertainty stated; unknowns unconfirmed. Values and tradeoffs: what the decider wants and what exchange they accept, in their terms. Reasoning: a followable path combining the other links, with load-bearing unknowns named. Commitment: acceptance and resources to act, judged last; premature commitment is a defect. Chain rule: the weakest link caps the decision; 100 percent on a link means more work on it would cost more than it adds.

## Conflicts register

- C-1: coverage HOLD for book passages outside the retrieved companion pages; the Master uses only retrieved pages plus the authors' summary, with secondaries marked and never quoted as the authors.
- C-2: word ratings (sufficient, not sufficient) instead of percentages are [Local], recorded in Master section 8.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `decision-quality` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Decision Quality (six links) / 意思決定の質（6つの輪）
- **Subject:** Deciding
- **Core question:** Are we ready to decide? Which link is the weakest?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a chain of six links, the weakest one broken, enough or not enough under each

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
