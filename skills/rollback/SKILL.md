---
name: rollback
legacy_id: FW-OQA-015
version: "0.1.5"
description: "Prepare how to undo a change: last good state, trigger, who decides by when, steps and checks. Use before changing a website, price, menu or system."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Rollback (変更を元に戻す手順)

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

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の変更の名前、変更する仕組みや仕事の名前、決める人の名前、変更の日時（実施する時間帯）を書く。
2. 決めること：この変更が失敗したとき、どう元に戻すか（戻せない部分がある場合は、その代わりに何をするか）を一文で書く。やらないことも同じ行に書く。
3. 戻す先：変更前の正常な状態を正確に書く（版の名前や番号、設定の値、データの復旧時点）。その状態が今も残っていて使えることを確かめたかどうかを書く。確かめていない場合は「未確認」と書く。
4. 合図：元に戻すことを始める合図を、測れる条件と確かめる時間の幅で書く（どの数字が、どれだけの時間、どうなったらか）。誰がどの画面や記録で見張るかも書く。「様子がおかしい」のような測れない合図は書かない。
5. 決める人と期限：元に戻すと決める人、実行する人、関係者へ知らせる人、それぞれの代わりの人を書く。データが失われる可能性を受け入れる判断は、実行する人とは別の権限として名前を書く。元に戻す判断の期限（この時刻を過ぎたら安全に戻せない、という最後の判断時点）を、戻す作業にかかる時間と変更の時間帯の終わりから計算して書く。戻す手順を試したことがない場合は、所要時間が「未確認」であることと、期限が確定できないことを書く。
6. 戻せるかとデータ：仕組み、設定、データの3つについて、それぞれ元に戻せるかどうかを書く。変更の後に作られた記録（注文、入力、送信など）がどうなるかを明記する。戻せない手順がある場合は、その手順の名前と、戻す代わりに何をするか（影響を小さく留めるか、先に進めて直すか）を、決める人の判断として書く。戻すことが安全でない変更を「戻せる」とは書かない。
7. 戻す手順：元に戻す作業を順番に番号で書く。各手順に、担当と、終わったときに確かめる結果を書く。手順は、この変更を作った人でなくてもそのまま実行できる具体さで書く。複数の仕組みが関係する場合は、戻す順番（どれを先に戻すか）を書く。
8. 前提の確認：戻す先の版や記録が残っていること、復旧の試し済みかどうか、実行に必要な権限や道具、担当と代わりの人がその時間帯に連絡がつくことを、それぞれ確かめたかどうか書く。欠けているものは「未確認」または「なし」と書き、埋める手順と担当を置く。
9. 戻ったことの確かめと記録：戻した後に行う確かめを書く（仕事の中心の作業が最後まで通ること、データの件数や金額が変更前と合うこと、数字が変更前の水準に戻ること）。ツールの成功表示だけでは「戻った」としない。誰が「戻った」と受け入れるかを書く。記録する項目（合図が起きた時刻、決めた時刻と決めた人、実行の時刻、確かめの結果、残っている問題とその担当）も書く。
10. 出典行：最後に次の行をそのまま置く。
出典：Rollback（変更を元に戻す手順）は二次資料に基づく。ITserva『What Is a Rollback Plan?』、ITILigence『Rollback Planning: Controls, Risks and Recovery』、Ovoco『How to Configure Rollback Plans and Impact Reports in Any Change Management System』を照合してライブラリが作成した。[SECONDARY basis, see Master section 0.]
END OUTPUT SPEC
項目6の3つ（仕組み、設定、データ）は、システムの変更を分けるときの区分である。それ以外の変更では、まずその変更が触れるものを、作る・渡す・知らせる・約束する・記録するの順にたどって洗い出し、1つずつ、元に戻せるか、戻せない場合に代わりに何をするかを同じ形で書く。
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## Procedure (Master section 7 order)
Name the change and the system it touches. Record the known-good state exactly (version, configuration, data restore point, where each is kept), or write 未記録 and place the capturing step first; no arrangement is designed against an unrecorded state. Check the prerequisites: previous artifacts retained, backups restore-tested, access, tools, and the named people reachable in the window, each confirmed or written as a gap with its closing step and owner. Examine reversibility per part (system, configuration, data): what happens to records created after the change, which steps are irreversible, and what alternative route (containment or forward fix) each irreversible part gets, as the named authority's decision. Set the trigger: measurable condition, threshold from the change's own baseline, observation window, watcher, and where it is checked; rewrite any unmeasurable trigger. Name the people: decider, executor, communicator, backups, with data-loss acceptance held as its own power. Write the reversal steps in dependency order, each with its owner and expected result, at the detail a non-planner needs. Rehearse the steps as written, time them, check the data behaviour, and update the plan from the findings. Compute the decision deadline from the rehearsed duration and the window end; if it leaves no workable margin, say so and put the split, reschedule, or redesign to the authority. Define verification (a core transaction end to end, data reconciliation against the pre-change state, signals back at baseline, a named accepting person) and the record fields before the change starts. Branches: no previous state exists, the output states rollback does not exist for this change and names the alternative route for the authority before approval; the owner asks for no plan because the change cannot fail, the output records the request and states the plan is a condition of the change proceeding, and does not omit it.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27).
