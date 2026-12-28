# スキル→チェーン拡張監査レポート

## 0. 監査情報
- 監査種別: merge trigger
- 対象期間: Router v6 マージコミット 7c574a7 (PR #29, 2026-12-28T16:31Z) -> main 4754ba2 (PR #32 マージ後)
- decision-research-readiness-gate 判定: GO

実行日: 2026-12-29。要求元スキル: skill-to-chain-expansion-audit v1.0.0。決定者: オーナー（本監査は提案まで。main への反映はしない）。

### 意思決定前リサーチ準備ゲート（要約）

| # | 事実 | 出典 | 日付 | 鮮度ルール | 状態 |
|---|---|---|---|---|---|
| E1 | Router v6 が main にあり、チェーンは C1 から C21、最終ルーティング行は 10I | docs/Marketer_Problem_Spectrum_Chain_Router_v6.md, main 4754ba2 | 2026-12-28 | 現行リポジトリ状態 | PRESENT |
| E2 | aid-marketing-skills に 447 スキル、aid-skills main d3180ee に 20 スキル | 両リポジトリの skills 一覧 | 2026-12-28 | 現行リポジトリ状態 | PRESENT |
| E3 | PR #30 と PR #32 が Router v6 以降に main へマージ済み | GitHub PR #30, #32 | 2026-12-28 | 前回監査以降 | PRESENT |
| E4 | 前回のスキル→チェーン監査記録はリポジトリに無い。直前のルーター改訂は v6 | docs/ と PR #29 | 2026-12-28 | 最新記録 | PRESENT |
| E5 | PR #32 本文が Must-Follow 100 実装仕様と Q1 2027 thought-leadership 欠落スキル監査を根拠として記録 | PR #32 本文、各スキル F2 | 2026-12-28 | 前回監査以降 | PRESENT |
| E6 | 検証プロトコルは Router v6 Section 6、契約スキーマは Section 7.1 | Router v6 | 2026-12-28 | 現行ルーター版 | PRESENT |
| E7 | 公開中の PR は #31 のみ。チェーン追加・再番号の PR は無い。2026-12-28T16:31Z 以降の Router v6.1 / v7 PR も無い | GitHub open PR 一覧 | 2026-12-29 | 現行状態 | PRESENT |

(b) 結論を覆しうる重要な不明点: なし。QA スクリプト `aid_doc_check.py` と `aid_release_gate.py` はリポジトリに未収録だが、チェーン採否の判定はスキル本文とルーター本文で足りる。スクリプト欠落は Section 8 の保管ギャップに記録する。

(c) 判定: **GO**。E1 から E7 はすべて PRESENT。

## 1. 変更スキル一覧
| スキル | 版 | リポジトリ | 変更種別 | 想定される仕事（出典） |
|---|---|---|---|---|
| decision-research-readiness-gate | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | 戦略・価格・オファー・チャネル等の意思決定前に、根拠が足りるかを GO / HOLD: Research Required で判定する（スキル F1） |
| marketplace-offer-portfolio-and-pricing-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | 検証済み AID チェーンを日本のスキルマーケットプレイス向け固定パッケージにし、安全階層と価格帯を決める（スキル F1） |
| marketplace-listing-and-sample-case-study-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | 承認済みオファー行から固定パッケージ出品文と実例ケーススタディを書く（スキル F1） |
| marketplace-order-intake-and-scope-guard-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | 固定パッケージ受注の購入前後ヒアリング、範囲外明示、機密資料分岐、修正上限を扱う（スキル F1） |
| marketplace-delivery-and-revision-qc-gate-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | マーケットプレイス納品物をオーナー承認前に Ship / Revise / Hold で検査する（スキル F1） |
| skill-to-chain-expansion-audit | 1.0.0 | aid-marketing-skills | 新規 (PR #30) | 新規・更新スキルが新しい事業会社マーケター課題チェーンを開くか、既存チェーンを強化するかを監査する（スキル F1） |
| note-magazine-and-hub-architecture-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #32) | 複数記事の Note クリエイターページを、事業会社マーケターの仕事別に設計・維持する（スキル F1） |
| note-to-marketplace-bridge-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #32) | 無料の Note 記事から、検証済み・AI 開示済みの固定範囲マーケットプレイスオファーへ、押し売りしない橋渡しを設計する（スキル F1） |
| research-paper-to-note-brief-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #32) | 一次の学術・業界研究を、検証済みの Note 編集ブリーフへ変換する。二次要約しか読んでいない場合は HOLD: Research Required（スキル F1） |
| social-weekly-scorecard-and-resequencing-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #32) | 土曜の X / Note 週次計測と翌週カレンダー組み替えを行う（スキル F1） |
| x-long-form-article-ja | 1.0.0 | aid-marketing-skills | 新規 (PR #32) | 事業会社マーケター向けの日本語 X 長文 Article と 5 カード要約を制作する。composer 権限未確認なら HOLD: Research Required（スキル F1） |
| japanese-x-channel | 0.1.6 | aid-marketing-skills | 更新 (PR #32) | 完成した日本語 Note 記事を日本語 X 投稿へ切り出す（スキル description） |
| x-hook-and-post-scorer-ja | 1.0.1 | aid-marketing-skills | 更新 (PR #32) | クリックベイトなしの日本語 B2B X フック生成と投稿採点。v1.0.1 で赤旗の自動不合格を追加（スキル changelog） |
| social-image-and-carousel-packet | 1.0.2 | aid-marketing-skills | 更新 (PR #32) | バナー、単画像、カルーセル等の Track B 実行パケットを作る（スキル F1） |
| japanese-note-channel | 0.2.1 | aid-marketing-skills | 更新 (PR #32) | Note 記事の執筆前仕様と執筆後パッケージを二モードで固定する（スキル description） |
| note-long-form-article-ja | 0.3.2 | aid-marketing-skills | 更新 (PR #32) | Note 長文本文を書き、C6 編集連鎖へ渡す（スキル description） |
| publishing-qa | 0.1.7 | aid-marketing-skills | 更新 (PR #32) | 公開直前に版、画像、リンク、クレジット、数値、検索欄を検査する（スキル description） |

## 2. 判定一覧
| 仕事（JP） | 関連スキル | 既存チェーンとの関係 | 判定 | 提案チェーンID / 対象チェーン |
|---|---|---|---|---|
| 意思決定の前に根拠不足を止める | decision-research-readiness-gate | 横断ガバナンス。特定チェーンの入口ではない | NO CHAIN CHANGE | 設計原則 9 としてルーターへ記載 |
| 新規スキルをチェーンへ載せるか監査する | skill-to-chain-expansion-audit | 横断ガバナンス。個別案件の振り分けではない | NO CHAIN CHANGE | なし |
| AID 自身の固定範囲マーケットプレイス出品を設計・値付けする | marketplace-offer-portfolio-and-pricing-ja | 事業会社マーケターの受信課題ではなく、AID 運営作業 | NO CHAIN CHANGE | なし |
| 固定パッケージの出品文と実例を書く | marketplace-listing-and-sample-case-study-ja | 同上 | NO CHAIN CHANGE | なし |
| 受注ヒアリングと範囲管理を行う | marketplace-order-intake-and-scope-guard-ja | 同上 | NO CHAIN CHANGE | なし |
| 納品前 QC を行う | marketplace-delivery-and-revision-qc-gate-ja | 同上 | NO CHAIN CHANGE | なし |
| Note から AID のマーケットプレイスオファーへ橋渡しする | note-to-marketplace-bridge-ja | C6 / C18 / C19 の近傍だが、仕事は AID のオファー接続 | NO CHAIN CHANGE | なし |
| Note をハブにした複数記事ライブラリを仕事別に組む | note-magazine-and-hub-architecture-ja | C6 の既存オウンド発信。C18 は未存在ハブの立ち上げ | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 2b |
| 研究論文を Note ブリーフへ落とす | research-paper-to-note-brief-ja | C6 の記事企画。C20 は実績パッケージ | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 5a |
| X 長文 Article を書く | x-long-form-article-ja | C6 の執筆。単発投稿は japanese-x-channel | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 6b |
| 週次の X / Note 計測で翌週を組み替える | social-weekly-scorecard-and-resequencing-ja | C6 Stage 9 配信と Stage 10 / C11 の間の欠落 | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 9b |
| Note 記事を X 投稿へ切り出す | japanese-x-channel 0.1.6 | C6 Stage 9 に既存。版ピン更新 | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 9 |
| X 投稿のフック採点と赤旗自動不合格 | x-hook-and-post-scorer-ja 1.0.1 | C19 Stage 3 に既存。C5 へ二重ゲートは置かない | EXISTING CHAIN UPGRADE PROPOSED | C19 Stage 3 |
| カルーセル等の画像パケット | social-image-and-carousel-packet 1.0.2 | C5 Stage 6 / C6 Stage 9 の既存スイート | EXISTING CHAIN UPGRADE PROPOSED | Section 4A と C6 Stage 9 |
| Note 記事の仕様とパッケージ | japanese-note-channel 0.2.1 | C6 Stage 5 に既存 | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 5 |
| Note 長文執筆 | note-long-form-article-ja 0.3.2 | C6 Stage 6 が v0.2.0 のまま古い | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 6 |
| 公開直前 QA | publishing-qa 0.1.7 | C6 / C19 ほかに既存。読み手シミュレーション必須化 | EXISTING CHAIN UPGRADE PROPOSED | C6 Stage 8, C19 Stage 6 |

## 3. 新規チェーン候補
新規チェーンは提案しない。C22 は未使用のまま残す。

検討した候補と不採用理由:
- マーケットプレイス運営チェーン: I1 不合格。スキルが述べる仕事は「検証済み AID チェーンを固定パッケージにする」「出品文を書く」「受注範囲を守る」「納品前に検査する」であり、事業会社マーケターがルーターへ持ち込む課題文ではない。
- Note マガジン専用チェーン: I2 不合格。入口課題は既存 C6「オウンドメディア、note、X、検索、AI 回答、編集カレンダー」に収まる。C18 はハブ未存在の立ち上げであり、既存 Note ライブラリ設計とは境界が書ける。

## 4. 既存チェーンのアップグレード候補

### C6 Owned Content, SEO/GEO and Organic Distribution Engine
- チェーン ID: C6（再番号なし）
- Stage 2b（条件付き）: 旧 = なし。新 = note-magazine-and-hub-architecture-ja v1.0.0。Note がハブのとき、クリエイターページの Magazines と導線が無い欠落を埋める。HOLD: Research Required。
- Stage 5a（条件付き）: 旧 = なし。新 = research-paper-to-note-brief-ja v1.0.0。研究記事が二次要約のまま企画へ進む欠落を埋める。HOLD: Research Required。
- Stage 6: 旧 = note-long-form-article-ja v0.2.0。新 = v0.3.2。
- Stage 6b（条件付き）: 旧 = なし。新 = x-long-form-article-ja v1.0.0。composer 権限未確認なら HOLD と Note + X / 5 カードへの退避。
- Stage 8: 旧 = publishing-qa で終了。新 = output-quality-reader-simulator-ja v1.0.1 のあと publishing-qa v0.1.7。
- Stage 9: japanese-x-channel を 0.1.6、social-image-and-carousel-packet を 1.0.2 に更新。
- Stage 9b: 旧 = なし。新 = social-weekly-scorecard-and-resequencing-ja v1.0.0。配信後、Stage 10 / C11 の前。
- 変わる契約: Section 7.2 の C6 出口、新規 Section 7.7 の C6-01 から C6-17。

### C19 Anti-Slop Pre-Flight Publishing
- チェーン ID: C19（再番号なし）
- Stage 3: 旧 = x-hook-and-post-scorer-ja v1.0.0。新 = v1.0.1。赤旗自動不合格（本投稿または最初のセルフリプライの裸 Note リンク、エンゲージメントベイト、1 行目の前置き、未検証の期間・数値主張）を契約 C19-05 に書く。
- Stage 6: publishing-qa を v0.1.7 に更新。
- C5: キャンペーン投稿の公開前検査は既存 E16 で C19 へ渡す。C5 に同じ採点ゲートを重ねない（I5）。

## 5. 採用基準チェック
新規チェーン候補は提案しないため、C22 行は置かない。参考として、不採用にしたマーケットプレイス候補の採点を残す。

| 候補 | I1 | I2 | I3 | I4 | I5 | I6 | I7 | I8 | I9 | 結果 |
|---|---|---|---|---|---|---|---|---|---|---|
| マーケットプレイス運営チェーン（不採用） | FAIL | FAIL | PASS | 未作成 | PASS | PASS | FAIL | PASS | FAIL | 新規チェーンにしない |
| Note マガジン専用チェーン（不採用） | PASS | FAIL | PASS | 未作成 | FAIL | PASS | PASS | PASS | FAIL | C6 更新で足りる |

C6 / C19 は既存チェーン更新であり、I1 から I9 の新規チェーン採用表の対象外。更新後も C6 は Row 11 のまま一意に選ばれる。

## 6. ID割り当て
| 候補 | 割り当てID | ルーティング行 | 衝突確認 |
|---|---|---|---|
| 新規チェーンなし | なし（次の空きは C22 のまま） | 行の追加なし。最高使用行は 10I の次が未使用 | main 4754ba2 の C1 から C21、公開 PR #31 はチェーンを増やさない |

## 7. ブランチ・PR
- ブランチ: feat/router-v6-1-c6-growth-loop-upgrade-20261229
- PR: https://github.com/aid-prj/aid-marketing-skills/pull/35 （オーナー承認待ちで開いたまま）
- main への直接 push・マージ: なし

## 8. 保留・保管ギャップ
| 項目 | 理由 | 解除条件 |
|---|---|---|
| aid_doc_check.py / aid_release_gate.py がリポジトリに無い | 過去 PR は作業環境上の scripts を実行した記録があるが、main 4754ba2 にも他ブランチにもファイルが無い | スクリプトをリポジトリへ収録し、文書どおり再実行する |
| C6 v6.1 と C19 ピン更新は Unverified | V1 / V3 ドライラン未実施 | Section 8 の C6 成長ループ場面でプロトコルを実行する |
| aid-skills の aid-strategy-calendar-orchestration は main で v1.1.0、公開 PR #8 で v1.2.0 予定 | 週次スコアカードの引き渡し先版が動きうる | PR #8 のマージ後に引き渡し先版を再確認する |
| START_HERE_JA.md は Router v5 を指したまま | 今回の範囲はルーター v6.1 と監査記録。入口文書の更新は別作業 | オーナーが入口文書の現行ルーターリンク更新を指示する |
| 公開 PR #31 が front-door-triage を変更中 | 行が変わらないため front-door は未編集 | #31 マージ後も Row 11 が C6 のままか確認する |

## Skills Executed
- skill-to-chain-expansion-audit v1.0.0, aid-marketing-skills: PASS: merge trigger 監査を最後まで実施。
- decision-research-readiness-gate v1.0.0, aid-marketing-skills: GO: E1 から E7 が PRESENT。
- publishing-qa v0.1.7, aid-marketing-skills: 本レポートの衛生確認。
