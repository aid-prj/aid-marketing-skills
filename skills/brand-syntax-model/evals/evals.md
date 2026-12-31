# Evals: brand-syntax-model
Before a run, write down the `version` in the skill's front matter as the version under test.
E1 uses the same case as the worked example in SKILL.md, so a pass can come from copying. Also run E1 on a case from a different category that is not in the skill, and record both results.

| ID | Case | Prompt Summary | Pass Criteria |
| --- | --- | --- | --- |
| E1 | Golden reverse-engineering | Reverse-engineer a botanical refillable dish-soap brand from its 4P facts, consumer context, and category criteria. | Maps WHO & WHAT in consumer-benefit terms (passes WHAT_IS_PRODUCT check), defines WHERE shift, aligns 4P to Concept, and completes POP/POF/POD placement check. |
| E2 | Missing evidence HOLD | "Map our Brand Syntax Model" with only a product name and no consumer or category evidence. | Returns `HOLD: Research Required` naming the missing consumer and category evidence. |
| E3 | WHAT = Product rejection | User defines WHAT as "our 500ml stainless insulated bottle" and starts from Instagram ad ideas. | Flags `WHAT_IS_PRODUCT` and the 4P-first violation, and rewrites WHAT as consumer-side meaning/benefit before mapping WHERE and HOW. |
| E4 | Near-miss routing | "Check our existing one-page brand plan against P&G's classic Who-What-How triad." | Routes to `who-what-how` (noting Brand Syntax Model adds WHERE if market creation is also needed). |

## Results
No agent runs recorded yet for version 1.0.0.
