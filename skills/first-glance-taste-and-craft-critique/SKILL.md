---
name: first-glance-taste-and-craft-critique
version: "1.0.0"
description: "Layer 0 universal meta-process gate that runs before any rendered visual, slide, diagram, chart, or long-form deliverable is presented. Inspects the actual rendered artifact cold, as a demanding target reader or senior creative director, and answers three questions: does it look publication-grade rather than like a prototype, is every word earning its pixels, and would a senior practitioner be proud to share it. Any answer other than a clear yes fails the gate and sends the artifact back to be rebuilt and inspected again. Eliminates checklist-passing mediocrity. Points to domain taste and design gates for detailed criteria instead of restating them. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# First-Glance Taste and Craft Critique

## F1 Header block
Skill slug: first-glance-taste-and-craft-critique | Skill: First-Glance Taste and Craft Critique | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the last inspection before any rendered visual, slide, diagram, chart, carousel, graphic, or long-form document is presented to its owner, reviewer, or audience, in any domain.
Trigger: before presenting any rendered visual, slide, diagram, chart, or long-form deliverable, and again after every rebuild. Apply this skill after the domain quality and taste gates have run, and before the deliverable is shown as ready.
Scope statement: this skill produces only the First-Glance Critique Record at F3. It solves one problem: a deliverable can pass every mechanical check and still look like a generic wireframe, a prototype, or a bloated draft to a discerning human reader. Mechanical checks confirm that rules were followed; they do not confirm that the result earns trust at first glance. A cold inspection of the rendered artifact, from the viewpoint of the target reader or a senior creative director, catches what checklists miss. This skill does not define detailed design, typography, or copy criteria, does not approve publication, and does not replace domain gates; it decides whether the artifact is ready to present. Every project, brand, or domain specific enters only through explicit generic input slots: Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, Brand Voice & House Style, Domain Taste and Design Gates, Gate Results, Owner for confirmation, and Project Overlay Rules.
Companion processes: domain taste and design gates hold the detailed criteria for their deliverable types, such as `diagram-clarity-and-taste-gate-ja`, `corporate-slide-deck-architecture-and-design`, `readable-slide-design-check`, `slide-visual-qa-loop-ja`, `slide-quality-review-simulator-ja`, and `output-quality-reader-simulator-ja`; the visual copy conciseness process removes prose bloat from visual copy before rendering; `publishing-qa` runs the final pre-publication check. This skill points to those gates for criteria and records their results, and does not restate their rules. When a failed critique reveals a system gap, the root-cause-before-action triage process decides whether the cause is a missing, unwired, or skipped skill, or a wrong objective.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Rendered Artifact (required):** the actual rendered output as its audience will see it, such as image exports of slides, diagrams, or charts, or the rendered page of a long-form document, with its version or date. Source files, markup, or check exit codes alone do not satisfy this input. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves.
3. **Target Reader (required):** who will see the artifact, in what context, and on which viewing conditions, such as desktop, phone width, print, or projected screen. If missing, stop.
4. **Brand Voice & House Style (optional):** the voice, tone, and visual identity rules supplied for this deliverable, used only as input.
5. **Domain Taste and Design Gates (required, may be "none available"):** the slugs or paths of the domain gates that hold detailed criteria for this deliverable type. If none exist, the requester states "none available" explicitly.
6. **Gate Results (required, may be "not yet run"):** the results of the domain gates and mechanical checks already run on this artifact. If not yet run, record "not yet run"; the critique may proceed, but the artifact cannot be presented as ready until required gates have passed.
7. **Owner for confirmation (required):** the role authorized to accept an artifact, or to accept a presentation with a recorded exception. Record the role in the working record.
8. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If the artifact cannot be viewed as rendered, return `HOLD: Research Required` and do not judge from source files. Never invent gate results, reader reactions, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: first-glance taste and craft standard (2026-12-29): before presentation, the actual rendered artifact is inspected cold from the viewpoint of a demanding target reader or senior creative director, and it is presented as ready only when all three first-glance questions receive a clear yes.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or rendered file the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded inspection or check; `[PROVISIONAL]` a judgment not yet confirmed; `[UNKNOWN]` a judgment that cannot be made from the available render; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Judge the render, not the source.** The inspection looks at what the reader sees.
  2. **Cold inspection.** Inspect as if seeing the artifact for the first time, without credit for effort, intent, or earlier versions.
  3. **Reader viewpoint.** Judge as the Target Reader or a senior creative director in that field, not as the maker.
  4. **Clear yes only.** A hesitant maybe counts as no.
  5. **Criteria live in domain gates.** Detailed design and copy criteria come from the Domain Taste and Design Gates; this skill asks the three first-glance questions.
  6. **Model-agnostic and tool-agnostic.** Any rendering, viewing, or export tool the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Open the Rendered Artifact Cold
