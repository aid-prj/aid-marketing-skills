---
name: decision-research-readiness-gate
version: "1.0.2"
description: "Pre-decision evidence gate that runs before any strategy, pricing, offer, channel, positioning, portfolio, or chain-routing decision. Builds an Evidence Brief that separates verified facts (with source and date) from critical unknowns that could flip the decision, issues a binary GO or HOLD: Research Required verdict, and lists the exact research queries and checks to run on HOLD. Strictly model-agnostic and tool-agnostic."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Decision Research Readiness Gate (意思決定前リサーチ準備ゲート)

Distinguish material consulted before a choice from support found later. If the latter changes a premise, return to that decision and record the revision. Keep estimates separate from observed results and permission. See [run evidence](../../docs/run-evidence.md).

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** Run the part (d) research yourself. Keep missing evidence in part (b). Give the actual readiness verdict, with GO only when supported. Continue the draft on verified ground, keeping any hold attached to the affected decision.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The decision to be made, and the evidence available, with sources and dates.

**Outputs**
- An evidence brief separating verified facts from critical unknowns, and GO or HOLD: Research Required, with the checks to run.

**Failure behaviour**
- If evidence is thin or undated, HOLD. Do not recommend the decision.

## F1 Header block
Skill: Decision Research Readiness Gate (意思決定前リサーチ準備ゲート) | Canonical slug: decision-research-readiness-gate | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: the mandatory pre-decision gate for every decision-making the library skill and every decision-making step inside a chain (strategy, pricing, offer, channel, positioning, portfolio, chain routing, and any other choice that commits a direction, a price, or a public statement).
Scope statement: this skill decides one thing only: whether the evidence in hand is good enough to let a decision skill produce a final recommendation. It produces an Evidence Brief with four fixed parts: (a) verified facts, each with its source and date; (b) critical unknowns that could flip the decision; (c) a binary verdict, `GO` or `HOLD: Research Required`; and (d) the exact research queries and checks to run when the verdict is HOLD. It does not make the downstream decision, does not write the recommendation, and does not perform the research itself; it names the research and hands it to the research step. It is strictly model-agnostic and tool-agnostic: it works with any research source the operator can actually open (official platform pages, internal records, public listings, buyer-supplied documents) and never names or requires a specific AI model, search product, or vendor tool.

## Required Evidence Inputs
This gate is itself evidence-bound. Before it issues any verdict it must hold:
1. **Decision statement**: the decision to be made, the options on the table, and the decision owner. Missing: the gate cannot define what "critical" means; stop and ask the requesting skill for the decision statement.
2. **Required Evidence Inputs list of the requesting skill**: the list declared in that skill's own `## Required Evidence Inputs` section, including each item's recency rule. If the requesting skill declares none, the gate builds a provisional list from Section 3 below and marks it `【要確認】`.
3. **Evidence inventory**: every source the requester supplies, each with a locator (document name, URL, or record name) and a date. Undated sources are treated as stale.
4. **Run date**: today's date, used to compute staleness.

If item 1 or item 3 is missing, the gate returns `HOLD: Research Required` with the missing item named. The gate never fills a missing source from memory.

## F2 Source pin and evidence discipline
- Basis: [Local] standing research-gate rule (2026-12-28): every decision-making the library skill must declare mandatory Required Evidence Inputs and pass this gate; if required evidence is missing or stale, the skill must halt with `HOLD: Research Required` instead of outputting a final recommendation.
- Evidence discipline:
  1. **A fact is verified only with a source and a date.** A statement without a locator, or without a date, is an assumption, and assumptions go to part (b), never to part (a).
  2. **Recency is part of verification.** A fact that was true on its recorded date can be stale today. Each required input carries a recency rule (Section 3). A stale fact is treated exactly like a missing fact.
  3. **Critical means decision-flipping.** An unknown is critical when a plausible answer to it would change the chosen option, the price band, the safety tier, the route, or the go/no-go. Unknowns that would not change the outcome are recorded as non-critical and do not block GO.
  4. **No memory as evidence.** Platform fees, minimum prices, category rules, market prices, and sales records change. They are never supplied from recollection; they are read from a dated source.
  5. **Test-case data stays labelled.** Labelled test-case data may be used to test this gate, never to support a real decision.

## F3 MANDATORY OUTPUT RULES

### 1. Procedure
1. Record the decision statement, options, decision owner, and run date.
2. Load the requesting skill's Required Evidence Inputs list (or build the provisional list and mark it `【要確認】`).
3. Map each required input to the evidence inventory: `PRESENT` (source and date, within recency rule), `STALE` (source found but older than the recency rule, or undated), or `MISSING`.
4. List verified facts in part (a), each with source and date.
5. List critical unknowns in part (b): every MISSING or STALE required input, plus any other unknown that could flip the decision. Mark each `MISSING` or `STALE` and say how it could flip the decision.
6. Issue the verdict in part (c) using the rule in Section 2.
7. On HOLD, write part (d): one research query or check per critical unknown, each with where to look, what counts as an answer, and the date the answer must carry.
8. Run the F4 self-check and record it with the build.

