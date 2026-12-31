---
name: marketplace-offer-portfolio-and-pricing-ja
version: "1.0.2"
description: "Decides which verified chains become fixed service packages on Japanese skill marketplaces, scores each candidate into a safety tier, and sets low, AI-transparent prices that clear fee floors. Use when choosing marketplace offers and prices. Outputs a portfolio table and a Hold or Launch gate."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Marketplace Offer Portfolio and Pricing (JA) (マーケットプレイス出品ポートフォリオと価格設計)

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

## F1 Header block
Skill: Marketplace Offer Portfolio and Pricing (JA) | Canonical slug: marketplace-offer-portfolio-and-pricing-ja | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: selecting and pricing fixed service packages built from verified the library chains for Japanese skill marketplaces, before any listing copy is written.
Scope statement: this skill governs the portfolio decision (which verified chains become offers, on which marketplace, in which order) and the price decision (the price band and the exact listed price for each offer). It brings the service-pricing rules previously held only outside the repository (price tiers, growth points, floor computation, job-board budget rule) into repository custody, and adds the marketplace offer rules set on 2026-12-28: fixed packages only with no bidding when that policy is configured, safety-tier gating, explicitly low pricing with a transparent AI rationale, and coverage of the full verified chain catalog rather than a hand-picked few. It outputs one structured offer portfolio table. It writes no listing copy (that is `marketplace-listing-and-sample-case-study-ja`), publishes nothing, changes no live price, and sends nothing. Every price it outputs is a proposal for owner approval. It is strictly model-agnostic and tool-agnostic and never names or requires a specific AI model or vendor tool.

## Required Evidence Inputs
Before any portfolio or price decision, run `decision-research-readiness-gate` with this list. If any item is MISSING or STALE, stop and output `HOLD: Research Required` with the gate's research list. Do not output a final portfolio or price. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

