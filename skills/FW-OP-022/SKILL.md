# FW-OP-022 skill v0.1.2: Price Waterfall

- Framework: Price Waterfall (the pocket price waterfall), FW-OP-022
- Authors: Michael V. Marn and Robert L. Rosiello (1992), and Michael V. Marn, Eric V. Roegner and Craig C. Zawada (2003), in the exact form the Master prescribes: Marn and Rosiello『Managing Price, Gaining Profit』(1992年) and Marn, Roegner and Zawada『The Power of Pricing』(2003年)
- Skill version: v0.1.2
- Master: FW-OP-022 Master v1.0 (settled 2026-12-20), local text at internal/fidelity-queue/expansion-work/FW-OP-022/master.md. Master Doc ID: not held in the local record (Drive upload owed to the coordinator's batch worker).
- Source pin: held primary, the full text of Marn, Roegner and Zawada, "The power of pricing", The McKinsey Quarterly 2003 Number 1, pages 28 to 36, read in full on 2026-12-20, for the waterfall's definition, the three price points, the element catalogue, the band, pocket margin, element governance, and the lighting supplier and tempered glass cases [A]; cross-checked secondary for the 1992 Harvard Business Review article's specifics (the linoleum worked example and its figures, the 1992 leverage figure, the average invoice to pocket drops), from the publisher's article page and catalogue record [SECONDARY], an independent framework summary [SECONDARY], and corroborating summaries [SECONDARY]. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.

## What this skill does

Given one product and a stated period of its transactions, it builds the price waterfall from the transaction records: list price, invoice price, and pocket price, with every on-invoice and off-invoice element named and traced; it reads the pocket price band across transactions; where product costs or the cost to serve vary by account, it continues to the pocket margin; and it produces the fix order for the leak elements, ending with the prescribed credit line. Where an off-invoice record is missing, the output states the pocket price as not yet computable, names the missing elements, and designs the record keeping fix instead of estimating. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (pulling the records, checking an element against its rule, recomputing the waterfall next period).

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。金額はすべて、取引の記録に結びつけて書く。記録がない要素は、推測で埋めず「データなし」と書く。

1. 対象行：対象の商品名と、集計した期間と、取引の件数を一文で書く。決める人の名前。金額の単位（1個あたり、1取引あたりなど）を書く。
2. 価格の3点：定価（基準価格）、請求書価格、手元価格を、金額と定価を100とした割合で書く。手元価格がまだ計算できない場合は、その旨と、計算できない理由を書く。
3. 請求書に載る値引き：定価から請求書価格までの値引きを、要素ごとに名前と金額と割合で書く。要素は、請求書に実際に載っているものだけを挙げる。
4. 請求書に載らない漏れ：請求書価格から手元価格までの要素を、名前と金額と割合で書く。記録が会社全体の合計しかない要素は、その旨と、取引ごとに分ける方法を書く。記録自体がない要素は「データなし」と書く。
5. 手元価格の幅：同じ商品の取引ごとの手元価格について、一番低い取引と一番高い取引、売れた量の偏りを書く。取引ごとの記録がそろっていない場合は「幅はまだ作れない」と書き、足りない記録を書く。
6. 手元利益（必要な場合だけ）：商品の原価や、客先ごとに違う手間賃が取引ごとに違う場合にだけ、手元価格から直接の原価とその客先のための費用を引いた手元利益を書き、損が出始める境目の数字（根拠を書く）と、それを下回る売上の割合を書く。原価の記録がない場合は「計算できない」と書く。原価がほぼ一様な場合は、その旨を書いて、この項は手元価格で足りるとする。
7. 漏れの見立て：どの要素が大きく、どの客や取引に偏っているかを書く。客の大きさと値引きの大きさが食い違っている場合は、その客を名前で挙げる。幅が広いこと自体は悪いことと書いてはいけない。
8. 直す順番と決まり：要素ごとに、やめる、上限を決める、承認を必要にする、別料金にする、のどれで直すかを書く。値引きの決まりと、客の大きさや種類ごとの手元価格の目標があるかどうかも書く。定価そのものの値上げや値下げを、直し方として書いてはいけない。
9. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、請求書価格だけで判断すること、平均の手元価格だけで幅を見ないこと、の2つは毎回挙げる。
10. 出典行：最後に次の行をそのまま置く。
出典：Marn and Rosiello『Managing Price, Gaining Profit』（1992年）と Marn, Roegner and Zawada『The Power of Pricing』（2003年）の価格ウォーターフォールに基づく。

## Element definitions (Master section 3, binding)

- Standard list price （定価）: the price list figure the waterfall starts from, set to 100 [A].
- On-invoice elements （請求書に載る値引き）: deductions itemized on the invoice itself: standard, special, large volume, promotional, and end-customer discounts, and on-invoice promotions [A].
- Invoice price （請求書価格）: list price minus the on-invoice elements; the figure this framework says must never be judged by [A].
- Off-invoice elements （請求書に載らない漏れ）: cash discounts, receivables carrying cost, annual volume bonuses and rebates, cooperative advertising, merchandising allowances, off-invoice promotions, freight, consignment cost, market-development funds, on-line order discounts, performance penalties, slotting allowances, stocking allowances [A, the authors' catalogue].
- Pocket price （手元価格）: invoice price minus the off-invoice elements; the revenue actually kept from the transaction [A].
- Pocket price band （手元価格の幅）: the distribution of pocket prices across all transactions of the one product in the period; built only from per transaction pocket prices, never from the average [A].
- Pocket margin （手元利益）: pocket price minus direct product costs and the costs incurred specifically to serve the individual account; computed only where those costs vary by account; where costs are uniform, pocket price is an adequate measure [A].
- Element policies and targets （決まりと目標）: each standard element carries an objective, accountability, and controls; discounting rules; and explicit pocket price targets by account size, type, and segment [A].

## Governing principles (binding)

- Judge by the pocket price: no customer, product, or transaction is judged by its invoice price, because the decisive leaks sit beyond the invoice and never appear on it [A, page 31].
- Records or honest gaps: every amount traces to a named record; a company wide total is entered as a total with the split owed; an element with no record is データなし and is never estimated [Master sections 3 and 7].
- The band, not only the average: the average waterfall and the per transaction band are both reported; a wide band is read against account facts, never written as bad in itself [A, pages 32 to 33].

## Exclusions (named, Master section 13.3)

- Setting or changing the list price.
- Judging a customer, a salesperson, or a product by invoice price.
- Averaging: reporting one average realized price without the band.
- Estimating a missing element to complete the picture.
- Cost plus pricing and competitor matching pricing as this framework's method.
- Value based pricing and the value map as a named method.
- Discount campaigns and volume drives proposed as the repair for a leak.
- Presenting the authors' case results (the 51 percent and 60 percent operating profit figures, the 8 percent leverage figure) as a new business's expected results.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 10 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: pulling the records, checking elements against their rules, recomputing next period), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the governing principles, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: Muse.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-OP-022-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