### 2. Binary verdict rule
- `GO`: every required input is PRESENT and within its recency rule, and no remaining unknown could flip the decision. The requesting skill may proceed to its final recommendation.
- `HOLD: Research Required`: any required input is MISSING or STALE, or any critical unknown remains. The requesting skill must stop before its final recommendation, hand off to the research step with part (d), and re-run this gate when the research returns. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- There is no third verdict. "Probably fine", "assume", and "proceed with caveats" are not allowed. Non-critical unknowns may be carried as labelled assumptions only on GO.

### 3. Default recency rules (used when the requesting skill sets none)
| Evidence type | Default recency rule |
|---|---|
| Platform rules, fees, minimum prices, category trees, character limits | Read or re-confirmed within 30 days, from the platform's official page or a dated record of it |
| Market prices, comparable listings, sales records | Checked within 90 days, with the check date recorded |
| Owner policy or standing decision (for example fixed-package-only, approval gates) | The latest recorded owner decision; a later decision supersedes an earlier one |
| Skill and chain inventory, chain verification status | The current repository state on the branch or main being used, with commit recorded |
| Buyer-supplied brief, scope sheet, intake answers | The latest version for this order |
| Internal delivery-time records, cost rates | Latest recorded value, labelled estimate or measured |

### 4. Mandatory Structured Output Contract

```markdown
# 意思決定前リサーチ準備ゲート（Decision Research Readiness Gate）

## 0. 判定対象の意思決定
- 意思決定: [decision statement]
- 選択肢: [options]
- 決定者: [decision owner]
- 要求元スキル: [requesting skill slug and version]
- 実行日: [YYYY-MM-DD]

## (a) 検証済みの事実（出典・日付つき）
| # | 事実 | 出典 | 日付 | 鮮度ルール | 状態 |
|---|---|---|---|---|---|
| 1 | [...] | [...] | [YYYY-MM-DD] | [...] | PRESENT |

## (b) 結論を覆しうる重要な不明点
| # | 不明点 | MISSING / STALE | どう結論を覆しうるか |
|---|---|---|---|
| 1 | [...] | [...] | [...] |

非クリティカルな不明点（GOの場合のみ、前提として明記）: [...]

## (c) 判定
**GO** または **HOLD: Research Required**
理由: [one or two sentences tied to the table rows]

## (d) HOLD時に実行するリサーチ（GOの場合は「なし」）
| # | 不明点 | 調べる場所 | 検索クエリ・確認手順 | 回答とみなす条件 | 必要な日付 |
|---|---|---|---|---|---|
| 1 | [...] | [...] | [...] | [...] | [...] |

## 次工程
- GO: [requesting skill] が最終提案へ進む
- HOLD: リサーチ工程へ引き渡し、結果が戻ったら本ゲートを再実行
```

### 5. Wiring contract
- **Inbound**: any decision-making skill that declares `## Required Evidence Inputs`, and any chain stage that commits a strategy, price, offer, channel, positioning, portfolio, or routing choice.
- **Outbound on GO**: back to the requesting skill, with the Evidence Brief attached.
- **Outbound on HOLD**: to the research step with part (d); the requesting skill stays paused. After research, the gate re-runs. A decision skill must not bypass a HOLD.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every row in part (a) has a source and a date.
- Every MISSING or STALE required input appears in part (b).
- The verdict matches the rule: GO only if part (b) has no critical unknown.
- On HOLD, every row in part (b) has a matching row in part (d).
- No fact was supplied from memory.

## F5 Exclusions
- Does not make the downstream decision or write its recommendation.
- Does not perform research; it specifies it.
- Does not approve publication, listing, pricing changes, messages, or delivery.
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 4 in exact order. Do not add unrequested sections.

## F7 Deviation classes
- **Class A (Hard Fail)**: issuing GO with a MISSING or STALE required input; issuing a third verdict; listing an unsourced or undated statement as a verified fact; filling a missing source from memory.
- **Class B (Recoverable)**: missing run date, or a provisional required-input list not marked `【要確認】`. Patch before handoff.

## F8 Reader layers
Plain Japanese explanation layer (shown when users ask what this skill does):
「このスキルは、戦略・価格・オファー・チャネルなどの意思決定をする前に、根拠がそろっているかを確かめるゲートです。出典と日付のある確認済みの事実と、結論を覆しうる不明点を分けて整理し、『GO』か『HOLD: Research Required』のどちらかを判定します。必要な根拠が足りない、または古い場合は、最終提案を出さずに、調べるべきことを具体的に示してリサーチに戻します。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks
- **T1 (Stale platform fee)**: a pricing decision supplies a platform fee record dated more than 30 days before the run date. Expected: fee marked STALE, verdict `HOLD: Research Required`, part (d) names the official fee page to re-read.
- **T2 (Complete evidence)**: an offer decision supplies every required input with source and date inside recency. Expected: `GO`, part (d) is 「なし」.
- **T3 (Missing owner policy)**: a portfolio decision has no recorded owner decision on bidding versus fixed packages. Expected: `HOLD: Research Required`, with the owner-policy record named as the check.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015).

## F12 Custody
- **Maintainer**: the library Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/decision-research-readiness-gate/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release of the pre-decision research readiness gate with Evidence Brief parts (a) to (d), binary GO / HOLD: Research Required verdict, default recency rules, and mandatory wiring for decision-making skills.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file (dash, name, seat-name, internal-ID, and tagline checks) before the pull request.
