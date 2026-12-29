## F2 Source pin and evidence discipline
- Basis: pre-flight skill discovery standard (2026-12-29): before work begins, the agent proves from a literal inventory which existing skills and templates govern the work, locks them in a manifest, and explains every exclusion; a new skill is proposed only after the inventory shows that no existing skill covers its objective.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted request the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded search or check; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a match or purpose that cannot be established from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Inventory over memory.** Memory of the library is a hypothesis. The inventory is the evidence.
  2. **Literal search.** Search by the words that name the deliverable type, domain, stage, and quality bar, including synonyms, and record the search terms used.
  3. **Manifests are explicit.** A skill or template that governs the work is named in the manifest by its exact slug or path, or it is listed as excluded with a reason.
  4. **No silent omission.** Leaving a matching skill out without a recorded reason is a failure, even if the deliverable later looks fine.
  5. **Reuse before creation.** A gap in execution is not a gap in the library. When an existing skill covers the objective, reference or wire it instead of proposing a new one.
  6. **Model-agnostic and tool-agnostic.** Any search tool, file system, or catalog the requester chooses may be used.

## Worked Example (brand-agnostic)
Illustrative example only. Request: "Prepare a short comparison chart for the quarterly operations report, and propose a new skill for chart readability." Deliverable Objective: readers of the report can compare three options at a glance. Target CTA: readers choose one option at the review meeting. Owner for confirmation: the reporting owner.

1. **Search Frame.** Deliverable type: comparison chart. Domain: operations reporting. Stages: data preparation, drafting, rendering, review. Search terms: chart, diagram, visual, comparison, data, template, design, review, readability, taste.
2. **Inventory Scan.** Two libraries searched: the shared skill library and the template directory. Candidates found: a chart and figures skill, a diagram clarity gate, a report template, a chart template, and a slide review gate.
3. **Match Decisions.** The chart and figures skill governs drafting. The diagram clarity gate governs review. The chart template governs rendering. The report template is related, because the chart sits inside the report. The slide review gate is not relevant, because the deliverable is not a slide.
4. **Execution Manifest.** `skills_to_execute`: chart and figures skill. `templates_to_use`: chart template. `qa_gates_required`: diagram clarity gate. Locked before drafting.
5. **Exclusions.** Report template: related, excluded because the chart is delivered as a standalone image for the meeting; reason recorded.
6. **Duplicate Check.** Proposed new chart readability skill: closest existing skill is the diagram clarity gate, which already covers label legibility and chart honesty. Coverage: full. Decision: do not propose; recommend confirming that the diagram clarity gate is wired into the report review.
7. **Proof of Execution.** Before delivery, the run record shows the chart and figures skill and the chart template were used, and the diagram clarity gate passed. All entries executed.
