---
name: account-planning
legacy_id: account-planning
version: "0.1.7"
description: "Turn customer understanding into a one-page communication brief with account planning, after Stephen King and Stanley Pollitt: task, insight, current and desired response, brief core. Use when an ad needs a real insight before creative work."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Account Planning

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

Before producing any final recommendation, diagnosis, or commitment with **Account Planning** (`account-planning`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Turn customer understanding into a one-page communication brief with account planning, after Stephen King and Stanley Pollitt: task, insight, current and desired response,...):

1. **Verified ideal-customer fit and disqualification criteria**: Historical CRM win-loss and delivery-margin records showing which account profiles succeed versus churn or overrun scope (last 4 quarters).
2. **Actual buyer inquiry, RFP, or negotiation facts**: Documented buyer requirements, stated budget/timeline, decision-maker roles, and written objections from the active deal or recent deals (current deal / last 90 days).
3. **Confirmed delivery capacity, scope boundaries, and floor terms**: Verified team bandwidth, minimum acceptable price/margin, and non-negotiable legal or SLA terms (dated within 60 days).
4. **Sales-to-marketing handoff and SLA baseline**: Measured lead response time, qualification conversion rate, and pipeline-stage definitions across teams (last 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM win-loss fit review, deal/objection fact-base check, and internal capacity/floor-terms confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

BEGIN OUTPUT SPEC
1. Task statement: the real business problem behind the request, in one sentence, stated separately from the request as received, which is also recorded in one line. Plus the evidence state of the task statement: case fact, provisional reading, or not supplied.
2. Planning cycle answers, all five, in this order, each with its evidence state (case fact, provisional reading, or not supplied): Q1 Where are we? The current position: what the named audience thinks, feels and does now in relation to the business or category, and the business's current situation where the case supplies it. Q2 Why are we there? The causes behind Q1, separated into causes the case facts support and causes that are only a reading. Q3 Where could we be? The one desired position: the single change in the audience this task exists to produce, stated as an observable response where it is a behaviour. Q4 How could we get there? The route in planning terms only: the audience focus, the insight it rests on, and the single proposition the work must land. No channel plan, no media choice, no finished wording. Q5 Are we getting there? The measure or observation, named from the case or marked not supplied, that will show movement from Q1 toward Q3, and when it will be looked at. The answer states that its result becomes the next round's Q1.
3. Insight statement: one insight only, stated as a human truth about the named audience that explains the behaviour in Q1 and opens the route in Q4. It is not a fact restated and not a demographic label. Plus its evidence basis: which case facts support it, and its state, settled or provisional.
4. Audience and current response: who the work is for, in one group only, and what they think, feel and do now, carried from Q1 without widening it.
5. Desired response: the one shift, carried from Q3 without adding a second wish.
6. Brief core, one page in substance: (a) the single-minded proposition, one only, the one thing the audience is to take away; a proposition joined by an "and" to a second takeaway is two briefs and fails; (b) reasons to believe, only product or offer facts the case supplies, each marked case fact or not supplied; (c) tone and mandatories, only where the case supplies them, otherwise not supplied.
7. Creative guidance and evaluation note: how the finished work will be judged against the insight and the proposition (does it land the one proposition, for this audience, in a way that fits the insight), and the Q5 measure repeated as the evaluation commitment, with its timing. No finished creative wording is produced.
8. Hold and unresolved line: every item whose evidence is not supplied or only provisional is named here, and the whole output is marked settled or provisional accordingly. An output whose Q1 or insight rests on no case fact is a hold, not a brief.
出典行：最後に次の1行をそのまま書く。
出典：アカウント・プランニング（Stephen King、JWT／Stanley Pollitt、BMP、1968年、ロンドン発祥の広告プランニングの専門分野）とそのプランニング・サイクル。原典は未所持で、本スキルは二次資料に基づく。
END OUTPUT SPEC

The items are produced in the block's order: the task statement; the five planning cycle answers Q1 to Q5; the insight statement; the audience and current response; the desired response; the brief core; the creative guidance and evaluation note; the hold and unresolved line; and the credit line as the output's last element, character exact.

## Procedure (how the skill runs; Master section 7 order, with the section 11 contract)

1. Record the request as received. Find the task behind it from the case facts; if the facts do not show it, mark the task provisional and name the confirming check.
2. Answer Q1 from evidence about the audience's current behaviour and the business's current situation. If there is no evidence, stop and write the hold.
3. Answer Q2, separating supported causes from readings, and considering at least one rival cause.
4. Distil the insight from Q1 and Q2. Test it: it must explain the behaviour and not merely restate a fact.
5. Answer Q3 as one desired change, checked against Q2's causes for reachability.
6. Answer Q4: audience focus, the insight, and the single proposition, with the reasons to believe the case supplies.
7. Write the brief core and the guidance note.
8. Answer Q5: name the measure and its timing, and state that its result becomes the next Q1.
9. Mark the output settled or provisional, with the hold line naming every gap.

Working rules that bind every run:
- One task, one audience, one insight, one proposition. A second proposition splits the brief and fails the run.
- Q1 is written before Q2, the insight, Q3 and Q4, and all of them are rederived whenever Q1 changes.
- An unevidenced Q1 or insight holds the output. A polished brief over a guessed insight is the framework's named failure, not a pass.
- The planner's seat stays separate: the run speaks for the customer, it does not run the client relationship and it does not make the work.
- Unknowns stay marked. Fabricated completeness is prohibited.
- No finished wording, channel plan, positioning, pricing or product conclusion is drawn, in any layer.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never reproduced in any output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master sections 15 and 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (labels and definitions carried from the Master, section 3); Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
