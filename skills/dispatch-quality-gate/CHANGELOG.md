# Changelog: dispatch-quality-gate

## 1.0.0 - 2026-12-29

- Initial release. Adds the run manifest `aid-run-manifest.yaml` and the script `scripts/aid_dispatch_gate.py` with two stages, `dispatch` and `show`.
- Checks the foundation-order-gate result and the lock status of Strategy, Canonical Quadrant, Brand Holotype Model and Perception Flow Model; the STAC objective and scoring criteria locked before any draft; the research step; loaded skill versions against main; the reuse-freshness result; a non-maker reviewer; live-surface evidence for visuals and profile items; and the score ledger row.
- N/A allowed only with a reason code allowed for the field and deliverable type.
- Unit tests with pass and fail fixtures, including a reproduction of a profile banner run that skipped steps.
