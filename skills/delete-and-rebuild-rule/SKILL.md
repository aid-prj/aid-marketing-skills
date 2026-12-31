---
name: delete-and-rebuild-rule
version: "1.0.2"
description: "Decides what happens when a deliverable fails a quality gate or gets substantive feedback. Use when an output fails review. Fixes the upstream skill or framework first, archives the failed output, and regenerates it from scratch, with provenance checked at the release gate. Separates true failures from narrow copy corrections."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Delete and Rebuild Rule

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
- The failed deliverable, the failure or feedback, and the upstream skill or framework that produced it.

**Outputs**
- An upstream fix, an archived failed output, and a regenerated deliverable, with provenance for the release gate.

**Failure behaviour**
- If the failed deliverable or the cause is unknown, hold and ask. Do not patch the failed output in place.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Failure Signal (required):** the exact QA gate result or feedback, quoted verbatim where possible, with its source and date. For a proposed copy-level correction, the exact text and the verified source that shows the correct text.
2. **Affected Output (required):** the actual deliverable, its type, version or date, and whether it has been released.
3. **Deliverable Objective / Target CTA (required):** the outcome the deliverable must produce for its user, reader, or downstream system, and the action the reader should take next (Target CTA). For an output with no reader action, state the intended system outcome and record Target CTA as not applicable.
4. **Target Reader (required for regeneration):** who uses or reads the deliverable and what they need from it.
5. **Verified Source Inputs (required for regeneration):** the brief, verified facts, data, and required text, taken from their original sources rather than extracted from the failed output.
6. **Producing Skill or Framework (required):** the skill or framework that produced the affected output, with its version.
7. **Templates (required for regeneration, may be "none"):** the templates the producing skill uses.
8. **Production Chain Map (required for a failed output):** the ordered skills, templates, checks, and handoffs that were supposed to produce the output.
9. **Run Records (required, may be "none available"):** evidence of what the run did, including the earlier provenance block. If none exist, the requester states "none available" explicitly.
10. **Archive Location (required for a failed output or a copy-level correction):** a place outside the active working area where the previous output is kept unchanged.
11. **Owner for confirmation (required):** the role authorized to approve upstream changes, settle an unclear classification, and approve release.
12. **Independent Verifier (required for regeneration):** a person or fresh run that did not produce the rebuilt deliverable.
13. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If a required input for the current stage is missing or unconfirmed, stop and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. While on hold, the affected output does not advance to release and is not edited. A copy-level correction needs only inputs 1, 2, 3, 6, 9, 10, and 11. Never invent failures, causes, source facts, upstream fixes, or provenance. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Classify the Signal
- **Objective:** Rebuild every deliverable whose failure shows a problem in the process or in the deliverable's substance, without forcing a full rebuild for an isolated copying slip.
- **Why It Matters:** Calling a real failure a small correction lets flawed work through. Rebuilding an entire sound deliverable for one verified spelling slip wastes effort and adds risk without improving anything.
- **Guiding Principle:** Decide by asking whether the signal shows that the deliverable, or the process behind it, needs to change in meaning, structure, design, or effect on the reader.
  - **Failed output:** a deliverable is a failed output when either of these is true:
    1. It failed a QA gate, including a quality, taste, factual, or reader check, unless the gate's only finding is a copy-level error that meets every condition of the exception below.
    2. It received substantive feedback: feedback that the deliverable misses its objective, or that its insight, reasoning, facts, structure, tone, wording as a whole, layout, design, or call to action keeps the reader from understanding or acting.
    A failed output always goes through the three-step loop.
  - **Only exception, pre-release copy-level correction:** a correction may be applied to the existing deliverable only when all of these hold:
    1. The deliverable has not been released.
    2. The error is an isolated slip, and the correct text is fully determined by an existing verified source. Examples: a verified typo, or a required legal notice, name, date, or quotation that differs from its approved wording.
    3. The correction changes no claim, meaning, structure, layout, design, or reader action.
    4. There is no process bug: the producing skill already specifies the correct behavior, and the same error has not recurred.
    5. No other QA failure or substantive feedback is open on the deliverable.
    Save the previous version to the Archive Location, apply only that correction, and record the provenance and the reason. Then rerun the checks the correction could affect, including rendering when the text appears in a visual.
  - **No change needed:** praise, neutral comments, and questions that require no change do not start the loop.
  - **Unclear cases:** when the classification is unclear, ask the Owner for confirmation. Until then, hold the deliverable. If the owner cannot settle it, treat it as a failed output.
  - **Unit of rebuild:** rebuild the whole failed deliverable. When the failed item is one independent part of a larger set, such as one slide in a deck, and the cause affects only that part, that part may be regenerated completely from scratch while the other parts are checked to confirm they are unaffected. If the cause can affect other parts, rebuild every affected part.
  - **Already released deliverables:** the same loop applies to the replacement. The Owner for confirmation decides whether to withdraw or flag the released version while the replacement is built. The copy-level exception does not apply after release.
