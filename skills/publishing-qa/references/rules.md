## F1 Header block
FW ID: publishing-qa | Framework: Publishing QA and operations | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.1.16 (2026-12-29; made the CTA objective and achievement gates required; v0.1.13, 2026-12-29; added the 7-Point Asset Check, Note editor constraints, Editorial Checks, Optional Book Recommendation Card checks, explicit agentic checks, and the 24h and 72h post-publish check plan; 2026-12-29;2026-12-29; added the Strategy- and Framework-Driven Visual Architecture check for long-form Note articles and the 3-Part Dual-Audience Quality Bar, with no numeric media quota; 2026-12-29; added Note prompt-article pre-publish checks for verbatim cold-run proof, starter integrity, single preview, starter-linked closing CTA, Japanese punctuation spacing, and the CTA-achievement reader test record; 2026-12-28; wired mandatory pre-publish check for passed output-quality-reader-simulator-ja v1.0.0 record on Japanese Note/X/explainer pieces; wired mandatory social-feed-skepticism-simulator-ja v1.0.0 pre-publish gate for Japanese X and Threads posts) | Master: publishing-qa Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field QA record at F3. The plain block at F8 is a chartered explanatory layer: separate container, after the full framework output, not the Master's content, nothing presented as the Master's, no distortion, and its next steps stay inside the Master's scope as checking and evidence-gathering steps. Boundary: this skill checks and decides; it does not write, edit, design, check credits or numbers itself, schedule, or publish.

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

## Mandatory Reader Simulation Pre-Publish Gate (v0.1.6, 2026-12-28)
For every Japanese Note long-form article, framework explainer, owned-hub page, or Japanese X/Threads piece, `publishing-qa` may NOT issue a `READY` decision until `output-quality-reader-simulator-ja` (v1.0.1+) has been executed and recorded with a `合格` verdict:
- Total score `>= 27 / 30` (90%+)
- Zero dimensions below `4 / 5`
- Zero unresolved Fatal Red Flags
- At least `3 / 4` simulated personas grounded in the current target-reader evidence verdict `試す (Yes)` with `0 / 4` `試さない (No)`

If the reader simulation record is missing or failed, `publishing-qa` must issue `STOP` and route the draft back to `output-quality-reader-simulator-ja` for revision and re-test before final approval.
Build the simulated readers in this gate and the next from the target reader of this piece, as its plan names them. The corporate marketer personas apply only when that is who the piece is for.

## Mandatory Social Feed Pre-Publish Gate (v0.1.4, 2026-12-28)
For every Japanese X post, X thread, or Threads post, `publishing-qa` may NOT issue a `READY` decision until `social-feed-skepticism-simulator-ja` (v1.0.0) has been executed and recorded with a `合格` verdict:
- Total score `>= 27 / 30` (90%+)
- Zero dimensions below `4 / 5`
- Zero unresolved Fatal Dunk Vectors (cynical quote-post / unverified claim triggers)
- At least `3 / 4` simulated personas verdict `試す (Yes)` with `0 / 4` `試さない (No)`

If the simulation record is missing or failed, `publishing-qa` must issue `STOP` and route the draft back to `social-feed-skepticism-simulator-ja` for revision and re-test before final approval.

## Required CTA Objective and Achievement Gates (v0.1.9, required since v0.1.14, 2026-12-29)
For every conversion-oriented or action-oriented deliverable (a piece whose purpose is to move the reader to one concrete action, such as copying and trying a starter prompt or skill, booking a demo, downloading a template, subscribing, purchasing, or replying), the paired CTA gates are required across all reader-facing chains before `READY`:
1. **Pre-draft gate:** `deliverable-objective-and-cta-definition` (v1.0.0) locks one Deliverable Objective, exactly one Target CTA, the Value Exchange, the success criterion, and the Anti-Goals before outlining or drafting. `HOLD: Research Required` when the Target Reader from the Brand Holotype Model or the business context is missing, generic, or unconfirmed.
2. **Post-draft CTA Achievement Gate:** `cta-achievement-reader-test` (v1.0.0) runs 10 distinct skeptical variations of the Brand Holotype Model Target Reader cold through the finished draft and records a binary `ACHIEVED` or `NOT_ACHIEVED` verdict per reader. PASS requires at least 9 of 10 `ACHIEVED` (90% or more). FAIL returns `STOP: FAIL: CTA Achievement Below 90%` with a Root-Cause Friction Map traced to the upstream process or skill gap, and requires revision plus a fresh cold re-test across all 10 personas.

