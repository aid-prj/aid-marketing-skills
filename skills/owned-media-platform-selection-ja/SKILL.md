---
name: owned-media-platform-selection-ja
version: "1.0.1"
description: "Choose where a Japanese corporate brand or marketing team publishes long-form owned media, hosts its front door and proof library, and keeps direct contact with readers who tried. Runs a Role Split Audit (Discovery vs Owned Hub vs Direct Inbox / Newsletter), a 6-Axis Evaluation Matrix, a Phased Rollout and Launch Trigger Gate, explicit Kill / Rollback Criteria, and a one-page A4 Japanese Decision Sheet. Publishing platforms are scored only as neutral market examples against the criteria, never pitched. Strictly model-agnostic and tool-agnostic."
---

# Owned-Media Platform Selection (Japanese Corporate Marketers)

## F1 Header block
Skill slug: owned-media-platform-selection-ja | Skill: Owned-Media Platform Selection (Japanese Corporate Marketers) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-29) | Scope: choosing, phasing, and retiring owned-media publishing and newsletter platforms for Japanese in-house corporate marketers and lean marketing teams.
Scope statement: this skill produces only the six-field owned-media platform decision record at F3 (decision intake and operating measure, Role Split Audit, 6-Axis Evaluation Matrix, Phased Rollout and Launch Trigger Gate, Kill / Rollback Criteria, and the one-page A4 Japanese Decision Sheet) plus the handoff record. It closes a proven capability gap: no existing skill decides owned-media publishing platforms across newsletter ownership, Japanese localization, corporate-inbox deliverability, and phased rollout. It builds on `content-type-optimizer` (platform and conversion bridge), `media-choice-reach-efficiency-effectiveness` (touchpoint comparison), `proact-decision-making` (objectives, alternatives, trade-offs), `strategic-decision-check` (decision quality), and `decision-journal-and-kill-criteria` (pre-commitment and kill triggers), and adds the platform-specific role, localization, deliverability, upkeep, and rollout rules those skills do not carry. It is strictly model-agnostic and tool-agnostic: it names no AI model, requires no AI product, and works in any writing or planning environment the marketer already uses. Publishing and newsletter platforms (for example Note, Ghost, theLetter, Substack, beehiiv, Zenn, note pro, or a static site) appear only as neutral market examples to be scored against the criteria; the skill never pitches, ranks by brand, or recommends a platform before the evidence in the matrix supports it. It does not write articles, set up accounts, publish, subscribe, cancel, or send email. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream anchors executed:
  1. `content-type-optimizer` v1.0.4: Mission, Platform, Audience and Category Entry Points, Asset Inventory, format verdicts (KEEP / RESHAPE / CUT), and Conversion Bridge.
  2. `media-choice-reach-efficiency-effectiveness` v0.1.5: Reach, Efficiency, Effectiveness, and Propagation per candidate touchpoint.
  3. `proact-decision-making` v0.1.4: problem statement, objectives separated from means, alternatives including the status quo, consequences, trade-offs, uncertainty.
  4. `strategic-decision-check` v0.1.4: frame, alternatives, information, values, reasoning, commitment, and the weakest element.
  5. `decision-journal-and-kill-criteria` v1.0.0: prediction, governing assumptions, confidence, leading indicators, review dates, and pre-committed kill triggers.
  6. `japanese-note-channel` v0.2.0: packaging facts for a Japanese long-form platform already in use (pinned entry, magazine, attachments), used only as evidence about that platform.
- Evidence labels for every platform fact: `VERIFIED` read on the platform's own page or source code with the access date; `SECONDARY` a third-party page with its date; `INFERENCE` our reading, not a platform statement; `NOT VERIFIED` could not be confirmed and must not be relied on for a launch decision.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never invented. Prices, fees, localization states, and directory counts change; every such fact carries its access date, and a fact older than 90 days is re-checked before it decides anything.
- Audience lock: Japanese in-house corporate marketers who manage budgets, briefs, partners, or internal alignment. Many open links on a work PC behind corporate mail filtering. Promotion advice aimed at personal businesses or local shops is out of scope.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Owned-Media Platform Selection (Japanese Corporate Marketers)** (`owned-media-platform-selection-ja`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: choosing, phasing, and retiring owned-media publishing, owned-hub, and newsletter platforms for Japanese in-house corporate marketers, C18 Stage 1 platform and role decision):

