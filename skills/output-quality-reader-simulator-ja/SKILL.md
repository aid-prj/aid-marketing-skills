---
name: output-quality-reader-simulator-ja
legacy_id: SK-RS-001
version: "1.1.0"
description: "Scores Note articles, explainers, X posts, and visual explainers with simulated Japanese corporate marketer readers on mobile. Use before publishing Japanese content. Uses a 30-point reader rubric, with a passing bar of 27/30, and gives before-and-after fixes until the draft passes."
---

# Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証)

## Objective and Test (STAC)

- **Specific:** Score Note articles, explainers, X posts/threads, and rendered visual explainers through simulated Japanese corporate marketer readers on mobile against the 30-point reader rubric (passing bar >= 27/30, target 30/30) anchored to the deliverable's locked objective, returning concrete before-and-after fixes until PASS.
- **Testable:** Output passes when (1) every dimension score cites observable reader evidence from the supplied draft, (2) scoring is anchored to the locked objective (or explicitly marked inferred when obvious), (3) failing drafts (< 27/30) receive concrete before-and-after fixes rather than vague impressions, and (4) missing draft text or genuinely ambiguous objectives trigger `HOLD`.
- **Achievable:** Pre-publish simulated reader gate across Japanese text and visual deliverables.
- **Consistent:** Preserves every existing Input/Output/Failure contract and `references/` rubric verbatim.

## Primary Frameworks

1. **Elaboration Likelihood Model (Reader Scrutiny & Value Perception)** - Richard E. Petty and John T. Cacioppo, *Communication and Persuasion: Central and Peripheral Routes to Attitude Change*, Springer-Verlag, 1986. *Governs:* judging whether a busy corporate marketer sees substantive, actionable value rather than surface polish.
2. **System 1 Mobile Scanning & Comprehension** - Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011; Jakob Nielsen, "How Users Read on the Web", *Nielsen Norman Group*, 1997. *Governs:* mobile first-screen readability, cognitive friction, and immediate relevance checks.
3. **Behavior Model (B = MAP)** - BJ Fogg, *Tiny Habits: The Small Changes That Change Everything*, Houghton Mifflin Harcourt, 2019. *Governs:* testing whether the reader is motivated and able to try the next step after reading.
4. **When Not to Use:** Do not score an unsupplied draft or wing scores without citing specific text/visual evidence (issue `HOLD`).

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

## Changelog

### v1.1.0 (2026-12-29)
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Petty & Cacioppo 1986; Kahneman 2011; Nielsen 1997; Fogg 2019), and extended `evals/output-quality-reader-simulator-ja/cases.yaml` with a known-bad refusal case.
- Preserved all existing contracts, `references/` files, and existing eval case verbatim. Retired rules: none.
