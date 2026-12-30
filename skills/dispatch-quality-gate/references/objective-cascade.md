# Objective Cascade Schema and Enforcement Rules

## Objective

Every output and every fix can be traced to the objective it serves, inherited step by step from Strategy, so nothing gets made or fixed by rule-patching.

## Why It Matters

When a stage, brief, or fix starts from a list of rules or bans instead of an upstream objective, agents optimize for checklist compliance rather than reader outcome. When an upstream lock changes and downstream briefs or outputs are not updated, teams ship stale work that contradicts the current Strategy, Canonical Quadrant, Brand Holotype Model, or Perception Flow Model.

## Chain Stages (Strict Order)

Every stage in the chain declares one objective block. Stages inherit strictly downward in this order:

1. `strategy` (Strategy)
2. `canonical_quadrant` (Canonical Quadrant)
3. `brand_holotype` (Brand Holotype Model)
4. `perception_flow` (Perception Flow Model)
5. `brief` (Work Brief)
6. `output` (Deliverable Output)

## Stage Objective Block Schema

Define this block once here and reference it from the router and companion skills. Do not copy the schema into individual skills.

```yaml
objective_cascade:
  chain:
    strategy:
      objective_id: OBJ-STRAT-001
      stage: strategy
      lock_status: locked
      version: "1.0.0"
      sha256: "<optional-file-sha256>"
      locked_at: "2026-12-29 09:00 JST"
      stac_objective:
        specific: "Concrete audience and decision outcome."
        testable: "Observable test proving the objective is met."
        achievable: "Scope and resource fit."
        consistent: "Alignment with brand direction."
      observable_test: "Observable test proving the objective is met."
    canonical_quadrant:
      objective_id: OBJ-CQ-001
      stage: canonical_quadrant
      lock_status: locked
      version: "1.0.0"
      locked_at: "2026-12-29 09:10 JST"
      parent_objective_ref:
        objective_id: OBJ-STRAT-001
        version: "1.0.0"
      serves_parent: "Translates Strategy into the category frame and buyer trade-off."
      stac_objective:
        specific: "..."
        testable: "..."
        achievable: "..."
        consistent: "..."
      observable_test: "..."
```

### Required Fields per Stage Block

| Field | Required on | Meaning |
|---|---|---|
| `objective_id` | All stages | Stable unique identifier for this stage's objective. |
| `stage` | All stages | One of `strategy`, `canonical_quadrant`, `brand_holotype`, `perception_flow`, `brief`, `output`. |
| `stac_objective` | All stages | Stage objective in STAC form (Specific, Testable, Achievable, Consistent) per `stac-objective-setting`, either inline or via `path` to a locked STAC record. |
| `observable_test` | All stages (or inside `stac_objective.testable`) | Observable test that proves the objective is met. |
| `locked_at` | All stages | Timestamp when this stage's objective was locked. |
| `version` and/or `sha256` | Every stage referenced as a parent | Version string and/or SHA-256 digest used to detect upstream drift. |
| `parent_objective_ref` | All stages after `strategy` | Reference to the upstream stage: `objective_id` plus `version` and/or `sha256` (and optional `locked_at`). |
| `serves_parent` | All stages after `strategy` | Plain statement of how this objective serves its parent objective. |

## Lead with the Objective (Briefs and Fix Records)

Every work brief and every skill-fix pull request opens with:

1. **Objective served**: a `parent_objective_ref` (or `serves_objective_ref`) pointing into the locked chain.
2. **Observable test**: the concrete test that shows the objective is met.
3. **For fixes (`fix_record`)**: `missed_objective_id` (the objective the failed output missed) and `missed_stage` (the chain stage where it was missed).

Briefs and fix records that lead with rules or bans and have no objective are refused. Mechanical rules are permitted only under `backstop_rules`, explicitly labelled as backstops (`label: backstop`) subordinate to the stated objective.

## Companion Process Links (Cross-Reference Only)

- **STAC format**: `stac-objective-setting` defines how each stage's STAC objective and scoring criteria are written and locked.
- **Freshness at reuse**: `reuse-suitability-check` verifies that carried-over locks, briefs, or assets are still fresh against current upstream locks; a stale `parent_objective_ref` here is a mechanical failure of that check.
- **Downstream cascade on upstream change**: when any upstream stage objective changes, follow the Layer 0 upstream-change dependency cascade process to update dependent stages top-down before dispatching or showing downstream outputs.

## Mechanical Refusal Codes (`aid_dispatch_gate.py`)

| Refusal Code | Trigger |
|---|---|
| `OBJ_CASCADE_MISSING_OBJECTIVE` | A brief, stage, output, or fix record has no declared objective or STAC block. |
| `OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE` | A brief or fix record leads with rules or bans without a declared objective. |
| `OBJ_CASCADE_MISSING_TEST` | A brief, stage, output, or fix record lacks an `observable_test`. |
| `OBJ_CASCADE_BROKEN_PARENT` | A stage or output lacks `parent_objective_ref` or `serves_parent`, references an unknown or unlocked parent, or skips chain order. |
| `OBJ_CASCADE_STALE_PARENT` | A parent changed after the child was made (parent `version` mismatch, parent `sha256` mismatch, or parent `locked_at` later than the child's lock or creation time). |
| `OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE` | A fix record lacks `missed_objective_id` (or `missed_objective`) or a valid `missed_stage`. |
| `OBJ_CASCADE_UNLABELLED_BACKSTOP` | Mechanical rules appear outside `backstop_rules` or lack an explicit backstop label. |
