---
name: social-hook-test
legacy_id: SK-S07
version: "0.2.0"
description: "Design and report a clean single-variable A/B hook test for two openings of the same social post on one platform, with a pre-registered metric, raw sample counts, and honest verdicts grounded in Caples, Ogilvy, and Kahneman. Use when testing which first line earns more attention. Do not use for multi-variable campaign experiments or statistical power design (use sequential-testing-msprt or small-n-measurement)."
---

# Hook Testing on Social

## 1. Objective and Test (STAC)

- **Specific Objective:** Compare two openings (Hook A vs Hook B) for the exact same social post on one platform by locking one primary observable metric before publishing and reporting raw counts honestly without over-claiming statistical certainty.
- **Testable Pass/Fail Gate:**
  1. Exactly **one** variable changes between Variant A and Variant B (the opening hook); body copy, visual, CTA, and platform remain identical.
  2. Primary observable metric (e.g., detail expands per impression, replies per 1,000 impressions) and observation window are locked **before** publishing.
  3. Each hook states its tested appeal hypothesis (Caples appeal + Kahneman System 1 salience trigger).
  4. Result report states raw numerator/denominator counts, exact window, and marks small-sample outcomes (`n < 30` events per variant) as `directional only / inconclusive`.
  5. **Refusal condition:** Refuse to run or score a test if the metric was chosen after seeing results (post-hoc HARKing), if body/visual/CTA also changed (confounded test), or if a verdict claims statistical significance on tiny counts without raw numbers.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Controlled Split-Run Headline Testing**
   - **Primary Source:** John Caples, *Tested Advertising Methods* (5th ed., rev. Fred E. Hahn, Prentice Hall, 1997).
   - **Application:** Caples established the discipline of testing one headline appeal at a time (Self-Interest, News, Curiosity, Quick Relief) while holding body copy and offer constant so any lift is attributable to the opening.
2. **The 5x Headline Readership Rule**
   - **Primary Source:** David Ogilvy, *Ogilvy on Advertising* (Crown, 1983).
   - **Application:** Because five times as many readers read the opening line as the body, testing the hook yields the highest leverage per effort in social copywriting.
3. **System 1 Cognitive Ease and Small-Sample Law**
   - **Primary Source:** Daniel Kahneman, *Thinking, Fast and Slow* (Farrar, Straus and Giroux, 2011).
   - **Application:** Feed scrolling is a fast System 1 triage: concrete, high-salience openings earn attention, while dense abstractions get skipped. Crucially, Kahneman's "Law of Small Numbers" warns against declaring winners from tiny, noisy samples; this skill enforces raw-count reporting and directional-only caps on small n.
4. **When Not to Use:** Do not use for formal powered RCTs, multi-arm experiments, or cross-platform comparisons (use `sequential-testing-msprt` or `small-n-measurement`).

## 3. Input and Output Contract

### Required Inputs
- **Locked body copy, visual/asset, CTA, and single platform** (identical across A and B).
- **Two candidate hooks (Hook A and Hook B)** with a stated hypothesis for why each should win.
- **Pre-registered primary metric and fixed time window** (locked before posting).
- **For post-run verdicts:** Raw impressions and raw primary-metric counts for both variants, with collection timestamps.
- **Missing-Input Rule:** If the primary metric is missing or chosen post-hoc, stop and refuse the verdict.

### Required Output Contract (7 Fields)
1. **Test Scope & Single-Variable Lock:** Platform, locked body/CTA hash or summary, and confirmation that ONLY the opening hook differs.
2. **Variant A vs Variant B Hypotheses:** Exact opening text, Caples appeal type, and Kahneman System 1 mechanism.
3. **Pre-Registered Metric & Window:** Exact numerator/denominator metric and fixed window locked prior to run.
4. **Mechanical Pre-Flight Check:** Pass/fail from `scripts/check_social_packet.py` confirming single-variable isolation, pre-registered metric, and weighted length <= 280 (if X).
5. **Raw Counts Table:** Impressions, raw events, and rate for A and B with timestamps and source.
6. **Honest Verdict:** `Winner (Directional)`, `Inconclusive (Small Sample)`, or `Clear Signal`, never exceeding what the raw counts support.
7. **Transferable Lesson (Bounded):** One plain-language takeaway scoped to the tested platform and audience, ready for the weekly review loop.

## 4. Execution Steps

1. **Lock the Control:** Freeze body copy, visual, CTA, and platform first.
2. **Draft Contrastive Hooks:** Write Hook A and Hook B using two genuinely distinct Caples appeals (not minor punctuation tweaks).
3. **Pre-Register Metric & Window:** Record the single primary metric and window before publishing either variant.
4. **Run Mechanical Pre-Flight:** Execute `python3 skills/social-hook-test/scripts/check_social_packet.py --mode hook-test <packet.json>`.
5. **Collect and Report Honestly:** After the fixed window closes, enter raw counts. If either variant has fewer than 30 primary-metric events, cap the verdict at `Inconclusive / Directional Only`.

## 5. Quality Checks and Refusal Conditions

- **Confounder Gate:** Hard fail if body, visual, or CTA differs between A and B.
- **Post-Hoc Metric Gate:** Hard fail if `metric_locked_before_run` is false or missing.
- **Small-Numbers Gate:** Hard fail if verdict claims "statistically proven" when events < 30 or raw counts are omitted.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, had zero primary framework citations, and zero evals/scripts). Grounded in Caples (1997), Ogilvy (1983), and Kahneman (2011). Added mechanical checker `scripts/check_social_packet.py`, unit tests in `tests/test_harden_x_social_content.py`, and `evals/social-hook-test/cases.yaml`.
