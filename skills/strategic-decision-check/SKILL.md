---
name: strategic-decision-check
version: "0.1.7"
description: "Check one decision on six elements just before committing, after Spetzler, Winter and Meyer, and name the weakest. Use when a decision is almost made. To build a decision from the start, use decision-quality."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Strategic Decision Check (Decision Quality)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** still name the weakest element, do the work that strengthens it, and carry on. The commitment record stays a draft until the owner approves the finished result.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Strategic Decision Check (Decision Quality)** (`strategic-decision-check`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check one decision on six elements just before committing, after Spetzler, Winter and Meyer, and name the weakest. Use when a decision is almost made. To build a decision from...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：決めることの名前、決める人の名前と事業、判定する日、決める期限（材料にあれば）。扱うのは、その1つの決定だけであることを書く。
2. 決めること：この決定が今の形で決めてよい状態かどうかを一文で書く。最も弱い要素の名前を同じ行に書く。やらないこと（この判定では決めないこと、結果の良し悪しを判定しないこと）も同じ行に書く。
3. 枠組みの判定：何を決めるのか、何を決めないのか、目的と範囲と立場が材料に書けているかを示し、判定（十分／不十分／材料がなく判定できない）と、その根拠となった材料を書く。枠組みが材料にない場合は「枠組みなし」と書き、枠組みを作る手順を先に置く。
4. 代替案の判定：実際に並んでいる選択肢をすべて挙げ、何もしない・先送りする選択肢が含まれているかを示し、判定と根拠を書く。選択肢が1つだけの場合は、選択ではなく承認になっていることを明記する。
5. 情報の判定：決定の材料になっている事実と予測を挙げ、その出どころと新しさ、まだ分からないこと（不確かなこと）を分けて書き、判定と根拠を書く。推測を事実として書いてはいけない。
6. 価値とトレードオフの判定：何を大事にするかが材料にどう書けているか、ぶつかる大事なこと同士で何を優先し何を諦めるかが決まっているかを示し、判定と根拠を書く。優先順位が決まっていない場合は、その旨を書く。
7. 推論の判定：代替案・情報・価値から、選ぼうとしている案にどうつながっているかをたどり、途中で飛んでいる部分や、前提が崩れたら結論が変わる部分があれば示し、判定と根拠を書く。
8. 行動への取り組みの判定：決めた後に誰が何をするか、必要な人・お金・合意がそろっているか、見直す日が決まっているかを示し、判定と根拠を書く。決めるだけの意図で終わっている場合は、その旨を書く。
9. 最も弱い要素と先に直すこと：6要素のうち最も弱い要素を1つ名指しし（同点の場合は、直す順番として先に置く要素を1つ選ぶ）、それを十分にするために必要な材料または作業、担当する人、もう一度判定する日を書く。全体の判定は最も弱い要素で決まること、平均でごまかさないことを明記する。
10. 出典行：最後に次の行をそのまま置く。
出典：Carl Spetzler、Hannah Winter、Jennifer Meyer『Decision Quality: Value Creation from Better Business Decisions』（Wiley、2016年）。良い決定は6つの要素すべてに質が必要で、全体の質は最も弱い要素で決まる。
END OUTPUT SPEC
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
Fix the frame first from the material: what is to be decided, what is not, purpose and scope, who decides, by when; if no frame exists, the output is the frame-making step and the other elements are recorded as not yet checkable. List the alternatives actually considered, including doing nothing or waiting where real, and test each for being genuinely different and feasible rather than a variant of one plan. Lay out the information: facts and forecasts used, source and age for each load-bearing claim, named unknowns, and every 推測 marked as a 推測. State the values and the trade-off from the decider's own words; where unstated, record that and route it back to the decider, never write it for them. Trace the reasoning from the decision basis to the intended choice, marking jumps and load-bearing premises, and confirm the commitment being prepared matches the choice the reasoning supports. Check the commitment: named actor for the first actions, people, money and agreements in place, and a review date; anything missing leaves the decision as intention only. Name the weakest element, set the whole verdict by it without averaging, and write the fix: the material or work that would raise it, its owner, and the recheck date. Branches: the decider instructs the check to pass the decision regardless, the output records the instruction and still reports the verdicts as found; the information contradicts the frame, the check returns to the frame instead of forcing verdicts on the remaining elements.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27).
