---
name: strategy-canvas
version: "0.1.9"
description: "Draw the value curves of a market and design a different one, after W. Chan Kim and Renée Mauborgne. Use when all rivals compete on the same things. To design the four actions with costs and tests, use blue-ocean-errc."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Strategy Canvas / Value Curve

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

Before producing any final recommendation, diagnosis, or commitment with **Strategy Canvas / Value Curve** (`strategy-canvas`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Draw the value curves of a market and design a different one, after W. Chan Kim and Renée Mauborgne. Use when all rivals compete on the same things. To design the four actions...):

1. **Named competitor set and current market-move records**: Dated review of direct and indirect rivals' public offers, pricing, distribution, financial/filing disclosures, and recent launches (dated within 90 days).
2. **Verified industry demand and structural trend data**: Primary trade statistics, government/association reports, or credible market-research series with source and publication date (dated within 12 months).
3. **Internal company capability and performance baseline**: Verified revenue mix, win-loss rates against named rivals, cost structure, and resource constraints (last 4 quarters).
4. **Channel, supplier, and regulatory context facts**: Documented distributor/platform terms, supplier dependencies, and active legal or regulatory changes affecting the category (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (dated competitor offer/pricing audit, primary industry-data verification, and internal win-loss/capability review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：対象の市場または業界の名前、対象の買い手（まだ買っていない人も含む）、自社の提供、比べる相手の名前、決める人の名前、適用を始める日。
2. 決めること：新しいバリューカーブをどの方向に作るかを一文で書く。やらないことも同じ行に書く。
3. 競争要因の一覧：業界が競争し投資している要因を、買い手の言葉で並べる。要因ごとに、買い手がそれを重視する根拠（聞き取り、販売の記録、相手の提供内容のどれか）を書く。根拠がまだない要因は「未確認」と書き、確かめる手順を置く。価格は、買い手が比べる要因の一つとして必ず入れる。
4. 今のキャンバス（As-Is）：要因ごとに、自社と比べる相手それぞれの提供水準を、低いから高いまでの相対で書き、使う物差し（低いの定義と高いの定義）を先に明記する。水準ごとに根拠を書く。根拠のない水準は「未確認」とし、推測で線を引かない。
5. 読み取り：今の線がどこで重なり（収束）、どこで離れているかを書く。重なっている要因では何が起きているか（価格でしか比べられない状態かどうか）を、根拠のある範囲で書く。
6. 四つのアクション：要因すべてについて、なくす、下げる、上げる、新しく作る、のどれにするかを書き、新しく作る要因は業界がまだ提供していないものだけを入れる。なくすと下げるが費用を下げ、上げると新しく作るが買い手の価値を上げる、という対応も書く。根拠のない振り分けは「未確認」とする。
7. 新しいバリューカーブ（To-Be）：要因ごとの新しい提供水準を、今のキャンバスと同じ物差しで書く。続けて、焦点（少数の要因に絞れているか）、乖離（業界の線と形が離れているか）、魅力的なタグライン（買い手への一文が、線の形を正直に言えているか）の3つを、それぞれ合格か不合格かで判定し、根拠を書く。不合格の項目は、そのまま不合格と書く。
8. 費用と価値の確かめ：なくすと下げるで下がる費用が、上げると新しく作るの費用をまかなえるかを書く。費用の根拠がない部分は「未確認」と書き、価値革新が成立したとは書かない。価格をどうするかは、この出力では決めない。
9. やらないこと：この道具で扱わないものを名前で挙げる（例：六つのパスや買い手ユーティリティマップなどの別の道具の実施、価格や予算や発売計画の決定、相手を真似て全要因で上回ること）。
10. 出典行：最後に次の行をそのまま置く。
出典：W. Chan Kim、Renée Mauborgne『Blue Ocean Strategy』（Harvard Business Review Press、2005年、増補版2015年）。戦略キャンバスはブルーオーシャン戦略の中心的な診断ツールであり、バリューカーブはその基本要素である。
END OUTPUT SPEC
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact. A factor a run keeps at its current level is recorded under item 6 as 現状維持 with its reason; that is a disposition of an existing factor, not a fifth action, and it never substitutes for an action the grid is missing.

## Procedure (Master section 7 order)
Name the market as buyers see it, the buyer group including noncustomers, the user's own offer, and the major players. List the competing factors in buyers' words, price included, each with its buyer evidence or a 未確認 mark and a checking step. State the relative scale first (what low and high mean on this canvas), then plot each player's level per factor with its evidence state; gaps stay gaps and no line is drawn through an unevidenced point as if known. Read the as-is canvas only after the curves are drawn: where shapes coincide, where they part, and what buyers are left comparing on. Before designing, check the factor list and reading against alternatives and noncustomers, and record what that check changed or that it changed nothing. Run the four actions over every factor and fill the ERRC grid; created factors must be new to the industry; a missing action is named as a weakness, never filled with a token entry. Draw the to-be curve on the same factors and scale, adding created factors as new; judge focus, divergence, and the tagline honestly, and return a failed test to the four actions, not to the wording. Run the cost and value check: what eliminate and reduce save, what raise and create cost, what stays 未確認; value innovation is never written as achieved over an unexamined cost side. Branches: no rival levels can be evidenced at all, the output delivers the factor evidence list and the user's own curve labelled partial and states the diagnosis is not yet possible; the decider asks for a curve higher than rivals on every factor, the output records the request and reports its verdict under the three tests and the cost check rather than relabelling it.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named, from the Master section 13.3); F6 No additions rule; F7 Deviation classes (checked on every build and every output); F8 Reader layers (fixed shape, Master sections 15 and 16); F9 Internal self check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).
