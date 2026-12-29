---
name: checklist-method
legacy_id: FW-OQA-026
version: "0.1.5"
description: "Write a short checklist for one recurring task, after Atul Gawande: pause points, only the vital items, and a trial. Use when experienced people still forget steps."
---

# Checklist Method (Gawande)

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
FW ID: FW-OQA-026 | Framework: Checklist method, after Atul Gawande, The Checklist Manifesto | Author credit: Atul Gawande, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.5 | Master: FW-OQA-026 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: held primary, Atul Gawande, The Checklist Manifesto: How to Get Things Right (Metropolitan Books 2009; Profile Books edition 2010, ISBN 978 1 84668 313 8), read first hand for the Introduction and chapters 2, 4, 5, 6, and 7 passages the Master rests on; the published WHO Surgical Safety Checklist used as a labelled cross-check [P]. No element of this skill rests on an unread passage, and no locator is claimed from the American edition.
Scope statement, on the skill's face: this skill produces only the Master's own output, a checklist design for one named recurring task, specified at F3. It splits the task's failures into ignorance and ineptitude, fixes pause points, chooses a type per pause point, selects only killer items with their grounds, names a starter, sets the form, and plans the trial, revision, and use record. It does not write procedures, manuals, or training content; it does not design retrospective inspection; it never attaches discipline or blame to a skipped item; it does not choose software or form tools. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the observation, selection, trial, timing, and revision steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Atul Gawande, The Checklist Manifesto: How to Get Things Right, Profile Books edition 2010 (first published in America 2009 by Metropolitan Books), ISBN 978 1 84668 313 8; full text layer read 2026-12-20, genuineness verified from the title page, copyright page, and contents with printed page numbers. Cross-check [P]: the WHO Surgical Safety Checklist as published (2009), three phases, nineteen items, read 2026-12-20. Evidence labels: [A] the pinned book, [C] a documented case in a source, [I] interpretation, [P] named practitioner or owner material, [Local] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. The only numbers a run may state as framework numbers are the book's own working numbers (five to nine items as a rule of thumb per pause point; sixty to ninety seconds as the working bound at a pause point; about sixty seconds as a trial timing target); every other number in a run comes from the case facts. No run promises an error rate, a harm reduction, or a time saving.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：チェックリストを作る作業の名前、場所、その作業をする人、決める人の名前、使い始める日。
2. 決めること：この作業に、どの時点で止まって確かめるチェックリストを作るかを一文で書く。やらないことも同じ行に書く。
3. 失敗の切り分け：その作業で起きている抜けが、知らないことによるものか、知っているのにできていないことによるものかを、根拠と一緒に書く。知らないことが原因の抜けはチェックリストでは直らないと明記し、先に知識を渡す手順を置く。どちらか分からない抜けは「未判定」と書き、切り分けるための観察の手順を先に置く。
4. 止まる時点：作業の中で止まってリストを読み合わせる時点を、名前と起こる出来事で書く（例：出荷の箱を閉じる前）。時点ごとに、読み合わせを始める人の名前または役割を書く。始める人は、その作業で一番偉い人とは限らないこと、決めるのは決める人であることを書く。
5. 型の選択：時点ごとに、2つの型のどちらにするかを書く。覚えて作業してから止まって確かめる型か、読んで1つずつ実行する型か。選んだ理由を、その作業への慣れと、順番を間違えると危ないかどうかで書く。
6. 項目の一覧：時点ごとに、抜けると危ないのに見落とされがちな手順だけを、短く正確な言葉で書く。項目ごとに、なぜ危ないかと、実際に抜けたことがあるかどうか（観察や記録の根拠、なければ「根拠なし、仮」）を書く。目安は1つの時点で5から9項目、読み合わせ60秒から90秒に収まる長さ。候補から外した手順は、名前を挙げて、外した理由（危なくない、またはまず抜けることがない）を書く。
7. 伝え合いの項目：複数人でする作業では、時点ごとに、全員が名前と役割を名乗ることと、心配なことや計画の要点を声に出して言う項目を入れる。1人でする作業では、その旨と、伝え合いを入れない理由を書く。
8. 形：1枚に収まること。その作業をする人たちの普段の言葉で書くこと。余分な装飾や色付けをしないこと。この3つを、形の決まりとして書く。
9. 試しと直しと記録：実際に使って試す計画（誰が、いつ、何回または何日間）、1回にかかった時間を測ること、引っかかった箇所を直す担当と直した日、直した後にもう一度試すことを書く。試しが済むまでは「試し中」と書く。使うたびに記録する項目（日時、止まった時点で見つかった抜け、飛ばされた項目、かかった時間）と、項目の追加と削除は抜けの証拠に基づいて行うこと、見直す日を書く。
10. 出典行：最後に次の行をそのまま置く。
出典：Atul Gawande『The Checklist Manifesto: How to Get Things Right』（Metropolitan Books、2009年。Profile Books英国版2010年で確認）。チェックリストは、抜けると危ないのに見落とされがちな手順だけを、止まって確かめる時点に置く道具である。
END OUTPUT SPEC
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 抜けの切り分けができているか。知らないことが原因の抜けに、チェックリストの項目ではなく、知識を渡す手順が置けているか。分からない抜けは「未判定」とし、観察の手順が先に置けているか。
2. 止まる時点が、取り返しのつかなくなる手前に置けているか。時点ごとに、読み合わせを始める人が名前または役割で書けているか。
3. 時点ごとに型が選ばれ、理由（作業への慣れと、順番の間違いの危なさ）が書けているか。
4. 項目はすべて、抜けると危ないのに見落とされがちな手順だけか。項目ごとに、危ない理由と、実際に抜けた根拠（なければ「仮」）が書けているか。
5. 候補から外した手順が、名前と理由と一緒に書けているか。まず抜けることがない手順を、危ないという理由だけで入れていないか。
6. 項目の数が目安（1つの時点で5から9）に入り、読み合わせが60秒から90秒に収まる見込みか。収まらない場合、時点を分けるか項目を切る手当てが書けているか。
7. 複数人の作業では、名前と役割を名乗ることと、心配なことを声に出す項目が入っているか。1人の作業では、その旨と理由が書けているか。
8. 形の決まり（1枚に収まる、作業をする人の普段の言葉、余分な装飾をしない）が書けているか。あいまいな言葉で2通りに読める項目はないか。
9. 試しの計画（誰が、いつ、何回または何日間、時間を測ること、直す担当と再試し）が書けているか。試しが済んでいないものは「試し中」と書けているか。使うたびの記録の項目と、見直す日が書けているか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Procedure manuals, work instructions, and training content (they answer ignorance and carry the how; never produced, never dressed up as a checklist); to-do lists and personal productivity systems (no pause point, no killer item test); inspection and audit regimes after the fact (this method confirms at the pause, before the point of no return); discipline, scoring, or blame attached to skipped items (a skip is evidence about the list, the pause, or the split first); software or form design choices (apps, digital forms, automation of the checks; the skill specifies the list and its use, not the tools); guaranteed outcomes of any kind (no error rate, harm reduction, or time saving is promised; the book's reported study figures are its cases, not a promise).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output writes the procedure for the task itself, recommends a tool or an app, or promises that errors will fall by any amount.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing a manual, training content, or retrospective inspection as the deliverable); D11 binds on the ten F3 items in order, in particular the failure split, the excluded candidates with reasons, and the trial plan; D16 binds on checklist items invented beyond the killer item test; D17 binds on any item declared a killer item without its miss ground, and on any list declared finished without its trial; D19 binds on invented misses, invented task facts, and any promised rate or saving; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not list every step; do not treat an untrialled list as finished); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: チェックリスト is 止まって確かめる短い一覧 at first use; 止まる時点 is written out as the moment the work stops for the reading; the two types are written as 覚えて作業してから確かめる型 and 読んで1つずつ実行する型, never as unexplained loanwords. Where the framework output leaves a split 未判定, an item 仮, or the list 試し中, the plain layer carries the same openness in plain words.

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
Name the task and gather what actually goes wrong in it (observed misses, incident records, the users' own account). Split each miss into ignorance or ineptitude, or mark it 未判定 and write the observation step that settles it; items are never selected for an unobserved part of the task. Fix the pause points: the moments, before a point of no return, where the work can still stop and confirm. Choose the type per pause point (DO-CONFIRM for familiar expert work, READ-DO for rare or order critical work) with the reason written. Name the starter per pause point, chosen for availability and for spreading the power to question, not automatically the most senior person; the decider records the choice. Select the items: only steps dangerous to skip and actually overlooked, each with its danger and miss ground or an honest 仮; list every excluded candidate by name with its reason, including critical steps users virtually never miss. Fit the set to the pause: five to nine items as the rule of thumb, sixty to ninety seconds as the working bound; split a pause point rather than overrun it. For team tasks add the communication checks (names and roles; critical plans and concerns spoken) inside the same item budget; for a solo task state that it is solo and why no communication item is carried. Set the form: one page, the users' own professional words, simple and exact, no clutter. Trial the list in real use: time every run, record where it broke, confused, or was shortcut; the revision owner changes it and retests until it works consistently; until then the list is 試し中 and is never presented as finished. In standing use, record each caught miss and each skipped item; at the review date, add or remove items only on that miss evidence, with a retest after any change. Branches: the decider wants every step listed, the output records the request, applies the killer item test anyway, and lists the excluded steps by name with reasons; a miss turns out to be ignorance, its item is removed and a knowledge step takes its place.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OQA-026` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Checklist method / チェックリストの作り方
- **Subject:** Running and improving
- **Core question:** Which misses belong on our checklist?
- **Template slide count:** 5
- **Visual layout and drawing structure:** five misses sorted to one of four places; then the checklist itself, one sheet with two moments to stop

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
