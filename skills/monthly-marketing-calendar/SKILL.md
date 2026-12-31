---
name: monthly-marketing-calendar
legacy_id: monthly-marketing-calendar
version: "0.3.5"
description: "Plan a month of strategy-first, multi-channel marketing in seven steps with an AI assistant, from offer and strategy lock to a checked first week. Works for in-house corporate marketing teams managing external agencies as well as small businesses. Use when planning a month of marketing activity."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Plan a Month of Marketing

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** with no locked offer or strategy, draft them from what was given and plan the whole month in the same reply. Do not wait on intake questions.

Status: v0.3.2 (2026-12-28), upgraded from v0.2 DRAFT (2026-12-21) to generalize beyond small-business-only framing to in-house corporate marketing teams managing external agencies and multi-channel calendars, align with strategy-first slotting and voice-system-builder, and make the workflow assistant-agnostic. Execution layer: the weekly update applies (Section W). This skill publishes nothing itself; it produces the monthly plan record of F3.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The locked offer and strategy, channels, and the month being planned.

**Outputs**
- A month plan and a checked first week.

**Failure behaviour**
- If the offer or strategy is not locked, stop before planning the month.
- If strategy changed after an earlier calendar, do not reuse that calendar until it is re-checked.

## F1 Header block

- Skill ID: monthly-marketing-calendar
- Framework name: Strategy-First Monthly Marketing Calendar with an AI Assistant (One File per Decision, Separate Planner and Builder Sessions, 7 Steps from Strategy and Offer Lock to a Checked First Week). Japanese working name: AIアシスタントで1か月分のマーケティングを計画する（意思決定ごとに1ファイル、計画と作成の分離、戦略起点の7ステップ）.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v0.3.5 (2026-12-29).
- Master equivalent: the held practitioner source pinned at F2, extended with [Local] strategy-first slotting and corporate multi-channel / external-agency governance rules (clearly labeled [Local]).
- Last checked against sources: 2026-12-28.
- Job of this skill: given one offer, product line, or brand initiative (for an in-house corporate marketing team managing external agencies and multi-channel calendars, or for a small business), plan a month of marketing using separate planner and builder AI sessions, one file per decision, strategy-first slotting, and the 7 steps from offer/strategy lock to a checked first week.
- Scope statement: the monthly planning and strategy-first slotting run only. This skill does not teach a 100-day calendar, daily prompts, or ad-hoc theme lists; it locks strategy, target audience Category Entry Points (CEPs), brand voice contract, channel roles, and external-agency handoff boundaries before slotting weekly pieces.

## F2 Source pin and evidence discipline

Pinned practitioner source, held locally:

1. X Article by Phil (@rentierdigital), 2026-11-25, https://x.com/rentierdigital/status/2125513082738819306 (157 saves, 4 reposts, 1 quote, 50 likes, 24,099 views as read 2026-12-21; held in the shared discovery export beginning at line 2218). The original practitioner article uses a mainstream AI chat assistant and ChatSEO (Step 5 only); its prompt texts appear as images and are not transcribed, so this skill teaches the file setup, core planner/builder split, 7 steps, and weekly routine without inventing prompt text.

[Local] v0.3.0 generalization additions (explicitly labeled [Local]):
- Audience scope generalized from single-owner small businesses to in-house corporate marketing teams managing external agencies, internal stakeholders, and multi-channel calendars (owned long-form, social, email, search, and paid/partner briefs), while remaining fully usable by small businesses.
- Strategy-first slotting added to Steps 1 and 4: before slotting calendar rows, lock the target audience and CEPs, active brand voice contract (built with voice-system-builder), channel role assignments (hub/long-form vs. distribution/social vs. conversion asset), and owner vs. external-agency handoff boundaries.
- Assistant-agnostic execution: any capable AI assistant supporting separate fresh sessions over a project folder may run the planner and builder split.

Core workflow in order:

