---
name: north-star-metric
version: "0.1.10"
description: "Choose one measure that shows the value customers get and the inputs that move it, after Amplitude's North Star Playbook. Use when a team follows many numbers and none of them guides daily work."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# North Star Metric （ノーススター指標)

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

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **North Star Metric （ノーススター指標)** (`north-star-metric`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Choose one measure that shows the value customers get and the inputs that move it, after Amplitude's North Star Playbook. Use when a team follows many numbers and none of them...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

| Field | Type | Allowed unknowns | Dependencies | Next decision |
| --- | --- | --- | --- | --- |
| [Local] Scope/value record | product/customer boundary,strategy,game hypothesis and actual value exchange | unsupported value=>candidate/hold | EL1 | route |
| [Local] Metric/input specification | EL2name/formula/unit/window/eligibility;EL3input definitions and relation assumptions | unknown schema/overlap=>holdcalculation | EL1/EL6 | calculation audit |
| [Local] Work/leading hypothesis | EL4work→inputmechanism;EL5input/metric→lateroutcomewithlag,rival,falsifier | unvalidated relation stays hypothesis | scope and definitions | reviewevidenceneed |
| [Local] Evidence/gate record | EL6measurement integrity;EL7definitionpass/linkhold/effecthold and reversal | unassessed unscored | all dependencies | conditionalhandoff |
| [Local] Routing line | Required line inside the framework output only, after the Evidence/gate record and immediately before the credit line, in the exact form prescribed below; never omitted, never placed in the box or the plain block | (routing is part of this output) | all dependencies | routing; which sibling skill applies and when |


| Example | Scope/value record | Metric/input specification | Work/leading hypothesis | Evidence/gate record |
| --- | --- | --- | --- | --- |
| [Local] Blank template | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold; Routing line=carried as prescribed below, never omitted |


| Example | Value |
| --- | --- |
| [Local] Author worked output | Where actually present,Part5maps source cases in full element grid with explicit absent cells. A standardized the library output is not claimed as an author's original form. Missing full examples/cases remain logged. |
| [Local] Constructed minimal valid | Constructed teaching:a weekly count has a clear formula but no specified downstream outcome orlag.It can pass a definition check and still fail the leading-role gate. |
| [Local] Constructed full valid | Constructed teaching:a closed hypothetical specification defines customer-value events,eligible units,inputs and their units;states a same-scope later-outcome hypothesis withlag,falsifier,rivals and owner;andreturns candidate status until valid evidence supports the link. |
| [Local] Constructed polished-invalid | Constructed teaching:a polished dashboard labels total opens as customer value,lists four numeric inputs,anddeclares retained revenue willrisebecauseallfieldsarefilled.;failure:Calculability and labels do not establish value,compatibleaggregation,influence or a leading relationship. |


| Item | Value |
| --- | --- |
| [Local] Decision trail | Keep compact recommendation separate from evidence notes. Every factual field traces claim/source/locator/date/unit/scope/uncertainty;preserve alternatives and reversing observation. Strong unsupported ideas belong under What would have to be true;Not assessed is unscored. |
案内行（Master v1.2 amendment, 2026-12-21。枠組みの出力（②）の中にだけ、出典行の直前に、次の1行をそのまま書く。まず3行（①）と平易な説明ブロック（③）には書かない）：
案内：数える数字がすでに決まっていて、それを動かす小さな数字への分解が仕事の場合は、north-star-metric（KPI Tree）を使う。このスキル（north-star-metric North Star Metric）は、どの数字を一番大事な数字にするかがまだ決まっていないときに使う。
上の案内行を出力に書くときは、KPI Tree のスキル名を `kpi-tree` として書く。`north-star-metric` は、このスキル自身の名前としてだけ使う。
出典行（決済時に規定。最後に次の1行をそのまま書く）：
出典：Amplitude『The North Star Playbook』2024年改訂版（63ページ）、John Cutler ほか共著。

## Procedure (how the skill runs; Master Parts 7 and 13, and the Annex S gate)

1. Pin the 2024 source, the product/customer boundary, the strategy and the actual value exchange (Master EL1). The attention, transaction and productivity games are source heuristics; more time can also mean friction, so the fit is conditional and must be supported, never assumed.
2. Define the candidate metric and each input with name, formula, unit, window, eligibility, exclusions, owner and version (EL2, EL3). A tracking field can be calculable without representing customer value or leading anything; keep those claims separate from the start.
3. Study the mechanism and the source-example evidence limits (Master Parts 4 and 5) before using the edge map; source company accounts and worked examples are historical or illustrative, not independent causal validation.
4. For each work-to-input and input-to-metric relation, write the proposed mechanism, conditions, lag, plausible rival and a non-firing case (EL4, edges E2/E3). The breadth/depth/frequency/efficiency pattern is adaptable; do not force every business into four boxes or multiply rates with incompatible denominators. Check deduplication, denominator, weighting, missingness, cohort mix, measurement delays, seasonality and schema versions (EL6, edge E6). Neutral arithmetic verifies definitions and units only; it is no behavioral evidence.
5. For a proposed leading role, name the later outcome, the same relevant population, the temporal lag, the expected direction, the evidence need and an observable falsifier (EL5, edges E4/E5). Set separate states (EL7): definition/calculation pass or hold; leading-link validity pass or hold; causal-effect claim supported or Not assessed. Include health and quality limits so a rising metric cannot hide deteriorating value.
6. Value-received gate (Annex S, carried in full below): whenever an observed rise, or a decision to continue the associated optimization, is assessed, run the supplement's six gates (value receipt; definition integrity; value versus volume; counter-metric; timing and later link; decision) and return the evidence state in the supplement's own terms, with its discrepancy record. A rising metric is never declared value received without this gate.
7. Return the four F3 records: scope/value record, metric/input specification, work/leading hypothesis, evidence/gate record, with source locator, dates, units, rivals, unknowns, owner, review trigger and unapproved authority. Carry the F3 routing line inside the framework output, after the evidence/gate record and immediately before the credit line; never place it in the box or the plain block. Unsupported ideas belong under What would have to be true. Not assessed remains unscored. Reopen affected definitions, relations and gates when strategy, product boundary, schema, cohort, window or input changes (edge E7); preserve unaffected source facts and prior version history. Then assemble the reader layers of F8, run the F4 self-check in full and the F9 gate, and record the gate result with the build.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master template section 16, Master section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (summary; the Master's section 3 is the record); Source facts (Master Part 8 and Part 11 claim record, summary); Annex: base supplement, carried in full (custody; north-star-metric value-received gate for a rising metric, v0.1); Canonical Living-Doc Exit Save and Delta-Update Contract; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