1. **Current channels, platform dependence, and owned assets**: the channels in use now, how far discovery depends on rented social platforms, and the owned hub, domain, list, and archive assets already held, from the C18 Stage 0 entry facts and channel analytics (latest recorded value for this case).
2. **Platform facts for each candidate**: fees and plan limits, newsletter and subscriber-list ownership and export, Japanese UI and font localization, and corporate-inbox deliverability support, each read on the platform's own page or a dated record of it and labelled `VERIFIED`, `SECONDARY`, `INFERENCE`, or `NOT VERIFIED`. Fees and plan limits must be read or re-confirmed within 30 days; any other platform fact older than 90 days is re-checked before it decides anything.
3. **Operator capacity and approval**: operator time available per week, budget, and the person who approves sends, from the C18 Stage 0 entry facts and the owner statement (latest version for this case).
4. **Owner policy or standing decision on platforms**: the latest recorded owner decision on platforms, vendors, or data handling; a later decision supersedes an earlier one.

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (channel and owned-asset inventory, dated platform fee and feature check on each candidate's own page, operator time and budget confirmation, and owner platform-policy lookup). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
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
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every touchpoint job is assigned to exactly one role in Field 2, and no platform is rejected for failing a role it was not assigned.
- All six axes are scored for every candidate, each score carries an evidence label and access date or 材料なし.
- A3 and A4 are treated as gates; no surface is publicly launched with A3 要確認 or A4 不合格.
- Phase 1 names the public surfaces; every Phase 2 opening names a quantitative demand trigger, threshold, and review date.
- Field 5 contains the 30-day audit, the spam-rate kill, and the upkeep-hours kill, each with a rollback action.
- The Field 6 sheet is filled in Japanese, fits one A4 page, and matches Fields 2 to 5.
- No platform is pitched or recommended before the matrix supports it; platforms appear only as neutral examples.
- Zero em dashes (U+2014) or horizontal bars (U+2015), zero personal names, zero AI seat or vendor-model names, zero retired taglines, and zero internal IDs in reader text.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not write, edit, or package articles, posts, or newsletters.
- Does not create accounts, change plans, publish, subscribe, cancel, import contacts, or send email.
- Does not choose paid advertising placements or media budgets (handled by `media-choice-reach-efficiency-effectiveness` and `objective-and-task-budgeting`).
- Does not give legal advice on consent or email law; consent handling is recorded and referred to the owner's compliance review.
- Does not invent prices, localization states, deliverability results, or opt-in rates.

## F6 No additions rule
No seventh axis, no fourth role, no platform recommendation without matrix evidence, no second surface without a quantitative trigger, and no vendor or AI model recommendation.

## F7 Deviation classes
- D1: Letting one platform serve a role it fails (for example counting non-exportable followers as an owned list).
- D2: Scoring a platform without evidence labels, or relying on a NOT VERIFIED fact for a launch decision.
- D3: Launching a second surface on interest, a paid subscription, or a competitor's choice instead of a quantitative demand trigger.
- D4: Publicly launching a surface before the Japanese localization check or the corporate-inbox deliverability gate passes.
- D5: Missing or vague kill criteria (no metric, no threshold, no time box, or no rollback action).
- D6: Pitching a platform by brand, naming an AI model or vendor tool, or leaking em dashes or internal IDs into the decision sheet.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 steps, this week, in scope) / 上司への伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F7, and F8 before delivery; record pass/fail with build; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a launch decision for a Japanese corporate marketing publication with one discovery platform and one owned hub candidate produces a role split, a full 6-axis matrix, a Days 1 to 30 single-surface plan, and quantitative Phase 2 triggers, (b) a request to open a second surface with no demand data returns "do not open yet" with the missing trigger named, (c) a candidate failing the corporate-inbox test at 2 of 3 addresses triggers the spam-rate kill, and (d) `aid_doc_check.py` v2.0 and `aid_release_gate.py` exit 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, private file paths, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.
- Maintainer: the library Skills Architecture
- Target repo: aid-prj/aid-marketing-skills
- Path: skills/owned-media-platform-selection-ja/SKILL.md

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

## Changelog
- v1.0.1 (2026-12-29): Added `## Required Evidence Inputs` (current channels and owned assets, dated platform facts with the 30-day fee rule, operator capacity and send approver, owner platform policy) with the `decision-research-readiness-gate` pre-decision check and `HOLD: Research Required` hard stop, replacing provisional list X1 for the C18 Stage 1 platform and role decision.
- v1.0.0 (2026-12-28): Initial release. Role Split Audit, 6-Axis Evaluation Matrix, Phased Rollout and Launch Trigger Gate, Kill / Rollback Criteria, and the A4 1枚 Japanese Decision Sheet, closing the owned-media platform selection gap.
