---
name: social-feed-skepticism-simulator-ja
legacy_id: SK-SS-001
version: "1.1.0"
description: "Adversarial 4-persona Japanese X and Threads feed-skepticism simulator grounded in Kahneman cognitive bias/skepticism triggers, Cialdini persuasion backfire conditions, and Shankar & Husain failure-mode evals. Scores a 6-dimension 30-point rubric (>= 27/30, none < 4/5, >= 3/4 Try, 0 No) and screens Fatal Dunk Vectors before posting. Use before publishing Japanese X or Threads posts. Do not use for long-form Note articles (use output-quality-reader-simulator-ja)."
---

# Social Feed Skepticism Simulator (Japanese X and Threads)

## 1. Objective and Test (STAC)

- **Specific Objective:** Stress-test Japanese X and Threads drafts against realistic, cynical feed readers before posting so drafts with hollow hype, self-congratulatory tone, or Fatal Dunk Vectors are caught and rebuilt upstream rather than mocked or ignored in live feeds.
- **Testable Pass/Fail Gate:**
  1. **Score Floor:** Total >= 27/30 across 6 anchored dimensions (Scroll-Stop, Skepticism Resilience, Proof Credibility, Native Feed Fit, Low Friction, Action/Engagement `試す`), zero dimension < 4/5.
  2. **Persona Floor:** >= 3 of 4 adversarial personas verdict `試す`, and 0 verdict `試さない`.
  3. **Zero Fatal Dunk Vectors:** Zero unresolved vulnerabilities to quote-tweet debunking (unbacked claims, contradiction with platform norms, fake urgency, or condescending lecturing).
  4. **Refusal condition:** Hold if draft text or target platform (X vs Threads) is missing; fail immediately if any Fatal Dunk Vector is present or if scores lack quoted text evidence.

## 2. Field-Proven Frameworks (Primary Sources)

1. **System 1 Feed Triage and Skepticism Triggers**
   - **Primary Source:** Daniel Kahneman, *Thinking, Fast and Slow* (Farrar, Straus and Giroux, 2011).
   - **Application:** Thumb-scrollers dismiss generic abstractions in under 1 second via System 1, while experienced corporate peers trigger System 2 skepticism whenever a post makes sweeping claims without observable bounds.
2. **Persuasion Principles and Backfire Conditions**
   - **Primary Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion* (Harper Business, 1984; rev. ed. 2021).
   - **Application:** Manufactured scarcity, unearned authority, and forced social proof trigger psychological reactance ("ad/grifter smell") in Japanese B2B feeds. Authentic authority comes from transparent methods and bounded proof.
3. **Adversarial Failure-Mode Evals**
   - **Primary Source:** Shreya Shankar and Hamel Husain, *Evals for AI Engineers* (O'Reilly Media, 2025).
   - **Application:** Test explicitly for high-severity failure modes (Fatal Dunk Vectors) with binary pass/fail gates and quoted evidence rather than averaging away fatal flaws.
4. **When Not to Use:** Do not use for long-form Note articles (`output-quality-reader-simulator-ja`) or landing pages (`web-page-ux-and-trust-simulator-ja`).

## 3. Input and Output Contract

### Required Inputs
- **Draft Japanese X post, X thread, or Threads post.**
- **Target platform (X or Threads) and locked Perception Flow Model / CTA objective** (mark as inferred if obvious; hold if ambiguous).
- **Missing-Input Rule:** If draft text is missing, emit `HOLD`.

### Required Output Contract
1. **Fatal Dunk Vector Audit:** Explicit list of quote-tweet attack vectors (zero unresolved allowed for PASS).
2. **6-Dimension 30-Point Scorecard (with Quotes):** Anchored to the post's locked objective.
3. **4 Adversarial Persona Verdicts:** (1) Cynical X Quote-Tweeter, (2) Morning-Commute Thumb-Scroller, (3) Senior Brand/Strategy Skeptic, (4) Threads-Native Conversational Peer, each with `試す / 保留 / 試さない` and quoted reaction.
4. **Mechanical Check:** Validate via `skills/output-quality-reader-simulator-ja/scripts/check_reader_scorecard.py --mode 30pt`.

## 4. Execution Steps

1. **Lock Platform & Objective:** Confirm X vs Threads and intended reader reaction.
2. **Hunt Fatal Dunk Vectors First:** Attack the draft as a cynical peer looking for over-claims, AI slop, or lecturing tone.
3. **Score 6 Dimensions & 4 Personas with Quotes:** Apply the hard pass bars and run `check_reader_scorecard.py --mode 30pt`.
4. **Route Failures Upstream:** On FAIL, identify which drafting skill/rule allowed the flaw (do not patch blindly).

## 5. Quality Checks and Refusal Conditions

- **Fatal-Dunk Gate:** Any unresolved Fatal Dunk Vector forces immediate FAIL regardless of total score.
- **Evidence Gate:** Every score must quote the exact phrase that earned or lost points.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 12/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Kahneman (2011), Cialdini (1984/2021), and Shankar & Husain (2025). Added mechanical scorecard checker integration and `evals/social-feed-skepticism-simulator-ja/cases.yaml`.
