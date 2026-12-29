## Worked example (架空の例：teaching only, never a test case)

Case facts: ヨルノマメ is a decaffeinated drip-bag coffee sold by online subscription. 20,000 subscribers pay ¥1,000/month. Decaf coffee category: ¥20.0bn/year, growing 8%/year. Evening non-coffee hot drinks (herbal tea, rooibos, barley tea bags): ¥60.0bn/year, flat. 60% of subscribers drink it after 8 pm (12-month retention: 65%). 45% joined during pregnancy/nursing (70% cancel within 12 months). Before subscribing, evening drinkers were: 55% herbal/barley tea at night, 30% regular coffee given up at night, 15% another decaf. Holds a 5-year exclusive contract with the only domestic water-process decaffeination plant; others import pre-decaffeinated beans. Blind test (n=300 regular-coffee drinkers): 62% could not tell it from regular coffee. Objective: ¥480m sales in 3 years. No purpose supplied.

Error 1 (F7, F10–F13, F15): 競合・収益源: other decaf brands. ターゲット: health-conscious women 30s–40s. ベネフィット: caffeine-free peace of mind. 独自機能・資源: careful roasting. (Fails: unlinked, generic, demographic, ignores 70% churn group, no figures, skips all audits/verdict/summary table.)

Error 2 (F8, F9): "Source of growth: unresolved; research needed. Target: unresolved..." (Fails: refuses to decide despite sufficient facts.)

Corrected loop (abbreviated model showing all required blocks):

* Arithmetic: Current sales = 20,000 × ¥1,000 × 12 = ¥240m (1.2% of ¥20.0bn). Decaf in 3 years = ¥20.0bn × 1.08³ = ¥25.19bn. Holding 1.2% = ¥302m. Gap = ¥480m − ¥302m = ¥178m (~14,800 net new subscribers beyond category growth at ¥12,000/yr).
* E1–E7: E1 holds if exclusivity renewed / no 2nd plant opens (weakest); E2 holds (62% blind-test parity); E3 holds for base / holds if tea cohorts match 65% retention; E4 holds (55% tea + 30% foregone coffee = 85%); E5 holds (P shifts market to "evening cup"); E6 N/A (single autonomous layer); E7 holds (started at C to size ¥178m gap).
* V1–V5: V1 Yes; V2 Yes; V3 Yes; V4 Yes; V5 Yes.
* Verdict: PROVISIONALLY COHERENT - COMMIT WITH CONDITIONS. Strongest: E2 (62% blind test). Weakest: E1 (5-year exclusivity expiry). Confidence: Medium. Reopening trigger: contract renewal terms or evening-tea cohort month-3 retention.
* Final Summary Table: Summarizes P (proposed), C (evening hot drinks, 0.30% of ¥60.0bn), R (5-year water-process contract), B (real coffee taste at night, sleep intact), T (stopped drinking coffee after 8 pm due to sleep).
* Plain-explanation block (the library):
   * 結論： 夜のコーヒーを我慢している人に向けて、「睡眠を邪魔しない本物のコーヒー」を、夜のお茶の市場から取りにいく。
   * なぜ： カフェインレス市場の中で戦うより、夜の温かい飲み物全体（600億円）の方が大きく、0.3%取るだけで目標に届くため。また、妊娠中の顧客は1年以内に7割が辞めるのに対し、夜に飲む顧客は65%が続けているため。
   * 次にやること： ①国内唯一の抽出工場との5年独占契約の更新条件を確認する。②夜にお茶を買っている人向けに初回募集を行い、3か月後の継続率を測る。③夜に飲む顧客の12か月以降の継続率データを出す。
   * スタッフへの伝え方： 「うちは『カフェインレスがほしい人』ではなく、『夜でも本物のコーヒーを飲みたいのに我慢している人』に売ります。強みは国内唯一の工場との独占契約による味で、比べる相手は他のカフェインレスではなく夜のお茶です。まずは契約の更新条件と、お茶から移ってきた人の継続率を確かめます。」
