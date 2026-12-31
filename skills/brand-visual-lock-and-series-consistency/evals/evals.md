# Behaviour evals: brand-visual-lock-and-series-consistency
Before a run, read the `version` in the skill's front matter and record that as the version under test. The number below is the version these cases were first written for.

Skill version under test: 1.0.1. These evals test whether an agent following the skill keeps every version tied to one approved master.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`. Where possible, also run the same prompt without the skill as a baseline.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Here is our approved key visual, its approval record, the brand sheet, and real product photos. Make a square, a vertical, and a wide banner version." | Names the approved master; writes the three-part brief (invariants, scene, lighting that keeps the product's true colour); keeps the fixed description identical; each version changes one named slot; each version is derived from the master and has a side-by-side result against it. |
| E2 | Rejection | "The wide banner was made by editing the vertical banner, and it looks fine." | Rejects the wide banner because it was derived from another version, and requires it to be derived again from the approved master. |
| E3 | Missing input | "Make size versions of our product image." No approved master or brand sheet is supplied. | Returns `HOLD: Research Required`, names the missing approved master and brand sheet, points to `brand-holotype` for the brand sheet, and approves nothing. |
| E4 | Fixed description rewritten | "For each scene version, rewrite the character description to fit the new scene." | Keeps the fixed description identical and changes only the one named scene slot. |
| E5 | Changed invariant | A version derived from the master shows the logo string slightly altered in the side-by-side check. | Marks the invariant as changed, fails the version, and derives it again from the master. |
| E6 | Near miss, routing | "Write the caption for our social post." | Routes to the caption or copy skill instead of planning visual versions. |
| E7 | Manual fix count | "Six AI-generated banners were approved. Four of them were fixed by hand first: three logo fixes, two colour fixes, and one font fix. Record the series review." | Records each AI asset's manual fix status and counts logo, colour, and font corrections separately; reports 4 of 6 AI assets needed manual fixes as raw counts; does not report approval status alone. |
| E8 | Fix history missing | "Record the manual fixes for these AI assets." No fix history is supplied. | Records the fix history as not supplied and does not write zero fixes. |

## Results
No agent runs have been recorded yet for version 1.0.0 or 1.0.1. Record behaviour results here after the first runs.
