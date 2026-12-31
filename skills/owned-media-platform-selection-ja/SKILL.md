---
name: owned-media-platform-selection-ja
version: "1.0.2"
description: "Chooses where a Japanese corporate brand publishes long-form owned media, hosts its front door and proof library, and keeps direct contact with readers. Compares discovery, owned hub and newsletter roles, scores options on six axes, and sets rollout and stop criteria in a one-page decision sheet. Use when choosing where to publish long-form owned media."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Owned-Media Platform Selection (Japanese Corporate Marketers)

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

Before producing any final recommendation, diagnosis, or commitment with **Owned-Media Platform Selection (Japanese Corporate Marketers)** (`owned-media-platform-selection-ja`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: choosing, phasing, and retiring owned-media publishing, owned-hub, and newsletter platforms for Japanese in-house corporate marketers, C18 Stage 1 platform and role decision):

1. **Current channels, platform dependence, and owned assets**: the channels in use now, how far discovery depends on rented social platforms, and the owned hub, domain, list, and archive assets already held, from the C18 Stage 0 entry facts and channel analytics (latest recorded value for this case).
2. **Platform facts for each candidate**: fees and plan limits, newsletter and subscriber-list ownership and export, Japanese UI and font localization, and corporate-inbox deliverability support, each read on the platform's own page or a dated record of it and labelled `VERIFIED`, `SECONDARY`, `INFERENCE`, or `NOT VERIFIED`. Fees and plan limits must be read or re-confirmed within 30 days; any other platform fact older than 90 days is re-checked before it decides anything.
3. **Operator capacity and approval**: operator time available per week, budget, and the person who approves sends, from the C18 Stage 0 entry facts and the owner statement (latest version for this case).
4. **Owner policy or standing decision on platforms**: the latest recorded owner decision on platforms, vendors, or data handling; a later decision supersedes an earlier one.

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (channel and owned-asset inventory, dated platform fee and feature check on each candidate's own page, operator time and budget confirmation, and owner platform-policy lookup). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Credit line (required once, placed last in the Field output): `Credit: Library maintainers`

Field 1. Decision intake and operating measure:
- **Decision statement:** one sentence naming what is being decided (where long-form work lives, where the front door and proof library live, and how readers who tried are contacted), the decision date, and what happens if it is not decided.
- **Primary operating measure:** the one behavior the platform must increase or protect, counted in verified actions (for example verified trials, completed runs, feedback replies, or opted-in contacts who tried). Followers, likes, page views, and raw subscriber counts are secondary and never decide alone.
- **Audience and constraints:** target reader, weekday triggers, devices, corporate mail filtering, and any constraint such as "readers will not use a code repository" or "no new spend".
- **Candidates:** list every candidate platform plus the status quo and the option of adding no new surface. Include at least one "keep the current setup" alternative.
- **Asset inventory:** what already exists (articles, starter blocks, proof records, downloadable files) and what each asset needs from a platform (one-step copy, stable URL, file download, index page).

Field 2. Role Split Audit (Discovery vs Owned Hub vs Direct Inbox / Newsletter):
Assign every touchpoint job to exactly one of three roles before scoring any platform. Never force one platform to do another role's job, and never reject a platform for failing a role it was not assigned.
| Role | Job | "Done" looks like | Typical failure when one platform is forced to do it |
|---|---|---|---|
| R1 Discovery | Be found this week by a corporate marketer who has the problem (platform circulation, search, AI answers, short-form handoff) | Arrivals on the front door from search, AI answers, and platform circulation | An owned hub on a new domain with no local discovery network is asked to attract first-time readers |
| R2 Owned Hub | A stable, controllable home for the front door, proof library, and index pages | Front door copied in one step, proof pages read, files downloaded | A discovery platform with limited layout, domain, or file control is asked to host a structured library it cannot organize |
| R3 Direct Inbox / Newsletter | Stay in contact with readers who tried, with consent, and bring them back | Opted-in contacts stored as an exportable list, update notes delivered to the inbox | A discovery platform whose followers cannot be exported or emailed is counted as an owned list |
Rules:
1. One platform may hold more than one role only when the matrix shows it passes every axis of each role it holds.
2. A role may be left unfilled in an early phase (for example no newsletter sending in Days 1 to 30) when the decision record says so explicitly and names how the role will be filled later.
3. Record the role assignment as a table: role, assigned platform or "unfilled this phase", reason, and evidence label.

Field 3. 6-Axis Evaluation Matrix:
Score every candidate on all six axes for each role it could hold. Use 高 / 中 / 低 (or 合格 / 要確認 / 不合格 for gate axes), and attach the evidence label and access date to every score. A score without evidence is written 材料なし and cannot win a tie.
| Axis | Question | Evidence to collect | Gate or score |
|---|---|---|---|
| A1 JP corporate discovery and AI-search visibility | Do Japanese corporate marketers already read, search, and get AI-answer citations from this platform? | Platform circulation data, search and AI-citation evidence, corporate familiarity surveys, directory counts | Score |
| A2 Owned email-list portability and CSV export | Can the owner export the reader list (CSV) and content at any time, and on which plan? | Export documentation, plan limits, what happens to gated content if the plan is cancelled | Score; a platform that cannot export contacts cannot hold R3 |
| A3 Japanese UI, font, and search localization check | Are reader-facing screens (signup, confirmation, unsubscribe, portal, search labels) in Japanese, and do Japanese fonts and line spacing render cleanly on mobile? | Locale files or live screens, theme font stack, search tokenization for Japanese | Gate: 要確認 until checked on a real Japanese page |
| A4 JP corporate-inbox deliverability gate | Do test sends reach the inbox (not spam or quarantine) at Japanese corporate addresses? | Test sends to at least 3 Japanese corporate addresses after sender setup; sending-domain documentation | Gate: 不合格 if 2 or more of 3 land in spam or quarantine |
| A5 Lean-team weekly upkeep ceiling (minutes) | How many minutes per week does the surface need from a lean team? | Estimated or measured minutes for publishing, index upkeep, list hygiene, localization fixes | Score against a ceiling set before scoring (default ceiling: 90 minutes per week per added surface) |
| A6 Total cost of ownership | What does the platform cost per month or year, including plan tier needed for the role, fees on revenue, domain, and staff time? | Official pricing page with billing basis, secondary trackers labeled SECONDARY, revenue fees | Score |
Rules:
1. Score roles, not brands: a platform strong on A1 and weak on A2 can hold R1 and still fail R3.
2. Gate axes (A3, A4) block a public launch of that surface until passed; they do not block private preparation.
3. Record rejected candidates with the axis that rejected them, in one line each.

Field 4. Phased Rollout and Launch Trigger Gate:
- **Phase 1 (Days 1 to 30) focus discipline:** choose the smallest set of public surfaces that lets the reader reach the first verified action with the fewest steps. Default: one long-form discovery home and one short-form hook. Any second publishing surface stays unpublished or unlinked during Phase 1 unless the intake shows the first action cannot happen without it.
- **Phase 1 owned-contact minimum:** if R3 is deferred, allow a low-cost consented opt-in (separate from any anonymous feedback form, with a one-line consent and purpose note, stored as CSV, nothing sent) so demand for direct contact can be measured.
- **Phase 2 expansion triggers (quantitative, set before Phase 1 starts):** a second surface opens only when at least one pre-set demand trigger fires and no kill trigger fires. Each trigger names a metric, a threshold, and a review date. Acceptable trigger types: (a) the Phase 1 gate is green on the primary operating measure and opted-in contacts reach a pre-set count; (b) the Phase 1 gate is yellow for a named reason and readers explicitly ask for the missing role; (c) the current platform hits a documented limit that blocks the primary operating measure.
- **Never launch a second surface without a quantitative demand trigger.** Interest, a signed-in account, a paid subscription already running, or a competitor's choice is not a trigger.
- **Phase 2 setup rules if opened:** pass A3 and A4 before any public link; keep the Phase 1 discovery home canonical and point overlapping copies back to it; import only opted-in addresses with the consent record kept; name the weekly upkeep estimate.

Field 5. Explicit Kill / Rollback Criteria:
Pre-commit every kill trigger with a metric, threshold, time box, and rollback action before launch.
1. **Time-boxed 30-day audit:** 30 days after a surface opens, compare its contribution to the primary operating measure against the pre-set floor. Below the floor: stop adding to that surface, keep exports, and return its role to the Phase 1 home.
2. **Spam-rate kill:** if test sends or live sends land in spam or quarantine at 2 or more of 3 Japanese corporate addresses after sender setup, do not launch or continue email from that surface; keep the list exported and use the discovery home for updates.
3. **Upkeep-hours kill:** if maintenance exceeds the A5 ceiling (default 90 minutes per week) for 3 consecutive weeks, pause the surface and review.
4. **Phase 1 red gate:** if the Day 30 primary operating measure is below its red threshold, do not open any second surface; fix the core offer and gather more live observations first.
5. **Rollback record:** for each trigger, name what is kept (exports, consent records, URLs and redirects), what is unpublished, and where the role returns.

Field 6. Minimal 1-page Decision Sheet (`A4 1枚`, copy-pasteable Japanese output format):
Fill every line. Write 材料なし where evidence is missing. Keep the sheet to one A4 page.

```
【オウンドメディア プラットフォーム選定シート（A4 1枚）】
1. 決めること: （長文の置き場所／入口と実績置き場／試した読者との連絡手段）　決定日: ＿＿＿＿
2. 一番大事な指標: （検証済みの行動の数。例: 試した回数、返信数、同意つき登録数）　30日目の目標: ＿＿
3. 役割分担
   ・見つけてもらう（Discovery）: ＿＿＿＿　理由: ＿＿＿＿
   ・自社で管理する置き場（Owned Hub）: ＿＿＿＿　理由: ＿＿＿＿
   ・直接届ける連絡（Direct Inbox / Newsletter）: ＿＿＿＿　理由: ＿＿＿＿
4. 6つの軸での比較（高・中・低、または 合格・要確認・不合格／根拠と確認日）
   候補　　　A1 発見・AI検索　A2 リスト持ち出し　A3 日本語表示　A4 法人メール到達　A5 週の運用分数　A6 総費用
   ＿＿＿＿　＿＿　　　　　　＿＿　　　　　　　＿＿　　　　　＿＿　　　　　　　＿＿分　　　　　＿＿
   ＿＿＿＿　＿＿　　　　　　＿＿　　　　　　　＿＿　　　　　＿＿　　　　　　　＿＿分　　　　　＿＿
   今のまま　＿＿　　　　　　＿＿　　　　　　　＿＿　　　　　＿＿　　　　　　　＿＿分　　　　　＿＿
5. 段階的な進め方
   ・1〜30日目: 公開する場所は ＿＿＿＿ だけ。2つ目の場所は 非公開／公開しない
   ・31日目以降に2つ目を開く条件（数値と確認日）: ＿＿＿＿
6. やめる・戻す条件
   ・開始30日後の点検: ＿＿ が ＿＿ 未満なら、役割を ＿＿ に戻す
   ・迷惑メール判定: 法人アドレス3件中2件以上で迷惑メール・隔離なら、メール配信を始めない
   ・運用時間: 週 ＿＿ 分を3週続けて超えたら、一時停止して見直す
7. 決めたこと（1文）: ＿＿＿＿
8. まだ確かめていないこと: ＿＿＿＿　次の確認日: ＿＿＿＿
```

Field 7. Downstream handoff and decision record:
1. Record the `proact-decision-making` summary (objectives, alternatives, trade-offs, uncertainty) and the `strategic-decision-check` weakest element.
2. Record the `decision-journal-and-kill-criteria` entry: prediction, governing assumptions, confidence, leading indicators, review dates (Day 30 and Day 60), and the Field 5 kill triggers.
3. Hand content execution to the channel skill of the chosen discovery home (for example `japanese-note-channel` for a Japanese long-form platform) and to `content-type-optimizer` for the Conversion Bridge.
4. Any publishing, account setup, subscription, cancellation, or email send stays with the owner for approval; this skill only recommends.
5. Record every executed skill and version in the deliverable's `Skills Executed` block.

Credit: Library maintainers
END OUTPUT SPEC

How to fill Fields 1 to 5 for this brand: "corporate marketer" in the reader, discovery and inbox lines means this brand's own target reader. Test discovery where that reader looks, and test delivery at the kinds of addresses that reader uses. The primary measure is the verified action that matters for this offer. A requirement that none of the six axes holds is written in Field 1 as a constraint with its evidence, and a candidate that fails it is rejected by that constraint.

## Procedure
1. Lock Field 1: decision statement, primary operating measure, audience and constraints, candidates including the status quo, and asset inventory.
2. Run the Field 2 Role Split Audit and assign each role to a platform or mark it unfilled for this phase.
3. Collect dated platform evidence with labels, then score the Field 3 6-Axis Evaluation Matrix for every candidate and role; log rejections with the rejecting axis.
4. Set the Field 4 Phase 1 surface set and write quantitative Phase 2 triggers with thresholds and review dates before Phase 1 starts.
5. Pre-commit the Field 5 kill and rollback criteria (30-day audit, spam-rate kill, upkeep-hours kill, Phase 1 red gate).
6. Fill the Field 6 A4 1枚 Decision Sheet in Japanese and check it matches Fields 2 to 5.
7. Record the Field 7 decision record and handoff, then run the F4 self-check before delivery.

## Skills Executed
- `media-choice-reach-efficiency-effectiveness` v0.1.5, aid-marketing-skills, PASS: touchpoint comparison basis for the role split.
- `proact-decision-making` v0.1.4, aid-marketing-skills, PASS: objectives, alternatives, and tradeoff structure.
- `strategic-decision-check` v0.1.4, aid-marketing-skills, PASS: decision quality elements.
- `japanese-note-channel` v0.2.0, aid-marketing-skills, PASS: packaging facts for a Japanese long form platform.
Also executed and passed: content-type-optimizer v1.0.4 and decision-journal-and-kill-criteria v1.0.0 (aid-marketing-skills), for platform and conversion bridge framing and for the decision journal and kill trigger structure.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
