---
name: slide-quality-review-simulator-ja
version: "1.0.6"
description: "Strictly model-agnostic, tool-agnostic Japanese executive presentation craft reviewer simulator. Audits any slide deck or slide outline (PowerPoint, Google Slides, Keynote, PDF, rendered images, or Markdown blueprint) through a rigorous 3-second executive scan, 7-dimension 35-point rubric, instant red-flag triggers, slide-by-slide Before-to-After tear-down, and surgical rewrite loop until PASS before delivery."
---

# Slide Quality Review Simulator (日本語プレゼン資料 厳格レビュー・シミュレーター)

## Inputs / Outputs / Failure behaviour

**Inputs**
- The slide deck or outline, rendered or in a reviewable form.

**Outputs**
- A score on the executive review rubric, red flags, and slide-by-slide fixes.

**Failure behaviour**
- If the deck cannot be inspected, do not score it. A score without the slide evidence is not a result.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Dual-Mode Terminal Output (Markdown Default + Optional Visual Summary).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
