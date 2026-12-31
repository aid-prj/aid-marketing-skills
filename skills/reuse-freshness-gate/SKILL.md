---
name: reuse-freshness-gate
version: "1.0.1"
description: "Layer 0 universal meta-process that checks anything decided or made in the past against the current upstream strategy at the moment it is about to be applied, reused, copied, or acted on. Returns Fresh, Possibly Stale, or HOLD: Research Required for each item, including previously approved or locked items. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. Use before reusing anything decided or made in the past."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Reuse Freshness Gate

Compare the item with the actual decisions it used. Reuse supported work as is. A newly reconstructed record can support a draft without conferring approval. Keep a hold for live use until the relevant evidence is verified. See [run evidence](../../docs/run-evidence.md).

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The past item about to be reused, and the current upstream strategy with its date.

**Outputs**
- Fresh, Possibly Stale, or HOLD: Research Required, for each item.

**Failure behaviour**
- If upstream strategy changed after the item was made, HOLD it.
- A previously approved or locked item is not exempt.
- If the upstream date cannot be checked, do not mark the item Fresh.

## F1 Header block
Skill slug: reuse-freshness-gate | Skill: Reuse Freshness Gate | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: any past decision, rule, template, approved packet, draft, note, output, or instruction in any domain, before it is applied again.
Core objective: nothing from the past enters current work unless it still agrees with the upstream decisions it depends on.
Trigger: immediately before a past item is put on a live surface, included in an instruction, handed to another person or process, used as an input to a new deliverable, or acted on as a remembered rule or prior instruction.
Scope statement: this skill produces only the Reuse Freshness Record at F3. Most quality checks run when something is created. This gate runs when something from the past is applied, because an item that was right when it was made can be wrong after the strategy above it changes. Every project or domain specific enters only through explicit generic input slots: Reuse Item, Intended Use, Current Upstream Inputs, Prior Revalidation Records, Originating Process, and Owner for confirmation.

### Boundaries with neighboring skills
| Skill | Trigger | What it decides or does | Boundary with this skill |
|---|---|---|---|
| reuse-freshness-gate (this skill) | A past item is about to be applied or reused | Checks that one item against the current upstream inputs and returns Fresh, Possibly Stale, or HOLD | Checks at the point of reuse. Does not map every downstream dependency, rebuild deliverables, or change the production system. |
| Upstream change dependency cascade (upstream-change-dependency-cascade), maintained separately from this library | An upstream input changes | Maps all downstream dependencies and updates them from the top down | Works forward from a change across all affected work. This skill works backward from one item at the moment of reuse and catches items the cascade has not yet reached. If reuse reveals that several items depend on the same changed input, hand that change to the cascade. |
| `delete-and-rebuild-rule` | A deliverable fails a quality gate or receives substantive feedback | Fixes the upstream process, archives the failed output, and regenerates the deliverable from scratch | This skill only decides whether a past item may still be used. If a Possibly Stale item cannot be revalidated and the deliverable containing it fails review, hand it to `delete-and-rebuild-rule`. |
| `feedback-to-system-loop` | A person gives feedback or a check finds a flaw | Turns the feedback into a lasting improvement to the production system | This skill handles the immediate reuse decision. If stale items keep reaching reuse, send that pattern to `feedback-to-system-loop` to improve the system. |

## Required Evidence Inputs
1. **Reuse Item (required):** the past item, its type, its origin date, and the upstream inputs it was based on.
2. **Intended Use (required):** where and how the item will be applied, and whether it would reach a live surface.
3. **Current Upstream Inputs (required):** the current versions of every upstream input the item depends on, such as strategy, mission, target audience, positioning, Brand Holotype Model, or voice, each with its latest change date or version.
4. **Prior Revalidation Records (optional):** dated records showing that the item was previously checked against later upstream inputs.
5. **Originating Process (required):** the skill or process that created the item and can revalidate it.
6. **Owner for confirmation (required):** the role that decides among revalidated options and is told when a stale item was about to reach a live surface.

