---
name: research-paper-to-note-brief-ja
version: "1.0.2"
description: "Turn primary academic or industry research papers into verified, zero-pipe-table Japanese Note editorial briefs for the Long-Form Writer Seat. Enforces full-text primary-source figure verification (mandatory HOLD: Research Required when only secondary summaries, press releases, or overview pages were read), explicit sample/task/date limitation disclosure, Fact vs. Reconstruction separation, and strictly model-agnostic / tool-agnostic craft."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Research Paper to Note Brief (Japanese Corporate Marketers)

For visuals, follow the [theme rules](../../templates/theme.md). Show how colors, type and style fit the brand strategy, identity or user input. Use neutral grayscale only as fallback. Never copy slide colors into logos.

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Skill slug: research-paper-to-note-brief-ja | Skill: Research Paper to Note Brief (Japanese Corporate Marketers) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-28) | Scope: primary academic and industry research-paper verification, limitation extraction, claim-ceiling locking, and zero-pipe-table Japanese Note editorial brief construction for handoff to the Long-Form Writer Seat and `japanese-note-channel` Mode 1 / `note-long-form-article-ja`.
Scope statement: this skill produces only the seven-field Research-to-Note Editorial Brief at F3. It is strictly model-agnostic and tool-agnostic: it verifies primary-source figures and methodological boundaries before any prose is drafted, refuses to brief from secondary blog summaries or unverified press-release snippets, and outputs zero Markdown pipe tables so every structured block transfers cleanly into Note. It does not write the final long-form Note prose (owned by `note-long-form-article-ja` / Long-Form Writer Seat). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Q1 2027 Thought-Leadership Editorial Calendar and Missing Skill Audit (M4, 2026-12-28), the library Must-Follow 100 Implementation Spec (2026-12-28), `decision-research-readiness-gate`, `research-protocol`, `recency-rules`, `fact-checking-ja`, `japanese-note-channel`, and `note-long-form-article-ja`.
- Evidence labels (working record only): `[PRIMARY-FULLTEXT]` verified directly in the opened full-text paper, official PDF, or primary data table; `[SECONDARY-UNVERIFIED]` seen only in a news article, blog summary, or overview page (NEVER admissible as settled fact); `[Local]` audience-specific interpretation and framework mapping.
- **Hard Primary-Source Rule:** Secondary summaries, overview pages, and press-release excerpts CANNOT carry numbers into a Note brief. Any figure not verified in the primary full text or official primary data table triggers **`HOLD: Research Required`** or must be dropped entirely.

## Required Evidence Inputs
Before producing a Note editorial brief from a research paper or industry study, verify all four inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Opened primary full-text source record:** exact bibliographic metadata (authors, title, institution/journal, publication date, primary URL/DOI) AND confirmation that the primary full text or official PDF/data table was actually opened and read for every cited figure. **If only a secondary summary, news recap, or overview landing page was read, STOP immediately and return `HOLD: Research Required`** with the exact primary-source fetch check needed. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. **Methodological boundary record:** exact sample size (`n`), participant profile, task type, geography, time period, control/comparison design, and any named technology generation tested (expressed generically when adapting to model-agnostic takeaways).
3. **Target reader, editorial slot and discovery surface:** declared Note discovery surface (`GOOGLE SEARCH` or `NOTE SUGGESTIONS`), target reader’s task confirmed from the brief, and planned editorial arc (`editorial-narrative-arc-ja` Arc A, Arc B, or Non-narrative).
4. **Active brand voice and hygiene constraints:** examples matched to the verified reader and task, zero Markdown pipe tables, zero unverified duration/percentage stats, and full `Brand Holotype Model` naming where applicable.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver all seven fields in exact order. **ZERO Markdown pipe tables anywhere in this brief** (render all structured data strictly as H3 headings + bullet lists so the brief is 100% Note-safe).

Field 1. Primary Source Verification Gate and Citation Block:
- Record full citation (authors, year, title, venue/institution, primary URL/DOI, access date).
- State explicit verification status: `VERIFIED PRIMARY FULL TEXT` (proceed) OR `SECONDARY ONLY / UNOPENED PDF` (mandatory **`HOLD: Research Required`**; do not draft Fields 2 to 7).
- List every extracted number with its exact unit, denominator, and section/table pointer in the primary paper, tagged `確認済み`. Any number not confirmed in primary full text is excluded and logged as `未確認`.

Field 2. Methodological Scope, Limitations, and Hard Claim Ceiling:
- State plainly in Japanese and structured bullets:
  - **Sample and population:** who was studied, exact `n`, and how that compares to the intended readers and their context.
  - **Task and experimental condition:** what specific tasks were tested vs. what tasks were NOT tested.
  - **Causal ceiling:** whether the design supports a causal claim (randomized controlled experiment) or only correlation/observation; state the exact forbidden over-generalizations the writer MUST avoid.
  - **Recency and applicability note:** publication date and what could have changed since the study ran.

Field 3. Fact vs. Reconstruction Separation Sheet:
- **Layer A (Verified Primary Facts: `確認済み`):** bulleted facts needed for the claim and strictly reported by the paper, each carrying its referent and scope condition in the same line.
- **Layer B (the library’s reconstruction for this audience: `仮説` / Framework Lens):** how the library interprets the finding for the intended readers (for example, mapping to `Brand Holotype Model` or strategy workflow), explicitly labeled as the library's analytical lens and never attributed to the original authors.

