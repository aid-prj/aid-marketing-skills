## F2 Source pin and evidence discipline
- Basis: deliverable-root-cause-analysis standard (2026-12-29): when a flaw is flagged, the agent pauses before acting, inspects the actual files and records of the failed run, classifies the failure into one of four buckets, and applies only the remedy that matches that bucket.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check, search, or file inspection; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a cause or bucket that cannot be decided from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Files over impressions.** The diagnosis reads the actual output file, brief, skills, templates, and run records, not a recollection of them.
  2. **Cause before remedy.** The remedy is chosen after the bucket is decided, never before.
  3. **One primary bucket.** Each flaw gets exactly one primary bucket. Secondary buckets may be recorded, but routing follows the primary one first.
  4. **Execution gaps are not library gaps.** A skill that exists but was skipped or not triggered is not evidence that a new skill is needed.
  5. **No blame language.** The record names the system location of the failure, not a person.
  6. **Model-agnostic and tool-agnostic.** Any execution environment, file system, or review process the requester chooses may be used.

## Worked Example (brand-agnostic)
Illustrative example only. Flaw Signal: a reviewer writes "The process diagram is a set of plain boxes with thin black borders and looks unfinished." Affected Output: a process diagram in an onboarding guide, version 2. Deliverable Objective: new team members understand the process well enough to follow it. Target CTA: new team members complete their first process run without asking for help. Owner for confirmation: the onboarding owner.

1. **Diagnostic Pause.** The agent pauses before editing, opens the diagram file, the brief, and the run records, and proposes no patch.
2. **File Inspection.** The diagram confirms the flaw. The brief asks for a clear, finished diagram. The Skill Library Inventory shows a diagram clarity and taste gate that covers framing and surface restraint. The Production Chain Map shows the guide-writing skill does not reference that gate. The Run Records show the gate was never run.
3. **Classification.** Wrong Objective: no, the brief asked for a finished diagram. Missing Skill: no, the gate exists and its guidance is sound. Unwired Skill: yes, the producing skill does not reference or trigger the gate. Skipped Skill: the gate was not run, but because nothing referenced it, this is secondary. Primary bucket: Unwired Skill.
4. **Routing.** "Primary bucket: Unwired Skill. Remedy: add a cross-reference from the guide-writing skill to the existing diagram clarity and taste gate as a required review step. No new rule written."
5. **Hand Off and Verification.** The change is handed to the feedback-to-system loop, which proposes the cross-reference on a feature branch. The diagram is rebuilt through the wired chain, and an independent check confirms the flaw no longer appears.
