
> **Run-on rule:** the stops, holds and approval waits in this file do not stop a run. See "Run from whatever you are given" in [SKILL.md](../SKILL.md).

## F1 Header block
Skill slug: x-hook-and-post-scorer-ja | Skill: X Hook Generator and Post Scorer (Japanese B2B) | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.0.6 (2026-12-29) | Scope: pre-publish hook ideation, structural diagnosis, and 30-point publish-readiness scoring for Japanese corporate B2B X single posts and self-reply threads.
Scope statement: this skill produces only the seven-field Japanese B2B X Hook and Post Scoring sheet at F3 (post intake and voice/channel lock, 6 non-clickbait Japanese hook variations, link-placement and platform-hygiene gate, 6-dimension 30-point score breakdown, anti-slop and jargon audit, concrete rewrite diff for any dimension below 5, and publish disposition). It is strictly model-agnostic and tool-agnostic: it requires no social scraping tool, no analytics API, and no specific AI vendor; optional historical top-post examples supplied by the user are separated clearly from editorial-only scoring. It does not publish posts automatically and does not replace legal or disclosure review. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Exactly 6 distinct non-clickbait hooks generated in Field 2, each `<= 60` full-width characters.
- Bare-link ban verified on BOTH main post and first self-reply in Field 3.
- Field 3 items 5 to 8 verified: receipt ledger checked and updated, every visual slot has a rendered PNG and text twin or is text-only, reader copy has no unverifiable time claim or raw skill slug, and every reused item passed the reuse freshness check.
- Field 3 items 9 to 14 verified: self-reference policy, internal QA leakage, verbatim quote integrity, distinct slots, verified long-form sources, and word and character counts.
- All 6 dimensions scored on 1 to 5 scale; passing bar `>= 27/30` with zero `< 4/5` and at least three `5/5` enforced strictly.
- Editorial-only fallback explicitly labeled when no past post data is supplied.
- Zero AI model/vendor/tool names, zero personal names, zero em dashes (U+2014) or horizontal bars (U+2015), and zero internal IDs in output.
- Credit line `Credit: x-hook-and-post-scorer-ja` appears once at the end of Field 7.

## F5 Exclusions
- Does not auto-post, schedule, or scrape external accounts.
- Does not fabricate engagement metrics, follower stats, or first-person anecdotes.
- Does not write long-form Note essays (handled by `note-long-form-article-ja`).

## F6 No additions rule
No clickbait hooks, no bare URLs in main post or first self-reply, no hashtag blocks, no emoji clutter, and no vendor tool instructions.

