---
name: ipa-effectiveness-brief
description: "IPA Effectiveness Brief after Binet & Field. Use when balancing long-term brand building and short-term sales activation."
version: "0.1.9"
---

# IPA Effectiveness Brief (Binet & Field)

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

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **IPA Effectiveness Brief (Binet & Field)** (`ipa-effectiveness-brief`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build an IPA Effectiveness Brief grounded in Binet & Field's evidence on long-term brand building and short-term activation):

1. **Target-buyer media-presence and reach data**: Verified audience reach, platform usage, and category-buyer media habits from credible industry or platform sources (dated within 6 months).
2. **Historical channel efficiency and effectiveness baselines**: Actual CPM, reach/frequency, incremental lift, or conversion performance across active channels (last 2 to 4 quarters).
3. **Confirmed total media budget and flighting calendar**: Approved spend envelope, seasonality peaks, and buying-cycle timing constraints (current planning cycle).
4. **Creative and operational production capacity**: Verified ability to supply platform-native creative at the required cadence without quality collapse (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (target-buyer channel-presence audit, historical channel efficiency/effectiveness review, and budget/creative-capacity check). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

=== OUTPUT SPECIFICATION BEGINS ===

## Procedure (how the skill runs)

From the Master's order (Part A, Part 7 and Part 13), applied to the case facts:

1. Pin the scope: brand/category/task, geography, evaluation period, and the 2013 source status; separate current case facts from dated findings.
2. Define the commercial outcome and the balanced measurement first; do not let the most available metric (clicks, likes, this week's response) select the whole objective (edge E1).
3. Map prospects (existing, immediate, future) and set out the brand-building and activation hypotheses, with a coherent connecting idea where the facts support one (edges E2, E3).
4. Examine the emotion/fame/creative position: strategy claimed, buzz/sharing actually observed, awards as a separate proxy; no automatic creative coefficient (edge E4).
5. Define matched SOV/SOM on the same category scope and period; compute ESOV only as the percentage-point difference from valid inputs; assess whether any dated model or balance hypothesis applies at all (edges E5, E6, E7).
6. Surface the tensions (short vs long, promotion vs price sensitivity, freshness vs continuity; Part A, Part 6.2), then write the options, the scorecard, the conditional judgement or hold, and the fact sheet. No allocation is executed and no spend is committed.
Missing decisive evidence: ask, branch with explicit assumptions, or return 未評価 / hold. Stop when a supported bounded recommendation or a concrete hold is possible and all five F4 checks pass; a complete-looking document is not the stop rule.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; 出力仕様（ipa-effectiveness-brief IPAエフェクティブネス・ブリーフ）; F4 Mandatory self-check list (verbatim from the Master, section 13.1S; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master template section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (summary; the Master's Part A, Part 3 is the record); Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Intake for a company or in-house marketing lead (added v0.1.7, 2026-12-28); Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v0.1.4); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27); Version note (2026-12-28).
