# Changelog: marketing-brief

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
