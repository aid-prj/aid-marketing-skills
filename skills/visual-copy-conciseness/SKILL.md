---
name: visual-copy-conciseness
version: "1.1.2"
description: "Shortens visual copy so a slide, diagram, chart, carousel card, or framework sheet is easy to grasp on desktop and at phone width. Use before rendering a visual. Removes repeated and non-essential prose, keeps plain words, and checks phone readability. Holds if required inputs are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Visual Copy Conciseness

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Tighten copy destined for slides, diagrams, charts, carousel cards, or framework sheets so the core message is scannable on both desktop and phone width without losing the objective or evidence.
- **Testable:** Output passes when (1) repeated and non-essential prose is removed while preserving plain, accurate words, (2) phone-width readability is explicitly verified for every visual element, (3) required inputs (visual copy, visual type, objective) are present, and (4) missing required inputs trigger an explicit `HOLD` refusal instead of blind truncation.
- **Achievable:** Deterministic pre-render copy tightening ready for downstream visual rendering and QA.
- **Consistent:** Preserves every existing Input/Output/Failure rule, Required Evidence Inputs, Handoff Contract, and `references/` rules verbatim.

## Primary Frameworks

1. **Coherence & Signaling Principles of Multimedia Learning** - Richard E. Mayer, *Multimedia Learning* (3rd ed.), Cambridge University Press, 2020. *Governs:* stripping extraneous words and redundant prose that compete with visual graphics for working memory.
2. **Cognitive Load Theory** - John Sweller, "Cognitive Load During Problem Solving: Effects on Learning", *Cognitive Science*, Vol. 12, No. 2, pp. 257-285, 1988. *Governs:* keeping visual copy compact enough to parse at phone width without extraneous load.
3. **Scannable Web & Micro-Copy Clarity** - Jakob Nielsen, "How Users Read on the Web", *Nielsen Norman Group*, 1997; William Strunk Jr. and E. B. White, *The Elements of Style* (4th ed.), Allyn & Bacon, 2000. *Governs:* omitting needless words and keeping plain, concrete phrasing.
4. **When Not to Use:** Do not use to edit long-form narrative prose articles (route to `structural-editing` or `plain-language-translator`), and never shorten copy when the visual's objective is missing.

## Framework Operational Gates (Mandatory Before Release)

1. **Mayer Coherence & Signaling Gate**: Compare every visual label against the stated visual objective. PASS: 0 extraneous words/decorative sub-clauses unrelated to the objective, and 1 explicit visual signal (bold/number/heading) per unit; FAIL: any redundant explanatory clause that repeats the graphic.
2. **Sweller Phone-Width Cognitive Load Gate**: Check line length and chunk count at 375px phone width. PASS: <= 2 lines per label/box (<= 30 Japanese chars or <= 12 English words per line) and <= 4 chunks per card/diagram; FAIL: >= 3-line wrapped prose blocks or >= 5 chunks on one phone screen. Library operating threshold (not from Sweller): the 375px width, <= 2 lines, <= 30 Japanese chars, <= 12 English words and <= 4 chunks caps are library phone-width limits, not figures stated by Sweller.
3. **Nielsen Scannability & Strunk-White Omission Gate**: Audit every sentence for needless filler words and front-loaded verbs/nouns. PASS: >= 25% reduction in word/char count on verbose drafts with 0 loss of core meaning and 0 filler phrases (`まず最初に`, `極めて重要です`, `in order to`); FAIL: filler phrases remain or core facts are deleted. Library operating threshold (not from Nielsen & Strunk-White): the >= 25% reduction target is a library editing target, not a figure stated by Nielsen or Strunk & White.

**How to read the numbers in these gates:** the line, character, chunk and reduction figures are triggers for a second look, not quotas. [references/background.md](references/background.md) governs: a visual passes when the target reader gets the point, unaided, at the size it is really seen. Take the test width and any limits from the surfaces recorded in Target Reader and from supplied Zone Character Targets. Never cut Required Text or needed meaning to reach a figure.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The visual copy, the visual type, and the objective of the visual.

**Outputs**
- Shorter visual copy, with phone-width readability checked.

**Failure behaviour**
- If required inputs are missing, hold. Do not render copy that repeats itself or cannot be read at phone width.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, 4, or 6 is missing or unconfirmed, stop and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Never invent the objective, the reader, required text, or proof results. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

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

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Mayer Coherence/Signaling, Sweller Phone-Width Load (<= 2 lines, <= 30 JA chars, <= 4 chunks), and Nielsen/Strunk-White Omission (>= 25% trim, 0 filler) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Mayer 2020; Sweller 1988; Nielsen 1997; Strunk & White 2000), and `evals/visual-copy-conciseness/cases.yaml` + `assertions.json`.
- Preserved all existing rules, Handoff Contract, and `references/` files verbatim. Retired rules: none.
