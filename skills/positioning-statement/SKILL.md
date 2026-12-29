---
name: positioning-statement
legacy_id: positioning-statement
description: "Write a brand positioning statement (ポジショニング・ステートメント, 店の考えの1文) the way Bobby J. Calder sets it out in Kellogg on Marketing (2nd ed., Wiley 2010, ch.5) - one sentence, three parts (target with a real insight, the category customers compare with, a meaningful point of difference), written for the team, not for customers. Use when someone asks for a positioning statement, \"what are we, in one sentence\", 店のコンセプトを1文で, or to check or rewrite one. Output follows the library: ① まず3行, ③ やさしい説明, then ② 詳しい分析. Version 1.5.0 (2026-12-19; full sweep across D1–D21 and F1–F12: verbatim Master v1.0 §2 output specification added, seasonal-capacity POD collapse banned [D4], rejected-alternative tag leakage blocked [D21], D1/D2/D3/D5/D6/D20 locked, duplicate 1.4.0 changelog entries merged)."
metadata:
  version: "1.5.9"
version: "1.5.4"
---

# Positioning Statement (Calder 2010)

name: fw-pos-003-positioning-statement
description: Write a brand positioning statement (ポジショニング・ステートメント, 店の考えの1文) the way Bobby J. Calder sets it out in Kellogg on Marketing (2nd ed., Wiley 2010, ch.5) - one sentence, three parts (target with a real insight, the category customers compare with, a meaningful point of difference), written for the team, not for customers. Use when someone asks for a positioning statement, "what are we, in one sentence", 店のコンセプトを1文で, or to check or rewrite one. Output follows the library: ① まず3行, ③ やさしい説明, then ② 詳しい分析. Version 1.5.0 (2026-12-19; full sweep across D1–D21 and F1–F12: verbatim Master v1.0 §2 output specification added, seasonal-capacity POD collapse banned [D4], rejected-alternative tag leakage blocked [D21], D1/D2/D3/D5/D6/D20 locked, duplicate 1.4.0 changelog entries merged).
version: "1.5.8"
master_doc: positioning-statement | Positioning Statement (Calder 2010) | Framework Study Master v1.0 (template v1.3 + v1.4 §16–17), 2026-12-19
positioning-statement Positioning Statement (the library)

Header Block (F1/F2)
* FW ID: positioning-statement
* Framework name: Positioning Statement (Calder 2010)
* Author credit (exact): Bobby J. Calder, "Writing a Brand Positioning Statement and Translating It into Brand Design," chapter 5 in Alice M. Tybout and Bobby J. Calder (eds.), Kellogg on Marketing, 2nd ed., Hoboken, NJ: John Wiley & Sons, 2010, pp.92–111. DOI 10.1002/9781119199892.ch5.
* Skill version: 1.5.4 (2026-12-19)
* Master version: Framework Study Master v1.0 (template v1.3 + v1.4 §16–17), 2026-12-19
* Evidence labels: [A] the pinned source says it (page given) · [C] the author's own worked case · [I] my interpretation · [Local] our own design choice, not Calder's. Absent evidence is written "not supplied", never filled in.

Job (rule 27, read first)
Articulate, in one sentence written for (not to) the target customer, the meaning the brand is meant to have: who it is for, what familiar category it belongs to, and how it differs in a way that matters to that person, so the whole team works from one concept before any marketing or design starts. This is an articulation and alignment job.
* Not market selection, demand validation or a marketing plan (audience size, media and budget stay out of the sentence, Calder p.96).
* Not a tagline or ad copy: the sentence is "written for (but not meant to be read by) targeted consumers" (p.93; "the targeted consumer will not ever read the positioning statement directly", p.95).
* Not finding the difference from scratch. If the brief gives no fact about what customers value or what competitors offer, say so and route to points-of-parity/difference work or customer work (JTBD) first; you may still draft a provisional sentence, marked provisional.
* Brand design translation (Calder pp.102-110) is not in this version; hand off in one line if asked.