If a required input is missing or unconfirmed, stop and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Do not apply the item while it is on hold. Never invent origin dates, upstream versions, or revalidation records. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: reuse freshness standard (2026-12-29): past items are checked against current upstream inputs when they are applied, not only when new content is generated.
- Evidence labels (working record only): `[SUPPLIED]` a dated item or upstream input provided by the requester; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a comparison of recorded dates, versions, or content; `[MISSING]` a required input not supplied.
- Use the current upstream inputs as the authority. An earlier approval shows only that the item was acceptable at that time.
- If dates alone cannot show which came first, compare recorded versions or content. If the order is still unknown, treat the item as Possibly Stale.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Rule 1: Check every past item before applying it
- **Objective:** Current work reflects current decisions.
- **Why It Matters:** A past item can carry an outdated decision into a live surface, a handoff, or a new deliverable without anyone noticing.
- **Guiding Principle:** Run this gate immediately before applying any past item, regardless of how recently it was made.
- **Example Implementation:** Before reusing a template from an earlier project cycle, identify the template, its origin date, and the strategy and audience it was written for.

### Rule 2: Compare with every relevant upstream input
- **Objective:** Detect changes in the reasons the item was created.
- **Why It Matters:** An item can remain factually unchanged while the audience, positioning, or goal it served has changed.
- **Guiding Principle:** Compare the item's origin date with the latest change to each upstream input it depends on. If any relevant input changed later, mark the item `Possibly Stale`, unless a recorded revalidation already checked it against all current versions. Also mark it `Possibly Stale` if its content contradicts a current upstream input.
- **Example Implementation:** A profile description written before the target audience changed is `Possibly Stale`, even if the description itself contains no factual error.

### Rule 3: Hold possibly stale items
- **Objective:** Prevent possibly stale items from being used.
- **Why It Matters:** Once an item is published or handed on, correcting it takes more effort and may not reach everyone who saw it.
- **Guiding Principle:** Do not apply a `Possibly Stale` item. Pause any action already in motion that carries it, mark the gap with a visible placeholder, and return the item to its Originating Process for revalidation.
- **Example Implementation:** Hold a queued announcement that uses an old positioning statement, replace its place in the working queue with a placeholder, and ask the originating process to revalidate it.

### Rule 4: Record why a fresh item may proceed
- **Objective:** Make each reuse decision traceable.
- **Why It Matters:** A short record lets the next person see what was checked and when.
- **Guiding Principle:** Proceed only with a `Fresh` item, and record one line explaining why it is fresh.
- **Example Implementation:** "Origin after last upstream change" or "Revalidated on <date> against <inputs and versions>."

### Rule 5: Check the reasons, not the label
- **Objective:** Keep approved and locked items consistent with current decisions.
- **Why It Matters:** A locked label can make people assume that an item needs no further check.
- **Guiding Principle:** Apply the same check to locked, approved, and previously published items. Locking protects a decision from casual re-debate; it does not preserve the decision after the reasons for it change.
- **Example Implementation:** A locked tagline is checked like any other past item before it is placed on a new page.

### Rule 6: Inform the owner when a live use was stopped
- **Objective:** The owner knows what was paused and what happens next.
- **Why It Matters:** A silent pause can delay work or lead someone else to apply the same item.
- **Guiding Principle:** When a stale item was about to reach a live surface, record a plain-language notice for the Owner for confirmation stating what was caught, what was paused, and what happens next. Creative choices among revalidated options stay with the owner.
- **Example Implementation:** "The earlier welcome text was not added to the page because the target audience changed. It has gone back for review."

### Mandatory Structured Output Contract
```
# Reuse Freshness Record
| Item | Origin date | Upstream inputs | Latest upstream change | Verdict | Action |
|---|---|---|---|---|---|

## Revalidation Handoff
- <item>: <Originating Process> / <upstream inputs that changed> / <paused action and placeholder>

## Owner Notice
- <plain-language notice, or none>
```

