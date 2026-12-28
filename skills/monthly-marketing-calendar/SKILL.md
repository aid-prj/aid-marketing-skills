---
name: monthly-marketing-calendar
legacy_id: SK-EX-100DAY-CALENDAR
version: "0.3.0"
description: "Plan a month of strategy-first, multi-channel marketing in seven steps with an AI assistant, from offer and strategy lock to a checked first week. Works for in-house corporate marketing teams managing external agencies as well as small businesses."
---

# Plan a Month of Marketing

Status: v0.3.0 (2026-12-28), upgraded from v0.2 DRAFT (2026-12-21) to generalize beyond small-business-only framing to in-house corporate marketing teams managing external agencies and multi-channel calendars, align with strategy-first slotting and voice-system-builder, and make the workflow assistant-agnostic. Execution layer: the weekly update applies (Section W). This skill publishes nothing itself; it produces the monthly plan record of F3.

## F1 Header block

- Skill ID: SK-EX-100DAY-CALENDAR
- Framework name: Strategy-First Monthly Marketing Calendar with an AI Assistant (One File per Decision, Separate Planner and Builder Sessions, 7 Steps from Strategy and Offer Lock to a Checked First Week). Japanese working name: AIアシスタントで1か月分のマーケティングを計画する（意思決定ごとに1ファイル、計画と作成の分離、戦略起点の7ステップ）.
- Author credit: AID only, in the exact credit line at F3.
- Skill version: v0.3.0 (2026-12-28).
- Master equivalent: the held practitioner source pinned at F2, extended with [AID] strategy-first slotting and corporate multi-channel / external-agency governance rules (clearly labeled [AID]).
- Last checked against sources: 2026-12-28.
- Job of this skill: given one offer, product line, or brand initiative (for an in-house corporate marketing team managing external agencies and multi-channel calendars, or for a small business), plan a month of marketing using separate planner and builder AI sessions, one file per decision, strategy-first slotting, and the 7 steps from offer/strategy lock to a checked first week.
- Scope statement: the monthly planning and strategy-first slotting run only. This skill does not teach a 100-day calendar, daily prompts, or ad-hoc theme lists; it locks strategy, target audience Category Entry Points (CEPs), brand voice contract, channel roles, and external-agency handoff boundaries before slotting weekly pieces.

## F2 Source pin and evidence discipline

Pinned practitioner source, held locally:

1. X Article by Phil (@rentierdigital), 2026-11-25, https://x.com/rentierdigital/status/2125513082738819306 (157 saves, 4 reposts, 1 quote, 50 likes, 24,099 views as read 2026-12-21; held in the shared discovery export beginning at line 2218). The original practitioner article uses a mainstream AI chat assistant and ChatSEO (Step 5 only); its prompt texts appear as images and are not transcribed, so this skill teaches the file setup, core planner/builder split, 7 steps, and weekly routine without inventing prompt text.

[AID] v0.3.0 generalization additions (explicitly labeled [AID]):
- Audience scope generalized from single-owner small businesses to in-house corporate marketing teams managing external agencies, internal stakeholders, and multi-channel calendars (owned long-form, social, email, search, and paid/partner briefs), while remaining fully usable by small businesses.
- Strategy-first slotting added to Steps 1 and 4: before slotting calendar rows, lock the target audience and CEPs, active brand voice contract (built with voice-system-builder), channel role assignments (hub/long-form vs. distribution/social vs. conversion asset), and owner vs. external-agency handoff boundaries.
- Assistant-agnostic execution: any capable AI assistant supporting separate fresh sessions over a project folder may run the planner and builder split.

Core workflow in order:

