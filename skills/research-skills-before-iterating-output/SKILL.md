---
name: research-skills-before-iterating-output
version: "1.2.0"
description: "Layer 0 universal meta-process, run as a periodic step in every creative output chain (articles, slides, social posts, copy, taglines, visuals, offers). Before a creative stage drafts, and again after its QA and reader tests, it checks whether the skills behind the output need a craft research refresh, using objective triggers: a result below its release bar, repeated rework of the same output, repeated shortfalls on the same score dimension in the output score ledger, or new reader or user feedback. A missing research record holds the output (HOLD: Research Required) before showing it; a stale existing receipt may be queued for the weekly rotation. When an inline refresh is due, it stops rewording the output, inventories the skills behind it, researches best practice from three source families, rebuilds the skill brand-agnostically, regenerates the output from scratch, and writes a dated research receipt next to the skill. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Research Skills Before Iterating Output (Craft Research Refresh)

## F1 Header block
Skill slug: research-skills-before-iterating-output | Skill: Research Skills Before Iterating Output (Craft Research Refresh) | Skill version: v1.2.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every chain stage or one-off deliverable route that produces or scores a creative or visual output, in any domain.
Core objective: quality should compound from one chain run to the next. When an output falls short, the cause is usually the skill that produced it, not the wording of the latest draft. This step improves the skill, so every later output of that skill gets better, not only the one in front of us.
Scope statement: this skill produces only the Refresh Decision Record and, when a refresh runs, the dated Research Receipt at F3. It decides whether the skills behind a creative output need new craft research, runs that research when they do, and records the result so the next run can see it. Every project or domain specific enters only through explicit generic input slots: Creative Output and its Objective Anchor, Producing Skills and their versions, QA and reader-test results, Output Score Ledger rows, Feedback Items, Research Receipts, Freshness Window, and Project Overlay Rules.

### Boundaries with neighboring skills
| Skill | What it does | Boundary with this skill |
|---|---|---|
| `output-score-ledger` | Records every scored output with its objective anchor, dimension scores, and shortfalls | Supplies the evidence for repeated shortfalls. This skill reads the ledger and writes back which refresh, if any, was triggered. |
| `root-cause-before-action` | Traces one flagged flaw to its cause | Runs first on a single failure. This skill takes over when the cause is a missing or weak stage in the skill, or when the same shortfall keeps coming back. |
| `delete-and-rebuild-rule` | Discards a failed output and regenerates it from scratch after the upstream fix | This skill supplies the upstream skill fix. The failed output is then discarded and regenerated under that rule, never patched. |
| `feedback-to-system-loop` | Turns feedback into a lasting process improvement | Feedback that names a quality of the output, such as "reads like a summary", is a refresh trigger here. |
| `reuse-freshness-gate` | Checks a past item against current upstream inputs before reuse | A research receipt is itself a past item. Before a receipt is trusted as current, it passes that gate against the latest upstream strategy. |
| `pre-flight-skill-discovery` | Inventories existing skills before building | Used inside the refresh to inventory the skills behind the output. |

## Required Evidence Inputs
1. **Creative Output and Objective Anchor (required):** the output, its type, the chain and stage, and its objective anchor: the Perception Flow Model stage it serves, the perception change it should cause, and the Target CTA. If the anchor is missing, take it from the output's ledger row, where it may be marked declared or inferred.
2. **Producing Skills (required):** the skills and versions that produced or scored the output.
3. **QA and reader-test results (required at the check after QA):** verdicts and scores from the chain's own checks and reader tests.
4. **Output Score Ledger rows (required when a ledger exists):** earlier rows for the same output and for the same producing skill.
5. **Feedback Items (optional):** any feedback on this kind of output since the last receipt, from paying clients and from free readers and users alike (comments, replies, issues, feedback forms, and places where users got stuck trying a prompt or skill).
6. **Research Receipts (required to judge staleness):** the latest dated receipt beside each producing skill, if one exists.
7. **Freshness Window (optional):** a project setting for how long a receipt stays current. If none is set, staleness is judged only by the evidence conditions in Trigger 5.
8. **Project Overlay Rules (optional):** project-specific settings such as rotation cadence or which feedback sources count, supplied as input and never written into this skill.

