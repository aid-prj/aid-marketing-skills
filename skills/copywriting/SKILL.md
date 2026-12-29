---
name: copywriting
legacy_id: FW-CN-009
version: "0.2.0"
description: "Write or improve conversion copy for web pages, ads, and product text unit by unit, grounded in Schwartz Market Awareness & Sophistication, Ogilvy Fact-Based Persuasion, Caples Tested Headlines, and Joanna Wiebe Voice-of-Customer conversion copywriting (preserving Corey Haines unit structure). Use when drafting or rewriting conversion copy. Do not use for line-level typo polish (use line-editing-ja) or structural essay edits (use structural-editing)."
---

# Copywriting (Conversion Copy Architecture)

## 1. Objective and Test (STAC)

- **Specific Objective:** Produce unit-by-unit conversion copy (hero headline, subhead, value proof, objection handling, CTA) matched to the reader's exact market awareness stage so a cold target buyer understands what the offer does, why it is credible, and what low-friction action to take next.
- **Testable Pass/Fail Gate:**
  1. Target reader's Schwartz Awareness Stage (1 to 5) and Market Sophistication Level (1 to 5) are diagnosed and locked **before** drafting a single line.
  2. Every hero claim is backed by verifiable Voice-of-Customer (VoC) language or concrete proof (zero unsubstantiated superlatives like "revolutionary", "best-in-class", or "guaranteed").
  3. At least 3 distinct Caples/Ogilvy headline candidates are produced, each naming the appeal tested, with one recommended winner tied to the objective.
  4. CTA states the concrete post-click value and low friction ("Get the 1-page checklist", not vague "Submit").
  5. **Refusal condition:** Refuse to draft copy with invented proof, testimonials, or metrics; hold if the offer, target buyer, or desired CTA is missing.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Five Stages of Market Awareness and Market Sophistication**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Never pitch product features to a Stage 2 Problem-Aware reader. Match lead type to awareness stage (Stage 2 leads with problem/friction; Stage 3 leads with mechanism; Stage 4 leads with proof/differentiation).
2. **Fact-Based Persuasion and Specifics over Adjectives**
   - **Primary Source:** David Ogilvy, *Ogilvy on Advertising* (Crown, 1983).
   - **Application:** "The consumer isn't a moron; she is your wife." Replace hollow adjectives with specific numbers, mechanisms, and honest boundaries.
3. **Tested Headline Appeals**
   - **Primary Source:** John Caples, *Tested Advertising Methods* (5th ed., rev. Fred E. Hahn, Prentice Hall, 1997).
   - **Application:** Structure headline options around proven split-run appeals: direct self-interest, specific news/evidence, bounded curiosity, or quick/easy relief.
4. **Voice-of-Customer (VoC) Conversion Copywriting & Unit Structure**
   - **Primary Sources:** Joanna Wiebe, Copyhackers Conversion Copywriting methodology (VoC mining before drafting); unit-by-unit workflow credit preserved from Corey Haines (*marketingskills* copywriting v2.4.1; see `NOTICE.md`).
5. **When Not to Use:** Do not use for typo/grammar proofreading of finished prose (use `line-editing-ja`) or brand-wide voice architecture (use `voice-system-builder`).

## 3. Input and Output Contract

### Required Inputs
- **Offer & mechanism:** What is being offered and how it actually works.
- **Target buyer & VoC phrases:** Real customer frustrations, objections, or desired outcomes (or mark `VoC not supplied; provisional`).
- **Target CTA & page/ad surface:** Exact next step the reader should take.
- **Missing-Input Rule:** If offer, buyer, or CTA is missing, stop and ask for those 3 items. Never invent testimonials, percentages, or customer logos.

### Required Output Contract
1. **Awareness & Sophistication Diagnosis:** Schwartz Stage (1 to 5), Sophistication Level (1 to 5), and required lead strategy.
2. **Evidence & Proof Inventory:** Verified claims vs gaps marked `[Proof Needed]`.
3. **Unit-by-Unit Copy Packet:** 3 Caples/Ogilvy headline options + pick, subhead, mechanism/proof block, top 2 objection handlers, and friction-reduced CTA button + microcopy.
4. **Supporting References:** See `NOTICE.md`, `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Diagnose Before Drafting:** Lock Schwartz awareness stage and market sophistication level.
2. **Audit Proof:** Separate supplied facts/VoC from unsupported claims; drop or flag unsupported claims.
3. **Draft Unit by Unit:** Write 3 distinct Caples headline angles, then subhead, proof block, objection handlers, and value-led CTA.
4. **Run Superlative & Clarity Strip:** Replace vague adjectives with concrete mechanisms and verify zero fabricated metrics.

## 5. Quality Checks and Refusal Conditions

- **Zero-Invention Gate:** Hard fail if any testimonial, percentage lift, or customer count is invented.
- **Awareness-Mismatch Gate:** Hard fail if a cold Stage 2 audience receives a Stage 5 brand-only slogan.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, lacked primary copywriting citations beyond unit structure, and had zero evals). Grounded in Schwartz (1966), Ogilvy (1983), Caples (1997), and Wiebe VoC methodology while preserving Corey Haines unit credit. Added `evals/copywriting/cases.yaml`.
