## F1 Header block
Skill slug: owned-media-platform-selection-ja | Skill: Owned-Media Platform Selection (Japanese Corporate Marketers) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-29) | Scope: choosing, phasing, and retiring owned-media publishing and newsletter platforms for Japanese in-house corporate marketers and lean marketing teams.
Scope statement: this skill produces only the six-field owned-media platform decision record at F3 (decision intake and operating measure, Role Split Audit, 6-Axis Evaluation Matrix, Phased Rollout and Launch Trigger Gate, Kill / Rollback Criteria, and the one-page A4 Japanese Decision Sheet) plus the handoff record. It closes a proven capability gap: no existing skill decides owned-media publishing platforms across newsletter ownership, Japanese localization, corporate-inbox deliverability, and phased rollout. It builds on `content-type-optimizer` (platform and conversion bridge), `media-choice-reach-efficiency-effectiveness` (touchpoint comparison), `proact-decision-making` (objectives, alternatives, trade-offs), `strategic-decision-check` (decision quality), and `decision-journal-and-kill-criteria` (pre-commitment and kill triggers), and adds the platform-specific role, localization, deliverability, upkeep, and rollout rules those skills do not carry. It is strictly model-agnostic and tool-agnostic: it names no AI model, requires no AI product, and works in any writing or planning environment the marketer already uses. Publishing and newsletter platforms (for example Note, Ghost, theLetter, Substack, beehiiv, Zenn, note pro, or a static site) appear only as neutral market examples to be scored against the criteria; the skill never pitches, ranks by brand, or recommends a platform before the evidence in the matrix supports it. It does not write articles, set up accounts, publish, subscribe, cancel, or send email. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every touchpoint job is assigned to exactly one role in Field 2, and no platform is rejected for failing a role it was not assigned.
- All six axes are scored for every candidate, each score carries an evidence label and access date or 材料なし.
- A3 and A4 are treated as gates; no surface is publicly launched with A3 要確認 or A4 不合格.
- Phase 1 names the public surfaces; every Phase 2 opening names a quantitative demand trigger, threshold, and review date.
- Field 5 contains the 30-day audit, the spam-rate kill, and the upkeep-hours kill, each with a rollback action.
- The Field 6 sheet is filled in Japanese, fits one A4 page, and matches Fields 2 to 5.
- No platform is pitched or recommended before the matrix supports it; platforms appear only as neutral examples.
- Zero em dashes (U+2014) or horizontal bars (U+2015), zero personal names, zero AI seat or vendor-model names, zero retired taglines, and zero internal IDs in reader text.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not write, edit, or package articles, posts, or newsletters.
- Does not create accounts, change plans, publish, subscribe, cancel, import contacts, or send email.
- Does not choose paid advertising placements or media budgets (handled by `media-choice-reach-efficiency-effectiveness` and `objective-and-task-budgeting`).
- Does not give legal advice on consent or email law; consent handling is recorded and referred to the owner's compliance review.
- Does not invent prices, localization states, deliverability results, or opt-in rates.

## F6 No additions rule
No seventh axis, no fourth role, no platform recommendation without matrix evidence, no second surface without a quantitative trigger, and no vendor or AI model recommendation.

This keeps the matrix comparable. A requirement of this case that no axis holds goes into Field 1 as a constraint with its evidence, and can reject a candidate there.

## F7 Deviation classes
- D1: Letting one platform serve a role it fails (for example counting non-exportable followers as an owned list).
- D2: Scoring a platform without evidence labels, or relying on a NOT VERIFIED fact for a launch decision.
- D3: Launching a second surface on interest, a paid subscription, or a competitor's choice instead of a quantitative demand trigger.
- D4: Publicly launching a surface before the Japanese localization check or the corporate-inbox deliverability gate passes.
- D5: Missing or vague kill criteria (no metric, no threshold, no time box, or no rollback action).
- D6: Pitching a platform by brand, naming an AI model or vendor tool, or leaking em dashes or internal IDs into the decision sheet.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 steps, this week, in scope) / 上司への伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F7, and F8 before delivery; record pass/fail with build; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a launch decision for a Japanese corporate marketing publication with one discovery platform and one owned hub candidate produces a role split, a full 6-axis matrix, a Days 1 to 30 single-surface plan, and quantitative Phase 2 triggers, (b) a request to open a second surface with no demand data returns "do not open yet" with the missing trigger named, (c) a candidate failing the corporate-inbox test at 2 of 3 addresses triggers the spam-rate kill, and (d) `aid_doc_check.py` v2.0 and `aid_release_gate.py` exit 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, private file paths, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.
- Maintainer: the library Skills Architecture
- Target repo: aid-prj/aid-marketing-skills
- Path: skills/owned-media-platform-selection-ja/SKILL.md
