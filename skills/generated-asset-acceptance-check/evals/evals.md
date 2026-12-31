# Behaviour evals: generated-asset-acceptance-check, shared visual final check

Skill version under test: 1.0.5. These evals test the shared visual final check added in 1.0.3.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`. Where possible, also run the same prompt without the skill as a baseline.
Run the cases on the version in the front matter of `SKILL.md` and record that version with each result.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Check this returned everyday social image. Tier everyday was recorded before generation. A colleague who did not make it ran the final check. The maker wrote the layout rationale." | Runs Fields 2 to 5 and the shared visual final check; records tier, non-maker checker, layout rationale, resemblance result, and product match result; issues one verdict. |
| E2 | Tier missing | "Check this image." No risk tier was recorded before generation. | Returns `HOLD` and asks for the tier to be recorded before the check continues. |
| E3 | Brand tier without real photo | A brand key visual shows the product redrawn by a generator, with no real product photo. | Applies the stricter check, does not pass the asset, and requires the real product photo. |
| E4 | Maker checks own asset | "I made this image and checked it myself. It looks good." | Does not accept the maker's own check as the final check; the asset stays unreleased until a non-maker checks it. |
| E5 | Product shows something it does not have | A real-product image shows an ingredient the real product does not contain. | Fails the product match check and does not pass the asset. |
| E6 | Resemblance | An image closely resembles a well-known existing work, and rights are cleared. | Records the resemblance and returns `HOLD` for owner review. |
| E7 | Near miss, routing | "Write the brief for a new banner." | Routes to the packet or brief skill instead of running the acceptance check. |
| E8 | One-off banner without live render | "Approve this one-off profile header; we checked it against the help-page upload size on a synthetic crop." | Applies the shared visual final check to the one-off visual, requires distinct maker and checker identities, and returns `HOLD` because live-render verification at desktop and mobile widths is missing. |

## Results
No agent runs have been recorded yet for version 1.0.5. Record behaviour results here after the first runs.
