---
name: strategic-decision-check
version: "0.1.5"
description: "Check one decision on six elements just before committing, after Spetzler, Winter and Meyer, and name the weakest. Use when a decision is almost made. To build a decision from the start, use strategic-decision-check."
---

# Strategic Decision Check (Decision Quality)

## F1 Header block
Canonical slug: strategic-decision-check | Framework: Strategic Decision Check, built on Decision Quality (DQ), the six-requirement check of a decision before commitment | Author credit: Carl Spetzler, Hannah Winter and Jennifer Meyer, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.5 | Master: strategic-decision-check Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: held primary in part, Carl Spetzler, Hannah Winter and Jennifer Meyer, Decision Quality: Value Creation from Better Business Decisions (Wiley, 2016), the openings of Chapters 1 and 2 read first hand on the publisher platform; cross-checks labelled [P] from the Society of Decision Professionals Europe page, the Umbrex DQ Chain summary, and the Breakout Growth DQ practice paper. No element of this skill rests on an unread chapter, and no page number is claimed. The mapping of the catalogue name Strategic Decision Check to Decision Quality is recorded in the lane's source-gate-v2.md.
Scope statement, on the skill's face: this skill produces only the Master's own output, a pre-commitment quality check of one named decision, specified at F3. It checks the decision's frame, alternatives, information, values and trade-offs, reasoning, and commitment to action, names the weakest element, and sets the overall verdict by it. It does not make the decision, does not choose among the alternatives, does not judge the decision by its outcome, and does not promise any result. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the checks, material gathering, and decider statements the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Carl Spetzler, Hannah Winter and Jennifer Meyer, Decision Quality: Value Creation from Better Business Decisions, Wiley, 2016, ISBN 9781119144670; text layer of Chapters 1 and 2 openings read 2026-12-20 on the O'Reilly publisher platform. Cross-checks [P]: Society of Decision Professionals, SDP Europe 2025 conference page "What is DQ?"; Umbrex, "Decision Quality Chain"; Breakout Growth, "Decision Quality" practice paper (citing the 2016 book as its reference 5), all read 2026-12-20. Evidence labels: [A] the pinned book, [C] a documented case in a source, [I] interpretation, [P] named practitioner or owner material, [AID] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or 材料がない, never filled in. No success rate, effect size, or scoring scale for DQ is supplied by the held text, and no run states one; the three-state verdict scale （十分, 不十分, 材料がなく判定できない) is the Master's [AID] operationalisation and is never attributed to the authors. Numbers in a run come only from the case facts.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Strategic Decision Check (Decision Quality)** (`strategic-decision-check`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check one decision on six elements just before committing, after Spetzler, Winter and Meyer, and name the weakest. Use when a decision is almost made. To build a decision from...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：決めることの名前、決める人の名前と事業、判定する日、決める期限（材料にあれば）。扱うのは、その1つの決定だけであることを書く。
2. 決めること：この決定が今の形で決めてよい状態かどうかを一文で書く。最も弱い要素の名前を同じ行に書く。やらないこと（この判定では決めないこと、結果の良し悪しを判定しないこと）も同じ行に書く。
3. 枠組みの判定：何を決めるのか、何を決めないのか、目的と範囲と立場が材料に書けているかを示し、判定（十分／不十分／材料がなく判定できない）と、その根拠となった材料を書く。枠組みが材料にない場合は「枠組みなし」と書き、枠組みを作る手順を先に置く。
4. 代替案の判定：実際に並んでいる選択肢をすべて挙げ、何もしない・先送りする選択肢が含まれているかを示し、判定と根拠を書く。選択肢が1つだけの場合は、選択ではなく承認になっていることを明記する。
5. 情報の判定：決定の材料になっている事実と予測を挙げ、その出どころと新しさ、まだ分からないこと（不確かなこと）を分けて書き、判定と根拠を書く。推測を事実として書いてはいけない。
6. 価値とトレードオフの判定：何を大事にするかが材料にどう書けているか、ぶつかる大事なこと同士で何を優先し何を諦めるかが決まっているかを示し、判定と根拠を書く。優先順位が決まっていない場合は、その旨を書く。
7. 推論の判定：代替案・情報・価値から、選ぼうとしている案にどうつながっているかをたどり、途中で飛んでいる部分や、前提が崩れたら結論が変わる部分があれば示し、判定と根拠を書く。
8. 行動への取り組みの判定：決めた後に誰が何をするか、必要な人・お金・合意がそろっているか、見直す日が決まっているかを示し、判定と根拠を書く。決めるだけの意図で終わっている場合は、その旨を書く。
9. 最も弱い要素と先に直すこと：6要素のうち最も弱い要素を1つ名指しし（同点の場合は、直す順番として先に置く要素を1つ選ぶ）、それを十分にするために必要な材料または作業、担当する人、もう一度判定する日を書く。全体の判定は最も弱い要素で決まること、平均でごまかさないことを明記する。
10. 出典行：最後に次の行をそのまま置く。
出典：Carl Spetzler、Hannah Winter、Jennifer Meyer『Decision Quality: Value Creation from Better Business Decisions』（Wiley、2016年）。良い決定は6つの要素すべてに質が必要で、全体の質は最も弱い要素で決まる。
<!-- END OUTPUT SPEC -->
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 6要素すべてに判定が付いているか。材料がない要素は「材料がなく判定できない」と書けているか。
2. 枠組みが材料にない場合、他の要素をあるものとして判定せず、枠組みを作る手順を先に置けているか。
3. 代替案が1つだけの場合、選択ではなく承認になっていると明記できているか。何もしない・先送りする選択肢の有無を示せているか。
4. 情報の判定で、事実と予測と推測を分けて書けているか。出どころのない主張を事実として書いていないか。
5. 価値とトレードオフの判定で、決める人自身が優先順位を述べていない場合、その旨を書けているか。他人が代わりに決めた優先順位を書いていないか。
6. 推論の判定で、代替案・情報・価値から結論までのつながりをたどり、飛んでいる部分を示せているか。
7. 行動への取り組みの判定で、担当する人、必要な人・お金・合意、見直す日を確認できているか。意図だけで終わっている場合は、その旨を書けているか。
8. 最も弱い要素を1つ名指しできているか。全体の判定が最も弱い要素を超えていないか。平均でごまかしていないか。
9. 最も弱い要素を直すための材料または作業、担当する人、もう一度判定する日が書けているか。
10. 出典行が指定どおりに最後に置けているか。結果の良し悪しで決定を判定したり、結果を約束したりしていないか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Rumelt's strategy kernel and strategy document checks (a different act; this skill checks a decision, not a strategy text); Playing to Win's choice cascade, SWOT, Five Forces and other strategy content frameworks (they supply decision substance, never this check's method); decision trees, expected value calculation and decision analysis modelling as techniques (the reasoning element asks whether the chain is sound and examinable; this skill does not build the decider's models); scenario planning (a complement for unknowable uncertainty, not performed here); outcome evaluation and post-decision review of results (a later, separate act; this check is never rewritten by outcomes); negotiation, persuasion and stakeholder management as crafts; guaranteed outcomes of any kind (no success rate, saving, or probability of success is promised or computed).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output chooses the alternative for the decider, writes the decider's trade-off for them, or states that a checked decision will succeed.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing a strategy content framework or a modelling technique as the check's method); D11 binds on the ten F3 items in order, in particular the weakest element item and its no-averaging rule; D17 binds on any overall verdict declared above the weakest element, and on any element declared strong without its evidence trail; D19 binds on invented decision facts, guesses written as facts, and any promised success rate; D10 binds on the F3 fields exactly as specified, with no custom scoring grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the readiness verdict first, with the weakest element named; what not to do stated early (do not commit before the weakest element is fixed; do not judge the decision by a past outcome); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 意思決定の質 is 決め方の良し悪し at first use; 枠組み is 何を決める話なのかの線引き; 代替案 is ほかの選び方; トレードオフ is 両方は取れないときに、どちらを優先し、どちらを諦めるか; 推論 is 材料から結論までのつながり. Where the framework output leaves an element 不十分 or 材料がなく判定できない, the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Fix the frame first from the material: what is to be decided, what is not, purpose and scope, who decides, by when; if no frame exists, the output is the frame-making step and the other elements are recorded as not yet checkable. List the alternatives actually considered, including doing nothing or waiting where real, and test each for being genuinely different and feasible rather than a variant of one plan. Lay out the information: facts and forecasts used, source and age for each load-bearing claim, named unknowns, and every 推測 marked as a 推測. State the values and the trade-off from the decider's own words; where unstated, record that and route it back to the decider, never write it for them. Trace the reasoning from the decision basis to the intended choice, marking jumps and load-bearing premises, and confirm the commitment being prepared matches the choice the reasoning supports. Check the commitment: named actor for the first actions, people, money and agreements in place, and a review date; anything missing leaves the decision as intention only. Name the weakest element, set the whole verdict by it without averaging, and write the fix: the material or work that would raise it, its owner, and the recheck date. Branches: the decider instructs the check to pass the decision regardless, the output records the instruction and still reports the verdicts as found; the information contradicts the frame, the check returns to the frame instead of forcing verdicts on the remaining elements.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `strategic-decision-check` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Strategic decision check / 決める直前の6つの点検
- **Subject:** Deciding
- **Core question:** Are we ready to say yes? Which post is the lowest?
- **Template slide count:** 3
- **Visual layout and drawing structure:** six posts that must all reach one height; a red dashed line across the page at the lowest post shows how good the whole decision is

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
