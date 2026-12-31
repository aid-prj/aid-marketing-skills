---
name: strategy-as-a-story
version: "0.1.9"
description: "Check whether the parts of a strategy cause one another and lead to lasting profit, after Ken Kusunoki, including the critical core that rivals find foolish. Use when a plan is a list of separate good ideas."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Competitive Strategy as a Story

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

Before producing any final recommendation, diagnosis, or commitment with **Competitive Strategy as a Story** (`strategy-as-a-story`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check whether the parts of a strategy cause one another and lead to lasting profit, after Ken Kusunoki, including the critical core that rivals find foolish. Use when a plan is...):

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

1. 対象行：対象の事業の名前、場所、決める人の名前、適用を始める日。
2. 決めること：この事業の戦略ストーリーを一文で書く（誰に、何を売り、どの違いがどうつながって、長期の利益に至るか）。やらないことも同じ行に書く。
3. コンセプト：「本当のところ、誰に何を売っているのか」に一文で答える。実際に買う人と、届く価値の両方を書く。
4. 違いの棚卸し：競合との違いをすべて挙げ、それぞれを「やることの違い（SP）」「持っているものの違い（OC）」「程度の違い（他社も追えば消えるもの）」のどれかに分ける。根拠は材料にある事実だけを使い、根拠がない違いは「根拠なし」と書く。
5. 構成要素の一覧：戦略を形づくる打ち手と仕組みを、順番が分かる形で並べる。
6. つながりの表：構成要素どうしと、最後の長期利益とを、因果の矢印でつなぐ。矢印ごとに「なぜそうなるか」を一文で書く。順番を入れ替えると意味が変わる矢印には、その旨を書く。因果で説明できないつながりは「つながり未確認」と書く。
7. クリティカル・コア：ストーリーの中核にある構成要素を1つ挙げる。それだけを切り離すと非合理に見える理由と、ストーリーの中に入ると一貫性の基盤になる理由の両方を書く。見つからない場合は「未確定」と書き、見つけるために何を確かめるかを書く。無理に作らない。
8. 5Cの点検：競争優位、コンセプト、構成要素、クリティカル・コア、一貫性の5つについて、あるか、弱いか、ないかを1つずつ書き、根拠を添える。
9. やらないこと：このストーリーが選び取らなかったものを名前で挙げる（やることを決めることは、やらないことを決めることでもあるため）。
10. 確かめること：ストーリーが成り立っているかを後で確かめる観察項目（どのつながりが実際に起きているか）と、まだ決まっていない点（未確定のまま残すもの）を書く。
11. 出典行：最後に次の行をそのまま置く。
出典：楠木建『ストーリーとしての競争戦略：優れた戦略の条件』（東洋経済新報社、2010年）。戦略とは、違いをつくり、因果の論理でつなげ、長期利益へ至るストーリーとして描くことである。
END OUTPUT SPEC
The eleven items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
State the business and its buyer from the facts, then write the concept in one sentence: who is really being sold what. If the facts cannot support a concept, stop the story build and deliver the concept work (what to observe or ask, and who does it) as the output's core, with the inventory of what is known. Inventory the differences from the facts and classify each as SP (doing different things, protected by a refusal), OC (having different things, routines built over years), or a degree difference (better on an axis rivals can match), each with its evidence state; a bought tool, a new hire, or an intention is never OC. List the components in the order they act, each marked running or planned. Draw the connections: for each pair that must connect, and from the last components to long-term profit, write the arrow and its causal why; mark arrows whose order cannot be swapped without changing the meaning; mark an arrow with no why as つながり未確認. Hunt the critical core: the component that looks irrational alone and carries the story's consistency; argue both sides from the facts, or record 未確定 with the finding step (what to ask, observe, or check, and who does it); never manufacture a core. Run the 5C audit: competitive advantage, concept, components, critical core, consistency, each marked present, weak, or absent, with evidence. Name the refusals, including any current activity the story says to stop. Write the observations that would confirm or break each load-bearing arrow, and the open points. Branches: the decider's instructions conflict inside themselves, the output names the conflict as the decider's own decision to make and does not pick a side; the decider asks for the book's ten articles, the output states their text is not held and delivers the 5C audit instead, without presenting any substitute list as the author's; a rival's strength is asserted with no facts, it enters the inventory as 根拠なし and carries no durability claim.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).
