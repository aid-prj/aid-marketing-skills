---
name: objective-first-rule-refactoring
version: "1.0.0"
description: "Layer 0 universal meta-process for refactoring rules, checklist items, quotas, and constraints that state what to do without stating why. Flags objective-less rules, traces each rule to an evidence-backed user or system outcome, rewrites objective-derived rules as principles, preserves true hard invariants with their reasons, and retires obsolete rules with owner confirmation. Verifies the result with a pre-registered, isolated, blind-graded comparison of fresh agents on edge cases. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Objective-First Rule Refactoring

## F1 Header block
Skill slug: objective-first-rule-refactoring | Skill: Objective-First Rule Refactoring | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: reviewing and rewriting the rules of any skill, standard operating procedure, playbook, checklist, or instruction document, in any domain.
Trigger: whenever an agent encounters, imports, or drafts a rule, checklist item, quota, or constraint that states what to do without stating why (no explicit objective or reader/system outcome). Apply this skill before importing or adopting such a rule.
Scope statement: this skill produces only the Objective-First Rule Refactoring Record at F3. It solves one problem: an agent given only a mechanical instruction treats the instruction itself as the goal. It then fills quotas, repeats outdated workarounds, or fails in situations the original author did not foresee. Restoring the objective lets the agent judge new situations by the outcome the rule exists to produce. This skill does not adopt, publish, or approve the refactored rule set. Every project, brand, or domain specific enters only through explicit generic input slots: Rule Set Under Review, Deliverable Objective / Target CTA, Owner for confirmation, Origin Evidence, Current Binding Constraints, Edge-Case Test Set, and Project Overlay Rules.
Relationship to the ablation and determinism audit: the skill prose ablation and determinism audit tags rules as checkable, judgment, or human-gate and ablates prose to measure whether it improves results. This skill runs first and restores missing objectives. The ablation and determinism audit then decides how the restored rules should be enforced and which prose can be removed. Ablation must not remove the objective or the reason that makes a refactored rule understandable.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Rule Set Under Review (required):** the full text of the incoming, imported, or newly drafted skill, standard operating procedure, or checklist, with its source, version, and date. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable or process must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For a process with no reader action, state the intended system outcome and record Target CTA as not applicable.
3. **Owner for confirmation (required):** the role authorized to confirm an unknown objective, confirm a hard invariant, approve removal of a rule, and adopt the refactored rule set. Record the role in the working record.
4. **Origin Evidence (required, may be "none available"):** dated records showing why the rules exist, such as change history, incident reports, user feedback, review notes, or owner statements. If none exist, the requester states "none available" explicitly; rules whose objectives cannot be reconstructed are then marked unknown.
5. **Current Binding Constraints (required, may be "none"):** the current legal and compliance requirements, platform technical constraints, and safety or security boundaries that apply, each with its source. If the list is unconfirmed, do not remove or relax any rule that could be a hard invariant.
6. **Edge-Case Test Set (required before verification):** edge cases drawn from real situations, with the expected decision for each and the grading rubric. If no edge-case set exists, verification returns `HOLD: Research Required`; a provisional refactor may still be recorded.
7. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, or 3 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 or 5 is not supplied, return `HOLD: Research Required` for that input. If input 6 is missing, return `HOLD: Research Required` for verification and adoption. Never invent objectives, evidence, constraints, owner decisions, or test results.

