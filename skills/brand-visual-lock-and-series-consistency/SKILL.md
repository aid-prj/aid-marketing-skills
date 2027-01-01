---
name: brand-visual-lock-and-series-consistency
version: "1.0.4"
description: "Layer 1 brand-agnostic skill that keeps every size, scene, or wording version of a brand visual consistent with one approved master. Every version is derived from the approved master, never from another version, and checked side by side against it. The brief has three parts: invariants, scene, and lighting that keeps the product's true colour. The fixed description stays identical, and only one named slot changes per version. Returns HOLD: Research Required when a required input is missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

# Brand Visual Lock and Series Consistency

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
Skill slug: brand-visual-lock-and-series-consistency | Skill: Brand Visual Lock and Series Consistency | Skill version: v1.0.4 (2026-12-29, latest update 2027-01-02) | Layer: Layer 1 brand-agnostic domain capability (brand-agnostic, model-agnostic, tool-agnostic) | Scope: planning and checking the size, scene, and wording versions of one approved brand visual, such as a key visual, banner, social image, cover, or product scene.

**Visual source:** Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides. Keep the approved master intact.

Core objective: every version of a brand visual looks like the same brand and the same product as the one approved master, so a series does not drift a little more with each edit.

Scope statement: this skill produces only the Series Consistency Record at F3. It does not define the brand, build the visual packet, or run the final acceptance check. Every brand specific enters only through generic input slots: Brand Sheet, Brand Voice & House Style, Approved Master, Real Product Reference, and Version List.

### Boundaries with neighboring skills
| Skill | What it does | Boundary with this skill |
|---|---|---|
| `brand-holotype` | Builds the written Brand Holotype Model sheet | Supplies the brand sheet this skill reads. This skill does not define the brand. |
| `social-image-and-carousel-packet` | Builds the execution packet for banners, images, carousels, covers, and thumbnails, including the Brand Visual Lock invariants and the series check against previous posts | This skill supplies the master, the three-part brief, and the version plan that the packet carries. It does not restate the packet's format, text-layer, or safe-zone rules. |
| `generated-asset-acceptance-check` | Runs the acceptance gate on returned assets | Receives each version with its master and side-by-side result. |
| `delete-and-rebuild-rule` | Governs what happens to an output that fails a quality gate | A version that fails the side-by-side check is handled by that rule, not patched from another version. |

## STAC objective
Objective: before any version is made, the series has one locked STAC Objective Record from `stac-objective-setting`, written in its record format (Specific, Testable, Achievable, Consistent), so every version is judged against what the series must do for its reader.

- **S Specific:** the target reader of the series, the Perception Flow Model stage, the perception change from the current state to the target state, and exactly one Target CTA for the series.
- **T Testable:** the test method is the side-by-side check of each version against the approved master on the invariants, run before release, plus the reader test named in the record. A version that fails does not ship.
- **A Achievable:** the approved master, the brand sheet, and the real product reference available for this series.
- **C Consistent:** trace, in order, to Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, and the brief, each with source and date.

If the series has no STAC Objective Record, write it with `stac-objective-setting` before planning versions. If the objective is genuinely ambiguous, follow that skill's HOLD verdict.

## Required Evidence Inputs
1. **Approved Master (required):** the one approved visual that every version is derived from, with its approval record and date.
2. **Brand Sheet (required):** the written Brand Holotype Model sheet from `brand-holotype`, or an equivalent written brand sheet supplied by the brand owner, with its visual identity and do's and don'ts.
3. **Brand Voice & House Style (required for wording versions):** the approved wording rules and fixed strings, such as the exact logo string and product names.
4. **Real Product Reference (required when a product appears):** real photos of the product, packaging, and logo, with the product's true colour.
5. **Version List (required):** each planned version, its type (size, scene, or wording), and the one named slot it changes.
6. **STAC Objective Record (required):** the locked record for the series.

If a required input is missing, unapproved, or stale, stop and return **`HOLD: Research Required`**, naming each missing input. If the brand sheet is missing, point to `brand-holotype`. Never approve a master, invent a product detail, or treat an earlier version as the master. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: practitioner reports that edits made on top of earlier edits degrade logos, shapes, and proportions, and that a fixed description with one swapped line drifts less.
- Evidence labels (working record only): `[SUPPLIED]` an input provided by the requester; `[APPROVED]` a recorded approval of the master; `[CHECKED]` a side-by-side comparison result; `[MISSING]` a required input not supplied.
- Absent evidence is written `not supplied`, never filled in.

## F3 MANDATORY OUTPUT RULES

