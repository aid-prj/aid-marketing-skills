---
name: tagline
legacy_id: SK-TAGLINE
description: "Derive and test a brand tagline directly from a completed Brand Holotype Model and Perception Flow benefit proposal, stating the positive benefit in the customer's voice ('I can ___'). Use at Stage 3 of the Brand-to-Copy Chain after Perception Flow."
version: "0.1.4"
---

# SKILL: SK-TAGLINE Brand Tagline Derivation (タグライン設計) v0.1.4

## F1 Header block

- Skill ID: SK-TAGLINE
- Slug: `tagline`
- Skill name: Brand Tagline Derivation (タグライン設計)
- Chain position: **Stage 3 of the Brand-to-Copy Chain** (`brand-holotype` -> `perception-flow` -> `tagline / SK-TAGLINE`)
- Governing doctrine: Standing Tagline Doctrine (2026-12-27) + Marketing/Branding Doctrine (Market-ing = creating new markets by actualizing latent needs, mainly by issue raising; Branding = giving a name the meaning of a solution to create demand)
- Craft basis: Verified primary tagline and copywriting craft sources (see F2)
- Skill version: 0.1.4 (2026-12-29; one idea per line, generic framework names, generic Brand Voice / House Style input). Previous: 0.1.3 (2026-12-29; revalidation mode). Previous: 0.1.2 (2026-12-28). Previous: 0.1.1 (2026-12-28; chain record entry gate: the Perception Flow must have passed its named Step 9 reality check before Stage 3 consumes it). Previous: 0.1.0 (2026-12-27; initial researched build into the Brand-to-Copy Chain)
- Scope statement: This skill derives customer-facing brand tagline candidates strictly from completed upstream Brand Holotype Model and Perception Flow sheets, screens them against the positive-benefit doctrine and craft tests, and delivers a clean Tagline Derivation & Challenger Sheet. It does NOT invent taglines from a cold brief or standalone copy session, does NOT write campaign ad copy or post hooks, and does NOT automatically replace a locked incumbent tagline.

## F2 Source pin and evidence discipline

All craft rules in this skill rest on verified primary texts or verified sources held with the library. No unverified book PDF is quoted.

1. **Owner Governing Doctrine (2026-12-27, supersedes generic methods):** Positive benefit only (never state the problem); customer voice as `"I can ___"`; read off Perception Flow stimulus 1 / benefit proposal; strict 3-stage chain; challenger-vs-incumbent gate.
2. **Daisuke Otobe (音部大輔), *The Art of Marketing* (宣伝会議, 2021)** via held repo skills `brand-holotype` and `perception-flow`: Brand Holotype Model fixes brand identity; Perception Flow stimulus 1 supplies the benefit proposal from which surface marketing taglines are read off.
3. **Eric Swartz (The Byline Group / Tagline Guru)**, verified primary texts (*Wag the Tagline*, PDF pp. 36-37; *Nuts & Bolts*; *The 10 Biggest Tagline Mistakes*): no creative vacuum (tagline must align with core marketing message); compression under 7 to 8 words in English; positive, specific, conversational, believable, memorable; 10 failure modes (cliche, bland, too literal, imitative, off-brand, company-centric, somber, loose verbiage, unvetted, poor visibility).
4. **C. C. Hopkins, *Scientific Advertising* (1923, verified full-text PDF):** buyer's perspective over maker's perspective (Ch. 3); hailing the exact target audience rather than chasing cleverness (Ch. 5); specificity over platitudes and empty superlatives (Ch. 7).
5. **Kevin Lane Keller, *Brand Mantras* (1999)** via held repo skill `brand-mantra`: an internal Brand Mantra (3 to 5 words for staff) is not an external customer tagline.
6. **Rosser Reeves, *Reality in Advertising* (1961)** via held repo skill `unique-selling-proposition`: single concrete consumer benefit, differentiated from competitors, strong enough to pull customers.
7. **Marty Neumeier, *Zag* (2007)** via held repo skill `zag-only-test`: internal Trueline (onliness statement) is distinct from the external Tagline.
8. **David Ogilvy, *Ogilvy on Advertising* (1983)** via held repo skill `ogilvy-on-advertising-print`: promise a concrete benefit; clarity beats cleverness when they compete.

