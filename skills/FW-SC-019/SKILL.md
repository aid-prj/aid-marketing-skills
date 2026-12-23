# SKILL: FW-SC-019 Probability Thinking in Strategy v0.1.2

## F1 Header block
FW ID: FW-SC-019 | Framework: Probability Thinking in Strategy, the superforecasting method of Tetlock and Gardner applied to one named strategic decision | Author credit: Philip E. Tetlock and Dan Gardner, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.2 | Master: FW-SC-019 Master v1.0 (settled 2026-12-20), local file master.md in the lane folder | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: PRIMARY APPENDIX HELD plus cross-checked SECONDARY. The spine is the authors' own appendix, the Ten Commandments for Aspiring Superforecasters, from Superforecasting: The Art and Science of Prediction (Crown, 2015), read first hand in full on the Good Judgment website on 2026-12-20. Book-body material (tournament facts, Brier score mechanics, the fox and hedgehog contrast, the dragonfly eye) rests on two independent secondary summaries that agree with each other and with the appendix, and is marked SECONDARY wherever the Master uses it; no element is presented as the authors' verbatim words beyond short quotes from the appendix actually read, and no page number is claimed. The strategy application is AID's: the authors wrote a forecasting method, and this skill applies it to a named strategic decision; that application is marked [AID] and is never presented as the authors' own strategy framework.
Scope statement, on the skill's face: this skill produces only the Master's own output, a probability estimate for one named strategic decision, specified at F3. It makes the question precise, sets the outside view base rate first, decomposes, weighs the case evidence with stated adjustments, states the rival explanation, gives one fine-grained probability with a range, sets update triggers, and records the estimate for scoring and postmortem. It does not choose the strategy itself, does not set targets or budgets, does not convert the probability into money terms, and never promises an outcome. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the question-sharpening, base-rate-finding, recording, sign-watching, and postmortem steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Philip E. Tetlock and Dan Gardner, Superforecasting: The Art and Science of Prediction, Crown, 2015, ISBN 9780804136709; appendix text read 2026-12-20 on goodjudgment.com ("Ten Commandments for Aspiring Superforecasters", published 2019-02-20, updated 2026-12-07). Cross-checks, SECONDARY: Reading Ants chapter summary of the book, and the GitHub distillation "Superforecasting, Distilled", both read 2026-12-20. Evidence labels: [A] the pinned appendix, [C] a documented case in a source, [I] interpretation, [P] named practitioner material, [AID] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No base rate, probability threshold, or accuracy figure for any business question is supplied by the pinned source, and no run states one; every number in a run comes from its case facts or from the stated arithmetic on them.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：対象の意思決定の名前、決める人の名前、問いの判定日、適用を始める日。
2. 決めること：この問いへの確率の見積もりを使って、進めるか、待つか、やめるかをどう判断するかを一文で書く。やらないことも同じ行に書く。
3. 問いの確定：結果、期限、判定の基準を、曖昧な言葉を使わずに書く。誰が見ても同じ判定ができる形にする。
4. 外の視点：比べる事例の集まり（比較クラス）の名前、その中で結果に届いた割合（分母と分子、出どころ）、この事例がその集まりに入る理由。割合が手元にない場合は「基準割合なし」と書き、数字は推測として明記する。
5. 分解：問いを小さな問いに分けた一覧。各小問に、見込みと、その根拠が手元の事実か推測かを書く。分からない部分は分からないと書く。
6. 内の視点：この事例だけの根拠を、結果に近づくものと遠ざけるものに分けて書き、それぞれの効き目の強さ（強い、ほどほど、弱い）と、基準割合からどれだけ動かすか、その理由を書く。
7. ぶつかる力：逆向きの説明（結果に届かない理由）も書き、それが正しいと分かる兆しを先に挙げる。
8. 確率と幅：細かい刻みの確率を1つと、幅（区間）を書く。決め手になった根拠を1つ挙げる。確率0や100は、判定済みの事実でない限り書かない。
9. 更新と記録：何が起きたら確率をどれだけ直すか（出来事と動かす幅）、見直しの日と担当、結果が出た後の振り返りの項目（問いの記録：日付、問い、確率、判定の基準。振り返り：どこで間違えたか、当たった場合も理由が正しかったか）。振り返りまでが1つの仕事であると明記する。
10. やらないこと：この見積もりで扱わないものを名前で挙げる（例：戦略そのものの選択、目標の数字の設定、結果の保証）。
11. 出典行：最後に次の行をそのまま置く。
出典：Philip E. Tetlock and Dan Gardner『Superforecasting: The Art and Science of Prediction』（Crown、2015年）。予測は、まず似た事例の割合から始め、根拠に合わせて少しずつ直し、結果が出たら振り返る。
<!-- END OUTPUT SPEC -->
The eleven items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 問いは、結果と期限と判定の基準が曖昧さなく書けているか。書けていない場合は、見積もりを出さず、問いを確定する作業を先に置けているか。
2. 比べる事例の集まり（比較クラス）と、その割合（分母と分子、出どころ）が書けているか。ない場合は「基準割合なし」と書き、数字を推測として明記できているか。
3. 外の視点が先に置かれ、その後にこの事例だけの根拠が来ているか。順序が逆になっていないか。
4. 小さな問いへの分解があり、分からない部分が分からないと書けているか。
5. 調整の1つ1つに、根拠と、動かす方向と、動かす幅が書けているか。最後の確率が、基準割合に調整を積み上げた数字と合っているか。
6. 逆向きの説明と、それが正しいと分かる兆しが、先に書けているか。両方の説明に当てはまる根拠を、決め手として扱っていないか。
7. 確率は細かい刻みで1つと、幅が書けているか。判定済みでない問いに0や100を書いていないか。
8. 更新のきっかけ（出来事と動かす幅）、見直しの日と担当が書けているか。記録の項目と、結果の後の振り返りの項目が書けているか。
9. やらないことが名前で挙がっているか。戦略そのものの選択や、結果の保証を、この見積もりの仕事として見せていないか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Strategy selection itself (which market, customer, or offer to pursue; priced here only after another process names the option, never chosen here); expected value and portfolio arithmetic across multiple bets (no output multiplies the probability into money terms or ranks a portfolio); formal Bayesian computation with stated likelihood ratios (the held method prescribes proportional, small-step updating, not a formula, and no output dresses adjustments as computed posteriors); prediction markets and crowd aggregation as a service (team perspective taking is in scope, running a market is not); scenario planning and war-gaming as imported methods (the rival explanation is one strongest counter-account, not a scenario set); targets, budgets, and forecasts of record for accounting (a probability estimate is never issued as a plan number); guaranteed accuracy of any kind (no hit rate, improvement figure, or decision outcome is promised).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output chooses the strategy, sets the sales target, converts the probability into an expected money figure, or promises that the decision will succeed.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing expected value arithmetic, formal Bayesian posteriors, or scenario sets); D11 binds on the eleven F3 items in order, in particular the base rate item and the update and record item; D17 binds on any estimate declared settled without its trail, rival account, and uncertainty marking; D19 binds on invented base rates, invented case facts, and any promised outcome; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not treat the probability as a promise; do not decide from the story before the base rate); at most 2 numbers.
② The framework output: the eleven F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 確率 is 10回やったら何回くらい当たるかを数字にしたもの at first use; 基準割合 is 似た事例全体でうまくいった割合; 比較クラス is 比べる事例の集まり; 振り返り is 結果が出た後に見込みのどこが外れたか確かめること. Where the framework output labels a number a guess or leaves a point open, the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Local custody in this lane: files wait in the lane folder for the coordinator's batch upload worker; this lane uploads nothing.

