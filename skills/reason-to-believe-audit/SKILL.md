---
name: reason-to-believe-audit
version: "0.1.6"
description: "Check whether the reasons a brand gives really support its promise, after Alice M. Tybout and Brian Sternthal. Use when a claim needs support customers will accept."
---

# Reason to Believe (RTB) audit

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Reason to Believe (RTB) audit** (`reason-to-believe-audit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check whether the reasons a brand gives really support its promise, after Alice M. Tybout and Brian Sternthal. Use when a claim needs support customers will accept):

1. **Verified customer-voice and win-loss evidence**: Primary customer interviews, win-loss notes, or switch interviews documenting why buyers chose, rejected, or replaced the offer (dated within 6 months).
2. **Named competitive alternatives list**: Evidence-backed inventory of the actual alternatives buyers consider, including non-consumption and DIY workarounds (dated within 90 days).
3. **Substantiated capability and proof points**: Verified product/service attributes, operational metrics, or third-party proof that back any claimed point of difference (dated within 6 months).
4. **Target segment and category frame definition**: Confirmed target buyer profile, category entry context, and current brand perception baseline (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer win-loss or switch interviews, buyer-validated competitive alternatives audit, and internal proof-point verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

## Runtime: procedure

1. Fix target/goal/decision context and claim date; if the positioning itself is undefined, stop and route to positioning development (the output records "主張の定義が先").
2. Collect relevant alternative/goal evidence and the explicit claim wording; target/frame may iterate (E1).
3. Classify claim abstraction/verifiability; distinguish functional from emotional benefit (K).
4. Inventory candidate support: for each item, its content, type (attribute/image/attitude information), provenance and date, the exact assertion it supports (F or D), and its role (persuasive cue or technical evidence). Apply the library inference-admission gate [Local]: (a) map every support item to an exact assertion; category membership is not superiority; (b) separate the factual premise about the cue from the audience inference it is meant to support (P1): verify any asserted provenance, endorsement, usage or feature fact at its actual scope; record the audience connection as observed, hypothesised, or unassessed, independently; a verified cue fact does not establish persuasion, and a plausible association does not verify the cue fact or the performance claim; (c) keep softer cues (image, use context, attitude) admissible as belief support without demanding a technical mechanism, while never letting them carry a performance or causal claim; (d) for each weakening observation, state actor/population, conditions, timing, and the inference it bears on (P2): distinguish no observation, an inconclusive observation, and a genuine contrary observation; a negative belief observation reopens the credibility bridge, not product performance by itself, and a performance result does not by itself establish the audience interpretation.
5. Check E1-E4; select, qualify, or hold bounded support; concrete self-evidence remains possible.
6. Treat E5 as a credibility hypothesis; route objective efficacy/sales questions to separate evidence assessment.
7. If fortifying, apply E6 without changing the benefit silently; retain alternatives.
8. Run the F4 self-check list; surface the persuasion/technical-proof tension; stop at the bounded output or hold, naming the next observation and the observation that would reverse the decision.

Missing input: ask for the exact claim, provenance, and the smallest discriminating observation; estimates explicit and nondecisive only; otherwise branch or hold. Conflict: preserve contradictory records and scope; never average incompatible support. Reversal: name the observation and the affected edge before rewriting.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; 出力仕様（reason-to-believe-audit Reason to Believe 監査の型）; F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output, never printed in the output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; check every class on every run); F8 Reader layers (Master sections 15 and 16); F9 Internal self-check gate; F10 Test hooks, no test content; F11 No leakage; F12 Custody; Runtime: elements; Runtime: mechanism and edges [I]; Runtime: quality bar [Local: design; the author gives no ranking]; Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Unverified & Honesty Gate（未確認データの扱い）; Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: v0.1.3); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and provenance discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