- Core split: the planner session locks the strategy/offer, reads real buyer or stakeholder words, proposes angles, and builds the brief and calendar, and never drafts posts; the marketing lead picks the angle; the builder session reads the brief and writes week 1 deliverables, and never alters the strategy or plan; the planner (or non-maker reviewer) checks the builder against the brief and sends fixes as a numbered list; the builder applies only the list and touches nothing else.
- Setup: one project folder with notes.md (raw offer and strategy notes), OFFER.md, BUYER-WORDS.md, PICK.md (written by the marketing lead), BRIEF.md (including voice contract reference and agency/channel boundaries), CALENDAR.md, SEARCH.md, WEEK1.md, FIXES.md; each step runs in a fresh AI session reading only the files it needs.
- Step 1. Lock the offer and strategy page (OFFER.md): what is offered, to whom (specific target buyer or corporate decision-maker and their CEPs), positioning and commercial terms (or conversion goal), what can be proven, and for corporate teams, internal/external agency ownership boundaries. Every unproven claim is tagged [NEEDS PROOF].
- Step 2. Collect the words target buyers actually use (BUYER-WORDS.md): gather real market language from forums, reviews, interviews, support logs, or comments verbatim with source URLs or internal record locators; keep 3 to 5 phrases word for word.
- Step 3. Propose 5 angles tied to real quotes, then have the marketing lead pick the angle in PICK.md (three lines) using business and strategic judgment.
- Step 4. Write the brief and strategy-first multi-channel calendar (BRIEF.md and CALENDAR.md): include the active brand voice contract (from voice-system-builder), a "never use" list of unproven or banned phrases, the one belief to shift by a target date, channel role assignments (hub asset live first on Monday that social, email, and partner posts point to), external-agency brief handoffs where applicable, and a disciplined conversion cadence (for example, at most one direct ask per week, on Friday, or zero hard CTA where the brand voice contract forbids it).
- Step 5. Ground the hub asset in live search intent (SEARCH.md): use a live search-data tool (the practitioner source uses ChatSEO; teams record whichever search tool they use) to verify commercial query intent and the page type search engines reward, then specify or build one hub page for that query.
- Step 6. Run a fresh builder session (WEEK1.md): read three files (BRIEF.md, CALENDAR.md, SEARCH.md) and draft week 1 pieces plus the hub page outline, citing the exact SEARCH.md or BRIEF.md line each piece relies on.
- Step 7. Send fixes as a numbered list (FIXES.md), never ask for a blind redo: the builder applies only the numbered list and returns a before-and-after table.
- Weekly routine: run the same three Monday prompts (review signals, slot next week against strategy, issue builder brief) in roughly 30 minutes.

Recorded caution from the discovery record: the original practitioner author is a ChatSEO affiliate, the worked example in the source (a fictional website designer for therapists: 19 pieces, one angle, one page, four asks) is fictional, nothing in the source example was published, and only week 1 was run end to end. No month beyond week 1 is presented as proven by the source, and no revenue or inquiry outcome is promised.

Evidence discipline: prompt texts from the source images are not held and are never invented. Buyer words enter BUYER-WORDS.md only verbatim with source URLs or verified internal record locators, or not at all.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one monthly plan record with the following eight fields in this order, followed by the credit line as the last line. One record covers one month's planning run for one offer or brand initiative.

Field 1. File setup and session-split record. The folder and its nine files as they stand (notes.md, OFFER.md, BUYER-WORDS.md, PICK.md, BRIEF.md, CALENDAR.md, SEARCH.md, WEEK1.md, FIXES.md), each marked present or not present. Confirmation on the face of the record: the planner session and the builder session are separate fresh AI sessions reading only the files each step needs, or any breach of that split recorded as it stands.

Field 2. Offer, strategy, and ownership lock (Step 1). The OFFER.md summary: what is offered, to whom (target audience, CEPs, and explicit exclusions), commercial terms or conversion goal, what can be proven, and for corporate teams, which channels or deliverables sit in-house versus with external agencies. Step 1 checks with results: buyer is a concrete imaginable person/role; scope and exclusions are explicit; every number or quote is proven or tagged [NEEDS PROOF] (any untagged unproven claim recorded as untagged).

Field 3. Buyer words record (Step 2). The 3 to 5 phrases kept verbatim with source URLs or verified internal record locators. Any phrase without a verifiable locator is recorded as not kept.

Field 4. Angle record (Step 3). The 5 angles proposed, each tied to a real verbatim quote from Field 3, and the angle the marketing lead picked in PICK.md in three lines. Any angle without a quote is recorded as unquoted.

Field 5. Strategy-first brief and multi-channel calendar record (Step 4). The BRIEF.md summary: active brand voice contract carried (built with voice-system-builder, or marked not supplied), "never use" list of unproven or banned phrases, and the one belief to change by a target date. The CALENDAR.md strategy-first slotting record: hub/long-form asset live first on Monday (standing, or not), channel role map (owned long-form, social, email, and external-agency handoffs where applicable), and weekly ask cadence compliant with the active brand voice contract.

