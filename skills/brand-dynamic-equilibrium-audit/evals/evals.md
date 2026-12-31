# Evals: brand-dynamic-equilibrium-audit
Test the version stated in the front matter of SKILL.md, and record that version with the result. Run each case a second time with a business of a different kind from the one in the prompt (what is sold, who buys, how often), and judge it by the same criteria.

| ID | Case | Prompt Summary | Pass Criteria |
| --- | --- | --- | --- |
| E1 | Golden audit catching name-only reuse | 18-year-old sleep bath-salt brand with stagnant packaging proposes keeping the name for a morning marathon-recovery line. | Flags `FAIL`, catches Cause 1 (Outdated 4P), Cause 2 (Careless DNA Stretch), and `FAIL: NAME_ONLY_REUSE_TRAP`, and separates DNA protection from 4P renewal. |
| E2 | Missing evidence HOLD | "Audit our brand's dynamic equilibrium" with no Brand Holotype Model or 3-year 4P history. | Returns `HOLD: Research Required` naming the missing records. |
| E3 | 4P-first reverse flow | Brand manager launches trendy short-form comedy skits unrelated to the brand's clinical-reliability benefit. | Flags Cause 3 (4P-First Reverse Flow) and routes back to `brand-syntax-model`. |
| E4 | Near-miss routing | "Evaluate whether our coffee brand should extend into branded ceramic mugs using Aaker and Keller's five fit questions." | Routes to `brand-extension-fit`. |

## Results
No agent runs recorded yet for version 1.0.0.
