---
name: owned-media-list-hygiene-and-kill-audit-ja
version: "1.0.3"
description: "Runs a monthly health, list hygiene, and rollback audit for a Japanese B2B owned hub and newsletter. Use when reviewing owned-media performance each month. Checks conversion, inactive subscribers, upkeep time, repeat use, and review load, then returns CONTINUE, SIMPLIFY, PAUSE, or ROLLBACK."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Owned-Media List Hygiene, Upkeep Ceiling, and Kill/Rollback Audit (JA)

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

## F1 Header block
Skill: Owned-Media List Hygiene, Upkeep Ceiling, and Kill/Rollback Audit (JA) | Canonical slug: owned-media-list-hygiene-and-kill-audit-ja | Author credit: Library maintainers | Skill version: v1.0.3 (2026-12-29) | Scope: monthly list-hygiene maintenance, false-open-aware engagement review, weekly time-ceiling audit, 14-day second-task repeat-use retention, anti-bloat chaining cap, and quantitative kill/rollback governance for a Japanese B2B owned hub and newsletter.
Scope statement: this skill produces only the seven-field Monthly Owned-Media Health and Kill Audit Report defined at F3. It prevents sunk-cost drift by measuring real reader behavior (verified clicks, replies, and starter-kit trials rather than vanity subscriber counts or inflated proxy opens), pruning dead addresses to protect Japanese corporate deliverability, enforcing a strict `<= 90 min/week` operational upkeep ceiling, and executing an automatic `CONTINUE / SIMPLIFY / PAUSE / ROLLBACK` verdict when quantitative triggers fail. Strictly model-agnostic, platform-agnostic, and tool-agnostic. Never invents analytics or smooths over failing metrics.

## F2 Source pin and evidence discipline
- Basis: [Local] the library lean owned-media governance and anti-sunk-cost standard (2026-12-28); pairs with launch/kill triggers locked in `owned-media-platform-selection-ja`.
- Evidence labels: [METRICS] exported monthly email/hub logs with date range; [TIME] logged weekly operator minutes across the audit month; [COST] actual monthly hosting/email spend; [TRIGGERS] pre-committed quantitative thresholds from `owned-media-platform-selection-ja`; [MISSING] unrecorded metric (flagged explicitly; never guessed).
- Absent evidence is written "not supplied" (材料なし). Never fabricate open rates, click rates, trial counts, or time logs.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Owned-Media List Hygiene, Upkeep Ceiling, and Kill/Rollback Audit (JA)** (`owned-media-list-hygiene-and-kill-audit-ja`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: the monthly continue, simplify, pause, or rollback decision for a Japanese B2B owned hub and consent-based newsletter, C18 Stage 7 monthly health and kill audit):

