---
name: cta-achievement-reader-test
version: "1.1.0"
description: "Test a finished deliverable with 10 skeptical target readers and record a binary yes/no on whether each would take the locked Target CTA right now, grounded in BJ Fogg Behavior Model (B=MAP), Cialdini Commitment/Friction principles, and Shankar & Husain binary pass/fail evals. Pass requires >= 9 of 10. Maps friction to upstream gaps and holds if reader or CTA is missing. Use after drafting, before release. Do not use before a draft exists."
---

# CTA Achievement Reader Test (10-Persona Binary Conversion Gate)

## 1. Objective and Test (STAC)

- **Specific Objective:** Measure whether a finished deliverable actually moves skeptical target readers to take the locked Target CTA right now, passing only when at least 9 of 10 simulated skeptical readers answer `YES` with concrete quoted evidence from the draft.
- **Testable Pass/Fail Gate:**
  1. **Binary 9/10 Floor:** >= 9 of 10 skeptical target readers record `YES` (would take the locked CTA right now); <= 8/10 is an automatic `FAIL`.
  2. **Honest Evidence Rule:** Every `YES` must quote the specific line/proof in the draft that overcame hesitation (restating the invitation alone does NOT count as `YES`); every `NO` must map to the exact Fogg B=MAP failure (Motivation, Ability/Friction, or Prompt).
  3. **Upstream Routing:** On `FAIL`, map the root friction to the responsible upstream skill/stage and require a fresh re-test after rebuild.
  4. **Refusal condition:** **HOLD** immediately if the target reader profile or the locked Target CTA is missing; fail mechanically via `skills/output-quality-reader-simulator-ja/scripts/check_reader_scorecard.py --mode cta-10`.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Fogg Behavior Model (B = MAP)**
   - **Primary Source:** BJ Fogg, *Tiny Habits: The Small Changes That Change Everything* (Houghton Mifflin Harcourt, 2019) and Fogg Behavior Model (Stanford Persuasive Technology Lab, 2009).
   - **Application:** Action happens only when Motivation, Ability (low friction), and a clear Prompt converge simultaneously. Diagnose every `NO` verdict by which of M, A, or P failed.
2. **Commitment, Consistency, and Friction Reduction**
   - **Primary Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion* (Harper Business, 1984; rev. ed. 2021).
   - **Application:** Asking for a large commitment before earning trust triggers resistance. Small, concrete, reversible first steps convert skeptical corporate readers.
3. **Binary Pass/Fail Evals over Fuzzy Averages**
   - **Primary Source:** Shreya Shankar and Hamel Husain, *Evals for AI Engineers: Systematically Measuring and Improving AI Applications* (O'Reilly Media, 2025).
   - **Application:** Binary yes/no judgments with explicit failure taxonomies eliminate middle-of-the-road rubric hedging and surface actionable upstream defects.
4. **When Not to Use:** Do not use before a finished draft exists, or when the Target CTA has not been locked.

## 3. Input and Output Contract

### Required Inputs
- **Finished deliverable** (post, article, landing page, email, or slide deck).
- **Target reader profile (required)** and **Locked Target CTA (required)**.
- **Missing-Input Rule:** If either target reader or locked Target CTA is missing, **HOLD** and refuse to run the test.

### Required Output Contract
1. **Locked Test Header:** Target Reader, Locked CTA, Pass Bar (`>= 9/10 YES`).
2. **10-Persona Binary Table:** Persona #1 to #10 (distinct skeptical roles/objections), `YES` or `NO`, Quoted Draft Trigger (for YES) or Fogg M/A/P Friction Tag (for NO).
3. **Verdict & Upstream Root-Cause Map:** `PASS (>= 9/10)` or `FAIL (<= 8/10)` + exact upstream skill/stage to fix before fresh re-test.
4. **Mechanical Check:** Validate via `skills/output-quality-reader-simulator-ja/scripts/check_reader_scorecard.py --mode cta-10`.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Gate Required Inputs:** Confirm deliverable, target reader, and locked Target CTA exist; else HOLD.
2. **Run 10 Distinct Skeptical Readers:** Evaluate each independently on whether they take the CTA *right now*.
3. **Enforce Honesty Rule:** Reject any `YES` whose only evidence is repeating the CTA prompt without a motivating reason or proof.
4. **Validate Mechanically:** Run `check_reader_scorecard.py --mode cta-10` and map any `NO` cluster to its upstream skill.

## 5. Quality Checks and Refusal Conditions

- **Invitation-Only Refusal:** A reader saying "it asked me to click so I might click" is scored `NO`, not `YES`.
- **Missing-CTA Hold:** Never guess a CTA if the prompt omits it; HOLD.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 16/30 (zero primary framework citations and zero evals). Grounded in Fogg (2009/2019), Cialdini (1984/2021), and Shankar & Husain (2025). Added mechanical 10-persona validator integration and `evals/cta-achievement-reader-test/cases.yaml`.
