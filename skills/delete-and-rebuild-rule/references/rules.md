
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: deliverable-rework-and-rebuild | Skill: Delete and Rebuild Rule | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every deliverable in any domain, including articles, slides, visuals, posts, and carousels, from first generation through the release gate.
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
- `pre-publication-check` and `scheduled-posts-check` are final checks before publishing. They receive this skill's provenance record and apply its release-gate check alongside their own.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-evidence-check` run; required inputs for the stage supplied; otherwise `HOLD: Research Required` |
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
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/deliverable-rework-and-rebuild/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Cosmetic repair:** changing a few lines of a failed output so it passes the same check, while its structure and the process stay as they were.
- **Hidden base:** archiving the failed output and then giving the new run a summary of it to follow.
- **Rebuild without a fix:** running the same unchanged skill again and hoping for a better result.
- **Exception creep:** splitting substantive feedback into several small corrections to avoid a rebuild.
- **Relabeling:** recording a patched output as `from_scratch`.
- **Erasing evidence:** permanently deleting the failed output so nobody can trace the failure.
- **Over-rebuilding:** rebuilding a sound deliverable for one verified typo that meets every condition of the copy-level exception.
