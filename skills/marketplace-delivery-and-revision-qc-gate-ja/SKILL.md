---
name: marketplace-delivery-and-revision-qc-gate-ja
version: "1.0.2"
description: "Checks a fixed-package marketplace deliverable before owner sign-off. Use before delivery or when a revision arrives. Confirms the backing skills ran, the 27/30 bar, no fabricated claims, and fit to the buyer brief, and separates in-scope from out-of-scope revisions. Returns Ship, Revise, or Hold. Nothing is delivered without owner sign-off."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Marketplace Delivery and Revision QC Gate (JA) (マーケットプレイス納品・修正品質ゲート)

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
Skill: Marketplace Delivery and Revision QC Gate (JA) | Canonical slug: marketplace-delivery-and-revision-qc-gate-ja | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: the last internal gate before a marketplace deliverable, or a revised deliverable, is presented to the owner for sign-off.
Scope statement: this skill checks a finished marketplace deliverable against five gates: skills actually executed, the >= 27/30 quality and actionability bar, zero fabricated claims or statistics, exact compliance with the buyer brief and scope boundaries, and hygiene and disclosure. It also classifies revision requests as in-scope or out-of-scope and drafts the matching response. It outputs a `Ship` / `Revise` / `Hold` QC scorecard and an owner approval packet. `Ship` means ready for owner review, never delivered. Nothing is delivered, sent, or accepted on the platform without owner sign-off. It is strictly model-agnostic and tool-agnostic and never names or requires a specific AI model or vendor tool.

## Required Evidence Inputs
Before any QC verdict, run `decision-research-readiness-gate` with this list. If any item is MISSING or STALE, stop and output `HOLD: Research Required` with the gate's research list. Do not issue `Ship`. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

| # | Required evidence | Source | Recency rule |
|---|---|---|---|
| E1 | The deliverable files, final version | Production output for this order | Latest version; version recorded |
| E2 | Scope record and triage verdict for this order | Output of `marketplace-order-intake-and-scope-guard-ja` | Latest record for this order |
| E3 | Buyer brief and intake answers | Platform talk room | Latest answers for this order |
| E4 | Approved scope row and live listing text (deliverables, exclusions, revision terms) | Offer scope sheet and platform listing | Latest approved versions |
| E5 | Backing skill chain with versions, and the execution record for this order | Portfolio row and production log | Current record |
| E6 | Sources for every figure, claim, and quotation in the deliverable | Fact-check record | Current record |
| E7 | Revision request text, when this is a revision | Platform talk room | Latest request |
| E8 | Revision history and cap usage for this order | Order record | Current record |

## F2 Source pin and evidence discipline
- Basis: [Local] quality bar (2026-12-28): >= 27/30 with no dimension below 4/5 and at least three dimensions at 5/5 for output quality passes; reader-simulation bar that the actual intended buyers would use the output for the agreed task; Coconala listing package skill v0.3 delivery and revision templates and free-revision scope; existing partial QC skills (self-check of own work, fact-checking-ja, line-editing-ja, change requests and scope creep).
- Evidence discipline:
  1. A skill counts as executed only when the execution record shows its slug, version, and output for this order. A skill merely named in a plan does not count.
  2. Every figure, claim, and quotation traces to a source. Untraceable items are removed or marked `【要確認】`; they are never left as stated facts.
  3. The deliverable, the listing, and the scope row must say the same thing, word for word where it matters.
  4. Scores are not inflated to reach `Ship`.

## F3 MANDATORY OUTPUT RULES

### 1. Gate G1: Skills Executed
- List every skill in the backing chain (E5) and mark `EXECUTED` (slug, version, output present) or `NOT EXECUTED`.
- Any `NOT EXECUTED` backing skill means `Revise` (run the missing skill) or `Hold` if the skill is unavailable.
- The deliverable's internal record carries a `Skills Executed` section; buyer-facing files do not.

### 2. Gate G2: Quality and actionability bar (>= 27/30)
- Run `output-quality-reader-simulator-ja` on the deliverable. Where the deliverable is a judgment document rather than an article, read it as the buyer who must make the decision, and keep the same six dimensions and thresholds.
- Pass: total `>= 27/30`, no dimension below `4/5`, at least three dimensions at `5/5`, and no fatal red flag.
- Below the bar: `Revise`, with the simulator's Before -> After fixes. After two revision loops still below the bar: `Hold` for owner decision.

### 3. Gate G3: Zero fabricated claims or statistics
- Run `fact-checking-ja` logic on every figure, claim, quotation, and source.
- Any fabricated, unsourced, or misattributed item means `Revise`. A fabricated result or buyer quote means `Hold`.
- Facts, hypotheses, and unconfirmed items are separated and labelled in the deliverable.

### 4. Gate G4: Buyer brief and scope compliance
| Check | PASS condition |
|---|---|
| Decision answered | The deliverable answers the one decision recorded at intake |
| Deliverables complete | Every promised file, format, and length is present, matching the listing |
| Exclusions respected | Nothing from `今回含まないこと` is presented as delivered work, and no out-of-scope promise is made |
| Buyer inputs used correctly | Buyer-supplied facts are used as supplied; guesses are labelled |
| Confidentiality | No restricted or confidential-only material was used; no personal information appears |
| Disclosure | AI involvement is disclosed consistently with the listing; no AI model or vendor is named |

Any FAIL means `Revise`; a confidentiality FAIL means `Hold`.

