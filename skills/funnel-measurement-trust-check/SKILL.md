---
name: funnel-measurement-trust-check
legacy_id: SK-FN-001
version: "1.0.4"
description: "Audit funnel tracking integrity, attribution comparability, denominator definitions, and statistical sample power BEFORE running funnel bottleneck diagnosis, page fixes, or A/B tests."
---

# Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit)

## F1 Header block
Skill ID: this skill | Skill: Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: mandatory pre-diagnosis measurement integrity gate for Japanese in-house corporate marketing, growth, e-commerce, and B2B demand-generation teams operating Chain C3 (and pre-experiment checks in Chain C11).
Scope statement: this skill audits whether reported funnel numbers can be trusted before any constraint diagnosis (`constraint-closest-to-sales`, `kpi-tree`), page diagnosis (`landing-page-conversion-diagnosis`), fix specification (`landing-page-section-blueprint`), or split test (`ab-testing`) runs. It checks event definitions, tracking and CRM sync integrity, attribution and traffic-mix comparability, denominator drift, and statistical sample power. It does NOT diagnose buyer psychology, rewrite landing pages, or design A/B test variants. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] library original measurement-integrity protocol built from the 2026-12-28 Chain C3 meta-audit findings, which established that starting funnel diagnosis without verifying event definitions, tracking continuity, period comparability, and sample power causes teams to "fix" broken tracking or run underpowered tests on phantom conversion drops.
- Statistical power discipline: standard two-proportion sample-size estimation (two-sided alpha = 0.05, power = 0.80 as baseline unless the Owner sets a stricter threshold) applied to the candidate step's verified weekly volume, baseline conversion rate, and minimum detectable effect (MDE).
- Evidence labels: [SUPPLIED] verified analytics exports, tag manager and web analytics platform event definitions, CRM stage logs, ad platform reports, and engineering release logs with dates; [PUBLIC] live page inspection of tags, redirects, and form behaviour checked with date; [Local] trust thresholds and routing rules.
- Evidence discipline: an unverified assumption that "the web analytics platform is probably fine" is never treated as trusted. Any uninspected step is marked `not verified` (Japanese reader text: 未検証 in internal working records only; never stamped onto delivered sheets) and prevents a full `TRUSTED` verdict.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit)** (`funnel-measurement-trust-check`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Audit funnel tracking integrity, attribution comparability, denominator definitions, and statistical sample power BEFORE running funnel bottleneck diagnosis, page fixes, or A/B...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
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
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CI1: Are exact system-of-record names, event triggers, and numerator/denominator formulas listed for every funnel step in Field 1?
- CI2: Were all six tracking failure modes in Field 2 checked and tagged without guessing?
- CI3: Did Field 3 separate true conversion drops from channel-mix or attribution-model shifts?
- CI4: Did Field 4 reconcile web analytics conversion counts against CRM or order records and flag any >10% gap?
- CI5: Did Field 5 compute explicit sample size and test duration from verified volume rather than assuming an A/B test is viable?
- CI6: Does Field 6 issue one exact verdict, stopping diagnosis as a final judgment whenever numbers are untrusted, and, when the verdict is `UNTRUSTED` (>10% CRM mismatch, tracking break, or denominator distortion), append the bannered **Provisional Bottleneck Hypothesis Preview** (`[暫定仮説プレビュー：計測修正完了まで最終判断は保留]`) alongside the prioritized tracking-fix ticket list and re-audit date?
- CI7: Is the delivered sheet completely free of internal IDs, evidence tags, seat names, and knowledge-state caveats?

## F5 Exclusions
- Does NOT diagnose why buyers fail to convert (that belongs to `constraint-closest-to-sales` and `landing-page-conversion-diagnosis`).
- Does NOT design landing-page sections or copy fixes (that belongs to `landing-page-section-blueprint`).
- Does NOT design or analyze A/B test variants (that belongs to `ab-testing`).
- Does NOT modify tag managers, analytics properties, or CRM webhooks directly; it produces the audit record and fix specification.

## F6 No additions rule
No extra fields beyond Fields 1 to 6. No speculative buyer-psychology claims before measurement trust is established. No invented traffic or conversion figures.

## F7 Deviation classes
- Class A (Hard fail): Clearing a funnel for diagnosis when >10% unexplained analytics-to-CRM discrepancy or broken conversion tracking exists; recommending an A/B test on an underpowered step without flagging sample duration; inventing missing analytics figures.
- Class B (Structural fail): Omitting denominator drift check; failing to separate channel-mix shift from step conversion drop; skipping any of the six Field 2 failure modes.
- Class C (Formatting fail): Missing copy-pasteable Markdown summary (or unverified optional PNG card when requested); leaking internal tags or skill IDs onto the delivered sheet.

## F8 Reader layers
- **Working record (internal):** Full Fields 1 to 6 with raw export dates, discrepancy percentages, power math, and F4 self-check log.
- **Delivered sheet (client/executive-ready):** Clean 1-page Measurement Trust Summary and PNG visual card in plain business Japanese (or English when requested), free of internal IDs, evidence tags, and caveats.

## F9 Internal self-check gate
Run CI1 to CI7 before delivery. Any Class A or Class B failure halts handoff to `constraint-closest-to-sales` until resolved.

## F10 Test hooks
- Test 1 (Mix-shift illusion): Site-wide CVR fell from 2.4% to 1.6% after a new YouTube/display campaign doubled top-of-funnel sessions while search CVR held steady at 3.1%. Verify Field 3 and Field 4 catch the denominator expansion and prevent an unnecessary LP redesign.
- Test 2 (Broken CRM sync): The web analytics platform shows 180 form submits but CRM shows 92 MQLs (49% gap) after a form-domain migration. Verify Field 6 returns `UNTRUSTED - INSTRUMENTATION FIX REQUIRED BEFORE DIAGNOSIS`.
- Test 3 (Low-volume B2B step): Enterprise LP gets 300 visits/week at 2.0% CVR (6 leads/week) and team wants to A/B test a 15% relative lift. Verify Field 5 flags `UNDERPOWERED FOR A/B TEST` and prohibits a noisy split test.

## F11 No leakage
Never expose `this skill`, `[SUPPLIED]`, `[PUBLIC]`, `[Local]`, `HOLD`, `CI1-CI7`, or internal workflow jargon on any delivered sheet or visual card.

## F12 Custody
Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized when adding or renaming skills.

## Procedure
1. Gather funnel exports, event definitions, CRM/order totals, and recent release notes from `corporate-marketing-intake` or the requester.
2. Map every step's system of record, trigger, numerator, and denominator in Field 1.
3. Audit all six tracking failure modes in Field 2 and channel/attribution comparability in Field 3.
4. Run the denominator drift and cross-system reconciliation check in Field 4.
5. Calculate sample size, required duration, and A/B power status for the candidate step in Field 5.
6. Issue the Field 6 trust verdict and routing handoff, run F4 self-check (CI1 to CI7), and deliver the dual-mode terminal output (copy-pasteable Japanese Markdown summary by default; optional visually verified PNG card when requested in a rendering-capable runtime).

## Elements
- Six-mode tracking and instrumentation integrity checklist.
- Denominator-drift and cross-system (>10% variance) reconciliation gate.
- Two-proportion statistical power and A/B feasibility calculator gate.
- Three-state trust verdict (`TRUSTED`, `PROVISIONAL`, `UNTRUSTED`).

## Changelog
- v1.0.3 (2026-12-28): Batch A Round 2 `BA-R2-001`: under the `UNTRUSTED` verdict, append a bannered Provisional Bottleneck Hypothesis Preview alongside the tracking-fix ticket list and re-audit date (Field 6), mirrored in CI6. F1 header version synced to frontmatter. Replaced the vendor name in the Dual-Mode default line with a generic chat reference (`BA-R2-003`).
- v1.0.2 (2026-12-28): Library V4 Patch Pack A: Dual-Mode Output (Markdown default + optional PNG) and analytics vendor scrub.
- v1.0.1 (2026-12-28): Slug fix from the C2 to C5 V3 dry-run: replaced the non-repository slug `ab-testing-and-experimentation` with the repository slug `ab-testing` in the scope statement and F5 exclusions. No other change.
- v1.0.0 (2026-12-28): Initial canonical release (`this skill`), built to close the Chain C3 funnel measurement-trust gap identified in the 2026-12-28 C2 to C6 meta-audit.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `funnel-measurement-trust-check` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
