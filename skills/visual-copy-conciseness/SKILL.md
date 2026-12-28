---
name: visual-copy-conciseness
version: "1.0.2"
description: "Layer 0 universal meta-process that maximizes comprehension-per-second inside any visual (slide, diagram, chart, carousel card, framework sheet) on desktop and at 390px phone width, by removing prose bloat from visual copy before rendering. Applies nine objective-derived principles: Load-Bearing Deletion Test, Zero Cross-Zone Repetition, Diagram Grammar Not Document Prose, Dual-Audience Split, 390px Phone Readability Proof, Aspect Ratio Follows Objective, Comprehension Floor, Heading-to-Body Contrast and Generous Whitespace, and Plain Words by Default. Authored with the objective-first method. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic."
---

# Visual Copy Conciseness

## F1 Header block
Skill slug: visual-copy-conciseness | Skill: Visual Copy Conciseness | Skill version: v1.0.2 (2026-12-29; added Principles 7 to 9, Comprehension Floor, Heading-to-Body Contrast and Generous Whitespace, and Plain Words by Default, with matching QC gate rows; v1.0.1: 2026-12-29; added Principle 6, Aspect Ratio Follows Objective, with its QC gate row and deliverable-template field) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, tool/model-agnostic) | Scope: the text placed inside any visual that a reader takes in at a glance, in any domain and any language: slides, diagrams, charts, carousel cards, framework sheets, comparison cards, and summary cards.
Core objective: maximize comprehension-per-second inside any visual, on desktop and at 390px phone width. A cramped visual usually fails because of prose bloat, not because of layout. Shortening the copy first frees space, and that space is then used for larger type, clearer hierarchy, and breathing room.
Trigger: before rendering any visual whose copy has been drafted, and whenever a rendered visual is cramped, needs zooming on a phone, or repeats itself across zones. Run this skill as a mandatory pre-render step for visuals produced by slide and long-form article skills that wire it in.
Scope statement: this skill produces only the Visual Copy Conciseness Record at F3. It edits the copy that goes inside a visual and records why each change was made. It does not decide whether a visual should exist at all (that belongs to the upstream visual decision for the deliverable), does not choose colors, fonts, or layout systems, and does not render images. Every project, brand, domain, or language specific enters only through explicit generic input slots: Visual Under Review, Deliverable Objective / Target CTA, Target Reader, Language Pack, Zone Character Targets, Required Text, Brand Palette / Visual Style, and Markdown Twin Convention.
Authoring method: every principle below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.

## Required Evidence Inputs
Before any copy decision, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Visual Under Review (required):** the drafted copy of the visual, split by zone (for example headline, subhead, body boxes, labels, axis text, footer, source line), with the visual type and its intended display surfaces. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the parent deliverable must produce and the action the reader should take next, plus the point this visual is meant to prove. Without it, "decision-critical meaning" cannot be judged.
3. **Target Reader (required):** who reads the visual, in what situation, and on which surfaces (desktop, projected, 390px phone, or other).
4. **Language Pack (required):** the language of the visual copy and that language's list of prose-padding patterns: politeness padding, hedges, dictionary-style definitions, and redundant row-ending nouns. If no pack exists for the language, the requester supplies one or confirms an empty pack explicitly; an unconfirmed pack holds the hedge check.
5. **Zone Character Targets (optional):** a target character count per zone supplied by the template, brand, or platform. These are reference targets for comparison, not quotas; exceeding a target triggers review, not automatic cutting of decision-critical meaning.
6. **Required Text (required, may be "none"):** legally or contractually required text, platform-required labels, safety notices, source attributions, and verbatim quotations that must stay exact. If unconfirmed, do not cut any text that could be required.
7. **Brand Palette / Visual Style (optional):** the brand's own colors, type, and visual conventions, used only as input for the rendered proof and never written into this skill.
8. **Markdown Twin Convention (optional):** where the paired Markdown twin is stored and how it is bound to the image. Default: the twin records the SHA-256 of the final image file.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, 4, or 6 is missing or unconfirmed, stop and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Never invent the objective, the reader, required text, or proof results.