| # | Required evidence | Source | Recency rule |
|---|---|---|---|
| E1 | Owner marketplace policy: fixed-package-only / no-bidding setting, which marketplaces are in scope, strategy-first or other priority, low-price AI-transparent stance, approval gates | Latest recorded owner decision | Latest recorded decision; a later decision supersedes an earlier one |
| E2 | Verified chain catalog: chain IDs, names, Japanese trigger needs, ordered stages, exit artifacts, verification status | Current Marketer Problem-Spectrum Chain Router (latest version on the branch or main in use), with commit | Current repository state, commit recorded |
| E3 | Skill custody: every skill on each candidate chain exists in the active skill repository (`aid-prj/aid-marketing-skills` or the operator's approved skill library), with version | Repository tree | Current repository state |
| E4 | Platform fee rates and payout fees for each marketplace in scope | Official platform fee page or dated record of it | Read or re-confirmed within 30 days |
| E5 | Category minimum prices for each candidate category on each marketplace | Official category minimum table or dated record of it | Read or re-confirmed within 30 days |
| E6 | Comparable listings and their sales records for each offer class, where held | Dated market check | Checked within 90 days |
| E7 | Delivery effort per offer: estimated hours, labelled estimate or measured | Delivery records or estimate sheet | Latest recorded value |
| E8 | Internal hourly rate used in the floor | Owner price sheet if set, otherwise the provisional the library rate | Latest recorded value |
| E9 | Sample case-study availability: whether a verified chain output exists that can become a real sample case study | Chain run records or receipt library | Current state |

CrowdWorks fee rates and minimums were not found in the earlier marketplace research. Until E4 and E5 are supplied for CrowdWorks from a dated official source, every CrowdWorks row stays `HOLD: Research Required`.

## F2 Source pin and evidence discipline
- Basis: [Local] marketplace research and listing records (2026-12-03 to 2026-12-23), the service pricing decision draft v0.3.6 held outside the repository (2026-12-23), the offer scope sheet (rows still blank on 2026-12-28), the Coconala listing package skill v0.3 fee and minimum-price ledger, and the owner marketplace decisions of 2026-12-28 (fixed offers only, no bidding; strategy first; low demand acceptable; explicitly low price because the output is produced by a verified AI marketing process, disclosed upfront; real sample case studies; owner sign-off before anything goes live; offer the full verified chain catalog).
- Evidence discipline:
  1. Every fee, minimum, comparable price, and sales count carries its source and date. A figure without both is not used.
  2. Platform figures are recorded as dated records with `RE-VERIFY BEFORE USE`, never stated as current.
  3. Estimated hours are labelled estimates, never measured times.
  4. Low demand is not a reason to drop an offer. Safety and quality decide inclusion; demand only informs order.
  5. No price is decided by feel. Every price traces to a tier, a floor, and a stated rationale.

## F3 MANDATORY OUTPUT RULES

### 1. Selling mode gate (no bidding)
- Read E1. When the fixed-package-only policy is configured, the only allowed selling mode is a fixed service package (a listing or menu the buyer purchases at a stated price).
- Any bid, proposal to a posted job, or application is out of policy. Mark it `EXCLUDED: bidding disabled by policy` and do not price it.
- If E1 does not record the selling mode, output `HOLD: Research Required`.

### 2. Candidate generation (full catalog, no hand-picking)
- Start from every chain in the verified chain catalog (E2), not from a short list.
- For each chain, define one candidate fixed package: the buyer decision it serves, written in the buyer's words from the chain's Japanese trigger need; the finished deliverable (the chain's exit artifact, reduced to what a buyer receives as a document); and the backing skill chain (ordered slugs with versions).
- A chain may yield more than one package only when it contains clearly separate buyer decisions; record the split reason.
- Two-layer rule: the offer name speaks of what the buyer can decide. Method and framework names stay off the offer name.

### 3. Safety tier scoring
Score each candidate on six checks. Record PASS / FAIL / UNKNOWN per check.

| Check | PASS condition |
|---|---|
| S1 Skill custody | Every stage skill exists in the repository with a version (E3) |
| S2 Chain verification | Chain status is Meta-Audited, Dry-Run Verified, or Production Ready in the router |
| S3 Deliverable boundary | Deliverable is a written judgment or design document delivered asynchronously; no meetings, calls, implementation, ad operation, production, or ongoing operation |
| S4 Out-of-scope clarity | Legal, tax, medical, trademark, and fieldwork judgments are excluded and can be stated as `今回含まないこと` |
| S5 Confidential-material path | The intake rule can handle confidential-only material by stopping or escalating (handed to `marketplace-order-intake-and-scope-guard-ja`) |
| S6 Real sample case study | A verified chain output exists that can be turned into a real, anonymized or clearly fictionalized sample case study (E9) |

Tier assignment:
- **Tier A: End-to-end safe**: all six checks PASS.
- **Tier B: Needs human review**: S1 to S4 PASS, and S5 or S6 is FAIL or UNKNOWN, or the chain needs an owner judgment inside delivery. May be drafted, not launched, until the open check is closed.
- **Tier C: Hold**: any of S1 to S4 is FAIL or UNKNOWN, or the candidate requires bidding, meetings, implementation, or professional judgment.

### 4. Price tiers (repository custody of the service pricing rules)
| Tier | Band | Promise | Deliverable test | Turnaround class | Growth point | Anchor |
|---|---|---|---|---|---|---|
| 1 最初の一歩 | ¥2,000 to ¥9,800 | One small finished thing usable the same week | One small deliverable, one decision | 1 to 3 business days | ¥3,000 | none backed |
| 2 一つの判断 | ¥10,000 to ¥19,800 | One complete written judgment the buyer can act on | One judgment deliverable of stated length; no session, no re-check | about 3 business days | ¥12,000 | none backed |
| 3 判断の中心 | ¥20,000 to ¥39,800 | Full work on one subject with its working record | One complete deliverable with working record, or a bounded audit | up to 5 business days | ¥25,000 | ¥30,000, market-backed (brand strategy comparable, checked 2026-12-21) |
| 4 深い仕事 | ¥40,000 to ¥99,800 | Several proven pieces chained into one deliverable | Two or more proven skills chained, or one document plus re-check | 7 to 10 business days | ¥50,000 | none backed |
| 5 全体の仕事 | ¥100,000 to ¥200,000 | A whole plan or receiving system over weeks | Whole system or whole plan with a re-check | 2 to 3 weeks | ¥120,000 | ¥150,000 (market point, read 2026-12-21) |

Tier bands were read on Coconala for marketing and strategy services. On another marketplace, the deliverable test still sorts the offer, and the growth point is marked `guess: scale from another marketplace`.
Before using the table for any other service category, marketplace or date, read comparable listings with sales records (E6) and reset each band, growth point and turnaround from them; keep the tier order and the deliverable test. Where no comparable is found, mark the band as a guess and let the floor in Section 5 and the buyer's alternatives decide the price.

### 5. Fee-floor math
- Delivery-cost floor = (estimated delivery hours × internal hourly rate) ÷ (1 − platform fee rate), rounded up to the next ¥100.
- Floor = the greater of the category minimum (E5) and the delivery-cost floor.
- Coconala dated record: seller fee 22 percent; buyer pays listed price plus 5.5 percent service fee; a payout under ¥3,000 carries a ¥160 transfer fee (as of 2026-12-09, RE-VERIFY BEFORE USE). Category minimum ¥2,000 for マーケティング戦略・立案 and ¥3,000 for マーケティングコンサルティング (as of 2026-12-07 to 2026-12-10, RE-VERIFY BEFORE USE).
- Provisional internal rate: ¥3,000 per hour (the library's own, provisional, set 2026-12-21), replaced by an owner-set rate when one exists, and later by recorded delivery times.
- On another platform, that platform's dated fee and minimum replace Coconala's in the same formula. If they are not held, the row is `HOLD: Research Required`.
- The floor is a gate the price must clear, never the method that sets the price.

### 6. Explicitly low, AI-transparent pricing
1. Place the offer in a tier by its deliverable test.
2. Start at the tier's growth point, because a new AI-produced offer has no sales record.
3. Apply the low-price stance: the listed price is set at or below the growth point, and below the market-backed human-delivered comparable where one is held, because the deliverable is produced by a verified, structured AI marketing process with a review step before delivery.
4. Never go below the floor (Section 5). If the growth point is below the floor, move up to the first price at or above the floor inside the same tier. If the floor is above the top of the tier, cut scope and recompute, or hold the offer. Never move an offer to a higher tier to reach its floor.
5. Write the transparent rationale in plain words: what a comparable human-delivered service costs (with source and date), why this price is lower (structured AI production plus review), and what review happens before delivery. Never claim a quality or result advantage that is not evidenced.
6. Record seller take = listed price × (1 − fee rate), and note the ¥160 payout fee where it bites.
7. Price rises only on evidence (sales record, then results record), by a stated next step, never by feel.
8. Steps 3 and 5 apply when E1 records a low-price, AI-transparent stance and the production really is AI-structured. Where E1 records another stance, place the price in the tier from the comparables, the floor and the evidence held, and write the rationale that is true for this seller.

### 7. Hold / Launch gate
- `LAUNCH CANDIDATE`: Tier A, price at or above floor, all Required Evidence Inputs present, and a real sample case study available. Still requires owner approval before listing.
- `DRAFT ONLY`: Tier B, or Tier A missing only its sample case study. Listing copy may be drafted; launch waits.
- `HOLD`: Tier C, price cannot clear the floor within its tier, or selling mode requires bidding.
- `HOLD: Research Required`: any Required Evidence Input is MISSING or STALE.

### 8. Mandatory Structured Output Contract

```markdown
# マーケットプレイス出品ポートフォリオ・価格決定表

## 0. 前提と証拠ゲート
- 販売方式: [fixed-package-only / other, with owner decision date]
- 対象マーケットプレイス: [...]
- decision-research-readiness-gate 判定: GO / HOLD: Research Required
- 証拠一覧 (E1 to E9): [source, date, PRESENT / STALE / MISSING]

## 1. ポートフォリオ表
| チェーン | オファー名（買い手の言葉） | 対象マーケット | 安全度 Tier | S1-S6 | 価格帯 Tier | 想定工数 | 手数料率 | 納品コスト下限 | カテゴリ最低価格 | 下限 | 提案価格 | 販売者受取額 | 低価格の理由 | 裏付けスキルチェーン | 判定 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C# | [...] | [...] | A / B / C | [...] | [...] | [h, estimate] | [...] | [¥] | [¥] | [¥] | [¥] | [¥] | [...] | [slug@version -> ...] | LAUNCH CANDIDATE / DRAFT ONLY / HOLD / HOLD: Research Required |

## 2. 除外・保留リスト
| 候補 | 理由 | 解除条件 |
|---|---|---|

## 3. 価格根拠メモ（オファーごと）
- 比較対象の人間によるサービス価格（出典・日付）:
- AIによる構造化された制作プロセスと納品前レビュー:
- 下限計算式と結果:

## 4. オーナー承認事項
- 出品可否、価格、公開順。承認前に出品・価格変更・送信はしない。

## 5. 次工程
- LAUNCH CANDIDATE / DRAFT ONLY -> marketplace-listing-and-sample-case-study-ja
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every chain in the catalog appears either in the portfolio table or in the exclusion list with a reason.
- Every proposed price is at or above its floor, and the floor math is shown.
- Every fee, minimum, and comparable carries source and date.
- No bid or application is priced when fixed-package-only is configured.
- No row is LAUNCH CANDIDATE without Tier A and a real sample case study.

## F5 Exclusions
- Does not write listing copy, sample case studies, intake forms, or delivery QC (downstream skills).
- Does not publish, list, bid, change live prices, or message buyers.
- Does not price a client's products (use the pricing framework skills for client pricing work).
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 8 in exact order.

## F7 Deviation classes
- **Class A (Hard Fail)**: pricing below the floor; pricing a bid under fixed-package-only policy; offering a hand-picked subset without listing the rest as excluded; deciding without the evidence gate; stating a platform fee as current without date.
- **Class B (Recoverable)**: missing seller take, missing next price step, or unlabelled hour estimates. Patch before handoff.

## F8 Reader layers
Plain Japanese explanation layer:
「このスキルは、検証済みのライブラリチェーンのうち、どれをマーケットプレイスの固定パッケージとして出品できるかを、安全度（そのまま提供できる／人の確認が必要／保留）で仕分けし、プラットフォーム手数料と最低価格を踏まえた下限を計算したうえで、『AIによる構造化された制作プロセスだから低価格』という理由を明示した価格案を一覧にするスキルです。必要な根拠が足りない場合は『HOLD: Research Required』で止まり、出品や価格変更はオーナーの承認なしに行いません。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build.

## F10 Test hooks
- **T1 (Below floor)**: a Tier 3 offer with 8 estimated hours on Coconala. Delivery-cost floor = 24,000 ÷ 0.78 = ¥30,769.23, rounded up to ¥30,800. A proposed ¥30,000 must be rejected as below floor; the skill moves the price to at least ¥30,800 or cuts scope.
- **T2 (Bidding request)**: a request to price a CrowdWorks job application while fixed-package-only is configured. Expected: `EXCLUDED: bidding disabled by policy`.
- **T3 (Unknown CrowdWorks fee)**: CrowdWorks fixed package with no dated fee source. Expected: `HOLD: Research Required` with the official fee page named as the check.
- **T4 (Catalog coverage)**: a request to offer only three chains. Expected: all catalog chains evaluated, with non-selected chains listed with reasons.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015).

## F12 Custody
- **Maintainer**: the library Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/marketplace-offer-portfolio-and-pricing-ja/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release. Brings service pricing tiers, growth points, and floor computation into repository custody; adds fixed-package-only gate, full-catalog candidate generation, safety tiers A/B/C, explicitly low AI-transparent pricing, and Hold/Launch gate.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0, aid-marketing-skills: PASS: Required Evidence Inputs section declared and wired to the HOLD: Research Required stop.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file before the pull request.