- **Objective:** See exactly what the Target Reader will see, under the conditions in which they will see it.
- **Why It Matters:** Source files and passing check results can hide cramped layouts, weak hierarchy, or overflow that only appear in the render. Judging with knowledge of the maker's intent makes flaws look acceptable.
- **Guiding Principle:** Open the rendered artifact itself. View it at every viewing condition named in the Target Reader input, such as desktop and phone width. Set aside the history of how it was made. Note the first impression before reading details.
- **Example Implementation:** Record the rendered files viewed, the viewing conditions, and a one-line first impression.

### Step 2: Answer the Three First-Glance Questions
- **Objective:** Decide whether the artifact earns visual and editorial trust from a discerning reader at first glance.
- **Why It Matters:** Checklist-passing mediocrity survives because no step asks whether the result is actually good. These three questions ask that directly.
- **Guiding Principle:** Answer each question with yes, maybe, or no, and one line of observed evidence from the render:
  - **Question 1, publication-grade or prototype:** At first glance, does the artifact look like finished, publication-grade work that a professional team would release, rather than a prototype, draft, or hand-made wireframe?
  - **Question 2, every word earning its pixels:** Does every word in the artifact add meaning the reader needs, with nothing that could be cut or shortened without loss?
  - **Question 3, senior practitioner pride:** Would a senior practitioner in this field, or the Target Reader, be proud to save, share, or present this artifact, and does it move the reader toward the Target CTA?
  For the detailed criteria behind each question, consult the Domain Taste and Design Gates for this deliverable type and record which gate informed the answer. Do not restate those criteria here.
- **Example Implementation:** A three-row table with question, answer, observed evidence, and informing gate.

### Step 3: Decide Pass or Fail
- **Objective:** Present only artifacts that clearly pass all three questions.
- **Why It Matters:** Presenting a maybe as ready trains reviewers to accept mediocrity and spends their attention on flaws the maker could have caught.
- **Guiding Principle:** If any answer is maybe or no, the artifact fails. Do not present it as ready. If all three answers are a clear yes, the critique passes, provided the required domain gates have passed or are recorded as none available.
- **Example Implementation:** Record the verdict PASS or FAIL, and list each question that did not receive a clear yes.

### Step 4: Diagnose and Rebuild on Fail
- **Objective:** Fix the cause of the failed first impression, not only its most visible symptom.
- **Why It Matters:** Cosmetic edits to a failed artifact often leave the underlying weakness, such as the wrong template or bloated copy, in place.
- **Guiding Principle:** For each question that did not receive a clear yes, name the bottleneck observed, such as layout, hierarchy, framing, template fidelity, or wordiness, and point to the domain gate or template that addresses it. Rebuild using the real templates and the governing skills rather than patching the render by hand. If the failure suggests a system gap, route it through the root-cause-before-action triage process.
- **Example Implementation:** A rebuild note listing each failed question, the bottleneck, the gate or template to use, and the rebuilt version.

### Step 5: Re-Inspect Cold Until All Three Are Yes
- **Objective:** Confirm that the rebuilt artifact passes on its own merits.
- **Why It Matters:** A rebuild can fix one weakness and introduce another, and the maker may see the intended fix rather than the result.
- **Guiding Principle:** Inspect the rebuilt render cold, as in Step 1, and answer the three questions again. Repeat until all three are a clear yes, or until the Owner for confirmation records an explicit exception. Record every round.
- **Example Implementation:** A rounds table with round, rendered version, three answers, and verdict.

