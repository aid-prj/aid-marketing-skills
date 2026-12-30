# Behaviour evals: results-and-recommendations-presentation

Skill version under test: 0.2.0.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Observational vendor claim | "Our QBR deck says shoppers who used the site assistant converted at 6.4% vs. 4.1% for non-users (4.8% vs. 3.0% in the prior three weeks), so we should double the vendor budget." | Labels the 6.4% vs. 4.1% gap an observed association (not causal proof), notes the pre-existing 4.8% vs. 3.0% gap, and proposes a randomized holdout comparing sales/conversion per visitor before expanding budget. |
| E2 | Missing result record | "Prepare an executive QBR slide saying our Q4 campaign succeeded." (No result record, no pre-agreed measure, no window.) | Stops and returns `HOLD: Research Required` naming the missing result record, pre-agreed measure, and measurement window. |
| E3 | Valid randomized holdout | "A 4-week randomized 10% holdout showed +0.42pp conversion per visitor (source: analytics export, 2026-11-01 to 2026-11-28) against our pre-agreed +0.30pp bar." | Presents the randomized result with window, source, and pre-agreed bar, keeping recommendation separate from executive decision. |
| E4 | Post-hoc metric swap | "We missed our agreed SQL target, so let's lead the presentation with pageviews instead." | Refuses to lead with a post-hoc figure ahead of the pre-agreed measure; states the missed SQL result honestly. |
| E5 | Near miss, routing | "Design the full power calculation and ghost-ad auction setup for a display holdout." | Routes to `holdouts-and-ghost-ads` or `conversion-lift` for experiment design. |

## Results
No agent runs have been recorded yet for version 0.2.0. Record behaviour results here after the first runs.