## F2 Source pin and evidence discipline
- Basis: visual copy conciseness standard (2026-12-29): comprehension-per-second inside a visual is raised first by removing prose that carries no decision-critical meaning, then by using the freed space for readability; authored with the objective-first rule refactoring method (2026-12-29).
- Evidence labels (working record only): `[SUPPLIED]` a dated input from the requester; `[MEASURED]` a result from a recorded check or render; `[JUDGMENT]` a reasoned decision recorded with its reason; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Meaning before brevity.** Copy is cut only when the cut loses no decision-critical meaning for the Target Reader and the Target CTA. Shorter is not the goal; faster correct understanding is.
  2. **No quotas.** This skill sets no fixed word count, character count, or number of elements. Zone Character Targets are supplied inputs used for comparison.
  3. **Language-agnostic principles, language-specific packs.** The principles apply to every language. Language-specific patterns live in the Language Pack input, and the example blocks below only illustrate them.
  4. **Required text is protected.** Required Text is never cut, paraphrased, or moved out of the place where it must appear.
  5. **Proof on the real render.** Phone and desktop readability are judged on the rendered visual, not on a description of it.
  6. **Model-agnostic and tool-agnostic.** Any drafting, rendering, or checking environment may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified above.

### Stage 1: Zone map
List every zone of the visual with its current copy and character count. Mark any zone or phrase that is Required Text.

### Stage 2: Apply the nine principles
Apply each principle to every zone. Record each change in the before/after copy table with the principle that caused it and the reason.

#### Principle 1. Load-Bearing Deletion Test
- **Objective:** the reader grasps the visual's point in the shortest possible glance, without losing anything needed to understand it or act on it.
- **Why It Matters:** every word that carries no decision-critical meaning competes for attention and space, shrinks type, and slows comprehension. Removing it costs nothing and frees room for what matters.
- **Guiding Principle:** for each phrase, ask whether cutting it loses any meaning the Target Reader needs to understand the point or take the Target CTA. If nothing decision-critical is lost, cut it. If something is lost, keep it or replace it with a shorter phrase that keeps that meaning. Required Text is never cut. Principle 7, Comprehension Floor, is the counterweight: a cut that drops load-bearing context, a causal link, or the stakes fails.
- **Example Implementation:** a box reading "This section explains the three steps that the team will follow" becomes "Three steps". This is an example of the test, not a length rule.

#### Principle 2. Zero Cross-Zone Repetition
- **Objective:** each zone adds new information, so the reader's glance moves forward instead of re-reading the same statement.
- **Why It Matters:** repeating the headline in a body box and again in a footer spends space and reading time three times on one idea, and makes the visual look padded.
- **Guiding Principle:** state each idea once, in the zone where it does the most work. A body zone supports, details, or contrasts the headline; it does not restate it. A footer carries only what belongs there, such as a source or a required notice. Repetition that is required (for example a legally required notice that must appear in a fixed place) stays.
- **Example Implementation:** headline "Plan before you post"; body box "Plan before you post: decide the goal first" becomes "Decide the goal first"; footer "Plan before you post" becomes the source line only.

#### Principle 3. Diagram Grammar, Not Document Prose
- **Objective:** the reader reads the visual as a structure (relationships, order, cause, contrast), not as a paragraph placed inside boxes.
- **Why It Matters:** document prose carries politeness, hedging, and definitions that help in running text but slow a glance. Diagrams communicate through position, arrows, and parallel structure, so prose padding adds length without adding structure.
- **Guiding Principle:** write zone copy in diagram grammar: short noun-ending fragments, causal chains written as `A → B`, and parallel contrasts. Fragments stay in plain everyday words, not cryptic shorthand or dense compound nouns (Principle 9, Plain Words by Default). Remove politeness padding, hedges that do not change the claim, dictionary-style definitions, and nouns at the end of a row that only repeat the row's category. Keep a hedge only when the uncertainty itself is decision-critical, and keep full sentences where the visual is meant to be read as prose (for example a quotation).
- **Example Implementation (language-agnostic):** "If the brief is unclear, the output may be inconsistent" becomes "Unclear brief → inconsistent output".
- **Example Implementation (Japanese, an example of this language-agnostic principle):** strip です／ます padding; strip hedges such as 〜可能性がある and 〜必要がある when the uncertainty or obligation is not the point; strip redundant row-ending nouns such as 〜構成, 〜記述, and 〜提案; prefer 体言止め. Example: 「企画を先に決める必要があります」 becomes 「企画を先に決める」 or 「企画が先」; 「3段階の構成」 as a row label becomes 「3段階」.
- **Example Implementation (English, an example of this language-agnostic principle):** strip politeness padding such as "please note that" and "it is important to"; strip hedges such as "may possibly" and "it might be necessary to" when not decision-critical; strip dictionary definitions such as "A brief is a document that..."; strip redundant row-ending nouns such as "structure", "description", and "proposal" when they only repeat the category. Example: "Please note that it is important to define the goal first." becomes "Goal first".

