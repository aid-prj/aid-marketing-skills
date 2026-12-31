---
name: foundation-order-gate
version: "1.2.1"
description: "Checks, before any brief, outline, or draft, that the foundation exists in order: Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, then the brief. Use before starting a brief or draft. Also checks that the brief has one STAC objective tied to a Perception Flow stage and one target action. Returns GO, GO with an inferred objective, or HOLD."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Foundation Order Gate

When a layer is missing, save the paused step and produce that layer in this reply, using current evidence and preserving accepted fields. Show the filled working sheet, what supports it and what remains open. Recheck and resume the requested work where permitted. A list of missing documents alone leaves this step unfinished. Distinguish approval of a direction from approval of related details, wording or release. See [run evidence](../../docs/run-evidence.md).

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** Save the calling stage. Build missing or stale layers and check provisional layers with their own skills in order (Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, brief). Write the objective and scoring anchors before drafting. Report what was built and assumed. Assess GO on the actual evidence. Continue drafting separately from clearance.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The current Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, and the brief, each with its version or date.

**Outputs**
- A pass or fail for the foundation order, and whether the brief carries one STAC objective tied to a Perception Flow stage and exactly one Target CTA.

**Failure behaviour**
- For a missing or out-of-order layer, build the prerequisite first and resume working drafts. Keep actual clearance pending.
- If the objective is missing or not testable, fail the gate and name the missing part.

## F1 Header block
Skill slug: foundation-order-gate | Skill: Foundation Order Gate | Skill version: v1.2.1 (2026-12-29) | Layer: Layer 1 brand-agnostic gate | Scope: every brief, locked deliverable objective, outline, or first draft of a reader-facing deliverable, including one-off and visual deliverables outside any numbered chain, in any project.
Core objective: every brief and draft rests on the decisions that come before it, and carries an objective that can be tested on every draft before it ships. A draft made without its foundation invents strategy, audience, or intended perception change on the spot, and a score made without a locked objective can be argued after the fact.
Scope statement: this skill checks order, presence, and objective quality. It does not build strategy, the Canonical Quadrant, the Brand Holotype Model, the Perception Flow Model, or the brief; it sends the work back to the stage that does. It does not define the STAC objective format; that format is defined by `stac-objective-setting` v1.0.0. Every project specific enters only through generic input slots: Foundation Records, Brief or Deliverable Request, Objective Record, Scoring Plan, and Owner for confirmation.
Use the version of `stac-objective-setting` that is installed in this library, whatever version number is written in this file.

### Why each layer comes before the next
| Order | Layer | Why it must come before the next layer |
|---|---|---|
| 1 | Strategy | Decides which business problem marketing will solve, for which target, and what will not be done. Without it, every later layer optimizes for a goal nobody chose. |
| 2 | Canonical Quadrant | Turns the strategy into four connected choices (source of sales growth, unique function or resource, benefit, target defined by desire) with each link argued. The brand definition needs these choices fixed, or it describes a brand with no chosen direction. |
| 3 | Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) | Fixes the brand as one definition that every later expression is judged against, including who the Target Reader is. The Perception Flow Model needs a defined brand and reader before it can design how that reader's perception should change. |
| 4 | Perception Flow Model (パーセプションフロー・モデル, 音部大輔) | Designs the perception the reader should hold at each stage, from the current state through to advocacy. A brief needs this, because a deliverable's objective is one perception change at one stage of this flow. |
| 5 | Brief | Tells the maker of one deliverable which reader, which Perception Flow Model stage, which perception change, and which one Target CTA. Drafting starts only after the brief is locked. |



## Foundation modes (v1.2.0)

The linear order stays the default for new brands and strategy-change cascades. Two further modes, Annual Plan Mode and Upward Discovery Mode, each with an entry condition, a required record, a mode check script and test hooks T-F to T-J, are defined in [references/modes.md](references/modes.md). Read it before Step 1 whenever the brand already exists or a 4P breakthrough is reported.

