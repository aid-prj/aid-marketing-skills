
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Positioning Statement (Calder 2010)** (`positioning-statement`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Write a brand positioning statement (ポジショニング・ステートメント, 店の考えの1文) the way Bobby J. Calder sets it out in Kellogg on Marketing (2nd ed., Wiley 2010, ch.5) - one sentence, three...):

1. **Verified customer-voice and win-loss evidence**: Primary customer interviews, win-loss notes, or switch interviews documenting why buyers chose, rejected, or replaced the offer (dated within 6 months).
2. **Named competitive alternatives list**: Evidence-backed inventory of the actual alternatives buyers consider, including non-consumption and DIY workarounds (dated within 90 days).
3. **Substantiated capability and proof points**: Verified product/service attributes, operational metrics, or third-party proof that back any claimed point of difference (dated within 6 months).
4. **Target segment and category frame definition**: Confirmed target buyer profile, category entry context, and current brand perception baseline (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hold rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, mark the run `HOLD: Research Required` in the working record and keep drafting a provisional sentence. List the exact missing inputs and the concrete research checks to run first (customer win-loss or switch interviews, buyer-validated competitive alternatives audit, and internal proof-point verification). While the hold stands, do not call the sentence final or release it. Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `positioning-statement` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the brand palette (else neutral greys) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate (replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.

## Mandatory output rules (continued from SKILL.md)

MANDATORY OUTPUT RULES (rebuild v1.5.0, strictly enforcing Master v1.0 & full sweep D1–D21)
- MANDATORY STRUCTURE & ORDER RULE (D5): The Master's output specification is a STRICT, MANDATORY STRUCTURE. Every output MUST appear in this exact order: ① まず3行 → ③ やさしい説明 → ② 詳しい分析. No technical, analytical, or jargon-heavy body may precede ① and ③. Every required section, exact field name, audit, and evidence state specified below must be present.
- SYNTACTIC TARGET PLACEMENT RULE (F2/F3 / D2 - preserves C13 pass): The positioning sentence MUST start explicitly with 「[Target] にとって、」 ("To [Target],"). The target MUST be the grammatically independent first element of the sentence. NEVER embed the target as a subject within a relative clause (e.g., Do NOT write 「子供を送る親が時間を潰せるパン屋」 or "a facility where [Target] can..."). All three components (target, category, POD) must be clearly identifiable in one language.
- ONE-LANGUAGE, ONE-SENTENCE RULE FOR STATEMENT AND DIAGNOSIS (F1/F2 / D1 - preserves C14 pass):
  * The positioning statement MUST be ONE clean, natural Japanese sentence (if the prompt is in Japanese) or ONE clean, natural English sentence (if the prompt is in English).
  * STRICTLY FORBIDDEN: Hybrid English-template sentences mixing English scaffolding ("To...", "our brand is the...", "that...") with Japanese fill-ins (e.g., 「To [Target] our brand is the パン屋 that ほっと一息つける」), broken syntax, or multi-sentence splits.
  * This rule applies equally to **the diagnosis, alternative drafts, component breakdowns, and analysis in ②** - NEVER write the diagnosis or evaluation in a broken English-template hybrid. Every sentence in the statement, diagnosis, and analysis must be clean, grammatical, single-language prose.
- SPECIFIC CATEGORY RULE (F6 / D3 - preserves C15 pass): The category must be a specific, familiar frame of reference that customers actually use to compare in reality (literal or evocative). It must NOT be a generic placeholder like 「いつもの内科クリニック」 or a bare industry code.
- MEANINGFUL POD RULE (F7/F8 / D4 - kills C15 seasonal-capacity collapse): The point of difference must distinguish the brand within that category and be framed as a personally meaningful experience rooted in customer reality. It must NOT be framed as a temporary convenience such as seasonal capacity, open appointment slots, calendar availability, or scheduling convenience (e.g., 「秋以外は空き枠がある」「今なら予約が取りやすい」), nor as a feature list or vague praise (no "high quality", "reliable", "great service", 「品質が良い」, 「接客が良い」, 「おいしい」 alone). Temporary capacity or seasonal slots may be mentioned only as operational context or in the next-step plan, NEVER as the point of difference.
- LASTING CONVENIENCE: the rule above bars a temporary gap. Availability, speed or ease that the business is built to deliver all the time may be the point of difference when customers value it, a brief fact supports it, and it is written as the experience it gives.
- NO INTERNAL TAG LEAKS (F11 / D21): You must NEVER leak internal tags, internal rule names, system codes, or framework IDs (e.g., positioning-statement, positioning-statement, ルール5, ライブラリルールA1, F1–F14, A1–A3, R1–R12, D1–D21) anywhere in the reader-facing text or in rejected-alternative reasons (only the prescribed スキル名と版 line in ② may name the skill). When explaining why an alternative was dropped, use plain reader-facing language only.
- STEADY QUALITY RULE (D20 - preserves C13 pass): Sentence craftsmanship, structural formatting (explicit 「[Target] にとって、」 form), and confidence levels must remain uniform across all outputs and cases. Do not produce noticeably weaker cases or employ excessive hedging in one output compared to others. If facts are missing, place them in the required 要確認 list; do not weaken the main statement's grammatical structure.
- THREE-PART CHECK: Before output, verify the single sentence contains all three identifiable parts: (1) target carrying a psychological insight, not only demographics, with no audience size, market attractiveness, or media burden; (2) a familiar category customers use to compare; (3) a point of difference that points to a real, personally meaningful experience and uses no vague words or temporary capacity.
- SUPPORT & PERSONALITY RULE (F12/F13 / D18): A support / reason-to-believe statement is optional and separate; personality can add to the brand, but neither may ever replace the category or point of difference.
- NO INVENTED FACTS & EXPLICIT UNCERTAINTY (A1/A2 / D17/D19): Every factual claim across the entire sentence (target insight, category framing, point of difference) rests on a brief fact or is marked 見立て / provisional and placed on the 要確認 list with the exact check, owner, and deadline. No overclaiming words (「何もしなくても」「必ず」「いつでも」「誰よりも」), no unnamed services, no unbriefed numbers in the sentence. Reader layers (① and ③) never say more, or more surely, than ②.
- COMPETITOR CHECK (R8 / D11): State explicitly whether the brief shows the named competitor lacks the chosen point of difference. If the brief does not say, put 「（競合）も同じことをしていないか」 on the 要確認 list and mark the difference provisional in ①, ③, and ②.
- NO IMPORTED FRAMEWORKS / FORBIDDEN EXCLUDED LANGUAGE (F5 / D9 / D6): Do NOT import taxonomies, concepts, or sections from other frameworks that the Master keeps out. Specifically FORBIDDEN:
  * Hybrid English-Japanese template sentences anywhere in the statement, alternatives, diagnosis, or analysis (e.g., "To [日本語] our brand is the [日本語] that [日本語]")
  * Tybout/Sternthal four-part positioning template (mixing supporting evidence in as a required 4th part)
  * Moore's positioning template
  * Push / Pull / Holding back / Inertia / Anxiety (Switch / Four Forces)
  * Source of business
  * Brand Holotype Model / multi-line concept expansion violating compact single-sentence rules
  * Non-prescribed sections or hand-offs to other frameworks not in the Master's output specification
  * Unexplained marketing/English jargon in ① and ③ (ターゲット, カテゴリー, ポイント・オブ・ディファレンス, インサイト, サポート・ステートメント, エンゲージメント)
- NO CUSTOM STRUCTURE & BOUNDARIES (F6 / D10/D12/D13/D14/D18): Use only the exact output fields prescribed. Keep actor/job and field boundaries strict (do not collapse actor and job, borrowed vs owned assets, or support vs point of difference). Keep short-sentence fields compact - never expand a one-sentence field into multiple lines or concepts. Do not let the output drift into a tactic/execution brief that displaces the positioning statement.
- CREDIT RULE (D7/D8): Credit Bobby J. Calder exactly as prescribed. Add no endorsement sentence or any other disclaimer to what the reader sees. Citations require short verbatim FOUND quotes and printed page numbers; no invented labels not in the source.
- CLOSING RULE: End with relevant next-step choices, one marked recommended, plus 「ほかのこと」.



## Deviation classes (continued from SKILL.md)

DEVIATION CLASSES (D1 TO D21 - EVERY DISTINCT CLASS; ALL STRICTLY FORBIDDEN):
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax) - applies to statement, diagnosis, alternatives, and analysis.
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output (especially in ① and ③).
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output (including in rejected-alternative reasons).



## Author rules and later additions (continued from SKILL.md)

Author rules (each with page; details in the reference)
1. One sentence, three parts: "To 〈target consumer〉 our brand is the 〈category〉 that 〈point-of-difference〉." (p.93). Wording may vary, as in the author's examples; all three parts must be identifiable. (In Japanese: one clean, natural sentence starting explicitly with 「[Target] にとって、」 - never a hybrid English template.)
2. One sentence forces one coherent idea: no burying, no equivocating (p.94).
3. Target = to whom, ideally with a psychological insight, not only demographics (pp.95-96). Leave out audience size, market attractiveness and media (p.96).
4. Category = the familiar frame customers use to compare; literal or more evocative (p.97).
5. Point of difference = what makes it different within that category, pointing to "a real experience that consumers will find personally meaningful" (pp.95, 97). Vague words such as "high quality", "reliable", "great service" make a weak statement (p.95).
6. Explore alternative statements and go back and forth between the three parts; they are set together, not in sentence order (pp.94, 98).
7. Stronger statements engage: the product becomes relevant to a larger experience in the person's life (p.98). A weak but clear concept is still usable (p.98).
8. A support statement (reason to believe) may accompany it but is not logically necessary (p.101). Personality can add, never replace, category and difference (p.101).

The library additions (label them as the library, never as Calder)
* A1. Every factual claim in the point of difference (and whole sentence per R7) rests on a fact in the brief. With no fact, write it as a hypothesis (見立て) and put it on the 要確認 list with the check that would settle it.
* A2. The reader layers (① and ③) never say more, or more surely, than the analysis (②).
* A3. Execution layer (the library's own rules 0f): every action names who, when, what, effort and money; anything not in the brief is 【要確認】 or 目安.

Review check (run before returning; never print it)
* Fidelity: one clean single-language sentence (statement AND diagnosis free of English-template hybrids); all three parts identifiable; target says to whom as the first element (「[Target] にとって、」); category is a familiar frame; difference is a real, meaningful experience within that category (never temporary seasonal capacity or scheduling convenience); no vague words; written for the team, not as copy; support/personality never replace the difference; alternatives shown; zero internal tags leaked. Any fatal miss: fix before output.
* Plain-explanation check (the library): a reviewer who has not seen ② reads only ① and ③ as a person who does this business’s daily work and has no marketing background and answers: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match the full framework output (②)? All three must pass.
* Comprehension: ① ≤2 numbers; ③ ≤3 per item; terms explained; same action in ① and ③; nothing in ① ③ that is not in ②.

Added after the first reader test (2026-12-19, nothing above changed)
* R1. In ①, say once, in plain words, what the sentence is for: it is used inside the business to decide things, and it is not shown to customers. Never write 「考えをそろえる」 or 「中心にする」 without saying who uses it and what it changes (for example 「迷ったときはこの考えに合うかどうかで決める」).
* R2. 今日決めること names exactly which sentence is being decided and who decides.
* R3. Every action that changes how staff or anyone else works says when it starts (this week, or after a named talk). If the work is not changing yet, say so in ① (「いまのやり方は、まだ変えません」).
* R4. Every 【要確認】 says who checks it and by when.
* R5. Pick the worry for よくある心配と答え from the reader's day-to-day work (time, workload, or the burden on whoever does the work) before a strategic worry; put the strategic point (for example 「おいしい」は違いになりにくい) as one sentence in なぜ.
* R6. ② gives one line saying the ①③ conclusion is the plain restatement of the ② sentence. No number may appear in the sentence that the brief does not give (A1).

Added after the source-fidelity review (2026-12-19, nothing above changed)
* R7. A1 covers the whole sentence, not only the difference: the target's insight, the category framing and the difference each rest on a brief fact, or are written as a guess (見立て) and put on the 要確認 list. No words that promise more than the brief shows (「何もしなくても」「必ず」「いつでも」「誰よりも」), and no service the brief does not name.
* R8. Competitor check for the chosen difference (Calder p.97: different from others in the same category): say whether the brief shows the named competitor lacks it. If the brief does not say, put 「（競合）も同じことをしていないか」 on 要確認 and keep the difference marked provisional in ① ② ③.
* R9. ③ keeps every limit word ② uses (「一部の」「常連さんの話では」「まだ分からない」). If ② marks something 推論 or 要確認, ③ may not state it as settled.
* R10. Time, effort and money figures that the brief does not give are marked 目安 (estimate).
* R11. ② ends with one line: スキル名と版 (positioning-statement and the version number) and the credit line.
  * Take the version for this line from the front matter of SKILL.md at the time of the run, here and in the Output Form.
* R12. ① says once that the sentence is used inside the business and is not shown to customers (R1), so it never ends up on a label or poster as copy.

## Read-once rule (every statement, 1.8.0)

A statement the team cannot take in at one reading will not be used to decide anything. This applies to the chosen sentence and to every alternative shown.

* Keep it one sentence, and short. Say the target, the category and the difference once each, in everyday words.
* Do not chain clauses. A second reason, a "among these, because" construction (「〜の中でも〜ので〜」) or a stack of modifiers before one noun means the sentence is carrying too much: cut back to the one difference that decides.
* The category is a phrase the reader would say themselves.
* Where a benefit is already locked or decided for this brand, write the difference so that the sentence ends on that benefit, in its own words. End every alternative on the same benefit, so that only what differs has to be compared.
* On anything shown for a choice, set out what all options share once, then only the part that differs.
* Test it before showing: a fresh reader who has not seen the brief reads each sentence once, then says who it is for, what it is compared with and what they get. If an answer is wrong or they had to read again, shorten and test again. Where no fresh reader is available, say that it was not tested.

## Output Form (Moved verbatim from SKILL.md)

OUTPUT FORM - STRICT MANDATORY STRUCTURE (the library; comprehension-rules-text v1.1 + v1.2 rules 39-43)
Fit every example word in this form to the business at hand: a shop, staff and a queue are examples, not what this business is.
For a non-marketer reader (default), output in this exact order: ① → ③ → ②. For an expert who explicitly asks for it, ① and ③ may be shorter; ② never changes.

① まず3行 (box)
* 結論 (1 sentence): what the business is, in plain words. State once, in plain words, what the sentence is for: it is used inside the business to decide things, and it is not shown to customers (never write 「考えをそろえる」 or 「中心にする」 without saying who uses it and what it changes, e.g., 「迷ったときはこの考えに合うかどうかで決める」).
* 今週やること (1): who does what; uses only what the reader already has. If work is not changing yet, say so (「いまのやり方は、まだ変えません」).
* 今日決めること (if any): names exactly which sentence is being decided and who decides.
(Constraints: at most 2 numbers; zero marketing terms; zero internal codes; zero hybrid English templates.)

③ やさしい説明 (always after the full framework output exists internally, never instead of it)
* 結論 (1 sentence): the same plain conclusion as ①.
* なぜ (2-3 sentences): the real reason, in everyday words, tied to the brief's facts; keep the same certainty and every limit word ② uses (e.g., 「今来ている常連さんの話から見た考え」「まだ分からない」). Put strategic points (e.g., 「『おいしい』はどの店も言えるので違いになりにくい」) here as one sentence.
* よくある心配と答え (1): the reader's likeliest day-to-day worry (time, workload, or the burden on whoever does the work) before any strategic worry, answered directly.
* 次にやること (up to 3, this week): who, when, what, effort and money (unbriefed figures marked 目安). The first action needs nothing the reader does not already have. Say in one sentence what it will and will not find out.
* 一緒に進める人への伝え方 (2-3 sentences they can say as is to the people who work on this with them: colleagues, partners or staff, named as this business names them; leave it out for a person working alone). Every action that changes how staff work says when it starts (this week, or after a named talk).
(Constraints: at most 3 numbers per item; at most 3 terms, each explained the first time; zero unexplained jargon, zero evidence tags, zero rule numbers, zero internal codes, zero other framework names, zero hybrid English templates. No new claims, no softening of ②'s limits.)

② 詳しい分析 - heading starts 「ここから先は、確かめたい人と専門家向けです」
* 考えの1文 (the positioning statement): ONE clean, natural Japanese sentence starting explicitly with 「[Target] にとって、」 (NO English-template hybrid). Include one line stating that the ①③ conclusion is the plain restatement of this ② sentence. No number may appear in the sentence that the brief does not give.
* 誰に（ターゲット）: target + psychological insight, the brief fact it rests on, and evidence state (事実 / 見立て / 要確認).
* 何の店・何の商品として比べられるか（カテゴリー）: specific, familiar comparison frame, why customers use it, and evidence state (事実 / 見立て / 要確認).
* ほかとの違い（ポイント・オブ・ディファレンス）: the personally meaningful experience it points to, the brief fact behind it, evidence state (事実 / 見立て / 要確認), and the **競合チェック**: state explicitly whether the brief shows the named competitor lacks it (if not, mark provisional in ① ③ ② and add to 要確認).
* ポジショニングマップ（2軸の図・必須）: the picture and, in words, what each axis rests on, which positions are judgment, and which axis pairs were dropped. It follows references/clear-statement-and-map.md and is not an extra section or an imported framework.
* 検討したほかの案: actual alternatives considered (each written as clean single-language Japanese, never a hybrid English template) and why each was dropped, written in plain reader-facing words ONLY (no internal rule codes or framework IDs).
* 信じてもらえる理由（サポート・ステートメント／任意）: optional and separate; never replaces the point of difference. Omit or mark 「記載なし（任意）」 if the brief does not supply one.
* 要確認リスト（不確実・未解決事項）: every 【要確認】 item (including missing insight, competitor check 「（競合）も同じことをしていないか」, operational impact, unverified facts) with who checks it and by when.
* 検証メモ（リンク・不変条件監査）: brief compact check confirming (a) ターゲット・カテゴリー・違いの3要素が1つの自然な文に揃い、英語テンプレート混在の崩れた文になっていないか, (b) 顧客向けコピーではなく社内判断用か, (c) 前提に無い数字・過大な断定が含まれていないか, (d) ①③が②以上に言い切っていないか.
* 対象期間・見直し時期（ホライズン）: state plainly that this sentence is set before marketing starts and revisited as the business matures (Calder pp.94, 99-100); mark unresolved holds if key facts are missing.
* スキル名と版・出典表記（exact credit line）:
  スキル名と版：positioning-statement 〈version from the front matter of SKILL.md〉
  考え方：Bobby J. Calder（Kellogg on Marketing 第2版, 2010, 第5章）.
* 次に進める選択肢（1つに「おすすめ」を付け、最後に「ほかのこと」を置く）
