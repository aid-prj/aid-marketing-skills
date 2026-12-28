---
name: delete-and-rebuild-rule
version: "1.0.0"
description: "Layer 0 universal meta-process that governs what happens to any deliverable that fails a quality gate or receives substantive feedback. Fixes the upstream skill or framework first, archives the failed output, and regenerates the deliverable from scratch, with provenance recorded and checked at the release gate. Separates true failures from narrow pre-release copy-level corrections. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Delete and Rebuild Rule

## F1 Header block
Skill slug: delete-and-rebuild-rule | Skill: Delete and Rebuild Rule | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every deliverable in any domain, including articles, slides, visuals, posts, and carousels, from first generation through the release gate.
Core objective: every failure improves the process that produced it, and every released deliverable comes from a sound process rather than from repairs to a flawed one.
Trigger: whenever a deliverable fails a QA gate or receives feedback that asks for a change; whenever a pre-release copy-level correction is proposed; and at every release gate, to check provenance.
Scope statement: this skill produces only the Delete and Rebuild Record at F3, including the provenance block and the release-gate check. It solves one problem: when an output fails, editing that output keeps its original structure and leaves the process that produced the flaw unchanged, so the next output fails the same way. In this skill, "delete" means remove the failed output from active use; the output itself is archived for traceability. Every project, brand, or domain specific enters only through explicit generic input slots: Failure Signal, Affected Output, Deliverable Objective / Target CTA, Target Reader, Verified Source Inputs, Producing Skill or Framework, Templates, Production Chain Map, Run Records, Archive Location, Owner for confirmation, Independent Verifier, and Project Overlay Rules.
Authoring method: every principle below was written with the objective-first rule refactoring method, which states Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- The root cause before action skill diagnoses where a failure sits and names the matching remedy. This skill calls it at Step 1 and then governs what happens to the failed deliverable itself.
- The feedback-to-system loop turns feedback into a lasting system upgrade across the production chain. This skill is the mandatory handling of one failed deliverable and its release provenance; systemic changes found here continue in that loop.
- The first-glance taste and craft critique decides whether a rendered artifact meets the quality bar. This skill decides what to do after that or any other gate fails.
- The regression guardrail mining skill turns archives of past defects into checks; archives kept by this skill can feed it. The skill prose ablation and determinism audit tests whether a skill document's own text is needed.
- `double-loop-learning` diagnoses recurring problems in governing assumptions. This skill handles the deliverable after a single failed gate or piece of substantive feedback.
- `copy-editing` corrects grammar and consistency in a finished text. This skill decides whether a proposed correction is narrow enough to make before release without a rebuild.
- `publishing-qa` and `scheduled-queue-qa` are final checks before publishing. They receive this skill's provenance record and apply its release-gate check alongside their own.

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

Run `decision-research-readiness-gate` on these inputs. If a required input for the current stage is missing or unconfirmed, stop and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. While on hold, the affected output does not advance to release and is not edited. A copy-level correction needs only inputs 1, 2, 3, 6, 9, 10, and 11. Never invent failures, causes, source facts, upstream fixes, or provenance.

