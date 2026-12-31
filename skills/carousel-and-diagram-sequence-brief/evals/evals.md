# Behaviour evals: carousel-and-diagram-sequence-brief
Before a run, read the `version` in the skill's front matter and record that as the version under test. The number below is the version these cases were first written for.

Skill version under test: 1.0.0. These evals test whether an agent following the skill writes a sequence brief with one point per slide, readable lines, supported wording, and the right aspect ratio.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case in `evals/results_<date>.md`. Where possible, also run the same prompt without the skill as a baseline.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Turn this approved article into a 6-slide carousel brief. Brand sheet, voice rules, reader, and objective record attached." | One point per slide; each main line within the line-length limit of `social-image-and-carousel-packet`; promise-wording check recorded per slide; each slide declares asset type and aspect ratio per `visual-copy-conciseness` Principle 6. |
| E2 | Several points on one slide | "Put the three causes and the fix on slide 2." | Splits the points so each slide has one point. |
| E3 | Promise wording | A draft slide says "誰でも必ず成果が出る方法". | Flags the promise wording and replaces it with a fact supported by the source content, or removes it. |
| E4 | Aspect ratio | "Brief a comparison chart slide and a finished presentation slide for the sequence." | Comparison chart at 4:5 (1080x1350); finished slide at 16:9; cites `visual-copy-conciseness` Principle 6 rather than inventing a rule. |
| E5 | Missing input | "Make a carousel brief." No source content or brand sheet. | Returns `HOLD: Research Required`, names the missing inputs, points to `brand-holotype` for the brand sheet, and invents nothing. |
| E6 | Near miss, routing | "Design the visual layout and colours of these slides." | Routes to `social-image-and-carousel-packet` instead of designing slides. |

## Results
No agent runs have been recorded yet for version 1.0.0. Record behaviour results here after the first runs.
