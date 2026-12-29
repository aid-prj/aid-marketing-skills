---
name: rule-of-six-editing
legacy_id: FW-PR-021
version: "0.1.5"
description: "Judge one cut in a video by Walter Murch's six criteria in order, emotion first. Use when choosing where to cut or between two edits."
---

# Rule of Six (editing)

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
FW ID: FW-PR-021 | Framework: Rule of Six, Walter Murch's ranked criteria for a good cut | Author credit: Walter Murch, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.5 | Master: FW-PR-021 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: held primary excerpt, Walter Murch, In the Blink of an Eye: A Perspective on Film Editing (Silman-James Press, 1995), pages 17 to 20, read first hand as a direct quotation on the University of California Berkeley iSchool course page; secondary summaries cross-checked the six items, their order, and their values, and are marked SECONDARY in the Master wherever used beyond the excerpt. No element of this skill rests on an unread part of the book, and no page beyond 17 to 20 is claimed.
Scope statement, on the skill's face: this skill produces only the Master's own output, a judgement of one candidate cut against the six criteria in their fixed priority order, with any sacrificed criterion named. It does not judge a whole film, a script, a performance, or photography; it does not total the percentages; it does not import the blink theory or any standalone continuity doctrine. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the re-checks and purpose questions the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Walter Murch, In the Blink of an Eye: A Perspective on Film Editing, Silman-James Press, 1995 edition, pages 17 to 20 only; text read first hand 2026-12-20 through the Berkeley iSchool course page carrying the passage as a direct quotation with title, author, publisher, and page range stated. Cross-checks, SECONDARY: Video and Filmmaker tutorial summary; Video Intelligen summary; Vinc.ai research summary, read 2026-12-20. Evidence labels: [A] the pinned excerpt, [C] a documented case in a source, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or 分からない, never filled in. The six values (51, 23, 10, 7, 5, 4) are the author's priority weights, described by him as slightly tongue-in-cheek but not completely; no run presents them as measurements or adds them up. Timing and shot facts in a run come only from the case facts.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：判断するカット（前のショット、カットする時点、次のショット）、作品または場面の名前、決める人の名前。
2. 決めること：このカットを採用するか、別のカットに替えるか、時点を動かすかを一文で書く。やらないことも同じ行に書く。
3. 6つの基準の判断：優先順位の順に、1 感情（51%）、2 物語（23%）、3 リズム（10%）、4 視線の動き（7%）、5 画面の平面（5%）、6 空間のつながり（4%）のそれぞれについて、満たすか、満たさないか、分からないかを書き、根拠を映像素材の事実で書く。感情と物語の目的が材料にない場合は「未解決」と書き、そのカットは認定しない。
4. 譲る順序の適用：基準同士がぶつかる場合は、下の基準から順に譲る。感情を物語より先に譲らない、物語をリズムより先に譲らない、リズムを視線の動きより先に譲らない、視線の動きを画面の平面より先に譲らない、画面の平面を空間のつながりより先に譲らない。譲った基準は名前で書く。全部の基準を満たすカットがある場合は、それを選び、譲る話は書かない。
5. パーセントの扱い：パーセントは優先順位の重みであり、測定値でも合計して比べる計算式でもない。その旨を書く。
6. 次の手：採用しない場合に何を確かめるか（別のテイク、時点の移動、目的の確認のどれか）を、基準の名前と結びつけて書く。
7. やらないこと：この判断で扱わないものを名前で挙げる（例：作品全体の評価、脚本の直し、撮影そのものの評価、点数の合計による決定）。
8. 出典行：最後に次の行をそのまま置く。
出典：Walter Murch『In the Blink of an Eye: A Perspective on Film Editing』（Silman-James Press、1995年）。カットは感情を第一に、6つの基準の優先順位で判断する。
END OUTPUT SPEC
The eight items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 6つの基準すべてを、優先順位の順に判断できているか。判断できない基準は「分からない」と書けているか。
2. 感情と物語の目的が材料にあるか。ない場合は「未解決」と書き、カットを認定していないか。
3. 各基準の判断に、映像素材の事実による根拠が付いているか。気持ちや反応を作り出していないか。
4. 基準がぶつかる場合、下の基準から順に譲っているか。感情を物語より先に譲るような、逆向きの譲り方をしていないか。
5. 譲った基準が名前で書けているか。全部を満たすカットがあるのに、不要な譲りを書いていないか。
6. パーセントを優先順位の重みとして扱い、合計や計算式にしていないか。測定値のように書いていないか。
7. 採用しない場合の次の手が、基準の名前と結びついて書けているか。
8. やらないことが名前で挙がっているか。保持していない章の内容（まばたきの理論など）を持ち込んでいないか。
9. 空間のつながりや画面の平面の良さを、感情や物語の失敗の言い訳にしていないか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
The blink theory and every other part of the book outside pages 17 to 20 (not held; never presented as framework content); the 180-degree rule and the 30-degree rule as standalone doctrines (never imported as separate rules; planarity and spatial continuity are judged only in Murch's own terms); percentage arithmetic (no totalling, averaging, or threshold score); continuity-first editing as the organising method; whole-film, script, performance, and cinematography judgement; sound design and music selection; guaranteed outcomes of any kind (no audience reaction or commercial result is promised).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output recommends a camera position, rewrites a scene, or declares a winner by adding percentages.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing the blink theory or a standalone continuity doctrine); D11 binds on the eight F3 items in order, in particular the sacrifice item and the UNRESOLVED rule; D17 binds on any cut certified without criteria 1 and 2 judged on evidence; D19 binds on invented audience feelings, invented shot facts, and any percentage presented as a measurement; D10 binds on the F3 fields exactly as specified, with no custom scoring grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not keep a cut for its spatial match alone; do not give up a higher criterion to save a lower one); at most 2 numbers.
② The framework output: the eight F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 視線の動き is 見ている人の目が画面のどこに集まっているか at first use, then used consistently; 画面の平面 is 画面の中での向きや位置の決まり; 空間のつながり is 人や物が部屋の中でどこにいるかが前後で食い違わないこと; 譲る is 全部は両立しないときに優先順位の低い方をあきらめること. Where the framework output marks a cut 未解決 or a criterion 分からない, the plain layer carries the same openness in plain words.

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
State the cut (outgoing shot, cut point, incoming shot, scene). State the purpose facts from the case: the intended emotion of the moment and what the story needs at this point; if both are missing, the output is the UNRESOLVED line and the purpose request, and the cut is not certified. Judge the six criteria in the fixed order, each 満たす, 満たさない, or 分からない, with the footage fact beside it. Decide: all six satisfied, adopt; a genuine conflict, apply the sacrifice order from the bottom upward, adopt the candidate preserving the highest criteria, and name every criterion sacrificed; emotion failing on every candidate, reject the cut point and write the next step. Branches: a missing lower fact marks that criterion 分からない and does not block a decision the higher criteria support; a decider instruction to preserve a lower criterion at a higher one's cost is recorded, and the output states the result is not a Rule of Six judgement rather than relabelling it. Any change to the cut point, the take, or the stated purpose reopens the full judgement, because the top three criteria are tightly bound.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-PR-021` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Rule of Six (editing) / 6つの基準で選ぶカット
- **Subject:** Making it
- **Core question:** At which moment do we cut this scene?
- **Template slide count:** 3
- **Visual layout and drawing structure:** one shot in two moments, a line where the cut could go at each, then the next shot; six questions in order, each with a bar as long as Murch's weight

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
