---
name: x-long-form-article-ja
version: "1.1.3"
description: "Draft a native Japanese X Article with evidence-backed visual planning and distribution copy. Verify composer access and link policy, offer a fallback when access is uncertain, and keep publishing manual."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**No line before the pick.** Before writing a single line of a message, mail or post, show real ones that were answered or worked and wait for the person's pick, also for a test, a sample or an offer trial ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 12).

# Japanese X Long-Form Article and Companion Cards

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

## Objective and Test (STAC)

- **Specific:** Draft and package a native Japanese X long-form Article with companion cards when they serve the intended reader under the seven-field F3 Execution Packet.
- **Testable:** Output passes when (1) composer access on the target account has dated verification (otherwise outputs `HOLD: Research Required` with fallback reshape), (2) link placement passes Field 4 in both the main X post and first self-reply, (3) all seven F3 fields and 100% manual-publishing rules hold, and (4) missing target/friction/evidence inputs trigger `HOLD`.
- **Achievable:** Model-agnostic and tool-agnostic execution packet ready for manual X publishing.
- **Consistent:** Keep the access check, evidence requirements, seven fields and manual publishing boundary across formats.

## Primary Frameworks

1. **Pyramid Principle & Top-Down Executive Structure**  -  Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed.), Financial Times Prentice Hall, 2009. *Governs:* structuring the long-form X Article and optional visual summary so each card states one governing claim supported by evidence.
2. **Market Awareness & Problem-First Framing**  -  Eugene M. Schwartz, *Breakthrough Advertising*, Prentice-Hall, 1966. *Governs:* opening the main X post and any first card with the target reader’s real operational friction rather than an abstract thesis.
3. **Cognitive Load & Visual-Verbal Coherence**  -  Richard E. Mayer, *Multimedia Learning* (3rd ed.), Cambridge University Press, 2020. *Governs:* pairing concise visual summaries with the long-form article so each card carries one clear point without visual overload.
4. **When Not to Use:** Do not use for short single posts or standard threads (route to `japanese-x-channel`), and never fabricate X Article composer access without dated verification.

## Framework Operational Gates (Mandatory Before Release)

1. **Minto Pyramid Principle Structure Gate**: check the Article and companion visuals against one governing thought. PASS: one governing idea comes first, all supporting points are MECE and jointly explain it. FAIL: no governing idea, a gap in support or >= 2 cards repeating a point. Library operating threshold (not from Minto): the repeated-card check applies the non-overlap principle to this format.
2. **Schwartz Problem-First Awareness Gate**: Verify the main X post and any first card open inside the target reader’s current operational friction (Stages 1-3). PASS: opening names a concrete work friction before naming any framework or tool; FAIL: opening leads with abstract thesis or Stage 5 self-promotion.
3. **Mayer Multimedia Coherence Gate**: Audit each planned visual card for extraneous prose and visual-verbal alignment. PASS: each card carries exactly 1 core claim and <= 45 Japanese characters of body copy (excluding title/label); FAIL: any card exceeds 1 core claim or packs dense multi-sentence paragraphs. Library operating threshold (not from Mayer): the 45-Japanese-character card cap is a library card-length limit, not a figure stated by Mayer.

## F1 Header block
Skill slug: x-long-form-article-ja | Skill: Japanese X Long-Form Article and Companion Cards | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.1.3 (2026-12-28) | Scope: native Japanese X long-form Article drafting and companion visual planning for the audience in the brief. Short posts and threads remain with `japanese-x-channel`.
Scope statement: this skill produces only the seven-field X Long-Form Article Execution Packet at F3. It is strictly model-agnostic and tool-agnostic: it does not auto-publish, does not schedule, and does not assume X Article composer access on any account without dated verification. When composer access is unverified, it issues `HOLD: Research Required` and supplies a clean fallback reshape recommendation (Note + X pair or carousel). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Q1 2027 Thought-Leadership Editorial Calendar and Missing Skill Audit (M1, 2026-12-28), the library Must-Follow 100 Implementation Spec (2026-12-28), `japanese-x-channel`, `social-image-and-carousel-packet`, `x-hook-and-post-scorer-ja`, and `publishing-qa`.
- Evidence labels (working record only): `[SUPPLIED]` dated X Article composer access confirmation on the target account, verified source claim sheet and primary citations, locked Brand Holotype Model and visual tokens, and active voice contract; `[Local]` X Article structure, link placement checks, and directional-only X ranking guardrails.
- **Directional-Only Ranking Guardrail:** Native dwell, bookmarks, substantive author-engaged replies, and profile conversion are directional heuristics only. Never hard-code historical 2023 X Heavy Ranker numeric weights as guaranteed live multipliers.

