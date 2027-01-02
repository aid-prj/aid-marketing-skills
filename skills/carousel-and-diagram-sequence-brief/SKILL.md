---
name: carousel-and-diagram-sequence-brief
version: "1.0.2"
description: "Layer 1 brand-agnostic skill that writes the slide-by-slide brief for a carousel or diagram sequence before design. One point per slide, the line-length limit of the social image and carousel packet, and a check for wording that promises results. Aspect ratio follows the locked convention by reference: finished slides 16:9, explanatory diagrams and comparison charts 4:5 (1080x1350). Returns HOLD: Research Required when a required input is missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Carousel and Diagram Sequence Brief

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

## F1 Header block
Skill slug: carousel-and-diagram-sequence-brief | Skill: Carousel and Diagram Sequence Brief | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 1 brand-agnostic domain capability (brand-agnostic, model-agnostic, tool-agnostic) | Scope: the wording and order brief for one carousel, swipe sequence, or sequence of explanatory diagrams or comparison charts, written before slide design.

Core objective: a reader swiping through a sequence understands one point per slide, can read every line at phone size, and is not promised a result the content cannot support.

Scope statement: this skill produces only the Sequence Brief at F3. It does not design slides, render images, or run acceptance checks. Every brand specific enters only through generic input slots: Brand Sheet, Brand Voice & House Style, Source Content, and Target Reader.

### Boundaries with neighboring skills
| Skill | What it does | Boundary with this skill |
|---|---|---|
| `social-image-and-carousel-packet` | Builds the execution packet, including one idea per slide and the main-copy length per slide | This skill writes the sequence brief and applies that packet's line-length limit by reference. It does not restate the packet's visual, text-layer, or safe-zone rules. |
| `visual-copy-conciseness` | Sets Principle 6, Aspect Ratio Follows Objective | This skill applies that principle by reference and does not restate it. |
| `brand-holotype` | Builds the written Brand Holotype Model sheet | Supplies the brand sheet this skill reads. |
| `brand-visual-lock-and-series-consistency` | Keeps versions consistent with one approved master | Receives the sequence brief when slides are versions of one master. |
| `generated-asset-acceptance-check` | Runs the acceptance gate on returned assets | Checks the finished slides against this brief. |

## STAC objective
Objective: before the sequence brief is written, the sequence has one locked STAC Objective Record from `stac-objective-setting`, written in its record format (Specific, Testable, Achievable, Consistent), so every slide is judged against what the sequence must do for its reader.

- **S Specific:** the Target Reader, the Perception Flow Model stage, the perception change from the current state to the target state, and exactly one Target CTA for the sequence.
- **T Testable:** the test method is a reader test of the finished sequence before release, checking that each slide's one point is understood. A sequence that fails does not ship.
- **A Achievable:** the source content, proof, and slide count available for this sequence.
- **C Consistent:** trace, in order, to Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, and the brief, each with source and date.

If the sequence has no STAC Objective Record, write it with `stac-objective-setting` before briefing slides. If the objective is genuinely ambiguous, follow that skill's HOLD verdict.

## Required Evidence Inputs
1. **Source Content (required):** the approved article, post, or notes the sequence is built from, with source and date.
2. **Brand Sheet (required):** the written Brand Holotype Model sheet from `brand-holotype`, or an equivalent written brand sheet supplied by the brand owner.
3. **Brand Voice & House Style (required):** the approved wording rules for the sequence.
4. **Target Reader (required):** the reader definition, from the brand sheet or the brief.
5. **STAC Objective Record (required):** the locked record for the sequence.
6. **Placement (required):** where the sequence will be shown, and any platform limit on slide count or ratio.

If a required input is missing or stale, stop and return **`HOLD: Research Required`**, naming each missing input. If the brand sheet is missing, point to `brand-holotype`. Never invent source facts, proof, or results. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: practitioner guidance that carousel slides holding several points each force the text to shrink, and that wording promising results damages trust.
- Evidence labels (working record only): `[SUPPLIED]` source content provided by the requester; `[CHECKED]` a check result; `[MISSING]` a required input not supplied.
- Absent evidence is written `not supplied`, never filled in.

