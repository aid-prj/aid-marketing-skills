---
name: decoy-effect
legacy_id: FW-OP-021
version: "0.1.4"
description: "Check whether adding a third option makes one of two others look better, and whether it is honest. Use when designing a price list or plan table."
---

# Decoy effect (asymmetric dominance)

- Framework: Decoy effect (asymmetric dominance), FW-OP-021
- Authors: Joel Huber, John W. Payne, and Christopher Puto, in the exact form the Master prescribes: Joel Huber、John W. Payne、Christopher Puto「Adding Asymmetrically Dominated Alternatives」(1982年)
- Skill version: v0.1.4
- Master: FW-OP-021 Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary fragment, the abstract of Huber, Payne, and Puto (1982), Journal of Consumer Research, volume 9, issue 1, pages 90 to 98, DOI 10.1086/208899, as indexed in the APA PsycNet record for the paper (record 1982-29226-001) [A]; cross-checked secondary for the attribute level definition, the fuller regularity statement, the study categories, and the later boundary evidence (source gate record S1 to S5) [SECONDARY]. Evidence labels used in this skill: [A] held primary fragment, [C] author's documented case, [I] interpretation, [P] named practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.

## What this skill does

Given two existing options that trade off against each other and a named target, it builds the attribute table for the two original options and one added candidate, runs the two dominance checks attribute by attribute (target against candidate, competitor against candidate), gives the verdict (the candidate is a decoy, or it is not and the run stops), and, for a presented decoy, records the before and after measurement of the target's choice share, ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (filling the attribute table, running the two checks, counting the shares).

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。選択肢は、元の2つ（ねらい目と比較相手）と、追加候補の1つだけを扱う。

1. 対象行：決める人の名前。元の2つの選択肢の名前と、今の提示の仕方を一文で書く。比べる属性を2つ以上、名前で挙げる。各属性について、どちら向きが良いか（安い方が良い、多い方が良い、など）を書く。
2. 属性表：3つの選択肢について、属性ごとの値を表で書く。 briefにない値は「未確認」と書き、作らない。
3. 支配チェック：ねらい目と追加候補を属性ごとに比べ、ねらい目がすべての属性で同等以上、かつ少なくとも1つで上回るかを書く。次に、比較相手と追加候補を属性ごとに比べ、比較相手が追加候補を支配していないか（追加候補が同等以上になる属性が少なくとも1つあるか）を書く。
4. 判定：2つのチェックが両方とも通った場合だけ「おとりとして成立する」と書く。どちらか1つでも落ちた場合は「おとりとして成立しない」と書き、落ちたチェックと理由を名前で挙げて、そこで止める。成立しない追加候補を、おとりとして提示してはいけない。
5. 測り方：成立した場合だけ書く。提示前のねらい目の選択割合、提示後の選択割合、追加候補自体の選択割合、数えた期間と分母（全選択数）を分けて書く。まだ測っていない項目は「未測定」と書く。増える幅の見込み数字は書かない。測った結果を見て、続けるか外すかを決める人が決めることを書く。
6. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、買えない選択肢を並べること、両方の元の選択肢に支配される弱い選択肢をおとりと呼ぶこと、の2つは毎回挙げる。
7. 出典行：最後に次の行をそのまま置く。
出典：Joel Huber、John W. Payne、Christopher Puto「Adding Asymmetrically Dominated Alternatives」（1982年）のおとり効果（非対称支配）に基づく。

## Role and check definitions (Master section 3, binding)

- Target (ねらい目): the original option the decoy is built to favour, the option that will dominate the decoy [A].
- Competitor (比較相手): the other original option, better than the target on at least one attribute and worse on at least one [SECONDARY].
- Decoy candidate: the added third option, a real offer a customer could actually choose [role A; reality requirement AID].
- Target dominance check: attribute by attribute, the target is at least as good as the candidate on every attribute and better on at least one [A in item form; SECONDARY in attribute form].
- Asymmetry check: attribute by attribute, the competitor does not dominate the candidate, that is, the candidate is at least as good as the competitor on at least one attribute [A in item form; SECONDARY in attribute form].
- Verdict and stop rule: both checks pass, the candidate is a decoy; either check fails, the candidate is not a decoy, the failed check and reason are named, and the run stops. A failed candidate is never presented as a decoy.

## Exclusions (named, Master section 13.3)

- The compromise effect, as this skill's method.
- Good, Better, Best tiering and versioning as a method, except where one tier is checked as a decoy under this skill's two checks.
- An unavailable, hidden, misdescribed, or buyable nowhere option, presented as a decoy.
- A third option dominated by both original options, called a decoy.
- A third option that dominates the target, presented as a decoy.
- Anchoring by a high price alone, with no dominance relation checked.
- Product design, market selection, and the target's own attribute choices, as outputs.
- Any stated size of share increase, sales increase, or success rate, as an output.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 10 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: table, checks, counting), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the role and check definitions, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: AID
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OP-021` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Decoy effect / おとり効果
- **Subject:** Offer and price
- **Core question:** Would a third choice make our main offer look better?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a map of cheaper and more, with the field where a third offer loses to one but not to the other; then shares before and after

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the AID visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