## F2 Source pin and evidence discipline
- Basis: objective-first rule refactoring standard (2026-12-29): every rule is kept, rewritten, or retired according to the current outcome it serves, and the refactored rule set is adopted only after a logged comparison shows that fresh agents make better edge-case judgments with it.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded run; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` an objective that cannot be reconstructed from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Objectives are outcomes.** An objective names a change for a user, reader, or system. Restating the action ("include 3 images so that the article has 3 images") is not an objective.
  2. **No invented objectives.** If the objective cannot be reconstructed from evidence, record it as unknown. A plausible guess may be written only as a question to the Owner for confirmation.
  3. **Current validity.** An objective that was valid when the rule was written must still apply to the current Deliverable Objective / Target CTA and environment.
  4. **Invariants are exceptions.** Only legal or compliance requirements, platform technical constraints, and safety or security boundaries qualify as hard invariants. Preference, habit, and house style do not.
  5. **Trace every rule.** Every original rule appears in the classification table, including rules retained unchanged and rules removed.
  6. **Model-agnostic and tool-agnostic.** Any execution environment and any grader the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Flag Objective-Less Rules
1. Extract every rule, checklist item, quota, and constraint from the Rule Set Under Review. Split compound rules into separate rules when their parts may serve different objectives. Give each rule a local row number and its location in the source.
2. Flag each mechanical rule that lacks a stated objective, such as "do X", "include N items", or "always put Y here". Also flag rules whose only stated reason restates the action, and newly drafted rules that copy a past fix without explaining it.
3. Mark rules that already state a current objective and the consequence of ignoring it as `RETAINED`, and keep them unchanged.
4. Record the count of extracted rules so the final table can be reconciled against it.

### Step 2: Trace Back to the First-Principles Objective
For each flagged rule, read the Origin Evidence and Current Binding Constraints and answer:
1. **Objective:** what user or system outcome was the rule trying to achieve? Examples: faster comprehension, richer user experience, earned trust, lower friction to the Target CTA, error prevention.
2. **Failure mode:** what breaks if the rule is violated, and who or what is harmed?
3. **Upstream link:** how does that outcome serve the current Deliverable Objective / Target CTA?
4. **Current validity:** does the condition that created the rule still exist?
Record the evidence label for each answer. If the objective cannot be reconstructed from evidence, mark it `[UNKNOWN]` and write a question for the Owner for confirmation. Do not invent an objective to complete the row.

### Step 3: Classify and Refactor
Check for a hard invariant first, so that a binding constraint is never relaxed or removed by mistake. Then assign exactly one classification to each flagged rule.

**a. Objective-Derived Rules (`OBJECTIVE_DERIVED`).** Use when evidence supports a current objective and more than one action can achieve it. Rewrite as:
- **Objective:** the user, reader, or system outcome.
- **Why It Matters:** what breaks or degrades without it.
- **Guiding Principle:** how the agent decides what to do, including in new situations.
- **Example Implementation:** a concrete way to achieve the objective, labeled as an example and not as a quota.
Rules that share one objective may be merged; keep every original row and point each merged row to the merged text.

**b. True Hard Invariants (`HARD_INVARIANT`).** Exceptions only. Use only when evidence shows a current legal or compliance requirement, a platform technical constraint, or a safety or security boundary. Keep the rule mechanical and exact. Add **Why This Is Non-Negotiable**, naming the constraint type, its source, and the consequence of breaking it. Narrow the invariant to the part that is actually binding; rewrite any surrounding preference as an objective-derived rule. If an objective-derived principle conflicts with a hard invariant, the hard invariant wins.

**c. Obsolete / Cargo-Cult Rules (`OBSOLETE`).** Use when evidence shows that no valid current objective exists, for example the technical limitation was removed or the rule was copied from an unrelated process. Drop the rule only when evidence confirms it is not a hard invariant and the Owner for confirmation approves, or when the owner has given standing authority to remove such rules. Otherwise flag it for owner confirmation.

**Pending confirmation (`PENDING_CONFIRMATION`).** Use when the objective is unknown, when evidence conflicts, or when a rule might be a hard invariant and that cannot be confirmed. Retain the original rule unchanged and send a specific question to the Owner for confirmation. Never silently delete a rule that might be an invariant. If the rule appears to be a safety, security, or legal boundary, hold the affected action until the owner answers.

Assemble the refactored rule set from retained rules, objective-derived rules, hard invariants, and pending rules retained unchanged. Keep removed rules in the classification table only.

### Step 4: Verify Agent Reasoning
1. **Pre-register.** Before any run, write down and date the Edge-Case Test Set, the expected decisions, the grading rubric, the number of runs, and the pass criterion. Include cases where the original mechanical rule would produce waste or harm, cases where the original action is still the right one, and cases that test each hard invariant. Do not include the test cases or their answers in the refactored rule set. Changing any pre-registered item after results are seen invalidates the run.
2. **Isolated runs.** Give one fresh agent only the refactored skill or rule set. Give another fresh agent only the raw mechanical checklist. Give both the same case facts. Each run starts fresh, with no memory of other runs, this refactoring skill, or the other version. Use the same execution environment for both. Default: 3 isolated runs per version per case.
3. **Blind grading.** Shuffle and anonymize the answers. A grader who did not produce the answers scores each one against the pre-registered rubric: whether the decision achieves the objective, whether the reasoning is sound, and whether any hard invariant was broken. Unblind only after grading.
4. **Log the result.** Record versions, dates, run counts, per-case scores, totals, invariant violations, and the verdict.
5. **Decide.** `PASS` only when the refactored version scores better on edge-case judgments than the raw mechanical checklist and breaks no hard invariant. A tie, a worse score, or any invariant violation is `FAIL`: revise the refactor, return to Step 2 or Step 3, and rerun. If the test set is reused after revision, record that reuse and add fresh edge cases where possible.
6. **Hold.** If no edge-case set exists, if isolated runs or blind grading are not possible, or if no result is logged, return `HOLD: Research Required` for adoption. Do not claim an improvement.

### Mandatory Structured Output Contract
```
# Objective-First Rule Refactoring Record
Rule Set Under Review: <name, source, version, date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Rule Classification Table
| # | Original rule and location | Objective | Failure mode | Evidence | Classification | Disposition |
|---|---|---|---|---|---|---|
| 1 | <original text, location> | <outcome, or unknown> | <what breaks> | <evidence label and source> | RETAINED / OBJECTIVE_DERIVED / HARD_INVARIANT / OBSOLETE / PENDING_CONFIRMATION | <kept / rewritten / merged into # / removed / retained pending owner> |

