---
name: tagline
legacy_id: SK-TAGLINE
description: "Derive and test a brand tagline directly from a completed Brand Holotype Model and Perception Flow benefit proposal, stating the positive benefit in the customer's voice ('I can ___'). Use at Stage 3 of the Brand-to-Copy Chain after Perception Flow."
version: "0.1.4"
---

# SKILL: SK-TAGLINE Brand Tagline Derivation (タグライン設計) v0.1.4

## Inputs / Outputs / Failure behaviour

**Inputs**
- A completed Brand Holotype Model and the Perception Flow benefit proposal.
- The customer's voice benefit, stated as "I can ___".

**Outputs**
- Five to eight tagline readings, then a lead challenger and two runners-up, with the craft screen result.

**Failure behaviour**
- If the Brand Holotype Model or the benefit proposal is missing, stop. Do not invent the benefit.
- A line that fails the non-tagline filter is dropped before selection.
- A previously locked tagline is not reused until it is re-checked against the current strategy.

## F5 Step-by-step derivation procedure

Execute all six steps in order. Record working analysis in the **Working Record**; keep the **Delivered Sheet** completely clean (see F8).

### Step 1: Extract the Upstream Anchor
From the completed Brand Holotype Model and Perception Flow sheets, extract and record in the Working Record:
- Brand name and category
- Target customer (in plain human terms, never internal segment codes)
- Perception Flow Frame (strategy, purpose, target)
- Initial perception shift: State 1 (current perception) -> Stimulus 1 (知覚刺激 ①) -> State 2 (new perception)
- Brand boundaries / forbidden claims (what public copy must never say)
- Existing Incumbent tagline (if any; state "None" if greenfield)

### Step 2: Lock the Customer-Voice Benefit Statement ("I can ___")
Translate the Perception Flow benefit proposal into **one** positive, plain-language sentence in the customer's voice:
- Form: `"I can [concrete outcome/capability]."` (JP: `「私は［具体的な結果・能力］ができる。」`)
- Check:
  - Is it 100% positive (no complaint, no pain, no negation of a problem)?
  - Is it in the customer's voice (not the company's brag)?
  - Does it stay strictly within Brand Holotype Model boundaries?
- If the upstream proposal contains several benefits, keep only the core promise in this sentence. Write the other benefits in the Working Record as supporting ideas for the bio or sub-line. A locked owner benefit sentence that contains several benefits is also split this way before drafting, and the split is recorded for the owner.
- If the owner has already locked the exact `"I can ___"` benefit sentence, use that exact sentence verbatim as the anchor.

### Step 3: Filter Out Non-Taglines Before Drafting
Explicitly separate any upstream Stimulus 1 phrasing that is **problem-raising** (marketing copy) from the **positive benefit** it implies:
- Log any problem-raising phrases in the Working Record as *"Marketing copy (not tagline)"* so they are preserved for campaign use without contaminating the tagline candidates.

### Step 4: Derive 5 to 8 Focused Tagline Readings
Read 5 to 8 distinct tagline candidates directly off the locked `"I can ___"` benefit statement. Vary the **rhetorical compression** (not the underlying benefit):
- **Direct Capability:** States plainly what the customer can now do.
- **Concrete Outcome:** Names the specific positive state the customer reaches.
- **Action / Imperative:** Invites the customer into the new capability with a positive verb.
- **Contrast-Free Rhythm / Parallel:** Uses clean cadence (especially in Japanese). If the line has two halves, both express the same single promise (never problem-vs-solution, and never two different benefits joined by a comma).
- **Ultra-Compressed Essence:** Shortest possible form (2 to 4 words EN / 8 to 14 chars JP) that still carries the one core promise cold.

Hard drafting constraints:
- Respect every Brand Holotype Model exclusion (forbidden words, unprovable claims, internal audience labels).
- Zero internal jargon, zero strategy-speak, zero platitudes/superlatives ("best", "innovative", "next-gen", "revolutionary").
- Zero em dashes (U+2014 or U+2015).

### Step 5: Run the Craft & Doctrine Screen (F6)
Score every candidate (and the Incumbent, if present, judged honestly on the same grid) against all seven tests in F6. Eliminate any candidate that fails a hard gate (Positive Benefit, Customer Voice, Holotype Boundary, Cold-Read Clarity, One Idea per Line).

### Step 6: Select the Lead Challenger and Top 2 Runners-Up
Select:
- **1 Lead Challenger** (the strongest single reading of the `"I can ___"` benefit)
- **Up to 2 Distinct Alternatives** (different rhythm or angle, still passing every hard gate)
- If an Incumbent exists, present the **Challenger vs. Incumbent** comparison plainly, noting that the Incumbent stands until independent verification confirms the Challenger wins.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 Chain contract and required upstream inputs; F4 Governing doctrine (non-negotiable overrides); F6 Craft criteria and verification tests (JP and EN); F7 Delivered output specification (Tagline Derivation & Challenger Sheet); F8 Working record vs. delivered output (five-condition compliance); F9 Incumbent protection and challenger gate; F10 Exclusions and routing; F11 No-leakage and hygiene gate.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: F12 Changelog.
