---
name: visual-copy-conciseness
version: "1.0.2"
description: "Layer 0 universal meta-process that maximizes comprehension-per-second inside any visual (slide, diagram, chart, carousel card, framework sheet) on desktop and at 390px phone width, by removing prose bloat from visual copy before rendering. Applies nine objective-derived principles: Load-Bearing Deletion Test, Zero Cross-Zone Repetition, Diagram Grammar Not Document Prose, Dual-Audience Split, 390px Phone Readability Proof, Aspect Ratio Follows Objective, Comprehension Floor, Heading-to-Body Contrast and Generous Whitespace, and Plain Words by Default. Authored with the objective-first method. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic."
---

# Visual Copy Conciseness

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

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