- Core split: the planner session locks the strategy/offer, reads real buyer or stakeholder words, proposes angles, and builds the brief and calendar, and never drafts posts; the marketing lead picks the angle; the builder session reads the brief and writes week 1 deliverables, and never alters the strategy or plan; the planner (or non-maker reviewer) checks the builder against the brief and sends fixes as a numbered list; the builder applies only the list and touches nothing else.
- Setup: one project folder with notes.md (raw offer and strategy notes), OFFER.md, BUYER-WORDS.md, PICK.md (written by the marketing lead), BRIEF.md (including voice contract reference and agency/channel boundaries), CALENDAR.md, SEARCH.md, WEEK1.md, FIXES.md; each step runs in a fresh AI session reading only the files it needs.
- Step 1. Lock the offer and strategy page (OFFER.md): what is offered, to whom (specific target buyer or corporate decision-maker and their CEPs), positioning and commercial terms (or conversion goal), what can be proven, and for corporate teams, internal/external agency ownership boundaries. Every unproven claim is tagged [NEEDS PROOF].
- Step 2. Collect the words target buyers actually use (BUYER-WORDS.md): gather real market language from forums, reviews, interviews, support logs, or comments verbatim with source URLs or internal record locators; keep relevant phrases word for word.
- Step 3. Propose distinct angles tied to real quotes, then have the marketing lead pick the angle in PICK.md (three lines) using business and strategic judgment.
- Step 4. Write the brief and strategy-first multi-channel calendar (BRIEF.md and CALENDAR.md): include the active brand voice contract (from voice-system-builder), a "never use" list of unproven or banned phrases, the one belief to shift by a target date, channel role assignments (what goes live first, when, what points to it: from research), external-agency brief handoffs where applicable, and a disciplined conversion cadence (ask frequency from research; none where the contract forbids).
- Step 5. Ground the hub asset in live search intent (SEARCH.md): use a live search-data tool (the practitioner source uses ChatSEO; teams record whichever search tool they use) to verify commercial query intent and the page type search engines reward, then specify or build one hub page for that query.
- Step 6. Run a fresh builder session (WEEK1.md): read three files (BRIEF.md, CALENDAR.md, SEARCH.md) and draft week 1 pieces plus the hub page outline, citing the exact SEARCH.md or BRIEF.md line each piece relies on.
- Step 7. Send fixes as a numbered list (FIXES.md), never ask for a blind redo: the builder applies only the numbered list and returns a before-and-after table.
- Weekly routine: run the same three Monday prompts (review signals, slot next week against strategy, issue builder brief) in roughly 30 minutes.

Recorded caution from the discovery record: the original practitioner author is a ChatSEO affiliate, the worked example in the source (a fictional website designer for therapists: 19 pieces, one angle, one page, four asks) is fictional, nothing in the source example was published, and only week 1 was run end to end. No month beyond week 1 is presented as proven by the source, and no revenue or inquiry outcome is promised.

Evidence discipline: prompt texts from the source images are not held and are never invented. Buyer words enter BUYER-WORDS.md only verbatim with source URLs or verified internal record locators, or not at all.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Plan a Month of Marketing** (`monthly-marketing-calendar`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Plan a month of strategy-first, multi-channel marketing in seven steps with an AI assistant, from offer and strategy lock to a checked first week. Works for in-house corporate...):

