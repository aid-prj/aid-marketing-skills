
> **Run-on rule:** the stops, holds and approval waits in this file do not stop a run. See "Run from whatever you are given" in [SKILL.md](../SKILL.md).

## F1 Header block
FW ID: FW-OQA-015 | Framework: Rollback (the prepared route back from a failed change) | Author credit: no single author; the credit line prescribed in the Master section 2, naming the three cross-checked secondary sources | Skill version: v0.1.5 | Master: FW-OQA-015 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. Rollback planning is a standard change and operations practice with no single framework author and no authored primary text. The basis is three secondary sources read first hand on 2026-12-20: ITserva, "What Is a Rollback Plan? Definition, Examples and How It Works" (2026); ITILigence, "Rollback Planning: Controls, Risks and Recovery"; Ovoco, "How to Configure Rollback Plans and Impact Reports in Any Change Management System". No element is presented as an author's verbatim words, no direct quotes are used, and no book or page numbers are claimed.
Scope statement, on the skill's face: this skill produces only the Master's own output, a rollback arrangement for one named change, specified at F3. It records the known-good state, sets the measurable trigger, names the authority and the decision deadline, examines reversibility and the data statement per part, writes the ordered reversal steps, checks the prerequisites, states the rehearsal status, and defines verification and the record. It does not design or approve the change itself, does not run the incident or the root-cause investigation after a recovery, does not choose backup products, and does not design deployment methods. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the recording, checking, rehearsal, and verification steps the framework itself calls for. There is no other addition layer in this skill.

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
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OQA-015` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Rollback plan / ロールバック（元に戻す手順）
- **Subject:** Running and improving
- **Core question:** If it fails, by when must we decide to switch back?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a time line with the change, the last moment to decide and the way back to the last good state; then what can't go back, and the steps back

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
