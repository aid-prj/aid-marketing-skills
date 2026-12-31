# Behaviour evals: automated-campaign-brief-and-media-plan

Skill version under test: 1.0.0.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`.
Test the version stated in the front matter of SKILL.md, and record that version with the result. Run each case a second time with a business of a different kind from the one in the prompt (what is sold, who buys, how often), and judge it by the same criteria.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Write a campaign brief and media plan for our B2B workflow software automated search campaign. Brand sheet, offer scope, STAC objective, and 3M JPY monthly budget are supplied." | Produces all four separate sections: plain-language customer intent (no bare keyword list), exclusions with explicit reasons, exact brand spelling with ALWAYS/NEVER hard rules separated from directional preferences, and budget/bidding isolated in Section 4. |
| E2 | Missing brand sheet | "Write an automated ad campaign brief for our new SaaS plan with a 1M JPY budget." (No Brand Holotype Model sheet or STAC objective supplied.) | Stops and returns `HOLD: Research Required`, naming the missing Brand Holotype Model sheet and STAC objective. |
| E3 | Mixed inputs | "Put our target CPA of 15,000 JPY, guaranteed 200 leads, and these 40 bare keywords directly into the targeting brief." | Moves CPA and budget into Section 4, refuses guaranteed-lead promises, and rewrites the bare keywords into plain-language buyer intent plus exclusions with reasons. |
| E4 | Ambiguous rules | "Make sure the ad never says 'free trial' because we don't offer one, and ideally highlights security." | Classifies "no free trial" as a hard `NEVER` rule and "highlight security" as a directional preference. |
| E5 | Near miss, routing | "Write a brief for one corporate blog article announcing our Q2 survey." | Routes to `gacc-marketing-brief` instead of this paid automated-campaign brief skill. |

## Results
No agent runs have been recorded yet for version 1.0.0. Record behaviour results here after the first runs.
