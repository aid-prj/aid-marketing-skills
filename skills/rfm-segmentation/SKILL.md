---
name: rfm-segmentation
legacy_id: rfm-segmentation
version: "0.1.10"
description: "Group existing customers by how recently, how often and how much they buy, and decide whom to contact. Use when a shop has a customer or sales list."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# RFM Segmentation / Analysis

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **RFM Segmentation / Analysis** (`rfm-segmentation`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Group existing customers by how recently, how often and how much they buy, and decide whom to contact. Use when a shop has a customer or sales list):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の店舗または事業の名前、分析する顧客の範囲（誰の購買記録か、人数）、集計する期間（開始日と終了日）、決める人の名前、分析する日。
2. 決めること：次に声をかける相手をどのグループにするか、その判断の土台としてこの分析で確定することを一文で書く。やらないことも同じ行に書く。
3. 定義の確定：R（最後の購買からの日数）、F（期間内の購買回数）、M（期間内の合計金額か、1回あたりの平均金額か）の定義を、実際に使った形で書く。期間の途中で定義を変えていないこと、スコアの向き（Rは日数が小さいほど高スコア）も書く。
4. 顧客ごとの実数値：顧客ごとに、R、F、Mの実数値を書く。記録に購買がない顧客、途中で記録が欠けている顧客は、その旨を書く。推測で埋めない。
5. スコア付け：各指標を分ける境界値をすべて書き、顧客ごとのR、F、Mスコアを書く。境界は、人数が均等になる分け方（等分位）か、固定の境界値か、どちらを使ったかを書く。段階数を5から変えた場合は、その理由を書く。
6. セグメント分け：スコアの組み合わせから作ったセグメントごとに、名前、入る条件（スコアの範囲）、人数を書く。セグメント名はこの分析で付けた呼び名であり、決まった呼び名ではないことを書く。年1回など周期のある買い方をする顧客が混ざる場合は、その確認が済んでいるかも書く。
7. セグメントごとの対応：セグメントごとに、次に声をかける対象に入れるか、見送るかを書き、その根拠を書く。前回の反応率の記録があり、損益分岐の反応率が計算できる場合は、その数値も書く。記録がなく計算できない場合は、できないと書く。
8. 読み取りの注意：スコアは過去の期間の要約であり、将来の購買の約束ではないこと。期間や定義を変えると結果が変わること。FとMが重なりやすいこと。まだ分からないことを名前で挙げる。
9. 記録の項目：顧客の範囲、期間、定義、境界値、顧客ごとの実数値とスコア、セグメントの条件と人数、対応の判断。この項目で記録する、と書く。
10. 出典行：最後に次の行をそのまま置く。
出典：RFM分析はダイレクトマーケティングの実務から生まれた手法で、Bult and Wansbeek（1995年）とHughes『Strategic Database Marketing』（1994年）に整理された。この説明は二次資料で確認した方法にもとづき、原典の引用は含まない。作成：ライブラリ管理者。
END OUTPUT SPEC
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
Fix the run first: the customer unit, the window, and the exact definitions of R, F and M, written down and agreed with the decider, together with the contact decision this run feeds and its date. Build one row per customer from the order record (last purchase date, order count in the window, spend in the window); record customers who cannot be scored, by name and reason, and never estimate a gap away. Check the traps before scoring: flag customers on a known long cycle (a yearly or seasonal pattern) and brand-new customers, because the window misreads both. Rank each measure, apply the stated boundaries (quintiles standardly, or stated fixed thresholds), print the boundaries, assign the scores, and verify the direction by hand on the top and bottom customer of each measure. Merge combinations into segments under a rule written before naming; name segments as working names from their score patterns; count heads; carry the flagged long-cycle and new customers as their own segment cases where the scores would mislead. Decide per segment: where a past response record by segment and the contact cost exist, compute the breakeven response rate and record the comparison; where they do not, record the decision as score-based judgement and state the missing basis. Write the cautions from what this run actually contains. Record the run and fix the re-scoring date with the identical window and definitions for the next run. Branches: the decider supplies a tool's ready-made segments, they are recorded as that tool's conventions and either adopted openly as this run's definitions or set aside, never mixed in; part of the base has no usable record, the run proceeds on the covered customers, states the coverage, and names the missing records as the next repair; the base is too small for five meaningful bands, the run uses fewer bands or fixed thresholds and prints the reduction and its reason.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).
