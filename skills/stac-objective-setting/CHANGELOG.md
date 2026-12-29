# Changelog: stac-objective-setting

## 1.1.0 - 2026-12-29
- Page-cite cross-check (2026-12-29): Objective: every reader finds the cited statement on the printed page named. The book cites were compared with a second review record, CITATION_CHECK.md, and with the printed pages where the records differed in scope. No cite changed. The cross-check is recorded in [references/sources.md](references/sources.md).
- Page-cite verification (2026-12-29): Objective: every reader finds the cited statement on the printed page named. Fix record: at the citation check against the book page images, some cites to 『ブランディングの文法』 pointed to neighbouring pages or included pages on other topics. The cites are corrected, and each check is recorded under Page-cite verification in [references/sources.md](references/sources.md). The version is unchanged because this version has not been merged.
- Objective: each objective is checked by the rule that fits how it will be judged.
- Added the routing between SMAC and STAC (GAP_MAP row 13): SMAC for business objectives and post-launch KPI objectives (『ブランディングの文法』, pp. 129 to 130 and p. 247), STAC for pre-release creative objectives. STAC stays the rule for pre-release creative objectives.

## 1.0.0 - 2026-12-29
- Initial release. Defines STAC (Specific, Testable, Achievable, Consistent), the AI-era restatement of SMAC with Measurable replaced by Testable.
- Procedure to write the objective anchor (declared or inferred), write the four letters, derive the scoring rubric from the objective with observable reader evidence and anchored 1 to 5 levels, lock both before drafting, score with cited evidence (no evidence means 0), and log results in the output score ledger.
- Consistency trace in bottom-up order: Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, brief.
- Template, worked examples (good, bad, inferred), structural validator with tests and fixtures, and behaviour evals.
