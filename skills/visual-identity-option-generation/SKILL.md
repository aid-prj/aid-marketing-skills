---
name: visual-identity-option-generation
version: "1.0.3"
description: "Layer 1 brand-agnostic skill for generating and screening visual-identity and logo-lockup option sets via the project image routing config. Enforces objective cascade, generator-led reference research, full-brief and real-asset handoff, complete lockups only, pre-scoring stylistic-range checks, live-size reader tests, and non-maker picks. For resizing an approved master, see brand-visual-lock-and-series-consistency. Returns HOLD: Research Required when inputs are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.
**A new or reopened look** follows [the look order](../brand-identity-director/references/look-order.md) first: no option is made before the person has approved the page of tone and manner and picked real examples.

# Visual Identity Option Generation

Choose distinctive options from the actual strategy, identity and reference evidence. Separate any minimum comparison requirement of the release gate from the creative selection. Report a conflict with that gate rather than fabricating variants or passing an unsupported design. See [run evidence](../../docs/run-evidence.md).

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
Skill slug: visual-identity-option-generation | Skill: Visual Identity Option Generation | Skill version: v1.0.3 (2027-01-01) | Layer: Layer 1 brand-agnostic domain capability (brand-agnostic, model-agnostic, tool-agnostic) | Scope: generating, screening, and testing a stylistically diverse option set for a brand visual identity, logo lockup, wordmark pairing, or profile header identity before locking one approved master.

Core objective: a visual-identity or logo-lockup option set that reaches the owner looks professionally stylish, covers a genuinely different range of styles, and is complete (every asset in place), so the owner never has to steer the generation himself.

## Inputs / Outputs / Failure behaviour

**Inputs**
- Brand Context Pack: locked brand objective, full brand/wordmark text, primary logo asset file(s), exact tagline (or explicit confirmation of no tagline), logo-specific color tokens for this run, and target display surfaces with live dimensions.
- Project image routing config: maps each image class (such as non-photographic visual identity, photographic imagery, and code-rendered framework sheets) to the routed generation tool and states whether the routed tool supports web-search reference research.
- Target reader definition and locked live-size preview dimensions (desktop and mobile).

**Outputs**
- A Visual Identity Option Generation Packet containing:
  1. Objective Cascade Record (brand objective -> lockup STAC objective -> acceptance criteria locked before generation).
  2. Generator-Led Reference Research Record (current stylish references with dated sources).
  3. Full-Brief and Routed-Tool Record (confirming the routed tool received the complete brief and every real asset, with zero fragment-only prompts).
  4. Complete-Lockup Option Pool (every option rendered as a complete lockup with every required asset in place).
  5. Pre-Scoring Stylistic-Range Check Record (recording the actual number of distinct directions across declared visual axes and rejecting near-duplicates before scoring).
  6. Live-Size Reader Test and Non-Maker Pick Record (live desktop and mobile test evidence and independent reviewer pick).

**Failure behaviour**
- If any required input in `Required Evidence Inputs` or the `Project image routing config` is missing, stop and return `HOLD: Research Required`. Never invent a tagline, palette, logo asset, or tool choice. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- If the image tool used does not match the `Project image routing config` for the image class, stop and re-run on the routed tool.
- If any prompt sent only a fragment (such as a partial wordmark without the real logo and tagline), discard the run and rebuild from the full brief and real assets.
- If the option pool fails the pre-scoring stylistic-range check (for example, one typeface hand at different weights), do not score or show it; widen the directions and regenerate.
- Never show an incomplete lockup or a maker-only pick to the owner.

For each option, derive the logo independently from the brief, brand strategy or existing identity. Preserve supplied artwork. Show the reason for each decision next to its preview. Keep slide or sheet tokens out of logo prompts, including reference colors. A neutral grayscale study is the only fallback for missing color evidence.

## Required Evidence Inputs

| Input | Required | Notes |
|---|---|---|
| Brand objective (locked upstream) | Yes | Objective ID and version/SHA from Strategy or Brand Holotype Model |
| Full wordmark, primary logo asset, and exact tagline | Yes | Real files and exact copy; never placeholders or partial fragments |
| Logo theme and surface dimensions | Yes | Derive tokens independently of slide styling and supply target desktop/mobile sizes (including crop/avatar zones) |
| Project image routing config | Yes | Names the routed tool per image class and whether it runs web search |
| Target reader profile for live-size test | Yes | Cold readers matching the target audience |

If any required row above is missing or unreadable, return `HOLD: Research Required` and list the missing inputs before any research or generation begins.

