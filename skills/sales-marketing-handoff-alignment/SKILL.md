---
name: sales-marketing-handoff-alignment
version: "1.0.5"
description: "Aligns sales and marketing in two modes: B2B lead handoff (lead criteria, two-way service levels, rejection reasons, shared outcome measures) and B2C or consumer-goods brand-to-sales alignment (one-page pitch sheet, brand versus price-promotion tension, sales briefings, field feedback). Ends with executive sign-off. Use when sales and marketing disagree about leads, handoffs or promotions."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Sales and Marketing Handoff Alignment (Two-Mode: B2B Lead-to-Revenue & B2C/FMCG Brand-to-Sales)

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

Before producing any final recommendation, diagnosis, or commitment with **Sales and Marketing Handoff Alignment (Two-Mode: B2B Lead-to-Revenue & B2C/FMCG Brand-to-Sales)** (`sales-marketing-handoff-alignment`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Two-mode corporate sales and marketing alignment skill selected at Step 1 Intake: Mode A (B2B Lead-to-Revenue Handoff, Conditional Stage 5H in Chain C3) co-defines MQL/SAL/SQL...):

1. **Verified ideal-customer fit and disqualification criteria**: Historical CRM win-loss and delivery-margin records showing which account profiles succeed versus churn or overrun scope (last 4 quarters).
2. **Actual buyer inquiry, RFP, or negotiation facts**: Documented buyer requirements, stated budget/timeline, decision-maker roles, and written objections from the active deal or recent deals (current deal / last 90 days).
3. **Confirmed delivery capacity, scope boundaries, and floor terms**: Verified team bandwidth, minimum acceptable price/margin, and non-negotiable legal or SLA terms (dated within 60 days).
4. **Sales-to-marketing handoff and SLA baseline**: Measured lead response time, qualification conversion rate, and pipeline-stage definitions across teams (last 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM win-loss fit review, deal/objection fact-base check, and internal capacity/floor-terms confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## Procedure
1. **Confirm entry and select mode (Step 1 Intake)**: verify whether the case is **Mode A** (B2B lead-to-meeting/deal drop inside Chain C3; confirm Stage 2 `funnel-measurement-trust-check` is `TRUSTED` or `PROVISIONAL` and a handoff trigger fired) or **Mode B** (B2C/FMCG brand-to-field-sales and trade alignment for Chain C2/C1).
2. **Run dual-side alignment diagnosis**: record marketing's and sales's descriptions separately across Kotler's four stages, check the Kotler separation caution, locate the exact leak (Mode A) or friction pattern (Mode B), and verify whether the root cause belongs in Chain C1/C2 instead.
3. **Execute Mode A (Steps 2A to 4A) or Mode B (Steps 2B to 4B)**:
   - Mode A: co-define observable Inquiry/MQL/SAL/SQL criteria, nurture return path, and handoff context fields (`SharedLeadDefinition`); draft the 9-item Mutual SLA with silence-as-breach and closed-list `R1` to `R8` / `L1` to `L5` codes (`MutualSLA`); set the shared post-handoff outcome metric, supporting measures, evaluation link, and pilot review terms (`SharedOutcomeMetric`).
   - Mode B: translate brand strategy into the 1-page buyer-facing `TradePitchSheet`; resolve brand-equity vs. price-promo/rebate tension in the `BrandPromoGuardrailAgreement` with Give-Get rules and margin floors; deliver the pre-launch briefing plan, buyer/store Objection Q&A, closed-list `F1` to `F6` field-feedback loop, and shared commercial outcome metric (`FieldEnablementAndFeedbackPack`).
4. **Evaluate Step 5 executive sign-off**: if targets, rewards, rebate/budget authority, or reporting lines change (or owners cannot agree), run Step 5 in this order: `rapid-daci-decision-roles` names one decider; decision check (`strategic-decision-check` where the chain requires it); `one-page-memo`; `boss-agreement-kit` attached alongside, with `corporate-managing-up-and-alignment` for the ongoing upward alignment rhythm; owner approval; then `decision-journal-and-kill-criteria` only after that approval is recorded.
5. **Verify F9 quality gates and package output**: confirm zero invented numbers, zero model/vendor names, zero em dashes or horizontal bars, and emit ①, ② (Fields 1 to 7 + exact F3 credit line), and ③.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Stop-and-ask and escalation gates; F5 Exclusions; F6 Corporate Production Layer additions (v1.0.0); F7 Output packaging; F8 Plain explanation layer (chartered); F9 Quality gates and Delivered-Sheet Gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
