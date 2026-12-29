---
name: output-quality-reader-simulator-ja
legacy_id: SK-RS-001
version: "1.0.9"
description: "Strictly model-agnostic, tool-agnostic Japanese corporate marketer reader simulation gate for Note articles, framework explainers, X posts/threads, and rendered visual/business manga explainers (combined visual + text mode). Simulates 4 realistic Japanese in-house corporate marketer personas reading on mobile, scores a 6-dimension 30-point Reader Rubric (hard passing bar >= 27/30, floor >= 4/5, and >= 3/4 personas verdict 試す (Yes) with zero 試さない (No)), and outputs surgical Before -> After fixes with 守る箇所 protection until PASS before publish."
---

# Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証)

## Inputs / Outputs / Failure behaviour

**Inputs**
- The draft Note article, explainer, X post or thread, or rendered visual explainer.
- The locked objective and the reader rubric.

**Outputs**
- A 30-point reader score from simulated readers, and Before to After fixes until the passing bar is met.

**Failure behaviour**
- If a required reading file cannot be read, stop and say so.
- Below the passing bar, the draft is not ready to publish.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