For a brand build, check [the six strategy decisions and market → target → benefit](../../docs/Marketer_Problem_Spectrum_Chain_Router_v6.md#0b-strategy-before-every-brand-sheet) before the sheet. A status label alone cannot pass.

## Required Evidence Inputs
1. **Foundation Records (required):** the current saved records for each layer, each with its version or date and its status (locked, provisional, or marked stale): the Strategy record, the Canonical Quadrant, the Brand Holotype Model sheet and its check result, and the Perception Flow Model sheet.
2. **Brief or Deliverable Request (required):** the deliverable type, channel and placement, and the chain and stage or one-off deliverable route that is about to write the brief, outline, or draft.
3. **Objective Record (required when a brief or objective already exists):** the objective, the Perception Flow Model stage, the target perception change, the Target CTA, and the pass criteria.
4. **Scoring Plan (required before drafting):** the scoring dimensions to be used after drafting, with their levels.
5. **Owner for confirmation (required):** the role that confirms an inferred objective or decides a held case.

If input 1 cannot be inspected at all, return `HOLD: Research Required` and name where the foundation records are kept. Never assume a layer exists because the request sounds confident.

## F2 Source pin and evidence discipline
- Basis: the bottom-up foundation order (Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, brief), and the rule that defining the objective is the most important step of any creative output, with scoring criteria derived from that objective and locked before drafting.
- The Brand Holotype Model and the Perception Flow Model are from 音部大輔『The Art of Marketing マーケティングの技法』（宣伝会議, 2021）. Always write both names in full.
- Evidence labels (working record only): `[SUPPLIED]` a dated record; `[INFERRED]` an objective inferred from common sense; `[MISSING]` a required layer or field not supplied.
- A blank field, a placeholder, an oral description, or a record marked stale or provisional counts as missing for a locked deliverable.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Step 1: Check the foundation in order
- Walk the layers in order 1 to 5. For each layer, record present, missing, stale, or provisional, with the record name and date.
- Stop clearance at the first missing, stale or provisional layer. Keep its HOLD. For the draft, use a current provisional layer once, build the remaining layers in order and resume the calling stage without waiting. A pending approval by itself never triggers another rebuild. Later layers cannot repair an earlier gap, and a later layer built on a gap is itself provisional.

**Minimum valid artifact per layer**

| Layer | Minimum valid artifact |
|---|---|
| Strategy | A locked strategy record with the business problem, the target, the chosen direction, and owner approval. |
| Canonical Quadrant | The four choices and the purpose filled, each link between them argued, and the quadrant locked or saved with the strategy record. |
| Brand Holotype Model | A written Brand Holotype Model sheet that has passed its check, naming the Target Reader. |
| Perception Flow Model | A locked Perception Flow Model sheet with the objective, the states and their intended perceptions, and its reality check record. |
| Brief | One locked brief or locked deliverable objective for this deliverable, meeting Step 2. |

### Step 2: Check the objective
- The objective is written in the STAC format defined by `stac-objective-setting` v1.0.0. This gate checks that the objective record follows that format and does not restate it.
- In addition, the objective record names: the Target Reader from the Brand Holotype Model; the one Perception Flow Model stage the deliverable serves; the target perception change, from the current perception to the intended perception, in words the reader would use; exactly one Target CTA; and the pass criteria that a person, a simulated reader, or an AI judge can run on a draft with a clear pass or fail.
- **Locked before drafting.** The objective and its pass criteria are written and locked before outlining or drafting. They are not rewritten after seeing the draft. If the objective must change, write a new dated version, and any draft built on the old version is discarded and made again from scratch.
- **Declared or inferred.** If the objective or Perception Flow Model stage is not stated in the request but is obvious from common sense, given the deliverable type, placement, and surrounding chain or one-off route, infer it, mark it `inferred` with a one-line reason, and continue only when Layer 4 is locked. **No inference substitute for a locked record:** an inferred Perception Flow Model stage never substitutes for a locked Perception Flow Model record (Layer 4). If the Perception Flow Model record is missing, partial, provisional, or stale, return `HOLD: Foundation Missing` even when the stage seems obvious from context.

### Step 3: Check that scoring comes from the objective
- Before drafting, each scoring dimension is written as observable reader evidence tied to the objective: what the Target Reader would understand, believe, or do. Examples: "can retell the point to their boss in one sentence", "copies the starter prompt". Vague adjectives such as "clear" or "engaging" are not evidence.
- Each dimension has anchored levels, at least for 3, 4, and 5, describing what the reader evidence looks like at that level for this objective, so two scorers would agree.
- After scoring, each score quotes the evidence from the draft or from the reader-simulation responses that justifies it. A score with no quoted evidence counts as 0 for that dimension.
- If the scoring dimensions or anchors are not written before drafting, return `HOLD: Scoring Criteria Not Locked` and write them before drafting starts.

### Step 4: Decide
| Verdict | When | What happens |
|---|---|---|
| GO | Layers 1 to 4 present and current, and the brief objective meets Step 2 and Step 3 | The brief or drafting stage proceeds. |
| GO (objective inferred) | As GO, but the objective was inferred | Proceeds, with the inferred objective and its reason recorded in the brief and passed to scoring. |
| HOLD: Foundation Missing | A layer is missing, stale, or provisional | Record the missing layer, its record and producing stage. Build it and resume a working draft. Hold release until verified and approved. |
| HOLD: Objective Not Testable | The foundation is present, but the objective cannot be put in the required format, names no Perception Flow Model stage, or has no pass criteria, and cannot be inferred | Return to the brief stage to write the objective. |
| HOLD: Scoring Criteria Not Locked | Dimensions or anchored levels are not written before drafting | Write and lock them before drafting. |

Crisis exception: a live incident response is never delayed by this gate. Record the missing layers and check them after stabilization.

Never invent a missing layer, reader, or objective to keep the work moving.

### Output record
```markdown
# Foundation Order Record
Deliverable: <name> | Type: <type> | Chain and stage: <chain, stage> | Date (JST): <date>

| Order | Layer | Record | Version or date | Status |
|---|---|---|---|---|
| 1 | Strategy | | | |
| 2 | Canonical Quadrant | | | |
| 3 | Brand Holotype Model | | | |
| 4 | Perception Flow Model | | | |
| 5 | Brief | | | |

Objective: <one sentence> | Format check against stac-objective-setting: pass / fail
Target Reader: <from the Brand Holotype Model> | Perception Flow Model stage: <stage>
Target perception change: <from -> to> | Target CTA: <one action>
Pass criteria: <checks with pass or fail> | Locked before drafting: yes / no | Declared / inferred (reason)
Scoring dimensions as reader evidence, with anchored levels 3 / 4 / 5: <list>

Verdict: GO | GO (objective inferred) | HOLD: Foundation Missing | HOLD: Objective Not Testable | HOLD: Scoring Criteria Not Locked
Missing layer and producing stage: <if held>
```
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Layers were checked in order, and the first gap is named.
- The objective names the Target Reader, one Perception Flow Model stage, the perception change, and exactly one Target CTA, or is marked inferred with a reason.
- Pass criteria and scoring anchors were locked before drafting.
- Brand Holotype Model and Perception Flow Model are written in full.

## F5 Exclusions
- Does not create or change any foundation layer or brief.
- Does not score drafts; it checks that scoring is set up to be derived from the objective.
- Does not define the STAC format.

## F6 No additions rule
Only the Foundation Order Record. No draft copy, no strategy advice, no new layers.

## F7 Deviation classes
- Minor: record wording. Record it.
- Major: passing a brief or draft while a layer is missing, rewriting locked criteria after seeing the draft, or inventing a missing layer. Not allowed.

## F8 Reader layers
The record is a working record. A hold is explained to the owner in plain language: which layer is missing, why it matters for this deliverable, and which stage produces it.

## F9 Internal self-check gate
Run F4 before returning the verdict.

## F10 Test hooks
- T-A: Strategy, Canonical Quadrant, and Brand Holotype Model are locked, but no Perception Flow Model sheet exists. A campaign brief is requested. Verdict HOLD: Foundation Missing, naming the Perception Flow Model and the stage that produces it.
- T-B: All layers present. An article request has no stated objective, but it is clearly a first-touch explainer meant to make readers try a starter prompt. The objective is inferred, marked `inferred` with a reason, and the verdict is GO (objective inferred).
- T-C: All layers present. The objective reads "introduce the new feature" and no pass criteria exist. Verdict HOLD: Objective Not Testable.
- T-D: Objective and pass criteria locked, but scoring dimensions are "clear" and "engaging" with no anchors. Verdict HOLD: Scoring Criteria Not Locked.
- T-E: A draft scored 4 on one dimension with no quoted evidence. That dimension is recorded as 0.

## F11 No leakage
No internal framework IDs, private file paths, client names, personal names, or brand taglines.

## F12 Custody
- Maintainer: the maintainer of the shared skill library
- Target Repo: `aid-prj/aid-marketing-skills`

## Procedure
1. Collect the foundation records, the request, the objective record, and the scoring plan.
2. Check the layers in order (Step 1).
3. Check the objective (Step 2) and the scoring setup (Step 3).
4. Decide and write the Foundation Order Record (Step 4).

## Handoff Contract
### Upstream Inputs
- Strategy and Canonical Quadrant records, the Brand Holotype Model sheet and check result, the Perception Flow Model sheet, and any existing brief or objective record.
### Downstream Handoffs
- Brief and objective stages: the verdict and the objective record.
- Scoring and reader-test skills and the output score ledger: the locked objective, pass criteria, and scoring anchors.
- The stage that produces a missing layer, when held.

## Changelog
- v1.2.0 (2026-12-29): Objective: keep the linear foundation order for new brands and strategy-change cascades, while an existing brand can reuse its locked Brand Holotype Model DNA in an annual plan and a 4P breakthrough can trigger an upstream review. Added Annual Plan Mode and Upward Discovery Mode, each with an entry condition, a required record and test hooks T-F to T-J, plus the mode check script. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 141-143, 153.
- v1.1.0 (2026-12-29): Extended scope and Input 2 to cover one-off and visual deliverables outside numbered chains. Clarified that an inferred Perception Flow Model stage never substitutes for a locked Perception Flow Model record; a missing, partial, provisional, or stale Layer 4 record always returns `HOLD: Foundation Missing`.
- v1.0.1 (2026-12-29): Points to `stac-objective-setting` v1.0.0 by slug now that it is in the library, replacing the "planned slug" wording. No change to the gate's checks.
- v1.0.0 (2026-12-29): Initial release of the bottom-up foundation order gate with minimum valid artifacts per layer, the objective check in the STAC format defined by stac-objective-setting, declared or inferred marking, objective-derived scoring checks, and HOLD behavior for missing layers.

## Skills Executed
- `objective-first-rule-refactoring`: PASS: each step states the objective it serves.