## Procedure (Master section 7 order)
Triage the question first: clocklike questions are answered by the rule and stop; cloud-like questions are named as such and either stop or proceed only with the number labelled a guess; Goldilocks zone questions continue. Make the question precise: outcome, deadline, resolution criteria, and who judges; until that exists, the output is the work of making it precise and no estimate is issued. Take the outside view before weighing the case story: search for a comparison class, state its rate with numerator, denominator, and source, or write 基準割合なし and mark the number a guess with a widened range. Decompose into sub-questions, marking each knowable or unknowable and exposing the assumptions. Weigh the inside view: case evidence for and against, each with strength, direction, and size of shift; state the rival explanation and the signs that would nudge the estimate toward it; drop adjustments with no case fact behind them; give no weight to evidence the rival account predicts equally well. State the probability: one fine-grained number no finer than the evidence supports, plus a range, with the decisive evidence named; check the number equals the base rate carried through the stated adjustments. Set the update rule: triggers with move sizes, a review date, and an owner; record the estimate in the scoring record at once. After the deadline, score it and run the postmortem on hits and misses alike. Branches: the decider supplies a number first and asks for support, the estimate is rebuilt in the method's order and both numbers are reported with the gap named; the reference class is contested, both classes are stated with their rates and the estimate is given against the more conservative one with the disagreement recorded.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 3 (AID 3, of which 2 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-SC-019-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 3 (MRKTR 3, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
