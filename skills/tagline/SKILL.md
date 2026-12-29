---
name: tagline
legacy_id: SK-TAGLINE
description: "Derive and test a brand tagline directly from a completed Brand Holotype Model and Perception Flow benefit proposal, stating the positive benefit in the customer's voice ('I can ___'). Use at Stage 3 of the Brand-to-Copy Chain after Perception Flow."
version: "0.1.5"
---

# SKILL: SK-TAGLINE Brand Tagline Derivation (タグライン設計) v0.1.4

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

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
  - "I can" stands for the benefit as the customer would say it. When the upstream benefit is something the customer has, feels, enjoys or can count on, or when the customer is a group or a company, complete the sentence so that it says that benefit truly; do not turn it into a skill or task the customer never wanted.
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