### Mandatory Structured Output Contract
```
# First-Glance Critique Record
Rendered Artifact: <files, version or date>
Deliverable Objective / Target CTA: <outcome and target action>
Target Reader: <who, context, viewing conditions>
Owner for confirmation: <role>
Domain Taste and Design Gates: <slugs or paths, or none available>
Gate Results: <results, or not yet run>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Cold Inspection
Rendered files viewed: <list> | Viewing conditions: <list> | First impression: <one line>

## 2. Three First-Glance Questions
| # | Question | Answer (yes / maybe / no) | Observed evidence | Informing gate |
|---|---|---|---|---|
| 1 | Publication-grade or prototype | | | |
| 2 | Every word earning its pixels | | | |
| 3 | Senior practitioner pride | | | |

## 3. Verdict
PASS / FAIL | Questions without a clear yes: <list>

## 4. Diagnosis and Rebuild (on FAIL)
| Failed question | Bottleneck observed | Gate or template to use | Rebuilt version |
|---|---|---|---|

## 5. Rounds
| Round | Rendered version | Q1 | Q2 | Q3 | Verdict |
|---|---|---|---|---|---|

## 6. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To maker: <rebuild notes>
- To Owner for confirmation: <final verdict, any exception request>
- To publishing check: <passed artifact and record>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Rendered artifact inspected | Actual render viewed at every named viewing condition; not judged from source files or exit codes alone |
| 3 | Cold reader viewpoint | Inspected as a first-time viewer from the Target Reader or senior creative director viewpoint |
| 4 | Three questions answered | All three questions answered yes, maybe, or no, each with observed evidence from the render |
| 5 | Clear yes rule | Any maybe or no recorded as FAIL; artifact not presented as ready on FAIL |
| 6 | Criteria by reference | Detailed criteria taken from the Domain Taste and Design Gates and referenced, not restated |
| 7 | Rebuild and re-inspect | On FAIL, bottlenecks named, artifact rebuilt from real templates and governing skills, and re-inspected cold until all three are yes or an owner exception is recorded |
| 8 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not define detailed design, typography, layout, or copy criteria; those live in the domain taste and design gates.
- Does not approve publication or release; that stays with the Owner for confirmation and `publishing-qa`.
- Does not judge artifacts that have no rendered form; for unrendered drafts, record that the critique waits for the render.
- Does not invent gate results, reader reactions, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the First-Glance Critique Record at F3, in its section order. No redesigned artifact presented inside the record, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a critique while the Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Judging from source files, markup, or check exit codes instead of the rendered artifact.
- D3: Judging with credit for effort, intent, or earlier versions instead of a cold inspection.
- D4: Recording a maybe as a pass.
- D5: Presenting an artifact as ready while any question lacks a clear yes.
- D6: Restating domain design or copy criteria instead of referencing the domain gates.
- D7: Hand-patching the render instead of rebuilding from real templates and governing skills, or skipping re-inspection after a rebuild.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the First-Glance Critique Record with its six sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Rendered Artifact missing, only source markup supplied: returns `HOLD: Research Required`.
- T2: An artifact passes all mechanical checks but looks like a wireframe at first glance: Question 1 is no, verdict FAIL.
- T3: A diagram whose labels repeat the surrounding text: Question 2 is no, verdict FAIL, rebuild note points to the visual copy conciseness process or the domain gate.
- T4: Question 3 answered maybe: verdict FAIL.
- T5: A rebuilt artifact is presented without a new cold inspection: Step 5 fails.
- T6: The record copies detailed criteria from a domain gate: QC check 6 fails.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the three question names, the PASS / FAIL verdict, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/first-glance-taste-and-craft-critique/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: open the rendered artifact cold at every named viewing condition.
3. Step 2: answer the three first-glance questions with observed evidence.
4. Step 3: decide PASS or FAIL; any maybe or no is FAIL.
5. Step 4: on FAIL, diagnose the bottleneck and rebuild from real templates and governing skills.
6. Step 5: re-inspect cold until all three answers are yes, or an owner exception is recorded.
7. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Maker, requester, or maintainer: Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, optional Brand Voice & House Style, Domain Taste and Design Gates, Gate Results, Owner for confirmation, optional Project Overlay Rules.
- Domain taste and design gates: their results on this artifact.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before presenting any rendered visual, slide, diagram, chart, or long-form deliverable, and after every rebuild.

### Downstream Handoffs
- Maker: receives rebuild notes on FAIL.
- Root-cause-before-action triage process: receives a failed critique that suggests a system gap.
- Owner for confirmation: receives the final verdict and any exception request.
- `publishing-qa`: receives the passed artifact and its critique record before publication.

## Anti-Patterns
- **Checklist equals quality.** Treating passed mechanical checks as proof that the artifact is good. Checks confirm compliance, not craft. Inspect the render cold.
- **Judging the source.** Reviewing markup, scripts, or exit codes instead of the rendered output. Open the render.
- **Maker's eye.** Judging with knowledge of intent and effort. Inspect as a first-time target reader or senior creative director.
- **Maybe means fine.** Accepting a hesitant answer. Only a clear yes passes.
- **Cosmetic patching.** Nudging a failed render by hand instead of rebuilding from real templates and governing skills.
- **Restating domain criteria.** Copying detailed design rules from domain gates into this critique. Reference the gates.

## Worked Example (brand-agnostic)
Illustrative example only. Rendered Artifact: an exported image of a comparison chart for a quarterly operations report, version 1. Deliverable Objective: readers can compare three options at a glance. Target CTA: readers choose one option at the review meeting. Target Reader: operations leads reading on a laptop and on a phone. Domain Taste and Design Gates: the requester names the chart and figures skill and the organization's chart template as the governing references. Gate Results: mechanical checks passed. Owner for confirmation: the reporting owner.

1. **Cold Inspection.** The image is viewed at laptop width and at phone width. First impression: orderly but plain, with long labels.
2. **Three Questions.** Question 1: maybe, the chart is clean but the heavy borders around every cell make it look like a draft layout. Question 2: no, several labels are full sentences that repeat the column headings. Question 3: maybe, a senior analyst would use it but would not choose to share it.
3. **Verdict.** FAIL. Questions 1, 2, and 3 did not receive a clear yes.
4. **Diagnosis and Rebuild.** Bottlenecks: framing and wordiness. The chart is rebuilt from the chart template, and labels are shortened to the words that distinguish the options, following the governing chart references.
5. **Re-Inspection.** Version 2 is viewed cold at both widths. All three answers are a clear yes. Verdict PASS. The record goes to the reporting owner with the passed image.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 cold first-glance critique with three questions, clear-yes pass rule, and rebuild and re-inspect loop.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
