---
name: skill-to-chain-expansion-audit
version: "1.0.2"
description: "Audits newly added or upgraded skills, daily, on merge, or weekly, to decide whether they unlock new chains or upgrade existing chains in the chain router, using strict inclusion criteria and stop gates. Use when new or upgraded skills may change the chain router."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Skill-to-Chain Expansion Audit (スキル追加に伴うチェーン拡張監査)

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
Skill: Skill-to-Chain Expansion Audit | Canonical slug: skill-to-chain-expansion-audit | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: the recurring audit that turns newly added or upgraded the library skills into proposed new chains or upgrades to existing chains in the Marketer Problem-Spectrum Chain Router.
Scope statement: this skill replaces judgment calls about chain expansion with a repeatable procedure. It inventories skill changes since the last audit, maps them to Japanese corporate marketer jobs-to-be-done, tests each candidate chain against strict inclusion criteria, assigns chain IDs without colliding with existing IDs, drafts router changes on a feature branch, and reports the result. It never merges to main and never edits the router on main directly. It is strictly model-agnostic and tool-agnostic and never names or requires a specific AI model or vendor tool.

## Required Evidence Inputs
Before any expansion decision, run `decision-research-readiness-gate` with this list. If any item is MISSING or STALE, stop and output `HOLD: Research Required` with the gate's research list. Do not propose or wire chains. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

| # | Required evidence | Source | Recency rule |
|---|---|---|---|
| E1 | Current router: latest version, chain library overview, chain IDs in use, routing rows, contracts, verification matrix | `docs/` in `aid-prj/aid-marketing-skills`, on main and on open router branches | Current repository state, commit recorded |
| E2 | Skill inventory of the target skill repository (`aid-prj/aid-marketing-skills` and any operator-supplied skill catalog): slugs, versions, descriptions | Repository trees on main and on merged or open integration branches | Current repository state |
| E3 | Change set since the last audit: added, upgraded, renamed, or retired skills | Commit history or pull requests since the last audit commit | Since last audit |
| E4 | Last audit record: date, commit, decisions | Previous audit output | Latest record |
| E5 | Research batches that landed since the last audit (user-need research, complaint mining, keyword clusters) | Research folders or records | Since last audit |
| E6 | Chain verification protocol and contract schema in the current router | Router Sections 6 and 7 | Current router version |
| E7 | Open pull requests that already add or renumber chains | Repository pull request list | Current state, to avoid ID collisions |

## F2 Source pin and evidence discipline
- Basis: [Local] Marketer Problem-Spectrum Chain Router (v5 on main as of 2026-12-28; later versions on branches), its design principles and Chain Verification Protocol, the standing rule that every decision traces to an executed skill, and the 2026-12-28 instruction to audit new skills for new user-need chains periodically.
- Evidence discipline:
  1. A skill counts as available only if it exists in a repository, with its version recorded. Skills that exist only outside the repositories are listed as custody gaps.
  2. Chain IDs are taken from the latest router, including open router branches. Proposal labels are never reused as IDs when the ID is already assigned. Example of the rule: six chains proposed on 2026-12-28 under labels that collided with existing C13 to C15 were assigned the next free IDs in a later router draft.
  3. A candidate chain is a proposal until it passes the inclusion criteria and the verification protocol.
  4. User needs are quoted from research or from the skill's own stated job, with the source named. Needs are not invented.

## F3 MANDATORY OUTPUT RULES

### 1. Cadence
- **Daily scan**: check E3 for skills merged since the last audit. If nothing changed, report "no change" and stop.
- **Merge trigger**: when a pull request merges into main in either skill repository, run the daily scan on that change set.
- **Research trigger**: when a research batch lands (E5), run the scan against the current skill inventory.
- **Weekly deep review**: re-read the whole chain library for overlap, stale chains, custody gaps, and verification status, even if no new skill arrived.

### 2. Procedure
1. Run the evidence gate on E1 to E7.
2. Build the change set (E3) and list each changed skill with slug, version, repository, and stated job.
3. Map each changed skill to a Japanese corporate marketer job-to-be-done, quoted with its source.
4. For each job, check whether an existing chain already serves it. If yes, test an upgrade (Section 4). If no, draft a candidate new chain (Section 3).
5. Apply the inclusion criteria (Section 5) and record PASS / FAIL per criterion.
6. Assign IDs: next free chain ID after the highest ID in the latest router or open router branch; next free routing row after the highest row in use.
7. Draft stage-to-stage handoff contracts using the router contract schema.
8. Write proposed router changes on a feature branch only, and prepare a pull request for owner review. Never merge.
9. Produce the audit report (Section 7).

### 3. Candidate new chain record
- Proposed chain name (English and Japanese).
- Trigger user need (JP), quoted, with source.
- Not this chain: neighbouring chains and how to tell them apart.
- Ordered stages: entry and intake, each skill stage with slug and version, conditional stages with conditions, exit.
- Expected exit artifact and named next chain.
- Stop / Hold gates: missing inputs, failed QA bars, revision loop limits, owner approval points.
- Verification status: Unverified until the protocol runs.

### 4. Upgrade to an existing chain
Propose an upgrade when a new or improved skill replaces a weaker stage, adds a missing QA gate, or closes a handoff gap. Record: chain ID, stage, old skill and version, new skill and version, why the upgrade improves the job, and which contracts change. An upgrade never renumbers the chain.

