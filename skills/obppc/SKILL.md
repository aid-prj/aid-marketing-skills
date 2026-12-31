---
name: obppc
version: "0.1.7"
description: "Plan a product range by occasion, brand, package, price and channel (OBPPC), after The Coca-Cola Company. Use when the same product sells in different places, sizes and moments."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# OBPPC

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

Before producing any final recommendation, diagnosis, or commitment with **OBPPC** (`obppc`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Plan a product range by occasion, brand, package, price and channel (OBPPC), after The Coca-Cola Company. Use when the same product sells in different places, sizes and moments):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)
BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=Architecture decision | Type=the decision for this portfolio stated first, per demand space: fill, hold, clear overlap, or leave empty, each with its reason, or HOLD for any space whose occasion or channel evidence is not supplied | Allowed unknowns=HOLD is written per space, never filled in with an invented assignment | Dependencies=whole brief | Next decision=fixes every later field
[Local] Table=Output specification | Field=Demand space grid | Type=the full grid of occasions by channels, with the total number of demand spaces stated, and every space classified as filled, white space, overlap, no viable demand, or not supplied | Allowed unknowns=a space whose evidence is not supplied is classified not supplied, never guessed | Dependencies=brief facts | Next decision=states what exists before anything is assigned
[Local] Table=Output specification | Field=Occasion assignment | Type=each occasion stated tightly enough to picture the person, the moment and the pack, with the evidence for that occasion and its state: supplied, provisional, or not supplied | Allowed unknowns=an occasion with no evidence stays provisional or not supplied, never presented as researched | Dependencies=brief | Next decision=stops a category wide label being treated as an occasion
[Local] Table=Output specification | Field=Brand assignment | Type=for each served space, the one brand from the portfolio assigned to it, with the reason from the brief, and any space where two brands are assigned named as an overlap to resolve | Allowed unknowns=not supplied when the portfolio list is not supplied | Dependencies=demand space grid | Next decision=one brand per served space
[Local] Table=Output specification | Field=Pack assignment | Type=for each served space, the pack format and size assigned, whether it is a pack the business already makes or a new pack, and the fit reason tied to the occasion | Allowed unknowns=not supplied when pack data is not supplied | Dependencies=occasion assignment | Next decision=states what physically goes into each space
[Local] Table=Output specification | Field=Price assignment | Type=for each served space, the price point assigned and its price per unit relation to the other packs in the grid, so larger packs read as better value per unit than smaller ones where the brief supports it, with the evidence state per price | Allowed unknowns=a price not supplied stays not supplied, never invented | Dependencies=pack assignment | Next decision=stops the ladder contradicting itself
[Local] Table=Output specification | Field=Channel assignment | Type=for each served space, the channel it is served in and the shopping mission of that channel as supplied, with any space served in a channel whose mission contradicts the occasion named | Allowed unknowns=channel mission not supplied is written, never assumed | Dependencies=demand space grid | Next decision=keeps the same range from being applied everywhere by default
[Local] Table=Output specification | Field=Overlap, white space and cost check | Type=every overlap space named with the packs competing inside it and the resolution decided; every white space named with whether it will be filled, and if filled, whether the fill uses an existing pack or a new pack and what the new pack's cost side is, or not supplied; every space left empty named with its reason | Allowed unknowns=a new pack cost not supplied is written, never assumed to be zero | Dependencies=whole grid | Next decision=stops coverage being bought with hidden cost
[Local] Table=Output specification | Field=Exclusions | Type=what this decision will not do, named from section 9, stated as guidance for this case, including never promising a sales result, never treating a broad category label as an occasion, and never filling a space from evidence that is not supplied | Allowed unknowns=none | Dependencies=architecture decision | Next decision=stops the known failures of this framework
[Local] Table=Output specification | Field=Evidence ledger and review trigger | Type=each input used, its source in the brief, observation separated from inference, every not supplied point listed; and the date or observation that reopens the grid, on a yearly refresh with the money carrying spaces re-read sooner, and the next evidence to gather | Allowed unknowns=not supplied is written, never filled in | Dependencies=whole output | Next decision=makes the decision auditable and sets when it is rechecked
[Local] Example=Blank template | Decision=supply | Grid=supply | Occasion=supply | Brand=supply | Pack=supply | Price=supply | Channel=supply | Check=supply | Exclusions=supply | LedgerAndReview=supply
[Local] Item=Decision trail | Value=Keep the architecture decision first. The occasion is defined tightly or the space is HOLD. A new pack is never costless: its cost side is stated or written not supplied. An overlap is named as a cost, never counted as coverage. Every figure that comes from the secondary record is marked SECONDARY in this framework layer.
出典行：最後に次の1行をそのまま書く。
出典：obppc OBPPC（The Coca-Cola Company 起源、Coca-Cola Hellenic、2011）。定義は保持した一次資料（Coca-Cola Hellenic 年次報告書、2011）により、それ以外の要素は二次資料に基づく（SECONDARY）。
END OUTPUT SPEC
The ten fields are produced in the block's order: Architecture decision; Demand space grid; Occasion assignment; Brand assignment; Pack assignment; Price assignment; Channel assignment; Overlap, white space and cost check; Exclusions; Evidence ledger and review trigger; and the credit line as the output's last element of the framework layer, character exact. Where the F3-A trigger holds (the brief's portfolio is a single brand), the small-portfolio form at F3-A replaces the presentation of the Brand, Pack, Price and Channel assignment fields and compresses the Evidence ledger as it specifies; every classification and check is unchanged, and the credit line stays last and character exact.

## Procedure (Master section 7)
1. Pin the market, category, period, occasion list with evidence, channel list with missions, current brands and packs with prices, and the portfolio strategy already set. Missing occasion or channel evidence means the affected spaces are HOLD.
2. Define each occasion tightly, picturing the person, the moment and the pack. Replace any category wide label before proceeding.
3. Draw the grid, occasions by channels, count the demand spaces, and drop the existing packs into it, one space at a time.
4. Classify every space: filled, white space, overlap, no viable demand, or not supplied.
5. Decide per space: fill, hold, clear overlap, or leave empty, with the reason. Rank fills and overlap clearances against each other.
6. Assign brand, pack and price inside each served space, check price per unit coherence and channel mission fit, state the cost side of any new pack, write the exclusions, and set the review trigger.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3-A Small-portfolio form (verbatim from the Master, section 2S-A); F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never printed in an output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (labels and definitions from the Master, section 3); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
