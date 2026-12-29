---
name: x-single-posts-je
legacy_id: SK-W08-JE
version: "0.2.0"
description: "Cut a Japanese source or Japanese thinking into single English X posts for a Japanese writer, with Japanese intent notes, back-translation accuracy checks, and weighted character verification grounded in Caples, Schwartz, and Cialdini. Use when the source or thinking is Japanese and the output is English X posts. Do not use for native English sources (use x-single-posts-en) or Japanese-language X posts (use x-long-form-article-ja)."
---

# X Single Posts (Japanese-Writer English Variant)

## 1. Objective and Test (STAC)

- **Specific Objective:** Turn a Japanese source argument into crisp, idiomatic single English X posts that preserve the writer's exact intent, pass a cold English reader's first-line scroll test, and fit X's 280 weighted character limit without translationese or claim drift.
- **Testable Pass/Fail Gate:**
  1. Every cut post is <= 280 weighted X characters (URL = 23, CJK/emoji = 2, ASCII = 1).
  2. Each post includes a Japanese intent line, the English post, a faithful Japanese back-translation, and a claim-fidelity check against the source.
  3. Opening line uses one named Caples appeal (self-interest, news, curiosity, or quick/easy relief) matched to the reader's Schwartz awareness stage.
  4. **Refusal condition:** Refuse to fabricate facts absent from the source, refuse English posts exceeding 280 weighted characters, and refuse if back-translation reveals meaning drift or softened/inflated claims.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Tested Headline and Opening Appeals**
   - **Primary Source:** John Caples, *Tested Advertising Methods* (5th ed., rev. Fred E. Hahn, Prentice Hall, 1997).
   - **Application:** The first line of a single X post performs the exact job of a print headline. Open with concrete reader self-interest, specific news/evidence, or bounded curiosity rather than abstract Japanese-style throat-clearing ("Today I want to think about...").
2. **Five Stages of Market Awareness**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Cold English timeline readers do not share the Japanese writer's internal context. Match the opening to Stage 2 (Problem Aware) or Stage 3 (Solution Aware) by naming the concrete problem before the method.
3. **Credibility and Specific Proof**
   - **Primary Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion* (Harper Business, 1984; rev. ed. 2021); David Ogilvy, *Ogilvy on Advertising* (Crown, 1983).
   - **Application:** Specific observed numbers and bounded conditions persuade skeptical feed readers; vague adjectives ("amazing", "revolutionary") trigger instant dismissal.
4. **When Not to Use:** Do not use for native English source material (use `x-single-posts-en`), multi-post threads, or Japanese-language X posts.

## 3. Input and Output Contract

### Required Inputs
- **Japanese source text or structured Japanese intent note** (must contain at least one verifiable claim, observation, or takeaway).
- **Target English reader profile** (role and awareness stage 1 to 5).
- **Optional:** Link to include (counted as 23 weighted chars), banned words, voice constraints.
- **Missing-Input Rule:** If no source text or Japanese intent is supplied, stop and ask for the source. Never invent claims or statistics.

### Required Output Contract (5 Fields per Post)
1. **Japanese Intent (日本語の意図):** One sentence stating the exact point and desired reader reaction.
2. **Cutting Form & Framework Tag:** One of 4 forms (Single Claim + Proof, Contrast/Myth-Bust, Concrete Checklist, Question + Evidence) + Caples appeal + Schwartz stage.
3. **English X Post:** Ready-to-post English copy, strictly <= 280 weighted characters, zero Japanese-to-English literal stiffness.
4. **Back-Translation & Drift Check (逆翻訳と意図一致確認):** Literal Japanese back-translation plus PASS/FAIL comparison against Field 1 and source claims.
5. **Weighted Character & Hygiene Check:** Exact weighted count (<= 280), URL count (23 each), zero invented claims, zero em dashes.

## 4. Execution Steps

1. **Extract One Atomic Claim:** Pick one self-contained claim and its supporting evidence from the Japanese source. Do not cram three topics into one post.
2. **Invert Japanese Preamble:** Move the conclusion and reader benefit to line 1 (Caples self-interest / news appeal); cut polite warm-up lines.
3. **Draft Idiomatic English:** Write short, active sentences (10 to 16 words). Preserve exact scope qualifiers ("in 3 client tests", not "always").
4. **Run Back-Translation Gate:** Translate the English draft back into plain Japanese. If nuance, certainty, or scope drifted from the source, rewrite until aligned.
5. **Verify Mechanical Count:** Run `skills/social-hook-test/scripts/check_social_packet.py` to confirm weighted length <= 280 and zero hygiene violations.

## 5. Quality Checks and Refusal Conditions

- **Weighted Length Gate:** Hard fail if weighted characters > 280.
- **Claim Fidelity Gate:** Hard fail if English copy adds numbers, universal claims, or causal promises absent from the Japanese source.
- **Back-Translation Gate:** Hard fail if back-translation omits a key qualifier or shifts the target reader.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 12/30 (missed Objective+Test gate, relied only on internal drafting notes with no primary framework citations, and had zero evals). Grounded in Caples (1997), Schwartz (1966), Ogilvy (1983), and Cialdini (1984/2021). Added objective-first contract, mechanical checker integration, and `evals/x-single-posts-je/cases.yaml`.
