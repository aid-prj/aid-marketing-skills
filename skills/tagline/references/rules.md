
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block

- Skill ID: SK-TAGLINE
- Slug: `tagline`
- Skill name: Brand Tagline Derivation (タグライン設計)
- Chain position: **Stage 3 of the Brand-to-Copy Chain** (`brand-holotype` -> `perception-flow` -> `tagline / SK-TAGLINE`)
- Governing doctrine: Standing Tagline Doctrine (2026-12-27) + Marketing/Branding Doctrine (Market-ing = creating new markets by actualizing latent needs, mainly by issue raising; Branding = giving a name the meaning of a solution to create demand)
- Craft basis: Verified primary tagline and copywriting craft sources (see F2)
- Skill version: 0.1.11 (2027-01-02; words that only stress are cut, and the line's roles match the strategy's). Previous: 0.1.10 (2027-01-01; the situation behind the benefit stays in play, and a doubted pointer or swappable line is a fail). Previous: 0.1.9 (2027-01-01; every named step runs on record, liked and remembered are tested apart, and the moment of use is checked). Previous: 0.1.8 (2027-01-01; the owner picks real lines before any line is written). Previous: 0.1.7 (2027-01-01; runs the library skills that write and test a short line). Previous: 0.1.6 (2027-01-01; a line stands for the whole offer, not one part of it). Previous: 0.1.5 (2026-12-29; one idea per line, generic framework names, generic Brand Voice / House Style input). Previous: 0.1.3 (2026-12-29; revalidation mode). Previous: 0.1.2 (2026-12-28). Previous: 0.1.1 (2026-12-28; chain record entry gate: the Perception Flow must have passed its named Step 9 reality check before Stage 3 consumes it). Previous: 0.1.0 (2026-12-27; initial researched build into the Brand-to-Copy Chain)
- Scope statement: This skill derives customer-facing brand tagline candidates strictly from completed upstream Brand Holotype Model and Perception Flow sheets, screens them against the positive-benefit doctrine and craft tests, and delivers a clean Tagline Derivation & Challenger Sheet. It does NOT invent taglines from a cold brief or standalone copy session, does NOT write campaign ad copy or post hooks, and does NOT automatically replace a locked incumbent tagline.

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
   The capability form covers what the customer can now do, have, feel, enjoy or count on, alone or as a group. Use the wording that is true for this offer, and keep it in the customer's voice.
3. **Read Off Perception Flow, Never Invented in a Copy Session:** Every candidate MUST trace directly to the Perception Flow's benefit proposal (Stimulus 1 and the target's positive perception shift, read together with the rest of the flow). Discard any line invented from clever wordplay or generic brainstorming that cannot trace back to the flow.
4. **Marketing Copy vs. Tagline Separation:**
   - A line that raises the problem or names the customer's frustration (for example: `「任せたはずの原稿を、また自分で書き直している。」`) is **marketing copy** (issue-raising / ad hook), **NOT a tagline**. Route such lines to ad/post copy, never to the tagline slot.
   - A tagline sits beside the brand name as a durable positive promise of what the customer can now do.
5. **Incumbent Protection (Challenger Rule):** Whenever an incumbent tagline stands, this skill's output is a **CHALLENGER**, never an automatic replacement. The incumbent stands until the challenger passes independent non-maker verification and owner approval.

### One idea per line: let the reader grasp one promise at a glance

- **Objective:** A cold reader beside the brand name should grasp one promise at a glance and be able to repeat it later.
- **Why it matters:** A tagline is read in a second, often on a phone or beside a logo. When it carries two promises, each one weakens the other, the line gets longer, and the reader remembers neither clearly. It also uses space that a profile bio needs for its next step.
- **Guiding principle:** Choose the single promise that is most central and most distinctive to the brand right now. The tagline carries that promise. A supporting benefit, a content edge, or an explanation of a word moves to the bio, the sub-line, or the article. Judge by what a cold reader perceives, not by punctuation: removing a comma does not merge two ideas, and a phrase that names the means and its result is still one idea only when the reader hears a single promise.
- **Derived execution:** Before drafting, separate the upstream benefit proposal into the core promise and the supporting ideas. Draft every candidate from the core promise only. Show each candidate cold and ask the reader to say, in their own words, what the brand promises; count the distinct promises they name. If most readers name more than one, return to the core promise and derive new lines from scratch rather than trimming the old ones. Pair the chosen line with one sub-line that carries the most useful supporting idea or clears up a likely misreading.