### Rule 1: One approved master
- **Objective:** every version starts from the same approved source.
- **Why It Matters:** each edit made on top of an earlier version degrades shape, logo, and proportions a little more, and the drift adds up across a series.
- **Guiding Principle:** approve one master per asset. Derive every size, scene, or wording version from that approved master, never from another version. A version whose source is another version is rejected, and it is made again from the master.
- **Example Implementation:** a square, a vertical, and a wide banner of one key visual are each derived from the approved key visual. The wide banner is not derived from the vertical banner.
- **Each size is made fresh:** to derive a version is to make a new picture composed for its size, with the approved master as its reference. It is never a crop, cut-out or stretch of the master or of another version. The [shared rule](../../docs/creative-decisions.md#one-picture-made-fresh-for-each-size) gives the details.

### Rule 2: Three-part brief
- **Objective:** the product and brand stay true while the scene changes.
- **Why It Matters:** a mood-only brief lets the product itself be reinterpreted.
- **Guiding Principle:** write the brief in three separate parts:
  1. **Invariants:** what must not change, such as proportions, print, material, the exact logo string, palette roles, and the product's true colour, taken from the Brand Sheet and the Real Product Reference.
  2. **Scene:** the setting, scale, placement, and any wording slot for this version.
  3. **Lighting:** the light of the scene, stated so that it keeps the product's true colour.
- **Example Implementation:** name the actual product shape, label print and logo string from the source. Choose the setting and lighting from the brief and show why they fit. Verify that the light preserves the product color.

### Rule 3: Fixed description, one named slot
- **Objective:** versions differ only where they are meant to differ.
- **Why It Matters:** rewriting the fixed description on every retry changes things that should stay the same.
- **Guiding Principle:** keep the fixed description identical, character for character, across the series. Change only one named slot per version, and name that slot in the Version List.
- **Example Implementation:** the fixed description of a character stays the same, and only the camera slot changes for the next version.

### Rule 4: Side-by-side check against the master
- **Objective:** each version is confirmed against the master before use.
- **Why It Matters:** a version can look fine alone and still differ from the master in logo, proportion, colour, or wording.
- **Guiding Principle:** place each version side by side with the approved master and compare every invariant from the brief. Record each invariant as matched or changed. Any changed invariant fails the version. A failed version is not repaired from another version; it is derived again from the master.
- **Example Implementation:** the wide banner is placed beside the approved key visual, and the logo string, proportions, and product colour are compared one by one.

### Rule 5: Manual fix count for AI assets
- **Objective:** show how much manual rework AI-generated assets still need, so a decision to widen AI use rests on recorded rework, not on confidence alone.
- **Why It Matters:** an asset can end approved after someone fixed its logo, colours, or fonts by hand, and the approval alone hides that work.
- **Guiding Principle:** for each AI-generated asset or version in the series, record whether it needed a manual fix, and count the manual corrections to logos, colours, and fonts separately. Record the count of AI assets that needed at least one manual fix beside the number of AI assets reviewed, as raw counts. An asset whose fix history is not supplied is recorded as not supplied, never as zero.
- **Other corrections:** logos, colours, and fonts are not the only things that get fixed by hand. Count a correction to any other invariant in the brief under that invariant's own name, in an extra column.
- **Example Implementation:** count the assets actually reviewed and those requiring manual fixes, then break down the corrections by logo, colour and font.

### Mandatory Structured Output Contract
```markdown
# Series Consistency Record
Series: <name> | Approved Master: <id, approval date> | STAC Objective Record: <version>
Risk tier: <from the shared visual final check, if recorded>

## Three-part brief
- Invariants: <list>
- Scene: <setting, scale, placement>
- Lighting: <scene light, keeping the product's true colour>

## Fixed description
<the fixed description, identical for every version>

## Versions
| Version | Type (size / scene / wording) | Derived from | Named slot changed | Side-by-side result vs master | Verdict |
|---|---|---|---|---|---|
| <id> | <type> | <master id, or other version id> | <slot> | <matched / changed invariants> | PASS / REJECT |

## Manual fix record (AI assets)
| AI asset or version | Manual fix needed (yes / no / not supplied) | Logo fixes | Colour fixes | Font fixes |
|---|---|---|---|---|
| <id> | <yes / no / not supplied> | <count> | <count> | <count> |

AI assets that needed at least one manual fix: <count> of <AI assets reviewed>

## Handoff
- To packet: social-image-and-carousel-packet
- To acceptance: generated-asset-acceptance-check
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Exactly one approved master is named, with its approval record.
2. Every version is derived from the master, and any version derived from another version is rejected.
3. The brief has the three parts: invariants, scene, and lighting that keeps the product's true colour.
4. The fixed description is identical across versions, and each version changes only one named slot.
5. Every version has a side-by-side result against the master.
6. The STAC Objective Record is present.
6a. Every AI asset has a manual fix record, with logo, colour, and font corrections counted, and the count of AI assets that needed manual fixes is shown beside the number reviewed.
7. Zero em dashes or horizontal bars, and Brand Holotype Model written in full.

## F5 Exclusions
- Defining the brand or writing the brand sheet.
- Building the execution packet, rendering images, or running the final acceptance check.
- Comparing a series against previous posts, which the packet's series check covers.

## Procedure
1. Collect the Required Evidence Inputs. Hold if any required input is missing.
2. Confirm the STAC Objective Record for the series.
3. Confirm the one approved master.
4. Write the three-part brief and the fixed description.
5. Plan each version from the master, changing only one named slot.
6. Check each returned version side by side against the master, and reject any version derived from another version or with a changed invariant.
6b. Record the manual fixes each AI asset needed (Rule 5).
7. Hand the record to `social-image-and-carousel-packet` and `generated-asset-acceptance-check`.

## Behaviour evals
See [evals/evals.md](evals/evals.md).

## Changelog
- v1.0.4 (2027-01-02): Rule 1 says that each size is a new picture made from the approved master as reference, never a crop or stretch. No text was removed.
- v1.0.1 (2026-12-29): Added Rule 5, the manual fix count for AI assets: each AI asset records whether it needed manual fixes, with logo, colour, and font corrections counted, and the record shows how many AI assets needed manual fixes beside the number reviewed.
- v1.0.0 (2026-12-29): Initial release. Single approved master for every version, three-part brief, fixed description with one named slot per version, and side-by-side check of each version against the master.
