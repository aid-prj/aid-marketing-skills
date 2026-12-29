---
name: billing-accuracy
legacy_id: FW-OQA-011
version: "0.1.5"
description: "Measure how often and by how much invoices are wrong in one period, rank the causes and check for unbilled work. Use when customers complain about bills or money is missing."
---

# Billing (請求の正確さの測定)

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
FW ID: FW-OQA-011 | Framework: Billing, the measurement of billing accuracy (whether issued invoices match what was agreed and delivered, measured by count and by money, classified by cause, over a fixed window) | Author credit: no single author; the credit is the secondary basis line prescribed in the Master section 2 | Skill version: v0.1.5 | Master: FW-OQA-011 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY basis throughout. Measure, "Measure billing: the B2B SaaS finance leader's guide to KPIs, accuracy, and revenue health" (2026), and Revenue Best Practices, "Invoice Accuracy: Measure Billing Error Rate by Cause" (2026), read first hand and cross-checked, with the accuracy formula confirmed against the Hyperbots glossary, "Billing Accuracy Rate". No primary or authored text exists for this practice and none is claimed; no direct quotes are used; no page numbers are claimed. Where the two lead sources disagree (a vendor target of above 99 percent against no standard rate), the Master follows the no-standard-rate source, and no benchmark appears in this skill as a standard.
Scope statement, on the skill's face: this skill produces only the Master's own output, a billing measurement for one period, specified at F3. It defines what counts as a billing error, computes the count accuracy rate and the dollar error rate with their numbers shown, builds the cause table ranked by money, reports the leakage check on its own line, and names the fix order or the record-keeping step. It does not set prices, write contracts, chase payment, state tax or legal requirements, choose billing software, or promise any accuracy level. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the recording, tagging, reconciling, and re-measuring steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: the three secondary sources named at F1, as recorded with locators (URLs and read date 2026-12-20) in source-gate-v2.md. Evidence labels: [A] the pinned supplied document (not used in this line; no primary is held), [C] a documented case in a source, [I] interpretation, [P] named practitioner material, [Local] local design choice; every substantive rule from the basis sources is labelled [SECONDARY] in the Master. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No threshold, benchmark, or standard rate is supplied by the basis as a standard, and no run states one; every number in a run comes from the case facts or the period's records.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の事業の名前、測る期間、決める人の名前、適用を始める日。
2. 決めること：この期間の請求について何を決めるかを一文で書く（どの原因から直すか、または記録が足りず順位を決められないこと）。やらないことも同じ行に書く。
3. 測る範囲と窓：期間内に発行した請求書の件数と請求総額、訂正を数える窓（発行日から何日までか）、この読みが窓の途中の速報か、窓が閉じた確定値かを書く。分母は期間内に発行した請求書の全件数とし、訂正用の書類は分母に入れない。
4. エラーの定義：エラーとは、発行後に請求上の理由で訂正（クレジット、再発行、金額の直し）が要った請求書のこと。正しい請求への異議と、お客さんの都合による変更はエラーに入れない。エラーの向き（多く請求したか、少なく請求したか）を件ごとに書く。
5. 件数の正確さ：訂正が要らなかった件数 ÷ 発行した全件数 × 100 を、分子と分母の実数と一緒に書く。訂正が要った件数も並べて書く。
6. 金額の誤り率：訂正で動いた金額の合計（向きを問わず絶対値）÷ 請求総額 × 100 を、分子と分母の実数と一緒に書く。訂正金額が記録されていない件がある場合は、率を出さず、その旨と記録されている分だけの金額を書く。
7. 原因別の表：訂正1件ごとに主原因を1つだけ付け、原因ごとに件数、訂正金額、訂正金額全体に占める割合を書く。原因は、契約の取り込み違い、価格表の違い、作業や利用の記録の違い、その他、の4つから付ける。原因が付けられていない件がある場合は、その件数と割合を書き、順位の判断に使えない範囲を明記する。
8. 漏れの照合：納品や作業が済んでいるのに請求していないものがないか、記録と請求を突き合わせた結果を書く。突き合わせをしていない場合は「未実施」と書き、次に実施する手順を置く。漏れの金額は、金額の誤り率には混ぜない。
9. 次の一手：直す順番は件数ではなく訂正金額の大きい原因からとし、担当と期限を書く。目標の数値は、この仕組みからは出さない。事業主が自分で目標を決めた場合は、その旨を書く。
10. 出典行：最後に次の行をそのまま置く。
出典：Billing（請求の正確さの測り方）は二次資料に基づく。Measure『Measure billing: the B2B SaaS finance leader's guide to KPIs, accuracy, and revenue health』（2026年）の5つの測る観点と、Revenue Best Practices『Invoice Accuracy: Measure Billing Error Rate by Cause』の原因別の測り方を照合し、Hyperbots『Billing Accuracy Rate』で計算式を確認した。[SECONDARY basis, see Master section 0.]
END OUTPUT SPEC
The four cause labels in item 7 come from the source and stay. Where その他 holds enough of the corrected money to change the fix order, list what is inside it by the step at which the error entered, using this business's own steps from agreement to invoice, before naming what to fix first.
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. エラーの定義が最初に書けているか。正しい請求への異議と、お客さんの都合による変更が、エラーから外せているか。
2. 測る範囲（発行件数と請求総額）と、訂正を数える窓と、速報か確定値かが書けているか。
3. 件数の正確さが、分子と分母の実数と一緒に書けているか。
4. 金額の誤り率が、分子と分母の実数と一緒に書けているか。訂正金額が未記録の件があるのに率を出していないか。
5. 訂正すべてに主原因が1つだけ付いているか。原因別の表が、件数と訂正金額と割合で書けているか。原因なしの件数と割合が書けているか。
6. 直す順番が、件数ではなく訂正金額の大きさで決まっているか。
7. 漏れの照合の結果が、誤り率とは別の行に書けているか。未実施の場合は、その旨と次の手順が書けているか。照合なしに漏れゼロと書いていないか。
8. 異議が、エラーの件数にも金額にも混ざっていないか。異議は別の行に書けているか。
9. 目標や他社の目安の数字を、達成すべき基準として書いていないか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Pricing and price setting; contract writing and negotiation; payment chasing, dunning, and collection; tax and legal requirements, including the qualified invoice system and consumption tax treatment; billing software selection and automation procurement; cash flow forecasting and financial reporting; staff appraisal; guaranteed outcomes and benchmark targets (no accuracy level or saving is promised, and no external benchmark, including any 99 percent figure, is set as the standard).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output recommends a price, a contract term, a software product, or a collection action, and no output collapses the two rates into one headline percentage.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing pricing advice, collection steps, or tax statements); D11 binds on the ten F3 items in order, in particular both rates with their numbers and the cause table; D17 binds on any cause declared the biggest, or any period declared healthy, without the dollar table and the leakage line behind it; D19 binds on invented counts, amounts, or causes, and on any benchmark presented as a standard; D10 binds on the F3 fields exactly as specified, with no custom dashboard replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not judge by one percentage; do not count a customer's complaint about a correct bill as an error); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 訂正 is 出した後で金額や内容を直すこと at first use; 漏れ is 仕事をしたのに請求そのものをしていないこと; 異議 is お客さんが請求に文句を言うこと（請求が正しい場合もある）. Where the framework output leaves a rate not computable or a check 未実施, the plain layer carries the same openness in plain words.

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
Write the error definition down first, with direction recorded per error; no counting before the definition exists. Fix the period and the correction window, and state whether the read is early or settled. Count the invoices issued, the invoices corrected, and the billed total. Compute the count accuracy rate with its numbers shown; compute the dollar error rate only if every corrected amount is recorded, otherwise show the recorded partial sum and say the rate cannot be computed. Tag every correction with exactly one primary cause from the four labels, build the cause table by count and by dollars, state the untagged share, and stop the ranking where the untagged share could change the order. Run or record the leakage check by reconciling the period's delivery or work records against the invoice list, reported on its own line. Record disputes on their own line, never inside a rate, and time to invoice where the facts supply it. Decide the fix order by error dollars, each fix with an owner and a deadline; where the records cannot support a ranking, the decision is the record-keeping step that makes the next period measurable, named with its owner. Branches: corrections not recorded at all, the output specifies the correction record to keep and labels every rate not computable; the owner asks for one headline percentage, the output gives the two rates and the cause table anyway and states that one number cannot carry the decision.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OQA-011` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Billing accuracy / 請求の正確さ
- **Subject:** Running and improving
- **Core question:** Which billing mistake should we fix first?
- **Template slide count:** 3
- **Visual layout and drawing structure:** 120 small sheets, six of them dark, and the causes ranked by money with a bar for how many and a bar for how much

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