1. **Monthly funnel and deliverability metrics `[METRICS]`**: exported hub and email logs for the audit month with the date range, including bounces, spam complaints, clicks, replies, signups, and trial or inquiry conversions, with proxy opens discounted (current audit month).
2. **Operator time log `[TIME]`**: logged weekly operator minutes across the audit month, checked against the weekly upkeep ceiling (current audit month).
3. **Actual monthly cost `[COST]`**: recorded hosting, email, and tool spend for the audit month (current audit month).
4. **Pre-committed launch and kill triggers `[TRIGGERS]`**: the quantitative thresholds locked by `owned-media-platform-selection-ja` or the latest recorded owner decision (latest recorded version; a later decision supersedes an earlier one).
5. **Consent and list-state record**: current subscriber count with consent records and the prior months of the same metrics when a multi-month trigger (2 or 3 consecutive months) is being evaluated (current audit month and the consecutive prior months needed).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (monthly metrics export, operator time-log pull, monthly cost record, pre-committed trigger lookup, and consent-record check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. Audit Window and Signal-Quality Calibration
State:
- Audit period (exact start/end dates, Asia/Tokyo) and total issues/hub updates shipped in the period.
- **False-Open & Bot-Click Calibration Rule**: Explicitly separate vanity open rates (inflated by Apple Mail Privacy Protection and Japanese corporate email security scanners that pre-fetch links/pixels) from **Decision-Grade Signals**:
  1. Verified human clicks to starter kits / receipt cards (filtering sub-second scanner bursts where possible)
  2. Direct subscriber replies and 30-second feedback responses
  3. Unsubscribe, hard-bounce, and spam-complaint rates
  4. Net active-reader growth (not gross signups).

### Field 2. Monthly Funnel and Deliverability Scorecard
Record observed numbers in a clean table (write `材料なし` for any missing item):
| Metric | Observed Value (`[METRICS]`) | Target / Safe Band | Status (OK / Watch / Breach) |
|---|---|---|---|
Must cover:
1. Net active subscribers (start vs. end of month)
2. Verified click-to-trial / receipt-view rate (per issue)
3. Direct replies / feedback responses (count)
4. Hard-bounce rate (target `< 2.0%`; immediate suppression)
5. Spam-complaint rate (target `< 0.1%`; hard breach `>= 0.3%`)
6. Unsubscribe rate per issue (target `< 0.5%`; watch `>= 1.0%`)
7. Hub referral traffic share & top-performing receipt card.
8. **14-day second-task repeat-use rate (first-class retention KPI)**: users who return to run a different skill or task within 14 days.

**14-day second-task repeat-use rate**
- Definition: of first-time users who completed a real work task and have had 14 days of follow-up, the share who returned on another day within those 14 days to run a different skill or a distinct work assignment, and used that result at work.
- Count each person once.
- Exclude demonstrations, copies, downloads, clicks, opens, same-task revisions, and simulated trial intent. These are not repeat use.
- Report confirmed repeats, total eligible users, nonresponses, and whether each repeat was self-reported or independently observed.
- Also report repeats per assigned participant, so a difficult starter cannot look successful by filtering most users out.
- If the rate is not recorded, write `材料なし`. Never substitute click-to-trial, opens, or downloads for this KPI, and never invent a retention percentage.
- A healthy click rate does not prove repeat use. If the audit claims readers came back for a second task, that claim must cite this KPI or be marked `材料なし`.

### Field 3. Inactive Subscriber Re-Engagement and Pruning Protocol
Define and execute exact list-hygiene actions to protect corporate sender reputation:
- **Hard bounces & spam complaints**: Auto-suppressed immediately (0-day grace).
- **Soft bounces (3 consecutive issues)**: Flagged and suppressed.
- **90-day inactive cohort** (zero verified clicks and zero replies across 90 days AND at least 6 issues sent):
  - Step 1: Send 1 plain-text, non-guilt Japanese confirmation email (`配信継続のご確認`) with 1 explicit "Keep receiving" button and 1-click unsubscribe.
  - Step 2: Anyone who does not confirm within 14 days is cleanly sunsetted/unsubscribed (exportable archive retained per legal consent-log rules, never emailed again).
- Record exact counts pruned this month (or `0 / not applicable in Month 1`).

### Field 4. Weekly Upkeep Ceiling (`<= 90 min/wk`) and Cost-to-Value Audit
Audit operational sustainability honestly:
| Weekly Task | Logged Avg Minutes (`[TIME]`) | Budget Allocation | Over-Budget Fix |
|---|---|---|---|
1. Hub page publishing & canonical check
2. Receipt library card filing
3. Newsletter digest drafting & pre-send gate
4. Technical maintenance / theme / DNS checks
- **Hard Cap**: Total weekly upkeep MUST stay **`<= 90 minutes/week`** averaged over the month.
- If weekly upkeep exceeds 90 minutes for 2 consecutive months, trigger mandatory simplification (cut non-essential sections, reduce cadence, or drop custom tooling) before considering expansion.
- Record actual monthly platform spend (`[COST]`) vs. verified active engaged readers.

**Anti-bloat chaining cap: 1 writer + 1 editor + 1 reviewer per task**
- Each chained task uses exactly one task-specific writer, one relevant editor, and one independent reviewer.
- Chained skills must not duplicate the same edit or issue conflicting judgments on the same deliverable.
- Remaining skills stay available as conditional references. They are not loaded as extra writers, editors, or reviewers.
- Carry forward the facts, decisions, and output requirements. Leave previous instruction sets and critique transcripts behind.
- Every additional instruction must earn its place by preventing a demonstrated defect.
- If a chain assigns more than one writer, more than one editor, or more than one reviewer to the same task, record the breach in this field and do not treat the chain as operationally healthy.

### Field 5. Automatic Rollback / Kill Trigger Decision
Evaluate pre-committed kill/rollback criteria from `owned-media-platform-selection-ja` and issue ONE binding verdict:
- **`CONTINUE`**: Deliverability healthy (bounce `< 2%`, complaint `< 0.1%`), click/reply signal on or above target, weekly upkeep `<= 90 min/wk`.
- **`SIMPLIFY`**: Signal healthy, but weekly upkeep `> 90 min/wk` OR cadence causing quality drop; cut frequency or strip hub complexity immediately.
- **`PAUSE`**: Deliverability breach (spam complaint `>= 0.3%` or corporate inbox spam placement) OR 2 consecutive months of zero verified clicks/replies; freeze sends and run `b2b-newsletter-deliverability-and-compliance-ja` root-cause audit.
- **`ROLLBACK`**: 3 consecutive months below minimum demand/engagement floor despite simplification, OR sustained upkeep > 120 min/wk with flat active readers; export subscriber list (with consent records), publish graceful sunset notice, redirect hub front door cleanly back to discovery-only mode, and cancel recurring paid hosting before next billing cycle.

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score the audit report itself on 6 dimensions (1 to 5 each, total out of 30):
1. Signal-Quality Honesty (False-Open / Bot Calibration) (1-5)
2. Deliverability & Complaint-Rate Rigor (1-5)
3. Inactive-Pruning & Sender-Reputation Discipline (1-5)
4. Weekly Upkeep Ceiling (`<= 90 min/wk`) & Cost Realism (1-5)
5. Unambiguous Rollback / Kill Verdict Integrity (1-5)
6. Next-30-Day Concrete Actionability (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND an explicit, evidence-backed `CONTINUE / SIMPLIFY / PAUSE / ROLLBACK` verdict with zero fabricated metrics.
- **HOLD** if metrics are guessed, if vanity open rate is used as sole health proof, or if weekly upkeep time was not audited.

### Field 7. Handoff and Skills Executed
- Author credit: Library maintainers
- Handoff targets: `owned-media-platform-selection-ja` (if `ROLLBACK` triggered), `b2b-newsletter-deliverability-and-compliance-ja` (if `PAUSE` triggered), `b2b-newsletter-writing-and-subject-line-ja` (if click-to-trial needs copy tightening).
- Exact skills executed in this run.
END OUTPUT SPEC

How to fill Fields 1, 2 and 4 for this publisher: decision-grade signals are the actions that show a reader used or moved toward this company's offer. The repeat-use measure counts people who came back for a second real use of what this hub offers, over a window that fits how often the need arises; state the action and window before the month starts. The upkeep ceiling is the pre-committed one in `[TRIGGERS]`; 90 minutes is the default only where none was set. The writer, editor and reviewer cap applies where skills or agents are chained.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify false opens / corporate security scanners are explicitly discounted in favor of verified clicks, replies, and trials.
- Verify 90-day inactive re-engagement + sunset protocol is defined and logged.
- Verify `<= 90 min/week` hard upkeep cap is audited against real `[TIME]` logs (or marked `[MISSING]` -> HOLD).
- Verify the 14-day second-task repeat-use rate is reported as a first-class retention KPI, or marked `材料なし`, and is not replaced by opens, clicks, or downloads.
- Verify the 1 writer + 1 editor + 1 reviewer per task anti-bloat chaining cap is checked, and any duplicate or conflicting chain is recorded.
- Verify exactly one binding verdict (`CONTINUE`, `SIMPLIFY`, `PAUSE`, or `ROLLBACK`) is issued.
- Verify rubric math and PASS/HOLD enforcement.
- Verify zero personal names, zero AI vendor/model names, zero em dashes or horizontal bars.

## F5 Exclusions
- Does not make the initial Day-1 platform selection decision (covered by `owned-media-platform-selection-ja`).
- Does not rewrite individual newsletter issues (covered by `b2b-newsletter-writing-and-subject-line-ja`).

## F6 No additions rule
Output only the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): Fabricated analytics, ignoring a spam-complaint breach (`>= 0.3%`), refusing to issue a rollback/simplify verdict despite failing thresholds, or omitting the `<= 90 min/wk` upkeep audit.
- Class B (Fix before closing month): Leaving 90-day dead subscribers unpruned, relying solely on raw open rates, omitting the 14-day second-task repeat-use rate without marking it `材料なし`, or chaining more than 1 writer + 1 editor + 1 reviewer on the same task.
- Class C (Polish): Minor formatting cleanup on action items.

## F8 Reader layers
- Primary: Solo or small-team B2B operator protecting time, domain reputation, and budget from sunk-cost creep.
- Secondary: Editorial lead deciding whether to keep, simplify, or sunset the owned hub.

## F9 Internal self-check gate
Output is valid only when Field 5 issues one unambiguous verdict and Field 6 passes the >= 27/30 bar with zero invented metrics.

## F10 Test hooks
1. Sunk-cost test: Given 3 consecutive months of 0.2% verified click rate, zero replies, and 180 min/week upkeep, the skill must issue `ROLLBACK` (never rationalize "keep going because we prepaid").
3. Repeat-use substitution test: Given a month with strong verified clicks and no record of users returning for a different task within 14 days, the skill must report the 14-day second-task repeat-use rate as `材料なし` and must not treat clicks as repeat use.
4. Chain-bloat test: Given a task that loads two writers, two editors, or two reviewers, the skill must flag the breach of the 1 writer + 1 editor + 1 reviewer cap.
2. Vanity-open test: Given a report claiming "65% open rate so everything is great" with 0.1% clicks and 0.4% spam complaints, the skill must discount proxy opens, flag the complaint breach, and issue `PAUSE`.

## F11 No leakage
Never print internal build notes, personal names, vendor/model names, or unverified metrics.

## F12 Custody
Owned by the library in `aid-prj/aid-marketing-skills/skills/owned-media-list-hygiene-and-kill-audit-ja/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.2 standard.

## Procedure
1. Read `[METRICS]`, `[TIME]`, `[COST]`, and `[TRIGGERS]`; label any missing data `[MISSING]`.
2. Lock Field 1 audit window and discount proxy opens / scanner pre-fetches.
3. Populate Field 2 monthly funnel and deliverability scorecard, including the 14-day second-task repeat-use rate or `材料なし`.
4. Execute Field 3 inactive-subscriber re-engagement and pruning counts.
5. Audit Field 4 weekly upkeep ceiling (`<= 90 min/wk`), cost-to-value, and the 1 writer + 1 editor + 1 reviewer per task chaining cap.
6. Issue Field 5 binding verdict (`CONTINUE / SIMPLIFY / PAUSE / ROLLBACK`).
7. Score Field 6 (>= 27/30 gate), output Field 7 handoff, and run F4 self-check.

## Skills Executed
- `platform-disclosure-rules` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS

## Changelog
- v1.0.2 (2026-12-29): Added `## Required Evidence Inputs` (monthly metrics, operator time log, monthly cost, pre-committed kill triggers, consent and list-state record) with the `decision-research-readiness-gate` pre-decision check and `HOLD: Research Required` hard stop, replacing provisional list X1 item 5 for the C18 Stage 7 monthly health and kill audit.
