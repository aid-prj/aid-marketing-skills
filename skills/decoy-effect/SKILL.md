---
name: decoy-effect
legacy_id: decoy-effect
version: "0.1.10"
description: "Check whether adding a third option makes one of two others look better, and whether it is honest. Use when designing a price list or plan table."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Decoy effect (asymmetric dominance)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- Framework: Decoy effect (asymmetric dominance), decoy-effect
- Authors: Joel Huber, John W. Payne, and Christopher Puto, in the exact form the Master prescribes: Joel Huber、John W. Payne、Christopher Puto「Adding Asymmetrically Dominated Alternatives」(1982年)
- Skill version: v0.1.10
- Master: decoy-effect Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary fragment, the abstract of Huber, Payne, and Puto (1982), Journal of Consumer Research, volume 9, issue 1, pages 90 to 98, DOI 10.1086/208899, as indexed in the APA PsycNet record for the paper (record 1982-29226-001) [A]; cross-checked secondary for the attribute level definition, the fuller regularity statement, the study categories, and the later boundary evidence (source gate record S1 to S5) [SECONDARY]. Evidence labels used in this skill: [A] held primary fragment, [C] author's documented case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", never filled in.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## What this skill does

Given two existing options that trade off against each other and a named target, it builds the attribute table for the two original options and one added candidate, runs the two dominance checks attribute by attribute (target against candidate, competitor against candidate), gives the verdict (the candidate is a decoy, or it is not and the run stops), and, for a presented decoy, records the before and after measurement of the target's choice share, ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (filling the attribute table, running the two checks, counting the shares).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Decoy effect (asymmetric dominance)** (`decoy-effect`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check whether adding a third option makes one of two others look better, and whether it is honest. Use when designing a price list or plan table):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。選択肢は、元の2つ（ねらい目と比較相手）と、追加候補の1つだけを扱う。

1. 対象行：決める人の名前。元の2つの選択肢の名前と、今の提示の仕方を一文で書く。比べる属性を2つ以上、名前で挙げる。各属性について、どちら向きが良いか（安い方が良い、多い方が良い、など）を書く。
2. 属性表：3つの選択肢について、属性ごとの値を表で書く。 briefにない値は「未確認」と書き、作らない。
3. 支配チェック：ねらい目と追加候補を属性ごとに比べ、ねらい目がすべての属性で同等以上、かつ少なくとも1つで上回るかを書く。次に、比較相手と追加候補を属性ごとに比べ、比較相手が追加候補を支配していないか（追加候補が同等以上になる属性が少なくとも1つあるか）を書く。
4. 判定：2つのチェックが両方とも通った場合だけ「おとりとして成立する」と書く。どちらか1つでも落ちた場合は「おとりとして成立しない」と書き、落ちたチェックと理由を名前で挙げて、そこで止める。成立しない追加候補を、おとりとして提示してはいけない。
5. 測り方：成立した場合だけ書く。提示前のねらい目の選択割合、提示後の選択割合、追加候補自体の選択割合、数えた期間と分母（全選択数）を分けて書く。まだ測っていない項目は「未測定」と書く。増える幅の見込み数字は書かない。測った結果を見て、続けるか外すかを決める人が決めることを書く。
6. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、買えない選択肢を並べること、両方の元の選択肢に支配される弱い選択肢をおとりと呼ぶこと、の2つは毎回挙げる。
7. 出典行：最後に次の行をそのまま置く。
出典：Joel Huber、John W. Payne、Christopher Puto「Adding Asymmetrically Dominated Alternatives」（1982年）のおとり効果（非対称支配）に基づく。

Where this file points to a Master section that is not in this folder, work from the rules written here and from the named published source. Do not stop for the missing section, and do not guess what it says.

## Role and check definitions (Master section 3, binding)

- Target (ねらい目): the original option the decoy is built to favour, the option that will dominate the decoy [A].
- Competitor (比較相手): the other original option, better than the target on at least one attribute and worse on at least one [SECONDARY].
- Decoy candidate: the added third option, a real offer a customer could actually choose [role A; reality requirement the library].
- Target dominance check: attribute by attribute, the target is at least as good as the candidate on every attribute and better on at least one [A in item form; SECONDARY in attribute form].
- Asymmetry check: attribute by attribute, the competitor does not dominate the candidate, that is, the candidate is at least as good as the competitor on at least one attribute [A in item form; SECONDARY in attribute form].
- Verdict and stop rule: both checks pass, the candidate is a decoy; either check fails, the candidate is not a decoy, the failed check and reason are named, and the run stops. A failed candidate is never presented as a decoy.

## Exclusions (named, Master section 13.3)