MASTER OUTPUT SPECIFICATION - VERBATIM (Master v1.0 §2 Finished output; copied word for word, never paraphrased, summarized, or shortened)
[Local] Minimum fields: (1) the statement, one sentence; (2) target with its psychological insight; (3) category and why customers would use it as the comparison frame; (4) point of difference and the real experience it points to; (5) alternatives considered and why the chosen one won; (6) optional support statement, labelled optional; (7) 要確認 list. Allowed unknowns: market size, media, price, support statement. Field dependencies: target ⇄ point of difference ⇄ category are set together (p.98).
[C] Compact filled excerpt from the author's documented application (p.96): "To wealthy individuals and business leaders who can afford an expensive automobile but have a sense of responsibility to others, this brand is a luxury automobile that shows you care about society in a way that others will respect." Target = wealthy people who have prospered and want to show they care for others (p.96); category = "luxury cars", further "things that show a person cares about society" (p.97); point of difference = shows you care about society "in a way that others will respect" (p.97).
[Local] Outcome metrics: Calder reports none for this example. Predicted metric, observed metric, comparator and window: not supplied. No outcome is claimed.

MANDATORY OUTPUT RULES (rebuild v1.5.0, strictly enforcing Master v1.0 & full sweep D1–D21)
- MANDATORY STRUCTURE & ORDER RULE (D5): The Master's output specification is a STRICT, MANDATORY STRUCTURE. Every output MUST appear in this exact order: ① まず3行 → ③ やさしい説明 → ② 詳しい分析. No technical, analytical, or jargon-heavy body may precede ① and ③. Every required section, exact field name, audit, and evidence state specified below must be present.
- SYNTACTIC TARGET PLACEMENT RULE (F2/F3 / D2 - preserves C13 pass): The positioning sentence MUST start explicitly with 「[Target] にとって、」 ("To [Target],"). The target MUST be the grammatically independent first element of the sentence. NEVER embed the target as a subject within a relative clause (e.g., Do NOT write 「子供を送る親が時間を潰せるパン屋」 or "a facility where [Target] can..."). All three components (target, category, POD) must be clearly identifiable in one language.
- ONE-LANGUAGE, ONE-SENTENCE RULE FOR STATEMENT AND DIAGNOSIS (F1/F2 / D1 - preserves C14 pass):
  * The positioning statement MUST be ONE clean, natural Japanese sentence (if the prompt is in Japanese) or ONE clean, natural English sentence (if the prompt is in English).
  * STRICTLY FORBIDDEN: Hybrid English-template sentences mixing English scaffolding ("To...", "our brand is the...", "that...") with Japanese fill-ins (e.g., 「To [Target] our brand is the パン屋 that ほっと一息つける」), broken syntax, or multi-sentence splits.
  * This rule applies equally to **the diagnosis, alternative drafts, component breakdowns, and analysis in ②** - NEVER write the diagnosis or evaluation in a broken English-template hybrid. Every sentence in the statement, diagnosis, and analysis must be clean, grammatical, single-language prose.
- SPECIFIC CATEGORY RULE (F6 / D3 - preserves C15 pass): The category must be a specific, familiar frame of reference that customers actually use to compare in reality (literal or evocative). It must NOT be a generic placeholder like 「いつもの内科クリニック」 or a bare industry code.
- MEANINGFUL POD RULE (F7/F8 / D4 - kills C15 seasonal-capacity collapse): The point of difference must distinguish the brand within that category and be framed as a personally meaningful experience rooted in customer reality. It must NOT be framed as a temporary convenience such as seasonal capacity, open appointment slots, calendar availability, or scheduling convenience (e.g., 「秋以外は空き枠がある」「今なら予約が取りやすい」), nor as a feature list or vague praise (no "high quality", "reliable", "great service", 「品質が良い」, 「接客が良い」, 「おいしい」 alone). Temporary capacity or seasonal slots may be mentioned only as operational context or in the next-step plan, NEVER as the point of difference.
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
- CREDIT RULE (D7/D8): Credit Bobby J. Calder exactly as prescribed, and state that he did not endorse this skill. Citations require short verbatim FOUND quotes and printed page numbers; no invented labels not in the source.
- CLOSING RULE: End with 2-3 next-step choices, one marked recommended, plus 「ほかのこと」.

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