### The line stands for the whole offer: one part never speaks for the rest

- **Objective:** A cold reader beside the brand name should expect the whole of what the brand does for them, not one feature or one step of it.
- **Why it matters:** A tagline sits beside the name on everything the brand does, for as long as the brand does it. A line read off one feature, one journey step or the first stimulus alone makes the brand look like that part, and the reader never looks for the rest.
- **Guiding principle:** Rule 3 above still holds: the line is read off the flow. The whole flow is read, not only its first stimulus, together with every function on the Brand Holotype Model. One idea per line still holds too: one promise wide enough to hold all of them, not a list of them.
- **Derived execution:** Before drafting, list everything the offer does for the customer and group it in the order the customer meets it. Write the one benefit every group serves, and draft from that. Then set each line beside the list: ask a reader who has not seen the list what they would expect the brand to help them do, from start to finish, and mark which groups their answer reaches. A line that leads them to expect only one part fails, even when it passes the other tests. It passes when their answer reaches the groups that carry the benefit, from the start of the customer's path to its end; record any group missed and why it is secondary. With no such reader, use a fresh session given only the name, the category and the line, or mark the result as estimated in the Working Record. If no line is both wide enough and specific enough to pass, report which test each near miss fails and leave the incumbent in place.

## F6 Craft criteria and verification tests (JP and EN)

Test the promise and the creative connection separately. Compare the independent reading with the plain benefit only after the reader responds. A comparison that repeats the benefit with different wording needs another idea. Choose the supported set before arranging it. Use the numeric formats where requested and show the reasons for close misses beside the credited sheet.


Every candidate must pass all eight tests to reach the Delivered Sheet:

| # | Test | Hard Gate? | Pass Standard | Fail Example / Disqualifier |
| --- | --- | --- | --- | --- |
| 1 | **Positive Benefit Spin** | YES | States the positive benefit only; zero problem/pain framing. Reader infers the problem through the benefit. | Naming frustration, rewriting, wasted hours, or fear. |
| 2 | **Customer-Voice Anchor ("I can ___")** | YES | Directly expresses the locked `"I can ___"` capability from Perception Flow; not a company boast or mission slogan. | "We empower businesses with AI." (Maker-centric, Swartz Mistake #6). |
| 3 | **Holotype & Truth Alignment** | YES | 100% consistent with Brand Holotype Model boundaries; zero forbidden words, zero unprovable sales/outcome promises. | Claiming guaranteed revenue lift or naming internal-only target labels. |
| 4 | **Outsider Cold-Read Test** | YES | A stranger reading the line cold beside the brand name immediately understands what they can now do, with zero second sentence needed. | Clever pun or abstract metaphor that requires decoding (Hopkins Ch. 5; Ogilvy). |
| 5 | **Competitor-Swap & Specificity Test** | YES | Specific enough that swapping in a generic competitor's name feels wrong or weakens the line (Reeves; Neumeier; Hopkins Ch. 7). | "Quality you can trust." / "Your partner for growth." (Swartz Mistake #1/#2). |
| 6 | **Brevity, Cadence & Placement Test** | YES | **EN:** 3 to 7 words (max 8). **JP:** 10 to 20 characters (max 24). Reads cleanly aloud in one breath; fits beside the logo, hero header, and profile bio without shrinking. | Multi-clause committee sentence, awkward translationese, or tongue-twister. |
| 7 | **One Idea per Line** | YES | A cold reader can restate the line as one promise. Record how many distinct ideas each reader perceives. The supporting idea is placed in the bio or sub-line. | A line that promises two benefits, such as faster delivery and a lower price, even when the two are joined smoothly. |
| 8 | **Whole-Offer Coverage** | YES | A reader who has not seen the offer expects help across the groups of the whole-offer list that carry the benefit, from the start of the customer's path to its end, not in one of them only. | A line about one feature or one journey step, however clear or distinctive. |

### Two more readings beside the eight tests

These add to the tests above and replace none.

- **Liked is not the same as remembered.** Lines that people like tend to be short and built from common words; lines they remember tend to hold a concrete or less common word, or the brand name. So ask for wanting and for recall separately. For recall, show each reader the whole set mixed, and ask which three they could repeat word for word tomorrow. Where the reader may already know the brand, use a made-up name of the same kind. Report a line that wins one and loses the other as exactly that. Look for recall in one concrete, familiar thing in a new pairing, not in a rare word the reader must decode.
- **The moment it puts the reader in.** Ask when they would use this: before starting, while working, or after the work is done. If the line places them after the work while the offer helps during it, write the line again, or give the sub-line that job and test the pair.

- **Cut what only stresses.** Read each word and ask whether the line means something else without it. An intensifier, a hedge or a softener that only adds stress goes, and the line is said in the shortest natural form a person would say aloud. After the person edits a line, apply the same reading to their version and offer the shorter one; their choice stands.
- **Who does what.** The roles in the line match the strategy's roles. Where the offer helps a person decide or make something, the line keeps that person as the one doing it, with the product or tool beside them, never as the one handed a finished result.

### Keep the reader's situation in play

A benefit says what the reader gets. It does not say where they stand when they need it, and a line read off the benefit alone can be true of many offers.

- **Name the situation at the anchor.** Beside the benefit, write from the upstream inputs (target, alternative, starting perception) what the reader has in hand, has just done or is using at that moment, and what they would otherwise do. Say which part of this separates this offer from that alternative.
- **Draft both ways.** Write some lines that carry that situation in the reader's own words and some that leave it to the name and sub-line, and screen both. Leaving it out is decided after reading the pair, not before writing.
- **A guess never closes a door.** A part of the picks that you inferred, or read from what the picked lines leave out, opens candidates; it never rules a word or an idea out. Only a part the owner named, or a locked decision, can do that.
- **A flag is a fail, not a note.** A word that points at something the reader cannot see (test 4), or a line that the alternative or another offer could say unchanged (test 5), is mended and tested again: name the thing the pointer stood for, or add what only this reader's situation has. Writing the doubt down and carrying the line forward is not a pass.

## F7 Delivered output specification (Tagline Derivation & Challenger Sheet)

The **Delivered Sheet** is clean, outsider-readable, and carries finished values only. If rendered visually (HTML/PNG/Slide), apply the palette and typography supplied through the Brand Voice / House Style input slot (390px readability, no silent font shrinking).

### Required Sections of the Delivered Sheet

1. **Header:** Brand Name, Date, Deliverable Title (`Brand Tagline Derivation` / `タグライン提案`), and status label (`Challenger` if an incumbent exists, or `Initial Proposal` if greenfield).
2. **Anchored Customer Benefit:** The single positive `"I can ___"` benefit statement read off the Perception Flow.
3. **Lead Challenger (or Recommended Tagline), if one passes:**
   - The line itself, shown beside the brand name (placement preview).
   - Character / word count (JP chars or EN words).
   - One plain sentence explaining the benefit it delivers to the customer.
   - The paired bio or sub-line, when a supporting idea needs a place, kept separate from the tagline.
4. **Alternative Readings, when distinct lines pass:**
   - Each shown beside the brand name, with length count and the distinct angle it offers.
5. **Incumbent Comparison (only when an Incumbent exists):**
   - When a challenger qualifies, compare **Incumbent** and **Lead Challenger** side by side on: positive benefit clarity, customer voice, specificity, and spoken cadence.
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
- Full candidate table with pass/fail notes for every F6 test
  - F6 holds eight tests; record all eight, One Idea per Line and Whole-Offer Coverage included.
- The whole-offer list and the groups each line's cold reader expected
- One line for each skill under "Skills this step runs": what it found, or why it did not run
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
6. Aim for about three passing lines in total. Rank only viable choices, give each a plain-language explanation and recommend the strongest. If none passes, explain the failure without presenting a rejected line as an option. Never declare a winner. The owner chooses. The incumbent stands until independent review and owner approval.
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
8. **Whole-offer check passed:** every delivered tagline candidate stands for the whole offer, not one part of it.
9. **Skills accounted for:** every skill under "Skills this step runs" is run or has its reason in the Working Record.
10. **Steps on record:** the step record passes: each row ran at its place, or is left out for one of the two reasons SKILL.md allows.