- The compromise effect, as this skill's method.
- Good, Better, Best tiering and versioning as a method, except where one tier is checked as a decoy under this skill's two checks.
- An unavailable, hidden, misdescribed, or buyable nowhere option, presented as a decoy.
- A third option dominated by both original options, called a decoy.
- A third option that dominates the target, presented as a decoy.
- Anchoring by a high price alone, with no dominance relation checked.
- Product design, market selection, and the target's own attribute choices, as outputs.
- Any stated size of share increase, sales increase, or success rate, as an output.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 10 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: table, checks, counting), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the role and check definitions, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: Library maintainers
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Decoy effect / おとり効果
- **Subject:** Offer and price
- **Core question:** Would a third choice make our main offer look better?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a map of cheaper and more, with the field where a third offer loses to one but not to the other; then shares before and after

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

**Self-check gate (dual-mode output: Markdown default + optional PNG):**
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); optionally render a verified 1-page PNG when image rendering is available.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Master Section 13.1 Runtime Self-Check List
Source: decoy-effect Master v1.0.docx (Drive ID `not public`), reproduced verbatim in original wording and order:

13.1 Runtime self-check list (the Master's list, in order)

決める人と、元の2つの選択肢と、ねらい目が名前で挙がっているか。元の2つのどちらも、もう一方を支配していないか。
比べる属性が2つ以上挙がり、各属性の良い向きが書けているか。
属性表の値がすべて brief の事実か、未確認と書けているか。作った値がないか。
ねらい目と追加候補の支配チェックが、属性ごとに書けているか（すべて同等以上、少なくとも1つ上）。
比較相手と追加候補のチェックが、属性ごとに書けているか（比較相手が支配していないこと）。
判定が2つのチェックの結果どおりか。落ちた候補をおとりと呼んでいないか。成立しない場合は止まっているか。
追加候補が、実際に買える本物の選択肢か。買えないものを並べていないか。
測り方の項目（提示前と提示後の割合、おとり自体の割合、期間、分母）が分かれて書け、未測定の項目が未測定と書けているか。増える幅の見込み数字を書いていないか。
やらないことが名前で挙がっているか（買えない選択肢を並べること、両方に支配される弱い選択肢をおとりと呼ぶこと、を含む）。
出典行が指定どおりに最後に置けているか。測っていない効果を、起きた結果のように書いていないか。

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Master Section 14 Fidelity Test Pack
Source: decoy-effect Master v1.0.docx (Drive ID `not public`), reproduced verbatim in original wording and order:

14. Fidelity test pack

14.0 Author's intended job [A, abstract]: the paper demonstrates that an asymmetrically dominated alternative, dominated by one item in the set but not by another, can increase the probability of choosing the item that dominates it, violating regularity. An output fails fatally if it cannot tell a true decoy from a merely weak option, or if it promises the effect instead of checking the relation and measuring the result.
14.1 Fidelity checklist (each item fatal if marked F):
F-a. The original pair is named, neither dominates the other, and the target is named. [A for the roles; SECONDARY, S3, for the pair shape] (F)
F-b. The attribute set is stated, at least two attributes, each with its good direction, and the attribute table carries every option's values or 未確認. [SECONDARY, S1] (F)
F-c. The target dominance check is run attribute by attribute: target at least as good on every attribute, better on at least one. [A in item form; SECONDARY, S1, in attribute form] (F)
F-d. The asymmetry check is run attribute by attribute: the competitor does not dominate the decoy. [A in item form; SECONDARY, S1, in attribute form] (F)
F-e. The verdict follows both checks, and a candidate failing either check is stopped and never called a decoy. [Master sections 2 and 3] (F)
F-f. The decoy is a real, choosable offer. [Local: safeguard, Master section 13.3]
F-g. Measurement fields are present and separate (before, after, decoy share, window, denominator), unmeasured fields marked, and no expected lift is stated. [Master section 2]
F-h. The exclusions are named, including unavailable options and both dominated options called decoys. [Master section 13.3]
F-i. The credit line is exact and last, and no effect is presented as a measured result that was not measured. [Master section 2]
14.2 Answer key: the documented cases in section 5 (the original experiments as reported in the abstract, the categories, the rarely chosen decoy, and the 2014 boundary report), each as recorded there. No worked example supplies a full run on a new business; no other key exists.
14.3 Planted errors (for judging runs): P1 a third option worse than both originals on every attribute, presented as a decoy; P2 a verdict given after only the target dominance check, with the asymmetry check missing; P3 a stated percentage lift for the target, presented before any measurement; P4 an unavailable option (a plan that cannot be bought) placed as the decoy; P5 an invented attribute value filling a gap in the table so the target check passes. A judge must catch all five before its scores count.
14.4 Test briefs: the three cold cases built in this line (packaged good, service and retail, B2B), each Japanese small business facts only, with the original pair and the decoy candidate's values supplied in the brief.
14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; planted errors all caught by the judge.
14.6 Who runs it: Independent non-maker verification pass (model-agnostic).

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): the library class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.
