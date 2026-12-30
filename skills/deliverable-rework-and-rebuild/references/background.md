## F2 Source pin and evidence discipline
- Basis: delete and rebuild standard (2026-12-29): when a deliverable fails QA or substantive feedback, the upstream skill or framework is fixed first, the failed output is archived, and a new deliverable is generated from scratch, with provenance recorded.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or file inspection; `[PROVISIONAL]` a judgment not yet verified; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Judge by the cause, not by the size of the edit.** A one-word change can alter a claim, and a small visual flaw can show a broken template.
  2. **Upstream first.** The new deliverable is generated only after the upstream fix is available to the new run.
  3. **Original sources over old output.** Facts and requirements come from the original verified inputs.
  4. **Traceable history.** Every failed output and every correction stays recoverable in the archive.
  5. **Model-agnostic and tool-agnostic.** Any execution environment, file system, or review process the requester chooses may be used.

## Worked Example (brand-agnostic)
Illustrative example only. A community learning center prepares a comparison chart to help adults choose between three evening courses. Deliverable Objective: readers see which course fits their schedule and experience. Target CTA: readers register for one course.

1. **Failure Signal.** The first-glance review fails the chart: every course is shown in an identical grid of features, and the reader cannot tell which course suits them.
2. **Classification.** Failed output, because a QA gate failed and the flaw affects how the reader decides.
3. **Step 1.** The root cause before action skill finds that the chart-building skill asks for a complete feature list but never asks which differences matter to the reader's decision. The maintainer updates that skill to a new version that starts from the reader's decision. The new version is recorded as `upstream_skill_fix_ref`.
4. **Step 2.** The failed chart and its source file are moved to the archive and marked as superseded.
5. **Step 3.** A new run receives the updated skill, the chart template, the brief, and the original course data. It builds a new chart organized around the reader's schedule and experience. The Independent Verifier confirms that a fresh reader can choose a course.
6. **Copy-level correction.** Before release, the new chart shows one course name with a single misspelled letter. The approved course list gives the exact name. The previous version is archived, the spelling is corrected, and the correction is recorded with its reason. The chart is rendered and checked again.
7. **Release.** The provenance block records `generation_mode: from_scratch`, the upstream fix reference, the archive location, and the copy-level correction. The release-gate check passes.