## Required Evidence Inputs
Before drafting a native X long-form Article, verify all four inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Verified X Article composer access record for the target account (dated within 30 days):** explicit confirmation that the target X account has active native X Article composer access and knows current cover-image and formatting constraints. **If this input is missing, unverified, or stale, STOP immediately and return `HOLD: Research Required`** (and note the safe fallback: reshape into a Note + X pair or a standalone X carousel until composer access is verified). (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. **Verified source claim sheet and primary citations:** every fact, figure, case detail, and scope limit dated and traceable to primary sources (zero unverified duration or lift claims; unverified figures labeled `未確認` and excluded from settled claims).
3. **Locked Brand Holotype Model and visual evidence:** identify the audience and use context from the current brief and dated research. Source any visual tokens or account marks from approved material and the theme rules.
4. **Active voice and channel policy:** verify register, self-reference, link permissions for each placement, zero clickbait and manual X publishing.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver all seven fields in exact order.

Field 1. Composer-Access Gate and Topic Lock:
- Record target account handle, dated X Article composer-access verification status (`VERIFIED` -> proceed; `MISSING` / `UNVERIFIED` / `STALE` -> stop with `HOLD: Research Required` and specify the fallback reshape path). (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- Lock target reader and supporting evidence, single core thesis, observed entry moment, and evidence mode (`確認済み` primary facts vs. `仮説` working inferences).

Field 2. Native X Article Structure and Full Japanese Body:
- **Title:** concise, non-clickbait Japanese title pairing the intended reader’s problem with the concrete deliverable (zero throat-clearing, zero hype).
- **Cover Visual Spec:** header brief based on the verified destination dimensions and brand evidence adhering to Separate Picture from Text (real editable Japanese text layer, zero baked raster text).
- **Opening:** concrete tension the intended reader recognizes, core judgment, and explicit reader fit; zero greetings or preambles.
- **Structured Sections:** use H2/H3 headings for distinct reader questions, short paragraphs checked on mobile, explicit Fact vs. Reconstruction separation, trade-off framing over binary dogma, and full `Brand Holotype Model` naming where applicable.
- **Plain-Text Copyable Takeaway Box:** one directly usable checklist or diagnostic structure at the end of the X Article (strictly model-agnostic and tool-agnostic).
- **Primary-Source Citation Block:** dated primary citations with scope/sample limits intact.

Field 3. Visual Summary Decision and Packet:
- From the brief, reader evidence and destination, identify what a visual would make easier to understand or do. Record the decision and evidence, including when the Article alone works. Respect a requested format. Otherwise keep only cards with distinct, supported claims. Never split a point or repeat it to fill space.
- When included, use `social-image-and-carousel-packet` with measured placement limits, accessible labels and the agreed visual identity. Verify readability and consistent identifiers on the actual render. If numbering is useful, use the actual total.
- Test the opening headline for a concrete promise. Where relevant, diagram the problem or mechanism, demonstrate a verified contrast and give the reader a usable next step. Each card pairs a visual explanation with concise text and traceable attribution. No bare external URL in the image.

Field 4. Distribution Wrapper Post and Link-Compliance Check:
- Draft the native X wrapper post (or quoted-Article post carrying the visual summary when planned) that delivers complete standalone value inside the X feed.
- **Placement check:** verify each URL against the dated account policy, destination and platform rules. For a no-link policy such as 9-13, block bare Note URLs in both main post and first self-reply. Omit links when permission or destination is unclear. Keep the wrapper useful on its own.
- If a closing question helps the reader, make it specific and answerable (zero engagement bait or rage bait).

Field 5. Claim Fidelity and Anti-Slop Audit:
- Map every number, case detail, and causal verb in the X Article and any planned card back to Field 1 verified primary sources.
- Confirm zero unverified duration or lift claims, zero em dashes (U+2014) or horizontal bars (U+2015), zero AI model/vendor/seat/personal names, and no examples outside the evidenced audience.

Field 6. Pre-Publish QA Chain Handoff:
- Route the finished X Article + wrapper post + any planned cards through the locked C19/C21 verification chain:
  1. `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja`
  2. `x-hook-and-post-scorer-ja` (`>= 27/30`) + `social-feed-skepticism-simulator-ja` (`>= 27/30`, `合格`)
  3. For relevant visuals run `diagram-clarity-and-taste-gate-ja` and `generated-asset-acceptance-check`. Always run `output-quality-reader-simulator-ja` (`>= 27/30`, `合格`)
  4. `publishing-qa` -> Owner manual approval (100% manual X publishing).

Field 7. Disposition and Fallback Option:
- Issue exact disposition: `READY FOR QA CHAIN` (only when composer access is verified and all fields pass) or `HOLD: Research Required` (when composer access or primary sources are unverified, explicitly naming the reshape path to a Note + X pair or carousel).

Credit: Library maintainers
END OUTPUT SPEC

**Fit to the publishing brand:** use the publishing brand's own locked colours, type and stamps wherever this file names colour codes; those codes are one brand's values. The five cards carry five different steps of this article's own argument, in the order its reader needs; the contents listed for Cards 2 to 5 show the job of a card, not required topics. Name a framework only when the article is about one. "9-13" here means no bare external article link in the main post or first self-reply. "C19/C21" means only the check sequence written out in Field 6.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. X Article composer access on target account verified within 30 days (else `HOLD: Research Required` issued with fallback reshape)?
2. Native X Article body opens without throat-clearing, maintains phone-width readability, separates Fact vs. Reconstruction, and includes dated primary citations?
3. Does each planned card have a distinct supported claim, a legible headline, a visual that explains it and consistent approved identifiers? If omitted, is the reason recorded?
4. Does the wrapper meet the verified link policy in both placements and preserve 100% manual X publishing?
5. Zero hard-coded 2023 X Heavy Ranker numeric weights, zero unverified duration/metric claims, full `Brand Holotype Model` name if used, zero em dashes/horizontal bars, strictly model-agnostic and tool-agnostic?
6. Credit line `Credit: Library maintainers` appears once at the end of Field 7?

## F5 Exclusions
- Does not auto-post or schedule on X.
- Does not bypass composer-access verification.
- Does not replace `japanese-x-channel` for standard single posts or short threads, or `note-long-form-article-ja` for Note articles.
- Does not invent figures, quotes, or engagement outcomes.

## F6 No additions rule
Only the F3 seven-field output in F8 reader layers. No clickbait, no engagement bait, no unapproved links in main X post or first self-reply, and no vendor tool instructions.

## F7 Deviation classes
- D1: Drafting an X Article for release when account composer access is unverified instead of returning `HOLD: Research Required`.
- D2: Unverified or prohibited links in either placement.
- D3: Packing dense text walls onto summary cards instead of dual-coded spatial layouts.
- D4: Citing unverified duration/percentage stats or 2023 X Heavy Ranker numeric weights as live guarantees.
- D5: Leaking AI model/vendor names, em dashes, unsupported audience assumptions, or internal IDs.

## F8 Reader layers
Order: (1) concise plain-Japanese summary, (2) Fields 1 to 7 in fixed order ending with `Credit: Library maintainers`, (3) plain-Japanese action block: 結論 / なぜ / 次にやること (relevant owner actions) / スタッフへの伝え方. Explain specialist terms in (1) and (3) at first use.

## F9 Internal self-check gate
Verify F3 through F8 before delivery; any failed check stops delivery until fixed.

## F10 Test hooks
Verify unverified composer access produces `HOLD: Research Required` plus a viable fallback. Test a requested 5-Card packet with a no-link policy, a shorter evidence-led set and a justified article-only case. Verify the opening and each applicable card gate and run `aid_doc_check.py --strict-palette`. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills`. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Check Required Evidence Inputs; immediately return `HOLD: Research Required` with fallback reshape if X Article composer access or primary citations are missing/stale.
2. Lock Field 1 thesis, observed entry moment, and evidence lane.
3. Draft the native Japanese X Article body, plain-text takeaway box, and primary citation block in Field 2.
4. Record the visual decision and specify each supported card in Field 3.
5. Draft and check the policy-compliant distribution wrapper post in Field 4.
6. Run the claim fidelity and anti-slop audit in Field 5 and attach the C19/C21 QA handoff in Field 6.
7. Issue the Field 7 disposition and complete the F4 self-check.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `japanese-x-channel` v0.1.6: PASS
- `social-image-and-carousel-packet` v1.0.2: PASS
- `x-hook-and-post-scorer-ja` v1.0.1: PASS
- `publishing-qa` v0.1.7: PASS

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Minto Pyramid (3-5 MECE), Schwartz Problem-First Awareness, and Mayer Coherence (1 claim, <= 45 JA chars/card) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Minto 2009; Schwartz 1966; Mayer 2020), and `evals/x-long-form-article-ja/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules, composer-access `HOLD` gate, 9-13 zero-bare-Note-link rule, and 5-Card hybrid contract verbatim. Retired rules: none.
