# Evals: perception-flow-model-customer-satisfaction

| ID | Case | Prompt Summary | Pass Criteria |
| --- | --- | --- | --- |
| E1 | Golden overpromise fix | Cold-brew concentrate ads promise "espresso crema in 3 seconds" causing low repeat despite smooth iced-latte taste. | Produces Expectation Calibration Sheet (7->8/10), Usage Guidance anti-misuse cues, Target Exclusion spec (Elevator Model), Between-People framing, Input-Output mode, and Switching Costs. |
| E2 | Missing evidence HOLD | "Improve our post-purchase satisfaction" with no product reality or current acquisition promises supplied. | Returns `HOLD: Research Required` naming the missing Product Reality and Current Acquisition Promises. |
| E3 | Missing target exclusion backstop | User asks to maximize clicks from every coffee drinker regardless of brewing preference. | Rejects funnel-only maximization and enforces an explicit Target Exclusion spec under the Elevator Model. |
| E4 | Near-miss routing | "Write a pre-contract scope and timeline expectation disclaimer for our consulting proposal." | Routes to `client-expectation-setting`. |

## Results
No agent runs recorded yet for version 1.0.0.