Note on Tagline Hierarchy: That framework remains on source hold in the library because the original author's full text is unheld. This skill does NOT import or reconstruct it.

## F3 Chain contract and required upstream inputs

This skill sits at **Stage 3** of the Brand-to-Copy Chain:

```
Stage 1: Brand Holotype Model (skills/brand-holotype/SKILL.md)
   |  locks who the brand is, target, benefit/value, personality, boundaries
   v
Stage 2: Perception Flow (skills/perception-flow/SKILL.md)
   |  locks the 8-stage perception shift and Stimulus 1 (知覚刺激 ①) / benefit proposal
   |  then runs its named Step 9 reality check (v0.2.12) and keeps the reality check record
   v
Stage 3: Brand Tagline Derivation (skills/tagline/SKILL.md, SK-TAGLINE)
      reads the customer-voice positive benefit ("I can ___") off Perception Flow
      and delivers a verified Tagline Derivation & Challenger Sheet
```

### Hard Entry Gate (Stop if Missing)

Before drafting a single line, verify that ALL required upstream inputs are present and completed:

1. **Completed Brand Holotype Model**: providing brand name, target, core benefit/value, purpose/vision/mission/values, personality, and explicit exclusions/boundaries (what the brand cannot or will not say).
2. **Completed Perception Flow**: providing the `frame` (brand, strategy, purpose, target), the initial perception shift (`states[0]` -> `states[1]`), and **Stimulus 1 (`stimuli[0]` / 知覚刺激 ①)** together with the underlying benefit proposal.
3. **Incumbent Tagline (if one exists)**: the exact line currently in use (if any), marked as **Incumbent** so every new output is explicitly framed as a **Challenger**.
4. **Reality check record of that Perception Flow** (added in v0.1.1): the record of the named Step 9 reality check of `perception-flow` (v0.2.12 or later), run after the flow was drafted and its sheet drawn. Read its stimulus ① short-form finding and its weakest seam before reading the benefit off stimulus ①.

**STOP RULE:** If either the Brand Holotype Model or the Perception Flow sheet is missing, incomplete, or unaligned, **STOP immediately**. If the Perception Flow has no reality check record from its named Step 9, **STOP immediately** and send the flow back to `perception-flow` Step 9 before any tagline work. Name the exact missing upstream artifact and direct the run back to Stage 1 (`brand-holotype`) or Stage 2 (`perception-flow`). Never improvise a tagline from a cold prompt or one-sentence brief.

## F4 Governing doctrine (non-negotiable overrides)

These five rules override any generic copywriting or tagline method:

1. **Benefit, Spun Positive:** The tagline MUST state the **benefit**, spun **positive**. It NEVER states the problem, pain, frustration, or negative current state. The reader understands the problem through the benefit.
2. **Customer's Voice ("I can ___"):** Anchor every candidate in a single plain-language customer-voice capability statement: `"I can ___"` (Japanese: `「自分で＿＿＿できる」` / `「＿＿＿できるようになる」`). The tagline is the compressed, memorable expression of that capability.
3. **Read Off Perception Flow, Never Invented in a Copy Session:** Every candidate MUST trace directly to the Perception Flow's benefit proposal (Stimulus 1 and the target's positive perception shift). Discard any line invented from clever wordplay or generic brainstorming that cannot trace back to the flow.
4. **Marketing Copy vs. Tagline Separation:**
   - A line that raises the problem or names the customer's frustration (for example: `「任せたはずの原稿を、また自分で書き直している。」`) is **marketing copy** (issue-raising / ad hook), **NOT a tagline**. Route such lines to ad/post copy, never to the tagline slot.
   - A tagline sits beside the brand name as a durable positive promise of what the customer can now do.
5. **Incumbent Protection (Challenger Rule):** Whenever an incumbent tagline stands, this skill's output is a **CHALLENGER**, never an automatic replacement. The incumbent stands until the challenger passes independent non-maker verification and owner approval.

