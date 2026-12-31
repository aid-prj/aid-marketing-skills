---
name: brand-holotype
legacy_id: brand-holotype
description: "Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set: the eight-element fixed definition (purpose and cause, market and competitors, target, benefit, features, equity, personality, icon) that every later expression and decision is judged against, delivered as a checked sheet and a verified filled template image. Use when a brand definition must be written, rebuilt, checked, or kept consistent over time, or when later work needs the locked brand sheet."
version: "1.23.0"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Brand Holotype Model (ブランド・ホロタイプ・モデル)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** with no strategy or Canonical Quadrant, run those steps first. List the brand tracking, sales and trademark records you do not have as assumed or unchecked, and still write all eight elements. The delivered sheet carries no guess marks. The Canonical Quadrant is [the four connections](#the-four-connections-inside-the-sheet) below, not a separate step.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

Apply the [brand sequence](../../docs/Marketer_Problem_Spectrum_Chain_Router_v6.md#0b-strategy-before-every-brand-sheet) even on direct entry. Reuse approved work in scope. Complete [strategy](../strategic-syntax-model/SKILL.md) first, including deployment. Then establish market → target → benefit, fill this sheet and pass it to [Perception Flow](../perception-flow/references/build.md). Label estimates 推定 with grounds beside the image. Never infer a feature.

## Show the filled sheet in the conversation

For chat, append `--chat` to the render command. Keep 推定 or 未確認 in cells. Only final print forbids these marks. See [rules](references/rules.md).

Fill `template/sheet-data.example.json` with finished values, preserve every field and credit, and use the run's [theme](../../templates/theme.md). Render the A4 PNG with `template/render_sheet.py`. For a browser copy, replace only `null` in [the chat template](template/chat-sheet.html) with the sheet data plus decision notes. Capture the filled result as an image. Check the actual picture and attach it inline with decisions, reasons, sources and rejected options beside it. An HTML page or text fallback alone leaves the picture outstanding. Keep the original A4 data free of chat-only fields.

## The four connections inside the sheet

Four of the sheet's elements are one loop around 大義. Check the loop before the sheet is drawn, and do not run a separate quadrant step for it.

| Loop choice | Box on the sheet | Arrow to the next choice | The arrow holds only if |
|---|---|---|---|
| 競合・収益源 (where the growth comes from, sized against the objective) | 市場・競合 | 模倣できない → 独自機能・資源 | the providers holding that source cannot copy the function or resource |
| 独自機能・資源 | 機能・性能 | 提供可能にする → ベネフィット | the function really produces the benefit within its limits |
| ベネフィット | ベネフィット | 欲求を刺激する → ターゲット | there is evidence of desire, not only of relevance |
| ターゲット (defined by the desire) | ターゲット消費者 | 購入・検討する → 競合・収益源 | this target does buy or consider that source |
| 大義・ビジネス目的 (centre) | 大義 | defines all four | all four can be defended under one purpose |

In the notes beside the sheet, say whether each arrow holds, and give the source of growth with its sum and the option not chosen. [Steps 1 to 9 here](../ficc-strategy-quadrant/SKILL.md) show how to work each choice.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brand Holotype Model (ブランド・ホロタイプ・モデル)** (`brand-holotype`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged...):

0. **Upstream foundation: chosen strategy and Canonical Quadrant (required, upstream layer):** the locked strategy record (`strategy-and-target-lock.md` or equivalent) and the completed Canonical Quadrant saved with it, with version or date. The Brand Holotype Model is defined after strategy is set. If the strategy or the Canonical Quadrant is missing, stale, or provisional, do not invent one: hold and route to the strategy stage, or mark the Brand Holotype Model provisional only under the existing rule for strategy reasoned inside the run. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
1. **Parent brand equity and association baseline**: Verified brand-tracking, customer survey, or qualitative association data showing what the parent brand credibly stands for today (dated within 12 months).
2. **Target extension category and buyer-fit evidence**: Category demand data, buyer overlap evidence, and competitive intensity in the target extension or sub-brand space (dated within 6 months).
3. **Portfolio revenue, margin, and cannibalization data**: Current SKU/brand-line sales, margin contribution, and cross-purchase overlap from internal sales records (last 4 quarters).
4. **Operational and trademark/naming constraints**: Confirmed legal availability, channel-partner requirements, and resource capacity to support distinct brand lines (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (parent-brand association audit, target-category buyer overlap check, and internal portfolio revenue/cannibalization review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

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

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: [v1.11.0 MANDATORY MASTER STRUCTURE, FIXED PARTS (F1-F12) & SELF-CHECK GATE, WITH v1.8.0 RENDERING OVERRIDE (SECTION R), v1.8.1 DECISION HAND-OFF OVERRIDE (SECTION R2), v1.9.0 SEPARATION OVERRIDE (SECTION S), v1.10.0 A06 PERSONALITY CONTENT OVERRIDE (SECTION P), v1.11.0 A06 WORDING GATE (SECTION P4), v1.13.0 TERMINAL IMAGE GATE (SECTION T), v1.14.0 PALETTE CHECK AND DELIVERED-HOLOTYPE MARKER REMOVAL (SECTION T1), AND v1.16.0 DELIVERED-SHEET STRUCTURE GATE (SECTION T2)]; F1. Header Block; R. v1.8.0 Rendering Override (Output-Shape Gate and Plain-Layer Rules); R2. v1.8.1 Decision Hand-Off Override (Supersedes Section R's Action Mandate Only); S. v1.9.0 Separation and Within-Field Application Override; P. v1.10.0 A06 Personality Content Override, with v1.11.0 Wording Gate (library Layer); T. v1.13.0 Terminal Image Gate (Filled Holotype Template Image); T1. v1.14.0 Palette Check and Delivered-Holotype Marker Removal; T2. v1.16.0 Delivered-Sheet Structure: Full 大義 on the Sheet, No Structural Offloading; Section T4. Settled Locked Template v1.3 & library Template-Design Override (v1.21.1, naming rule 2026-12-28 10:04 JST: framework name written in full on the sheet; Role rule as settled in v1.21.0, 2026-12-28 04:43 JST; template design as settled in v1.20.0, 2026-12-27 20:22 JST); F4. Mandatory Self-Check List (Complete, Master v0.3 Invariants V1–V5); F5. Exclusions, Named (Master v0.3 Keeps Out); F6. No Additions Rule (Strict Anti-D12 / Anti-D13 Enforcement); Added module 2026-12-22: Keeping the definition over time（決めごとを守る点検）; F7. Full Deviation-Classes List (D1–D21 Verbatim from Prevention Pack); F8. Reader Layers (Fixed Shape, ① → ② → ③); F9. Internal Self-Check Gate; F10. Test Hooks, No Test Content; F11. No Leakage; F12. Custody; Canonical Living-Doc Exit Save and Delta-Update Contract.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2. Source Pin & Evidence Labels.
- Section T5 in [references/rules.md](references/rules.md) (v1.22.0): the optional Purpose row, the three benefit archetypes as an audit lens, the value-label rewrite, meaning continuity, and the target checks. Read it with the rules.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