Field 6. Search intent record (Step 5). The live search source used, named honestly as the team's chosen tool; the target commercial or category query, its intent ground from live data, and the page type search engines display; and the hub page specified or built (or marked not built).

Field 7. Builder and numbered-fixes record (Steps 6 and 7). Week 1 as drafted by a fresh builder session reading three named files, with the hub page outline and exact SEARCH.md / BRIEF.md citations (or missing citations named). The fixes sent as a numbered list (recording if a blind redo was mistakenly requested), and the builder's before-and-after table applying only the numbered list.

Field 8. Weekly routine, downstream handoff, and hold line. The Monday weekly routine status against the ~30-minute benchmark; downstream editorial handoff readiness (stop-ai-slop-jp, line-editing-ja, fact-checking-ja for Japanese deliverables; line-editing-en and fact-checking-en for English deliverables); every missing file, unrun step, or failed check; and the run's hold position. No piece count, traffic, inquiry, or sales outcome is promised; the practitioner source's fictional example may be named only as fictional.

出典行：最後に次の1行をそのまま書く。
出典：AID「SK-EX-100DAY-CALENDAR Plan a Month of Marketing」v0.3.0、2026-12-28。土台はXの実務記事1件（Phil @rentierdigital、2026-11-25、保存157件）であり、戦略起点のスロット設計・企業マーケティングチームおよび外部パートナー連携対応は[AID]による汎用化拡張である。ツール名と利用条件は2026-12-28時点の記録であり、使用前に各ツールの現在の案内で再確認する。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)

- CL1. Does Field 1 name all nine files as present or not present, and confirm the separate fresh planner and builder sessions, or record any breach?
- CL2. Does Field 2 carry the offer/strategy lock, target audience CEPs, external-agency ownership boundaries (if corporate), and all three Step 1 checks with untagged unproven claims named?
- CL3. Does Field 3 keep only verbatim phrases with source URLs or verified internal locators, at 3 to 5, with unkept phrases recorded as not kept?
- CL4. Does Field 4 record the 5 angles each tied to a quote, and the marketing lead's own pick in PICK.md in three lines?
- CL5. Does Field 5 carry the active brand voice contract reference, "never use" list, dated belief, strategy-first multi-channel calendar with Monday hub asset, and contract-compliant ask cadence?
- CL6. Does Field 6 name the search source used, the chosen query, its intent ground and page type, and the hub page built or not built?
- CL7. Does Field 7 record the builder's three files, its citations, the fixes as a numbered list, and the before-and-after table applying only the list?
- CL8. Does Field 8 record the Monday routine, downstream editorial handoff, and every open item, with no outcome promise and the worked example named only as fictional?
- CL9. Does the record contain zero invented prompt text, zero AI seat names, and zero em dashes (U+2014) or horizontal bars (U+2015)?
- CL10. Is the credit line exact and last?

## F5 Exclusions

Inventing prompt text not held in the source; letting the planner session draft posts or the builder session alter strategy; entering buyer phrases without verbatim source URLs or verified internal locators; letting the AI pick the strategic angle instead of the marketing lead in PICK.md; slotting calendar rows before locking strategy, CEPs, and brand voice contract; asking for a blind redo instead of a numbered fix list; presenting the source's fictional example as a target or result; hardcoding to a single named AI vendor or small-business-only assumptions; publishing, posting, or scheduling anything.

## F6 No additions rule

Only the F3 output in F8 layers. Where a team needs voice definition, run voice-system-builder; where a team needs weekly social hook iteration, run weekly-social-content-loop.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number or popularity figure stated without its F2 locator; D19 on the nine files, 7 steps, 3 to 5 phrases, 5 angles, and three lines of PICK.md.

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

Set up the folder and nine files with separate planner and builder sessions (Field 1); lock the offer, strategy, CEPs, and agency boundaries (Field 2); collect 3 to 5 verbatim buyer phrases with locators (Field 3); propose 5 quote-tied angles and record the lead's pick in PICK.md (Field 4); write the voice-contract-aligned brief and strategy-first multi-channel calendar (Field 5); ground the hub page in live search intent (Field 6); run a fresh builder session for week 1 and apply numbered fixes only (Field 7); close with the weekly routine, editorial handoff, and hold line (Field 8); run the F4 self-check.
