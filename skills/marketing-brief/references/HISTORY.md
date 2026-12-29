# Changelog: marketing-brief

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
