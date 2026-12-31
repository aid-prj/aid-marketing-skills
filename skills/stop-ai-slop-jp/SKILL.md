---
name: stop-ai-slop-jp
legacy_id: stop-ai-slop-jp
version: "0.1.13"
description: "Review a Japanese draft and remove the marks of AI writing, after Daichi Nagashima's stop-ai-slop-jp. Use when 日本語の文章 sounds stiff, uniform or AIっぽい. For English, use the English AI-slop review skill."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# stop-ai-slop-jp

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The Japanese draft to review.

**Outputs**
- Problem phrases quoted and classified, and a rewrite that keeps the meaning.

**Failure behaviour**
- If the draft is English, route to the English AI-slop review skill. Do not rewrite without naming the problems.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=判定 | Type=5軸（立場、リズム、主体性、具体性、削減）の各1から10点、合計、35/50未満は書き直しの判定 | Allowed unknowns=採点できない軸は「材料なし」と書き、合計は出さない | Dependencies=下書き全文とクイックチェックの結果 | Next decision=出す、直す、書き直すのどれかを決める
[Local] Table=Output specification | Field=指摘リスト | Type=指摘ごとに、問題箇所の引用、分類（立場、主体、構造、語彙、記号のどれか）、なぜ臭いか、直し方。並びは修正の優先順位（立場、主体、構造、語彙、記号）の順 | Allowed unknowns=書き手の立場や体験が下書きにない箇所は、直し方を「書き手が決める」とし、立場を作らない | Dependencies=コアルールAからCとクイックチェック | Next decision=直す順番を決める
[Local] Table=Output specification | Field=クイックチェック結果 | Type=クイックチェック5群（構造レベル、文・段落レベル、記号レベル、語彙レベル、強度と立場）の群ごとの、引っかかった項目名と件数 | Allowed unknowns=なし（全群を確認する） | Dependencies=SKILL.mdクイックチェック全35項目 | Next decision=指摘リストの抜けを確認する
[Local] Table=Output specification | Field=書き換え文 | Type=意味を変えずに直した全文。書き手の立場や体験が要るのに下書きにない箇所は、作らずに【要確認：書き手の判断】と置く | Allowed unknowns=【要確認】の箇所は未確定のまま出す | Dependencies=指摘リスト | Next decision=書き手が【要確認】を埋めるか、その文を削るか決める
[Local] Table=Output specification | Field=主な変更点 | Type=主な変更を短く列挙（3つ程度） | Allowed unknowns=なし | Dependencies=書き換え文 | Next decision=書き手が変更を受け入れるか決める
[Local] Item=Decision trail | Value=採点と指摘は下書きの実文に結びつける。書き手の立場、体験、事実を新たに作らない。意味を変える直しは書き換え文に入れず、指摘リストの直し方に「意味が変わる直し」として分けて書く。
出典行：最後に次の1行をそのまま書く。
出典：Daichi Nagashima「stop-ai-slop-jp」（GitHub公開版、MIT、2026年6月11日版）
END OUTPUT SPEC
35項目のクイックチェックと phrases.md は、このフォルダーには入っていない。references/background.md に記した公開リポジトリの指定リビジョンで SKILL.md と references/ を開いて使う。開けない場合は、本書の手順3から7と F4 の項目を5群に分けて確認し、実際に確認した項目名と件数だけを書く。確認していない項目を「全35項目」と数えない。

The five fields are produced in the block's order: 判定； 指摘リスト; クイックチェック結果; 書き換え文; 主な変更点; and the credit line （出典行） as the output's last element, character-exact.

## Procedure (how the skill runs; Master §7 order, with the §11 contract)

1. Take one Japanese draft and, where supplied, the writer's own stance, experience, and facts. If the text is a prescribed-form document or not Japanese, refuse in the 判定 field and stop.
2. Read the draft through once, aloud where the medium allows; note where the rhythm is uniform.
3. Stance pass: locate the claim someone could argue against. If there is none, record the finding and mark the affected passages 【要確認：書き手の判断】; do not proceed to polish them as if a stance existed.
4. Agency pass: list every sentence where a thing takes a human verb; rewrite with the named actor from the draft or the writer's supplied facts, or mark 【要確認】.
5. Structure pass: propositional headings to noun phrases; binary contrasts written directly; paragraph length, tone, and endings varied; three-item lists questioned.
6. Vocabulary pass: phrases.md lists applied (favourite words, grandeur coinages, katakana metaphors, translated-sounding verbs, adverb stacking, hedges); plain replacements from the primary's own tables.
7. Symbol pass, last and mechanical: full-width dash, quotation marks on ordinary words, middle-dot lists, markup residue, decorative emoji; search and replace.
8. Run the full 35-item quick check in its five groups; score the five axes （立場、リズム、主体性、具体性、削減） at 1 to 10 each; state the total and, below 35 of 50, the rewrite verdict.
9. Assemble the output in the F8 layer order, run F4, record it through F9, and close ② with the credit line character-exact.

Library additions (2026-12-31): while doing passes 3 to 7, also run the five checks under "Library additions (2026-12-31)" in [references/rules.md](references/rules.md): 作業の残り、指す先と呼び名、翻訳調と言わない組み合わせ、確かめていない数と主張、読点とかっこの詰め込み. They are this library's own checks, kept apart from the pinned primary, and their findings go into the existing 指摘リスト and 書き換え文.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (verbatim from the Master, §13.1; run at the end of every output, recorded with the build, never printed in an output); F5 Exclusions (named; from the Master, §9 and §13.2); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master §15 and §16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v0.1.4); Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate); Library additions (2026-12-31): 仕上げ前の5点検.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Version note (2026-12-31).
