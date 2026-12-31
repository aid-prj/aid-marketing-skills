---
name: publishing-qa
legacy_id: publishing-qa
version: "0.1.17"
description: "Check one piece just before publishing: right version, images, links, credits, numbers and search fields. Use as the last gate for an article or page. For a queue of scheduled posts, use scheduled-queue-qa."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Publishing QA and Operations

For a [preflight rebuild](../../docs/preflight-rebuild.md), match every applicable check to the exact text and assets under review. Verify that the original and each alternative used the same applicable rubrics. Reopen affected checks on any edit. Recommend one passing draft with its decisive reason. When none qualifies, identify the specific unresolved fact or failed condition and mark the strongest supported direction provisional. A copy score cannot clear a release hold.

Keep the full fields, credits, source addresses, identifiers and run records internal. The owner sees only the verdict and reasons, the scored alternatives, filled inline sheet images and the next step. Write every judgment in words or omit the table. Show estimates with reasons and unknowns explicitly on the sheets even during a hold. Offer to make the next useful artifact and request only indispensable owner-held input. For this review, Field 7 stops at an internal readiness decision. Silence grants no permission. Do not schedule, publish, send or spend.

For visuals, follow the [theme rules](../../templates/theme.md). Show how colors, type and style fit the brand strategy, identity or user input. Use neutral grayscale only as fallback. Never copy slide colors into logos.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The piece about to be published, including its version, images, links, credits, numbers, and search fields.

**Outputs**
- A ready or not-ready result, with the problems found.

**Failure behaviour**
- If the body, images, or links cannot be checked, do not call it ready. A queue of scheduled posts goes to scheduled-queue-qa.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Piece identity and version completeness: the piece named with its platform, its title, and its version set. Where the plan for the piece requires both language versions, the _JA and _EN versions are each present and each is the current version; a missing version, a stale version standing in for the current one, or a version whose language label does not match its contents is a failed check. Where the plan requires one language only, that requirement is stated and the absent version is recorded as not required, never as missing.
Field 2. Images present and passed: every image slot named in the piece plan is filled with the intended image in its finished form, in the right slot, at the size the platform requires as supplied. For every image item, the record shows the image was shown to the owner in its finished form and passed by him before any publishing step; an image with no such record, an image still in draft form, or an image in the wrong slot is a failed check. A piece with no image slot records that fact and this field is marked not applicable with its reason.
Field 3. Links and affiliate tags: every link in the piece is opened or otherwise verified against its named target as supplied, and resolves to that target; a link that fails, redirects to a different target, or has no named target is a failed check. Where the piece plan requires an affiliate tag, the tag is present on the links it covers and is the tag the plan names; a missing tag, a tag on a link it does not cover, or a tag that differs from the plan is a failed check. A piece with no links, or no affiliate requirement in its plan, records that fact and the affected part of this field is marked not applicable with its reason.
Field 4. Credits and licences: the piece carries a passed credit and licence check record under 出典・権利確認（`fact-checking-ja` 出典・権利欄） for every credited work, quotation, figure, and licensed asset it uses, and every credit line in the piece matches that record exactly. A piece with no passed 出典・権利確認（`fact-checking-ja` 出典・権利欄） record, a credit that differs from the record, or an asset whose licence the record does not cover is a failed check. A piece using no credited or licensed material records that fact and this field is marked not applicable with its reason.
Field 5. Numbers check: every number, statistic, ranking, price, and comparison in the piece carries a passed numbers check record under 数値・比較の事実確認（`fact-checking-ja` 数値・比較欄）. A number with no such record, a number that differs from the record, or a comparison the record does not cover is a failed check. A piece with no numbers records that fact and this field is marked not applicable with its reason.
Field 6. SEO fields: the search fields the platform requires as supplied (title field, description, and tags or their platform equivalents) are each present, filled with the piece's own settled text, and match the piece they describe. A missing field, an empty field, a field copied from a different piece, or a field that describes a different piece is a failed check. Where a platform supplies no such fields, that fact is recorded and this field is marked not applicable with its reason.
Field 7. QA decision and handoff: exactly one decision. READY means every applicable field above passed and every not applicable field carries its reason; a READY piece is handed to the scheduling step only, where it is scheduled and the scheduled batch is shown to the owner in chat under the publishing approval mechanic (his silence is approval and the posts fire at their scheduled times; a reply from him stops or changes them), and this skill itself publishes, posts, and schedules nothing. STOP means at least one check failed; a STOP piece goes no further, and this field names each failed check, the fix each failure needs, the owner of each fix, and the next check (a fresh run of this skill on the corrected piece). A failed check never waves a piece through, and no field may be marked passed on a promise that a fix will happen later.
Credit line, written exactly as the last line of the framework output in every output, before the chartered plain block that closes the output: Credit: Library maintainers.
END OUTPUT SPEC
The platforms, language versions, palette, disclosure and affiliate rules, approval route and upstream checks named in this skill come from one publishing set-up. Take each from this piece's own plan and its organisation's rules, and where the plan does not call for a check, mark it not applicable with the reason.