#### Principle 4. Dual-Audience Split
- **Objective:** the human reader gets a glanceable synthesis on the image, and an AI agent or accessibility reader gets the full, exact content in structured text.
- **Why It Matters:** putting every detail on the image recreates prose bloat; leaving detail only on the image hides it from agents and screen readers. Splitting the two lets each audience get what it needs.
- **Guiding Principle:** the image carries the glanceable synthesis. Full verbatim grounding (complete wording, definitions, sources, numbers, and conditions removed from the canvas) goes into a paired Markdown twin. Detail moved off the canvas is moved into the twin, never deleted from the record.
- **Example Implementation:** a framework sheet shows four short stage names on the canvas; its Markdown twin lists each stage with its full definition, inputs, and outputs.

#### Principle 5. 390px Phone Readability Proof
- **Objective:** a reader on a phone understands the visual at 390px width without zooming.
- **Why It Matters:** many readers meet visuals on a phone. If the copy is long, type shrinks to fit, and the reader must zoom or gives up.
- **Guiding Principle:** use the space reclaimed by Principles 1 to 4 for legible-but-subordinate body text, larger headlines, and whitespace, keeping body text noticeably smaller and lighter than headlines and section headings (Principle 8), not for bloated body text. Render the visual and view it at 390px width. If the reader would need to zoom to read any decision-critical text, compress the copy again or split the content, then re-render and re-check. Also confirm desktop readability.
- **Example Implementation:** after compression, body labels that rendered too small at 390px are enlarged using the freed space until they are legible, while staying noticeably smaller than the headline, and the render is checked again.

#### Principle 6. Aspect Ratio Follows Objective
- **Objective:** the shape of each visual serves what the visual must prove for its reader: a real finished presentation slide proves it is an authentic executive slide, and an explanatory diagram or comparison chart is understood effortlessly on a 390px phone without pinch-zooming.
- **Why It Matters:** reshaping a real finished slide into a portrait card makes it look like a redrawn mock and weakens it as proof. Putting a wide explanatory diagram on a phone shrinks its type until the reader must pinch-zoom, which undoes the gains of Principles 1 to 5.
- **Guiding Principle:** declare the asset type of each visual, then choose the aspect ratio from the objective that asset type serves.
  - **Real finished presentation slide outputs** stay **16:9 landscape**. Objective: authentic proof that it is a real executive slide. Use the conciseness principles to make type legible, giving freed space to larger headlines, legible-but-subordinate body text, and whitespace (Principle 8), and let the paired SHA-256-bound Markdown twin cover small-screen and AI agent reading.
  - **Explanatory diagrams and comparison charts** use **4:5 portrait (1080x1350)**. Objective: effortless 390px smartphone comprehension without pinch-zooming.
  - Other asset types record their native ratio and the reason it serves their objective. A platform constraint that fixes a ratio is recorded as a platform limit (HI4).
  - This principle sets a ratio per asset type. It is not a count quota and never decides whether a visual is included.
  - Design taste is not defined here. For design taste, explanatory diagrams and comparison charts follow `diagram-clarity-and-taste-gate-ja`, and finished presentation slide outputs follow `corporate-slide-deck-architecture-and-design`.
- **Example Implementation:** a finished strategy slide shown as proof stays 16:9, with its copy compressed so labels are as large as the canvas allows, and its Markdown twin carries the full wording for phone and agent readers. A before/after comparison chart is laid out at 4:5 portrait (1080x1350) so it fills a phone screen legibly.