## F7 Deviation classes
- D1: Generating clickbait or curiosity-gap hooks ("知らないと損", "保存必須").
- D2: Allowing a bare URL in the main post or first self-reply.
- D3: Passing a post scoring `< 27/30`, or with any dimension `< 4/5`, or with fewer than three `5/5` scores.
- D4: Inventing historical performance data when none was supplied.
- D5: Leaking AI model/vendor names, em dashes, or internal IDs into output.
- D6: Passing a post that fails any of the Cross-Week Proof, Render, Reader Copy, and Reuse Gates.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: x-hook-and-post-scorer-ja`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 edits before posting) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a draft with a bare URL in self-reply #1 is flagged `BLOCK` in Field 3, (b) a clickbait hook is rejected and replaced with 6 grounded Japanese B2B hooks, (c) a 24/30 draft returns `REVISE BEFORE PUBLISH` with concrete Before/After rewrites, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Mandatory Content Entry Pair Before Hook Generation (v1.0.2, 2026-12-29)
Before Field 2 hook variations are generated, and before a post or thread is outlined or drafted from a claim, run the two-step content entry pair in order: the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the Layer 0 insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Their rules are not restated here. Hook generation starts only when the insight-first content gate returns PASS; on HOLD, or when the Friction Seed Record is missing, return to that pair.

Location update: `friction-seed-stage-zero`, `insight-first-content-gate`, `reuse-freshness-gate` and `delete-and-rebuild-rule` are now in this library; open and run them from there. `upstream-change-dependency-cascade` is not in this library: when an upstream decision changes, list the pieces that depend on it and recheck each one before reuse.

## Deterministic Red-Flag Auto-Fails and Must-Follow Rubric Anchors (v1.0.1, 2026-12-28)
1. **Field 3 and Field 7 Deterministic Red-Flag Auto-Fails (Automatic `BLOCK` / `REVISE BEFORE PUBLISH`):**
   - **(a) 9-13 Bare Note Link Violation:** Any bare Note URL in the main X post OR in the first self-reply triggers an immediate `BLOCK`.
   - **(b) Engagement Bait or Rage Bait:** Any giveaway/reply-gate prompt (`いいねで配布`, `リプで特典`, `RTで送付`) or manufactured outrage bait triggers an immediate `BLOCK`.
   - **(c) Throat-Clearing Preamble on Line 1:** Any greeting, self-intro, or empty throat-clearing opener on line 1 triggers an automatic rewrite requirement.
   - **(d) Unverified Duration or Metric Claims:** Any unverified time-saving or lift claim lacking a dated primary source or verified measurement record triggers an immediate `BLOCK`. This includes any unverifiable duration or speed claim in reader copy, such as 「30秒で」. Run the pre-flight duration scan in gate 3 for `\d+分|\d+秒|数分`.
   - **(e) Series Receipt Reuse:** Any proof point that repeats within the series outside the exceptions in gate 1, or is used without checking the Series Receipt Ledger, triggers an immediate `BLOCK`. A missing ledger or insufficient fresh, verified receipts returns **`HOLD: Research Required`**.
   - **(f) Missing Visual Render:** Any slot pointing to a visual without a rendered PNG and its text twin triggers an immediate `BLOCK`, unless the slot is rewritten as text-only.
   - **(g) Raw Skill Slug:** Any raw skill slug in reader copy triggers an immediate `BLOCK`. The same applies to internal chain or skill codes, such as C1 or C9, in cold reader copy.
   - **(h) Stale or Unchecked Reuse:** Any past hook, receipt, template, or post reused without a passing reuse freshness check triggers an immediate `BLOCK`.
   - **(i) Self-Reference Policy:** Any violation of `self_reference_policy` triggers an immediate `BLOCK`.
   - **(j) Internal QA Leakage:** Any internal QA score or audit number in public copy triggers an immediate `BLOCK`.
   - **(k) Verbatim Mismatch:** Any verbatim quote or real-output block that fails the automated exact-substring check triggers an immediate `BLOCK`.
   - **(l) Duplicate Slots:** Any two slots in one packet that duplicate each other in substance or structure trigger an immediate `BLOCK`.
   - **(m) Missing or Unverified Long-Form Source:** Any receipt cited from a long-form piece that does not exist or is not verified stops the run with **`HOLD: Research Required`**.
   - **(n) Incorrect Count:** Any stated word or character count that differs from the actual count triggers an immediate `BLOCK`.
2. **Field 4 Bonus Rubric Anchors (5/5 Distinction Signals):**
   - **CEP Workplace Specificity:** Hook and body anchor in a real corporate Japanese marketer moment (budget review, LP conversion drop, positioning debate, Brand Holotype Model alignment).
   - **Trade-Off Framing Over Binary Dogma:** States explicit operating conditions and trade-offs rather than absolute slogans.
   - **Model-Agnostic AI Mistake-to-Fix Clarity:** Demonstrates a concrete naive AI failure mode and its structural fix without naming any AI model or vendor tool.
   - **Loss-Framed Diagnostic Precision and 140-Char Tightness:** Names a real conversion or decision leak calmly while keeping core single posts mobile-scannable near 140 full-width characters.
3. **Directional-Only Ranking Guardrail:**
   - Author-engaged replies, profile conversion, native dwell, and avoiding negative feedback are directional editorial principles only. Never cite 2023 X Heavy Ranker numeric weights as guaranteed live multipliers.

## Cross-Week Proof, Render, Reader Copy, and Reuse Gates
Apply these ten gates to every X slot, including main posts, replies, thread parts, attachments, and text inside visuals. Record each gate result per slot. A high score never overrides a hard fail.

### 1. Series receipt ledger
- **Objective:** The same reader should never meet the same proof twice in the same form.
- **Why It Matters:** Genuine output quotes and research figures lose their value when readers see them again. In weekly reviews, receipts repeated between several pairs of weeks, including weeks after the first, and readers who recognized them doubted the breadth of the proof.
- **Guiding Principle:** The Series Receipt Ledger is a required input for every packet. Check it before using any receipt or proof point. Within the same channel, each proof point reaches the reader only once per series, apart from the callback exception and the primary-source statistic rule below. Compare the candidate with every use across every week and channel read by the same audience, earlier and later, including planned and drafted posts, not only against the first week. The period is the one stated in the brief or, if none is stated, the period covered by the current series. A receipt is the underlying output passage, source figure, or observed fact, not just its wording. Changing whitespace, line breaks, quotation marks, character width, or punctuation, shortening the excerpt, splitting the same passage, or making only minor wording changes still counts as the same form. An identical or near-identical receipt line across channels read by the same audience in the same period **FAILS**, even when logged or labeled as a callback. The same underlying receipt may be reused across channels only when the new use serves a different reader job, uses different wording and a different opening, and every use is logged in the shared ledger. Keep the underlying facts and their conditions unchanged, and pass gate 4 and gate 7.
- **Callback exception:** Apart from the cross-channel reuse described above and the primary-source statistic rule below, the only exception for a repeated proof point is one deliberate callback per week. The reader copy must explicitly frame it as a callback, for example 「先週紹介した例に戻ると」. A callback must also pass gate 4.
- **Primary-source statistics:** Apart from cross-channel reuse that meets the conditions above, a primary-source stat may be cited again only as support for a new point that the series has not made before. It must never be the week's headline, meaning the main theme of the week or the opening hook, title, or lead visual that presents that theme. Record the new point in the ledger.
- **Example Implementation:** Keep one ledger per series, shared across channels read by the same audience. Keep one row per underlying receipt across all channels and list every use within that row. Use these fields:
  - `receipt_id`: unique identifier, shared by every use of the same underlying receipt across channels.
  - `series_id`: the series covered by the ledger.
  - `receipt_type`: AI-output excerpt, primary-source quote or stat, or other proof.
  - `proof_point`: the claim the receipt proves.
  - `excerpt`: exact quoted text or figure.
  - `fingerprint`: hash of the normalized excerpt.
  - `source_ref` and `source_date`: where the receipt came from and when.
  - `verification_status` and `verification_ref`: whether the source is verified, and the record that confirms it.
  - `first_use_week`: the first week the receipt was used or assigned on any channel; retain it on reuse; empty if unused.
  - `uses`: list of every use (including planned and drafted), each with week, channel and audience, slot or post identifier, the point supported in that use, reader job, opening line, receipt wording shown to the reader, and status (draft, approved, published, or withdrawn).
  - `callback_flag`: yes or no for each use, with the callback wording shown to the reader; set it to yes only for an explicit callback, not for reframed cross-channel reuse.
  - `headline_flag`: yes or no for each use, indicating whether the receipt is the week's headline on that channel.
  - `recorded_at`: date the entry was last updated.
  Keep unused verified receipts in the same ledger with no uses, separate from receipts that are not yet verified. Before adding a use, compare the candidate against all rows and all uses. After a use passes, record it before handoff. The first packet of a new series still supplies a ledger, which the requester may confirm contains no previous uses.
- **Hard fail:** The ledger is missing or incomplete, a proof point was used without checking it, an identical or near-identical receipt line appears across channels read by the same audience in the same period, a cross-channel reuse lacks a different reader job, wording, or opening, any use is not logged, or a proof point repeats within the series outside the cross-channel reuse, callback exception, or primary-source statistic rule. A second callback in the same week, a callback not framed as one, or a repeated primary-source stat used as the week's headline also fails. If the ledger is missing, return **`HOLD: Research Required`**.
- **Insufficient receipts:** When there are not enough fresh, verified receipts for the planned slots, stop and return **`HOLD: Research Required`**, naming how many receipts are missing. The writer must not fall back to reusing old receipts outside the conditions above.

### 2. Visual render gate
- **Objective:** Readers receive every visual that a post or slot promises.
- **Why It Matters:** A post that describes an attached comparison sheet without the image leaves readers looking for something that is not there, and they stop before acting.
- **Guiding Principle:** Any slot that points to a visual, whether in reader copy or in the slot plan, must have a rendered PNG plus its text twin. Otherwise the slot must be text-only, with no reference to a missing visual.
- **Example Implementation:** Open the actual PNG and confirm it matches the current slot. The text twin is a plain-text record of everything the image shows, including its words and the meaning of its layout. A visual brief, a placeholder, a planned filename, or a text twin alone does not satisfy this gate. If either part is missing, produce both or rewrite the slot so the text stands on its own, and remove the visual from the slot plan.
- **Hard fail:** Any slot points to a visual without both the rendered PNG and a matching text twin.

### 3. Verifiable time claims and plain reader language
- **Objective:** Readers can trust what the post promises and understand it without knowing internal terminology.
- **Why It Matters:** An unsupported speed promise such as 「30秒で」 or 「10分で」 makes skeptical readers doubt the whole post. A raw skill slug or an internal chain code inside reader copy means nothing to a cold reader.
- **Guiding Principle:** Reader copy contains no unverifiable time claims, no raw skill slugs, and no internal chain or skill codes. Every claim about duration, speed, or time saved needs a dated measurement or primary source that supports that exact claim under the stated conditions. Describe any process, category, or resource in plain words the reader understands.
- **Pre-flight duration block:** Before drafting is finalized and before scoring or final QC, scan all reader copy for `\d+分|\d+秒|数分`, including full-width digits. Also check other duration, speed, and time-saving claims that this pattern does not catch. Every unverified match fails. Run the scan again on the final copy after any rewrite.
- **Example Implementation:** Remove an unsupported 「30秒で」 or replace the phrase with wording that makes no time promise, such as 「その場で作る入力文」. Replace a hyphenated or underscored skill identifier, and any internal chain or skill code such as C1 or C9, with a plain Japanese description of what it does. Check the post, every reply and thread part, attachments, text inside images, and text twins. Internal working records may still name skills and codes.
- **Hard fail:** Reader copy contains any time claim without supporting evidence, or the pre-flight duration scan was not run. Reader copy contains any raw skill slug, or cold reader copy contains any internal chain or skill code. Labeling a time claim as a made example does not make it pass.

### 4. Reuse freshness check
- **Objective:** Anything carried over from the past still matches the current strategy.
- **Why It Matters:** A hook, receipt, template, or post that was correct when it was made can contradict a later change in mission, audience, positioning, or voice.
- **Guiding Principle:** Before reusing any past hook, receipt, template, or post, run the Layer 0 reuse freshness gate (reuse-freshness-gate). It is maintained separately from this library and is named in prose here. Apply its check against the current upstream strategy; its procedure is not restated here. This check happens at the moment of reuse. Updating dependent work after an upstream change belongs to the upstream change dependency cascade (upstream-change-dependency-cascade), and rebuilding an output that failed review belongs to the delete and rebuild rule (delete-and-rebuild-rule). Passing the freshness check does not permit a receipt that fails gate 1.
- **Example Implementation:** Record the freshness result for each reused item in the internal working record, including previously approved or locked items. If nothing is reused, record that no past material was reused.
- **Hard fail:** A reused item has no freshness check, is possibly stale, or cannot be checked because the current upstream strategy is unavailable. Hold it until it is revalidated or replaced with new material.

### 5. Self-reference policy
- **Objective:** The speaker in public copy sounds the way the house style says the brand speaks.
- **Why It Matters:** When a brand chooses an anonymous peer voice, naming itself in the third person makes the post sound like an organization talking about itself, and readers lose the sense of a peer sharing experience.
- **Guiding Principle:** Brand Voice & House Style supplies a `self_reference_policy` field. The field states the mode (anonymous peer voice, first-person voice, or named voice), the allowed self-reference expressions, the names and aliases that identify the speaker, and any explicit exceptions. Check every piece of public copy against that field. In anonymous peer voice, public copy does not name the brand, its accounts, or its aliases, and uses only the allowed expressions.
- **Example Implementation:** With an anonymous peer voice, write 「手元の公開前検証では」 instead of naming the brand followed by 「自身の公開前検証では」. Record the policy and the result in the internal working record.
- **Hard fail:** Public copy violates the supplied `self_reference_policy`. If the policy is missing or unconfirmed, stop and return **`HOLD: Research Required`**.

### 6. Internal QA scores and audit numbers
- **Objective:** Public copy gives readers information they can understand and use.
- **Why It Matters:** Internal review scores are opaque to cold readers and shift attention from the reader's problem to the producer's own checks.
- **Guiding Principle:** Keep internal QA scores, review averages, audit counts, and audit identifiers in internal working records. If the underlying finding helps the reader, describe that finding in plain language without exposing the internal scoring.
- **Example Implementation:** Replace an internal score such as 「CTA平均6.43/10」 or 「UX平均25.14/30」 with a plain, verified description of what readers experienced, or remove it. This extends the rule against inward process framing to every slot, reply, attachment, and visual.
- **Hard fail:** Public copy contains any internal QA score or internal audit number.

### 7. Verbatim quote integrity
- **Objective:** Readers can trust that text presented as a quote or real output is exactly what the source says.
- **Why It Matters:** A silent cut or rewrite inside quotation marks can change the meaning and removes conditions the source included.
- **Guiding Principle:** Before any block is labeled verbatim or real output (for example 「実出力より」), and before any other verbatim quote is used, run an automated exact-substring check against the source file. Any available method may run the check. Normalize only whitespace in both texts, then require the quoted text to occur as one contiguous substring of the source. Do not change punctuation, characters, or words.
- **Example Implementation:** If the quote is cut at the beginning, middle, or end, mark each cut with an ellipsis (「…」 or 「...」) or another clear truncation marker (「（中略）」). Split the quote at the markers and check that every remaining segment is an exact substring of the source, in the original order, and that each marker corresponds to omitted source text. If the source itself contains an ellipsis, a full exact match passes without splitting. A quote that only takes a complete sentence from a longer passage is still exact when that sentence is contiguous; if the quote stops before the source sentence ends, mark the cut. Record the source location and check result internally.
- **Hard fail:** The check was not run, the source is unavailable, or the quote does not match and no truncation marker identifies the cut. A truncation marker never permits rewritten words, reordered segments, or removal of a condition that changes the meaning.

### 8. Distinct slots within one packet
- **Objective:** Every slot in a packet gives the reader something new.
- **Why It Matters:** Readers who see the same point, proof, or pattern again within one week skip later posts.
- **Guiding Principle:** Compare every slot in a packet with every other slot, whether or not they are consecutive. No two slots may duplicate each other in substance or in structure. Different formats do not make the same content distinct. This extends the anti-formulaic check from consecutive posts and replies to the whole packet; gate 1 covers proof across the series.
- **Example Implementation:** Record for each slot its reader problem, main point, proof, and structural sequence. If two slots share the same point and proof, or follow the same sequence of opening, body, and closing moves, merge them or rebuild one around a distinct point and structure. Sharing a platform format alone is not duplication.
- **Hard fail:** Two slots in one packet duplicate each other in substance or in structure.

### 9. Verified long-form sources
- **Objective:** Every receipt attributed to a long-form piece can be traced to that piece.
- **Why It Matters:** A brief, a planned title, or a raw draft may never become the finished piece, and its contents may change before verification.
- **Guiding Principle:** When a packet cites a receipt from a long-form piece, that piece must already exist and be verified, and the cited receipt must appear in the verified version. Check this before drafting and again before handoff.
- **Example Implementation:** Record the long-form piece, its verified version, and the location of the receipt. A brief, outline, planned filename, placeholder, or unverified draft does not satisfy this gate. A made-example label does not replace a missing cited source.
- **Hard fail:** The cited long-form piece does not exist or is not verified, or the receipt is absent from it. Stop immediately and return **`HOLD: Research Required`**, naming the missing or unverified piece.

### 10. Accurate word and character counts
- **Objective:** Readers can rely on any count the copy states.
- **Why It Matters:** A stated count that differs from the actual text makes even small details look unchecked.
- **Guiding Principle:** Any word or character count stated in copy must match the actual count of the text it describes.
- **Example Implementation:** Count the final text after all edits, using the unit and counting convention the copy states, such as 「172文字」. If the convention for spaces or line breaks affects the result, make that convention clear. Update or remove the count if the text changes.
- **Hard fail:** A stated word or character count differs from the actual count, or was not checked against the final text.
