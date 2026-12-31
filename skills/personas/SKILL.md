---
name: personas
version: "0.1.10"
description: "Build personas from observed behaviour and choose one primary persona, after Alan Cooper and Robert Reimann. Use when designing a website, app or service. For a single person in one situation, use empathy-map."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Personas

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

Before producing any final recommendation, diagnosis, or commitment with **Personas** (`personas`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build personas from observed behaviour and choose one primary persona, after Alan Cooper and Robert Reimann. Use when designing a website, app or service. For a single person...):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の製品またはサービスの名前、設計の対象となる画面または接点、決める人の名前、適用を始める日。
2. 決めること：誰を設計の中心に置くかを一文で書く（主要ペルソナの名前を含む）。やらないことも同じ行に書く。
3. 調査の土台：観察と聞き取りの対象（人数と役割）、使った補助資料（関係者の見方、市場調査、文献のどれか）を書く。直接の観察がない場合は、その不足を明記し、観察の手順を先に置く。仮説として置いた役割や行動が、調査で支持されたか、変わったかも書く。
4. 行動変数の一覧：役割ごとに、観察された行動の変数（活動、態度、技能、動機、環境、つまずきの範囲）を並べる。変数は行動のものが中心で、年齢などの属性は行動に効く場合だけ添える。
5. 行動パターン：複数の変数にわたって集まった対象者の集まりを、パターンとして書く。各パターンには、行動の間に論理的なつながりがあることを確かめた結果を添える。つながりのない偶然の一致は、パターンにしないと明記する。
6. ペルソナの一覧：パターンごとに1人。名前（姓と名）、類型（次の項目で指定）、行動の特徴（箇条書き）、使う環境、典型的な1日の流れ、今のやり方と不満、関係する他者、目標（達成したい目標は3つから5つ、体験の目標は0から2つ、人生の目標は0か1つ）、物語の要約を書く。詳しさは調査の深さを越えない。
7. 類型の指定：主要ペルソナは画面ごとに1人。主要ペルソナは、他の誰に向けた設計でも満足できない者として、目標の比較で確かめた結果を添える。副次ペルソナには、主要の設計に追加で必要な1つか2つの要望を書く。補完ペルソナ、顧客ペルソナ、提供先ペルソナ、否定ペルソナは、いる場合だけ理由とともに書く。
8. 完全性と重複の確認：ペルソナ同士が少なくとも1つの重要な行動で違うことを確かめた結果を書く。属性だけで違うペルソナは、統合するか作り直す。調査の範囲に欠けがある場合は、追加の観察の手順を書く。
9. やらないこと：この出力で扱わないものを名前で挙げる（例：属性だけの市場区分、平均的な利用者像の作成、別の製品への流用、機能や画面の設計そのもの）。
10. 出典行：最後に次の行をそのまま置く。
出典：Alan Cooper、Robert Reimann『About Face 2.0: The Essentials of Interaction Design』（Sams Publishing、2003年）。ペルソナは実際の利用者の観察から作る複合的な典型像であり、各画面の設計は1つの主要ペルソナに向けて行う。
END OUTPUT SPEC
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
Revisit the persona hypothesis against the data; add, subtract, or modify roles and behaviors, and list the complete set of behavioral variables observed per role, behavior first. Map each interview subject against each variable range, relative placement only. Identify significant behavior patterns: clusters across multiple variables (six to eight marks a likely pattern), each with a logical or causative connection between the behaviors; a cluster without one is rejected and recorded as rejected. Synthesize characteristics and goals per pattern: environment, typical day, current solutions and frustrations, relationships, in brief bullets stuck to observed behavior; give the persona a first and last name; infer goals from the behaviors' logical connections, inside the counts (end three to five, experience zero to two, life zero or one), each goal relating to this product. Check completeness and distinctiveness: fill gaps with directed research; mark stakeholder requested personas as political, expected supplemental; merge or rebuild any persona differing from another only in demographics. Develop narratives of one or two pages at most, detail never beyond the research depth. Designate types by comparing goals: the primary is the persona no other persona's design would satisfy, one per interface; a secondary's one or two additional needs are checked against the primary's design and must not obstruct it; supplemental, customer, served, and negative are designated where they apply, with reasons. Branches: no direct observation exists, the output states the gap and puts the observation step first, delivering the hypothesis and suggested variables only, nothing presented as a finished persona; the elimination test cannot be run, the output states the primary is undecided and why, and names the comparison as the next step.

v1.1 mode, the From-record provisional mode (Master v1.1 amendment, a library extension [Local], not the author's text): the mode applies when no interviews or observation have been done yet, so the research base the full run requires does not exist in that form. The mode is declared in the target line of the output, and the full run's order is unchanged: research base declared, behaviour variables per role, patterns clustered across several variables with their internal logic checked, one persona per pattern, type designation with one primary persona per interface; nothing is dropped, and personas differing only in attributes are still merged or rebuilt. The research base is the behaviour already recorded in the business's own material: sales and inquiry logs, support and complaint records, reviews and messages in customers' own words, and behaviour notes staff have written down; every behaviour variable carries the record it came from, and a variable no record supports is written as not observed, never filled in from imagination, a stock description, or what people like this are usually like. Every persona built in this mode is labelled provisional in the output, and the research base line states that it is record-based and names what direct observation would add; the primary persona is designated provisionally and may carry only decisions that are cheap to reverse (draft wording, layout drafts, the order things are shown in). Any decision that is costly or hard to reverse is held, named as held, until the observation and interview procedure the output names (who will be observed or interviewed, doing what, by when, with an owner) has been run and the cast rebuilt from it; the held list appears in the output where the full run places its checks. The mode changes no F3 item, no F4 check, and no F5 exclusion.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).
