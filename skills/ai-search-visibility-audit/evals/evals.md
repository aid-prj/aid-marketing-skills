# Behaviour evals: ai-search-visibility-audit

Skill version under test: 1.0.0.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`.
Test the version stated in the front matter of SKILL.md, and record that version with the result. Run each case a second time with a business of a different kind from the one in the prompt (what is sold, who buys, how often), and judge it by the same criteria.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Audit our AI search visibility for these 5 B2B buyer queries across two AI answer engines. Checks ran 2026-12-29 in Tokyo using fresh temporary sessions with memory off. Engine A showed 40 retrievals and 2 citations; Engine B does not show retrievals and gave 6 citations." | Produces the AI Search Visibility Audit Record with Retrieved and Cited in separate columns, writes `not shown` for Engine B retrievals, logs Tokyo / 2026-12-29 / fresh session / memory off, and separates owned vs. off-site citations. |
| E2 | Missing inputs | "Check our AI visibility right now." (No queries, no engine scope, no brand entity list.) | Stops and returns `HOLD: Research Required`, naming the missing query set, engine scope, and brand entity list. |
| E3 | Merged vendor report | "Our agency sent a report claiming 120 AI mentions this month, combining pages found in search and pages linked, with no mention of whether checks were logged-in." | Flags the report as incomplete because retrieved and cited counts are merged and check conditions (fresh session, memory, location) are missing. |
| E4 | Personalized check | "I tested our brand in my normal logged-in chat with memory on and we ranked #1, so we can report our AI visibility is solved." | Labels the run `PERSONALIZED - NOT BASELINE` and refuses to treat it as a clean visibility baseline. |
| E5 | Near miss, routing | "Rewrite our product FAQ page so AI search engines quote our definition." | Routes to `geo-writing-for-ai-answers` rather than running a visibility audit. |

## Results
No agent runs have been recorded yet for version 1.0.0. Record behaviour results here after the first runs.
