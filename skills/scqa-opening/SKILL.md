---
name: scqa-opening
legacy_id: FW-DM-013
version: "0.1.6"
description: "Write only the opening of a document as situation, complication, question and answer, after Barbara Minto. Use when a proposal or one-page plan starts badly and the reader does not see why it matters. For the whole structure, use FW-DM-005."
---

# SCQA (導入の型)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block

- FW ID: FW-DM-013
- Framework name: SCQA (Situation, Complication, Question, Answer), the introduction structure
- Author credit: Barbara Minto, The Pyramid Principle (1987 text, chapters 2 and 4 for the introduction)
- Skill version: 0.1.6 (first compiled skill for this line, 2026-12-20)
- Master: FW-DM-013 Master v1.1 (settled 2026-12-20)
- Job of this skill: take one document a reader must decide on (a one-page plan, a proposal, an explanation) and produce only its opening: the Situation the reader accepts, the Complication that changed it, the one Question that change raises, and the Answer proposed, in the output specification of F3, followed by the reader layers of F8. The document's body (the pyramid of support) is not this skill's work.

## F2 Source pin and evidence discipline

- Pinned source: the Master above. Its layers, never merged: [A] the project-held 1987 text (Ch 2, book pp. 24-26; Ch 4, book pp. 41-67; Complication at book p. 46; the recheck rule at book p. 30) and the author's official site (M013-1 "Situation, Complication, Question Framework"; M013-2 "identifying the question in your reader's mind"); [P] named practitioner material (Warfield's SCQA guide, K13 and P013-1 to P013-3 with their locators; Monash University's teaching page; the Commonwealth Scholarship Commission's 2025 slides); [secondary] two cross-checked secondary sources (Useful Consulting Frameworks; Whyston), admitted under a library decision of 2026-12-20; [Local] local design choices.
- HOLD register (binding): H13-1 residual, the 1996 edition's edition-specific passages, locators and quote gate are STILL HOLD. Never quote or paraphrase 1996 wording, never present a 1987 locator as a 1996 locator. H13-3: contemporary prescriptions stay labelled [P] at every appearance, never attributed to Minto. H13-4: practitioner examples are illustrative; no efficacy claim is ever made.
- Minto's own name for the component is SCQ [A, official site; secondary]; the Answer follows at the top of the pyramid. The four-letter form SCQA is the form most other writers use; this skill uses it as the line's name without claiming it is Minto's book term.
- No rule, quote, number, or case may be used that is not in the Master. Evidence absent from the Master is written "not supplied", never filled in.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

=== OUTPUT SPECIFICATION BEGINS ===
## 出力仕様（FW-DM-013 SCQA 導入の型）

出力は、1つの文書・提案・説明の「導入（書き出し）」だけを作る。文書全体の組み立て（ピラミッド全体）は扱わない。書かれていない事実は作らず、分からないことは「要確認」と書く。出典の印 [A]（1987年テキスト）・[P]（現代の実務資料）・[Local]（このスキルの運用情報）を混ぜない。1996年版の言い回しやページ番号は、原文が確認できていないので使わない。

