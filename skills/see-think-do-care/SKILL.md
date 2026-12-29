---
name: see-think-do-care
description: "Structure audience targeting, content, and KPIs across the See-Think-Do-Care marketing framework. Use when matching audiences, content and measures to buying stages."
version: "0.1.8"
---

# See-Think-Do-Care

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: see-think-do-care | Framework: See-Think-Do-Care | Author credit: Avinash Kaushik, in the exact credit line at F3 | Skill version: v0.1.8 | Master: see-think-do-care Master v1.0 (2026-12-20), local ~internal Master record | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field See-Think-Do-Care plan reading at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as evidence and repair steps.

## F2 Source pin
Pin: Kaushik, Occam's Razor posts 2013 (P1) and 2015 (P2), kaushik.net, read first-hand in full, sections in Master source-gate. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **See-Think-Do-Care** (`see-think-do-care`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Structure audience targeting, content, and KPIs across the See-Think-Do-Care marketing framework):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Business and qualified audience: the business, what it sells, and its largest addressable qualified audience defined by behaviour that shares the relevant intent, not by demographics or psychographics alone; the qualification (the Q) stated specifically, neither too wide nor too narrow, or "not supplied" with the reading held.
Field 2. Four audience intent clusters, each defined in its own row: See is the largest addressable qualified audience with no commercial intent; Think is that audience displaying weak commercial intent through behaviour; Do is that audience with strong commercial intent, close to a purchase; Care is existing customers who have purchased multiple times or renewed, not people who purchased once only. A person is placed by intent shown in behaviour, never by channel, age, or job title alone, and a cluster with no case evidence is marked "not supplied".
Field 3. Content per cluster: for each cluster, the content or engagement point that meets that cluster's intent, built before marketing for that cluster; content made only for Do is named as a gap for the other clusters, and no cluster is assigned content written for a different cluster's intent.
Field 4. Marketing per cluster: for each cluster, how that cluster is reached (owned, earned, or paid, in that consideration order where the case supports it), with the creative and purpose matched to that cluster's intent; a buy now message aimed at See or Think is recorded as a mismatch, not as coverage.
Field 5. Measurement per cluster: for each cluster, one or two success measures aligned to what that cluster was asked to do, with cost effectiveness considered per cluster; See and Think are never judged by an immediate conversion rate alone, Do is judged on its transaction measures, and Care is judged on its own measures including lifetime value read as a Care measure; a measure with no case evidence is "not supplied".
Field 6. Coverage reading and decision: which clusters are genuinely served across content, marketing, and measurement together, which cluster is the earliest genuine gap, and one decision (proceed on the plan as read, repair the earliest gap first, or hold and gather cluster evidence), with one sentence on what this reading does not show, including that it does not show movement of people between clusters or any sales result.
Credit line, written exactly as the last line of every output: 出典：Avinash Kaushik, "See-Think-Do: A Content, Marketing, Measurement Business Framework", Occam's Razor, kaushik.net, 2013; and "See, Think, Do, Care Winning Combo: Content + Marketing + Measurement!", Occam's Razor, kaushik.net, 2015.
END OUTPUT SPEC
Routing: Dual AISAS is a separate framework, in `dual-aisas`. The short intake further down applies to a business of any size: ask for how this offer is really bought, reached and followed up, and for the counts this business really keeps.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- ST1. Is the qualified audience defined by behaviour, with a specific Q?
- ST2. Is See the largest qualified audience with no commercial intent?
- ST3. Is Think weak commercial intent and Do strong commercial intent, close to purchase?
- ST4. Is Care repeat purchase or renewal only, never one purchase?
- ST5. Is content per cluster inventoried before marketing per cluster, with mismatches recorded?
- ST6. Is measurement per cluster aligned to intent, with no cluster judged by conversion alone?
- ST7. Does the decision name the earliest genuine gap, or hold where cluster evidence is not supplied, with no movement or sales claim?

## F5 Exclusions
Funnel stage models as the framework; AIDA; AISAS; Dual AISAS (see-think-do-care); SIPS; RACE; demographics-only segmentation; channel-first planning; all-cluster conversion judging; Care after one purchase; invented thresholds, splits, or movement rates.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any proceed decision, D19 on every count (must trace to case sheet).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ② six fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 買う気の強さで分けた集まり, 店に関わりがありそうな人.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix Q, place clusters by behaviour, inventory content, inventory marketing, record measures, name earliest gap and decide.

Fix note, 2026-12-21 (fidelity fix track 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed. Re-check verdict: work/judging/see-think-do-care-muse-verdict-fix1.md.


## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 小規模事業者が「発信や広告のどれを優先すべきか迷っている」場合、F3の6項目に入る前に次の4点だけを簡潔に確認する。欠損は「未確認（not supplied）」として止めずに進める：
1. いま売っている商品・サービスと主な購入方法（店頭、予約、EC等）。
2. いま動かしている発信・集客手段（SNS、Googleマップ、チラシ、LINE等）。
3. 既存客へのフォロー手段があるか（リピート案内、口コミ依頼など）。
4. 手元にある数字（月間来店数、問い合わせ数、リピート率等。なければ「未確認」）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] See / Think / Do / Care 各層の人数や反応率が未測定の場合、規模やコンバージョン率を推測で埋めない。未測定の層は「未確認（not supplied）」と明記し、いま手元で1週間以内に確かめられる最小の計測（例：予約時の「どこで知りましたか」1問追加）を次の一手に置く。
## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.1.4)
Bumped title and header to v0.1.4, removed three dead cross-references not present in the Drive library while keeping the excluded model names intact, and added a 4-question Solo-Owner Minimum Intake plus an Unverified & Honesty Gate. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `see-think-do-care` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** See, Think, Do, Care / See、Think、Do、Care
- **Subject:** How people come to buy
- **Core question:** Are we only talking to people who are ready to buy?
- **Template slide count:** 3
- **Visual layout and drawing structure:** four groups of people, each bar shorter than the one above, and what each gets

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