## F3 MANDATORY OUTPUT RULES

### Rule 1: One point per slide
- **Objective:** each slide carries one point the reader can take in at a glance.
- **Why It Matters:** a slide holding several points makes the text shrink and the reader skip.
- **Guiding Principle:** give each slide exactly one point, stated in its headline or main line. If a slide holds two points, split it into two slides or remove one.
- **Example Implementation:** a slide that explains both a cause and a fix becomes two slides, one for the cause and one for the fix.

### Rule 2: Line-length limit
- **Objective:** every line stays readable at phone size.
- **Why It Matters:** long lines shrink the type or wrap until the slide becomes a text wall.
- **Guiding Principle:** apply the main-copy length per slide set in `social-image-and-carousel-packet`. A line over that limit is shortened or split, and the full wording can go in the caption or the paired text.
- **Example Implementation:** a slide whose main line exceeds the packet's limit is rewritten to one short line.

### Rule 3: Promise-wording check
- **Objective:** the sequence claims only what the source content supports.
- **Why It Matters:** wording that promises a result, such as a guaranteed outcome, sets an expectation the content cannot prove and damages trust.
- **Guiding Principle:** check every slide for wording that promises a result, a guarantee, or an outcome without support in the source content. Replace it with the supported fact, or remove it. Follow the Brand Voice & House Style slot for banned wording.
- **Example Implementation:** "必ず成果が出る" is replaced with the supported fact from the source content.

### Rule 4: Aspect ratio by asset type
- **Objective:** each slide has the shape that serves its reader.
- **Why It Matters:** the wrong shape makes a finished slide look redrawn or makes a diagram too small to read on a phone.
- **Guiding Principle:** declare each slide's asset type and apply Principle 6, Aspect Ratio Follows Objective, of `visual-copy-conciseness`: finished slides stay 16:9, and explanatory diagrams and comparison charts use 4:5 (1080x1350). Record any platform limit as that principle describes.
- **Slides of any other type:** a slide made for the placement itself is not a finished presentation slide. As Principle 6 says for other asset types, record its native ratio for the placement and the reason, and keep one ratio through a swipe sequence where the placement needs it.
- **Example Implementation:** a comparison chart slide is briefed at 4:5 (1080x1350).

### Mandatory Structured Output Contract
```markdown
# Sequence Brief
Sequence: <name> | Placement: <where shown> | STAC Objective Record: <version>

| Slide | Asset type | Aspect ratio (per visual-copy-conciseness Principle 6) | One point | Main line | Line length within limit | Promise wording check |
|---|---|---|---|---|---|---|
| 1 | <finished slide / explanatory diagram / comparison chart / other> | <ratio> | <one point> | <line> | yes / no | pass / replaced |

## Handoff
- To packet: social-image-and-carousel-packet
- To series consistency: brand-visual-lock-and-series-consistency
- To acceptance: generated-asset-acceptance-check
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Every slide has exactly one point.
2. Every main line is within the line-length limit of `social-image-and-carousel-packet`.
3. Every slide passed the promise-wording check, or the wording was replaced with a supported fact.
4. Every slide declares its asset type and aspect ratio under `visual-copy-conciseness` Principle 6.
5. The STAC Objective Record is present.
6. Zero em dashes or horizontal bars, and Brand Holotype Model written in full.

## F5 Exclusions
- Designing, rendering, or laying out slides.
- Writing captions, except to point to where full wording can go.
- Running the acceptance check.

## Procedure
1. Collect the Required Evidence Inputs. Hold if any required input is missing.
2. Confirm the STAC Objective Record for the sequence.
3. Split the source content into one point per slide, in order.
4. Write each slide's main line within the line-length limit.
5. Run the promise-wording check on every slide.
6. Declare each slide's asset type and aspect ratio by reference to `visual-copy-conciseness` Principle 6.
7. Hand the brief to `social-image-and-carousel-packet`.

## Behaviour evals
See [evals/evals.md](evals/evals.md).

## Changelog
- v1.0.0 (2026-12-29): Initial release. One point per slide, line-length limit applied from the social image and carousel packet, promise-wording check, and aspect ratio by asset type applied from visual-copy-conciseness Principle 6.