**First identity:** where the business has no logo, wordmark drawing, tagline or palette yet, that is a fact to confirm, not a missing file. Record each as "none yet", keep the exact name and the brand objective as the fixed inputs, and make the absent parts something the options propose, labelled as proposals. A complete lockup then means every part this option set was asked to decide. **Surfaces:** list the places where people really meet this brand, physical ones included, and run the live-size test at the real size and material limits of the hardest ones. **Routing config:** where none exists, record which available tool is used for this image class and why, and use that record as the config.

## Objective Cascade

Every option set inherits its purpose from the upstream chain so design choices never drift into taste-only tinkering or rule-patching (see `stac-objective-setting` and `dispatch-quality-gate`):

1. **Brand objective (parent):** what the brand must establish in the target reader's mind, linked by `parent_objective_ref` (objective ID plus locked version or SHA-256).
2. **Lockup objective (STAC):** specific, testable, achievable, and consistent statement of what a cold target reader must recognize, read accurately, and feel when seeing the complete lockup on the live surface, plus `serves_parent` explaining how it serves the brand objective.
3. **Acceptance criteria (locked before generation):** observable pass/fail rubric (readability as one word/unit, live-size legibility on phone and desktop, stylistic craft, guardrail compliance, and meaningful stylistic differentiation) timestamped strictly before the first generation prompt runs.

## Procedure

Every step below states the objective it serves. Mechanical constraints are labelled explicitly as backstops.

### Step 1. Confirm inputs and routed tool
- **Objective:** ensure generation starts from verified brand assets and the project's approved image tool for this image class, so the team never wastes a run on the wrong tool or invented assets.
- Read the `Project image routing config`, a JSON file whose `routes` mapping gives each image class a `tool` and a `research_mode`. Record `routing_config_path`, `image_class`, the `routed_tool` read from `routes.<image_class>.tool`, and the research mode. The gate reads this same file; see [manifest format](../dispatch-quality-gate/references/manifest-format.md).
- If any required input or routing entry is missing, return `HOLD: Research Required`.
- *Labelled backstop:* the `tool_used` recorded at show must equal `routed_tool` from the config.

### Step 2. Lock the objective cascade and acceptance criteria before generation
- **Objective:** make "professionally stylish" and "works on live surfaces" testable before anyone sees a candidate, preventing post-hoc rationalization.
- Write the Objective Cascade Record using `stac-objective-setting` and lock the acceptance criteria with a timestamp earlier than any generation run.

### Step 3. Run generator-led reference research

Keep every reference and option inside the brand direction already decided upstream (strategy, personality, voice, tone and manner), and say beside the set which direction filtered it. Widen range only inside that direction.
- **Objective:** ground the visual options in current, professionally stylish design craft rather than generic default fonts or hand-picked free-font guesses.
- When the routed tool supports web search, instruct the routed generator itself to research current, stylish visual-identity and lockup references for the target aesthetic and category before generating options. When the routed tool cannot search the web, run structured reference research first (see `research-skills-before-iterating-output`) and attach the dated visual references to the brief.
- Save a **Research Record** listing dated sources, URLs or publication titles, and the concrete craft principles extracted (for example: stroke weight contrast, baseline alignment, letter spacing, negative space, and surface restraint).
- *Labelled backstop:* zero dated reference sources blocks generation and fails the show gate.

### Step 4. Hand the full brief and all real assets to the routed tool
- **Objective:** let the image tool design every part of the lockup in true visual relationship with the real logo, full wordmark, tagline, palette, and surface proportions.
- Assemble the delegation brief per `delegation-contract-enforcer` containing: the locked lockup STAC objective, the extracted reference craft principles, the full wordmark, the real primary logo asset file, the exact tagline, locked color tokens, and target surface dimensions.
- **Why fragment-only prompts are forbidden:** handing the image tool only a partial fragment (for example, half of a wordmark without the real logo and tagline) severs proportion, baseline alignment, stroke-weight contrast, and negative-space harmony, forcing manual compositing that looks stitched together and amateurish.
- Save a **Full-Brief Record** confirming `fragment_only: false`, `includes_full_wordmark: true`, `includes_logo_asset: true`, and `includes_tagline: true` (or explicit no-tagline confirmation).

### Step 5. Generate complete lockups only
- **Objective:** evaluate options as finished, real-world brand identities rather than unfinished pieces that require the owner to imagine how the parts fit together.
- Every option entering the pool must be a complete lockup with every required asset (logo, full wordmark, tagline, background/palette) in place.
- Save **Complete-Lockup Evidence** listing each option ID, its rendered file path, and verification that zero required assets are missing.

