---
name: value-focused-thinking
version: "0.1.6"
description: "Start a decision from what really matters: separate basic aims from means and create new options from them, with value-focused thinking. Use when the choices on the table all feel wrong."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Value-Focused Thinking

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

- Canonical slug: value-focused-thinking
- Framework: Value-Focused Thinking, Ralph L. Keeney, Value-Focused Thinking: A Path to Creative Decisionmaking (Harvard University Press, 1992).
- Skill version: v0.1.6 (2026-12-20)
- Master: value-focused-thinking Master v1.0 (settled 2026-12-20); Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: the 1992 book as pinned through Keeney's own overview papers, "Creativity in Decision Making with Value-Focused Thinking" (Sloan Management Review, 1994) and "Value-focused thinking: Identifying decision opportunities and creating alternatives" (European Journal of Operational Research 92, 1996, pp. 537 to 549), both read first-hand. Evidence labels: [A] the pinned papers; [C] an author's documented case in them; [I] interpretation; [P] named practitioner material; [Local] a local design choice of this skill line.
- Locators: article section headings for 1994; journal pages for 1996. Book page numbers are not held and are never claimed.
- Absent evidence is written "not supplied" in working notes and 「未確認」 inside reader outputs, never filled in.
- Hold: the book's quantification material (attributes and value models) is not held first-hand and is excluded (Master sections 13.2 and 13.3).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Value-Focused Thinking** (`value-focused-thinking`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Start a decision from what really matters: separate basic aims from means and create new options from them, with value-focused thinking. Use when the choices on the table all...):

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

1. 決める場面の行：何の場面か（決める文脈）、決める人の名前、きっかけになった出来事。最初から机の上にあった選択肢は、評価せずにそのまま名前で挙げる。
2. 決めること：この出力で決めることを一文で書く（本当に大事なことの確定と、そこから作った新しい選択肢）。最終的にどの選択肢を選ぶかはここでは決めない、と明記する。
3. 本当に大事なこと（根本目的）の一覧：それぞれに、場面、対象、どちらの向きを好むか（減らす、増やす等）を書く。各項目に、具体化（その大事なことは具体的に何を含むか）と、「なぜ大事か」と聞いた結果（それ自体が理由だから根本、と分かる根拠）を添える。あいまいな一文だけで置かない。
4. 手段のこと（手段目的）の一覧：それぞれが、どの本当に大事なことにどう効くかを矢印の形で書く（手段 → 根本）。根本に結びつかない手段は、結びつかないと明記する。
5. 一番大きな大事なこと（戦略目的）がある場合だけ：組織全体の場面では、一番大きな大事なことを別行に書き、それが下の根本目的の土台であることを示す。個人や一つの場面の決め事では、この行は「なし」と書く。
6. 抜けの確認：大事なことを洗い出すときに使った聞き方（願いの一覧、困りごと、結果、別の立場、など）を名前で挙げ、それで見つかった隠れていた大事なことを書く。見つからなかった場合は「この聞き方では見つからなかった」と書く。完全だとは書かない。
7. 新しく作った選択肢：本当に大事なことを一つずつ取り上げ、その一つだけなら一番よい選択肢を作る。次に二つ以上を組み合わせた選択肢を作る。手段のことから作った選択肢も置く。各選択肢に、どの大事なことから作ったかを添える。最初からあった選択肢も、消さずにこの一覧の末尾に置く。
8. 決める機会：場面そのものを広げて考え直した機会があれば、その機会と、元の問題文との違いを書く。なければ「なし」と書く。機会は、元の問題を言い換えただけのものにしない。
9. やらないこと：この出力でしないことを名前で挙げる。重み付けや点数付けをしないこと、最終の選択をしないこと、最初からあった選択肢だけを比べて順位を付けないこと、を必ず含める。
10. 次の確認：選ぶ段階に進む前に確かめることを書く（大事なことの測り方を決める作業は次の段階であり、この出力ではしない、と明記する）。材料にない事実は「未確認」と書く。
11. 出典行：最後に次の行をそのまま置く。
出典：Ralph L. Keeney『Value-Focused Thinking: A Path to Creative Decisionmaking』（Harvard University Press、1992年）。
END OUTPUT SPEC

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order ① まず3行 box, ② the framework output exactly as specified above, ③ plain-explanation block. The plain layers are a chartered explanatory layer of the slide template, not the Master's framework content, and they claim no more than ②. Limits: at most 2 numbers in ①, at most 3 in ③; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in ① and ③; the plain block's next steps are only observations, counts, and checks the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 9 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- Quantification of objectives: attributes, constructed attributes, proxy attributes, value models, weights, and utility functions. Excluded as HOLD; never improvised.
- Alternative-focused thinking: the refused default; never used as the method.
- Evaluation and choice of alternatives: a later stage, never done in an output.
- PrOACT, Decision Quality, Kepner-Tregoe, SWOT, and any other decision or strategy framework: never imported or named as method.
- OKRs and goal-setting protocols: never mixed in.
- Brainstorming as a free-standing technique: alternatives are created from objectives by the stated procedure only.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Read the case facts. Write the context line and list the given alternatives without evaluating any of them.
2. Identify objectives from the decision maker's own statements in the facts, using the identification techniques that fit (wish list, problems and shortcomings, consequences, different perspectives). Convert items that are alternatives, constraints, or targets into objectives or move them out. Mark any objective the facts do not ground as a candidate to confirm.
3. Run the Why Is That Important test on every objective. Sort fundamental from means. Repeat up the chain until an end is reached.
4. Specify each fundamental objective at least once. Build the hierarchy. Link every means objective by arrow to the objective it serves, or mark it unlinked.
5. Create alternatives: one objective at a time, then combinations of two or more, then from the means objectives. Tag each with its source objective. Keep the given alternatives at the end of the list.
6. Examine the objectives for a decision opportunity: a conversion with a broadened context, or one created from scratch. Otherwise write none. Never relabel the original problem.
7. Write exclusions, the next check, and the credit line exactly as F3 prescribes. Build ① and ③ from ② only, under the limits in F3. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Value: what the decision maker cares about in this situation. Objective: a statement of something to strive toward, with a decision context, an object, and a direction of preference. Fundamental objective: an end, valued for itself in this context, found when the Why Is That Important answer is that it is simply important. Means objective: important only because it serves another objective, linked by arrow in a means-ends network. Strategic objective: a fundamental objective at the broadest, organisation wide context. Specification: breaking a fundamental objective into what it actually includes. Created alternative: made from one objective alone, then from combinations, then from means objectives. Decision opportunity: a decision situation created by the decision maker, by conversion or from scratch.

## Conflicts register

- C-1: book quantification chapters HOLD; the skill is qualitative only and says so in every output's exclusions and next check.
- C-2: book page numbers HOLD; locators are the 1994 article's sections and the 1996 paper's journal pages.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.
- C-4: the small business working note on list length in Master section 8 is [Local], a local application note; the papers give no cap and none is imposed as the author's rule.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `value-focused-thinking` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Value-Focused Thinking / バリュー・フォーカスト・シンキング
- **Subject:** Deciding
- **Core question:** Before you choose: what really matters here?
- **Template slide count:** 5
- **Visual layout and drawing structure:** ideas on the table, the question why, means, then what really matters; then lines from what matters to the new ideas built from it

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
