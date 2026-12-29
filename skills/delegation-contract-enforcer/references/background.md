## F2 Source pin and evidence discipline
- Basis: delegation contract standard (2026-12-29): every non-trivial handoff specifies the objective and Target CTA, the exact skill files to read and execute verbatim, the exact template paths, the mandatory quality and taste gates, and the Proof-of-Execution provenance manifest required on return; a return without its manifest, or that skipped a required item, is rejected and redirected before it is shown as ready.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted request the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or run; `[PROVISIONAL]` a claim not yet verified; `[UNKNOWN]` a claim that cannot be verified from the return; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Verbatim sources over summaries.** A hand-written summary drops conditions, exceptions, and reasons. The worker reads the governing skill files themselves.
  2. **Exact paths.** Skills, templates, and gates are named by exact path or slug and version, so there is no doubt which file governs.
  3. **Templates before improvisation.** When a template exists, the worker builds from it rather than improvising a substitute.
  4. **Proof on return.** A claim that a skill was followed is accepted only with the provenance manifest and evidence that supports it.
  5. **Reject before showing.** A non-conforming return is redirected before it is presented to the owner or reviewer as ready.
  6. **Model-agnostic and tool-agnostic.** Any worker, agent, or execution environment the requester chooses may be used; the contract names roles, not products.

## Worked Example (brand-agnostic)
Illustrative example only. Delegation Request: "Have a worker produce a comparison chart for the quarterly operations report." Deliverable Objective: readers can compare three options at a glance. Target CTA: readers choose one option at the review meeting. Worker: a background worker that can open repository paths. Owner for confirmation: the reporting owner.

1. **Handoff Contract.** (a) Objective and Target CTA as above. (b) Exact `SKILL.md` paths of the chart and figures skill, to be read and executed verbatim. (c) Exact path of the chart template, with no ad-hoc substitute. (d) The diagram clarity gate and the first-glance taste and craft critique, with their pass conditions. (e) The Proof-of-Execution provenance manifest required on return.
2. **Dispatch Check.** All five parts present; paths verified in the inventories; skills and template match the locked Execution Manifest. Decision: DISPATCH.
3. **Return Check.** The worker returns the chart image and a manifest. The manifest lists the chart and figures skill as read and applied, but lists the chart template as not used, and lists no result for the first-glance critique.
4. **Return Decision.** REJECTED AND REDIRECTED. Missing or skipped items: chart template not used; first-glance critique not run. The worker receives the same contract with those items named. The chart is not shown to the reporting owner as ready.
