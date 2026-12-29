---
name: poka-yoke
legacy_id: FW-OQA-025
version: "0.1.5"
description: "Design simple devices that prevent or catch a mistake at the step where it happens, after Shigeo Shingo. Use for wrong orders, missed bookings or packing errors that keep coming back."
---

# Poka-Yoke (Mistake-Proofing)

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
FW ID: FW-OQA-025 | Framework: Poka-Yoke (mistake-proofing), the device layer of Shigeo Shingo's Zero Quality Control | Author credit: Shigeo Shingo, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.5 | Master: FW-OQA-025 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. This skill does NOT rest on a first-hand reading of Shigeo Shingo, Zero Quality Control: Source Inspection and the Poka-Yoke System (Productivity Press, English edition 1986), which is verified bibliographically only. Its basis is the ASEE paper by Ratan Kumar and Bill Watt, "Teaching Zero Quality Control Concepts in Mechanical Engineering Technology" (Session 1547, University of North Texas), read first hand in full on 2026-12-20, cross-checked against practitioner and reference summaries of Shingo's classification (SYMESTIC, Fabrico, HEFLO, Kaizumi, The Fabricator) and a review summary of the book (The Lean Suite), all agreeing on every point used. Nothing in this skill is presented as Shingo's verbatim words, no page number from the book is claimed, and no rule rests on a source read by only one of the basis documents.
Scope statement, on the skill's face: this skill produces only the Master's own output, a mistake-proofing device design for one named process, specified at F3. It lists the errors at each step, matches a detection method to each error, sets each device to stop the work or to warn with a named responder, places each device at the error's own step on every item, sets each device's verification, and carries the errors without devices openly as 未対応. It does not design the wider stop system (jidoka), does not offer training or reminders as countermeasures, does not add final inspection as a quality mechanism, and does not choose machines or vendors. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the error listing, device fitting, verification, and check steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: secondary basis as stated at F1. Evidence labels: [A] the pinned supplied document (none is pinned in this line; the label is unused for framework rules), [C] a documented case in a source, [I] interpretation, [P] named secondary or practitioner material, [Local] local design choice. Every framework rule in this skill is [P] or [Local] as marked in the Master, and the Master marks which is which, element by element. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No numeric threshold, defect rate, or effect size for poka-yoke is supplied by the basis, and no run states one; counts in a run come only from the case facts. The device verification cycle (Master E7) is an [Local] operationalisation and is marked as such wherever it binds.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の工程または作業の名前、場所、決める人の名前、適用を始める日。
2. 決めること：この工程のどのミスを、どのような仕掛けで防ぐかを一文で書く。やらないことも同じ行に書く。
3. ミスの一覧：段取りごとに、実際に起きているミスと、起きる恐れのあるミスを書き、それぞれ何のミスか（部品の取り違え、入れ忘れ、向きの間違い、数の不足、手順の飛ばしや順序違いのどれか）を書く。ミスがまだ分からない段取りは「未確認」と書き、ミスを洗い出す手順を先に置く。
4. 仕掛けの設計：ミスごとに、見つけ方（接触法、定数法、動作法のどれか）と、働き（止める型か、知らせる型か）を書く。止める型を基本とし、知らせる型にする場合は、その理由と、知らせを受けて動く人の名前を書く。仕掛けは、その段取りで働く人が扱える単純なものにし、複雑な装置ありきにしない。
5. 全数と即時：仕掛けは、すべての品物を、そのミスが起きる段取りで、起きたその場で確かめるものであること。抜き取りで確かめるもの、後の段取りで初めて分かるものは、ポカヨケとは書かない。そのようにしか作れないミスは、その旨と理由を書く。
6. 仕掛けの確かめ方：使い始める前に、わざと間違えた品物や手順で仕掛けが働くかを試すこと。確かめる周期と、担当の名前。仕掛けを外したり、ごまかしたりできる状態のままにしないこと。簡単にごまかせる仕掛けは、その旨を設計の不足として書く。
7. 残るミス：仕掛けを付けないミスは「未対応」と書き、理由、担当、次に見直す日を書く。付けた仕掛けだけで全部のミスが無くなったとは書かない。次の段取りの人の確かめと、自分の作業の確かめが、仕掛けと並んで残ることも書く。
8. やらないこと：この仕組みで扱わないものを名前で挙げる（例：注意や訓練を増やすことを対策にすること、最後の検査を増やすこと、統計的な抜き取り検査で置き換えること）。
9. 記録の項目：ミスの内容、段取り、仕掛け、見つけ方、働き、確かめた日と結果、ごまかしが見つかった場合はその内容、未対応のミスと見直しの日。この項目で記録する、と書く。
10. 出典行：最後に次の行をそのまま置く。
出典：Shigeo Shingo『Zero Quality Control: Source Inspection and the Poka-Yoke System』（Productivity Press、1986年）。ポカヨケは、人のミスが不良品になる前に、その場で止めるための仕掛けである。本スキルは二次資料にもとづく。
END OUTPUT SPEC
Kinds of error in item 3: the listed kinds come from handling parts. For any other step, name the kind by asking what differed from what was meant: the thing, its amount, its state or setting, its order or time, the information recorded or passed on, or the person or place it was for. Record a kind that fits none of these in its own words. In a service, the item checked is each case, booking, record or message that passes through the step.
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 段取りごとに、起きるミスが種類とともに書けているか。書けていない段取りは「未確認」とし、洗い出す手順が先に置けているか。
2. ミスごとに、見つけ方（接触法、定数法、動作法）がミスの種類と合っているか。合わない仕掛けや、ミスが決まっていないのに作った仕掛けはないか。
3. 仕掛けごとに、止める型か知らせる型かが書けているか。知らせる型には、理由と、知らせを受けて動く人の名前が書けているか。知らせるだけのものを、止めるもののように書いていないか。
4. 仕掛けが、すべての品物を、そのミスが起きる段取りで、起きたその場で確かめるものになっているか。抜き取りや後の段取りでの確かめを、ポカヨケとして見せていないか。
5. 仕掛けごとに、間違えた品物や手順で試す確かめ方と、確かめる周期と、担当が書けているか。外したりごまかしたりできる仕掛けは、その旨が設計の不足として書けているか。
6. 仕掛けを付けないミスが「未対応」として、理由、担当、見直しの日とともに書けているか。仕掛けだけで全部のミスが無くなったと書いていないか。
7. 次の段取りの人の確かめと、自分の作業の確かめが、仕掛けと並んで残ることが書けているか。
8. やらないことが名前で挙がっているか。注意や訓練の追加を対策の中心にしていないか。
9. 出典行が指定どおりに最後に置けているか。二次資料にもとづくことが、出典行とこのスキルの初めに書けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Jidoka as a whole system (the wider stop-at-abnormality design belongs to its own line, FW-OQA-002; this skill designs devices inside a step only); Zero Quality Control as a whole programme (inspection system policy and QC circle activity are the programme around the devices); training, reminders, posters, and exhortation as countermeasures; final inspection, sorting, and defect tallying as a quality mechanism (inspection remains only as the checks beside the devices); statistical process control and sampling inspection as a substitute for a device; automation procurement and vendor selection, and any complex apparatus where a simple device fits; staff appraisal and blame; guaranteed outcomes of any kind (no defect rate, saving, or error reduction is promised).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output recommends a machine or a vendor, offers a training session as a countermeasure, or promises that errors or defects will fall by any amount.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing jidoka system design, or training and final inspection as countermeasures); D11 binds on the ten F3 items in order, in particular the method match and the verification item; D17 binds on any error declared covered without its device verification, and on any warning upgraded by wording; D19 binds on invented errors, invented device facts, and any promised rate or saving; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not answer an error with more care or more final inspection); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: ポカヨケ is うっかり間違いを、その場で止める簡単な仕掛け at first use, then used consistently; 接触法 is 形や場所が合っているかを確かめるやり方; 定数法 is 数がそろっているかを確かめるやり方; 動作法 is 手順の順番が合っているかを確かめるやり方; 止める型 is 間違いがあると仕事が先へ進まない仕掛け; 知らせる型 is 音や光で知らせるだけの仕掛け. Where the framework output leaves a step 未確認 or an error 未対応, the plain layer carries the same openness in plain words.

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
Name the process and its steps. For each step list the errors that actually occur and those feared, each classified by kind (wrong part, missing part, wrong orientation, wrong count, skipped or out-of-order step), from observation of the step as run, or mark the step 未確認 and write the listing step first (who observes, over what period, who signs the list); a device is never designed for an unlisted error. For each listed error ask what physically changes, counts, or sequences when it occurs, and match the method: contact for a shape, size, position, or presence error; fixed-value for a count of parts or actions; motion-step for an order of steps. An error with no observable change, count, or sequence is recorded as not device-detectable at present and assigned to the successive checks and self-checks. Set the function: control wherever the step can stop or refuse; warning only with the reason and the named responder written, and never in control's wording. Place each device at the error's own step, in every item's path, acting at the moment of the error; where today's detection sits downstream, write the move as the design task. Set each device's verification: a deliberate wrong input test before use, a cycle, and an owner; a device that can be removed, covered, or bypassed unnoticed is recorded as a design gap. Write the residue: errors with no device stay 未対応 with a reason, an owner, and a review date, and the human checks that remain are named. Branches: the owner asks for a warning where a control is possible, the output records the request, the reason, and the responder, and states the device warns only; an error escapes despite a device, the record tells apart method mismatch, bypass, and unacted warning, and that cause is fixed and the device re-verified before the error is called covered again.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OQA-025` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Poka-yoke (mistake-proofing) / ポカヨケ（ミスを防ぐ仕掛け）
- **Subject:** Running and improving
- **Core question:** What simple device would stop this mistake?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a job in four steps, at each step the mistake and a sketch of the device that meets it; a bar = the work stops, a bell = someone is told, dashed = nothing yet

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
