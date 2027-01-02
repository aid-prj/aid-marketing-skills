---
name: one-page-memo
version: "1.1.0"
description: "Builds a one-page persuasion memo with an eight-part persuasion structure before any slide work. Use when a proposal needs approval, including a proposal a buyer asked for, strategy approval, budget gates, and sales-marketing sign-off. Covers the recipient, the title, the purpose, the problem, the solution, concerns, and the agreement asked for."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

# One-Page Memo (Persuasion Architecture)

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

Before producing any final recommendation, diagnosis, or commitment with **One-Page Memo (Persuasion Architecture)** (`one-page-memo`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: framing the recommendation a one-page memo argues for, including the decision asked and the figures behind the ask, C16 Stage 1 memo build or lock):

1. **The decision asked and the approver role**: what the recipient is asked to approve, and the approver's role and decision rights, from the C16 Stage 0 entry facts or the requester brief (latest version for this submission).
2. **Figures behind the ask `[SUPPLIED]`**: every WOW Fact, cost-of-inaction figure, ROI figure, precedent, or prior recipient statement the memo relies on, each with its source and date (dated within 60 days).
3. **Upstream decision record the memo argues for**: the locked StrategyDecisionRecord, approved strategy record, or owning-chain exit that the recommendation rests on (current cycle).
4. **Recipient context**: the recipient's known concerns, constraints, or prior statements relevant to the ask, from `corporate-marketing-intake` or upstream chain outputs (latest version for this submission).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (decision and approver confirmation, dated source check for each figure behind the ask, upstream decision-record lookup, and recipient-context intake). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.
- **Existing HOLD contract preserved:** this gate runs before the memo is locked. When it returns `HOLD: Research Required` because figures behind the ask are missing or stale, the existing Field 9 Provisional 1-Page Preview and Field 10 `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` rules still apply unchanged for internal discussion; formal ringi sign-off and slide production stay held until the gate returns GO.

## Procedure
0. When the memo asks for money, do two sums before writing: what the amount is made of, with [objective-and-task-budgeting](../objective-and-task-budgeting/SKILL.md), and how it comes back, with the budget payback sum in [unit-economics-cac-roas-backwards](../unit-economics-cac-roas-backwards/references/rules.md). Reuse either one if it is already done. Missing figures are estimated and marked, as line 4 above says. Do not hand over a blank where the return should be.
1. Read verified inputs from `corporate-marketing-intake` and the upstream chain (Chain C1 strategy outputs or Chain C9 `quote-and-proposal-audit` + budget checks). If strategy is unverified in a C9 case, fire E5 to Chain C1 and hold.
2. Build Field 1 (Recipient Understanding Profile): map logical criteria, emotional/sensory priorities, terminology literacy, and tone calibration without using a fixed template.
3. Draft Field 2 (Curiosity-Calibrated Title) and Field 3 (Proposal Purpose strictly distinct from downstream campaign goals, plus content inclusion/exclusion filter).
4. Construct Field 4 (Three-Beat Problem Framing): (a) WOW Fact (novelty + context), (b) Cost of Inaction, and (c) External Opportunity Window, strictly from [SUPPLIED] facts.
5. Write Field 5 (One-Phrase Solution) strictly in Action-Before-Result order (「◯◯を行い、◯◯を達成する」).
6. List all foreseeable cost, schedule, scope, and risk concerns in Field 6 and pair each with a tolerable-range counterweight.
7. Build Field 7 (Making Refusal Irrational) from the recipient's own prior statements/briefs, comparable precedent, and supplied economic math.
8. Select the concrete on-the-spot agreement mechanism in Field 8 (timed small task, all-yes option set, objective branching criteria, or conditional small-scale pilot).
9. Assemble the standalone one-page text memo in Field 9 and enforce the Text-First Slide Gate before any slide work.
10. Complete Field 10 (Chain C1 / Chain C9 / Chain C11 / Stage 0S / sales-marketing alignment handoff contract and readiness verdict, with `rapid-daci-decision-roles` as upstream input and any `boss-agreement-kit` paper attached alongside), run every F9 quality gate, and package the output per F7.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Stop-and-ask and escalation gates; F5 Exclusions; F6 Corporate Production Layer additions (v1.0.0); F7 Output packaging; F8 Plain explanation layer (chartered); F9 Quality gates and Delivered-Sheet Gate; F10 Test hooks; F11 No leakage; F12 Custody; F13 Proposals to a buyer.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Story checks

Call one only when its condition is true of this material and the finding could change the result. Do not rerun it on an unchanged version or name it to the person. Then resume this step; a check-only request stays check-only. Priority and overlap: [story checks](../../docs/story-checks.md).

- [sway-audit](../sway-audit/SKILL.md) when a persuasive piece is about to be chosen, shown as final or released, or its effect on readers is in doubt.
- [heider-simmel-self-test](../heider-simmel-self-test/SKILL.md) when the same evidence supports rival explanations, or a cause is stated beyond it.
