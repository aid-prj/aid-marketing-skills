---
name: publishing-qa
legacy_id: publishing-qa
version: "0.1.15"
description: "Check one piece just before publishing: right version, images, links, credits, numbers and search fields. Use as the last gate for an article or page. For a queue of scheduled posts, use scheduled-queue-qa."
---

# Publishing QA and Operations

## F1 Header block
FW ID: publishing-qa | Framework: Publishing QA and operations | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.1.15 (2026-12-29; made the CTA objective and achievement gates required; v0.1.13, 2026-12-29; added the 7-Point Asset Check, Note editor constraints, Editorial Checks, Optional Book Recommendation Card checks, explicit agentic checks, and the 24h and 72h post-publish check plan; 2026-12-29;2026-12-29; added the Strategy- and Framework-Driven Visual Architecture check for long-form Note articles and the 3-Part Dual-Audience Quality Bar, with no numeric media quota; 2026-12-29; added Note prompt-article pre-publish checks for verbatim cold-run proof, starter integrity, single preview, starter-linked closing CTA, Japanese punctuation spacing, and the CTA-achievement reader test record; 2026-12-28; wired mandatory pre-publish check for passed output-quality-reader-simulator-ja v1.0.0 record on Japanese Note/X/explainer pieces; wired mandatory social-feed-skepticism-simulator-ja v1.0.0 pre-publish gate for Japanese X and Threads posts) | Master: publishing-qa Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field QA record at F3. The plain block at F8 is a chartered explanatory layer: separate container, after the full framework output, not the Master's content, nothing presented as the Master's, no distortion, and its next steps stay inside the Master's scope as checking and evidence-gathering steps. Boundary: this skill checks and decides; it does not write, edit, design, check credits or numbers itself, schedule, or publish.

## F2 Source pin
Pin: Skills Map v0.3, Part A skill 16 (local file, item 16). Labels: [A] held source, [Local] local design and standing project rules from the build brief. Absent evidence: "not supplied". Not held, no rule rests on them: the library's own rules, external unheld QA checklists Checklist method, and the internal checklists of 出典・権利確認（`fact-checking-ja` 出典・権利欄） and 数値・比較の事実確認（`fact-checking-ja` 数値・比較検証欄）. Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone for subject matter.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Piece identity and version completeness: the piece named with its platform, its title, and its version set. Where the plan for the piece requires both language versions, the _JA and _EN versions are each present and each is the current version; a missing version, a stale version standing in for the current one, or a version whose language label does not match its contents is a failed check. Where the plan requires one language only, that requirement is stated and the absent version is recorded as not required, never as missing.
Field 2. Images present and passed: every image slot named in the piece plan is filled with the intended image in its finished form, in the right slot, at the size the platform requires as supplied. For every image item, the record shows the image was shown to the owner in its finished form and passed by him before any publishing step; an image with no such record, an image still in draft form, or an image in the wrong slot is a failed check. A piece with no image slot records that fact and this field is marked not applicable with its reason.
Field 3. Links and affiliate tags: every link in the piece is opened or otherwise verified against its named target as supplied, and resolves to that target; a link that fails, redirects to a different target, or has no named target is a failed check. Where the piece plan requires an affiliate tag, the tag is present on the links it covers and is the tag the plan names; a missing tag, a tag on a link it does not cover, or a tag that differs from the plan is a failed check. A piece with no links, or no affiliate requirement in its plan, records that fact and the affected part of this field is marked not applicable with its reason.
Field 4. Credits and licences: the piece carries a passed credit and licence check record under 出典・権利確認（`fact-checking-ja` 出典・権利欄） for every credited work, quotation, figure, and licensed asset it uses, and every credit line in the piece matches that record exactly. A piece with no passed 出典・権利確認（`fact-checking-ja` 出典・権利欄） record, a credit that differs from the record, or an asset whose licence the record does not cover is a failed check. A piece using no credited or licensed material records that fact and this field is marked not applicable with its reason.
Field 5. Numbers check: every number, statistic, ranking, price, and comparison in the piece carries a passed numbers check record under 数値・比較の事実確認（`fact-checking-ja` 数値・比較欄）. A number with no such record, a number that differs from the record, or a comparison the record does not cover is a failed check. A piece with no numbers records that fact and this field is marked not applicable with its reason.
Field 6. SEO fields: the search fields the platform requires as supplied (title field, description, and tags or their platform equivalents) are each present, filled with the piece's own settled text, and match the piece they describe. A missing field, an empty field, a field copied from a different piece, or a field that describes a different piece is a failed check. Where a platform supplies no such fields, that fact is recorded and this field is marked not applicable with its reason.
Field 7. QA decision and handoff: exactly one decision. READY means every applicable field above passed and every not applicable field carries its reason; a READY piece is handed to the scheduling step only, where it is scheduled and the scheduled batch is shown to the owner in chat under the publishing approval mechanic (his silence is approval and the posts fire at their scheduled times; a reply from him stops or changes them), and this skill itself publishes, posts, and schedules nothing. STOP means at least one check failed; a STOP piece goes no further, and this field names each failed check, the fix each failure needs, the owner of each fix, and the next check (a fresh run of this skill on the corrected piece). A failed check never waves a piece through, and no field may be marked passed on a promise that a fix will happen later.
Credit line, written exactly as the last line of the framework output in every output, before the chartered plain block that closes the output: Credit: Library maintainers.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- QA1. Is Field 1 complete (piece, platform, title, version set, and the language requirement as planned), or does the output STOP on the version failure it names?
- QA2. Is every image slot filled with the intended finished image, and does every image item carry the record that the owner saw it in finished form and passed it, or does the output STOP on the image failure it names?
- QA3. Does every link resolve to its named target, and is every required affiliate tag present and correct, or does the output STOP on the link or tag failure it names?
- QA4. Does every credited or licensed item carry a passed 「出典・権利確認」 record (mapped directly to `fact-checking-ja` source/rights output fields) with its credit matching that record exactly, or does the output STOP on the credit or licence failure it names?
- QA5. Does every number and comparison carry a passed 「数値・比較の事実確認」 record (mapped directly to `fact-checking-ja` numbers/comparison output fields), or does the output STOP on the numbers failure it names?
- QA6. Is every required SEO field present, filled with this piece's own settled text, and matching this piece, or does the output STOP on the SEO failure it names?
- QA7. Is every not applicable field marked not applicable with its reason stated, and is no field marked passed on a promise of a later fix?
- QA8. Does Field 7 carry exactly one decision (READY handed to the scheduling step only, or STOP with each failed check, its fix, its owner, and the next check named), with the credit line exact and last in the framework output, and has this skill published, posted, and scheduled nothing?