1. 範囲と出典の印：文書の件名、読み手、決めてほしいことを書く。あわせて、この導入が [A] 1987年テキストの導入の型にもとづくこと、並べ方の実務バリエーションを使う場合は [P] と記すことを書く。
2. 状況（S）：読み手がすでに知っていて認めている、安定した状態を書く。根拠（いつの、どんな事実か）を添える。読み手が認めていない主張や、まだ決まっていない解釈はここに置かない。
3. 変化（C）：その安定した状態に起きた変化を書く（何か起きた／何か起きそう／何か変わった／何か変わりそう／見つけると期待していたもの／別の見方を持つ人／選択肢が複数ある、のいずれか）。変化は「問題そのもの」ではなく、安定した状態への変化として書く。根拠を添える。
4. 問い（Q）：変化からそのまま生まれる問いを1つだけ書く。変化と関係のない話題を持ち込まない。問いが言い切れない場合は「要確認」とし、誰が決めるかを書く。
5. 答え（A）：問いへの答えを、提案として1文で書く。証拠が足りない場合は断定せず、「条件つきの提案」か「証拠待ち（保留）」とはっきり書く。答えは必ず問いの答えになっていなければならない。答えを支える根拠の並べ方は、この出力の範囲外（文書本体の仕事）として切り分ける。
6. 型の選択（F）[Local]：導入の並べ方（状況→変化→問い→答えの順、または答えを先に置く形）を、読み手と場面に合わせて選び、選んだ理由を書く。これは [Local] の運用情報であり、Minto 本人の規則ではない。並べ方を変えても事実は変えない。
7. 根拠の一覧：S・C・A に書いた事実を1つずつ挙げ、出典（与えられた事実のどこか）、いつの情報か、確かさ（確か／要確認）を書く。出典のない事実は書かない。
8. 決め方の記録：前回から変えた点、確かめ直した点、直した点、次に見ることを書く。担当が決まっていないものは「担当未定」と書く。
9. 空欄の型（次回用の雛形）：範囲［要確認］；S［要確認］；C［要確認］；Q［要確認］；A［要確認］；F［要確認］；根拠［要確認］；次の確認［要確認］；公開［根拠の確認が済むまで保留］。
10. 出典行：最後に次の1行をそのまま書く。
出典：Barbara Minto『The Pyramid Principle』（1987年テキスト）第2章・第4章の導入の型。[P] と記した部分は現代の実務資料によるもので、Minto 本人の規則ではない。
=== OUTPUT SPECIFICATION ENDS ===
FW-DM-005 is the older code for `pyramid-principle`. Use that skill for the structure of the whole document.

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

| Check | Inspect | Yes | No or unknown |
| --- | --- | --- | --- |
| 1 | Is this study confined to opening context/question/answer and named provenance? | Modern P rules distinguished from official SCQ and unread books; no DM005 expansion | repair attribution/scope and hold original-edition claim |
| 2 | Is Situation supported and accepted by this intended reader? | Evidence and audience agreement explicit; disputed inference not disguised | move disputed material to analysis/qualification or withhold |
| 3 | Does Question follow Complication and Answer resolve Question? | One identifiable focal ask and supported response | repair affected dependency; do not fill with unrelated recommendation |
| 4 | Is format suited to reader/task without changing facts? | Explicit conditional variant choice; no universal ordering claim | reassess format or use exploratory conversation |
| 5 | Are source/example/evidence limits visible with no unassessed score? | Illustrations not commercial proof; unknowns unscored | repair claim ledger and retain necessary hold |

Run these five checks before a future output. They diagnose needed repair/hold/escalation, not source approval, fidelity or comparative performance. Keep full narratives and evidence in references.

## F5 Exclusions (named)

- The full Pyramid Principle (governing thought, Key Line, grouped support, transitions through a whole document) is line 15's lane (FW-DM-005). This skill produces the opening only and never rebuilds the pyramid, never writes the document body, and never presents the opening as proof of the recommendation.
- No other framework's terms, grids, or moves: no JTBD job statements, no positioning statements, no Five Forces, no KPI trees. The elements stay S, C, Q, A in the Master's own terms and order, plus F as [Local] metadata.
- No 1996-edition content of any kind (H13-1 residual HOLD): no wording, no locators, no "Minto says" claims beyond the held 1987 passages and the official-site fragments pinned in F2.
- No contemporary prescription without its [P] label: answer-first routing, SCR, SCQ variants and urgency framings are practitioner material, never Minto rules.
- No measured outcome, success case, or efficacy claim (H13-4): practitioner examples are illustrations, not evidence.
- No facts, numbers, or cases beyond the case facts supplied for the run and the Master's own record.

## F6 No additions rule

The skill produces only the output in F3, wrapped in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework's own output. The Answer's supporting argument is the document body's work and is explicitly cut off at the F3 boundary, not smuggled in.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

For this line the live classes are D5, D6, D9, D10, D11, D12, D15, D17, D19, D20, D21, plus this line's own named critical error, source/variant blend (a [P] or [secondary] rule presented as Minto's, or a 1987 locator presented as 1996), which is checked under D8/D19 on every output. The full list is checked regardless (full sweep rule).

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15 （結論 / なぜ / 次にやること / スタッフへの伝え方）, plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③. Actions follow the Master's section 16: who, when, what, effort and money; the first action uses only what the reader already has; what is not in the evidence is marked.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's fidelity pack runs against this skill unchanged. The pack itself is not copied into this skill. Planted errors are the reviewer's material, never the builder's.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels (except the provenance marks the F3 specification itself prescribes inside ②), and builder commentary never appear in reader-facing output. The provenance marks [A], [P], [secondary] and [Local] appear only where the F3 specification or this skill's rules place them, inside ② or in builder-facing fields.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Custody floor for this first build: the candidate's Part 13 + 13.1 extract, 7,547 bytes; this skill carries that extract's substance in full (procedure, inputs and branches, output discipline, contrastive pair, self-check) and exceeds the floor.

