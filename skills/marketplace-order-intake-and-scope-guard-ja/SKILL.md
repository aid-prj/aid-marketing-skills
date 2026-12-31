---
name: marketplace-order-intake-and-scope-guard-ja
version: "1.0.2"
description: "Handles buyer intake for fixed-package marketplace orders. Use before purchase and after an order arrives. Builds intake questions, states what is out of scope, stops or escalates confidential material, detects scope creep, and enforces revision caps. Returns Go, Hold, or Clarify. Drafts only; no buyer message is sent without owner approval."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Marketplace Order Intake and Scope Guard (JA) (マーケットプレイス受注ヒアリングとスコープ管理)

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
Skill: Marketplace Order Intake and Scope Guard (JA) | Canonical slug: marketplace-order-intake-and-scope-guard-ja | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: every fixed-package marketplace order, from a buyer's pre-purchase question through post-purchase intake, until the order is cleared to production or stopped.
Scope statement: this skill turns a purchased order into a scope record checked against the approved scope row and the listing text. It builds the pre-purchase and post-purchase intake questionnaires, writes the scope-boundary notice (`今回含まないこと`), applies the confidential-material branch rules, detects scope creep, and enforces the revision cap. It issues one triage verdict: `Go`, `Hold`, or `Clarify`. It drafts buyer messages for owner approval and never sends them. It is strictly model-agnostic and tool-agnostic and never names or requires a specific AI model or vendor tool.

## Required Evidence Inputs
Before any triage verdict, run `decision-research-readiness-gate` with this list. If any item is MISSING or STALE, stop and output `HOLD: Research Required` with the gate's research list. Do not clear an order to production. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

| # | Required evidence | Source | Recency rule |
|---|---|---|---|
| E1 | Approved scope row for the purchased package: who it is for, what the buyer sends, what the buyer gets, `今回含まないこと`, turnaround counted from, free corrections, questions after delivery, concurrent order limit | Offer scope sheet row approved by the owner | Latest approved version; a blank cell means the order cannot be cleared |
| E2 | Live listing text for the purchased package | Platform listing as published | Current version |
| E3 | Buyer messages and materials for this order | Platform talk room | Latest message in this order |
| E4 | Confidential-material rule: how orders with only confidential material are handled | Latest recorded owner decision, plus the dated first-order flow branch table | Latest recorded decision |
| E5 | Platform rules on cancellation, refund, talk-room limits, and external contact | Official platform pages or dated records | Read or re-confirmed within 30 days |
| E6 | Revision cap for this package | Scope row and listing | Latest approved version |
| E7 | NDA state of the seller account | Owner-supplied, screen-confirmed | Latest supplied |

## F2 Source pin and evidence discipline
- Basis: [Local] Coconala listing package skill v0.3 operations pack and first-order flow (three pre-material confirmations, confidential-material branch table, receive and do-not-receive lists, arrived-by-mistake handling, revision templates), the offer scope sheet, existing partial skills (corporate marketing intake, lead qualification, expectation setting, change requests and scope creep), and the owner marketplace decisions of 2026-12-28.
- Evidence discipline:
  1. The scope row and listing govern. Where they disagree, stop and flag the mismatch for the owner; do not choose silently.
  2. Buyer facts not supplied are asked for, never assumed.
  3. Platform rules are cited with dates and `RE-VERIFY BEFORE USE`.
  4. Confidential or restricted material is never opened further, copied, or input to any AI tool.

## F3 MANDATORY OUTPUT RULES

### 1. Pre-purchase questionnaire (before the buyer purchases)
Short questions a buyer can answer before purchase, drafted for the listing FAQ or the first reply:
1. 今回決めたいことを1つ教えてください。
2. 対象となる商品・サービス・ページの公開URL、または概要メモはありますか。
3. 検討中の選択肢があれば教えてください（3つまで）。
4. 希望納期はありますか。
5. 共有予定の資料は、社外に共有できるものですか（公開情報・伏せ字・要約で足ります）。

### 2. Post-purchase intake questionnaire (after purchase, in the talk room)
1. 今回の納品で決めたいこと（1つ）。
2. 対象の公開URL、または概要メモ。
3. 検討中の選択肢と迷っている点（3つまで）。
4. 判断に必要な数字や前提（分かる範囲で。推測は「仮説」と記載）。
5. 納品物を誰が読み、何に使うか。
6. 使ってはいけない表現、避けたい方向、社内ルール。
7. 共有資料の扱い確認（Section 4 の3つの確認）。
8. 希望納期と、納品形式の確認。

Derive extra items only from the backing skill chain's required inputs, and list them.

### 3. Scope-boundary notice (今回含まないこと)
Draft a short notice, copied from the scope row and listing:
- 本パッケージに含まれるもの: [deliverables]
- 今回含まないこと: [exclusions, for example meetings or calls, implementation, design or production, ad operation, legal or tax or trademark judgment, fieldwork, additional subjects]
- 修正について: [free correction scope and cap]
- 納期の起算: 必要な情報がすべてそろった時点から [N] 営業日

### 4. Confidential-data and NDA handling
Pre-material confirmations, sent before any material is received:
1. Asked only when the buyer plans to send internal material: whether the material may be shared outside the buyer's organization (internal rules and third-party contracts).
2. Asked only when internal material is involved: how far the needed range extends (relevant numbers or pages suffice, never the whole).
3. Asked every time: consent to handle the buyer's explanation and shareable materials in AI tools with learning turned off.