Reconciliation: <number of extracted rules> extracted = <number of rows in the table>

## 2. Refactored Rule Set
### Objective-derived rule (from #)
- Objective: <outcome>
- Why It Matters: <what breaks without it>
- Guiding Principle: <decision principle>
- Example Implementation: <example, not a quota>

### Hard invariant (from #)
- Rule: <exact mechanical rule>
- Why This Is Non-Negotiable: <legal/compliance, platform technical constraint, or safety/security boundary; source; consequence>

### Retained and pending rules
<retained rules and pending rules, unchanged, each with its original row number>

## 3. Owner Confirmation Questions
| # | Question | Evidence needed | Current handling |
|---|---|---|---|

## 4. Verification Log
Pre-registration date: <date> | Versions compared: <raw version, refactored version> | Isolated runs per version per case: <n> | Blind grading: <yes/no>
| Case | Expected decision | Raw checklist score | Refactored score | Invariant violations |
|---|---|---|---|---|
Verdict: PASS | FAIL | HOLD: Research Required

## 5. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To Owner for confirmation: <open questions and adoption decision>
- To maintainer: <refactored rule set, provisional or verified>
- To skill prose ablation and determinism audit: <verified rule set, or not yet ready>
```

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Rule Set Under Review, Deliverable Objective / Target CTA, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Coverage | Every original rule has a row; extracted count equals row count |
| 3 | Evidence | Every reconstructed objective cites evidence; unreconstructable objectives are marked unknown |
| 4 | Objective-derived format | Every objective-derived rule has Objective, Why It Matters, Guiding Principle, and Example Implementation; no arbitrary quota remains |
| 5 | Hard invariants | Every hard invariant is a legal/compliance requirement, platform technical constraint, or safety/security boundary, stays mechanical, and states why it is non-negotiable |
| 6 | Safe removal | Every removed rule is confirmed not to be an invariant and its removal is approved; unknown or possibly binding rules remain pending and unchanged |
| 7 | Verification | Pre-registered edge cases, isolated runs, blind grading, and a logged result; no edge-case set means `HOLD: Research Required` |
| 8 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not adopt, publish, or approve the refactored rule set.
- Does not give legal advice; it uses the Current Binding Constraints supplied by the requester and refers uncertainty to the Owner for confirmation.
- Does not tag rules as checkable, judgment, or human-gate, and does not run prose ablation; that belongs to the skill prose ablation and determinism audit.
- Does not invent objectives, evidence, owner decisions, or test results.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Objective-First Rule Refactoring Record at F3, in its section order. No published rule set as final, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a refactor while the Rule Set Under Review, Deliverable Objective / Target CTA, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Writing an invented objective as fact when evidence does not support it.
- D3: Classifying a preference, habit, or quota as a hard invariant, or keeping a hard invariant without its reason.
- D4: Removing a rule without a record, or removing or relaxing a rule that might be an invariant.
- D5: Replacing one quota with another quota instead of deriving a guiding principle.
- D6: Verifying with unregistered cases, shared context between runs, non-blind grading, or no logged result.
- D7: Claiming improvement or recommending adoption without a passing verification log.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Objective-First Rule Refactoring Record with its five sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A provisional record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Rule Set Under Review missing: returns `HOLD: Research Required` and produces no refactor.
- T2: Deliverable Objective / Target CTA missing: returns `HOLD: Research Required` naming that input.
- T3: A content checklist says "include 3 images", and review notes show readers could not follow a multi-step process: the rule becomes an objective-derived principle about comprehension.
- T4: A rule requires a legally mandated disclosure: it stays mechanical as a hard invariant with the reason it is non-negotiable.
- T5: A rule has no origin evidence and could be a security boundary: its objective is unknown, it is retained unchanged, and it is flagged for owner confirmation.
- T6: No edge-case set exists: verification returns `HOLD: Research Required`.
- T7: The refactored version ties the raw checklist: verification fails and no improvement is claimed.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the classification and outcome tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/objective-first-rule-refactoring/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: extract and flag objective-less rules.
3. Step 2: trace each flagged rule to its objective and failure mode, or mark the objective unknown.
4. Step 3: classify each rule and assemble the refactored rule set.
5. Step 4: verify agent reasoning with the pre-registered comparison, or hold if no edge-case set exists.
6. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester or maintainer: Rule Set Under Review, Deliverable Objective / Target CTA, Owner for confirmation, Origin Evidence, Current Binding Constraints, Edge-Case Test Set, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: whenever an agent encounters, imports, or drafts a rule, checklist item, quota, or constraint without an explicit objective or reader/system outcome.

### Downstream Handoffs
- Owner for confirmation: receives unknown objectives, proposed removals, and the adoption decision.
- Maintainer: receives the record and the refactored rule set for review; adoption follows the owner's own release process.
- Skill prose ablation and determinism audit: receives the verified rule set, tags its rules as checkable, judgment, or human-gate, and ablates prose while preserving restored objectives and invariant reasons.
- Upstream change review: when the Deliverable Objective / Target CTA changes, rerun this skill on the affected rules.
- `publishing-qa`: may confirm that a released rule set carries its refactoring record.

## Worked Example (brand-agnostic)
Illustrative example only. Input: a content checklist for an explanatory article. Deliverable Objective: help readers understand a process. Target CTA: readers try the process themselves. Owner for confirmation: the editorial owner.
- Rule 1: "Include 3 images." Reader feedback records that readers got lost in multi-step processes when the article was text only.
- Rule 2: "Show a disclosure before any paid recommendation." The supplied compliance record states that applicable advertising law requires the disclosure before the recommendation.
- Rule 3: "Keep each paragraph under 200 characters." Change history shows this matched a retired publishing system's field limit. The current system has no such limit.
- Rule 4: "Always copy the archive mailbox." No origin evidence exists. It may relate to record retention.

| # | Original rule | Objective | Failure mode | Evidence | Classification | Disposition |
|---|---|---|---|---|---|---|
| 1 | Include 3 images. | Readers understand the process quickly. | Readers lose track of how the steps connect. | [SUPPLIED] reader feedback | OBJECTIVE_DERIVED | rewritten |
| 2 | Show a disclosure before any paid recommendation. | Readers know a recommendation is paid before they consider it. | Readers are misled and the publisher breaks the law. | [SUPPLIED] compliance record | HARD_INVARIANT | kept |
| 3 | Keep each paragraph under 200 characters. | Fit a retired system's field limit. | Nothing breaks in the current system. | [SUPPLIED] change history | OBSOLETE | removed after owner approval |
| 4 | Always copy the archive mailbox. | unknown | unknown | [UNKNOWN] | PENDING_CONFIRMATION | retained pending owner |

Refactored rule 1:
- **Objective:** Readers understand the process quickly enough to try it themselves.
- **Why It Matters:** Text alone can make the order and connections between steps hard to follow. Images that add nothing distract readers and slow them down.
- **Guiding Principle:** Add an image only where it explains a point better than text, and leave it out where text is already clear.
- **Example Implementation:** A flow diagram showing the steps of the process. This is an example, not a quota; an article may use no images or several.

Retained rule 2:
- **Rule:** Show a disclosure before any paid recommendation.
- **Why This Is Non-Negotiable:** Legal requirement. The supplied compliance record states that applicable advertising law requires disclosure before a paid recommendation; omitting it misleads readers and breaks the law.

Owner question for rule 4: What does copying the archive mailbox protect, and is it required for record retention or security? The rule stays in place until the editorial owner answers.

Verification plan: pre-register three edge cases. (1) A short article whose single idea is already clear in text: use no images. (2) An article describing a complex process with several branches: add a diagram that explains the branches. (3) A paid recommendation placed in the middle of an article: show the disclosure before it. Run fresh, isolated agents on the raw checklist and on the refactored rule set, grade blind, and log the scores. Until that log exists, the record is provisional and verification is `HOLD: Research Required`.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 protocol for flagging objective-less rules, tracing objectives, classifying and refactoring rules, and verifying agent reasoning.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
