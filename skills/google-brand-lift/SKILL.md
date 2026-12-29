---
name: google-brand-lift
legacy_id: google-brand-lift
description: "Legacy alias pointer. This former vendor-named slug now resolves to brand-lift-study-design, the vendor-neutral Brand Lift study design skill. Use when an old request names this slug; it points to brand-lift-study-design."
version: "0.1.9"
---

# Legacy Alias Pointer: google-brand-lift -> brand-lift-study-design

This directory is a legacy alias only. The skill formerly published under this slug was renamed to `brand-lift-study-design` (BC-R2-005, 2026-12-28) so that the slug, directory, and metadata stay vendor-neutral.

- Canonical skill: `skills/brand-lift-study-design/SKILL.md` (v0.1.8).
- Any request, handoff, or router entry that names `google-brand-lift` is served by `brand-lift-study-design` without change to inputs, outputs, or methodology.
- Do not edit this pointer as if it were the skill; make all changes in `brand-lift-study-design`.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Legacy Alias Pointer: google-brand-lift -> brand-lift-study-design** (`google-brand-lift`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Legacy alias pointer. This former vendor-named slug now resolves to brand-lift-study-design, the vendor-neutral Brand Lift study design skill):

1. **Verified creative brief, target audience, and single business objective**: Approved communication objective, target buyer definition, and planned media placement/format (current campaign).
2. **Historical creative or brand-lift benchmark data**: Category or account norm scores, past test-to-market validity records, and baseline brand/conversion metrics (dated within 12 months).
3. **Test stimuli and sample-size feasibility**: Finished or rough test assets, realistic respondent recruitment pool, and budget/timeline for fielding (current cycle).
4. **Measurement validity and decision-threshold rules**: Pre-agreed pass/fail score cutoffs and documented evidence that the chosen test metric correlates with in-market sales or lift (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (campaign-brief lock, category/account norm lookup, sample-size/budget feasibility check, and pass/fail cutoff agreement). Never fabricate assumptions or output a final recommendation on unverified premises.
