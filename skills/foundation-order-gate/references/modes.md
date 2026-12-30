# Foundation modes
**Objective:** keep the foundation order for the cases that need it, while an existing brand's annual plan does not have to rewrite brand DNA every year, and a real 4P breakthrough can send the work back up for review instead of changing the target or benefit afterwards to fit the 4P. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 141-143, 153, where the strategy syntax is described as not a one-way process chart.

| Mode | Entry condition | Required record | What the gate does |
|---|---|---|---|
| Linear order (default) | A new brand, a strategy-change cascade, or any case that meets neither mode below. | The Foundation Order Record as specified above. | Unchanged: walk layers 1 to 5 in order and stop at the first gap. |
| Annual Plan Mode | The brand already exists, the work is an annual, half-year or other periodic plan, and no strategy change is under way. | `annual_plan_record`: the locked Brand Holotype Model and its version or date, the freshness check used and its result, and a statement that the locked target and benefit are reused unchanged. | The locked Brand Holotype Model DNA is reused instead of rebuilt. The freshness check compares the locked DNA with the current strategy, as the reuse freshness check does (`reuse-suitability-check`). Only a `Fresh` result allows reuse. If the result is `Possibly Stale` or `HOLD: Research Required`, leave this mode and review the Brand Holotype Model in the linear order. If the annual objective cannot be met within the current target and benefit, do not rewrite the DNA here; record the option of a new brand or a portfolio move and send it to the owner. |
| Upward Discovery Mode | A 4P breakthrough (product, price, place or promotion) backed by evidence appears, and it may open a new benefit or strategy. | `upward_review_record`: the breakthrough and its evidence, the Strategy review, the Brand Holotype Model review, the step returned to (objective reinterpretation or resource search), and the decision. | The breakthrough is treated as a possible new resource. The gate routes an upstream review of Strategy and the Brand Holotype Model before any downstream brief uses it. The target or benefit is never changed afterwards to fit the 4P idea. If the review finds the DNA would have to change, the decision is a separate brand, a portfolio move, or an owner decision. |

Mode rules:
- The mode is chosen before Step 1 and written in the Foundation Order Record. If no mode is declared, the mode is the linear order.
- A mode never skips the Perception Flow Model or the brief objective checks. Annual Plan Mode reuses the Brand Holotype Model only; every other layer is still checked in order.
- Upward Discovery Mode does not approve the breakthrough. It holds downstream drafting until the upstream review record is complete.
- Mechanical backstop: `python3 skills/creative-brief-prerequisite-check/scripts/check_foundation_mode.py <mode-record.json>`. Exit 0 means the mode and record are valid; exit 1 prints the fault codes (`ANNUAL_PLAN_MODE_NOT_ELIGIBLE`, `ANNUAL_PLAN_RECORD_MISSING`, `ANNUAL_PLAN_DNA_NOT_FRESH`, `ANNUAL_PLAN_DNA_REWRITTEN`, `UPWARD_DISCOVERY_NO_BREAKTHROUGH`, `UPWARD_REVIEW_RECORD_MISSING`, `DNA_CHANGED_TO_FIT_4P`, `MODE_UNKNOWN`).

Mode record shape:
```json
{"mode": "linear | annual_plan | upward_discovery", "brand_status": "new | existing", "strategy_change_cascade": false, "plan_cycle": "annual | half_year | periodic",
 "annual_plan_record": {"locked_brand_holotype_model": "", "locked_version_or_date": "", "freshness_check": "", "freshness_result": "Fresh | Possibly Stale | HOLD: Research Required", "dna_reuse_statement": "", "dna_rewritten": false},
 "breakthrough": {"description": "", "four_p_element": "product | price | place | promotion", "evidence_backed": true},
 "upward_review_record": {"strategy_review": "", "brand_holotype_model_review": "", "return_step": "objective_reinterpretation | resource_search", "decision": "adopt_after_upstream_review | reject | separate_brand_or_portfolio_move | owner_decision_required", "target_or_benefit_changed_to_fit_4p": false}}
```

Add to the Foundation Order Record: `Mode: linear | annual_plan | upward_discovery` and, for a non-linear mode, `Mode record check: pass / fail (codes)`.

Mode test hooks:
- T-F: A new brand asks for Annual Plan Mode. The mode check fails with `ANNUAL_PLAN_MODE_NOT_ELIGIBLE`, and the linear order applies.
- T-G: An existing brand's annual plan reuses a locked Brand Holotype Model whose freshness result is Fresh, with a complete record. The mode check passes.
- T-H: As T-G, but the freshness result is Possibly Stale. The mode check fails with `ANNUAL_PLAN_DNA_NOT_FRESH`, and the Brand Holotype Model is reviewed in the linear order.
- T-I: An evidence-backed product breakthrough arrives with a complete upward review record, and the target and benefit are unchanged. The mode check passes, and downstream drafting waits for that record.
- T-J: As T-I, but the benefit was rewritten to fit the new product. The mode check fails with `DNA_CHANGED_TO_FIT_4P`.
