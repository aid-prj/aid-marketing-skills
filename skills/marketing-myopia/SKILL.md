---
name: marketing-myopia
version: "0.6.6"
description: "Redefine a business by the customer need it serves rather than the product it makes, after Theodore Levitt. Use when a business describes itself only by its product and may miss what will replace it."
---

# Marketing Myopia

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

Before producing any final recommendation, diagnosis, or commitment with **Marketing Myopia** (`marketing-myopia`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Redefine a business by the customer need it serves rather than the product it makes, after Theodore Levitt. Use when a business describes itself only by its product and may...):

1. **Named competitor set and current market-move records**: Dated review of direct and indirect rivals' public offers, pricing, distribution, financial/filing disclosures, and recent launches (dated within 90 days).
2. **Verified industry demand and structural trend data**: Primary trade statistics, government/association reports, or credible market-research series with source and publication date (dated within 12 months).
3. **Internal company capability and performance baseline**: Verified revenue mix, win-loss rates against named rivals, cost structure, and resource constraints (last 4 quarters).
4. **Channel, supplier, and regulatory context facts**: Documented distributor/platform terms, supplier dependencies, and active legal or regulatory changes affecting the category (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (dated competitor offer/pricing audit, primary industry-data verification, and internal win-loss/capability review). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## MANDATORY OUTPUT RULES, verbatim (F3)
*Copied word for word from marketing-myopia Marketing Myopia - Research Master v1.4, Part 2 "Finished output". Do not paraphrase, summarize, or reorder. The [Local] tags are part of the Master's text and are reproduced as written.*

2. Finished output
| Field | Type / allowed unknown | Dependencies | Downstream use |
| --- | --- | --- | --- |
| [Local] D0 Scope and fact ledger | Business/unit, date, customer/user/buyer, occasion, constraints; unknown explicit. | Supplied record; every fact has ID/source/date/population. | Prevents scope drift. |
| [Local] D1 Current definition | Exact supplied statement or labelled inference; unknown if unrecoverable. | D0 and traceable evidence. | Records the starting boundary and what it excludes. |
| [Local] D2 Orientation diagnosis | Product-led, need-led, mixed or unassessable, with reasons. | D1 plus evidence of framing and inquiry; no noun-only rule. | Names the diagnostic finding and uncertainty. |
| [Local] D3 Useful-width need definition | Customer + circumstance + outcome + material limits; provisional when needed. | D0–D2; preserve valid constraints. | Defines an inspectable search envelope. |
| [Local] D4 Substitutes, rivals and threats | Concrete option or mechanism; fit, choice evidence, consequence; hypothesis/unknown allowed. | D3 plus dated evidence. | Shows additions, existing representation, exclusion and watch items. |
| [Local] D5 Beliefs to reconsider | Stop/start assumption, evidence and falsifier; may say none supported. | D1–D4; distinguish attributed belief from analyst inference. | Avoids mind-reading and unsupported strategy changes. |
| [Local] D6 Strategy hand-off | Definition/disposition, alternatives, confidence, unresolved requirements, next question. | D0–D5; preserve evidence status. | Input to downstream strategy; not its decision. |
[Local] Blank template: D0 [scope/date/fact IDs]; D1 [definition + quoted-from-input or inferred status]; D2 [diagnosis + evidence]; D3 [need/circumstance/outcome/limits]; D4 [option / fit / use-consideration / consequence / status]; D5 [belief / stop-start / support / reversal]; D6 [handoff / unknowns / next observation].
[Local] Author’s filled example in this schema: author does not say; this seven-field output contract is the library’s. No source narrative is copied into it. Minimum valid output fills all D1–D6 or marks the affected conclusion provisional. A full valid output also gives scoped fact IDs, each alternative’s evidence status and dependencies. A polished invalid pattern supplies only an expansive business label, familiar rivals and a confident recommendation.
[Local] Decision trail: preserve a compact claim ledger beside the answer. Separate supplied observation, statement, analyst inference and unknown. The recipient need not receive internal exploratory notes, but every substantive claim must be traceable.

---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: Header Block (F1); Full-Sweep Log (v0.5.0 → v0.6.0); v0.6.1 Change Note (Quality cure rebuild, 2026-12-20); Reader Layers & Fixed Shape (F8); Exclusions, Named (F5); No Additions Rule (F6); Runtime; Mandatory Self-Check List, Complete (F4) & Internal Self-Check Gate (F9); Deviation-Classes Checklist (F7, D1–D21); Test Hooks (F10) & No Leakage (F11) & Custody (F12); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: Source Pin & Evidence Labels (F2).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Complete Preserved Reference & History Layer (v0.1.0 – v0.5.0); Version note (2026-12-27).
