---
name: six-reader-decisions-check
legacy_id: SK-EX-READER-DECISIONS
version: "0.2.0"
description: "Audit a post or article against the 6 sequential micro-decisions a reader makes (Stop, Read Line 2, Recognize Self, Trust Proof, Grasp Mechanism, Take Action) and rewrite every failing link. Grounded in Schwartz Reader Progression, Kahneman System 1/2 Triage, and BJ Fogg Behavior Model (B=MAP). Use before publishing social posts or articles. Do not use for full 30-point multi-persona scoring (use output-quality-reader-simulator-ja)."
---

# Six Reader Decisions Check and Rewrite

## 1. Objective and Test (STAC)

- **Specific Objective:** Diagnose the exact micro-decision where a cold reader drops off between seeing a headline and taking the target action, and fix every broken link before publishing.
- **Testable Pass/Fail Gate:**
  1. All 6 sequential decisions are audited independently with quoted text evidence: (1) Stop scrolling, (2) Read line 2, (3) Recognize own situation, (4) Trust the claim/proof, (5) Grasp the concrete mechanism, (6) Take the low-friction next step.
  2. Each decision receives a binary `PASS` or `FAIL` with the exact line causing drop-off.
  3. Any `FAIL` produces a concrete Before -> After rewrite (or flags `[Proof Needed]` if evidence is missing).
  4. **Refusal condition:** Hold if no draft text is supplied; fail Decision 4 automatically if claims have zero observable proof; fail Decision 6 if the CTA demands high effort before trust is earned.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Sequential Reader Progression and Awareness Matching**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Persuasion is a chain of micro-commitments; skipping from cold awareness to a hard pitch breaks Decision 3 (Self-Recognition) and Decision 4 (Trust).
2. **System 1 Triage vs System 2 Scrutiny**
   - **Primary Source:** Daniel Kahneman, *Thinking, Fast and Slow* (Farrar, Straus and Giroux, 2011).
   - **Application:** Decisions 1 and 2 happen in fast System 1 (salience and cognitive ease); Decisions 4 and 5 trigger skeptical System 2 scrutiny (specific evidence, bounded conditions).
3. **Behavior Model (B = MAP: Motivation, Ability, Prompt)**
   - **Primary Source:** BJ Fogg, *Tiny Habits: The Small Changes That Change Everything* (Houghton Mifflin Harcourt, 2019) and Fogg Behavior Model (Stanford Persuasive Technology Lab, 2009).
   - **Application:** Decision 6 fails when Ability (friction) is too high for the reader's current Motivation. Shrink the first step to a 30-second concrete action.
4. **When Not to Use:** Do not use as a substitute for full 30-point multi-persona scoring (`output-quality-reader-simulator-ja`) or 10-persona binary CTA testing (`cta-achievement-reader-test`).

## 3. Input and Output Contract

### Required Inputs
- **Draft post or article text.**
- **Target reader and Target CTA** (mark as inferred if obvious; hold if genuinely ambiguous).
- **Missing-Input Rule:** If no draft text is supplied, stop and request the draft.

### Required Output Contract
1. **6-Decision Diagnostic Table:** Decision 1 to 6, Framework Anchor (Kahneman/Schwartz/Fogg), Quoted Draft Evidence, PASS/FAIL verdict.
2. **First Drop-Off Point:** Exact line where a busy reader leaves.
3. **Targeted Rewrites:** Concrete Before -> After fixes for every FAIL decision (never inventing fake proof).

## 4. Execution Steps

1. **Lock Reader & CTA:** Confirm who is reading and what action Decision 6 asks for.
2. **Audit Decisions 1 to 6 Sequentially:** Quote exact draft lines for each decision; mark FAIL at the first break.
3. **Rewrite Failing Links:** Fix cognitive ease (D1-2), self-recognition (D3), verifiable proof (D4-5), and Fogg friction (D6).

## 5. Quality Checks and Refusal Conditions

- **Quoted-Evidence Gate:** Every PASS/FAIL must quote the draft line that caused it.
- **No-Fake-Proof Gate:** Never invent statistics to fix a Decision 4 failure; tag `[Proof Needed]`.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 9/30 (draft status, missed Objective+Test gate, zero primary citations, and zero evals). Grounded in Schwartz (1966), Kahneman (2011), and Fogg (2009/2019). Added `evals/six-reader-decisions-check/cases.yaml`.
