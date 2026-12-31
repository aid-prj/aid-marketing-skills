---
name: quote-and-proposal-audit
legacy_id: quote-and-proposal-audit
version: "0.1.13"
description: "Check one quote, proposal or AI-made marketing plan before signing (検収): fit with the owner's strategy, price, missing items and numbers that cannot be verified, with questions to ask. Use when an agency, vendor or AI has handed something over."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# 検収 (Audit of a Quote, Proposal, or AI Marketing Output)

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

Before producing any final recommendation, diagnosis, or commitment with **検収 (Audit of a Quote, Proposal, or AI Marketing Output)** (`quote-and-proposal-audit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check one quote, proposal or AI-made marketing plan before signing (検収): fit with the owner's strategy, price, missing items and numbers that cannot be verified, with questions...):

1. **Target buyer problem and purchase-trigger evidence**: Recent buyer interviews, inquiry transcripts, or customer support/RFP logs showing what buyers actually pay to solve (dated within 6 months).
2. **Comparable package and tier benchmarks**: Dated audit of rival tiers, deliverables, turnaround times, and add-on pricing in the target category or marketplace (dated within 60 days).
3. **Delivery capacity and unit-margin constraints**: Verified internal delivery hours, fulfillment bottlenecks, and minimum profitable margin per tier (dated within 90 days).
4. **Platform or commercial rules (where applicable)**: Current official fee schedule, package rules, and category policies for any marketplace or channel used (dated within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (buyer inquiry/RFP review, competitor package-and-tier benchmark audit, delivery-capacity costing, and current platform fee/rule verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
Plain-Japanese Reader Headers, Turn-Pacing & Provisional Strategy Anchor (日本語検収見出し・会話ペース・暫定方針ベース):
- **Intake research:** use available evidence without further intake questions.
- **Plain-Japanese `検収` Reader Headers (読者向け標準見出し):** In Japanese outputs delivered to bosses or procurement, label Fields 1 to 7 with plain-Japanese `検収` headers: ① 検収対象と前提 (Field 1) / ② 方針と整合している点 (Field 2) / ③ 方針との矛盾点 (Field 3) / ④ 価格チェック (Field 4) / ⑤ 抜け漏れ・別途費用リスク (Field 5) / ⑥ 未検証数値・根拠不足 (Field 6) / ⑦ 検収判定と契約前質問リスト (Field 7).
- **Provisional Verbal Strategy Anchor (`暫定方針ベース`):** When the marketer holds no formal written strategy document (e.g., only verbal boss priorities), accept a **3-bullet `暫定方針ベース` summary** (目的・優先ターゲット・予算上限またはNG条件) in Field 1 so Field 3 contradiction checks can run immediately (explicitly labelled `暫定方針ベース  -  上長確認待ち`) instead of stalling as uncheckable.
Field 1 Audit target and basis: the document under audit (its kind: agency quote, proposal, or AI generated marketing output; its issuer; its date; its stated total amount, or that no total is stated); the owner's strategy as supplied for this audit (from the owner's own statement, or from the `corporate-marketing-intake` record), summarised without addition, with its source named; and the price range basis status for this audit, stated as exactly one of: a range held in the project records, named with its record; a range supplied by the owner for this audit, marked owner supplied; or no range held. Where no range is held, this field says so in those words, and no field of this output states or implies a market price for the work.
Field 2 What checks out: the items of the document that are consistent with the owner's strategy as supplied, and the parts of the document that are internally consistent (its arithmetic, its scope matching its own stated aim, its priced items matching its described work). Each item names the document part it rests on. An item the audit could not check is not listed here; it belongs in Field 5 or Field 6.
Field 3 What contradicts the owner's strategy: each point where the document works against the owner's strategy as supplied, named as the document part, the strategy point it contradicts, and the effect on the owner's position if it is signed as proposed. Where no formal strategy document exists, run the check against the Field 1 3-bullet `暫定方針ベース` (verbal boss priorities) with that provisional label; only when not even a 3-bullet verbal goal is supplied does this field state that the strategy check could not be run. A point of taste, or a method the auditor would not have chosen, is not a contradiction and is never listed here.
Field 4 Price check: for each priced item that matters to the total: the price as stated in the document; the held or owner supplied range it is judged against, with the range and its basis stated, or the words no range held; and the finding, one of: within the range, above the range, below the range, or not judged on price because no range is held. Independently of any range, this field always reports the structural price findings: any arithmetic error (a unit price times a quantity that does not equal its subtotal, or items that do not add to the stated total), any item priced twice, and any case where an unpriced item in Field 5 means the stated total is not the real total. Where no range is held, this field makes no market judgment of any price, in either direction.
Field 5 What is missing or unpriced: everything the work described in the document needs that the document does not contain, or contains without a price: an essential step, deliverable, cost, period, revision, or operating condition that is absent, listed as unpriced, or left to a later separate charge. Each item states what it is, where the document shows the gap (its own wording quoted or located), and what happens to the total or the result if it is charged later. An item the document prices and covers is never listed here to make the audit look thorough.
Field 6 Numbers that cannot be verified: every number in the document that the audit cannot tie to anything supplied: market sizes, competitor figures, past results, and promised effects or improvements, each listed with what the document claims and what is missing that would verify it (a source, a period, a denominator, or a measurement). These numbers are recorded as unverifiable. The audit never adopts them, repeats them as findings, or builds its verdict on them; a verdict may rest on their absence where the document's case depends on them.
Field 7 Verdict and questions before signing: one verdict, chosen from: sign as is; sign only with the named conditions; do not sign as proposed; not enough material to judge. The verdict names the one or two findings it rests on. It then lists the questions the owner asks the issuer before signing, each tied to a finding in Fields 3 to 6, and the conditions a signature must carry if the verdict is conditional. A decision that only the owner can make (for example, whether the work matters enough to pay for at all) is named as the owner's decision, not made here.
Credit line: the last element of every output is the exact credit line below.
出典：ライブラリ管理者。本検収は、ライブラリ独自の検収手順によるもので、土台はライブラリの Marketing Reality Check である。
END OUTPUT SPEC
The seven fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
Fix Field 1 first: identify the document, its issuer, its date, and its stated total; record the strategy source (the owner's statement, or the `corporate-marketing-intake` record where available); record the price range basis status in one of its three forms. Read the document against the strategy as supplied and write Field 3; write Field 2 from what survives the same reading plus the internal consistency checks. Run the structural price check (arithmetic, double pricing, priced scope against described scope) and, only where a range basis exists, the range comparison; write Field 4. Walk the described work end to end and list what it needs that the document omits or leaves unpriced; write Field 5. List every consequential number with no source, period, or denominator; write Field 6. Apply the Master's edges and write Field 7: one verdict, its resting findings, the questions before signing, and any condition a signature must carry. Branches: no strategy supplied, Field 3 records the check as not run and no strategy is reconstructed from the document; no range held, Field 4 carries structural findings only and no market judgment in either direction; document incomplete, Field 1 names the missing part and the verdict reflects it.
---

## Buyer stakes check before approval

Run this before the verdict in Field 7. It adds no field and no market price: report it inside Field 7, as a finding, a condition or an owner's question.

- Set the total outlay, including the unpriced items from Field 5, against the size of the owner's operation (or of the budget unit that pays), the other needs competing for the same working money, and what waiting would cost over the next three to nine months (or the period this owner's own cycle makes realistic). Use only supplied or looked-up facts and mark estimates.
- If the operation cannot plausibly earn the outlay back, say so, and propose a smaller scope to ask the issuer for, or not signing.
- If the facts to judge this are missing, name them as questions for the owner. Do not guess the owner's finances.
- Don't use when: the purchase is small enough that losing all of it would not change any other decision, or the person asked only for a check of arithmetic, wording or one clause.

Lineage: this check draws on Blair Enns (Pricing Creativity) and Peter Drucker on profit and risk. The wording and the steps are this library's own, not theirs.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Vendor Claim Verification Record (Chain 9 Step 4, v0.1.6, 2026-12-28).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Changelog.

## Story checks

Call one only when its condition is true of this material and the finding could change the result. Do not rerun it on an unchanged version or name it to the person. Then resume this step; a check-only request stays check-only. Priority and overlap: [story checks](../../docs/story-checks.md).

- [infocalypse-evidence-check](../infocalypse-evidence-check/SKILL.md) when a decision or statement rests on material that may be fabricated or is dismissed as fake.