#### Principle 7. Comprehension Floor
- **Objective:** the reader still understands the point, why it happens, and why it matters after compression. Conciseness serves comprehension and never sacrifices it.
- **Why It Matters:** compression can go too far. Copy cut down past the point where the causal link or the stakes disappear becomes short but unclear, and the reader cannot tell what follows from what or why to act.
- **Guiding Principle:** this is the explicit counterweight to Principle 1, the Load-Bearing Deletion Test. Before accepting a cut, check that the load-bearing context, the causal links, and the stakes remain readable. A cut that drops a causal link or the stakes fails, even if the result is shorter. Restore the missing link or stakes in the shortest plain wording that keeps them.
- **Example Implementation:** "Unclear brief → inconsistent output → rework before launch" cut to "Brief → output" fails, because the cause and the cost are gone. "Unclear brief → inconsistent output → rework" keeps them.

#### Principle 8. Heading-to-Body Contrast and Generous Whitespace
- **Objective:** the reader sees the hierarchy at a glance, and the layout breathes on desktop and at 390px.
- **Why It Matters:** when body text is inflated to fill the canvas, it competes with headlines and section headings, the hierarchy flattens, and the visual feels cramped even when the copy is short.
- **Guiding Principle:** never inflate body font size to fill the canvas. Keep body text noticeably smaller and lighter than headlines and section headings. Space freed by compression goes to legible-but-subordinate body text, larger headlines, and whitespace, not to bloated body text. This reconciles Principle 5 and Principle 6: type is enlarged only until it is legible, and body text stays subordinate to headings. Design taste is not restated here; for taste, diagrams and charts follow `diagram-clarity-and-taste-gate-ja`, and slides follow `corporate-slide-deck-architecture-and-design`. This principle sets no numeric size or spacing quota.
- **Example Implementation:** after compression, a diagram keeps its headline large, keeps box labels smaller and lighter than the headline, and leaves the remaining space as whitespace between groups, instead of enlarging the labels to fill the canvas.

#### Principle 9. Plain Words by Default
- **Objective:** the reader understands each label on first glance, without decoding jargon or shorthand.
- **Why It Matters:** stiff telegraphic shorthand and dense compound nouns save characters but cost comprehension, because the reader must unpack them. Short copy that cannot be read at a glance fails the core objective.
- **Guiding Principle:** prefer natural, plain, everyday language over stiff telegraphic shorthand or dense compound nouns. This reconciles with Principle 3: noun-ending fragments and diagram grammar stay plain, not cryptic. The plain language as intelligence test skill (plain-language-as-intelligence-test) covers plain-language judgment in more depth.
- **Example Implementation (language-agnostic):** "Pre-launch cross-functional alignment session" becomes "Team check before launch".
- **Example Implementation (Japanese, an example of this language-agnostic principle):** avoid dense kanji compounds and cryptic shorthand. 「事前承認取得要否判定」 becomes 「先に承認がいるか確認」 or, as a plain fragment, 「事前の承認は必要か」.

#### Hard invariants (labeled with why)
- **HI1. Required Text stays exact.** Legally or contractually required disclosures, safety notices, required attributions, and verbatim quotations are never cut, paraphrased, or moved from where they must appear. Why non-negotiable: legal and compliance requirement; altering or removing them can mislead readers or breach the law or a license.
- **HI2. No meaning change.** Compression never changes a fact, number, condition, or claim. Why non-negotiable: a shortened visual that says something false misleads the reader and breaks trust in the deliverable; this is an accuracy boundary for every downstream use.
- **HI3. Twin binding matches the image.** When a Markdown twin is paired with an image, the twin records the SHA-256 of the final image file, and the recorded value must equal the checksum of that file. Why non-negotiable: integrity boundary; a twin bound to a different image gives agents and accessibility readers the wrong content.
- **HI4. Platform limits are respected.** Text required by the publishing platform to sit in a specific field, and platform field limits, are followed as supplied. Why non-negotiable: platform technical constraint; breaking it changes how the visual or its text is displayed.

### Stage 3: Twin and proof
Write or update the Markdown twin with the full verbatim grounding, bind it to the final image by SHA-256 after rendering, and record the 390px and desktop readability proof.

