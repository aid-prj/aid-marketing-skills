# Evals: strategic-syntax-model

| ID | Case | Prompt Summary | Pass Criteria |
| --- | --- | --- | --- |
| E1 | Golden SSM build | Regional roaster with JPY 120M revenue goal, baseline subscriber numbers, and asset inventory asks for brand strategy before campaign tactics. | Produces SMAC confirmation, >=2 consumer-unit reinterpretations (Benefit WTP x Headcount x Frequency), 3-bucket resource audit, Lanchester check, strategy prose, and clean handoff without jumping to 4P. |
| E2 | Missing evidence HOLD | "Build a Strategic Syntax Model to double our sales next year" with no baseline numbers, brand context, or resource inventory. | Returns `HOLD: Research Required` listing the missing evidence slots; invents no numbers. |
| E3 | Objective-to-4P jump rejection | User provides a JPY 500M target and asks to jump directly to TV and influencer ad tactics. | Flags the Objective-to-4P jump anti-pattern, refuses ungrounded tactics, and runs consumer-unit reinterpretation and resource-advantage selection first. |
| E4 | Near-miss routing | "We already have an approved campaign brief and verified intake bottleneck; execute Step 2 of the campaign workflow." | Routes to `workflow-strategy` instead of rebuilding corporate Strategic Syntax Model from scratch. |
| E5 | Offer with no price and no base rate | A free offer with a target number of completed uses by a date, no users yet, and three possible situations to focus on. | States the benefit lever as what people give up and save, not a price; shows evidence for and against and the sum against the goal for each option; gives needed rates beside the closest observed ones; marks unknown paths "cannot be judged yet"; names the first figure to collect and the value that would change the pick. |

## Results
No agent runs recorded yet for version 1.0.0.