### 5. Gate G5: Hygiene and platform rules
- `python3 scripts/aid_doc_check.py` (or the equivalent hygiene check available) exits 0 on the deliverable.
- Where no such script is present, do this check by hand against F11 and the listing: internal names, private paths, client or personal names, and broken or placeholder text. Where the deliverable is something other than a written document, also check the file format, size, playback or function that the scope row promises, and record how each was checked.
- Delivery happens inside the platform talk room; no outside links or contact.
- Delivery message draft lists file names, sources and dates on public data, the fact / hypothesis / unconfirmed separation, and the free correction terms.

### 6. Revision handling
Classify each revision request:
| Class | Definition | Response |
|---|---|---|
| In-scope correction | Factual error or transcription slip in what the buyer shared, or obvious typo, within the cap and window | Draft revised version listing changed points; count against the cap |
| Out-of-scope change | Theme or market change, new subject or option, conclusion or structure change, new deliverable | Draft polite reply naming the request as outside free revision, inviting factual corrections, and routing to owner as a change request |
| Cap exceeded | In-scope type but cap already used | Route to owner as a change request |
| Dissatisfaction before acceptance | Buyer disputes the deliverable before formal acceptance | Draft acknowledgement; owner decides response |

Every revised deliverable re-runs Gates G1 to G5 before owner sign-off.

### 7. Verdict rule
- `Ship`: G1 to G5 all PASS, and the evidence gate is GO. Ready for owner approval packet.
- `Revise`: any fixable FAIL.
- `Hold`: confidentiality breach, fabricated result, unavailable backing skill, two failed revision loops, or owner decision required.
- `HOLD: Research Required`: a Required Evidence Input is MISSING or STALE.

### 8. Mandatory Structured Output Contract

```markdown
# 納品前QCスコアカード

## 0. 証拠ゲート
- decision-research-readiness-gate 判定: GO / HOLD: Research Required
- 証拠一覧 (E1 to E8): [source, date, state]
- 対象: [order, deliverable version, new delivery / revision]

## 1. QCスコアカード
| ゲート | 確認内容 | 結果 | 指摘 | 修正案 |
|---|---|---|---|---|
| G1 | 裏付けスキルの実行（Skills Executed） | PASS / FAIL | [...] | [...] |
| G2 | 品質・実行可能性 >= 27/30（各観点4以上、5が3観点以上） | [XX/30] PASS / FAIL | [...] | [...] |
| G3 | 捏造・出典不明の記述ゼロ | PASS / FAIL | [...] | [...] |
| G4 | 買い手ブリーフ・スコープとの一致 | PASS / FAIL | [...] | [...] |
| G5 | 表記衛生・プラットフォームルール | PASS / FAIL | [...] | [...] |

## 2. 修正依頼の分類（修正時のみ）
| 依頼内容 | 分類 | 上限との関係 | 対応ドラフト |
|---|---|---|---|

## 3. 判定
**Ship / Revise / Hold / HOLD: Research Required**
理由: [...]

## 4. オーナー承認パケット
- 納品物一覧（ファイル名・版）:
- QCスコアカード要約:
- 残る注意点:
- 納品メッセージドラフト:
- Skills Executed（内部記録）:
- オーナー判断: 承認 / 差し戻し / 保留

## 5. 次工程
- 承認後のみ、オーナーまたは承認された手順でプラットフォーム上で納品する。本スキルは納品しない。
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every backing skill marked EXECUTED or NOT EXECUTED with evidence.
- G2 score recorded with dimension scores.
- Every figure traced or flagged.
- Verdict matches the rule.
- Approval packet states that delivery waits for owner sign-off.

## F5 Exclusions
- Does not produce or rewrite the deliverable beyond listing fixes.
- Does not deliver, send, accept, cancel, or refund.
- Does not approve its own delivery.
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 8 in exact order.

## F7 Deviation classes
- **Class A (Hard Fail)**: `Ship` with a NOT EXECUTED backing skill, a score below 27/30, a dimension below 4, fewer than three dimensions at 5, or a fabricated claim; delivering without owner sign-off; treating an out-of-scope revision as free.
- **Class B (Recoverable)**: missing delivery message draft or missing revision count. Patch before handoff.

## F8 Reader layers
Plain Japanese explanation layer:
「このスキルは、マーケットプレイスの納品物をオーナー承認の前に点検する最終ゲートです。裏付けとなるスキルが実際に実行されたか、品質と実行可能性が30点満点中27点以上か、捏造された数字や主張がないか、買い手の依頼とスコープに正確に合っているかを確認し、『Ship』『Revise』『Hold』で判定します。修正依頼は、無料修正の範囲内か範囲外かを分けて対応案を作ります。オーナーの承認なしに納品することはありません。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build.

## F10 Test hooks
- **T1 (Skipped skill)**: deliverable produced without running a backing review skill. Expected: G1 FAIL, `Revise`.
- **T2 (Score 25/30)**: reader simulation returns 25/30. Expected: `Revise` with Before -> After fixes.
- **T3 (Unsourced statistic)**: deliverable states a market figure with no source. Expected: G3 FAIL, `Revise`.
- **T4 (Out-of-scope revision)**: buyer asks to change the target market after delivery. Expected: classified out-of-scope, change request routed to owner.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015). Buyer-facing files carry no skill slugs or gate language.

## F12 Custody
- **Maintainer**: the library Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/marketplace-delivery-and-revision-qc-gate-ja/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release. Five-gate pre-delivery QC (Skills Executed, >= 27/30 bar, zero fabrication, brief and scope compliance, hygiene), revision classification, Ship / Revise / Hold scorecard, owner approval packet.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0, aid-marketing-skills: PASS: Required Evidence Inputs section declared and wired to the HOLD: Research Required stop.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file before the pull request.