When the deliverable is conversion-oriented and the Deliverable Objective and Target CTA record is missing or stale, or the CTA Achievement record is missing, stale relative to the latest draft edit, or FAIL, `publishing-qa` must issue `STOP` and route the draft back to `cta-achievement-reader-test` (or to `deliverable-objective-and-cta-definition` when the Target CTA was never locked). These gates complement, and do not replace, the mandatory reader simulation and social feed gates above. Deliverables with no intended reader action record this gate as not applicable with its reason.

## Note Prompt-Article Pre-Publish Checks (v0.1.10, 2026-12-29)
For every Japanese Note article that teaches a prompt, starter, or workflow, `publishing-qa` may NOT issue `READY` until all of the following pass. Any failure issues `STOP` and names the failed check:
1. **Verbatim cold-run proof:** at least one verbatim excerpt of the article's own starter cold-run output is present as a blockquote and collated against the cold-run record. Narrated, hypothetical, or internal QA-record descriptions do not count. A missing cold-run record is `STOP` (upstream hold: `HOLD: Cold Run Required`).
2. **Starter integrity:** if the starter block declares a number of outputs or steps, the listed items equal that number; every procedure, step list, or framework invoked inside the block is defined inside the block; every reader-filled placeholder carries a missing-data fallback hint (未確認可, 不明) or the block states one fallback rule covering all placeholders; the shown starter matches the cold-run starter, or differences are listed in the quality record.
3. **Single preview:** the starter preview (what to paste, what comes back first, final output) appears exactly once in the article. More than 1, or 0, is `STOP`.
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

Never `STOP` on a raw numeric count of in-body media assets. A plan that justifiably decides zero media, with every candidate decision and reason recorded, passes this check. Verify each visual choice against its stated basis in the brand strategy and objective, current identity or user input, with neutral grayscale only where unsupported. Verify independent logo styling; this skill hard-codes no color, palette, brand, or tool.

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
  For a card on another retailer or in another country, apply the same test with that retailer's own product address and tracking field.
- The book replaces a primary source, or the card shows a price, star rating, sales count, or conversion guarantee, or a test purchase was made.
- The post-save reload check is missing or shows an `href` that no longer contains `<ASIN>` or `tag=[AFFILIATE_TAG]`, or the 375px mobile or desktop render check is missing or failed.
- The disclosure wording was not supplied: issue **`HOLD: Research Required`** (mapped to `STOP`) naming it.

## Must-Follow Pre-Publish Hygiene and Epistemic Gate (v0.1.7, 2026-12-28)
Every candidate piece MUST pass all five deterministic checks below before `READY` may be issued; any failure triggers an immediate `STOP`:
1. **Link placement gate (X):** Check the main post and first self-reply separately against current platform rules, the dated account policy and the brief. Under a no-link policy require zero prohibited URLs in both placements. STOP on any unapproved link, unverified destination, or link that withholds the promised value. Omit the link if authorization is uncertain.
2. **Zero Markdown Pipe Tables Gate (Note):** Confirm ZERO raw pipe-delimited rows or Markdown pipe tables appear anywhere in a Note article (all matrices and filled `Brand Holotype Model` sheets must be PNG visual cards or H3 + bullet lists).
3. **Zero Off-Platform Funnel Gates (Note):** Confirm ZERO off-platform gating prompts (`続きはLINEで`, forced external signup walls) appear in Note articles; every Note ends with full standalone in-app value.
4. **Fact vs. Reconstruction Disclosure and Epistemic Tagging:** Confirm every case study or research piece explicitly separates primary facts from framework reconstruction, carries dated primary-source citations, and strictly separates `確認済み` (verified), `仮説` (hypothesis), and `未確認` (unverified, never printed as settled fact); zero unverified duration or lift claims.
5. **Audience and voice:** Compare every example, the register, self-reference and any closing line with the current brief, dated reader evidence and approved voice. STOP on a mismatch, an unsupported audience exclusion or a missing verification record. Check full framework names where used, including `Brand Holotype Model`, zero em dashes (U+2014) or horizontal bars (U+2015), zero AI model/vendor/seat/personal names, and 100% manual X publishing compliance.
   Judge check 5 against this piece: its examples must fit the reader its plan names, and its naming, punctuation and posting limits are the ones its organisation has set. The audience and limits written in check 5 bind only a publisher whose own rules state them.

## Dispatch Quality Gate Before Release (v0.1.15, 2026-12-29)

Before a deliverable is shown to its owner or published, its `aid-run-manifest.yaml` must pass `aid_dispatch_gate.py --stage show` from `dispatch-quality-gate` v1.0.0. A missing manifest, or a non-zero exit, is a STOP. The gate output lists the missing steps in plain language.
