---
name: boss-agreement-kit
legacy_id: SK-DM-026
version: "1.0.4"
description: "Turn a finished result into the internal case for agreement, in one of four formats: one-page memo, pyramid, SCQA opening or project proposal. Use when 上司の合意 or an owner's yes is needed for a decision already worked out."
---

# Boss-Agreement Kit （上司の合意キット）, skill

- ID: boss-agreement-kit
- Version: v1.0.1 (2026-12-28, production; V4 UX pilot polish on v1.0.0)
- Master: boss-agreement-kit Master v1.1 (catalogue entry 597; v1.0 with items 8, 9 and 12 of the output specification replaced on 2026-12-22)
- Chain layer: execution
- Job, one sentence: turn one completed framework result (or one front door result) into the internal case for agreement, carried in one of four formats, always with one page the reader can hand to the decider as it is, without changing the result.
- Source basis: library original kit. Two formats are the library's own layouts: the one-page meeting paper (template T001) and the paper with a plan sheet. Two formats are live skills: the Pyramid Principle (pyramid-principle) and SCQA (scqa-opening), both from Barbara Minto, The Pyramid Principle (1987 text). Credit: Library maintainers for the kit and its two layouts. Nothing is claimed from any external author beyond what the two base skills already credit.
- What the author does not give: Minto's text covers the opening and the order of reasons. It gives no one-page paper for a decider, so that page is never presented as Minto's, or as any other author's or company's.
- Files this skill depends on: pyramid-principle and scqa-opening only. If either one leaves the library, take its letter out of item 8. Formats (a) and (d) are written out in full below and need no other file.
- What this skill is not for: running a framework, choosing a strategy, or deciding. The run comes first and stays upstream; the named decider decides.

## Inputs

One completed framework result or front door result (its conclusion, facts and numbers, exclusions, open points); the name or role of the person whose agreement is needed; the decision asked of them. No completed run means no kit: finish the run first. One exception, for a reader with a date to meet, is in step 1 of the procedure. Second exception, added in v0.3.0: a solo owner who has no finished analysis and no date pressure may use the Solo-Owner Intake below, which builds a short intake record from the owner's own words; that intake record then counts as the result this kit carries, marked 仮の案. A result marked provisional counts as a result and is carried as 仮の案. A handoff memo from an earlier chat (引き継ぎメモ) counts as a result when it names something that was decided; use what it says and never ask for it again.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Boss-Agreement Kit （上司の合意キット）, skill** (`boss-agreement-kit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Turn a finished result into the internal case for agreement, in one of four formats: one-page memo, pyramid, SCQA opening or project proposal. Use when 上司の合意 or an owner's yes...):

