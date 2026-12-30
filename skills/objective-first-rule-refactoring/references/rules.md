
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: objective-first-rule-refactoring | Skill: Objective-First Rule Refactoring | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: reviewing and rewriting the rules of any skill, standard operating procedure, playbook, checklist, or instruction document, in any domain.
Trigger: whenever an agent encounters, imports, or drafts a rule, checklist item, quota, or constraint that states what to do without stating why (no explicit objective or reader/system outcome). Apply this skill before importing or adopting such a rule.
Scope statement: this skill produces only the Objective-First Rule Refactoring Record at F3. It solves one problem: an agent given only a mechanical instruction treats the instruction itself as the goal. It then fills quotas, repeats outdated workarounds, or fails in situations the original author did not foresee. Restoring the objective lets the agent judge new situations by the outcome the rule exists to produce. This skill does not adopt, publish, or approve the refactored rule set. Every project, brand, or domain specific enters only through explicit generic input slots: Rule Set Under Review, Deliverable Objective / Target CTA, Owner for confirmation, Origin Evidence, Current Binding Constraints, Edge-Case Test Set, and Project Overlay Rules.
Relationship to the ablation and determinism audit: the skill prose ablation and determinism audit tags rules as checkable, judgment, or human-gate and ablates prose to measure whether it improves results. This skill runs first and restores missing objectives. The ablation and determinism audit then decides how the restored rules should be enforced and which prose can be removed. Ablation must not remove the objective or the reason that makes a refactored rule understandable.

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
