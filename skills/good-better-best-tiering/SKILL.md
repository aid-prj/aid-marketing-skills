---
name: good-better-best-tiering
version: "0.3.4"
description: "Design two or three versions of one offer at different prices, after Rafi Mohammed, with clear reasons to choose each. Use for service plans, menus and packages."
---

# Good-Better-Best tiering / versioning (Mohammed)

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Good-Better-Best tiering / versioning (Mohammed)** (`good-better-best-tiering`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design two or three versions of one offer at different prices, after Rafi Mohammed, with clear reasons to choose each. Use for service plans, menus and packages):

1. **Target buyer problem and purchase-trigger evidence**: Recent buyer interviews, inquiry transcripts, or customer support/RFP logs showing what buyers actually pay to solve (dated within 6 months).
2. **Comparable package and tier benchmarks**: Dated audit of rival tiers, deliverables, turnaround times, and add-on pricing in the target category or marketplace (dated within 60 days).
3. **Delivery capacity and unit-margin constraints**: Verified internal delivery hours, fulfillment bottlenecks, and minimum profitable margin per tier (dated within 90 days).
4. **Platform or commercial rules (where applicable)**: Current official fee schedule, package rules, and category policies for any marketplace or channel used (dated within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (buyer inquiry/RFP review, competitor package-and-tier benchmark audit, delivery-capacity costing, and current platform fee/rule verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

=== OUTPUT SPECIFICATION BEGINS ===

## Procedure (how the skill runs)

From the Master's order (Part A, Part 7 and Part 13), applied to the case facts:

1. Confirm source and module, the actual market/offer/context, the objective and the decision authority; keep unread originals held (edge D1).
2. Research heterogeneous needs/WTP and current alternatives before inventing three segments or prices (edge E1). If needs/WTP are unknown, the output is a research record, not a menu.
3. Form meaningful value/condition/price candidates; distinguish premium capture from incremental entry; assess simplicity and fences only under their named sources (edges E2, E3, E4, E6, E8). Two versions are a legitimate result.
4. Define common currency/period and the contribution/baseline/transition inputs; calculate only supported arithmetic or explicitly constructed scenarios, labelled as constructed (edge E7).
5. Only if the Varian module is invoked: state its assumptions and check the incentive constraints; never import its results into unrelated physical-service economics (edges E9, E10).
6. Specify the neutral research and the real outcome/transition checks; conclude with a candidate menu, a simpler structure, or an evidence hold. No actual pricing action follows from the record.
Missing decisive evidence: ask, branch with explicit assumptions, or return 未評価 / hold. Stop when a supported bounded recommendation or a concrete hold is possible and all five F4 checks pass; a complete-looking document is not the stop rule.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; 出力仕様（good-better-best-tiering 価格の段階づけ：グッド・ベター・ベスト）; F4 Mandatory self-check list (verbatim from the Master, section 13.1S; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master template section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (summary; the Master's Part A, Part 3 is the record); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; 14 Fidelity test pack (written from the held sources; stays in the Master; never copied into the runtime SKILL.md).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27); Version note (2026-12-28).
