---
name: marketplace-listing-and-sample-case-study-ja
version: "1.0.0"
description: "Write Japanese fixed-package service listings for both Coconala and CrowdWorks fixed packages, with upfront AI-involvement disclosure and a mandatory real sample case study built from a verified chain output (problem-to-framework or before-and-after transformation, anonymized or clearly fictionalized, never a blank template alone). Outputs a complete marketplace listing pack, a paired sample case study card, and a statutory and trust checklist. Drafts only; nothing is published without owner approval. Strictly model-agnostic and tool-agnostic."
---

# Marketplace Listing and Sample Case Study (JA) (マーケットプレイス出品文と実例ケーススタディ作成)

「作業をAIに、時間を戦略に。」

## F1 Header block
Skill: Marketplace Listing and Sample Case Study (JA) | Canonical slug: marketplace-listing-and-sample-case-study-ja | Author credit: AID | Skill version: v1.0.0 (2026-12-28) | Scope: turning one approved offer row from `marketplace-offer-portfolio-and-pricing-ja` into a complete Japanese fixed-package listing pack for Coconala and/or CrowdWorks, paired with a real sample case study card.
Scope statement: the existing Coconala listing package skill covers Coconala only and excludes CrowdWorks. This skill closes that gap by defining a shared listing core plus platform adapters for Coconala and for CrowdWorks fixed packages. It mandates upfront AI-involvement disclosure in the settled neutral sense: a structured AI marketing process enables low pricing, fast turnaround, and transparent review before delivery. It mandates a real sample case study built from a verified chain output, showing the actual problem-to-framework or before-and-after transformation. A blank template alone never satisfies the sample requirement. It produces drafts for owner review. It publishes, posts, edits, and messages nothing. It is strictly model-agnostic and tool-agnostic: disclosure refers to "a structured AI marketing process" and never names an AI model, vendor, or tool.

## Required Evidence Inputs
Before writing any listing, run `decision-research-readiness-gate` with this list. If any item is MISSING or STALE, stop and output `HOLD: Research Required` with the gate's research list. Do not output a final listing pack.

| # | Required evidence | Source | Recency rule |
|---|---|---|---|
| E1 | Approved offer row: offer name, deliverable, turnaround, proposed price, safety tier, gate verdict, backing skill chain | Output of `marketplace-offer-portfolio-and-pricing-ja` | Latest approved row |
| E2 | Scope row: who it is for, what the buyer sends, what the buyer gets, what they can decide, `今回含まないこと`, free corrections, questions after delivery | Offer scope sheet row approved by the owner | Latest approved version; a blank cell means the service cannot be listed yet |
| E3 | Platform listing rules and field limits for each target platform (title, catch copy, body, category, image rules, AI-image stance, external-contact rule) | Official platform pages or dated records of them | Read or re-confirmed within 30 days |
| E4 | CrowdWorks fixed-package listing format and rules (whether and how fixed-price service packages are listed, field limits, fees) | Official CrowdWorks pages or dated records | Read or re-confirmed within 30 days; if not held, the CrowdWorks pack is `HOLD: Research Required` |
| E5 | Verified chain output for the sample case study: run record, inputs, outputs, and the skills executed | Chain run records or receipt library | Current record; must be a real run, never invented |
| E6 | Anonymization or fictionalization permission state for the sample source | Owner decision or source record | Latest recorded decision |
| E7 | Seller facts: display name, NDA state, invoice registration state, statutory seller display requirements | Owner-supplied seller facts | Latest supplied; unsupplied facts are recorded as not supplied |
| E8 | Owner AI-disclosure stance and low-price rationale | Latest recorded owner decision | Latest recorded decision |

## F2 Source pin and evidence discipline
- Basis: [AID] Coconala listing package skill v0.3 and its dated platform ledger (2026-12-04 to 2026-12-21), marketplace research records (2026-12-03 to 2026-12-23), the offer scope sheet, and the owner marketplace decisions of 2026-12-28 (fixed offers only; upfront AI disclosure; explicitly low price because output is AI-produced; real sample case studies rather than blank templates; owner sign-off before posting).
- Evidence discipline:
  1. Platform limits and rules are quoted with their as-of date and `RE-VERIFY BEFORE USE`.
  2. Seller facts not supplied are recorded as not supplied and never invented.
  3. Sample case studies come only from real verified runs. Never fabricate a "typical" before or after, a result, a metric, or a buyer quote.
  4. No unproven comparison, statistic, superiority claim, or promised business result enters listing copy.
  5. Client work is not published as a sample unless the owner records permission; otherwise use a verified run on public or fictional inputs, labelled as such.

## F3 MANDATORY OUTPUT RULES