1. **Verified audience content consumption and search/topic demand**: Dated analytics, search/social topic data, customer questions, or reader feedback showing what the target buyer actually seeks (dated within 90 days).
2. **Baseline owned-channel performance and conversion bridge**: Actual reach, engagement, click-through, and inquiry/lead conversion rates by format over the last 90 days.
3. **Competitor and whitespace content audit**: Dated scan of rival content formats, recurring topics, and underserved buyer questions in the target channels (dated within 60 days).
4. **Team editorial capacity and governance constraints**: Verified weekly production hours, subject-matter expert availability, and compliance/approval timelines (dated within 60 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (90-day owned-channel performance pull, buyer-question/search-demand audit, competitor whitespace scan, and editorial capacity check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES

BEGIN OUTPUT SPEC
The output is one monthly plan record with the following eight fields in this order, followed by the credit line as the last line. One record covers one month's planning run for one offer or brand initiative.

Intake Pacing (会話ペース): use available evidence without further intake questions. Default immediately to the **1-Page Japanese Monthly Content Plan Table (1枚月間コンテンツ計画表)** so corporate and solo marketers do not need developer-style multi-file setups.

Field 1. Single-Page Monthly Plan Setup (Default Corporate Path). Confirm the single 1-page Japanese Monthly Content Plan table (週次テーマ・チャネル・担当者／外注区分・公開予定日・確認ステータス) as the primary working record, with missing inputs flagged `暫定` instead of blocking. *(Optional Power-User Appendix: teams that prefer file-based automation may split the plan into nine Markdown files  -  notes.md through FIXES.md  -  and separate planner/builder sessions, but this split is strictly optional and never required for standard marketing runs.)*

Field 2. Offer, strategy, and ownership lock (Step 1). The OFFER.md summary: what is offered, to whom (target audience, CEPs, and explicit exclusions), commercial terms or conversion goal, what can be proven, and for corporate teams, which channels or deliverables sit in-house versus with external agencies. Step 1 checks with results: buyer is a concrete imaginable person/role; scope and exclusions are explicit; every number or quote is proven or tagged [NEEDS PROOF] (any untagged unproven claim recorded as untagged).

Field 3. Buyer words record (Step 2). The phrases kept verbatim with source URLs or verified internal record locators. Any phrase without a verifiable locator is recorded as not kept.

Field 4. Angle record (Step 3). The angles proposed, each tied to a real verbatim quote from Field 3, and the angle the marketing lead picked in PICK.md in three lines. Any angle without a quote is recorded as unquoted.

Field 5. Strategy-first brief and multi-channel calendar record (Step 4). The BRIEF.md summary: active brand voice contract carried (built with voice-system-builder, or marked not supplied), "never use" list of unproven or banned phrases, and the one belief to change by a target date. The CALENDAR.md strategy-first slotting record: what goes live first, as researched (standing, or not), channel role map (owned long-form, social, email, and external-agency handoffs where applicable), and weekly ask cadence compliant with the active brand voice contract.

Field 6. Search intent record (Step 5). The live search source used, named honestly as the team's chosen tool; the target commercial or category query, its intent ground from live data, and the page type search engines display; and the hub page specified or built (or marked not built).

Field 7. Week 1 Draft and Numbered-Fixes Record (Steps 6 and 7). Week 1 draft outline and key messages linked directly to the Field 5 brief and Field 6 search intent (or missing citations named). Any editorial revisions are logged as a concise numbered fix list (avoiding blind full-rewrites) with a before-and-after change check. *(Teams using the optional power-user multi-file appendix may run Week 1 in a separate fresh builder session.)*

Field 8. Weekly routine, downstream handoff, and hold line. The Monday weekly routine status against the ~30-minute benchmark; downstream editorial handoff readiness (stop-ai-slop-jp, line-editing-ja, fact-checking-ja for Japanese deliverables; line-editing-en and fact-checking-en for English deliverables); every missing file, unrun step, or failed check; and the run's hold position. No piece count, traffic, inquiry, or sales outcome is promised; the practitioner source's fictional example may be named only as fictional.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「Monthly Marketing Calendar (Plan a Month of Marketing)」v0.3.1、2026-12-28。戦略起点の月間スロット設計、1枚月間コンテンツ計画表、および企業マーケティングチーム・外部パートナー連携対応ルールは[Local]による標準化設計である。
END OUTPUT SPEC
Before Field 5 slots any row, research what the month itself holds from four sources: the business (offers, launches, stock, capacity, dates it controls), its customers (when they buy, use, run out, renew or decide), third parties (sellers, partners, media, regulators) and the outside world (seasons, events, deadlines). Record each find with its source and date, then let the locked strategy decide which ones enter the calendar and at what pace. For Field 6, first establish where these buyers actually begin: use search intent and a hub page only when the research shows they search; otherwise ground the main asset in evidence from the place they do begin, and record that source in the same field. Where a self-check item names a fixed weekday, asset or count, check the researched choice instead.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)

- CL1. Does Field 1 establish the 1-page Japanese Monthly Content Plan table as the default working record (or, if the optional power-user appendix was chosen, record the split cleanly)?
- CL2. Does Field 2 carry the offer/strategy lock, target audience CEPs, external-agency ownership boundaries (if corporate), and all three Step 1 checks with untagged unproven claims named?
- CL3. Does Field 3 keep only verbatim phrases with source URLs or verified internal locators, with unkept phrases recorded as not kept?
- CL4. Does Field 4 record the proposed angles each tied to a quote, and the marketing lead's own pick in PICK.md in three lines?
- CL5. Does Field 5 carry the active brand voice contract reference, "never use" list, dated belief, strategy-first multi-channel calendar with Monday hub asset, and contract-compliant ask cadence?
- CL6. Does Field 6 name the search source used, the chosen query, its intent ground and page type, and the hub page built or not built?
- CL7. Does Field 7 record the Week 1 draft and numbered fixes on the default 1-Page Japanese Monthly Content Plan Table, with its citations, the fixes as a numbered list, and the before-and-after table applying only the list (checking the builder's three files only when the optional power-user multi-file appendix was chosen)?
- CL8. Does Field 8 record the Monday routine, downstream editorial handoff, and every open item, with no outcome promise and the worked example named only as fictional?
- CL9. Does the record contain zero invented prompt text, zero AI seat names, and zero em dashes (U+2014) or horizontal bars (U+2015)?
- CL10. Is the credit line exact and last?

## F5 Exclusions

Inventing prompt text not held in the source; letting the planner session draft posts or the builder session alter strategy; entering buyer phrases without verbatim source URLs or verified internal locators; letting the AI pick the strategic angle instead of the marketing lead in PICK.md; slotting calendar rows before locking strategy, CEPs, and brand voice contract; asking for a blind redo instead of a numbered fix list; presenting the source's fictional example as a target or result; hardcoding to a single named AI vendor or small-business-only assumptions; publishing, posting, or scheduling anything.

## F6 No additions rule

Only the F3 output in F8 layers. Where a team needs voice definition, run voice-system-builder; where a team needs weekly social hook iteration, run weekly-social-content-loop.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number or popularity figure stated without its F2 locator; D19 on the nine files, 7 steps, the source’s examples of phrase and angle counts, and three lines of PICK.md. Use only supported angles and actual buyer language in the work.

## F8 Reader layers

Order: ① the governing box (F1 header facts and F2 tool note in short form), ② the full output (Fields 1 to 8 in order, credit line exact and last), ③ the plain block: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / チーム・外部パートナーへの伝え方.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before delivery; record with the build; a failed gate never reaches production.

## F10 Test hooks

Verify with a worked monthly planning run for an in-house corporate marketing team managing an external creative agency across owned long-form and social channels, confirming strategy-first slotting and clean planner/builder separation.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in reader output. Locators live in F1 and F2 only.

## F12 Custody

New version beside old, never shorter.

## Section W: weekly update (execution layer)

This skill relies on AI assistant session workflows and live search-data tools, which evolve rapidly. Its last-checked date is in F1. A weekly refresh re-checks whether fresh-session folder workflows remain supported by mainstream AI assistants, whether the team's search-data tool still returns query intent and page-type data, and whether external platform cadence assumptions have shifted. Moved ground triggers a new minor version.

## Procedure

Start from the 1-Page Japanese Monthly Content Plan Table (1枚月間コンテンツ計画表) as the default working record (Field 1), treating the nine-file split with separate planner and builder sessions as an optional power-user appendix only; lock the offer, strategy, CEPs, and agency boundaries (Field 2); collect relevant verbatim buyer phrases with locators (Field 3); propose distinct quote-tied angles and record the lead's pick in PICK.md (Field 4); write the voice-contract-aligned brief and strategy-first multi-channel calendar (Field 5); ground the hub page in live search intent (Field 6); run a fresh builder session for week 1 and apply numbered fixes only (Field 7); close with the weekly routine, editorial handoff, and hold line (Field 8); run the F4 self-check.
