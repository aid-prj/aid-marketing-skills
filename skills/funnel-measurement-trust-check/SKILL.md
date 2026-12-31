---
name: funnel-measurement-trust-check
legacy_id: SK-FN-001
version: "1.0.5"
description: "Audit funnel tracking integrity, attribution comparability, denominator definitions, and statistical sample power BEFORE running funnel bottleneck diagnosis, page fixes, or A/B tests."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit)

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

Before producing any final recommendation, diagnosis, or commitment with **Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit)** (`funnel-measurement-trust-check`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Audit funnel tracking integrity, attribution comparability, denominator definitions, and statistical sample power BEFORE running funnel bottleneck diagnosis, page fixes, or A/B...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
### Lite Measurement Triage Mode (UX-C3-01 - Solo / Non-Technical Marketers)
- When the user is a solo or non-technical marketer without direct access to tag managers, ITP logs, or CRM webhook records, run **3 plain-Japanese triage checks** (max 3-4 questions in 1 turn) instead of demanding all 6 engineering-grade audits up front:
  1. 問い合わせ数や注文数の「一番信頼できる元の数字」（CRM・受注表・メール件数など）は何か？
  2. 比較している2つの期間で、ページ・フォーム・広告配信の大きな変更はあったか？
  3. アクセス数（分母）が増減したのか、実際の申込数（分子）が減ったのか？
- If these 3 checks show no obvious break, issue `PROVISIONAL - DIRECTIONAL SLICE` so funnel diagnosis can proceed immediately with assumptions logged.
Field 1. Funnel Scope and Step Definition Map: list every funnel step in scope from entry to commercial outcome (for example: ad click or organic visit -> landing page view -> CTA click -> form start -> form submit / MQL -> SQL / meeting -> closed won / order). For each step, record:
- Exact system of record (web analytics platform, server log, CRM, marketing automation, cart/checkout).
- Exact event name or stage trigger.
- Numerator and denominator formula.
- Comparison windows being evaluated (for example, current 28 days vs. prior 28 days or YoY).
Mark any undefined step or mismatched cross-system definition explicitly.

Field 2. Tracking and Instrumentation Integrity Audit: check and record status (`pass`, `issue found`, or `not supplied`) across six mandatory failure modes:
1. Tag firing and duplicate events (double-counted pageviews or conversions, missing thank-you-page or SPA virtual-pageview firing).
2. Cross-domain, iframe, and form-redirect drops (session/UTM loss between marketing site, form vendor, booking widget, or checkout domain).
3. Bot, spam, and internal-traffic contamination (unfiltered office/agency IPs, scraper spikes, spam form submissions inflating MQLs).
4. Consent banner, cookie deprecation, and ITP/ad-blocker loss (sudden step drops caused by consent-mode changes rather than buyer behaviour).
5. CRM and offline sync lag (delay or broken webhook between web form submit and CRM MQL/SQL stage timestamp).
6. Recent site, tag, or pricing/form releases inside the comparison window.

Field 3. Attribution and Channel-Mix Comparability Check: verify whether the comparison periods are genuinely apples-to-apples:
- Attribution model and lookback window consistency across systems and periods.
- UTM naming hygiene and unexplained "(direct) / (none)" or "Unassigned" spikes.
- Channel and intent mix shift (for example, a display or social awareness push expanding top-of-funnel sessions and mathematically depressing site-wide conversion rate while high-intent search conversion is unchanged).
- Seasonality, holiday, pricing promo, or sales-capacity confounders.

Field 4. Denominator and Definition Drift Audit: test the reported funnel drop against the denominator hypothesis. Explicitly answer:
- Did the numerator (actual conversions, qualified leads, or orders) fall, or did the denominator (sessions, clicks, or broad leads) expand?
- Did any stage definition change (for example, MQL scoring threshold, form field count, or bot filter)?
- Are cross-system totals reconciled within an acceptable variance band (flag any >10% unexplained discrepancy between analytics conversions and CRM/order records)?

Field 5. Sample Size and Statistical Power Gate (Plain-Japanese Quick-Lookup Rule / UX-C3-03: **月間CVが100件未満ならA/Bテスト不可・1点改善＋前後比較へ** - state this plain-Japanese rule first before optional alpha/MDE math): for the candidate bottleneck step, record:
- Verified baseline conversion rate `p0` and weekly denominator volume `n_week`.
- Target minimum detectable effect (MDE, relative and absolute).
- Required sample size per variant (two-sided alpha = 0.05, power = 0.80) and resulting test duration in weeks for a 50/50 split.
- Explicit A/B feasibility status:
  - `POWERED FOR A/B TEST`: required sample reachable within the business decision window (typically <= 4 to 6 weeks).
  - `UNDERPOWERED FOR A/B TEST`: required sample exceeds the decision window; prohibit blind split testing and route to qualitative/evidence-based single-constraint fix with before/after monitoring and guardrail metrics.

Field 6. Measurement Trust Verdict and Routing Handoff: issue exactly one verdict and the concrete next-step handoff:
- `TRUSTED - PROCEED TO CONSTRAINT DIAGNOSIS`: definitions match, no material instrumentation or mix distortion found; hand off verified step table to `constraint-closest-to-sales` and `kpi-tree`.
- `PROVISIONAL - PROCEED WITH EXPLICIT CAVEATS`: minor gaps or mix shifts identified and isolated (for example, segment by high-intent channel only); state the exact filtered slice allowed into `constraint-closest-to-sales`.
- `UNTRUSTED - INSTRUMENTATION FIX REQUIRED BEFORE DIAGNOSIS`: material tracking break, >10% unexplained CRM mismatch, or denominator distortion found; STOP funnel diagnosis as a final judgment, issue the prioritized tracking-fix ticket list, and set the re-audit date. Alongside that ticket list and re-audit date, always append a clearly bannered **Provisional Bottleneck Hypothesis Preview** headed `[暫定仮説プレビュー：計測修正完了まで最終判断は保留]`: list the candidate bottleneck hypotheses the available (untrusted) numbers and qualitative signals suggest, each tagged as a hypothesis with the tracking fix that would confirm or reject it, so the team can prepare internal alignment before the re-audit without treating any number as final.

Credit line (fixed, verbatim, at the close of every output):
`Author credit: Library maintainers - Funnel Measurement Trust Check` (for Japanese delivered sheets: `提供：ライブラリ管理者`).

### Reader-Facing Japanese Lead & Collapsible Audit Footer (UX-C3-03)
- Lead every Japanese output with a plain-Japanese 3-line summary (`計測の信頼度と今すぐ取る一手`) and place English statistical/audit tokens (`alpha = 0.05`, `MDE`, `POWERED FOR A/B TEST`, `CI1-CI7`) inside an optional collapsible footer (`<details><summary>検証メモ（任意）</summary>...</details>`).
END OUTPUT SPEC
For a step that is not recorded on a web page, ask the question behind each of the six modes of the record that does hold it: is anything counted twice or missed, lost between two places or owners, not a real buyer, hidden by consent or access limits, entered late, or changed during the period. Add any fault this route to purchase can have that the six do not name.
The monthly 100 figure in Field 5 is a first screen only; when it disagrees with the required sample and duration worked out for this step, the worked-out figures decide.

## Procedure
1. Gather funnel exports, event definitions, CRM/order totals, and recent release notes from `corporate-marketing-intake` or the requester.
2. Map every step's system of record, trigger, numerator, and denominator in Field 1.
3. Audit all six tracking failure modes in Field 2 and channel/attribution comparability in Field 3.
4. Run the denominator drift and cross-system reconciliation check in Field 4.
5. Calculate sample size, required duration, and A/B power status for the candidate step in Field 5.
6. Issue the Field 6 trust verdict and routing handoff, run F4 self-check (CI1 to CI7), and deliver the dual-mode terminal output (copy-pasteable Japanese Markdown summary by default; optional visually verified PNG card when requested in a rendering-capable runtime).

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