- **Example Implementation:** A slide fails because its headline is too vague for the reader to see the recommendation: failed output. Before release, a slide spells a reviewer's verified name with two letters swapped, once: copy-level correction, recorded with the reason. A price on a slide differs from the approved price and changes the recommendation: failed output, because the reader's decision changes.

### Hard Invariant: No In-Place Editing of Failed Outputs
- **Hard invariant HI1:** When any deliverable (article, slide, visual, post, carousel, or other) is a failed output, never patch or edit it in place. Run the three-step loop below.
- **Why this is a hard invariant:** Editing keeps the flawed structure of the failed output and hides the process bug that produced it. The repaired output can look acceptable while the same flaw returns in the next deliverable. A release check also needs a clear, mechanical line between a rebuilt deliverable and a repaired one, so this rule does not depend on case-by-case judgment. Only the pre-release copy-level correction defined above falls outside it.

### Step 0b: Name the Gulf before fixing or rebuilding
Objective: spend the fix on the cause. A rebuild is the expensive move, so use it only when the cause is the spec or the skill.

After triage, and before any fix, label each substantive failure with one Gulf, in this order, and cite the evidence:

1. **Comprehension.** We have not read enough real outputs to know what is actually failing. Evidence: no recent outputs were read, or the failure was judged from the score alone.
   - Action: read the recent real outputs first (up to 10). Do not change the skill and do not rebuild yet. Re-label after reading.
2. **Specification.** The brief, skill, template or spec never said what was wanted, so the model filled the gap. Evidence: the requirement is missing or ambiguous in the upstream instruction.
   - Action: fix the upstream skill or brief, discard the output, and regenerate from scratch. Never patch the single output to squeeze it through.
3. **Generalization.** The spec was clear and this output still failed. Evidence: the requirement is written in the spec, and the output missed it.
   - Action: do not rewrite the spec because of one output. Record the failure in the ledger. If the same failure repeats, measure how often it happens on a small set of recent outputs, then improve and re-measure.

If the label is unclear, treat it as comprehension and read the outputs. Record the Gulf label beside the failure.

### Step 1: Fix the Upstream Skill or Framework
- **Objective:** Remove the cause of the failure before any new deliverable is made.
- **Why It Matters:** Regenerating from the same unchanged process is likely to reproduce the same failure.
- **Guiding Principle:** Run the root cause before action skill to diagnose the failure, and apply the remedy it names to the upstream skill or framework. Change the existing skill or framework where it is defective rather than adding a duplicate. When the diagnosed cause is a missing connection, a skipped skill, or a wrong objective, fix that upstream connection, enforcement, or objective, and record it as the upstream fix. Write any changed guidance objective-first. Hand systemic changes to the feedback-to-system loop. Record a reference to the fix, such as the skill and its new version, the change request, or the commit. If the fix is not yet available to the next run, hold.
- **Example Implementation:** The diagnosis finds that the slide-building skill never says how to state the recommendation. The skill is updated to a new version, and the new version is recorded as the upstream fix reference.

### Step 2: Archive the Failed Output Completely
- **Objective:** Keep the failed output from shaping the new deliverable, while keeping it available as evidence.
- **Why It Matters:** A builder who starts from the old output tends to keep its structure. Destroying the old output, on the other hand, removes the evidence needed to learn from the failure and to check what happened.
- **Guiding Principle:** Move the entire failed output, including its drafts, source files, and renders, to the Archive Location, and mark it as failed and superseded. Do not permanently erase it. Never pass the archived output, or a summary or excerpt of it, to the new run as a base, a reference draft, or a "fix this" input. The archive remains available to reviewers who audit the history and to processes that mine past defects.
- **Example Implementation:** Move the failed slide and its source file into an archive folder named with the date and version, and record that location in the provenance block.

### Step 3: Regenerate from Scratch
- **Objective:** Produce a new deliverable whose structure comes entirely from the fixed process.
- **Why It Matters:** Only a fresh start shows whether the upstream fix actually works.
- **Guiding Principle:** Start a new run with the fixed skill or framework, its templates, the Deliverable Objective / Target CTA, the Target Reader, and the Verified Source Inputs. State the requirement the new deliverable must meet as a forward requirement, without describing the old output's layout or wording. Write the new deliverable to a new location. Run every applicable QA gate again. If the new deliverable fails, start this loop again from Step 1.
- **Example Implementation:** The new run receives the updated slide-building skill, the slide template, the brief, and the verified data, and builds a new slide. The Independent Verifier checks the new slide against the objective and the original failure signal.

