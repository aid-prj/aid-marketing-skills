# SKILL: FW-OQA-025 Poka-Yoke (Mistake-Proofing) v0.1.2

## F1 Header block
FW ID: FW-OQA-025 | Framework: Poka-Yoke (mistake-proofing), the device layer of Shigeo Shingo's Zero Quality Control | Author credit: Shigeo Shingo, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.2 | Master: FW-OQA-025 Master v1.0 (settled 2026-12-20), local file master.md in the lane folder | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. This skill does NOT rest on a first-hand reading of Shigeo Shingo, Zero Quality Control: Source Inspection and the Poka-Yoke System (Productivity Press, English edition 1986), which is verified bibliographically only. Its basis is the ASEE paper by Ratan Kumar and Bill Watt, "Teaching Zero Quality Control Concepts in Mechanical Engineering Technology" (Session 1547, University of North Texas), read first hand in full on 2026-12-20, cross-checked against practitioner and reference summaries of Shingo's classification (SYMESTIC, Fabrico, HEFLO, Kaizumi, The Fabricator) and a review summary of the book (The Lean Suite), all agreeing on every point used. Nothing in this skill is presented as Shingo's verbatim words, no page number from the book is claimed, and no rule rests on a source read by only one of the basis documents.
Scope statement, on the skill's face: this skill produces only the Master's own output, a mistake-proofing device design for one named process, specified at F3. It lists the errors at each step, matches a detection method to each error, sets each device to stop the work or to warn with a named responder, places each device at the error's own step on every item, sets each device's verification, and carries the errors without devices openly as 未対応. It does not design the wider stop system (jidoka), does not offer training or reminders as countermeasures, does not add final inspection as a quality mechanism, and does not choose machines or vendors. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the error listing, device fitting, verification, and check steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: secondary basis as stated at F1. Evidence labels: [A] the pinned supplied document (none is pinned in this line; the label is unused for framework rules), [C] a documented case in a source, [I] interpretation, [P] named secondary or practitioner material, [AID] local design choice. Every framework rule in this skill is [P] or [AID] as marked in the Master, and the Master marks which is which, element by element. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No numeric threshold, defect rate, or effect size for poka-yoke is supplied by the basis, and no run states one; counts in a run come only from the case facts. The device verification cycle (Master E7) is an [AID] operationalisation and is marked as such wherever it binds.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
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
<!-- END OUTPUT SPEC -->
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

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Local custody in this lane: files wait in the lane folder for the coordinator's batch upload worker; this lane uploads nothing.

## Procedure (Master section 7 order)
Name the process and its steps. For each step list the errors that actually occur and those feared, each classified by kind (wrong part, missing part, wrong orientation, wrong count, skipped or out-of-order step), from observation of the step as run, or mark the step 未確認 and write the listing step first (who observes, over what period, who signs the list); a device is never designed for an unlisted error. For each listed error ask what physically changes, counts, or sequences when it occurs, and match the method: contact for a shape, size, position, or presence error; fixed-value for a count of parts or actions; motion-step for an order of steps. An error with no observable change, count, or sequence is recorded as not device-detectable at present and assigned to the successive checks and self-checks. Set the function: control wherever the step can stop or refuse; warning only with the reason and the named responder written, and never in control's wording. Place each device at the error's own step, in every item's path, acting at the moment of the error; where today's detection sits downstream, write the move as the design task. Set each device's verification: a deliberate wrong input test before use, a cycle, and an owner; a device that can be removed, covered, or bypassed unnoticed is recorded as a design gap. Write the residue: errors with no device stay 未対応 with a reason, an owner, and a review date, and the human checks that remain are named. Branches: the owner asks for a warning where a control is possible, the output records the request, the reason, and the responder, and states the device warns only; an error escapes despite a device, the record tells apart method mismatch, bypass, and unacted warning, and that cause is fixed and the device re-verified before the error is called covered again.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 3 (AID 3, of which 3 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-OQA-025-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 3 (MRKTR 3, of which 3 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
