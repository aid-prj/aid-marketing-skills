---
name: research-skills-before-iterating-output
version: "1.2.3"
description: "Checks whether the skills behind a creative output need a research refresh before drafting, and again after QA and reader tests. Use in creative chains for articles, slides, posts, copy, taglines, visuals, and offers. Triggers include a result below the release bar, repeated rework, repeated score shortfalls, or new reader feedback. A missing research record holds the output."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Research Skills Before Iterating Output (Craft Research Refresh)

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
- The skill behind the creative output, its latest research receipt, QA and reader-test results, and the score ledger.

**Outputs**
- A decision to refresh the skill's research or to continue, and the updated research receipt when a refresh runs.

**Failure behaviour**
- If a trigger is met, refresh the skill before iterating the output again.
- If the receipt is missing or stale, record that and follow the freshness rule of this skill rather than treating old research as current.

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
1a. **Read the real outputs before researching.** Only when this refresh is already due (weekly, or the same failure repeated). Read up to 10 recent real outputs from the skill that failed. Write what went wrong in plain words, then count how often each failure appears. Stop before 10 if the last few outputs show no new failure. Do not start from a category list written in advance. Use these counts to name the failure pattern, and label the main failure as comprehension, specification, or generalization before changing the skill.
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

## Skills Executed
- `objective-first-rule-refactoring`: PASS: each check point and trigger states the objective it serves.
- `publishing-qa`: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Requires STAC objective (v1.0.1).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
