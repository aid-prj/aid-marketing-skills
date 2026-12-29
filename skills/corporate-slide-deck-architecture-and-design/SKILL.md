---
name: corporate-slide-deck-architecture-and-design
legacy_id: SK-SD-001
version: "1.0.6"
description: "Universal, strictly model-agnostic and tool-agnostic corporate marketing slide deck architecture and design skill. Enforces Logical Structure First, Visuals Second across all 8 logical architecture principles (3 pre-design decisions, 5 locked premises, text skeleton first, horizontal storyline test, reader-subject action titles, standalone conclusion lines on data pages, executive summary and map first, 10-point storyline-first review), vertical proof per slide, logic-driven layout selection, and mode-matched Japanese corporate density. Outputs a copy-pasteable Japanese Markdown Slide-by-Slide Execution Packet by default."
---

# Corporate Slide Deck Architecture and Design (Universal Corporate Deck System)

## Procedure
1. **Intake (max 3-4 plain-Japanese questions/turn)**: capture deck type, final approver, single decision ask, reading mode, and available evidence (or enter Provisional Estimate Mode).
2. **Lock 3 Pre-Design Decisions & 5 Premises**: define approver criteria, standalone pages, 1 factual champion line, scope, and "will not do" list.
3. **Draft Plain-Text Skeleton**: write 2-sentence reader/decision brief, 1 assertive sentence per slide, and 1 feedback question. **One-shot rule**: emit the skeleton with its feedback question and continue in the same response to the full Execution Packet, marking layouts `骨子確認前の仮配置`; revise from the skeleton if feedback changes it.
4. **Run Horizontal Storyline Test**: verify Slide 1..Sn titles connect with `だから` / `なぜなら`, place executive summary + overall map first, and apply executive contrast/causality.
5. **Run 10-Point Storyline-First Review**: classify every defect into `表現修正`, `論拠・要素不足`, or `構成やり直し` and resolve structural issues first.
6. **Build Vertical Proof & Logic-Driven Layouts**: verify MECE proof per slide, assign Section 4 layouts, enforce standalone conclusion lines on price/comparison/schedule pages, and apply Section 3 mode-matched density + Section 5 visual guardrails.
7. **Emit Execution Packet & Assumption Ledger**: output the copy-pasteable Japanese Markdown packet and route finished slides to `readable-slide-design-check`.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Dual-Mode Terminal Output (Markdown Default + Optional Visual Card).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