### One idea per line: let the reader grasp one promise at a glance

- **Objective:** A cold reader beside the brand name should grasp one promise at a glance and be able to repeat it later.
- **Why it matters:** A tagline is read in a second, often on a phone or beside a logo. When it carries two promises, each one weakens the other, the line gets longer, and the reader remembers neither clearly. It also uses space that a profile bio needs for its next step.
- **Guiding principle:** Choose the single promise that is most central and most distinctive to the brand right now. The tagline carries that promise. A supporting benefit, a content edge, or an explanation of a word moves to the bio, the sub-line, or the article. Judge by what a cold reader perceives, not by punctuation: removing a comma does not merge two ideas, and a phrase that names the means and its result is still one idea only when the reader hears a single promise.
- **Derived execution:** Before drafting, separate the upstream benefit proposal into the core promise and the supporting ideas. Draft every candidate from the core promise only. Show each candidate cold and ask the reader to say, in their own words, what the brand promises; count the distinct promises they name. If most readers name more than one, return to the core promise and derive new lines from scratch rather than trimming the old ones. Pair the chosen line with one sub-line that carries the most useful supporting idea or clears up a likely misreading.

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

## F6 Craft criteria and verification tests (JP and EN)

Every candidate must pass all seven tests to reach the Delivered Sheet:

