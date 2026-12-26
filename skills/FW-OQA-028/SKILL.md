# SKILL: FW-OQA-028 Profit per Owner Hour and Plowhorse Check (オーナー1時間あたりの利益と、忙しいのに残らない商品の見直し) v0.1.0 (WORKING DRAFT)

Status: WORKING DRAFT v0.1.0. New skill, not in the library. Official FW ID: FW-OQA-028.

## F1 Header block

- ID: FW-OQA-028
- Working name: Profit per Owner Hour and Plowhorse Check. Japanese working name: オーナー1時間あたりの利益と、忙しいのに残らない商品の見直し.
- Author credit: AID only, in the credit line at F3. The words "Plowhorse" and menu engineering come from restaurant menu analysis practice; this draft does not claim an author's wording and names no book as its source.
- Skill version: v0.1.0 DRAFT (2026-12-26).
- Companion to: FW-OQA-017 Theory of Constraints v0.2.0, addition M. When FW-OQA-017 finds that the owner's own hours are the constraint across several products or channels, this draft takes the ranking further to a keep, reprice, trim or close recommendation with a small test first.
- Job of this skill: for one owner who runs several products, menu items or sales channels, compare them by the money left per hour of the owner's own time, find the Plowhorse (busy, many owner hours, low money left per hour), check what would be lost by changing it, and give one recommendation per item with a small test first.
- Scope statement: one business, the owner's own rough weekly figures. Not full bookkeeping, not tax, not price setting beyond a test, not a promise of any profit.

## F2 Evidence discipline

Figures come only from the owner's own numbers, marked as recorded, as the owner's estimate, or as a feeling (感覚). A missing figure is written 要確認, with what the owner would count to get it. No figure is invented. Shared work (making the product, buying, bookkeeping) is not split across items unless the owner gives a split; it is listed separately. No result is promised.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：事業の名前、比べる商品・メニュー・売り方、決める人、週に働ける時間。
2. 表：商品・メニュー・売り方ごとに、次の列を並べる。
   | 商品・売り方 | 週の売上 | 週に手元に残るお金 | 週の本人の時間 | 本人1時間あたりに残るお金 | 忙しさ |
   - 週に手元に残るお金：売上から、材料、包装、手数料、その売り方にかかる費用（店の家賃など）を引いたもの。本人の数字。
   - 本人1時間あたりに残るお金 ＝ 週に手元に残るお金 ÷ 週の本人の時間。
   - 忙しさ：売れた数や、本人が「忙しい」と言ったかどうか。
   - 共通の作業の時間は、表の下に別に書く。
   - 数字がない欄は「要確認」と書く。
3. 並び：本人1時間あたりに残るお金の大きい順に並べる。全体の平均（共通の作業を除いた、手元に残るお金の合計 ÷ 本人の時間の合計）も書き、平均より上か下かを書く。
4. 忙しいのに残らないもの（Plowhorse）：本人の時間が多く、忙しく見えるのに、1時間あたりが平均より小さいものを名前で挙げる。なければ「なし」と書く。
5. 変えるときの条件：見直す候補ごとに、次を確かめる。分からないものは「要確認」。
   - 資金繰り：その売り方を減らしても、月々の支払いが回るか。
   - 固定費：減らしても残る費用（店の家賃、契約など）。
   - 常連のお客さん：その売り方で買っている常連が、ほかの売り方でも買うか。
   - ほかの売り方への影響：店があることで卸やネット販売が増えているか。
   - 空いた時間の行き先：空いた時間を、1時間あたりが大きい売り方に回せるか。回せる相手に、受けられる注文があるか。
6. おすすめ：商品・売り方ごとに、次の4つのうち1つを選び、理由を1文で書く。
   - 残す：1時間あたりが大きく、変える理由がない。
   - 値上げする：忙しくはあるが、値段を上げれば1時間あたりが上がる見込みがある。値段は試しで確かめる。
   - 減らす：時間や日数、品ぞろえを減らして、空いた時間をほかに回す。
   - やめる：1時間あたりが小さく、変えるときの条件を確かめても続ける理由がない。
   条件が「要確認」のものは、「やめる」ではなく「減らす」か「小さな試し」にする。
7. 先に行う小さな試し：おすすめごとに、1つ。期間、変える範囲（例：週のうち1日だけ）、数えるもの、やめる条件、振り返りの日。期間や範囲を本人が決めていなければ「（案）」を付ける。
8. やらないこと：売上や忙しさだけで決めること。数字を作ること。利益の約束。共通の作業の時間を根拠なく分けること。
9. 記録の項目：日付、表の数字と出どころ、並び、忙しいのに残らないもの、変えるときの条件、おすすめ、試しの結果、次に見直す日。
10. 出典行：最後に次の1行をそのまま書く。
出典：AID「オーナー1時間あたりの利益と、忙しいのに残らない商品の見直し」作業用の下書き v0.1.0（2026-12-26）。AIDが小さな事業の時間の使い方を見直すために組み立てたもので、特定の著者の方法ではない。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

1. 表の数字はすべて本人の数字か。ないものは「要確認」か。
2. 1時間あたりの割り算が、表の数字と合っているか。
3. 忙しいのに残らないものが、時間の多さと1時間あたりの小ささの両方で挙がっているか。
4. 変えるときの条件（資金繰り、固定費、常連、ほかの売り方への影響、空いた時間の行き先）が書けているか。
5. 条件が「要確認」のものを「やめる」にしていないか。
6. おすすめごとに小さな試しがあり、期間、範囲、数えるもの、やめる条件、振り返りの日があるか。
7. 利益を約束していないか。
8. 出典行がそのまま最後にあるか。

## F5 Exclusions

Full bookkeeping and tax; throughput accounting as an accounting method; menu engineering scoring by popularity and margin without owner hours; price decisions beyond a test; promises of profit or savings.

## F6 No additions rule

The skill produces only the output of F3, in the reader layers of F8.

## F7 Deviation classes

D6 unexplained jargon; D10 custom fields instead of the specified ones; D19 invented figures; D21 internal labels leaking into reader output.

## F8 Reader layers

① まず3行 first: the recommendation in one sentence; one action this week; what the owner decides. At most 2 numbers.
② The full output of F3, ending with the credit line.
③ 平易な説明: 結論, なぜ, 次にやること, スタッフへの伝え方, よくある心配と答え. Hard terms are explained at first use: 本人1時間あたりに残るお金 is 自分が1時間働いたときに手元に残るお金; 忙しいのに残らないもの is 手間は多いのに、時間のわりに利益が少ないもの. No claim beyond ②.

## F9 Internal self-check gate

Before an output is shared, it is checked against F3, F4, F5 and F8, and the result is kept with the build.

## F10 Test hooks

Test cases are kept beside this file. The first test is the synthetic solo ice cream maker case of 2026-12-26.

## F11 No leakage

Internal tags, rule numbers and builder notes never appear in reader output.

## F12 Custody

Every change is a new version saved as a new file beside the old. This draft waits in AID / Working for Claude and Muse.

## Procedure

1. List the products, menu items or channels, and the owner's weekly hours limit.
2. For each, write weekly sales, weekly money left, weekly owner hours, and how busy it is.
3. Divide money left by owner hours; rank; compute the average.
4. Name the Plowhorse: many owner hours and busy, but below the average per hour.
5. Check the transition conditions for each candidate.
6. Choose keep, reprice, trim or close, with the reason.
7. Write one small test per recommendation, with a stop rule and a check-in date.
8. Run the self-check.
