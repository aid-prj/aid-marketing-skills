---
name: output-quality-reader-simulator-ja
legacy_id: SK-RS-001
version: "1.1.0"
description: "Score Japanese Note articles, explainers, X posts, and visual explainers with 4 simulated Japanese corporate marketer personas on mobile, grounded in Shankar & Husain evidence-anchored evals, Kahneman System 1/2 triage, and NN/g credibility heuristics. Enforces >= 27/30 (target 30/30), none < 4/5, >= 3/4 Try, 0 No, and quoted evidence per dimension. Use before publishing Japanese content. Do not use for slide decks (use slide-quality-review-simulator-ja)."
---

# Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証)

## 1. Objective and Test (STAC)

- **Specific Objective:** Evaluate Japanese marketing content from the perspective of 4 busy Japanese in-house corporate marketers reading on mobile, anchored strictly to the deliverable's locked objective (Perception Flow Model stage + Target CTA), so only outputs scoring >= 27/30 (target 30/30) with zero red flags ship.
- **Testable Pass/Fail Gate:**
  1. **Objective-Anchored Scoring:** Every dimension is judged against the deliverable's stated (or explicitly marked inferred) Perception Flow Model stage and Target CTA, never generic craft.
  2. **Hard Pass Floor:** Total >= 27/30 across R1 Opening Hook, R2 Empathy/Relevance, R3 Credibility/Proof, R4 Resolution/Clarity, R5 Low Friction, R6 Action Intent (`試す`); zero dimension < 4/5; >= 3 of 4 personas verdict `試す`; 0 verdict `試さない`; 0 red flags.
  3. **Quoted Evidence Rule (Shankar & Husain):** Every dimension score quotes exact text from the draft.
  4. **Refusal condition:** Hold if draft text is missing or objective is genuinely ambiguous; fail mechanically via `scripts/check_reader_scorecard.py --mode 30pt` if any floor or evidence requirement is violated.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Error Analysis and Evidence-Anchored Eval Rubrics**
   - **Primary Source:** Shreya Shankar and Hamel Husain, *Evals for AI Engineers: Systematically Measuring and Improving AI Applications* (O'Reilly Media, 2025).
   - **Application:** Lock anchored rubric levels before reading drafts, cite verbatim evidence for every score to prevent inflation, log shortfalls by dimension to a running score ledger, and fix upstream skills on repeated shortfalls.
2. **System 1 First-Impression vs System 2 Credibility Scrutiny**
   - **Primary Source:** Daniel Kahneman, *Thinking, Fast and Slow* (Farrar, Straus and Giroux, 2011).
   - **Application:** Mobile commuters decide in 3 seconds (R1/R2) whether to keep reading and then scrutinize claims for concrete proof (R3/R4) before committing to act (R5/R6).
3. **Web Readability and Credibility Heuristics**
   - **Primary Source:** Jakob Nielsen, *Designing Web Usability* (New Riders, 1999) and Nielsen Norman Group (NN/g) Credibility & Scannable Writing research.
   - **Application:** Penalize walls of text, vague corporate openings ("昨今、AIの活用が..."), and unsupported generalizations.
4. **When Not to Use:** Do not use for executive slide decks (`slide-quality-review-simulator-ja`) or pure binary 10-persona CTA tests (`cta-achievement-reader-test`).

## 3. Input and Output Contract

### Required Inputs
- **Full Japanese draft** (Note article, explainer, X post, or visual explainer).
- **Locked Objective (Perception Flow Model stage + Target CTA):** Infer and label `[Inferred]` if obvious from context; hold if genuinely ambiguous.
- **Missing-Input Rule:** If draft text is missing, return `HOLD`.

### Required Output Contract
1. **Objective Lock Banner:** Stated or `[Inferred]` Perception Flow Model stage + Target CTA.
2. **6-Dimension 30-Point Scorecard (R1 to R6):** Score (1 to 5), Quoted Draft Evidence, and Gap Analysis per dimension.
3. **4-Persona Verdict Table:** 4 corporate marketer personas with `試す / 保留 / 試さない` + quoted reaction.
4. **Mechanical Check & Before-to-After Fixes:** Output from `scripts/check_reader_scorecard.py --mode 30pt` plus concrete rewrite guidance (and upstream skill root cause if FAIL).
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Lock Objective Before Scoring:** State or infer the Perception Flow Model stage and Target CTA.
2. **Simulate 4 Mobile Corporate Marketers:** Read strictly as busy commuters; zero score inflation.
3. **Score R1 to R6 with Verbatim Quotes:** Validate arithmetically and against all pass floors with `scripts/check_reader_scorecard.py --mode 30pt`.
4. **Log Shortfalls & Route Fixes:** Record any dimension < 5/5 for the score ledger and trigger upstream rebuild on FAIL.

## 5. Quality Checks and Refusal Conditions

- **Zero-Inflation Gate:** Scores without verbatim draft quotes fail mechanical validation.
- **Objective-Ambiguity Gate:** Hold if the deliverable's objective cannot be determined even by common sense.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 16/30 (missed Objective+Test header and had zero primary framework citations). Grounded in Shankar & Husain (2025), Kahneman (2011), and Nielsen Norman Group (1999). Added mechanical scorecard checker `scripts/check_reader_scorecard.py`, unit tests, and upgraded `evals/output-quality-reader-simulator-ja/cases.yaml`.
