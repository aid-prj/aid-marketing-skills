# Changelog: marketing-brief

## v1.2.0 (2026-12-29)
- Page-cite cross-check (2026-12-29): Objective: every reader finds the cited statement on the printed page named. The book cites were compared with a second review record, CITATION_CHECK.md, and with the printed pages where the records differed in scope. No cite changed. The cross-check is recorded in [references/sources.md](sources.md).
- Page-cite verification (2026-12-29): Objective: every reader finds the cited statement on the printed page named. Fix record: at the citation check against the book page images, some cites to 『ブランディングの文法』 pointed to neighbouring pages or included pages on other topics. The cites are corrected, and each check is recorded under Page-cite verification in [references/sources.md](sources.md). The version is unchanged because this version has not been merged.
- Objective: a brief for one stimulus states the one Perception Flow Model perception change it must cause, keeps the tone tied to the Brand Holotype Model personality, fixes the go or no-go standard before the work is judged, and is signed by both the client and the agency, so a request that was never briefed cannot restart the work after the proposal.
- Added the Perception Flow Model transition fields (GAP_MAP row 14, figure 6-2 and its notes, pp. 289 to 293): the transition row, before and after perception, personality tone, action standards, and the no-unbriefed-rework rule in a new section 13, and client and agency sign-offs with dates in section 11. Each field states its objective in `SKILL.md`.
- The checker enforces them only under the transition contract, entered by the header `Brief contract: transition 1.2` or by recording any transition field. New codes: `TRANSITION_MISSING`, `BEFORE_PERCEPTION_MISSING`, `AFTER_PERCEPTION_MISSING`, `PERCEPTION_NO_SHIFT`, `PERSONALITY_TONE_MISSING`, `ACTION_STANDARDS_MISSING`, `DUAL_SIGNOFF_MISSING`, `DUAL_SIGNOFF_UNDATED`, `UNBRIEFED_REWORK_RULE_MISSING`, `UNBRIEFED_REWORK_RULE_WEAK`.
- Compatibility: briefs written under 1.1.x carry none of these fields and no contract line. They pass when they meet every 1.1 requirement, and are not put on HOLD for lacking the transition fields.
- Added `assets/creative-brief-template.md`, a companion one-page creative brief layout with nine fields and dual approval, paraphrased from figure 6-2 (pp. 289 to 293).
- Documented the brief-level insight as the dominant motive developed by marketers (GAP_MAP row 26, pp. 291, 292) and the three Perception Flow Model KPI types for action standards (GAP_MAP row 20, pp. 284, 288).
- Added `tests/test_transition_contract.py` and the fixture `tests/fixtures/transition_brief.md`.
- Synced the bundled checker in `skills/dispatch-quality-gate/scripts/check_marketing_brief.py`.

## v1.1.2 (2026-12-29)
- Objective: no statement ships without a brief that is accepted and current against the latest locked strategy.
- Fix record (missed objective and stage): at the brief check stage, the strategy record value ran to the end of the physical line, so a current version written in a same-line `Serves:` clause could satisfy the strategy lock, and a brief with no labelled strategy line fell back to other section 2 lines that name the strategy.
- The strategy record value now stops at the next field label on the same line. A brief with no labelled strategy line fails `UPSTREAM_LOCK_UNVERSIONED` instead of falling back.
- New `CASCADE_WAIVER_FUTURE_DATED`: a cascade waiver dated after the run date is refused.
- Set the version labels in `references/sources.md` and `tests/test_check_marketing_brief.py` to v1.1.2.
- Synced the bundled checker in `skills/dispatch-quality-gate/scripts/check_marketing_brief.py`.

## v1.1.1 (2026-12-29)
- Objective: no statement ships without a brief that is accepted and current against the latest locked strategy.
- Fix record (missed objective and stage): at the brief check stage, the strategy lock comparison read the whole of section 2, so a date or version on the Perception Flow Model line could satisfy the strategy lock, and a strategy lock header with no version or date skipped the comparison.
- The strategy lock is now compared only with the brief's own strategy record line in section 2 (`Strategy record:`; a `Strategy:` or `Strategy lock:` line is also read). The Perception Flow Model lock is compared only with the `Perception Flow Model lock:` line.
- New `UPSTREAM_LOCK_UNVERSIONED`: a cited strategy or Perception Flow Model lock whose header has no comparable version or date fails, instead of skipping the comparison.
- New `CASCADE_WAIVER_UNDOCUMENTED`: `--cascade-waiver <file>` checks an overlay waiver for a cascade opt-out. The waiver must name the overlay, carry a date (YYYY-MM-DD), state the waiver, and cite its objective on an `Objective:` line.
- `SKILL.md` step 8 now runs the MB-02 command with `--require-cascade --strategy-lock --pfm-lock`, and the Checks section lists exit 3. The `good_brief.md` fixture now carries the `## Objective cascade` section.
- Note: briefs written under marketing-brief 1.0.0 will HOLD until reissued, as expected, because they lack `Status: accepted`, dated `Audience evidence:` and the objective cascade.

## v1.1.0 (2026-12-29)
- Objective: every reader-facing piece gets a passing marketing brief built on current foundation locks and real audience evidence before drafting starts, enforced mechanically.
- Fix record (missed objective and stage): V2 review found that the brief requirement was not enforced mechanically at the brief and dispatch stages: the research stop was procedural only, a missing `Status:` line passed, `SKILL.md` inputs and template section 2 did not declare the foundation locks, Perception Flow Model lock, read-aloud record or cascade, and superseded locks passed the cascade check.
- Added required `Audience evidence:` with source and date (in section 4 or section 3); missing or undated evidence returns `HOLD: Research Required` (`HOLD_RESEARCH_REQUIRED`, exit 3).
- Required explicit `Status: accepted` in the header (`STATUS_MISSING` when absent, `NOT_ACCEPTED` otherwise).
- Added `Perception Flow Model lock:` to template section 2 and aligned `SKILL.md` declared inputs with MB-01 and MB-02.
- Added `--strategy-lock` and `--pfm-lock` verification and stale-lock rejection (`UPSTREAM_LOCK_STALE`, `UPSTREAM_LOCK_MISMATCH`, `PFM_LOCK_MISSING`).
- Synced bundled checker in `skills/dispatch-quality-gate/scripts/check_marketing_brief.py`.

## v1.0.0 (2026-12-29)
- Initial release of objective-first marketing brief skill and `scripts/check_marketing_brief.py`.