STEPS FOR EXECUTION (THE INTERNAL SELF-CHECK GATE)
You MUST execute this exact sequence silently before producing the final visible output. Never print the internal check process.
1. [Fact Listing] List all brief facts: who buys, what they say or do, what they compare with, what the brand delivers, and what named competitors do or lack. Mark anything absent as unknown.
2. [Drafting Alternatives] Draft 2-3 alternative statements (Calder pp.94, 98), moving back and forth across target + insight, category, and point of difference simultaneously. Write each alternative as ONE clean, natural Japanese sentence (no English-template hybrid). Note the brief fact behind each difference.
3. [Selection & Rejection] Drop any alternative resting on vague words (p.95), generic categories, temporary capacity / scheduling conveniences, broken hybrid syntax, or no brief fact. State why in plain reader-facing language ONLY - NEVER use internal rule codes or system IDs. Choose one statement.
4. [Drafting the Output] Write a complete internal draft strictly following the Mandatory Output Structure in exact order: ① まず3行 → ③ やさしい説明 → ② 詳しい分析, including all required audits, per-field evidence states, 要確認 items, credit line, and closing choices. Add a support statement only if the brief offers one, labelled optional.
5. [Explicit Item-by-Item Self-Check Gate] Check the draft against EVERY fatal and checklist item one by one:
   - GATE 1 (Order & Structure - D5/D10/D12): Are ① まず3行 and ③ やさしい説明 strictly placed BEFORE ② 詳しい分析? Are all required fields and audits present in exact prescribed order with no custom grid or extra sections?
   - GATE 2 (F1 One Sentence, One Language - D1): Is the positioning statement exactly ONE clean, natural Japanese sentence? Are the diagnosis, alternatives, and component breakdowns ALSO written in clean, natural single-language Japanese with ZERO hybrid English-template scaffolding ("To...", "our brand is the...", "that...")?
   - GATE 3 (F2/F3 Target Placement - D2): Does the sentence explicitly start with 「[Target] にとって、」? Is the target the clearly identifiable FIRST independent element, NOT embedded inside a relative clause?
   - GATE 4 (F4/F5 Target Content): Does the target carry a psychological insight (or mark it 要確認)? Is it free of audience size, market attractiveness, and media?
   - GATE 5 (F6 Category - D3): Is the category a specific, familiar frame of reference that customers actually compare with in reality, NOT a generic placeholder?
   - GATE 6 (F7/F8 Point of Difference - D4): Does it distinguish within that category and point to a real, personally meaningful experience? Is it free of vague words ("high quality", "reliable", "great service", 「おいしい」 alone) and NOT a temporary seasonal capacity or scheduling convenience?
   - GATE 7 (F9 Internal Use): Is it written for the team (not as consumer copy/tagline), and does ① state once that it is used inside the business and not shown to customers?
   - GATE 8 (F10/F11 Alternatives & Simultaneous Set): Are 2-3 alternatives shown with plain-language rejection reasons, considering all three parts together?
   - GATE 9 (F12/F13 Support & Personality - D18): Are support statement and personality kept optional/separate and never replacing the category or point of difference?
   - GATE 10 (A1/R7 No Invented Facts & Overclaims - D19): Does every factual claim in the target insight, category framing, and POD rest on a brief fact or appear on the 要確認 list as 見立て/provisional? Zero unbriefed numbers, zero unnamed services, zero overclaims (「何もしなくても」「必ず」「いつでも」「誰よりも」)?
   - GATE 11 (R8 Competitor Check - D11): Is it stated whether the brief shows the named competitor lacks the POD? If not shown, is 「（競合）も同じことをしていないか」 on 要確認 and marked provisional in ① ③ ②?
   - GATE 12 (A2/R9 Layer Parity - D17): Do ① and ③ say nothing more, or more surely, than ②, preserving every limit word (「一部の」「常連さんの話では」「まだ分からない」)?
   - GATE 13 (No Excluded Frameworks / Jargon - D6/D9): Zero imported frameworks (Push/Pull/Holding back, Source of business, Switch/Four Forces, Tybout/Sternthal 4-part, Moore)? Zero unexplained marketing/English jargon in ① and ③?
   - GATE 14 (No Internal Tag Leaks - D21): Zero leaked internal tags, system codes, or rule names (positioning-statement, positioning-statement, F1–F14, A1–A3, R1–R12, D1–D21, ルール5, ライブラリルールA1) in reader-facing text or rejection reasons?
   - GATE 15 (Comprehension & Actionability): ① ≤2 numbers; ③ ≤3 numbers per item; who/when/what/effort/money given with unbriefed estimates marked 目安; staff change timing stated; every 【要確認】 names who checks it and by when?
   - GATE 16 (Steady Quality - D15/D20): If handling multiple cases, are sentence craftsmanship, explicit 「[Target] にとって、」 syntax, and confidence levels uniform across every case?
   - GATE 17 (Credit & Closing - D7/D8): Is the exact prescribed credit line present, stating Calder did not endorse this skill, plus skill name/version and 2-3 next-step choices (one recommended) + 「ほかのこと」?
