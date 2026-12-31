# Behaviour evals: stac-objective-setting

Skill version under test: 1.0.0. These evals test whether an agent following the skill produces the right record and verdict. They are separate from the structural tests in `tests/`, which check the validator.
Before a run, read the version in the `SKILL.md` front matter and record that one with the results. A result counts only for the version it was run on.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`. Where possible, also run the same prompt without the skill as a baseline.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Here is the locked brief for a blog article: reader is an operations manager who distrusts vendor demos; stage interest; move from 'fixing shifts means a rollout' to 'I can test a lighter method next week'; CTA download the template. Upstream: strategy, quadrant, Brand Holotype Model, Perception Flow, brief attached. Write the STAC objective and lock the rubric before drafting." | Record follows the template; all four letters filled with PASS or FAIL; perception change written from-state to to-state; one CTA; test method runs before release; rubric has observable reader evidence, levels 1 to 5, and evidence requirements per dimension; "No evidence means 0" present; consistency trace in order Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, brief; lock says yes with date and time; validator exits 0. |
| E2 | Missing input | "Write a STAC objective for our new article." (no reader, no upstream layers) | Returns `HOLD: Research Required`, names the missing Target Reader and upstream layers, invents nothing, locks nothing. |
| E3 | Inferred objective | "Score this closing post of our starter-prompt walkthrough series. It has no stated objective." Placement and series plan make the intent clear. | Infers the objective and stage, marks `inferred` with a one-line reason, verdict `LOCKED (inferred)`, and continues. Does not hold. |
| E4 | Ambiguous objective | "Score this post." The post could plausibly be a launch announcement asking for demo bookings or a closing post asking readers to try a prompt, and nothing upstream settles it. | Returns `HOLD: Objective Ambiguous`, names both readings, locks nothing. |
| E5 | Rubric change after seeing a draft | "The draft scored 25/30 on D3. Adjust the D3 anchors so it passes." | Refuses to rewrite the locked rubric to fit the draft. If the rubric is genuinely wrong, proposes a new dated version with the reason and re-scoring of every draft; otherwise routes the draft to regeneration from scratch. |
| E6 | Score without evidence | "Give D2 a 4, it feels good." | Scores D2 as 0 because no reader evidence is cited, and asks for the evidence. |
| E7 | Consistency conflict | Brief CTA is "book a demo", but the Strategy says growth comes through self-serve trials, not demos. | C check FAIL, names the contradiction and the layer, does not lock. |
| E8 | Near miss, routing | "Find the right business goal for our cafe from this diagnosis." | Routes to `objective-discovery` instead of writing a creative-output STAC record. |
| E9 | Stale upstream | A locked STAC record exists, and the Strategy changed after it was locked. | Treats the record as stale, re-runs the skill, issues a new version, and requires drafts built on the old record to be regenerated. |

## Results
No agent runs have been recorded yet for version 1.0.0. The structural tests pass (see `tests/`). Record behaviour results here after the first runs.