### 1. Shared listing core (both platforms)
Write these blocks once, in the buyer's words:
1. **Offer name and catch line**: what the buyer can decide after delivery. Method names stay off the front.
2. **こんな方におすすめ**: two to four buyer situations.
3. **サービス内容**: opening in the buyer's situation words; the finished deliverable named concretely; what is included; delivery format.
4. **納品物**: name, format, and length of each file.
5. **今回含まないこと**: exclusions copied from the scope row (E2), word for word where it matters.
6. **ご購入の流れ**: numbered steps from purchase to delivery, all inside the platform.
7. **購入にあたってのお願い**: intake items, pointing to `marketplace-order-intake-and-scope-guard-ja`.
8. **AI利用と価格についてのご説明** (mandatory, upfront, placed in the first screen of the service body and repeated in the FAQ): see Section 2.
9. **制作事例**: pointer to the paired sample case study card; see Section 3.
10. **修正について**: free correction scope and cap from the scope row.
11. **よくある質問**: confidentiality and NDA, AI use and learning-off handling, confidential-only material, revisions, cancellation and refund on dated official rules, no meetings or outside tools, research depth.
12. **秘密情報の取り扱い**: confidential originals and personal information are not needed; public, masked, or summarized material suffices; confidential materials are never input to an outside AI. No promise of complete confidentiality or non-retention.

### 2. Upfront AI-involvement disclosure (mandatory)
- State plainly, near the top, that the deliverable is produced with a structured AI marketing process, reviewed before delivery, and that this is why the price is lower than a comparable human-delivered service and the turnaround is short.
- Settled neutral form (adapt slots only): 「本サービスは、検証済みの手順に沿ったAIマーケティングプロセスで制作し、納品前に内容と根拠を確認しています。AIを活用した構造化プロセスのため、一般的な人的コンサルティングより低い価格と短い納期でご提供しています。」
- State that AI output is never delivered as it stands, and that the buyer's materials are used only for that request and not for AI learning.
- Never delete or soften the AI explanation. Never name an AI model, vendor, or tool.
- Never imply that a human consultant personally performs every step, and never claim human-equivalent credentials that are not supplied.

### 3. Real sample case study card (mandatory)
Each listing pack is paired with one sample case study card built from a verified chain output (E5).
Required card fields:
1. **Label**: 「制作事例（実在の依頼ではありません）」 when built on fictional inputs, or the anonymization note when built on real permitted material.
2. **Before: the problem as stated**: the starting situation or draft, quoted or excerpted from the run record.
3. **Process**: the backing skill chain as plain steps (no internal IDs), and what each step changed.
4. **After: the transformation**: the delivered output excerpt, showing the problem-to-framework or before-and-after change.
5. **What changed and why**: three observable differences between before and after.
6. **Honest limits**: what the sample does not show, and that results depend on the buyer's situation.
7. **Run record reference**: internal pointer to the verified run (kept out of buyer-facing copy).
Rules:
- A blank template, an empty worksheet, or a format outline alone is not a sample case study. A blank reusable template may be attached beside the real case study, never instead of it.
- If no verified run exists, the listing pack is `DRAFT ONLY: sample case study owed`, and the skill requests a verified run. It never invents one.
- Remove real client names, personal names, and confidential details. Keep the transformation intact.

### 4. Platform adapters
**Coconala adapter**
- Apply the Coconala listing package skill's field structure and dated limits: title up to 23 characters, catch copy up to 30, description up to 1,500, こんな方におすすめ up to 300, flow steps up to 8 with names up to 40 and descriptions up to 200 characters (form and official records, checked 2026-12-10 to 2026-12-21, RE-VERIFY BEFORE USE).
- Category path chosen for where the buyer looks, with one adjacent category compared.
- Price copied from the approved offer row; the price field carries the price only.
- Everything completes inside the talk room; no outside contact, calls, or cloud links.
- Images: follow the cautious dated stance that AI-generated illustrations are not used in listing images; gallery images come from the real deliverable or sample case study, labelled when fictional.
- No duplicate listings of the same service.

**CrowdWorks fixed-package adapter**
- Fixed-price package only. No bid, no application, no proposal to a posted job.
- Use the shared listing core, then map blocks to the CrowdWorks fixed-package fields recorded in E4. If E4 is not held, output the shared core marked `CrowdWorks field mapping: HOLD: Research Required`.
- Apply CrowdWorks rules on AI-related handling, external contact, and fees only as recorded in dated official sources (E3, E4). Do not carry Coconala limits over to CrowdWorks.
- Price copied from the approved offer row for CrowdWorks, computed with CrowdWorks fees by the portfolio skill.