## F5 Exclusions
Writing or editing the piece; making or retouching images; performing the 出典・権利確認（`fact-checking-ja` 出典・権利欄） or 数値・比較の事実確認（`fact-checking-ja` 数値・比較欄） checks; writing SEO text; scheduling, posting, or publishing anything; a field passed on a promise or an impression; any rule from the library's own rules or external unheld QA checklists (neither held).

## F6 No additions rule
Only the F3 output, in the F8 order. No extra sections, no fix performed inside the output, no scheduling performed. A READY and a STOP are each complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (sweep in gate-record.md). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any READY decision (must rest on the field records), D19 on every stated check result (must trace to the case sheet), D12 on any publishing or scheduling addition.

## F8 Reader layers
Order in every output: one opening decision line, then layer 2 (the seven fields in order, ending with the credit line exact as the last line of the framework output), then the plain block as the chartered closing layer that ends the output. Plain block shape, fixed: 結論 / なぜ / 次にやること (up to 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 numbers in the plain block, at most 3 jargon terms explained at first use, plain block claims no more than layer 2.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: intake, versions, images, links and tags, credits, numbers, SEO fields, decision.

## Mandatory Reader Simulation Pre-Publish Gate (v0.1.6, 2026-12-28)
For every Japanese Note long-form article, framework explainer, owned-hub page, or Japanese X/Threads piece, `publishing-qa` may NOT issue a `READY` decision until `output-quality-reader-simulator-ja` (v1.0.1+) has been executed and recorded with a `合格` verdict:
- Total score `>= 27 / 30` (90%+)
- Zero dimensions below `4 / 5`
- Zero unresolved Fatal Red Flags
- At least `3 / 4` simulated corporate marketer personas verdict `試す (Yes)` with `0 / 4` `試さない (No)`

If the reader simulation record is missing or failed, `publishing-qa` must issue `STOP` and route the draft back to `output-quality-reader-simulator-ja` for revision and re-test before final approval.

## Mandatory Social Feed Pre-Publish Gate (v0.1.4, 2026-12-28)
For every Japanese X post, X thread, or Threads post, `publishing-qa` may NOT issue a `READY` decision until `social-feed-skepticism-simulator-ja` (v1.0.0) has been executed and recorded with a `合格` verdict:
- Total score `>= 27 / 30` (90%+)
- Zero dimensions below `4 / 5`
- Zero unresolved Fatal Dunk Vectors (cynical quote-post / unverified claim triggers)
- At least `3 / 4` simulated personas verdict `試す (Yes)` with `0 / 4` `試さない (No)`

If the simulation record is missing or failed, `publishing-qa` must issue `STOP` and route the draft back to `social-feed-skepticism-simulator-ja` for revision and re-test before final approval.

## Changelog
- v0.1.4 (2026-12-28): Wired the mandatory pre-publish check for a passed output-quality-reader-simulator-ja v1.0.0 record on Japanese Note, X, and explainer pieces.
- v0.1.4 (2026-12-28): Wired social-feed-skepticism-simulator-ja v1.0.0 as a mandatory pre-publish gate for all Japanese X and Threads posts/threads before READY sign-off.
- v0.1.5 (2026-12-28): Integration merge kept both v0.1.4 wirings above.
- v0.1.6 (2026-12-28): Added symmetric Mandatory Reader Simulation Pre-Publish Gate body block for `output-quality-reader-simulator-ja` alongside the social feed skepticism gate (`C19-V2-002`).

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required Evidence Inputs
Before issuing a `READY` or `STOP` decision, verify the following pre-publish records are supplied and current to the exact release candidate (gated by `decision-research-readiness-gate`):
1. **Final candidate text and platform slot record:** exact release-candidate copy, title, tags, and target platform (X, Note, or owned hub).
2. **Passed upstream verification records:** `fact-checking-ja` (source/rights and numbers/comparisons), `output-quality-reader-simulator-ja` (`>= 27/30`, `合格`), and for X/Threads `social-feed-skepticism-simulator-ja` (`>= 27/30`, `合格`) + `x-hook-and-post-scorer-ja`.
3. **Finished image and disclosure records:** owner-approved finished PNG assets (locked palette `#FFFFFF` / `#111111` / `#C62128`) plus `platform-disclosure-rules` / `honesty-and-ai-disclosure` sign-off where applicable.
4. **For a long-form Note article: the Objective-Driven Visual Decision Plan and the media type, render or embed state, alt text, Markdown twin or text summary, Visual Objective, and provenance or slide review record of every planned in-body asset, plus the 3-Part Dual-Audience Quality Bar record** (see Strategy- and Framework-Driven Visual Architecture Check and 3-Part Dual-Audience Quality Bar).
5. **For a Note article that teaches a prompt, starter, or workflow:** the starter cold-run record with its verbatim output, the starter integrity and preview counts, and the `cta-achievement-reader-test` record for this exact release candidate (see Note Prompt-Article Pre-Publish Checks).

If any required upstream verification record is missing or stale relative to the latest draft edit, issue **`HOLD: Research Required`** (mapped to `STOP` in Field 7) and name the missing gate.

## Required CTA Objective and Achievement Gates (v0.1.9, required since v0.1.14, 2026-12-29)
For every conversion-oriented or action-oriented deliverable (a piece whose purpose is to move the reader to one concrete action, such as copying and trying a starter prompt or skill, booking a demo, downloading a template, subscribing, purchasing, or replying), the paired CTA gates are required across all reader-facing chains before `READY`:
1. **Pre-draft gate:** `deliverable-objective-and-cta-definition` (v1.0.0) locks one Deliverable Objective, exactly one Target CTA, the Value Exchange, the success criterion, and the Anti-Goals before outlining or drafting. `HOLD: Research Required` when the Target Reader from the Brand Holotype Model or the business context is missing, generic, or unconfirmed.
2. **Post-draft CTA Achievement Gate:** `cta-achievement-reader-test` (v1.0.0) runs 10 distinct skeptical variations of the Brand Holotype Model Target Reader cold through the finished draft and records a binary `ACHIEVED` or `NOT_ACHIEVED` verdict per reader. PASS requires at least 9 of 10 `ACHIEVED` (90% or more). FAIL returns `STOP: FAIL: CTA Achievement Below 90%` with a Root-Cause Friction Map traced to the upstream process or skill gap, and requires revision plus a fresh cold re-test across all 10 personas.

When the deliverable is conversion-oriented and the Deliverable Objective and Target CTA record is missing or stale, or the CTA Achievement record is missing, stale relative to the latest draft edit, or FAIL, `publishing-qa` must issue `STOP` and route the draft back to `cta-achievement-reader-test` (or to `deliverable-objective-and-cta-definition` when the Target CTA was never locked). These gates complement, and do not replace, the mandatory reader simulation and social feed gates above. Deliverables with no intended reader action record this gate as not applicable with its reason.

## Note Prompt-Article Pre-Publish Checks (v0.1.10, 2026-12-29)
For every Japanese Note article that teaches a prompt, starter, or workflow, `publishing-qa` may NOT issue `READY` until all of the following pass. Any failure issues `STOP` and names the failed check:
1. **Verbatim cold-run proof:** at least one verbatim excerpt of the article's own starter cold-run output is present as a blockquote and collated against the cold-run record. Narrated, hypothetical, or internal QA-record descriptions do not count. A missing cold-run record is `STOP` (upstream hold: `HOLD: Cold Run Required`).
2. **Starter integrity:** if the starter block declares a number of outputs or steps, the listed items equal that number; every procedure, step list, or framework invoked inside the block is defined inside the block; every reader-filled placeholder carries a missing-data fallback hint (未確認可, 不明) or the block states one fallback rule covering all placeholders; the shown starter matches the cold-run starter, or differences are listed in the quality record.
3. **Single preview:** the 3-line starter preview (what to paste, what comes back first, final output) appears exactly once in the article. More than 1, or 0, is `STOP`.
4. **Starter-linked closing CTA:** the closing section's one first action is copying and running the starter block, named by its position. A closing whose first action is writing by hand, reflecting, or a general principle, without pointing to the starter, is `STOP`.
5. **Japanese punctuation spacing:** zero ASCII spaces or full-width spaces directly after 。 、 ！ ？ and Japanese closing brackets (full-width parentheses, single and double corner brackets, lenticular brackets, and similar), including leftover spaces after stripped citation tokens. Record the grep count; any count above 0 is `STOP`.
6. **CTA-achievement reader test record:** the `cta-achievement-reader-test` record for this exact release candidate is present, current, and meets its declared bar (at least 9 of 10 simulated target readers `ACHIEVED`, 90 percent or more, unless the locked objective declares a stricter bar). A missing, stale, or failed record is `STOP`.

The `output-quality-reader-simulator-ja` record required by the Mandatory Reader Simulation Pre-Publish Gate stays mandatory. The two records are separate: the reader simulation record does not satisfy the CTA-achievement reader test record, and the CTA-achievement reader test record does not satisfy the reader simulation record.

## Strategy- and Framework-Driven Visual Architecture Check for Long-Form Note Articles (v0.1.11, 2026-12-29)
Pillar: Pillar 2, Earned Proof and Visual Understanding (see Objective-Based Principles in `note-long-form-article-ja`).
For every long-form Japanese Note article, `publishing-qa` may NOT issue `READY` until the in-body media architecture check below passes. A header image alone never satisfies this check: Field 2 confirms the image slots named in the piece plan, and this check confirms the in-body media decisions. In-body media is decided from strategy, never from a count, and diagrams and other media are never added to fill a quota. Every asset earns its place from Strategy, then Framework, then Deliverable Objective, then Target CTA.

Required record: the article's **Objective-Driven Visual Decision Plan**, derived top-down from Strategy, Framework, Deliverable Objective, and Target CTA (the Deliverable Objective and Target CTA come from the upstream deliverable objective and CTA definition step), with a yes or no decision and reason for every key framework concept and CTA friction point, including "no media" decisions, and, for every included asset, its media type and why that type beats the alternatives.

Media types the plan may include: (a) custom diagrams and charts (framework structure, workflow, data or comparison charts); (b) finished slide outputs from a slide-authoring skill, only with a passed slide quality review record; (c) verified, properly attributed reference images from the web, each with its source URL, rights, license, or permission check, and attribution line, and with no misleading use; (d) embedded video through embed types the publishing platform supports, each with a text summary as its Markdown twin and its Visual Objective.

`STOP` if any of the following holds:
1. The Objective-Driven Visual Decision Plan is missing, or is not current to this release candidate.
2. A planned (included) asset is unrendered or not embedded, or is not in its finished form at its planned placement anchor.
3. A planned visual lacks alt text (in Note's own alt field), or a planned visual or embed lacks its clean Markdown twin or text summary.
4. A planned asset lacks its Visual Objective (which strategic or framework point it proves, and which CTA bottleneck it removes).
5. A decorative or quota-filling asset remains, that is, media that does not advance the Deliverable Objective or the Target CTA, or an included asset has no recorded media type and reason it beats the alternatives.
6. A slide output lacks a passed slide quality review record, or a reference image lacks its source URL, rights check, or attribution line, or is used misleadingly.
7. [Pillar 2] An included asset, including the header, lacks any of the seven points of the Rich-Media 7-Point Asset Check, or fails one: why needed, primary source, video timestamp (or "not video"), rights and attribution, placement checked in the final version, 390px readability, PC readability.
8. [Pillar 6] A Note editor constraint is broken: a Markdown table in the editor, no blank line under the cover image, or body text inside a caption field.

If a reference image's provenance or rights cannot be verified, issue **`HOLD: Research Required`** (mapped to `STOP` in Field 7) naming the image.

Never `STOP` on a raw numeric count of in-body media assets. A plan that justifiably decides zero media, with every candidate decision and reason recorded, passes this check. Visual styling is checked against the brand-supplied Brand Palette / Visual Style input only; this skill hard-codes no color, palette, brand, or tool.

## 3-Part Dual-Audience Quality Bar (v0.1.11, 2026-12-29)
Pillar: Pillar 3, Dual-Audience Utility (Human and AI Agent).
For every deliverable, `publishing-qa` records the 3-Part Dual-Audience Quality Bar before `READY`. Each part lists checkable items and judgment-graded items; a failed checkable item is `STOP`, and a judgment item is graded with its reason in the QA record.
1. **Aesthetically pleasing:** clean visual hierarchy, breathing room, and intentional media. Checkable: paragraph, blank-line, and heading rhythm within the applicable editorial standard; every included asset sits at its planned placement anchor and follows the Brand Palette / Visual Style input. Judgment-graded: overall hierarchy and whether each asset looks intentional.
2. **Intellectually pleasing:** rigorous framework, strategy, and evidence for the human reader. Checkable: every included asset traces to a candidate in the Objective-Driven Visual Decision Plan and to Strategy, Framework, Deliverable Objective, or Target CTA; numbers carry passed fact-check records (Field 5); every reference image carries its provenance record. Judgment-graded: rigor of the argument and fit of each asset to its bottleneck.
3. **Agentically functional:** structured machine-readable facts, a clean Markdown twin for every visual and embed, and unambiguous inputs, outputs, and executable prompts for AI agents. Checkable: every visual ships as a pair, the PNG plus a Markdown twin whose wording matches the image exactly, with alt text, and the twin's header carries the PNG's SHA-256, which must match the actual file (verified by a SHA-256 checksum of the file); the twin and the SHA-256 stay outside the body. Every embed has its text summary twin. Every diagram or framework sheet has a passed fresh-AI image-alone readability check: a fresh AI session, given only the image, can read its structure, reading order, and elements. For a Note article that teaches a prompt, starter, or workflow, the starter block is an executable starter prompt that states its inputs, its stop condition, and its named final output, and matches the cold-run starter. Factual information the reader or an agent needs is written in structured, machine-readable form. Attribution present for every reference image. Judgment-graded: whether the twins and structured facts are unambiguous to an agent.

## Editorial Checks and Optional Book Recommendation Card Gate (v0.1.12, 2026-12-29)
Pillars: checks 1 to 3 are Pillar 1, Immediate Comprehension and Structural Clarity; check 4 is Pillar 4, Trust and Intellectual Honesty; check 5 is Pillar 6, Platform-Fit Delivery and Independent Verification. The Optional Book Recommendation Card checks are Pillar 5, Deepening the Journey Without Friction.
For every long-form Japanese Note article, `publishing-qa` records these editorial checks before `READY`. Any FAIL is `STOP`.
1. **[Pillar 1] Lead with the problem:** the article opens with the reader's issue and positions the proposal as the solution; it never opens with the product, the brand, or a definition; the body returns the promise of the title and opening.
2. **[Pillar 1] Outline testable from headings alone:** the headings-alone numbered outline tells the whole story in order, one point per heading, steps under their parent heading.
3. **[Pillar 1] Big-idea 3-sentence gate:** one sentence each for what premise changes, whose which decision changes, and what changes more broadly than that example; headline, opening, evidence, and conclusion carry that change. A big title over small-technique substance fails.
4. **[Pillar 4] Primary live links and framework author credit:** source citations are live links to the primary text, not plain text; secondary sources are marked secondary; every framework is credited to its author or organisation at first mention and written in full.
5. **[Pillar 6] 24h and 72h post-publish check plan:** the handoff includes the plan to measure at 24 hours and 72 hours after publication with ages aligned, unreadable numbers recorded as unconfirmed, real episodes, objections, action reports, and profile follows measured separately from raw numbers, and no causal claim from cross-platform raw views or a single viral post. This skill publishes nothing.
6. **[Pillar 1] Concept-named title and zero empty blocks:** the title names the concept term that connects the article's ideas, not only the effect or the shape; the body has no run of empty paragraph blocks and no unnecessary manual line breaks.
7. **[Pillar 4] Zero AI disclaimer boilerplate and zero exaggerated claims:** no disclaimer, meta-note, or production talk as content; no outcome promises or unmeasured speed claims; no claim above the evidence's certainty.
8. **[Pillar 6] Independent maker/checker QA and preview:** the checker is not the maker; the packaged preview was read at 375px and 390px phone width and on desktop; the Note editor invariants hold (no Markdown table, a blank line under the cover image, no body text in caption fields).

**[Pillar 5] Optional Book Recommendation Card:** zero quota. An article without a card passes this check. If a card is present, `STOP` if any of the following holds:
- The card is not placed after the body, exercises, and sources, or it appears in the opening or mid-flow.
- The order is not: one H2, a 2-line plain-text disclosure before the card (wording from the Brand Voice & House Style specification or the brand overlay), custom article-specific copy, title and author, the platform's native retailer card (full URL on a standalone line, then Enter), then the explicit `Amazonで『書名』を見る` text link with the identical URL.
- Any URL is not the full format `https://www.amazon.co.jp/dp/<ASIN>?tag=[AFFILIATE_TAG]`, or a short link is used.
- The book replaces a primary source, or the card shows a price, star rating, sales count, or conversion guarantee, or a test purchase was made.
- The post-save reload check is missing or shows an `href` that no longer contains `<ASIN>` or `tag=[AFFILIATE_TAG]`, or the 375px mobile or desktop render check is missing or failed.
- The disclosure wording was not supplied: issue **`HOLD: Research Required`** (mapped to `STOP`) naming it.

## Must-Follow Pre-Publish Hygiene and Epistemic Gate (v0.1.7, 2026-12-28)
Every candidate piece MUST pass all five deterministic checks below before `READY` may be issued; any failure triggers an immediate `STOP`:
1. **9-13 Zero Bare Note Link Gate (X):** Confirm ZERO bare Note URLs appear in the main X post OR in the first self-reply.
2. **Zero Markdown Pipe Tables Gate (Note):** Confirm ZERO raw pipe-delimited rows or Markdown pipe tables appear anywhere in a Note article (all matrices and filled `Brand Holotype Model` sheets must be PNG visual cards or H3 + bullet lists).
3. **Zero Off-Platform Funnel Gates (Note):** Confirm ZERO off-platform gating prompts (`続きはLINEで`, forced external signup walls) appear in Note articles; every Note ends with full standalone in-app value.
4. **Fact vs. Reconstruction Disclosure and Epistemic Tagging:** Confirm every case study or research piece explicitly separates primary facts from framework reconstruction, carries dated primary-source citations, and strictly separates `確認済み` (verified), `仮説` (hypothesis), and `未確認` (unverified, never printed as settled fact); zero unverified duration or lift claims.
5. **Corporate-Marketer Audience and the library Hygiene Lock:** Confirm examples target Japanese corporate marketers exclusively (zero cake, bakery, local-shop, or SMB drift), `Brand Holotype Model` is written in full, zero em dashes (U+2014) or horizontal bars (U+2015), zero AI model/vendor/seat/personal names, and 100% manual X publishing compliance.

## Dispatch Quality Gate Before Release (v0.1.15, 2026-12-29)

Before a deliverable is shown to its owner or published, its `aid-run-manifest.yaml` must pass `aid_dispatch_gate.py --stage show` from `dispatch-quality-gate` v1.0.0. A missing manifest, or a non-zero exit, is a STOP. The gate output lists the missing steps in plain language.

## Changelog (v0.1.15)
- v0.1.15 (2026-12-29): Added the dispatch quality gate as a STOP before a deliverable is shown or published.
- v0.1.14 (2026-12-29): Made the paired CTA objective and achievement gates required for every reader-facing deliverable meant to make the reader do something, matching Router v6.0.3 Section 2.7. A missing or stale objective record, or a missing, stale, or failed CTA Achievement record, is a mandatory STOP.
- v0.1.13 (2026-12-29): Merged current main; kept the recommended CTA objective and achievement gates alongside the v0.1.11 and v0.1.12 visual checks.
- v0.1.12 (2026-12-29): Added release checks for the Rich-Media 7-Point Asset Check and the Note editor constraints; made the agentic part of the 3-Part Dual-Audience Quality Bar explicit (PNG plus SHA-256-bound Markdown twin, fresh-AI image-alone readability check, executable starter prompt); mapped release checks to the six Objective-Based Principle pillars; added the Editorial Checks and Optional Book Recommendation Card Gate (lead with the problem, headings-alone outline, big-idea 3-sentence gate, primary live links plus framework author credit, 24h and 72h post-publish check plan, and card placement, order, full URL, hard bans, post-save href, 375px, and desktop checks). No numeric media quota.
- v0.1.11 (2026-12-29): Added the Strategy- and Framework-Driven Visual Architecture Check for long-form Note articles: STOP when the Objective-Driven Visual Decision Plan is missing, or a planned in-body visual is unrendered, lacks alt text, lacks its Markdown twin, or lacks its Visual Objective, or a decorative or quota-filling asset remains; never STOP on a raw numeric count of media assets, so a justified zero-media plan passes; a header image alone does not satisfy the check. Broadened the media menu to custom diagrams and charts, slide outputs with a passed slide quality review, verified and attributed web reference images (HOLD: Research Required when provenance is unverified), and platform-supported video embeds with a text summary; added the 3-Part Dual-Audience Quality Bar (aesthetically pleasing, intellectually pleasing, agentically functional).
- v0.1.11 (2026-12-29): Merged current main; kept both the recommended CTA objective and achievement gates (v0.1.9) and the Note Prompt-Article Pre-Publish Checks (v0.1.10).
- v0.1.10 (2026-12-29): Added Note Prompt-Article Pre-Publish Checks: verbatim starter cold-run proof, starter integrity, single 3-line preview, starter-linked closing CTA, Japanese punctuation spacing, and the `cta-achievement-reader-test` record, kept separate from the mandatory `output-quality-reader-simulator-ja` record; removed the internal lifecycle slug and internal repository name from the Skills Executed record for the public repository boundary.
- v0.1.9 (2026-12-29): Wired the paired `deliverable-objective-and-cta-definition` pre-draft gate and `cta-achievement-reader-test` post-draft CTA Achievement Gate (at least 9 of 10 `ACHIEVED`, 90% or more) as recommended gates for conversion-oriented deliverables; carried the public boundary cleanup of the Skills Executed record.
- v0.1.7 (2026-12-28): Added Required Evidence Inputs + HOLD: Research Required gate; encoded Must-Follow 100 five-point pre-publish STOP gate (9-13 zero bare Note link in main X post or first self-reply, zero Markdown pipe tables in Note, zero off-platform funnel gates in Note, Fact vs. Reconstruction disclosure and 確認済み/仮説/未確認 epistemic discipline, and corporate-marketer-only + the library hygiene lock).