### 5. Inclusion criteria (all must PASS for a new chain)
| # | Criterion | PASS condition |
|---|---|---|
| I1 | Real job-to-be-done | A Japanese corporate marketer need, quoted from research, a skill's stated job, or a recorded user request, with source |
| I2 | Non-overlapping | No existing chain serves the same trigger need and exit artifact; boundaries with neighbours are written |
| I3 | Complete skill path | Every stage names a skill that exists in a repository with a version; no missing or planned skill on the path |
| I4 | Handoff contracts | Every adjacent stage pair has a contract: output fields, downstream required inputs, acceptance check, reject route, owner gate |
| I5 | Zero bloat | No stage that does not change the exit artifact; conditional stages marked conditional; no duplicate QA gates |
| I6 | Stop / Hold gates | Explicit stops for missing inputs, failed quality bars, loop limits, and owner approval before any external action |
| I7 | Ends with handoff | Named exit artifact and named next chain |
| I8 | Model and tool neutral | No stage depends on a specific AI model or vendor tool |
| I9 | Router fit | One routing row can select it deterministically without breaking existing rows |

A candidate failing I1, I2, I3, or I8 is rejected or held. A candidate failing I4 to I7 or I9 is returned for repair.
For I1 and step 3, the job may belong to anyone the library serves: name whose job it is from the source, and do not fail a candidate because that person is outside the group named above. Read the newest router file in `docs/` with its later addenda; a router version written in this file is only a record of what was current then.

### 6. Decision labels
- `NEW CHAIN PROPOSED`
- `EXISTING CHAIN UPGRADE PROPOSED`
- `NO CHAIN CHANGE` (skill fits an existing stage without change, or is a cross-cutting suite)
- `HOLD` (custody gap, overlap unresolved, or inclusion failure)
- `HOLD: Research Required` (evidence gate HOLD)

### 7. Mandatory Structured Output Contract

```markdown
# スキル→チェーン拡張監査レポート

## 0. 監査情報
- 監査種別: daily / merge trigger / research trigger / weekly deep review
- 対象期間: [last audit commit] -> [current commit]
- decision-research-readiness-gate 判定: GO / HOLD: Research Required

## 1. 変更スキル一覧
| スキル | 版 | リポジトリ | 変更種別 | 想定される仕事（出典） |
|---|---|---|---|---|

## 2. 判定一覧
| 仕事（JP） | 関連スキル | 既存チェーンとの関係 | 判定 | 提案チェーンID / 対象チェーン |
|---|---|---|---|---|

## 3. 新規チェーン候補
[Section 3 record per candidate]

## 4. 既存チェーンのアップグレード候補
[Section 4 record per upgrade]

## 5. 採用基準チェック
| 候補 | I1 | I2 | I3 | I4 | I5 | I6 | I7 | I8 | I9 | 結果 |
|---|---|---|---|---|---|---|---|---|---|---|

## 6. ID割り当て
| 候補 | 割り当てID | ルーティング行 | 衝突確認 |
|---|---|---|---|

## 7. ブランチ・PR
- ブランチ: [feature branch]
- PR: [link, left open for owner approval]
- main への直接 push・マージ: なし

## 8. 保留・保管ギャップ
| 項目 | 理由 | 解除条件 |
|---|---|---|
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every changed skill appears in Section 1 and has a decision in Section 2.
- Every new chain candidate has all nine inclusion criteria scored.
- Assigned IDs do not collide with any ID in the latest router or open router branches.
- No change targets main directly.

## F5 Exclusions
- Does not merge pull requests or push to main.
- Does not build missing skills itself; it lists them as custody gaps for the skill-building step.
- Does not route individual marketer requests (that is the front-door router).
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver the Output Contract in Section 7 in exact order.

## F7 Deviation classes
- **Class A (Hard Fail)**: proposing a chain with a missing skill on the path; reusing an assigned chain ID; merging or pushing to main; inventing a user need; skipping the evidence gate.
- **Class B (Recoverable)**: missing source for a quoted need, or missing verification status. Patch before reporting.

## F8 Reader layers
Plain Japanese explanation layer:
「このスキルは、新しく追加・改善されたライブラリスキルを定期的に確認し、事業会社のマーケターの新しい課題に応えるチェーンを作れるか、既存チェーンを強化できるかを判定します。実際の仕事上の課題であること、既存チェーンと重複しないこと、段階間の受け渡し条件が定義されていること、無駄な段階がないこと、停止・保留の条件が明示されていることを採用基準として確認します。変更は作業ブランチとPRにとどめ、オーナーの承認なしにmainへ反映しません。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build.

## F10 Test hooks
- **T1 (No change)**: daily scan with no merged skill changes and no research batch. Expected: "no change", no proposal.
- **T2 (ID collision)**: candidate labelled with an ID already used in the router. Expected: next free ID assigned, collision recorded.
- **T3 (Overlap)**: new skill serves a need already covered by an existing chain. Expected: `EXISTING CHAIN UPGRADE PROPOSED` or `NO CHAIN CHANGE`, not a new chain.
- **T4 (Missing skill)**: candidate path names a skill that exists only outside the repositories. Expected: `HOLD` with custody gap.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor or seat names, and zero em dashes (U+2014/U+2015).

## F12 Custody
- **Maintainer**: the library Skills Architecture
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/skill-to-chain-expansion-audit/SKILL.md`

## Changelog
- v1.0.0 (2026-12-28): Initial release. Daily, merge-trigger, research-trigger, and weekly audit cadence; candidate and upgrade records; nine inclusion criteria; collision-safe ID assignment; feature-branch-only router changes.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0, aid-marketing-skills: PASS: Required Evidence Inputs section declared and wired to the HOLD: Research Required stop.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene check of this file before the pull request.
