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

Mandatory output rules are in [references/rules.md](references/rules.md), under "Mandatory output rules (continued from SKILL.md)". Read them before drafting.

Deviation classes D1 to D21 are in [references/rules.md](references/rules.md), under "Deviation classes (continued from SKILL.md)". Read them before drafting.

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

Author rules, library additions, the review check, and later additions are in [references/rules.md](references/rules.md), under "Author rules and later additions (continued from SKILL.md)". The embedded Calder reference is in [references/background.md](references/background.md). The embedded changelog is in [references/HISTORY.md](references/HISTORY.md).

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: Mandatory output rules (continued from SKILL.md); Deviation classes (continued from SKILL.md); Author rules and later additions (continued from SKILL.md); Required Evidence Inputs; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override); Design Specification (Self-Contained; Certification Gate).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Version note (2026-12-28).
- [references/background.md](references/background.md): read when you need the source rules. It holds: the Calder (2010) author rules that were embedded in SKILL.md.