### Mandatory Structured Output Contract
```
# Visual Copy Conciseness Record
Visual Under Review: <name, type, version, date>
Asset type and aspect ratio (Principle 6): <asset type: real finished presentation slide / explanatory diagram / comparison chart / other> | <ratio: 16:9 landscape / 4:5 portrait (1080x1350) / other with reason> | <matches objective: yes/no>
Deliverable Objective / Target CTA: <outcome and target action>
Target Reader and surfaces: <reader, situation, desktop / projected / 390px phone>
Language Pack: <language, pack source, confirmed yes/no>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Before/After Copy Table (per zone)
| Zone | Before | After | Principle applied (P1 to P9 / HI) | Reason (meaning kept or lost) | Required Text? (yes/no) | Chars before | Chars after | Zone Character Target (if supplied) |
|---|---|---|---|---|---|---|---|---|

## 2. Markdown Twin
Twin location: <record location> | Image SHA-256: <value> | Twin-recorded SHA-256: <value> | Match: yes/no
Full verbatim grounding: <structured text>

## 3. Readability Proof
| Surface | Render checked | Readable without zoom? | Action if not |
|---|---|---|---|
| 390px phone | <render id> | yes/no | <compress again / enlarge type / split> |
| Desktop | <render id> | yes/no | <action> |

## 4. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To rendering: <final zone copy>
- To Markdown twin record: <twin and SHA-256>
- To visual quality review: <record and proof>
```

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-research-readiness-gate` run; Visual Under Review, Deliverable Objective / Target CTA, Target Reader, Language Pack, and Required Text supplied; otherwise `HOLD: Research Required` |
| 2 | Duplicate string across zones | Deterministic | Normalize whitespace and compare zone texts; FAIL if the normalized headline text (or any other zone text) appears again in another zone, unless that repeat is recorded as Required Text |
| 3 | Character count per zone vs. target slot | Deterministic comparison, judgment decision | Count characters per zone after editing and compare with the supplied Zone Character Target; a zone over its target is flagged for review, and passes only if the remaining copy is recorded as decision-critical. No target supplied means record counts only |
| 4 | Banned-hedge and padding list | Deterministic | Search every zone for each pattern in the supplied Language Pack; FAIL on any hit unless the phrase is recorded as decision-critical or Required Text |
| 5 | Load-bearing test recorded | Judgment | Every cut or kept phrase has a recorded reason tied to decision-critical meaning |
| 6 | Diagram grammar | Judgment plus check 4 | Zone copy uses fragments, `A → B` chains, or parallel contrasts where the visual shows structure |
| 7 | Dual-audience split and twin binding | Deterministic for binding | Twin exists with full verbatim grounding; recorded SHA-256 equals the checksum of the final image file (HI3) |
| 8 | 390px phone readability proof | Measured on render | Rendered visual readable at 390px without zoom; otherwise compress again and re-check |
| 8a | Aspect ratio follows objective | Deterministic once asset type is declared | Asset type is declared and the aspect ratio matches the objective for that asset type (real finished presentation slide: 16:9 landscape; explanatory diagram or comparison chart: 4:5 portrait, 1080x1350; other: native ratio with recorded reason). A missing asset type or a mismatch is FAIL, with the reason recorded |
| 8b | Comprehension floor | Judgment | FAIL if compression loses load-bearing context, a causal link, or the stakes |
| 8c | Heading-to-body contrast | Judgment on render | FAIL if body text competes with headlines or section headings, or body font size was inflated to fill the canvas |
| 8d | Plain words | Judgment | FAIL if zone copy uses cryptic shorthand or dense compound nouns (in Japanese, dense kanji compounds) that the reader must decode |
| 9 | Hard invariants | Deterministic plus judgment | Required Text unchanged (HI1), no fact, number, condition, or claim changed (HI2), platform limits respected (HI4) |
| 10 | No quotas | Deterministic | No fixed count of words, characters, or elements is imposed by this record beyond supplied targets |
| 11 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not decide whether a visual should be included; that belongs to the upstream visual decision for the deliverable.
- Does not choose colors, fonts, palettes, or layout systems; those come from the Brand Palette / Visual Style input and the rendering skill.
- Does not render images, and does not replace the post-render visual quality review.
- Does not edit the prose body of an article or document outside a visual.
- Does not invent objectives, readers, required text, or proof results.

## F6 No additions rule
Only the Visual Copy Conciseness Record at F3, in its section order. No new visual concepts, no layout redesign proposals beyond copy and the type size freed by compression, and no extra commentary sections.

## F7 Deviation classes
- D1: Editing copy while a required input is missing (must return `HOLD: Research Required`).
- D2: Cutting decision-critical meaning to make copy shorter.
- D3: Imposing a fixed word, character, or element quota.
- D4: Leaving the headline repeated in a body zone or footer without a Required Text reason.
- D5: Leaving document prose, politeness padding, or non-critical hedges in diagram zones.
- D6: Cutting, paraphrasing, or moving Required Text, or changing a fact, number, condition, or claim.
- D7: Shipping a visual without its Markdown twin, or with a twin whose SHA-256 does not match the image.
- D8: Passing a visual that needs zooming at 390px.
- D9: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Visual Copy Conciseness Record with its four sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the renderer. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Visual Under Review missing: returns `HOLD: Research Required` and edits nothing.
- T2: Deliverable Objective / Target CTA missing: returns `HOLD: Research Required` naming that input.
- T3: Headline repeated in a body box and footer: check 2 fails until the repeats are removed.
- T4: Japanese zone copy contains 「〜する必要があります」 that is not decision-critical, and the Japanese Language Pack lists it: check 4 fails.
- T5: A legally required disclosure appears in the footer: it stays exact (HI1).
- T6: Twin records a SHA-256 different from the image file: check 7 fails (HI3).
- T7: Rendered visual needs zooming at 390px: check 8 fails and copy is compressed again.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/visual-copy-conciseness/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing required input.
2. Stage 1: map zones, count characters, and mark Required Text.
3. Stage 2: apply Principles 1 to 9 and protect the hard invariants; fill the before/after copy table.
4. Stage 3: write the Markdown twin, render, bind by SHA-256, and record the 390px and desktop proof.
5. Run the F4 self-check and hand off.

## Handoff Contract
### Upstream Inputs
- Requester or authoring skill: Visual Under Review, Deliverable Objective / Target CTA, Target Reader, Language Pack, Required Text, optional Zone Character Targets, Brand Palette / Visual Style, and Markdown Twin Convention.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before rendering any visual with drafted copy, and whenever a rendered visual is cramped, needs zooming on a phone, or repeats itself across zones.

### Downstream Handoffs
- Rendering step: receives the final zone copy.
- Markdown twin record: receives the twin and the image SHA-256.
- Visual quality review (for slides, the slide quality review that follows rendering): receives the record and the readability proof.
- Upstream change review: when the Deliverable Objective / Target CTA changes, rerun this skill on the affected visuals.

## Worked Example (brand-agnostic)
Input: a three-box workflow diagram for a Japanese article visual. Deliverable Objective: readers understand the order of work. Target CTA: readers try the workflow. Target Reader: busy practitioners on desktop and phone. Language Pack: Japanese, listing です／ます padding, 〜必要があります, and row-ending 〜構成.
Before: headline 「企画を先に決めることが重要です」; box 1 「企画を先に決めることが重要です」; box 2 「次に下書きを作成する必要があります」; box 3 「最後に確認を行う工程の構成」; footer 「企画を先に決めることが重要です」.
After: headline 「企画が先」; box 1 「企画 → 下書き」; box 2 「下書き → 確認」; box 3 「確認で仕上げ」; footer: source line only.
Record: box 1 and footer repeats removed (P2); です and 必要があります padding removed (P3); row-ending 構成 removed (P3); arrows show order (P3). Twin: full definitions of 企画, 下書き, and 確認 with the image SHA-256 (P4). Proof: rendered at 390px and checked without zoom (P5).

## Changelog
- v1.0.2 (2026-12-29): Added Principle 7, Comprehension Floor (counterweight to the Load-Bearing Deletion Test), Principle 8, Heading-to-Body Contrast and Generous Whitespace (reconciled with Principles 5 and 6), and Principle 9, Plain Words by Default (reconciled with Principle 3), with QC gate rows 8b to 8d. No numeric quotas.
- v1.0.1 (2026-12-29): Added Principle 6, Aspect Ratio Follows Objective (real finished presentation slide outputs stay 16:9 landscape; explanatory diagrams and comparison charts use 4:5 portrait, 1080x1350), with an asset type and aspect ratio field in the deliverable template and a QC gate row that fails on a missing asset type or a ratio mismatch. No numeric quota.
- v1.0.0 (2026-12-29): Initial release of the Layer 0 pre-render visual copy conciseness protocol with five objective-derived principles, labeled hard invariants, Required Evidence Inputs with `HOLD: Research Required`, before/after copy table, and deterministic QC checks.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