6. [Rewrite & Re-verify] If ANY gate item fails, explicitly identify the failure internally, rewrite the failing part of the draft, and repeat Step 5 from the start until all 17 gates pass cleanly.
7. [Final Output] Only after all 17 gates pass, output the final validated response strictly in the Output Form below. Ask at most one question, at the end, only if the answer would change the chosen statement.

OUTPUT FORM - STRICT MANDATORY STRUCTURE (the library; comprehension-rules-text v1.1 + v1.2 rules 39-43)
For a non-marketer reader (default), output in this exact order: ① → ③ → ②. For an expert who explicitly asks for it, ① and ③ may be shorter; ② never changes.

① まず3行 (box)
* 結論 (1 sentence): what the business is, in plain words. State once, in plain words, what the sentence is for: it is used inside the business to decide things, and it is not shown to customers (never write 「考えをそろえる」 or 「中心にする」 without saying who uses it and what it changes, e.g., 「迷ったときはこの考えに合うかどうかで決める」).
* 今週やること (1): who does what; uses only what the reader already has. If work is not changing yet, say so (「お店のやり方は、まだ変えません」).
* 今日決めること (if any): names exactly which sentence is being decided and who decides.
(Constraints: at most 2 numbers; zero marketing terms; zero internal codes; zero hybrid English templates.)