Verdict is one of `Fresh`, `Possibly Stale`, or `HOLD: Research Required`. Write "none" under Revalidation Handoff when every item is Fresh.

END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | Required inputs supplied; otherwise `HOLD: Research Required` |
| 2 | Coverage | Deterministic | Every past item about to be applied has one record, including locked and approved items |
| 3 | Comparison | Deterministic plus judgment | Every relevant current upstream input compared by date or version and by content |
| 4 | Hold | Deterministic | No `Possibly Stale` or held item applied; actions carrying it paused |
| 5 | Fresh record | Deterministic | Every `Fresh` item has a one-line reason |
| 6 | Owner notice | Deterministic | Notice recorded when a stale item was about to reach a live surface |
| 7 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not map all downstream effects of an upstream change.
- Does not rebuild deliverables or change the production system.
- Does not replace domain-specific rules that restrict reuse, such as limits on repeating quoted evidence.
- Does not publish, approve release, or choose among revalidated creative options.
- Does not choose or recommend models, vendors, or tools.

## F6 No additions rule
Only the Reuse Freshness Record at F3, in its section order. No extra commentary sections and no tool recommendations.

## F7 Deviation classes
- D1: Applying a past item without running this gate.
- D2: Applying an item while a required input is missing.
- D3: Skipping the check because an item is locked or was previously approved.
- D4: Applying a `Possibly Stale` item before revalidation.
- D5: Marking an item Fresh without recording the reason.
- D6: Omitting the owner notice when a stale item was about to reach a live surface.
- D7: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Reuse Freshness Record with its sections, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F10 Test hooks
- T1: Current Upstream Inputs missing: returns `HOLD: Research Required` and does not apply the item.
- T2: A template created after the latest change to every upstream input it depends on, and consistent with them: `Fresh`, with a recorded reason.
- T3: A locked tagline created before the target audience changed: `Possibly Stale`, held, and returned to its Originating Process.
- T4: A past item was revalidated after the latest upstream change: `Fresh`, citing the revalidation record.
- T5: A stale item is already queued for a live page: the action is paused and an owner notice is recorded.
- T6: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the verdict tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/reuse-freshness-gate/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs. Stop with `HOLD: Research Required` if any required input is missing. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Identify each past item, its origin, and the upstream inputs it depends on.
3. Compare each item with the current upstream inputs and any prior revalidation.
4. Record `Fresh` items with a reason, or hold `Possibly Stale` items and return them for revalidation.
5. Record an owner notice if a stale item was about to reach a live surface.
6. Run the F4 self-check and hand off the Reuse Freshness Record.

## Handoff Contract
### Upstream Inputs
- Requester or calling skill: Reuse Item, Intended Use, Current Upstream Inputs, optional Prior Revalidation Records, Originating Process, and Owner for confirmation.
- Trigger: a past item is about to be applied, reused, handed on, or acted on.

### Downstream Handoffs
- Calling skill or requester: receives the Reuse Freshness Record and applies only `Fresh` items.
- Originating Process: receives each `Possibly Stale` item for revalidation against current upstream inputs.
- Owner for confirmation: receives the notice for any stale item stopped before a live surface.
- Neighboring skills: receive work only as described in the boundary table at F1.

## Worked Example (brand-agnostic)
Illustrative example only. A community learning center wants to reuse last season's course description on its registration page.
1. The description was written in March for adult beginners. The center changed its target audience in June to include teenagers.
2. The description is `Possibly Stale`. It is not added to the page, and the page draft shows a placeholder.
3. The process that wrote the description revalidates it and returns a version for the current audience.
4. The gate records the returned version as `Fresh`, with the revalidation date and the current audience input. The center's coordinator is told why the earlier description was paused.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 gate that checks past items against current upstream inputs before reuse, with boundaries against the upstream change cascade, delete and rebuild, and feedback-to-system loop.

## Skills Executed
- reuse-freshness-gate v1.0.0: PASS