If input 1 or 2 is missing, return `HOLD: Research Required`, naming what is missing. **First-of-type rule:** when a deliverable type has no prior dated research receipt for its producing skills (for example, a profile header, banner, or new visual format), pre-design best-practice research with cited sources is required before the first design iteration (return `HOLD: Research Required` until that receipt is recorded). T5 queue-only behavior stays for repeat runs of a deliverable type that already has a receipt.

## F2 Source pin and evidence discipline
- Basis: the Layer 0 meta-process first used on 2026-12-29, when repeated tagline rounds kept producing lines that read like summaries. Research into open-source AI copywriting skills, classic copywriting, and Japanese copywriting practice found the missing stages, the copy skill was rebuilt, and the regenerated lines scored higher with cold readers.
- Evidence discipline:
  1. **Real sources only.** Every lesson cites a source that was actually read, with its URL or publication details. Never invent a quote, a source, or a score. Mark anything that could not be verified.
  2. **Lessons as objectives.** Each lesson is stated as the reader objective it serves and why it makes the reader's experience clearer, richer, or more trustworthy, not as a copied checklist.
  3. **Simulated readers are labelled.** Before and after reader-test scores from simulation are marked as simulated.
  4. **Model-agnostic and tool-agnostic.** No step depends on one AI model or one tool.

## F3 MANDATORY OUTPUT RULES

### Step 1: Place the check at two points in every creative chain
- **Before drafting (pre-draft check).** Objective: do not spend a drafting or design round on a skill whose craft is unknown, stale, or failing. Read the receipts and ledger rows of the skills the stage or one-off route will use. If this deliverable type has no prior research receipt for its producing skills (first-of-type), run best-practice research with cited dated sources before the first design iteration and record the Research Receipt. If T1 to T4 fire, refresh the skill first, then draft. If only T5 fires on a repeat deliverable type that already has a prior receipt, note the skill for the weekly rotation queue and draft with the current skill.
- **After QA and reader tests (post-QA check).** Objective: learn from this run before the next one. Read this run's scores, ledger row, and any new feedback. If T1 to T4 fire, refresh the skill, then regenerate the output from scratch and score it again. If T5 fires, record the queued refresh in the ledger; T5 alone never discards or regenerates the output. Before any output is shown or published, the run manifest must record completed research (status done, a date, and sources). A current existing receipt cited by the deliverable counts. If there is no research record, return `HOLD: Research Required`, complete the research, and do not show the output.
- Both checks write a Refresh Decision Record, even when no refresh is due, so the next run can see that the check happened.

### Step 2: Decide with objective triggers
An inline refresh inside a live chain run is due for a producing skill only when T1, T2, T3, or T4 holds. Those triggers are evidence that the skill, not the draft, is the limit.

| # | Trigger | Why it shows the skill is the limit |
|---|---|---|
| T1 | The output's QA or reader test falls below its release bar (for a 30-point rubric: below 27/30, or any dimension below 4/5; for a reader test: below its own pass bar) | The skill, run as written, did not reach the minimum readers need. |
| T2 | The same output has been reworked in two or more rounds and still falls short or still draws the same complaint | More rounds through the same skill produce polished versions of the same flaw. |
| T3 | The output score ledger shows the same dimension below 5/5 on two or more scored outputs from the same skill since that skill's last receipt, or on two rounds of the same output | A repeated shortfall on one dimension, even above the release floor, means the skill is missing something that 30/30 needs. |
| T4 | New feedback, from clients or from free readers and users, names a quality of this kind of output rather than a one-off fix | Readers are reporting a gap the skill does not yet handle. |
| T5 | The skill has no research receipt, or its receipt is stale: older than the project's Freshness Window, older than new feedback on its outputs, older than a change to the upstream strategy, audience, or Perception Flow it serves, or marked Possibly Stale by `reuse-freshness-gate` | The craft behind the skill has not been checked recently against current knowledge. Queue only on repeat deliverable types that already have a prior receipt; for a first-of-type deliverable with no prior receipt, pre-design best-practice research is required before the first design iteration. |
| T6 | A scheduled rotation set by the project reaches this skill, outside a live chain run | Periodic research keeps skills current even when no failure has been recorded yet. |