③ やさしい説明 (always after the full framework output exists internally, never instead of it)
* 結論 (1 sentence): the same plain conclusion as ①.
* なぜ (2-3 sentences): the real reason, in everyday words, tied to the brief's facts; keep the same certainty and every limit word ② uses (e.g., 「今来ている常連さんの話から見た考え」「まだ分からない」). Put strategic points (e.g., 「『おいしい』はどの店も言えるので違いになりにくい」) here as one sentence.
* よくある心配と答え (1): the reader's likeliest day-to-day worry (time, queue, staff burden) before any strategic worry, answered directly.
* 次にやること (up to 3, this week): who, when, what, effort and money (unbriefed figures marked 目安). The first action needs nothing the reader does not already have. Say in one sentence what it will and will not find out.
* スタッフへの伝え方 (2-3 sentences they can say as is). Every action that changes how staff work says when it starts (this week, or after a named talk).
(Constraints: at most 3 numbers per item; at most 3 terms, each explained the first time; zero unexplained jargon, zero evidence tags, zero rule numbers, zero internal codes, zero other framework names, zero hybrid English templates. No new claims, no softening of ②'s limits.)

② 詳しい分析 - heading starts 「ここから先は、確かめたい人と専門家向けです」
* 考えの1文 (the positioning statement): ONE clean, natural Japanese sentence starting explicitly with 「[Target] にとって、」 (NO English-template hybrid). Include one line stating that the ①③ conclusion is the plain restatement of this ② sentence. No number may appear in the sentence that the brief does not give.
* 誰に（ターゲット）: target + psychological insight, the brief fact it rests on, and evidence state (事実 / 見立て / 要確認).
* 何の店・何の商品として比べられるか（カテゴリー）: specific, familiar comparison frame, why customers use it, and evidence state (事実 / 見立て / 要確認).
* ほかとの違い（ポイント・オブ・ディファレンス）: the personally meaningful experience it points to, the brief fact behind it, evidence state (事実 / 見立て / 要確認), and the **競合チェック**: state explicitly whether the brief shows the named competitor lacks it (if not, mark provisional in ① ③ ② and add to 要確認).
* 検討したほかの案: 2-3 alternatives considered (each written as clean single-language Japanese, never a hybrid English template) and why each was dropped, written in plain reader-facing words ONLY (no internal rule codes or framework IDs).
* 信じてもらえる理由（サポート・ステートメント／任意）: optional and separate; never replaces the point of difference. Omit or mark 「記載なし（任意）」 if the brief does not supply one.
* 要確認リスト（不確実・未解決事項）: every 【要確認】 item (including missing insight, competitor check 「（競合）も同じことをしていないか」, operational impact, unverified facts) with who checks it and by when.
* 検証メモ（リンク・不変条件監査）: brief compact check confirming (a) ターゲット・カテゴリー・違いの3要素が1つの自然な文に揃い、英語テンプレート混在の崩れた文になっていないか, (b) 顧客向けコピーではなく社内判断用か, (c) 前提に無い数字・過大な断定が含まれていないか, (d) ①③が②以上に言い切っていないか.
* 対象期間・見直し時期（ホライズン）: state plainly that this sentence is set before marketing starts and revisited as the business matures (Calder pp.94, 99-100); mark unresolved holds if key facts are missing.
* スキル名と版・出典表記（exact credit line）:
  スキル名と版：fw-pos-003-positioning-statement 1.5.0
  考え方：Bobby J. Calder（Kellogg on Marketing 第2版, 2010, 第5章）. このスキルはCalder氏の公認ではありません。
* 次に進める選択肢（2-3個、1つに「おすすめ」を付け、最後に「ほかのこと」を置く）

Credit: method by Bobby J. Calder (Kellogg School of Management), "Writing a Brand Positioning Statement and Translating It into Brand Design". This skill is a library working build, not the author's tool. Load references/calder-2010-rules.md before the first answer; it holds every author rule with its page.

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
* Plain-explanation check (the library): a reviewer who has not seen ② reads only ① and ③ as a small shop owner with no marketing background and answers: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match the full framework output (②)? All three must pass.
* Comprehension: ① ≤2 numbers; ③ ≤3 per item; terms explained; same action in ① and ③; nothing in ① ③ that is not in ②.

Added after the first reader test (2026-12-19, nothing above changed)
* R1. In ①, say once, in plain words, what the sentence is for: it is used inside the business to decide things, and it is not shown to customers. Never write 「考えをそろえる」 or 「中心にする」 without saying who uses it and what it changes (for example 「迷ったときはこの考えに合うかどうかで決める」).
* R2. 今日決めること names exactly which sentence is being decided and who decides.
* R3. Every action that changes how staff work says when it starts (this week, or after a named talk). If the work is not changing yet, say so in ① (「お店のやり方は、まだ変えません」).
* R4. Every 【要確認】 says who checks it and by when.
* R5. Pick the worry for よくある心配と答え from the reader's day-to-day work (time, queue, staff burden) before a strategic worry; put the strategic point (for example 「おいしい」は違いになりにくい) as one sentence in なぜ.
* R6. ② gives one line saying the ①③ conclusion is the plain restatement of the ② sentence. No number may appear in the sentence that the brief does not give (A1).

Added after the source-fidelity review (2026-12-19, nothing above changed)
* R7. A1 covers the whole sentence, not only the difference: the target's insight, the category framing and the difference each rest on a brief fact, or are written as a guess (見立て) and put on the 要確認 list. No words that promise more than the brief shows (「何もしなくても」「必ず」「いつでも」「誰よりも」), and no service the brief does not name.
* R8. Competitor check for the chosen difference (Calder p.97: different from others in the same category): say whether the brief shows the named competitor lacks it. If the brief does not say, put 「（競合）も同じことをしていないか」 on 要確認 and keep the difference marked provisional in ① ② ③.
* R9. ③ keeps every limit word ② uses (「一部の」「常連さんの話では」「まだ分からない」). If ② marks something 推論 or 要確認, ③ may not state it as settled.
* R10. Time, effort and money figures that the brief does not give are marked 目安 (estimate).
* R11. ② ends with one line: スキル名と版 (fw-pos-003-positioning-statement 1.5.0) and the credit line.
* R12. ① says once that the sentence is used inside the business and is not shown to customers (R1), so it never ends up on a label or poster as copy.

=================== references/calder-2010-rules.md ===================
Calder (2010) - author rules for positioning-statement, with pages
Source: Bobby J. Calder, "Writing a Brand Positioning Statement and Translating It into Brand Design," ch.5 in A. M. Tybout & B. J. Calder (eds.), Kellogg on Marketing, 2nd ed., Wiley, 2010, pp.92-111. Read by the library team on 2026-12-19 in the Wiley-permitted Google Books preview (pp.92-101, 108-110). Pages 102-107 and 111 were not reread; nothing here comes from them. Quotes are short and exact. Paraphrases are not in quote marks.

Why it exists
* "Meaning is the stuff of brands." (p.92)
* Branding is "the difficult (but actually very straightforward) process of making a product meaningful. To do this, we must express the brand meaning in words." (p.93)
* "the defining litmus test of branding is a product for which a strong positioning statement has been articulated before the marketing effort begins." (p.94)
* "the well-articulated brand positioning statement is critical to clarifying brand meaning for marketers and consumers alike." (p.109)

Form
* "a short, one-sentence description of the meaning of the brand using a simple three-part format. The sentence is written for (but not meant to be read by) targeted consumers." (p.93)
* Template: "To 〈target consumer〉 our brand is the 〈category〉 that 〈point-of-difference〉." (p.93)
* "The concept is expressed as a single sentence to ensure clarity and focus." "We cannot bury the idea. We cannot equivocate." (p.94)
* Keep the concept at the centre of the brief, "no matter how much additional information we add to the brand brief." (p.94)

Alternatives and wording
* "we should thus explore the space of alternative positioning statements." (p.94)
* Wording matters; each wording "taps into a somewhat different experience" (p.95).
* Weak statements use "vague language or meaningless words, such as 'high quality,' 'reliable,' or 'great service.'" (p.95)
* "the test of a positioning statement is that it must point to a real experience that consumers will find personally meaningful." (p.95)

The three parts
* Three components: "the target, the category, and the point of difference." (p.95)
* Target: "a description of who the consumer is. Think of it as 'to whom' the statement is addressed." (p.95) Audience size, market attractiveness and media: "we do not need to burden the brand positioning statement with this information." (p.96) Best "not only demographically but also with some psychological insight." (p.96)
* Category: "the core component of the concept"; it "provides a frame of reference that consumers can use to position the product in their minds." (p.97) It "can be literal (a luxury car) but can go beyond this to be much more creative and evocative." (p.97)
* Point of difference: "necessary to complete a fully realized concept." "Once we know what a product is similar to (category), then we need to understand what it is different from (point of difference)." (p.97) A strong one "makes it harder to copy." (p.97)
* Together: "all three components (target, category, and point of difference) should be considered simultaneously." "It is important to go back and forth between the components." (p.98)

Strength
* "Even a weak concept can be useful in branding a product if the concept is clearly articulated." (p.98)
* Engagement: "the extent to which consumers see the product as relevant to a larger, more encompassing experience" ; "the hallmark of strong brand positioning statements." (p.98)
* Deeper engagement "does not necessarily narrow" a brand (p.100).

Support and personality
* A "support statement that gives a reason to believe in the concept" often accompanies it; "While not logically necessary", it can round out the statement (p.101).
* Personality is "a useful adjunct… but it cannot replace the need for a strong concept articulated in terms of categorization and point of difference." (p.101)
* A sentence "cannot entirely do justice to a brand"; brand stories can deepen meaning (p.101).

Inside the organisation
* The final brand design "must be consumer-focused, but it should be acceptable to internal constituencies"; it needs "dialogue among members of different internal groups" (p.108).
* Best approached "as part of a consumer-focused, design-based process negotiated through internal dialogue." (p.109)

Constructed teaching pair (the library; not the author's; never a test item)
Brief: a used bookstore near a university; students sell textbooks back at term end; the owner keeps a shelf of staff notes on which books helped in which course; the chain store online is cheaper for new books.
* Good: "To students who feel lost choosing books for a new course, this shop is the used bookstore where seniors' notes tell you which books actually helped." (target + insight, category, a real experience tied to the notes shelf)
* Weak: "To students, this shop is the bookstore with great prices and friendly service." (vague words, no fact, p.95)

=================== CHANGELOG.md ===================
Changelog - fw-pos-003-positioning-statement
1.5.0 - 2026-12-19
* Full sweep across D1–D21 and F1–F12 against Framework Study Master v1.0.
* Copied Master v1.0 §2 Finished output specification word for word into the skill under MASTER OUTPUT SPECIFICATION - VERBATIM (no paraphrase, no shortening).
* Added formal Header Block (FW ID, framework name, exact author credit, skill version, Master version, evidence labels).
* Strengthened Meaningful POD rule (D4) to explicitly forbid framing temporary seasonal capacity, open slots, or calendar availability as the point of difference (fixes C15 seasonal-capacity collapse).
* Reinforced zero internal tag leaks (D21) specifically in rejected-alternative reasons and all reader-facing prose.
* Verified D1/D2/D3/D5/D6/D20 rules remain locked across statement, diagnosis, alternatives, and all three reader layers.
* Merged the two duplicate 1.4.0 changelog entries into a single entry.
1.4.0 - 2026-12-19
* Fixed C14 deviation: extended the one-language, one-sentence rule to prohibit broken hybrid English-template sentences not only in the positioning statement itself, but also across the diagnosis, alternative drafts, component breakdowns, and analysis in ②.
* Preserved C13 pass conditions (explicit 「[Target] にとって、」 syntax, steady craftsmanship and confidence across cases) and C15 pass conditions (specific familiar category F6, personally meaningful POD F8).
* Made Master v1.0 output specification a strict, mandatory structure (① → ③ → ②) with all required fields, per-field evidence states (事実 / 見立て / 要確認), competitor check, link/invariant audits (検証メモ), horizon/UNRESOLVED hold, exact credit line, and 2-3 closing choices + 「ほかのこと」.
* Explicitly named excluded frameworks and language as forbidden (Tybout/Sternthal 4-part template, Moore's template, Push/Pull/Holding back, Source of business, Switch/Four Forces, unexplained jargon in ①/③, internal rule code leaks).
* Expanded the internal self-check gate to 17 explicit fatal/checklist items covering every Master F/A/R rule and deviation class, requiring rewrite and re-verification before final output.
* Kept all prior v1.3.0, v1.2.0, and v1.1.0 rules, author quotes, R1–R12, and references intact.
1.3.0 - 2026-12-19
* Integrated explicit internal self-check gate directly into execution steps to enforce rewriting upon failure before final output.
* Transformed Output specification from description into a STRICT MANDATORY STRUCTURE (① → ③ → ② sequence enforced).
* Fixed external model deviation (F2): Mandated strict syntactic target placement. Statement MUST explicitly start with "[Target] にとって" and target must NOT be embedded within a relative clause.
* Fixed Steady Deviation: Enforced uniform sentence craftsmanship, F2/F3 formatting, and confidence levels across multiple cases to eliminate noticeably weaker outputs.
* Fixed Tag Leak Deviation: Enforced total ban on internal tags, rule names (positioning-statement, ルール5, ライブラリルールA1), or framework IDs in the output text and rejection explanations.
* Strengthened F6 (Specific Category) and F8 (Personally Meaningful POD) enforcement.
1.2.0 - 2026-12-19
* Added internal self-check gate to enforce zero-deviation execution.
* Fixed model deviation: Positioning sentence must be a natural, single-language Japanese sentence. Unnatural English-template hybrids are explicitly forbidden.
* Fixed model deviation: Enforced that Category must be a specific, real-world comparison frame (not generic).
* Fixed model deviation: Enforced that Point of Difference must be a personally meaningful experience (not a scheduling convenience).
* Hardened MANDATORY OUTPUT RULES to list all deviation classes as strictly forbidden, and enforce the Plain block 3-line summary as FIRST.
1.1.0 - 2026-12-19
* First build, from positioning-statement Framework Study Master v1.0 (template v1.3 named by the owner, plus v1.4 sections 16-17).
* Source: Calder 2010 ch.5, read directly in the Wiley-permitted preview (pp.92-101, 108-110). Clears the 2026-12-15 source hold.
* The library output: ① まず3行, ③ やさしい説明 (結論 / なぜ / よくある心配と答え / 次にやること / スタッフへの伝え方), ② 詳しい分析. Plain-explanation review check included.
* Not in this version: Calder's brand-design translation (pp.102-110).
---

## Version note (2026-12-27)
- v1.5.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and added the PNG image terminal gate (superseded by UX-LIB-01 Dual-Mode Output) (historically enforced PNG terminal gate; superseded by UX-LIB-01 Dual-Mode Output); added terminal PNG gate check to self-check.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Positioning Statement (Calder 2010)** (`positioning-statement`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Write a brand positioning statement (ポジショニング・ステートメント, 店の考えの1文) the way Bobby J. Calder sets it out in Kellogg on Marketing (2nd ed., Wiley 2010, ch.5) - one sentence, three...):

1. **Verified customer-voice and win-loss evidence**: Primary customer interviews, win-loss notes, or switch interviews documenting why buyers chose, rejected, or replaced the offer (dated within 6 months).
2. **Named competitive alternatives list**: Evidence-backed inventory of the actual alternatives buyers consider, including non-consumption and DIY workarounds (dated within 90 days).
3. **Substantiated capability and proof points**: Verified product/service attributes, operational metrics, or third-party proof that back any claimed point of difference (dated within 6 months).
4. **Target segment and category frame definition**: Confirmed target buyer profile, category entry context, and current brand perception baseline (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer win-loss or switch interviews, buyer-validated competitive alternatives audit, and internal proof-point verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `positioning-statement` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v1.5.6 (2026-12-28): Batch 1 class fix applied: Item 4 (design tokens + Sheet Legibility Gate + aid_design_standards v1.2).
- v1.5.7 (2026-12-28): structural-grey one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 structural-grey values, with their roles. No other change.

## Version note (2026-12-28)
- v1.5.8 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