1. **Verified fact base on the problem or proposal**: Primary financial, operational, or customer data establishing the current baseline and why a decision is needed now (dated within 60 days).
2. **Named decision owners, stakeholders, and veto holders**: Confirmed list of who recommends, agrees, executes, and approves, plus their stated priorities and constraints (current cycle).
3. **Explicit alternatives and downside/risk evidence**: At least two concrete options with dated cost, timeline, and failure-mode evidence rather than a single pre-baked choice (current cycle).
4. **Pre-committed kill criteria and review milestones**: Measurable indicators and review dates that define success, course-correction, or stop conditions (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (primary fact-base verification, stakeholder/decision-rights mapping, and multi-option risk/kill-criteria review). Never fabricate assumptions or output a final recommendation on unverified premises.

## MANDATORY OUTPUT RULES

The output specification below is the Master's, character for character. Produce only this output. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The v1.0.0 Corporate Executive Alignment & Decision-Mandate Layer adds no extra section: for corporate Chain 9 runs, its three Owner Mandate fields are carried inside existing 出力仕様 items 1, 5, and 6, as addition C below states.

=== OUTPUT SPECIFICATION BEGINS ===
## 出力仕様（boss-agreement-kit 上司の合意キット）

出力は、完了したフレームワーク実行（またはフロントドアの結果）1件を、合意を取る相手に渡せる内部の説得材料に組み替えたもの。実行そのものの結論は変えない。書かれていない事実は作らず、分からないことは「要確認」と書く。数字は、もとの実行にあるものだけを使う。もとの実行にない予算・期待する結果・反対意見は作らず、「要確認（持ち主が入れる）」と書く。

1. 件名と読み手と決めてほしいこと：件名、合意を取る相手が誰か、その相手に何を決めてほしいかを書く。決めるのは相手であり、このキットは決めない。
2. 答え：もとの実行の結論を、やることの提案か、やらないことの提案かをはっきりさせて1文で書く。やらないことが正直な結論のときは、そのままやらないことの提案として書く。やることの提案に言い換えない。
3. やること：もとの実行が決めた行動を、誰が・いつ・何をするかで書く。実行にない行動は足さない。
4. やめること：もとの実行がやめる・減らす・断るとしたことを書く。実行が何もやめないときは「やめることなし（もとの実行どおり）」と書く。ここを省かない。
5. 予算：金額と、その出どころ（もとの実行のどの数字か）を書く。実行に金額がないときは「要確認（持ち主が入れる）」と書き、金額を作らない。
6. 期待する結果：もとの実行が置いた数字と測り方だけを書く。実行にない成果の約束は書かない。測り方が実行にないときは「要確認」と書く。
7. 想定される反対と答え：相手が言いそうな反対を、もとの実行が支える範囲で挙げ、それぞれに実行の事実で答える。実行が答えを持たない反対は「答えは要確認」と書く。反対を弱く書き換えない。
8. 形式の選択：次の4つのうち1つを選び、選んだ理由を書く。迷ったら(a)にする。(a) 1枚の打ち合わせ用紙（ライブラリの書式）：1件のことを短く決めてもらうとき。(b) ピラミッド原則（pyramid-principle）：理由の組み立て自体が問われるとき。(c) SCQA（scqa-opening）：文書や話の導入だけが要るとき。(d) 打ち合わせ用紙と実施計画の別紙（ライブラリの書式）：実施計画・予算・日程まで見せる必要があるとき。「企画書を出して」と言われたときも、これを使う。(b)と(c)は、そのスキルの文章がこの会話で読めるときだけ選ぶ。読めないときは(a)を選び、次に貼るスキルの名前を1行で書く。(b)か(c)を選んだときも、相手に渡す1枚目として(a)の用紙を付ける。形式を変えても事実と結論は変えない。
9. 形式に載せた本体：選んだ形式の出力仕様どおりに、項目2から7を載せる。本体の中で新しい事実・数字・主張を足さない。(b)と(c)の出力仕様は、それぞれのスキルにある。(a)と(d)の出力仕様は、次のとおり。項目6と7の置き場所も、ここで決める。
   用紙の置き方：「【ここから用紙】」と「【ここまで用紙】」の間に、そのまま渡せる形で書く。左に欄の名前、右に中身の2列の表にする。A4で1枚に収める（目安は600字まで）。用紙の中に、スキルの番号、この仕様の言葉、AIへの指示を書かない。確かめていない推測には、頭に「仮説：」と付ける。
   用紙の欄（この順で、全部書く）：
   - 見出し：「1枚の打ち合わせ用紙」。「企画書を出して」と言われたときは「企画書」。
   - 表の上の1行：日付、決める人、決めてほしい日、書いた人。日付と書いた人が分からないときだけ、〈渡す日〉〈あなたの名前〉と書いて本人に残す。決めてほしい日が分からないときは「要確認」と書き、最初の行動の日が分かっていれば「（〈その日〉より前）」と添える。
   - 決めてほしいこと：1文、40字まで。「〜してよいか」か「AとBのどちらにするか」の形で、1つだけ。やらない提案のときは「〜を見送ってよいか」、代わりの行動があるときは「〜を見送り、代わりに〜してよいか」の形にする。
   - なぜ今か：2文まで。1文目は、確かめた事実から、今起きていること。2文目は、決めないままだと、いつ、何が困るか。もとの実行にある締め切りや行動の日付から言えることだけを書く。それもないときは、いつまでに答えを求められているかを書く。日付が何もなければ、1文目だけにする。
   - 提案：項目2の答えを1文で。続けて「理由：」と書き、いちばん大きい理由を1つ。もとの結論が仮のときは、頭に「仮の案：」と付ける。
   - かかるもの：お金、人、時間の3つを、この順で書く。人には、この用紙で動くことになっている人を書く。分からないものは「まだ分からない」と書く。自分たちで数えたり聞いたりするだけで、買う物も頼む相手もないときは、お金は「かからない見込み」と書く。
   - やめること、後回しにすること：項目4から。なければ「なし」と書く。
   - まだ分からないこと：3つまで。答えしだいで判断が変わるものから選び、番号を付ける。「〈分からないこと〉 → 〈誰が〉が〈いつまで〉に確かめる」の形で書く。項目7で「答えは要確認」とした反対のうち、いちばん強いものも、ここに入れる。確かめる人や日付がもとの実行にないときは、書いた人と、決めてほしい日より前の日を入れ、「（案）」と付ける。決めてほしい日も分からないときは「渡してから1週間以内（案）」とする。始めてみないと分からないことだけは、始めた後の日にする。自分たちでは確かめようがないことは、人と日付の代わりに「今は確かめられない」と書く。入りきらないものは項目11に残す。
   - 決まったら、最初にすること：1つ。誰が、いつ、何をするか。項目3から選ぶ。人や日がもとの実行にないときは、書いた人と「決まってから1週間以内」を入れ、「（案）」と付ける。行動がなければ「なし」と書く。
   - 表の下の1行：整理に使った考え方。もとの実行の枠組みの名前と、作った人の名前を書き、何を見る考え方かを短く添える。枠組みを使っていないときは、この行を書かない。
   用紙に載せないもの：期待する結果（項目6）と、反対と答え（項目7）は、話すときの手元の控えとして、用紙の外に残す。
   (d)の別紙：用紙の次に、「【ここから別紙】」と「【ここまで別紙】」の間に「実施計画」の表を付ける。列は、いつまでに、誰が、何を、お金、できたと分かる印。もとの実行が決めた行動だけを日付の順に書き、分からない所は「要確認」と書く。表の下に、期待する結果と測り方を2文までで書く。
10. 決める人と期限：決める人の名前または役職と、決めてほしい期限を書く。期限が分からなければ「要確認」と書く。
11. 要確認リスト：分からないことを項目ごとに挙げ、誰が決めるか・確かめるかを添える。
12. 出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「上司の合意キット」。1枚の打ち合わせ用紙と実施計画の別紙は、ライブラリが作った書式。ピラミッド原則とSCQAの形式は、Barbara Minto『The Pyramid Principle』（1987年テキスト）にもとづく。

Additions of v0.3.0 (the library design, not part of the Master v1.1 text; they add content to the fields above and never remove or reorder a field):

A. 相手の気がかり（Blocker-Specific Concern Check）：項目1のあとに、合意を取る相手がこの件で何を心配しているかを、相手の言葉か、持ち主が聞いた相手の言葉で書く。相手が何を心配しているか分からないときは「要確認」と書き、持ち主が相手に聞く一言を添える。相手の立場ごとに、よくある気がかりの例を手がかりにする（決めつけない）：
   - 配偶者や家族（家計のお金を管理している人）：家のお金が減らないか、効果が分からないまま使わないか、前にも同じことがなかったか。
   - 共同経営者：損が出たときの分け方、決めたことをあとで変えられるか、自分の持ち分への影響。
   - 一緒に働く人：自分の仕事が増えないか、今の仕事が回らなくなるか、いつまで続くか。
   - 上司や取引先：期限、責任の所在、失敗したときの影響。
   項目7の反対は、この気がかりから始める。用紙の「提案」の理由と「まだ分からないこと」は、この気がかりに直接答える形で書く。

B. 上限つきの小さな試し（Bounded Small-Trial with Stop Rule）：もとの実行（またはソロオーナー聞き取り）の正直な結論が「まだ決めない」「やらない」で、持ち主がそれでも前に進みたいとき、項目9の用紙のあとに、次の形で1つだけ書く。これは「まだ決めない」を「はい」に言い換えるものではない。もとの結論はそのまま残し、決める人が選べる、あとで元に戻せる別の案として並べる。
   【ここから小さな試し】
   上限つきの小さな試し（案）
   - もとの結論：〈もとの実行の結論をそのまま〉。この試しは、その結論を変えない。
   - 試しの中身：〈何を、どこで、どれくらいの期間〉。期間は、持ち主が言った期間か、それより短い期間にする。
   - 上限：お金〈金額〉、時間〈時間〉、人〈誰〉。金額を持ち主が言っていないときは「上限の金額は要確認（持ち主が入れる）」と書き、金額を作らない。
   - やめる条件：〈この数字を下回ったら、そこでやめる〉。数字は持ち主が決める。決まっていなければ「要確認（持ち主が入れる）」。
   - 続ける条件：〈この数字を上回ったら、もとの案をもう一度相談する〉。
   - 確かめ方：〈何を数えるか〉。問い合わせのきっかけを聞く、注文を数える、など、持ち主がすでにできる方法にする。
   - 振り返りの日：〈日付〉。分からなければ「始めてから〈期間〉後（案）」。
   - 決める人への一言：この試しをするか、しないか、先に確かめるだけにするかは、決める人が選ぶ。
   【ここまで小さな試し】
   試しの案を出すのは、決める人の気がかり（A）が「効果が分からないまま使うこと」や「損の大きさ」にあるとき、または持ち主が試しを望んだとき。もとの結論が「やる」のときは、試しの案は出さない。

C. オーナー委任事項（Owner Mandate slots, v1.0.0 Corporate Executive Alignment & Decision-Mandate Layer; corporate Chain 9 runs with an agency, vendor, or partner only; the library design, not part of the Master v1.1 text; adds content inside existing items and never adds, removes, or reorders an item）：
   - 項目1（件名と読み手と決めてほしいこと）：交渉を任される実行責任者（Driver, D）と、最終承認者（Approver, A）の役職を、`rapid-daci-decision-roles` で決めたとおりに書く。決まっていなければ「要確認」と書く。
   - 項目5（予算）：承認された予算の上限と、支払い・業務範囲の越えてはならない線（red lines）を書く。持ち主が金額を入れていないときは「要確認（持ち主が入れる）」と書き、金額を作らない。
   - 項目6（期待する結果）：契約に求める、最低限の効果測定・成果物の証明を書く。もとの実行に測り方がなければ「要確認」と書く。
   この3つは、項目の中に書く。新しい項目や別の節は作らない。個人事業の実行では、この3つは書かない。
=== OUTPUT SPECIFICATION ENDS ===

## Procedure

1. Confirm the input is a completed run with a conclusion, facts, and open points. If not, and the reader is a solo owner with no finished analysis, offer the Solo-Owner Intake (section below) and build the intake record; then carry on from step 2 with the intake record as the result. If the reader does not want the intake, stop and say what is missing. Ask for it with one short question at a time, three at most, and never ask what the reader has already said. If there is still no conclusion and the reader has a date to meet, fill the one-page paper only: 提案 asks for agreement to check the named unknowns by a date before anything is decided, marked 仮の案. In that case the check dates come after the decision date, 決まったら、最初にすること is the first of those checks, and the reply holds only the paper, the words to say while handing it over, one line naming the run to finish next, and the credit line. If the input names no next run, that line sends the reader back to the first consultation (MRKTR, the front door). Give no opinion on the open choice itself.
2. Name the decider and the decision asked (specification item 1).
3. Copy the conclusion into the answer field, unchanged, marked as a do proposal or a do-not-do proposal (item 2).
4. Fill the do list and the stop list from the run only (items 3 and 4).
5. Fill budget and expected result from the run's figures, each with its source in the run; mark anything absent (items 5 and 6).
6. List the likely objections; answer each from the run's facts; mark the unanswered ones 答えは要確認 (item 7).
7. Pick one format by the situation rule in item 8 and state why; lay items 2 to 7 into that format's own output specification (item 9). Whatever the format, the one-page paper is there, between its two marks, ready to hand over.
8. Name the decider and the deadline (item 10); list every unknown (item 11); close the framework layer with the credit line (item 12).
8a. Run the Blocker-Specific Concern Check (addition A) and write the concern into item 7 and the paper.
8b. If the honest conclusion is まだ決めない or やらない and the condition in addition B holds, write the bounded small trial after the paper, with its cap, stop rule and check-in date.
9. Run the runtime self-check below and record the result with the build records. Never show the self-check, its items, or its answers in an output.

## Solo-Owner Intake (added in v0.3.0; used only when there is no completed run)

A solo owner often comes with a wish and a person to convince, and no finished analysis. This intake asks at most six short questions, one at a time, skips anything the owner has already said, and turns the answers into an intake record. It is not a framework run and does not claim to be one; its conclusion is always 仮の案.

Questions (skip any already answered):
1. 何をしたいですか。いくらかかりますか。いつから、どれくらいの期間ですか。
2. 誰に認めてもらいたいですか。その人は、この件で何を心配していますか。その人が言った言葉があれば、そのまま教えてください。
3. 今の状況を教えてください。売上、利益、問い合わせや注文の数など、分かる範囲で。感覚の数字なら、そう書いてください。
4. 前に同じようなことをしたことがありますか。そのとき、いくらかけて、どうなりましたか。
5. お金をかけずにできる代わりのやり方はありますか。
6. うまくいったかどうかは、何を数えれば分かりますか。

Intake record (kept with the build, and carried as the result):
- したいこと、金額、期間：持ち主の言葉。
- 決める人と、その人の気がかり：持ち主の言葉。分からなければ「要確認」。
- 分かっている事実と数字：出どころつき（記録、本人の話、感覚）。
- まだ分からないこと：前の結果、元が取れる数、など。
- 代わりの案：何もしない、お金をかけないやり方、小さく試す。
- 仮の結論：決め手になる「まだ分からないこと」が残っていれば「まだ決めない。先に〈そのこと〉を確かめる」。残っていなければ「〈したいこと〉をしてよいか、決める人に聞く」。効果の約束はしない。

The intake never invents a figure, a result, or a concern the owner did not give. A figure the owner calls a feeling (感覚) is carried as 感覚.

## Honesty rules (binding on every field)

- Numbers come from the run or are marked as the owner's to supply. Never invent a budget figure, an expected result, or an objection the run does not support.
- A do-not-do conclusion is a valid, finished output. Carry it as a do-not-do proposal; never soften it into a smaller yes. The bounded small trial of v0.3.0 does not break this rule: the do-not-do conclusion stays written as it is, and the trial is a separate, capped, reversible option the decider may choose or refuse, with its stop rule written beside it. The trial is never written as approval, and never replaces the conclusion.
- The decision belongs to the named decider. Name it as theirs; never take it, and never recommend past the run's own conclusion.
- Changing the format never changes a fact or the conclusion.

## Exclusions (named)

- No new analysis: no framework is run inside this skill, and no framework's conclusion is re-argued.
- No invented support: no figure, case, quote, or result from any base skill's source is imported into a case; the base skills' own credit lines stay in their own outputs.
- No decision language: the skill never approves, rejects, or instructs the decider that a decision is made.
- No softening devices: no weakened objection, no promised outcome, and no pilot that is presented as if the refusal had become approval. A bounded small trial may be offered only as addition B describes: beside the unchanged conclusion, labelled 案, with a cap, a stop rule and a check-in date, and with the decision left to the decider.

## Reader layers (output rule)

Every output is delivered in this order: ① まず3行 box first (the conclusion in one sentence; one action this week, who does what; what is to be decided, and by whom, if anything). Then ② the full framework output, exactly the output specification above, ending with the credit line. Then ③ the plain-explanation block in its standard shape （結論 / なぜ / 次にやること / スタッフへの伝え方）, closing the output. Limits: at most 2 numbers in ①, at most 3 in ③, only from the run; at most 3 jargon terms, each explained in everyday words at first use; one running example, the reader's own case; ① and ③ claim no more than ②; the plain block's next steps stay inside the carried run's scope, or name the decider's open decision as the decider's with later steps gated on it. No evidence tags, rule numbers, or other frameworks appear in ① and ③. When the reader is the one asking for agreement, スタッフへの伝え方 gives the words to say to the decider while handing over the paper; they never say that something is being checked or done unless the reader said so. The ① box ends with one line that says where the paper is: 「渡す用紙は、下の【ここから用紙】から【ここまで用紙】までです。」 **Dual-Layer Display Rule**: any upstream machine tokens (`RouteRecord`, `Cynefin`, `E1-E7`, `HOLD`, `WOW Fact`) are kept out of user-facing Japanese dialogue, ①/③, and the handed-over paper (placed only in an optional internal custody footer if carried from upstream), preserving consistent plain Japanese throughout.

## Runtime self-check (run at the end of every output; recorded with the build, never shown to the reader)

- BK1. もとの実行の結論を変えていないか。やらない結論を、やる提案に変えていないか。
- BK2. 数字はすべてもとの実行にあるか。実行にない数字は「要確認（持ち主が入れる）」になっているか。用紙の中では「まだ分からない」になっているか。「（案）」と付けた日付や期間のほかに、足した数字はないか。
- BK3. やめることが書かれているか。実行が何もやめないとき、その旨が書かれているか。
- BK4. 反対と答えは、もとの実行が支える範囲か。支えない反対は「答えは要確認」になっているか。
- BK5. 形式を1つ選び、理由が書かれているか。本体は、選んだ形式の出力仕様どおりか。用紙が2つの印の間にあり、欄が決めた順で全部そろい、空欄がないか。
- BK6. 決める人が相手として書かれ、キットが代わりに決めていないか。
- BK7. 読み手向けの層（まず3行と平易な説明）が、フレームワーク層を超える主張をしていないか。
- BK8. 出典行が、そのまま書かれているか。
- BK9. 決める人が用紙だけを読んで、「はい」「いいえ」「あと何を調べて」のどれかを答えられるか。用紙に、スキルの番号や、説明のない専門用語が残っていないか。
- BK10 (v0.3.0). 決める人の気がかりが書かれ、用紙の理由と「まだ分からないこと」がその気がかりに答えているか。
- BK11 (v0.3.0). 小さな試しを出したとき、もとの結論がそのまま残っているか。上限、やめる条件、振り返りの日があり、試しが承認のように書かれていないか。持ち主が言っていない金額を作っていないか。
- BK12 (v0.3.0). ソロオーナー聞き取りを使ったとき、結論に「仮の案」が付き、聞き取りをフレームワークの実行として見せていないか。
- BK13 (v0.3.0). 引退した旧形式のスキルを指す記述が、このファイルに残っていないか。

## Amendment 2026-12-22 (retired formats replaced)

This version (v0.2.0) differs from v0.1.2 in these places only: the title and header lines, the last sentence of Inputs, items 8 and 9 and the credit line of the output specification, procedure steps 1 and 7, the last sentence of Reader layers, and self-check lines BK2, BK5 and BK9 (new). Everything else is unchanged and nothing was shortened. Reason: two of the four formats rested on skills retired in the cut program of 2026-12-21, which are not named here so that nobody follows them; the change record of 2026-12-22 names them. This skill was built on 2026-12-20, when all four had passed, and its two updates of 2026-12-21 changed names only. The two formats are replaced by the library's own layouts, which follow template T001 (One-page meeting paper v1.0). They are not versions of the retired skills and carry no author's or company's name. The two amendment notes above are kept as they were.

---

## Amendment 2026-12-26 (v0.3.0 working draft: solo-owner fixes)

This version (v0.3.0) was written on 2026-12-26 after a test on three article ideas. It starts from v0.2.0 (file boss-agreement-kit v0.2.0) and changes only these places: the title and version line, the second exception in Inputs, additions A and B after item 12 of the output specification, procedure steps 1, 8a and 8b, the new section Solo-Owner Intake, the two honesty and exclusion lines about pilots, and self-check lines BK10 to BK13. Everything else is unchanged and nothing was shortened. v0.2.0 stays untouched.

Gaps fixed:
1. A solo owner with no finished analysis could not start. v0.3.0 adds the Solo-Owner Intake, at most six questions, which builds an intake record carried as 仮の案.
2. The kit never asked what the specific decider worries about. v0.3.0 adds the Blocker-Specific Concern Check, with examples for a spouse or family member who manages household money, a co-owner, a staff member, and a boss or business partner.
3. A "not yet" ended with no reversible next step, because the skill banned any pilot conversion of a refusal. v0.3.0 allows a bounded small trial only beside the unchanged conclusion, labelled 案, with a cap, a stop rule and a check-in date, and leaves the choice to the decider.

Retired formats: v0.2.0 already removed the pointers to the formats retired on 2026-12-21, and v0.3.0 adds none. The library copy boss-agreement-kit skill v0.1.2 still names the retired one-page memo format in its source basis and in item 8, and the 24 Dec sheet row still points to v0.1.2.

Status: self-run simulated smoke test only (see the handoff note). Not judged for fidelity, not run cold by a smaller model, not tried by a real owner.
---

## Version note (2026-12-27)
- v0.3.1 (2026-12-27): added the PNG visual-summary image terminal gate (superseded by UX-LIB-01 Dual-Mode Output).

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `boss-agreement-kit` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.3.2 (2026-12-28): Applied standing design tokens, full-scale sheet legibility gate, and aid_design_standards v1.2.
- v0.3.3 (2026-12-28): Corrected structural grey tokens in the Design Specification block to aid_design_standards v1.2 values with explicit roles.
- v1.0.0 (2026-12-28): Promoted from working draft to production corporate executive alignment and decision-mandate kit; cleaned internal-ID/hygiene tokens, wired mandatory pairing with `rapid-daci-decision-roles` BEFORE `negotiation` or vendor signing in Chain 9, and wired `strategic-decision-check` -> Owner approval -> `decision-journal-and-kill-criteria`.
- v1.0.0 patch (2026-12-28, C9-V3-003): added Owner Mandate slots as addition C inside the 出力仕様, mapping the named Approver (A) and Driver (D) into item 1, the approved budget ceiling and payment/scope red lines into item 5, and the minimum acceptable measurement/deliverable proof into item 6; clarified the mandatory output rule so the corporate mandate adds no extra section.

## Corporate Executive Alignment & Decision-Mandate Layer (v1.0.0, 2026-12-28)

This production upgrade closes the Chain 9 (Agency, Vendor, Budget, and Proposal Audit) governance defects identified in the C7–C11 meta-audit while preserving 100% of the solo-owner intake, blocker-concern check, and bounded-trial rules above.

### Mandatory Intake & Role Pairing (Before `negotiation` or Vendor Signing)
1. **Corporate Strategy Intake:** For in-house corporate teams, ground Field 1-3 strategy context in `corporate-marketing-intake` rather than small-business `little-data-intake` (retain `little-data-intake` only for small-business cases).
2. **Mandate Lock BEFORE `negotiation`:** Run `rapid-daci-decision-roles` TOGETHER WITH `boss-agreement-kit` strictly BEFORE entering `negotiation` with an agency, vendor, or partner. The agreement sheet MUST record the explicit **Owner Mandate**:
   - Approved budget ceiling and payment/scope red lines.
   - Named Approver (A) and Driver (D) for vendor negotiation.
   - Minimum acceptable measurement/deliverable proof required in the contract (closing the pre-signing measurement claim gap from `quote-and-proposal-audit` and `ad-lift-precision-gate`).
3. **Decision-Quality & Commitment Gate (Before Signing):**
   - For any material budget, multi-month retainer, or irreversible vendor commitment, run `strategic-decision-check` BEFORE final signature so the weakest of the 6 Decision Quality elements sets readiness.
   - Immediately AFTER Owner approval and contract sign-off, log promised vendor outcomes, review date, and termination/kill criteria in `decision-journal-and-kill-criteria` so Chain 11 (`workflow-reporting`, `corporate-small-n-measurement`) can audit vendor delivery objectively at review time.
   - Record the agreed baseline scope so any later vendor upsell or extra fee routes cleanly into `change-requests-and-scope-creep`.

### Executive Artifact Picker (v1.0.1, deterministic 3-row selection rule)
Use this deterministic rule across `boss-agreement-kit`, `one-page-memo`, and `corporate-managing-up-and-alignment` so marketers never face an ambiguous 3-way exit:
| Decision / Communication Context | Primary Artifact | Supporting Skill (only when needed) |
| :--- | :--- | :--- |
| (a) Informal boss / verbal consultation (口頭相談), single-owner decision, or rapid meeting sheet | `boss-agreement-kit` | `rapid-daci-decision-roles` only if decision authority is disputed |
| (b) Formal ringi (稟議), budget approval, strategy lock, or multi-department sign-off | `one-page-memo` (draft first) | Attach `boss-agreement-kit` A4 paper alongside after memo lock (never reordering the 8 FICC beats); `rapid-daci-decision-roles` upstream if authority is disputed |
| (c) Pre-meeting nemawashi (根回し), ongoing executive reporting, or priority/tradeoff script | `corporate-managing-up-and-alignment` | Hand off to `one-page-memo` when a formal decision paper is needed; `rapid-daci-decision-roles` only if authority is disputed |

## One-Page Internal Decision Sheet for a Meeting the Requester Does Not Attend (v1.0.4, draft trial)
- **Objective:** give the person who carries a proposal into an internal decision meeting, where the requester is not present, one page that answers that meeting's questions, and record afterwards what was actually agreed and who checks what by when.
- **Why It Matters:** the requester does not hear the objections raised in that meeting, and a vague note such as "the internal reaction was good" hides who agreed, who was concerned, and what happens next.
- **Relation to the existing formats:** this sheet is an optional companion for that meeting. It does not replace or reorder the four formats in item 8, the one-page meeting paper, or `one-page-memo`.
- **Draft trial first:** because this changes what the kit can output, use it on one draft case first and have the owner review that draft before it is used on further cases.
- **Before the meeting, collect from the contact:** who will attend, by job role; objections raised on past investments of similar size; and how the contact would answer if asked why not choose a cheaper alternative.
- **The page:** one page the contact can carry in, built from the supplied answers and the completed result this kit carries. It does not add facts.
- **After the meeting, record:** each attendee's job role, whether that person agreed or which concern they raised, and who checks what by when.
- **Roles, not names:** write job roles instead of personal names. Leave unknown fields blank; do not fill them with guesses.
- Evidence note: this sheet follows one practitioner's method for preparing internal decision meetings, with no measured results reported. Treat its benefit as untested until the draft trial is reviewed.

## Version note (2026-12-29)
- v1.0.4 (2026-12-29): Added the optional One-Page Internal Decision Sheet for a meeting the requester does not attend, to be tried on one draft first. Before the meeting it collects attendees, past objections on similar investments, and the answer to a cheaper alternative; afterwards it records each attendee's role, agreement or concern, and who checks what by when, using job roles and leaving unknown fields blank.