### Step 6. Run the pre-scoring stylistic-range check
- **Objective:** give the reviewer and owner genuine strategic choice across distinct, professionally stylish directions instead of minor variations of one look.
- Aim for about three genuinely distinct visual directions when supported. Adapt to the brief and evidence. Do not add weaker options to meet a number. Declare how each direction differs across concrete visual axes:
  1. **Type classification** grounded in the brand’s intended impression and reading context.
  2. **Construction** of the mark and its relationship to the name.
  3. **Weight and stroke contrast** appropriate for the intended size and audience.
  4. **Composition and negative space** in the actual placement.
  5. **Color and accent logic** from logo-specific evidence. Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.
- Run the **Range Check BEFORE scoring** any candidate. Reject near-duplicates (such as one typeface hand repeated at different weights or angles) before scoring. Explore further where a credible strategic alternative is missing.
- *Labelled backstop:* record the actual surviving directions and the visual axes that matter to this comparison. Explain how the brief and research justify each axis and how it distinguishes the work. A single meaningful axis can suffice. List each axis once and reject blank entries. Document why alternatives were excluded even if only one survives. An empty set, missing evidence or an unrejected near-duplicate fails the check. A lone survivor still needs the range record. Only an owner-decided design with the required dated record and exact-type code rendering qualifies for the separate `single_design` waiver.

### Step 7. Run live-size reader testing and a non-maker pick
- **Objective:** confirm that cold target readers read the lockup accurately and perceive it as professionally stylish at real display sizes, without maker bias.
- Preview surviving complete lockups at live desktop and mobile sizes (including platform crop and avatar exclusion zones; see `visual-template-and-token-gate` when rendering on a registered template).
- Score against the locked STAC criteria with cold target readers, run `generated-asset-acceptance-check` for text accuracy and craft defects, and obtain a **non-maker pick** (see `self-check-of-own-work`).
- Once one master lockup is approved, hand it to `brand-visual-lock-and-series-consistency` so every subsequent size, crop, or channel version derives from that single approved master.

## Output Specification

Emit a **Visual Identity Option Generation Packet** with these six records:
1. `Objective Cascade Record`: `brand_objective_ref`, `lockup_stac_objective`, `serves_parent`, `acceptance_criteria_locked_at`.
2. `Research Record`: `run_by_generator` (true/false), `research_date`, dated source list with URLs/titles, extracted craft principles.
3. `Full-Brief and Routed-Tool Record`: `image_class`, `routing_config_path`, `routed_tool`, `tool_used`, `fragment_only: false`, asset checklist (`full_wordmark`, `logo_asset`, `tagline`).
4. `Complete-Lockup Option Pool`: option IDs, file paths, `all_options_complete: true`, `missing_assets: []`.
5. `Pre-Scoring Range Check Record`: `checked_before_scoring: true`, `distinct_directions_count`, `distinct_axes`, per-option axis matrix, `near_duplicates_rejected: true`, `status: PASS`.
6. `Live-Size Reader Test and Non-Maker Pick Record`: desktop and mobile live-size previews, reader scores against locked STAC criteria, `generated-asset-acceptance-check` verdict, and non-maker reviewer pick.

## Cross-References
- `stac-objective-setting`: sets and locks the lockup STAC objective and acceptance criteria before generation.
- `research-skills-before-iterating-output`: governs dated external reference research before generating or iterating.
- `delegation-contract-enforcer`: structures the full brief and asset handoff to the generation seat or tool.
- `generated-asset-acceptance-check`: runs post-generation PASS / FIX / HOLD acceptance checks on returned assets.
- `self-check-of-own-work`: enforces independent non-maker review before showing options to the owner.
- `brand-visual-lock-and-series-consistency`: governs all downstream size, crop, and scene derivations after one master lockup is approved.
- `visual-template-and-token-gate`: checks design tokens and measured live safe zones when placing the lockup on templated surfaces.
- `dispatch-quality-gate`: mechanically enforces all five visual-identity show-packet checks before showing to the owner.

## Behaviour evals
See [evals/evals.md](evals/evals.md).

## Changelog
- v1.0.0 (2026-12-29): Initial release of Layer 1 `visual-identity-option-generation`.
  - Objective: ensure every visual-identity or logo-lockup option set reaching the owner looks professionally stylish, covers a genuinely different range of styles, and is complete with every asset in place, so the owner never has to steer generation himself.
  - Routing: the project's image routing config is the single source of tool choice, and the dispatch gate reads that config.
  - Fix record (missed objective and stage): a prior banner and lockup run missed this objective at the brief and generation stages due to (1) no reference research into current stylish craft (hand-picked free fonts looked basic), (2) using an unrouted generic image tool that produced one typeface hand at different weights, (3) fragment-only prompts omitting the real logo and tagline, and (4) no pre-scoring stylistic-range check.
