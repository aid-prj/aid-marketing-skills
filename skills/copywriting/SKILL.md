---
name: copywriting
legacy_id: FW-CN-009
version: "0.1.7"
description: "Write or improve marketing copy for a page, unit by unit, after Corey Haines's copywriting skill: diagnosis, claims that can be supported, headline and button options. Use for web pages, ads and product text. To correct a finished text, use copy-editing."
---

# Copywriting, skill

Header: FW ID FW-CN-009. Framework name: Copywriting. Author credit: Corey Haines, marketingskills collection, copywriting skill version 2.4.1, as prescribed by Master FW-CN-009 v1.0. Skill version: v0.1.7. Master: local settled Master v1.0, 2026-12-20 (no Drive Doc; local only lane).

## Mandatory output rules
BEGIN OUTPUT SPEC (Master section 2S, verbatim in the skill)
Output order in every run: first the 1 box (section 16 layer 1), then the full framework output (layer 2), then the plain-explanation block (layer 3). The framework output carries exactly these fields, in this order:
1. Diagnosis line: the situation (A blank or slop, B real voice present, or C point edit), in one line, with the evidence from the input that decides it.
2. Claim and gap ledger: one row per claim the brief or draft asks for, with the claim, its state (supportable, or declined), and, for a declined claim, why it falls short, the closest supportable alternative, and the exact evidence that would unlock it. A gap that blocks a line is flagged in the copy as [NEED: ...]. If no claim was declined and no gap exists, this field carries the single line: no claim declined, no gap.
3. Copy by unit: the copy, unit by unit, each unit named. In situation A, each unit is drafted from candidates and locked. In situation B, lines that already work are kept as written and marked kept; only lines that fail the three-question gate are changed, and each change is shown with its reason. In situation C, only the requested lines are returned, changed, with a one-line reason each, and every other line is stated as untouched.
4. Alternatives: for a full page run (situations A and B), two or three options for the headline and for the primary CTA, each with a one-line rationale held to the same claim standard as the copy. For a point edit (situation C), this field carries the single line: not applicable to a point edit.
5. Not done line: what this run deliberately did not change or do, named: sections left untouched, claims not written, and any excluded work (see the exclusions) that the brief asked for and this framework does not do.
6. Credit line, exactly: Credit: copywriting.
END OUTPUT SPEC

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: How to run; Elements in brief; Exclusions, named (Master section 13.3); No additions rule; Plain layer drafting rules; Deviation classes checked in the build sweep; Custody; Runtime self-check list (Master section 13.1, reproduced for the builder; run at the end of every output, recorded with the build records, never reproduced in any reader facing output); Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Summary-Card Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).
