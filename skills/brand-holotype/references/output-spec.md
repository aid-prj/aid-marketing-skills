# Output specification (moved word for word from SKILL.md, 2026-12-31; part of the skill)

## F3. MANDATORY OUTPUT RULES (Verbatim from Working Framework Master v0.3, Part 2 Finished output)
以下は Master v0.3 の Finished output 仕様の逐語コピーである（要約・言い換え・並べ替え禁止）。

2. Finished output
[Local] 受領者には八項目の短い定義、別ノートに出所・日付・範囲・仮説・未確認・見直し条件を渡す。必須の証拠が欠けた時は「未確認」を有効な状態として残す。
| Field | Type | Allowed unknowns | Dependencies | Next decision | Tag |
| --- | --- | --- | --- | --- | --- |
| A01 Purpose／大義 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [Local] |
| A02 Market / Competition／市場・競合 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [Local] |
| A03 Target consumer／ターゲット消費者 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E5 | 何を約束・保持・再確認するか | [Local] |
| A04 Benefit／ベネフィット | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E1・E6 | 何を約束・保持・再確認するか | [Local] |
| A05 Equity／エクイティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E2・E4 | 何を約束・保持・再確認するか | [Local] |
| A06 Personality／パーソナリティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E3 | 何を約束・保持・再確認するか | [Local] |
| A07 Icons／アイコン | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [Local] |
| A08 Function / Performance／機能・性能 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [Local] |
[Local] 下表は著者の本文順を別に保持するcrosswalk。番号の読み替えは表示上の対応で、著者が示した記入順・因果順ではない。本文順のロケータはS1–S5。Quote gateは全行HOLD。
| Author order | Published Japanese term | library display order | Boundary |
| --- | --- | --- | --- |
| [A] ① A01 | 大義 | ① | [Local] Purposeを親にVMVを置く表示。S1の呼称の揺れ・Role条件を別注記。 | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| [A] ② A02 | 市場・競合 | ② | [Local] 両方の視点を同じ箱で区別。 |
| [A] ③ A03 | ターゲット消費者 | ③ | [Local] 必要を先に書く表示は別の設計判断。 |
| [A] ④ A04 | ベネフィット | ④ | [Local] 仮説・実測を区別。 |
| [A] ⑤ A05 | エクイティ | ⑥ | [Local] 現在・借用／目標を分ける。 |
| [A] ⑥ A06 | パーソナリティ | ⑦ | [Local] 振る舞いとして短文化。 |
| [A] ⑦ A07 | アイコン | ⑧ | [Local] 候補と既存を分ける。 |
| [A] ⑧ A08 | 機能・性能 | ⑤ | [Local] 著者の番号と同じとしない。 |
[A] 大義の説明にはPurpose、Vision、Mission、Values、Roleが記述され、会社ごとのVision／Mission呼称の入替えと、複数ブランドでのRoleの用途がある（S1）。
[Local] ライブラリ表示は①大義の中にVision／Mission／Valuesを置く。これを唯一の著者階層としない。内部ミッションは別の私的参照に残し、対外の八箱へ転載しない。Roleを無条件に捏造せず、portfolioがあるか確認する。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[Local] Blank template（各欄の初期状態は未確認、空欄は使わない）：
| Field | Compact value | Notes / evidence |
| --- | --- | --- |
| [Local] A01 Purpose／大義 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A02 Market / Competition／市場・競合 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A03 Target consumer／ターゲット消費者 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A04 Benefit／ベネフィット | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A05 Equity／エクイティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A06 Personality／パーソナリティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A07 Icons／アイコン | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [Local] A08 Function / Performance／機能・性能 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
[Local] Author's full worked Brand Holotype Model：HOLD。読了したColumn 3の対比は八箱完成例ではなく、図の細字も未判読。原著の全欄を埋めた体裁を記憶や別資料から作らない。
[Local] Minimal scoped output：八欄と全ての状態・出所を明記し、不明を残す。これはWorking内部での最小書式で、原著の完成判定を満たすと主張しない。
[I] Constructed full development example＝返路ノート、Brand Holotype Model-DEV-20261215-R1-MASTER。前段の開発例R1を構造化した露出済みfamilyで、新規の未見評価ではない。次の全ては架空与件・設計候補である。
| Field | Constructed base value | Evidence / scope |
| --- | --- | --- |
| [I] A01 | 作品を託す人が返却経緯を確かめられる関係を支える。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A02 | 同じ記録作業を展示運営代理店へ委託、自分で表計算とメール、確認延期。実際の候補として与える架空条件。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A03 | 複数作品の返却状況を把握し、貸主へ根拠を渡して説明する必要がある主催担当者。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A04 | 返却経緯を一覧で確かめ、その記録を貸主へ渡して説明できる。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A05 | 現在・借用は未確認。目標の連想は返却の経緯が見えること。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A06 | 未確認や遅れを隠さず、次の確認を具体的に示す進行役。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A07 | 返路ノートの架空名称と番号タグ風表現は新規候補。認知未検証。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A08 | 作品別の仮ID、記録一覧、共有用出力。架空の与件で実在性能ではない。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
[I] 大義の別ノート例：Vision＝当事者が経緯を確かめられる未来、Mission＝主催者の記録・共有を助ける約束、Values＝未確認を示し変更を隠さない、Role＝単一ブランド設定・portfolio役割は未確認。これはライブラリ表示に沿うconstructed記入で原著例ではない。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[I] Polished but invalid＝NM04：共有用出力が使えないと分かったのに、便益に「記録をそのまま貸主へ渡せる」を無条件で残す。代替手段の証拠がない時はE6の支持条件を破る。代替手段が実際に確認できれば別構成は許される。
[Local] Decision trail：各欄のnotesにSource ID又は人工与件ID、判断の種類、未確認、変える観察を付す。短い八箱に証拠全文を詰めず、次工程も条件を運ぶ（E7）。

[v1.14.0 note, Section T1] The F3 text above is kept character for character as the Master record. Where it, or the preserved bodies below, keeps 「未確認」 or a hypothesis state as a valid state, that state is kept in the working record of the run (the separate notes, the evidence ledger). The delivered Holotype carries none of （案）, （仮説）, 未確認 and 未判定.

[v1.16.0 note, Section T2] The F3 text above is kept character for character as the Master record. Where it says 短文＋別ノート, or gives 「大義の別ノート例」 with Vision, Mission, Values and Role, the separate notes are the working record for sources, scope, evidence states and review conditions. They are never the place where Vision, Mission, Values or Role are delivered. On the delivered sheet, 大義 carries Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists (Section T2) [ended 2026-12-28 04:43 JST by the owner decision recorded in v1.21.0, Section T4 point 2: the delivered sheet always renders four named rows inside 大義: Vision, Mission, Value (singular), Role].