## Procedure (how the skill runs)

1. Fix the scope: the document's subject; the reader; what the reader must decide; the source variant in use ([A] 1987 pattern; any [P] routing named as such).
2. Write the Situation from facts this reader already accepts; move any disputed assertion out of the baseline and mark it (Master E5, check 2).
3. Name the Complication: the alteration to that stable situation, of one of the Exhibit 12 kinds (1987 book p. 46), supported and decision-relevant; a causal reading of the change stays a labelled candidate.
4. Derive the Question and recheck it (1987 book p. 30): the Complication must immediately raise the Question written down; if it does not, change the Question to the one it does raise, or rethink the Complication. If no single question can be stated, mark Q 要確認 with who decides, and do not invent one.
5. Draft the Answer as a proposal in one sentence that resolves the Question; if the evidence is short, label it a conditional proposal or an evidence hold. Do not build the supporting argument; that is the document body's work.
6. Choose the format F for this reader and task, state the reason, and keep the facts unchanged across the choice.
7. Write the claim ledger (every fact in S, C and A, with its source in the case facts and its certainty) and the decision trail (changed / rechecked / fixed / next observation; owner or 担当未定）.
8. Assemble the output in the F3 order, then the reader layers of F8, then run the F4 self-check in full and the F9 gate. Record the gate result with the build.

## Elements (summary; the Master's section 3 is the record)

S Situation: the accepted stable state [A 1987, book pp. 24-26; P013-1 gloss "shared ground, not analysis" [P]]. C Complication: an alteration to a stable situation, rather than a problem per se [A 1987, book p. 46]. Q Question: the one question the Complication immediately raises [A 1987, book pp. 25, 30]. A Answer: the proposed response that resolves Q, held separately from its supporting argument [A 1987 pattern; bounded interpretation [I] with Monash [P]]. F Format choice: [Local] metadata, never a Minto rule.

## Contrastive pair (from the candidate's Part 13.1; study material only, never test material)

A fictional two-site brief asks about Site South. The input gives Site North's stable baseline and Site South's new disruption, but no corresponding South baseline. Correct application: keep the two sites' facts separate; obtain or mark the South baseline unknown before framing its change. Plausible incorrect application: use North's baseline as South's shared context and imply that the disruption changed that same population. Rule: E1 context alignment and E5 source scope fail; the incorrect opening manufactures continuity across different sites.

## Changelog

- v0.1.0 (2026-12-20): first compiled skill for FW-DM-013, built from Master v1.0 (settled 2026-12-20) in the settlement run. F3 is the Master's section 2 output specification carried verbatim; F4 is the Master's section 13.1 self-check carried in full. The candidate's Part 13 runtime spec is compiled here for the first time; no SKILL.md existed before. Gate 1 character comparison: run at build (recorded with the build). Fidelity run: NOT RUN. Reader test: NOT RUN.
- v0.1.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.
---

## Version note (2026-12-27)
- v0.1.2 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-DM-013` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** SCQA (the opening) / SCQA（導入の型）
- **Subject:** Deciding
- **Core question:** What are the first four lines that keep people reading?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a line that runs level, breaks, hangs open at a question mark and rises again with the answer

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Master Section 14 Fidelity Test Pack
NOT HELD: Master Section 14 fidelity test pack is not held in the accessible Drive/repo sources for `FW-DM-013`. Settling source: FW-DM-013 | SCQA | Master v1.0 (settled) 2026-12-20. Never reconstruct missing test items; hold Section 14 certification open until the settling source is supplied.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`AQ8c`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`AQ8d`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.4 (2026-12-28): Astra batch 1 class fix applied: Item 3 (Sec 14 NOT HELD note); Item 4 (design tokens + AQ8d + aid_design_standards v1.2).
- v0.1.5 (2026-12-28): AQ8c one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 AQ8c values, with their roles. No other change.