**Queued refresh (T5).** Objective: a live chain run keeps moving, and research that no failure demands happens in the weekly rotation. Add the skill to the weekly rotation queue by writing `refresh queued: no/stale receipt` and the skill name in the `Refresh triggered` column of the output score ledger. If T5 was found before drafting, carry that note to the ledger row written after scoring. The ledger rows are the weekly rotation queue; the weekly rotation reads them and takes each skill once. The run then carries on with the current skill only if the deliverable cites an existing research receipt. If no research record exists, return `HOLD: Research Required` before showing or publishing it. If T1 to T4 also fire for the same skill, run the inline refresh; its new receipt also clears the queued item. A skill leaves the queue when a newer research receipt is written beside it. This queue does not change `reuse-freshness-gate`: a past item that no longer matches the upstream strategy is still checked there.

If no trigger holds, record `No refresh due`, name the receipt date checked, and return control to the chain. Do not research for its own sake.

### Step 3: Run the refresh
1. **Stop iterating the output.** Do not trim, patch, or reword the current draft.
2. **Name the failure pattern** in one sentence, tied to the objective anchor: which perception change or Target CTA the output failed to cause, and on which dimension.
3. **Inventory the skills** that touch this output (`pre-flight-skill-discovery`). For each, note what it does and does not do, and trace the failure pattern to the missing stage.
4. **Research the craft from three source families,** with real sources:
   - the best open-source AI skills and prompt libraries for this kind of output, and what makes them work;
   - classic primary craft texts for the domain;
   - practitioner craft in the language and market of the target readers.
5. **Extract the lessons,** each stated as a reader objective, and map each lesson to the gap it fixes. Keep only what serves the output's objective anchor.
6. **Rebuild the skill in layers.** Layer 1 is the brand-agnostic skill with generic input slots and Required Evidence Inputs that return `HOLD: Research Required`. Layer 2 is a thin project overlay, kept outside the shared library. Decide between a new skill and an upgrade, and say why. Change skills through the library's normal review path.
7. **Wire the upgraded skill** into every place in the process that produces this kind of output, not only the one that fell short.
8. **Proof run.** Discard the failed output and regenerate it from scratch with the upgraded skill (`delete-and-rebuild-rule`). Score it with the same reader tests and the same objective anchor as before.
9. **Write the Research Receipt** beside the skill and update the ledger row's refresh column.

### Step 4: Record the receipt
The receipt lives next to the skill as `skills/<skill-slug>/research-receipts/RECEIPT_<YYYY-MM-DD>.md`, or in the project's own skill folder when the skill is not in a shared library. The next run reads the newest receipt to judge Trigger 5.

```markdown
# Research Receipt: <skill slug>
Receipt date (JST):
Skill version before -> after:
Trigger(s) that fired (T1 to T6), with evidence:
Objective anchor of the output: Perception Flow Model stage | perception change | Target CTA | declared or inferred
Failure pattern (one sentence):

## Sources
| # | Source family (open-source AI skills / classic craft / local practitioner craft) | Title and author | URL or publication | Verified? |

## Lessons
| # | Lesson (as a reader objective) | Gap it fixes | Change made to the skill |

## Wiring
Places updated to use the upgraded skill:

## Proof run
| Measure | Before | After |
|---|---|---|
| Reader test result | | |
| Score total and scale | | |
| Dimensions below 5/5 | | |

Decision: upgraded skill kept | reverted (reason)
Next review: when a trigger fires again, or at the next scheduled rotation
```