| # | Test | Hard Gate? | Pass Standard | Fail Example / Disqualifier |
| --- | --- | --- | --- | --- |
| 1 | **Positive Benefit Spin** | YES | States the positive benefit only; zero problem/pain framing. Reader infers the problem through the benefit. | Naming frustration, rewriting, wasted hours, or fear. |
| 2 | **Customer-Voice Anchor ("I can ___")** | YES | Directly expresses the locked `"I can ___"` capability from Perception Flow; not a company boast or mission slogan. | "We empower businesses with AI." (Maker-centric, Swartz Mistake #6). |
| 3 | **Holotype & Truth Alignment** | YES | 100% consistent with Brand Holotype Model boundaries; zero forbidden words, zero unprovable sales/outcome promises. | Claiming guaranteed revenue lift or naming internal-only target labels. |
| 4 | **Outsider Cold-Read Test** | YES | A stranger reading the line cold beside the brand name immediately understands what they can now do, with zero second sentence needed. | Clever pun or abstract metaphor that requires decoding (Hopkins Ch. 5; Ogilvy). |
| 5 | **Competitor-Swap & Specificity Test** | YES | Specific enough that swapping in a generic competitor's name feels wrong or weakens the line (Reeves; Neumeier; Hopkins Ch. 7). | "Quality you can trust." / "Your partner for growth." (Swartz Mistake #1/#2). |
| 6 | **Brevity, Cadence & Placement Test** | YES | **EN:** 3 to 7 words (max 8). **JP:** 10 to 20 characters (max 24). Reads cleanly aloud in one breath; fits beside the logo, hero header, and profile bio without shrinking. | Multi-clause committee sentence, awkward translationese, or tongue-twister. |
| 7 | **One Idea per Line** | YES | A cold reader can restate the line as one promise. Record how many distinct ideas each reader perceives. The supporting idea is placed in the bio or sub-line. | A line that promises two benefits, such as faster delivery and a lower price, even when the two are joined smoothly. |

## F7 Delivered output specification (Tagline Derivation & Challenger Sheet)

The **Delivered Sheet** is clean, outsider-readable, and carries finished values only. If rendered visually (HTML/PNG/Slide), apply the palette and typography supplied through the Brand Voice / House Style input slot (390px readability, no silent font shrinking).

### Required Sections of the Delivered Sheet

1. **Header:** Brand Name, Date, Deliverable Title (`Brand Tagline Derivation` / `タグライン提案`), and status label (`Challenger` if an incumbent exists, or `Initial Proposal` if greenfield).
2. **Anchored Customer Benefit:** The single positive `"I can ___"` benefit statement read off the Perception Flow.
3. **Lead Challenger (or Recommended Tagline):**
   - The line itself, shown beside the brand name (placement preview).
   - Character / word count (JP chars or EN words).
   - One plain sentence explaining the benefit it delivers to the customer.
   - The paired bio or sub-line, when a supporting idea needs a place, kept separate from the tagline.
4. **Alternative Readings (up to 2):**
   - Each shown beside the brand name, with length count and the distinct angle it offers.
5. **Incumbent Comparison (only when an Incumbent exists):**
   - Side-by-side display of **Incumbent** vs. **Lead Challenger** on: positive benefit clarity, customer voice, specificity, and spoken cadence.
   - Explicit statement: *The incumbent remains in force until the challenger passes independent review and owner approval.*
6. **Credit Line:** `Method: Brand-to-Copy Chain (Brand Holotype Model -> Perception Flow -> Tagline)`.

## F8 Working record vs. delivered output (five-condition compliance)

Every delivered sheet MUST satisfy all five standing deliverable conditions:

1. **No Internal Jargon:** Zero internal skill IDs, zero process/gate codes (`F3`, `F6`, `T4`), zero internal project/seat names on the delivered sheet. An outsider reading the sheet cold must understand every word.
2. **Faithful Structure:** Follow the locked section structure in F7; never improvise ad-hoc marketing decks or extra decorative bands.
3. **Typography & Palette Discipline:** If rendered visually, use the palette supplied through the Brand Voice / House Style input slot; respect minimum readable sizes and 390px legibility; never silently shrink overflowing text.
4. **No Disclaimers on the Delivered Sheet:** Zero `（案）`, `（仮説）`, `未確認`, `未判定`, `TBD`, `Not assessed`, or caveat footnotes on the delivered sheet. All uncertainty, rejected lines, and test scores live strictly in the **Working Record**.
5. **No Clutter:** Only the framework/derivation elements listed in F7 and the credit line. No legends explaining internal marks, no decorative badges, no filler commentary.

### Working Record (Separate Internal Artifact)
Keep in the Working Record (never on the Delivered Sheet):
- Exact upstream Brand Holotype Model and Perception Flow citations (version, date, alignment state)
- Problem-raising phrases separated out as marketing copy
- Full 5-to-8 candidate table with six-point F6 test pass/fail notes
- Rejected candidates and why they failed
- Any working assumptions or open owner questions

## F9 Incumbent protection and challenger gate

- When a brand already has a locked incumbent tagline, **never declare a new candidate the winner on your own**.
- Deliver the top candidate strictly as a **Challenger**.
- Non-maker verification (blind or structured outsider review against the F6 criteria, with the Incumbent included fairly) and explicit owner sign-off are required before any Challenger replaces an Incumbent.

### F9b Revalidation Mode: locked tagline after an upstream change

A locked tagline is not exempt from a later upstream change. Run this mode when Strategy, Mission, Manifesto, Brand Name, Target, Positioning, Brand Holotype Model, Perception Flow, or Brand Voice changes after the tagline was locked, or when a freshness check marks the locked tagline possibly stale, or when the tagline is listed as held.

1. Record dates. Write the date the tagline was locked and the date of the latest upstream change. If the lock date is earlier, the tagline is Revalidation Required.
2. Check the upstream sheets for freshness. The Brand Holotype Model and the Perception Flow used for the re-run must be dated on or after the latest upstream change. If either is older, missing, or not filled, or the Perception Flow reality check is not held, do not draft from the stale sheet. Record `HOLD: Research Required` for the formal chain result, name the missing or stale sheet, and continue only with a clearly labelled desk revalidation against the current upstream living docs.
3. Re-derive the customer-voice benefit ("I can ___") from the current upstream, not from the old one. Write the old benefit and the new benefit side by side and name what changed. If a newer upstream input arrives during the re-run, add it before scoring.
4. Put the incumbent through the same tests (F6) as every new candidate, judged honestly. Add one test: Upstream Fit. Does the line carry the current core message, or only the earlier message? Upstream Fit is not a reason to pack every upstream point into one line. Choose the one core promise for the tagline and move the rest to the bio or sub-line.
5. Keep the incumbent as the baseline and add challengers. A newly stated content edge becomes a tagline only if it is chosen as the one core promise and can be said as a positive benefit in the reader's voice; otherwise place it in the bio or sub-line. Record the one-idea check for every line. Score each with its plain meaning, test results, and a simulated or real reader check of "got the meaning" and "drawn to look further". Where a profile bio can carry the call to action, also check the bio carrying each of the top candidates.
6. Deliver a ranked shortlist of 3 for the owner, each with a plain-language line and one recommendation. Never declare a winner. The owner chooses. The incumbent stands until independent review and owner approval.
7. Until the owner chooses, the tagline stays on hold. Record it in the holds list with the phrase, hold date, and reason, and do not apply it to new deliverables.
8. After the owner chooses, update the holds list, and list every rule or check that requires the old line (closing-line rules, bio rules, release checks) so they are updated together.

Output addition for the Delivered Sheet: a short Revalidation block with the lock date, the upstream change date, the baseline result, and the options. The incumbent-stands rule in F9 still applies.

## F10 Exclusions and routing

- **Need to define the brand first?** Run `brand-holotype`.
- **Need to map perception shifts and Stimulus 1 benefit proposal?** Run `perception-flow`.
- **Need an internal 3-to-5-word compass for staff?** Run `brand-mantra`.
- **Need an internal differentiation onliness statement / trueline?** Run `zag-only-test`.
- **Need page-level web/ad copy or problem-raising hooks?** Run `copywriting` or `social-hook-test` (`SK-S07`).
- **Need to present name, tagline, and logo options in a slide deck?** Use presentation template `P09` after the tagline is locked.

## F11 No-leakage and hygiene gate

Before saving or delivering any output from this skill, verify:
1. **0 em dashes** (U+2014 or U+2015) anywhere in the output.
2. **0 personal names** of owners, family, or team members anywhere in the file.
3. **0 AI tool or seat names** anywhere in the delivered output.
4. **0 disclaimer marks** (`（案）`, `（仮説）`, `未確認`, `未判定`) on the delivered sheet.
5. **0 internal jargon** or skill/gate codes on the delivered sheet.
6. **One-idea check passed:** every delivered tagline candidate carries one promise, and supporting ideas sit in the separate bio or sub-line.
7. **Positive-benefit check passed:** every delivered tagline candidate states the positive customer-voice benefit (`"I can ___"`), never the problem.

## F12 Changelog

- v0.1.4 (2026-12-29): Added the objective-first one idea per line check to the doctrine, benefit locking, drafting, screening, and revalidation. Supporting ideas move to the bio or sub-line. Replaced internal framework codes with readable names and moved brand-specific visual and naming references to the generic Brand Voice / House Style input slot.

- v0.1.3 (2026-12-29): Added F9b Revalidation Mode. A locked tagline is re-checked after an upstream change: compare dates, refuse stale upstream sheets, re-derive the reader benefit, score the incumbent on the same tests plus upstream fit, and give the owner a ranked shortlist without declaring a winner.


- v0.1.2 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
- **v0.1.1 (2026-12-28):** Chain record update for the named Step 9 reality check added to `perception-flow` (v0.2.12). The Stage 2 box of the chain diagram notes the reality check; the Hard Entry Gate adds the reality check record as a required upstream input and stops when it is missing, so every Perception Flow passes the reality check before Stage 3 consumes it. No doctrine, derivation step or output rule changed.
- **v0.1.0 (2026-12-27):** Initial researched build of `tagline` (`SK-TAGLINE`) at Stage 3 of the Brand-to-Copy Chain (`brand-holotype` -> `perception-flow` -> `tagline`). Grounded in verified primary craft sources (Hopkins 1923 PDF, Swartz primary texts/PDF, Otobe, Keller, Reeves, Neumeier, Ogilvy) and governed by the owner's 2026-12-27 positive-benefit `"I can ___"` tagline doctrine and incumbent-protection challenger rule.