## Procedure
Master section 7 order: intake, versions, images, links and tags, credits, numbers, SEO fields, decision.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required Evidence Inputs
Before issuing a `READY` or `STOP` decision, verify the following pre-publish records are supplied and current to the exact release candidate (gated by `decision-research-readiness-gate`):
1. **Final candidate text and platform slot record:** exact release-candidate copy, title, tags, and target platform (X, Note, or owned hub).
2. **Passed upstream verification records:** `fact-checking-ja` (source/rights and numbers/comparisons), `output-quality-reader-simulator-ja` (`>= 27/30`, `合格`), and for X/Threads `social-feed-skepticism-simulator-ja` (`>= 27/30`, `合格`) + `x-hook-and-post-scorer-ja`.
3. **Finished image and disclosure records:** owner-approved finished PNG assets (approved run-specific theme) plus `platform-disclosure-rules` / `honesty-and-ai-disclosure` sign-off where applicable.
4. **For a long-form Note article: the Objective-Driven Visual Decision Plan and the media type, render or embed state, alt text, Markdown twin or text summary, Visual Objective, and provenance or slide review record of every planned in-body asset, plus the 3-Part Dual-Audience Quality Bar record** (see Strategy- and Framework-Driven Visual Architecture Check and 3-Part Dual-Audience Quality Bar).
5. **For a Note article that teaches a prompt, starter, or workflow:** the starter cold-run record with its verbatim output, the starter integrity and preview counts, and the `cta-achievement-reader-test` record for this exact release candidate (see Note Prompt-Article Pre-Publish Checks).

If any required upstream verification record is missing or stale relative to the latest draft edit, issue **`HOLD: Research Required`** (mapped to `STOP` in Field 7) and name the missing gate.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Mandatory Reader Simulation Pre-Publish Gate (v0.1.6, 2026-12-28); Mandatory Social Feed Pre-Publish Gate (v0.1.4, 2026-12-28); Required CTA Objective and Achievement Gates (v0.1.9, required since v0.1.14, 2026-12-29); Note Prompt-Article Pre-Publish Checks (v0.1.10, 2026-12-29); Strategy- and Framework-Driven Visual Architecture Check for Long-Form Note Articles (v0.1.11, 2026-12-29); 3-Part Dual-Audience Quality Bar (v0.1.11, 2026-12-29); Editorial Checks and Optional Book Recommendation Card Gate (v0.1.12, 2026-12-29); Must-Follow Pre-Publish Hygiene and Epistemic Gate (v0.1.7, 2026-12-28); Dispatch Quality Gate Before Release (v0.1.15, 2026-12-29).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Changelog (v0.1.15).

## Story checks

Call one only when its condition is true of this material and the finding could change the result. Do not rerun it on an unchanged version or name it to the person. Then resume this step; a check-only request stays check-only. Priority and overlap: [story checks](../../docs/story-checks.md).

- [sway-audit](../sway-audit/SKILL.md) when a persuasive piece is about to be chosen, shown as final or released, or its effect on readers is in doubt.
- [infocalypse-evidence-check](../infocalypse-evidence-check/SKILL.md) when a decision or statement rests on material that may be fabricated or is dismissed as fake.