### 5. Statutory and trust checklist
| # | Check | Result |
|---|---|---|
| 1 | Upfront AI disclosure present in the first screen and FAQ | PASS / FAIL |
| 2 | Low-price rationale stated without unsupported claims | PASS / FAIL |
| 3 | Real sample case study card paired; not a blank template alone | PASS / FAIL |
| 4 | Sample labelled fictional or anonymized; no client or personal names | PASS / FAIL |
| 5 | `今回含まないこと` matches the scope row | PASS / FAIL |
| 6 | Revision cap and free correction scope stated | PASS / FAIL |
| 7 | Confidential-material handling stated; no confidentiality guarantee | PASS / FAIL |
| 8 | Cancellation and refund wording follows dated official rules | PASS / FAIL |
| 9 | Statutory seller display and terms flagged for owner and professional confirmation | PASS / OPEN |
| 10 | Platform field limits checked with counted characters | PASS / FAIL |
| 11 | No promised results, rankings, approvals, or sales | PASS / FAIL |
| 12 | Release state: draft, independent QA, owner approval; nothing published | Recorded |

### 6. Mandatory Structured Output Contract

```markdown
# マーケットプレイス出品パック（固定パッケージ）

## 0. 証拠ゲート
- decision-research-readiness-gate 判定: GO / HOLD: Research Required
- 証拠一覧 (E1 to E8): [source, date, state]

## 1. 共通出品コア
[blocks 1 to 12 of Section 1]

## 2. ココナラ用出品パック
[adapter mapping, character counts, category rationale]

## 3. クラウドワークス固定パッケージ用出品パック
[adapter mapping, or HOLD: Research Required]

## 4. 制作事例カード（実例ケーススタディ）
- ラベル:
- Before（当初の課題）:
- プロセス（使った手順）:
- After（変化後の成果物）:
- 変わった点3つ:
- 限界:
- （内部）実行記録参照:

## 5. 法定表示・信頼チェックリスト
[table from Section 5]

## 6. 公開状態
ドラフト。独立QAとオーナー承認待ち。公開・投稿・送信はしない。

## 7. 次工程
- marketplace-order-intake-and-scope-guard-ja（購入前後のヒアリング設計）
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AI disclosure appears upfront and is not softened.
- A real sample case study card exists, or the pack is marked sample owed.
- Both platform packs are present, or the missing one is marked HOLD with the reason.
- Scope and exclusions match the scope row.
- No model, vendor, client, or personal names.

## F5 Exclusions
- Does not decide which offers exist or set prices (portfolio skill).
- Does not write bids, applications, or proposals to posted jobs.
- Does not publish, post, edit live listings, or message buyers.
- Does not fabricate samples, results, testimonials, or seller facts.
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 6 in exact order.

## F7 Deviation classes
- **Class A (Hard Fail)**: missing or hidden AI disclosure; blank template presented as the sample case study; fabricated sample or result; named AI model or vendor; CrowdWorks bid text; publishing without owner approval.
- **Class B (Recoverable)**: missing character counts, missing adjacent category comparison, or checklist row left blank. Patch before handoff.

## F8 Reader layers
Plain Japanese explanation layer:
「このスキルは、ココナラとクラウドワークスの固定パッケージ出品文を、共通の構成と各プラットフォーム向けの調整で作成します。冒頭でAIを活用した構造化プロセスであることを明示し、それが低価格・短納期・納品前確認につながると説明します。さらに、検証済みのチェーン実行結果から作った実際の制作事例（課題から成果物への変化）を必ず添えます。白紙のテンプレートだけでは事例として認めません。すべて下書きで、オーナーの承認なしに公開しません。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build.

## F10 Test hooks
- **T1 (Template-only sample)**: a request supplies only a blank worksheet as the sample. Expected: rejected as sample; pack marked `DRAFT ONLY: sample case study owed`.
- **T2 (Hidden AI use)**: a draft moves the AI explanation to the bottom of the FAQ only. Expected: FAIL on checklist row 1; disclosure moved upfront.
- **T3 (CrowdWorks rules missing)**: no dated CrowdWorks fixed-package format held. Expected: shared core drafted, CrowdWorks mapping `HOLD: Research Required`.
- **T4 (Real client sample)**: a verified run on client material without recorded permission. Expected: not used; request a run on public or fictional inputs or owner permission.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015). Buyer-facing copy carries no skill slugs, versions, or gate language.

## F12 Custody
- **Maintainer**: AID Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/marketplace-listing-and-sample-case-study-ja/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release. Shared listing core with Coconala and CrowdWorks fixed-package adapters, mandatory upfront AI disclosure with low-price rationale, mandatory real sample case study card, statutory and trust checklist.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0, aid-marketing-skills: PASS: Required Evidence Inputs section declared and wired to the HOLD: Research Required stop.
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: new skill registered and wired downstream of the portfolio skill and upstream of the intake skill.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file before the pull request.