### Provenance and Release Gate
- **Objective:** Let any reviewer see how a deliverable was made and stop repaired failures from being released.
- **Why It Matters:** Without a record, a patched output and a rebuilt output look the same at release.
- **Guiding Principle:** Every deliverable carries a provenance block in its working record, beside the deliverable and out of the reader-facing content. Record `generation_mode: from_scratch` for a first generation and for a regeneration. When the deliverable was regenerated after a failure, also record `upstream_skill_fix_ref`. For the copy-level exception, keep the original generation record and add each correction with its before and after text, verified source, and reason. The release gate checks the record against the run evidence, not only the label.
- **Hard invariant HI2:** At the release gate, automatically reject any deliverable whose provenance or run evidence shows `in_place_edit` or `in_place_patch`. Also reject a deliverable with missing provenance, an unknown generation mode, or a regeneration without `upstream_skill_fix_ref`. **Why this is a hard invariant:** a release gate is the last point at which a repaired failure can be stopped, and an override would let the hidden process bug reach readers.
- **Example Implementation:** Store the following block with the deliverable:

```
## Skill Provenance
deliverable: <name and new version>
generation_mode: from_scratch
skills_executed: <producing skill or framework and version>
template_used: <template, or none>
prior_qa_failure: <none, or the failed gate or substantive feedback with date>
upstream_skill_fix_ref: <required after a failure: fixed skill or framework and version, change request, or commit; otherwise none>
archived_output_ref: <archive location of the failed output, or none>
copy_corrections: <none, or a list of entries as below>
  - before: <exact previous text>
    after: <exact corrected text>
    verified_source: <source that determines the correct text>
    reason: <why this is a pre-release copy-level correction with no process bug>
    archived_previous_ref: <archive location of the version before correction>
```

Release-gate check row:

| Check | Pass condition | Reject when |
|---|---|---|
| Generation provenance | `generation_mode: from_scratch`; after any failure, `upstream_skill_fix_ref` and `archived_output_ref` are present and verifiable; any copy-level correction meets the exception and records its reason; the deliverable passed its QA gates | `generation_mode` is `in_place_edit` or `in_place_patch`, or run evidence shows either; provenance is missing or unknown; a regeneration lacks `upstream_skill_fix_ref`; a copy-level correction lacks its record or exceeds the exception |

### Mandatory Structured Output Contract
```
# Delete and Rebuild Record
Failure Signal: <verbatim, source, date>
Affected Output: <name, type, version or date, released yes/no>
Deliverable Objective / Target CTA: <outcome and target action>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Classification
Classification: failed output | copy-level correction | no change needed
Reason: <why, with evidence labels>
Scope of rebuild: <whole deliverable or named independent part, and why>

## 2. Upstream Fix
Diagnosis: <reference to the root cause triage result>
upstream_skill_fix_ref: <fixed skill or framework and version, change request, or commit>

## 3. Archive
archived_output_ref: <location>
Confirmation: <failed output not passed to the new run>

## 4. Regeneration
New deliverable: <name, version, location>
QA results: <each gate and result>
Independent verification: <verifier, result, date>

## 5. Skill Provenance
<provenance block>

## 6. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To release gate: <new deliverable and provenance block>
- To feedback-to-system loop: <systemic change, or none>
- To Owner for confirmation: <open questions, or none>
```

END OUTPUT SPEC

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required for the stage.
2. Classify the signal. Apply a recorded copy-level correction only if every exception condition holds.
3. For a failed output, fix the upstream skill or framework after diagnosis (Step 1).
4. Archive the failed output completely (Step 2).
5. Regenerate from scratch and rerun every QA gate (Step 3).
6. Record provenance, run the F4 self-check, and hand off to the release gate.

## Handoff Contract
### Upstream Inputs
- Requester, reviewer, or QA gate: Failure Signal, Affected Output, Deliverable Objective / Target CTA, Target Reader, Verified Source Inputs, Producing Skill or Framework, Templates, Production Chain Map, Run Records, Archive Location, Owner for confirmation, Independent Verifier, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: a failed QA gate, feedback asking for a change, a proposed copy-level correction, or a release check.

### Downstream Handoffs
- Root cause before action skill: receives the Failure Signal and Affected Output at Step 1 and returns the diagnosis and matching remedy.
- Maintainer of the producing skill or framework: receives the diagnosis and returns the upstream fix reference.
- Feedback-to-system loop: receives systemic changes for layering, wiring, cascade, and verification.
- Builder of the new run: receives only the fixed skill or framework, templates, objective, Target Reader, verified source inputs, and forward requirements. It does not receive the archived output.
- Independent Verifier: receives the new deliverable, the objective, and the provenance block.
- Release gate, such as `publishing-qa` or `scheduled-queue-qa`: receives the new deliverable and its provenance block, and applies the release-gate check row.
- Regression guardrail mining skill: may read archived outputs to find repeated defects.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