### Refresh Decision Record
```markdown
# Refresh Decision Record
Date (JST): | Chain and stage: | Check point: pre-draft | post-QA
Output: | Objective anchor: | declared or inferred
Producing skills and versions:
Evidence read: QA and reader-test results | ledger rows | feedback items | newest receipt dates
Triggers fired: none | T1 | T2 | T3 | T4 | T5 | T6
Decision: No refresh due | Inline refresh due for <skill> (T1 to T4) | refresh queued: no/stale receipt for <skill> (T5) | HOLD: Research Required
Receipt written: <path> | none
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Both check points were run, or the record says why one did not apply.
- Every trigger decision cites evidence, not an impression.
- Every lesson in a receipt cites a real source.
- The failed output was regenerated from scratch, not patched.
- The receipt and the ledger row agree on which refresh was triggered.

## F5 Exclusions
- Does not choose creative winners. The owner makes creative picks.
- Does not replace fact checking, disclosure review, or owner approval.
- Does not change release floors. The release floor stays the minimum to ship; 30/30 stays the target.

## F6 No additions rule
Do not add triggers, sources, or steps that are not listed here unless the project overlay supplies them as input.

## F7 Deviation classes
- Minor: wording of a record field. Record it.
- Major: skipping a check point, researching without a trigger, or patching a failed output. Not allowed.

## F8 Reader layers
The records are working records for the people and agents running the chain. Reports to the owner are written in plain language: the triggers, the lessons, what changed in the skill, and the before and after scores.

## F9 Internal self-check gate
Confirm the receipt path, the trigger evidence, and the ledger update before handing back to the chain.

## F10 Test hooks
- T-A: An article scores 25/30. T1 fires; the refresh runs; the receipt records before and after scores.
- T-B: Three tagline outputs from the same skill each score 28/30 but lose a point on the same dimension. T3 fires even though each cleared the release floor.
- T-C: A skill has a current receipt, no shortfalls, and no new feedback. The record says `No refresh due`.
- T-D: A free reader's comment says the starter prompt was confusing to try. T4 fires for the skill that writes starter prompts.
- T-E: A skill has no research receipt, and none of T1 to T4 holds. If the deliverable cites no research record either, return `HOLD: Research Required` and do not show the output. If the deliverable cites a current existing receipt, record that receipt and continue.

## F11 No leakage
No internal framework IDs, private file paths, client names, personal names, or brand taglines.

## F12 Custody
- Maintainer: the maintainer of the shared skill library
- Target Repo: `aid-prj/aid-marketing-skills`

## Procedure
1. At the pre-draft check, gather inputs 1, 2, 6, and 7 and run Step 2.
2. Draft and score as the chain requires, and write the ledger row (`output-score-ledger`).
3. At the post-QA check, gather inputs 3, 4, and 5 and run Step 2 again.
4. If T1 to T4 fired, run Step 3 and write the receipt. If only T5 fired, record the queued refresh in the ledger. Carry on only when the deliverable records completed research or cites an existing receipt; otherwise hold before showing.
5. Write the Refresh Decision Record and return control to the chain stage.

## Handoff Contract
### Upstream Inputs
- The creative chain stage, the QA and reader-test skills, and `output-score-ledger`.
### Downstream Handoffs
- The upgraded skill, through the library's review path; then `delete-and-rebuild-rule` for the output; then the same QA and reader tests; then the ledger row.

## Requires STAC objective (v1.0.1)
- Before a refresh regenerates an output, confirm the output has a STAC Objective Record from `stac-objective-setting` v1.0.0, with the objective in STAC form and the rubric locked before drafting. If it has none, write it first, so the regenerated output is judged against a locked objective. A refresh never loosens a locked rubric to let an output pass.

## Changelog
- v1.2.0 (2026-12-29): A missing research record holds the deliverable before it is shown, matching `dispatch-quality-gate`. Queue-only behavior remains for stale existing receipts.
- v1.1.0 (2026-12-29): Extended scope to one-off deliverable routes and added the first-of-type pre-design research rule: a deliverable type with no prior research receipt requires dated best-practice research with cited sources before the first design iteration, while T5 queue-only behavior stays for repeat runs of types that already have a receipt.
- v1.0.1 (2026-12-29): Requires a STAC Objective Record from `stac-objective-setting` v1.0.0 before a refreshed output is regenerated; a refresh never loosens a locked rubric.
- v1.0.0 (2026-12-29): Initial shared-library release of the Layer 0 process as a periodic step in every creative chain, with pre-draft and post-QA check points, six objective triggers, dated research receipts beside each skill, and the link to the output score ledger.

## Skills Executed
- `objective-first-rule-refactoring`: PASS: each check point and trigger states the objective it serves.
- `publishing-qa`: PASS: hygiene and release gate check of this file before the integration pull request.
