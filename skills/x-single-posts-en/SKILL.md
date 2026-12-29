---
name: x-single-posts-en
legacy_id: SK-W08-EN
version: "0.2.0"
description: "Cut a finished English piece into single X posts for native English readers, with Caples/Ogilvy opening craft, claim-fidelity checks, and weighted character verification. Use for an English source targeting English readers. Do not use for a Japanese source or Japanese writer (use x-single-posts-je) or Japanese long-form X Articles (use x-long-form-article-ja)."
---

# X Single Posts (Native English)

## 1. Objective and Test (STAC)

- **Specific Objective:** Cut a finished English source piece into standalone single X posts that stop a busy native English reader in the feed, faithfully represent the source's evidence, and stay strictly within X's 280 weighted character limit.
- **Testable Pass/Fail Gate:**
  1. Every post is <= 280 weighted X characters (URL = 23, emoji/wide char = 2, ASCII = 1).
  2. Every post stands alone without requiring the reader to click a link to understand the core claim.
  3. Line 1 applies a named Caples/Ogilvy appeal (specific benefit, concrete number, counter-intuitive fact, or bounded curiosity) matched to Schwartz Awareness Stages 2 to 3.
  4. Every factual claim maps verbatim or accurately to a cited line in the source piece.
  5. **Refusal condition:** Refuse any post over 280 weighted chars, any clickbait teaser with zero standalone value, or any claim not supported by the supplied source.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Tested Headline Appeals**
   - **Primary Source:** John Caples, *Tested Advertising Methods* (5th ed., rev. Fred E. Hahn, Prentice Hall, 1997).
   - **Application:** Caples's split-run tests proved that headlines promising specific reader self-interest, genuine news, or concrete evidence outperform clever puns and vague abstractions.
2. **Fact-Based Copywriting and the 5x Headline Rule**
   - **Primary Source:** David Ogilvy, *Ogilvy on Advertising* (Crown, 1983).
   - **Application:** Five times as many people read the headline as the body copy; on X, line 1 is the headline. Replace superlatives with specific facts, numbers, and mechanisms.
3. **Market Awareness Matching**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Match the opening to the reader's awareness level (typically Stage 2 Problem Aware on an open feed) so the reader recognizes their own problem before seeing the thesis.
4. **When Not to Use:** Do not use for Japanese-source or cross-language drafting (use `x-single-posts-je`), long-form X Articles, or multi-post threads.

## 3. Input and Output Contract

### Required Inputs
- **Finished English source piece** (article, memo, transcript, or research note).
- **Target reader role and awareness stage** (defaults to Stage 2 Problem Aware if unspecified, marked as inferred).
- **Optional:** Target number of cuts (default 3), URL to attach (counted as 23 weighted chars).
- **Missing-Input Rule:** If no source text is provided, stop and request the source. Never invent statistics, quotes, or case outcomes.

### Required Output Contract (6 Fields per Post)
1. **Cut ID & Cutting Form:** One of 4 forms (Core Thesis + Proof, Counter-Intuitive Finding, Actionable Step, Specific Mistake & Fix).
2. **Framework Anchor:** Named Caples/Ogilvy appeal + Schwartz stage.
3. **Source Evidence Anchor:** Exact quote or fact from the source supporting the post.
4. **English X Post:** Standalone copy, <= 280 weighted characters, zero clickbait tease-only lines.
5. **Weighted Character Count:** Exact ASCII + URL (23) + emoji/wide (2) breakdown (PASS <= 280).
6. **Claim Fidelity Verdict:** PASS/FAIL confirming no over-claiming beyond the source's scope.

## 4. Execution Steps

1. **Mine Atomic Evidence:** Extract 3 to 5 distinct facts, contrasts, or actionable lessons from the English source.
2. **Draft Line 1 as a Tested Headline:** Write a concrete, specific opening line using Caples/Ogilvy rules; delete filler openers ("Hot take:", "Unpopular opinion:", "Thread:").
3. **Deliver Standalone Value:** Ensure lines 2 to 4 deliver the mechanism or proof so the post is valuable even if the reader never clicks.
4. **Audit Scope and Numbers:** Cross-check every number, timeframe, and qualifier against the source.
5. **Verify Mechanical Count:** Run `skills/social-hook-test/scripts/check_social_packet.py` to verify weighted length <= 280 and zero hygiene issues.

## 5. Quality Checks and Refusal Conditions

- **Weighted Length Gate:** Hard fail if weighted count > 280.
- **Standalone Value Gate:** Hard fail if the post only teases ("Read my new post to find out why!").
- **Source Fidelity Gate:** Hard fail if any claim exceeds the source evidence.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, relied only on internal drafting plan notes without primary citations, and lacked evals). Grounded in Caples (1997), Ogilvy (1983), and Schwartz (1966). Added explicit I/O refusal contract, mechanical checker integration, and `evals/x-single-posts-en/cases.yaml`.