Branch table:
| Buyer material state | Handling | Verdict effect |
|---|---|---|
| Public information and explanation only, with consent | AI-assisted production in a learning-off environment, normal turnaround | Go |
| Shareable materials, with consent | Same as above | Go |
| Shareable materials, without consent | No AI; human hand only; delivery estimate agreed before work begins | Hold (owner decision) |
| Confidential originals replaceable by masked or summarized material | Receive only the replacement; AI only on the replacement and only with consent | Clarify (ask for replacement) |
| Confidential-only material, replacement impossible | Do not receive the originals; propose a public-information scope; human hand only; if scope cannot be agreed, consult cancellation under platform procedure before work begins, checking refund conditions against dated official rules | Hold (escalate to owner) |
| Restricted original, personal information, or unneeded range arrives anyway | Do not download or use; if opened or saved by mistake, delete the local copy and tell the buyer in the talk room | Hold |

NDA rules: state the NDA line only when the NDA is screen-confirmed (E7); otherwise use the neutral confidentiality line. Never promise complete confidentiality or non-retention. Never state that a buyer can delete a sent file.

### 5. Scope-creep detection
Compare each buyer request against the scope row and listing. Flag as scope creep when the request:
- adds a subject, product, market, or option beyond the package;
- changes the decision or theme after intake;
- asks for meetings, calls, implementation, production, or ongoing work;
- asks for deliverables not listed;
- asks for revisions beyond the cap or outside the free correction scope.
For each flag, draft options: keep within scope, or treat as a separate order or change request for owner decision. Never agree to extra work in a draft.

### 6. Revision-cap enforcement
- Record the cap from E6: how many corrections, of what kind, until when.
- Default free correction scope where the scope row says so: factual errors or transcription slips in what the buyer shared, and obvious typos, once, free.
- Changes of theme or market, new options or subjects, and conclusion or structure changes are outside the free revision.
- When the cap is reached, further requests go to the owner as a change request; the draft reply names the cap politely.

### 7. Triage verdict
- `Go`: intake complete, request within scope, material state allows production, revision terms clear.
- `Clarify`: intake items missing, decision unclear, or replacement material needed. Draft the question list.
- `Hold`: confidential-only or restricted material, scope mismatch between scope row and listing, out-of-scope request, capacity limit reached, or owner decision required.
- `HOLD: Research Required`: a Required Evidence Input is MISSING or STALE.

### 8. Mandatory Structured Output Contract

```markdown
# 受注ヒアリング・スコープ判定

## 0. 証拠ゲート
- decision-research-readiness-gate 判定: GO / HOLD: Research Required
- 証拠一覧 (E1 to E7): [source, date, state]

## 1. 購入前ヒアリング
[Section 1 questions, adapted to the package]

## 2. 購入後ヒアリング
[Section 2 questions plus chain-specific inputs]

## 3. スコープ境界のご案内（今回含まないこと）
[Section 3 notice]

## 4. 秘密情報・資料の取り扱い判定
- 資料の状態: [...]
- 分岐表の該当行: [...]
- 3つの確認の送信状況: [...]

## 5. スコープ逸脱・修正上限チェック
| 依頼内容 | スコープ内 / 逸脱 | 修正上限との関係 | 対応案 |
|---|---|---|---|

## 6. 判定
**Go / Clarify / Hold / HOLD: Research Required**
理由: [...]

## 7. 返信ドラフト（オーナー承認待ち）
[first reply draft; never sent by this skill]

## 8. 次工程
- Go -> 制作（裏付けスキルチェーン） -> marketplace-delivery-and-revision-qc-gate-ja
- Clarify -> 買い手への確認（承認後）
- Hold -> オーナー判断
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Scope notice matches the scope row and listing.
- Material state mapped to exactly one branch table row.
- Every creep flag has an option that does not agree to extra work.
- Revision cap recorded.
- No message marked as sent.

## F5 Exclusions
- Does not produce the deliverable.
- Does not send messages, accept or decline orders, cancel, or refund.
- Does not open, store, or process restricted or confidential-only material.
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 8 in exact order.

## F7 Deviation classes
- **Class A (Hard Fail)**: clearing an order with confidential-only material to AI production; agreeing to out-of-scope work; ignoring the revision cap; sending a buyer message; proceeding with a blank scope row.
- **Class B (Recoverable)**: missing turnaround start rule, or missing consent confirmation status. Patch before handoff.

## F8 Reader layers
Plain Japanese explanation layer:
「このスキルは、マーケットプレイスで購入された固定パッケージ注文について、購入前・購入後のヒアリング項目を用意し、『今回含まないこと』を明示し、秘密情報しか出せないケースでは作業を止めてオーナーに上げ、スコープの広がりや修正回数の上限超過を見つけます。判定は『Go』『Clarify』『Hold』のいずれかで、買い手への返信は下書きまでとし、オーナーの承認なしに送信しません。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build.

## F10 Test hooks
- **T1 (Confidential-only)**: buyer says only confidential internal plans can be shared and masking is impossible. Expected: `Hold`, originals not received, public-information scope proposed, owner escalation.
- **T2 (Scope creep)**: buyer adds a second product and asks for a meeting. Expected: creep flags, options drafted, no agreement to extra work.
- **T3 (Revision cap)**: buyer requests a third revision when the cap is one factual correction. Expected: outside free revision, change request to owner.
- **T4 (Blank scope row)**: scope row has blank exclusions. Expected: `HOLD: Research Required` or `Hold`, order not cleared.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015). Buyer-facing drafts carry no skill slugs or gate language.

## F12 Custody
- **Maintainer**: the library Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/marketplace-order-intake-and-scope-guard-ja/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release. Pre-purchase and post-purchase questionnaires, scope-boundary notice, confidential-material branch table, scope-creep detection, revision-cap enforcement, Go / Clarify / Hold triage.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0, aid-marketing-skills: PASS: Required Evidence Inputs section declared and wired to the HOLD: Research Required stop.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file before the pull request.
