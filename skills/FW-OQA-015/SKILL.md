# SKILL: FW-OQA-015 Rollback (変更を元に戻す手順) v0.1.2

## F1 Header block
FW ID: FW-OQA-015 | Framework: Rollback (the prepared route back from a failed change) | Author credit: no single author; the credit line prescribed in the Master section 2, naming the three cross-checked secondary sources | Skill version: v0.1.2 | Master: FW-OQA-015 Master v1.0 (settled 2026-12-20), local file master.md in the lane folder | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. Rollback planning is a standard change and operations practice with no single framework author and no authored primary text. The basis is three secondary sources read first hand on 2026-12-20: ITserva, "What Is a Rollback Plan? Definition, Examples and How It Works" (2026); ITILigence, "Rollback Planning: Controls, Risks and Recovery"; Ovoco, "How to Configure Rollback Plans and Impact Reports in Any Change Management System". No element is presented as an author's verbatim words, no direct quotes are used, and no book or page numbers are claimed.
Scope statement, on the skill's face: this skill produces only the Master's own output, a rollback arrangement for one named change, specified at F3. It records the known-good state, sets the measurable trigger, names the authority and the decision deadline, examines reversibility and the data statement per part, writes the ordered reversal steps, checks the prerequisites, states the rehearsal status, and defines verification and the record. It does not design or approve the change itself, does not run the incident or the root-cause investigation after a recovery, does not choose backup products, and does not design deployment methods. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the recording, checking, rehearsal, and verification steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: the three secondary sources above, as recorded in source-gate-v2.md with their agreement check and the one resolved difference of emphasis (rollback as default only where reversibility was established in advance). Evidence labels: [A] a pinned source (none held as primary in this line), [C] a documented case in a source, [I] interpretation, [P] named practitioner material, [AID] local design choice; every substantive rule in this line is [SECONDARY] with its source (S1, S2, or S3) as recorded in the Master. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No universal trigger threshold, rollback duration, or success rate is supplied by the sources, and no run states one; numbers in a run come only from the case facts, or are the owner's to set, marked as such.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：対象の変更の名前、変更する仕組みや仕事の名前、決める人の名前、変更の日時（実施する時間帯）を書く。
2. 決めること：この変更が失敗したとき、どう元に戻すか（戻せない部分がある場合は、その代わりに何をするか）を一文で書く。やらないことも同じ行に書く。
3. 戻す先：変更前の正常な状態を正確に書く（版の名前や番号、設定の値、データの復旧時点）。その状態が今も残っていて使えることを確かめたかどうかを書く。確かめていない場合は「未確認」と書く。
4. 合図：元に戻すことを始める合図を、測れる条件と確かめる時間の幅で書く（どの数字が、どれだけの時間、どうなったらか）。誰がどの画面や記録で見張るかも書く。「様子がおかしい」のような測れない合図は書かない。
5. 決める人と期限：元に戻すと決める人、実行する人、関係者へ知らせる人、それぞれの代わりの人を書く。データが失われる可能性を受け入れる判断は、実行する人とは別の権限として名前を書く。元に戻す判断の期限（この時刻を過ぎたら安全に戻せない、という最後の判断時点）を、戻す作業にかかる時間と変更の時間帯の終わりから計算して書く。戻す手順を試したことがない場合は、所要時間が「未確認」であることと、期限が確定できないことを書く。
6. 戻せるかとデータ：仕組み、設定、データの3つについて、それぞれ元に戻せるかどうかを書く。変更の後に作られた記録（注文、入力、送信など）がどうなるかを明記する。戻せない手順がある場合は、その手順の名前と、戻す代わりに何をするか（影響を小さく留めるか、先に進めて直すか）を、決める人の判断として書く。戻すことが安全でない変更を「戻せる」とは書かない。
7. 戻す手順：元に戻す作業を順番に番号で書く。各手順に、担当と、終わったときに確かめる結果を書く。手順は、この変更を作った人でなくてもそのまま実行できる具体さで書く。複数の仕組みが関係する場合は、戻す順番（どれを先に戻すか）を書く。
8. 前提の確認：戻す先の版や記録が残っていること、復旧の試し済みかどうか、実行に必要な権限や道具、担当と代わりの人がその時間帯に連絡がつくことを、それぞれ確かめたかどうか書く。欠けているものは「未確認」または「なし」と書き、埋める手順と担当を置く。
9. 戻ったことの確かめと記録：戻した後に行う確かめを書く（仕事の中心の作業が最後まで通ること、データの件数や金額が変更前と合うこと、数字が変更前の水準に戻ること）。ツールの成功表示だけでは「戻った」としない。誰が「戻った」と受け入れるかを書く。記録する項目（合図が起きた時刻、決めた時刻と決めた人、実行の時刻、確かめの結果、残っている問題とその担当）も書く。
10. 出典行：最後に次の行をそのまま置く。
出典：Rollback（変更を元に戻す手順）は二次資料に基づく。ITserva『What Is a Rollback Plan?』、ITILigence『Rollback Planning: Controls, Risks and Recovery』、Ovoco『How to Configure Rollback Plans and Impact Reports in Any Change Management System』を照合してAIDが作成した。[SECONDARY basis, see Master section 0.]
<!-- END OUTPUT SPEC -->
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 戻す先の正常な状態が、版、設定、データの復旧時点まで正確に書けているか。書けていない場合は「未記録」とし、記録する手順が先に置けているか。
2. 合図が、測れる条件と確かめる時間の幅と、見張る人で書けているか。測れない合図が残っていないか。
3. 決める人、実行する人、知らせる人と、それぞれの代わりの人が書けているか。データが失われる判断が、実行する人とは別の権限として書けているか。
4. 判断の期限が、試した戻し時間と時間帯の終わりから計算できているか。試していない場合は、所要時間が「未確認」で、期限が確定できないと書けているか。
5. 仕組み、設定、データのそれぞれについて、戻せるかどうかが書けているか。変更の後に作られた記録がどうなるかが明記できているか。戻せない手順に、代わりの進め方が決める人の判断として書けているか。
6. 戻す手順が順番に書かれ、各手順に担当と確かめる結果が付いているか。この変更を作った人でなくても実行できる具体さになっているか。
7. 前提（戻す先の版や記録、復旧の試し、権限、人の連絡）が確かめてあるか。欠けているものに、埋める手順と担当が置けているか。
8. 戻す手順を試した記録（いつ、どれだけかかったか、何が分かったか）があるか。ない場合は、その旨が書けているか。
9. 戻ったことの確かめが、仕事の中心の作業とデータの突き合わせで書けているか。ツールの成功表示だけで「戻った」としていないか。受け入れる人が書けているか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Change design and change approval (the skill designs the route back, never the change or its approval); incident management and root-cause investigation after a recovery (the record hands the cause onward); backup tooling and storage selection (a restore point must exist and be restore-tested; products are not chosen); deployment method design, meaning canary, blue-green, and feature flags as techniques (touched only where a case's change already uses one and it changes the reversal lever); disaster recovery and business continuity planning for whole-site loss (a different scope); guaranteed outcomes of any kind (no recovery time, success rate, or loss figure beyond what a rehearsal measured).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output approves the change it covers, promises a recovery time that was not rehearsed, or calls an irreversible change reversible.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing change approval, deployment method design, or disaster recovery scope); D11 binds on the ten F3 items in order, in particular the deadline rule and the data statement; D17 binds on any arrangement declared ready without its rehearsal status, prerequisite gaps, or open reversibility questions stated; D19 binds on invented thresholds, invented durations, and any previous state not in the case facts; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not improvise the way back in the moment; do not call a backup a rollback); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: ロールバック is 変更を元に戻すこと at first use, then used consistently; 合図 is 戻すことを始める、測れる条件; 戻す先 is 変更の前に動いていた状態. Where the framework output leaves a state 未記録, a duration 未確認, or reversibility 未確認, the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Local custody in this lane: files wait in the lane folder for the coordinator's batch upload worker; this lane uploads nothing.

## Procedure (Master section 7 order)
Name the change and the system it touches. Record the known-good state exactly (version, configuration, data restore point, where each is kept), or write 未記録 and place the capturing step first; no arrangement is designed against an unrecorded state. Check the prerequisites: previous artifacts retained, backups restore-tested, access, tools, and the named people reachable in the window, each confirmed or written as a gap with its closing step and owner. Examine reversibility per part (system, configuration, data): what happens to records created after the change, which steps are irreversible, and what alternative route (containment or forward fix) each irreversible part gets, as the named authority's decision. Set the trigger: measurable condition, threshold from the change's own baseline, observation window, watcher, and where it is checked; rewrite any unmeasurable trigger. Name the people: decider, executor, communicator, backups, with data-loss acceptance held as its own power. Write the reversal steps in dependency order, each with its owner and expected result, at the detail a non-planner needs. Rehearse the steps as written, time them, check the data behaviour, and update the plan from the findings. Compute the decision deadline from the rehearsed duration and the window end; if it leaves no workable margin, say so and put the split, reschedule, or redesign to the authority. Define verification (a core transaction end to end, data reconciliation against the pre-change state, signals back at baseline, a named accepting person) and the record fields before the change starts. Branches: no previous state exists, the output states rollback does not exist for this change and names the alternative route for the authority before approval; the owner asks for no plan because the change cannot fail, the output records the request and states the plan is a condition of the change proceeding, and does not omit it.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 2, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-OQA-015-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
