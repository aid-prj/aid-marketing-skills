---
name: porters-five-forces
version: "0.4.4"
description: Diagnose how the structure of a defined industry distributes bargaining leverage and pressures industry returns, and hand off a descriptive, conditional positioning contrast, using Porter's Five Forces as specified in Master Working v0.8 (1979 article and 2008 restatement held distinct). Use when the question is why profit does or does not stay in an industry like the user's, who captures the value, and which customer group, channel, stage or offering is more or less exposed. Route away from investment, entry/exit, business-option and implementation choices, from campaign or tactic planning, and from structural-move appraisal (porters-five-forces).
---

# Porter's Five Forces

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Porter's Five Forces** (`porters-five-forces`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose how the structure of a defined industry distributes bargaining leverage and pressures industry returns, and hand off a descriptive, conditional positioning contrast,...):

1. **Named competitor set and current market-move records**: Dated review of direct and indirect rivals' public offers, pricing, distribution, financial/filing disclosures, and recent launches (dated within 90 days).
2. **Verified industry demand and structural trend data**: Primary trade statistics, government/association reports, or credible market-research series with source and publication date (dated within 12 months).
3. **Internal company capability and performance baseline**: Verified revenue mix, win-loss rates against named rivals, cost structure, and resource constraints (last 4 quarters).
4. **Channel, supplier, and regulatory context facts**: Documented distributor/platform terms, supplier dependencies, and active legal or regulatory changes affecting the category (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (dated competitor offer/pricing audit, primary industry-data verification, and internal win-loss/capability review). Never fabricate assumptions or output a final recommendation on unverified premises.

## MANDATORY OUTPUT RULES, verbatim (F3)
*Copied word for word from the Master of record (Working v0.8), its OUTPUT section. Do not paraphrase, summarize, or reorder.*

Lead with the scoped diagnosis and its confidence. Explain the controlling mechanism and strongest contrary evidence, distinguish the other material forces without forcing equal coverage, use available quantities and the qualified historical-return check, identify decisive unknowns, and close with the conditional descriptive positioning handoff. Use a form and length appropriate to the user's task.

*The Master's PURPOSE boundary is part of this specification: this interface produces an industry diagnosis and a descriptive, conditional positioning handoff. It does not choose an investment, entry/exit, business option or implementation plan, or predict a future profit number.*

---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: Header Block (F1); Full-Sweep Log (0.3.0 → 0.4.0); Reader Layers & Fixed Shape (F8); Exclusions, Named (F5); No Additions Rule (F6); Runtime; Mandatory Self-Check List (F4) & Internal Self-Check Gate (F9); Five binary checks before answering; Plain-explanation check (the library) - carried from package 0.3.0; Deviation-Classes Checklist (F7, D1–D21); Test Hooks (F10) & No Leakage (F11) & Custody (F12); Preserved Reference Layer; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: Source Pin & Evidence Labels (F2).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27).