Field 4. Note Brief Structure (Zero Pipe Tables, Writer-Seat Ready):
- **Primary discovery surface:** `GOOGLE SEARCH` or `NOTE SUGGESTIONS` (with 1,800 to 3,200 JA char depth floor if `NOTE SUGGESTIONS`).
- **Task-first title direction (for `japanese-note-channel` Mode 1):** distinct candidate angles supported by the paper, each pairing a reader task keyword with a concrete deliverable asset, respecting the two-tier title gate (28 to 32 full-width SERP front-load / `<= 45` Note display).
- **Opening conclusion above TOC:** exact core takeaway and reader fit in concise, plain Japanese.
- **Headings-only outline (H2/H3 bullets, zero pipe tables):** conclusion-bearing Japanese headings shaped by the findings that tell the complete story from primary finding to bounded Monday application.

Field 5. Visual Diagram and Copyable Plain-Text Appendix Plan:
- Specify the core visuals the evidence supports (`1280 x 670` header and relevant dual-coded diagrams in the run-specific theme) showing the paper's verified mechanism or comparison without distorting axes or denominators.
- Specify the **plain-text copyable appendix** placed directly under the visual so readers can paste the diagnostic checklist into any AI tool or internal memo (strictly model-agnostic and tool-agnostic).

Field 6. Writer-Seat Guardrails and Forbidden Drift List:
- Explicit DO NOT list for the Long-Form Writer Seat:
  - Zero Markdown pipe tables anywhere in the draft.
  - Zero unverified stats or invented time-saving multipliers.
  - Zero secondary-citation hand-waving (every cited author credited accurately).
  - Exclude examples that do not fit the reader’s situation or that imply the results extend beyond the sample.
  - Zero AI model/vendor/seat names, zero em dashes (U+2014) or horizontal bars (U+2015).

Field 7. Downstream Sequence N Handoff:
- Hand off the locked brief into Sequence N: `seo-writing-ja` -> `editorial-narrative-arc-ja` -> `article-outline-ja` -> `japanese-note-channel` Mode 1 -> `note-long-form-article-ja` (Long-Form Writer Seat) -> `geo-writing-for-ai-answers` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `output-quality-reader-simulator-ja` (`>= 27/30`) -> `publishing-qa` -> Owner approval.

Credit: Library maintainers
END OUTPUT SPEC
Take the reader, the kinds of example, the palette, the closing step and the interpretive lens from this publisher's own plan. Where this skill says Japanese corporate marketers, compare the study's sample with the reader that plan names, and read "the library's lens" as the publisher's own reading, labelled as such.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Primary full text or official primary data table confirmed opened for every figure (else `HOLD: Research Required` issued)?
2. Sample size, participant profile, task type, date, and causal ceiling stated explicitly in Field 2?
3. Verified primary facts (`確認済み`) separated cleanly from the library’s interpretation for this audience (`仮説`) in Field 3?
4. Zero Markdown pipe tables anywhere in the brief?
5. Copyable plain-text appendix specified beneath the visual plan?
6. Zero unverified stats, zero AI model/vendor/seat/personal names, full `Brand Holotype Model`, zero em dashes/horizontal bars, examples checked against the intended readers, and `Credit: Library maintainers` last?

## F5 Exclusions
- Does not brief from secondary summaries, press releases, or memory when primary full text is unopened.
- Does not write the full Note article prose (owned by `note-long-form-article-ja`).
- Does not over-generalize single-study results into universal laws.
- Does not include Markdown pipe tables.

## F6 No additions rule
Only the F3 seven-field brief in F8 reader layers. No invented statistics, no secondary-summary shortcuts, and no vendor tool pitches.

## F7 Deviation classes
- D1: Briefing numbers taken from a secondary blog summary or overview page without opening the primary paper (must return `HOLD: Research Required`).
- D2: Omitting sample size, task boundary, or causal ceiling so the writer over-claims.
- D3: Blurring the library's framework reconstruction into the original paper's findings.
- D4: Outputting Markdown pipe tables in a Note brief.
- D5: Leaking AI model/vendor names, unverified duration/percentage stats, em dashes, examples outside the target audience, or internal IDs.

## F8 Reader layers
Order: (1) concise plain-Japanese brief headline with only necessary numbers, (2) Fields 1 to 7 in fixed order ending with `Credit: Library maintainers`, (3) plain-Japanese handoff block: 結論 / なぜ / 次にやること (priority actions for the writer or researcher) / スタッフへの伝え方. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Verify F3 through F8 before delivery; any failed check stops delivery until fixed.

## F10 Test hooks
Verify (a) a paper where only a press-release overview was read returns `HOLD: Research Required`, (b) a verified full-text study produces a complete 7-field zero-pipe-table brief with sample/task limits and Fact vs. Reconstruction split, (c) every figure carries its denominator and primary section pointer, and (d) `aid_doc_check.py --strict-palette` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills`. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Audit the primary source; immediately return `HOLD: Research Required` if only secondary summaries or overview pages were read.
2. Lock Field 1 bibliographic metadata and primary-text figure pointers.
3. Extract sample, task, date, and causal ceiling in Field 2.
4. Separate Layer A Verified Primary Facts from Layer B the library Reconstruction in Field 3.
5. Build the zero-pipe-table Note outline, visual diagram plan, and copyable appendix in Fields 4 and 5.
6. Attach Writer-Seat guardrails in Field 6 and Sequence N handoff in Field 7; complete F4 self-check.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `fact-checking-ja` v1.0.1: PASS
- `japanese-note-channel` v0.2.1: PASS
- `note-long-form-article-ja` v0.3.2: PASS
- `publishing-qa` v0.1.7: PASS