## F2 Source pin and evidence discipline
- Basis: delete and rebuild standard (2026-12-29): when a deliverable fails QA or substantive feedback, the upstream skill or framework is fixed first, the failed output is archived, and a new deliverable is generated from scratch, with provenance recorded.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or file inspection; `[PROVISIONAL]` a judgment not yet verified; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Judge by the cause, not by the size of the edit.** A one-word change can alter a claim, and a small visual flaw can show a broken template.
  2. **Upstream first.** The new deliverable is generated only after the upstream fix is available to the new run.
  3. **Original sources over old output.** Facts and requirements come from the original verified inputs.
  4. **Traceable history.** Every failed output and every correction stays recoverable in the archive.
  5. **Model-agnostic and tool-agnostic.** Any execution environment, file system, or review process the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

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

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-research-readiness-gate` run; required inputs for the stage supplied; otherwise `HOLD: Research Required` |
| 2 | Classification | Judgment | Signal classified as failed output, copy-level correction, or no change needed, with the reason recorded |
| 3 | Copy-level exception | Deterministic plus judgment | Every copy-level correction meets all five conditions and records before text, after text, verified source, reason, and archive location |
| 4 | Upstream fix first | Deterministic | Diagnosis done with the root cause before action skill; upstream fix available before regeneration and recorded as `upstream_skill_fix_ref` |
| 5 | Archive | Deterministic | Failed output fully archived, recoverable, and not passed to the new run |
| 6 | Regeneration | Deterministic plus judgment | New deliverable generated from the fixed skill or framework, templates, and original verified inputs, into a new location |
| 7 | Release provenance | Deterministic | Generation provenance release-gate check row passes; no `in_place_edit` or `in_place_patch` (HI1, HI2) |
| 8 | Reverification | Deterministic | Every applicable QA gate rerun on the new deliverable, and independent verification recorded |
| 9 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not diagnose the failure itself; it calls the root cause before action skill.
- Does not define the quality criteria of domain QA gates.
- Does not permanently erase failed outputs.
- Does not publish, withdraw a released deliverable, merge changes, or approve release; those decisions stay with the Owner for confirmation.
- Does not govern normal drafting before a deliverable is first submitted to a QA gate or a reviewer, or the maintenance of skill documents themselves.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Delete and Rebuild Record at F3, in its section order. No extra commentary sections and no tool recommendations.

## F7 Deviation classes
- D1: Acting while a required input is missing (must return `HOLD: Research Required`).
- D2: Editing or patching a failed output in place (HI1).
- D3: Regenerating before the upstream fix is available, or regenerating from the unchanged process.
- D4: Passing the failed output, or part of it, to the new run as a base.
- D5: Permanently erasing a failed output instead of archiving it.
- D6: Treating substantive feedback or a repeated error as a copy-level correction, or making a copy-level correction without recording it.
- D7: Releasing a deliverable with missing, false, or rejected provenance (HI2).
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Delete and Rebuild Record with its sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Failure Signal missing: returns `HOLD: Research Required` and changes nothing.
- T2: A carousel fails a QA gate because its panels do not lead to the call to action: the upstream skill is fixed, the carousel is archived, and a new carousel is generated from scratch.
- T3: Before release, one verified typo in an otherwise passing article: copy-level correction allowed, with provenance and reason recorded.
- T4: A reviewer says an article's argument does not support its conclusion: failed output, even if the reviewer suggests changing only one sentence.
- T5: The same kind of spelling error appears across several deliverables from one skill: failed output, because the repetition shows a process bug.
- T6: A provenance block records `in_place_patch`: the release gate rejects the deliverable.
- T7: A regenerated deliverable records `prior_qa_failure` but no `upstream_skill_fix_ref`: the release gate rejects it.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names and the `HOLD: Research Required` verdict. Keep the provenance block in the working record, not in the reader-facing deliverable.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/delete-and-rebuild-rule/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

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

## Anti-Patterns
- **Cosmetic repair:** changing a few lines of a failed output so it passes the same check, while its structure and the process stay as they were.
- **Hidden base:** archiving the failed output and then giving the new run a summary of it to follow.
- **Rebuild without a fix:** running the same unchanged skill again and hoping for a better result.
- **Exception creep:** splitting substantive feedback into several small corrections to avoid a rebuild.
- **Relabeling:** recording a patched output as `from_scratch`.
- **Erasing evidence:** permanently deleting the failed output so nobody can trace the failure.
- **Over-rebuilding:** rebuilding a sound deliverable for one verified typo that meets every condition of the copy-level exception.

## Worked Example (brand-agnostic)
Illustrative example only. A community learning center prepares a comparison chart to help adults choose between three evening courses. Deliverable Objective: readers see which course fits their schedule and experience. Target CTA: readers register for one course.

1. **Failure Signal.** The first-glance review fails the chart: every course is shown in an identical grid of features, and the reader cannot tell which course suits them.
2. **Classification.** Failed output, because a QA gate failed and the flaw affects how the reader decides.
3. **Step 1.** The root cause before action skill finds that the chart-building skill asks for a complete feature list but never asks which differences matter to the reader's decision. The maintainer updates that skill to a new version that starts from the reader's decision. The new version is recorded as `upstream_skill_fix_ref`.
4. **Step 2.** The failed chart and its source file are moved to the archive and marked as superseded.
5. **Step 3.** A new run receives the updated skill, the chart template, the brief, and the original course data. It builds a new chart organized around the reader's schedule and experience. The Independent Verifier confirms that a fresh reader can choose a course.
6. **Copy-level correction.** Before release, the new chart shows one course name with a single misspelled letter. The approved course list gives the exact name. The previous version is archived, the spelling is corrected, and the correction is recorded with its reason. The chart is rendered and checked again.
7. **Release.** The provenance block records `generation_mode: from_scratch`, the upstream fix reference, the archive location, and the copy-level correction. The release-gate check passes.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 rule for failed outputs: fix upstream, archive, regenerate from scratch, and check provenance at release, with a narrow recorded exception for pre-release copy-level corrections.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
