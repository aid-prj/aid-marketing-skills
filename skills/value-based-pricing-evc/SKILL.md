---
name: value-based-pricing-evc
legacy_id: value-based-pricing-evc
version: "0.1.7"
description: "Work out what an offer is worth to one customer compared with the next best alternative, after Nagle, Müller and Gruyaert. Use for business services and equipment when price is set only from cost."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Value-based pricing / Economic Value to the Customer (EVC)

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

Before producing any final recommendation, diagnosis, or commitment with **Value-based pricing / Economic Value to the Customer (EVC)** (`value-based-pricing-evc`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work out what an offer is worth to one customer compared with the next best alternative, after Nagle, Müller and Gruyaert. Use for business services and equipment when price is...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

=== OUTPUT SPECIFICATION BEGINS ===
Intake Pacing & Provisional Rebate/EVC Range Mode (会話ペースと暫定EVCレンジモード):
- **Intake research (質問上限):** use available evidence without further intake questions. Never dump all 9 English EVC fields at once.
- **Plain-Japanese Executive Card (基準価格・差分価値・目安上限カード):** Present the core finding in plain Japanese first: (1) 比較対象となる基準価格（競合・代替手段の実勢価格）, (2) 自社ならではの差分価値（プラス要素・導入コスト等のマイナス要素）, (3) 経済価値の目安上限レンジ, and (4) 営業本部・管理部門へ確認する未確定項目.
- **Provisional Rebate / EVC Range Mode (暫定レンジ出力):** When off-invoice rebates or one or more differentiation elements lack exact currency figures (e.g., pending sales-admin breakdown), do NOT stall the run on a blank HOLD. Compute a clearly labelled `暫定レンジ (Provisional Banded Estimate)` using supplied bounds, and log every unverified rebate or unmonetized element in Field 8 as a **Bounded Evidence Request (限定確認依頼)** with owner and due date.
Field 1. Scope and pin set: the customer (named segment or account type), the application or use, the offer being valued, the reference alternative (the next-best alternative that customer would actually choose), the currency, the time basis (per purchase, per period, or per unit of use), and the unit of use. Every member is either stated from supplied facts or written "not supplied". No member is inferred.
Field 2. Reference value: the reference alternative's price, pinned to Field 1's currency, time basis and unit of use, with its evidence state (supplied fact, supplied range, or not supplied). The seller's own price is never the reference value. A supplied range stays a range; it is never sharpened into a point.
Field 3. Differentiation value elements: one row per difference between the offer and the reference alternative that matters to this customer in this application. Each row states: the element; its direction (positive or negative for the customer); its kind (monetary or psychological); its money value in Field 1's currency and time basis, or "not supplied"; and its evidence state. Start-up costs and post-purchase costs are considered as elements in every audit, as negative elements where they apply, and are recorded as considered even when not supplied. [secondary: the element discipline in this field follows the EVE/EVC steps validated at secondary level; the Chapter 2 body text that governs it in the book is HOLD.]
Field 4. Economic value (total): stated only when Field 2 is supplied and every material Field 3 element carries a money value. Form: reference value plus the net differentiation value (positive elements minus negative elements). [secondary] When any required member is missing exact currency precision, emit a clearly labelled Provisional Banded Estimate (`暫定レンジ`) if bounded ranges are supplied (or HOLD if zero reference/value bounds exist) and list every missing member in Field 8's Bounded Evidence Request. Constructed or case arithmetic is labelled as arithmetic on supplied figures, never as a published result.
Field 5. Value capture and price implication: economic value is the ceiling context for price, not a price. This field states what share of the additional value, if any, the supplied facts support discussing, and records the price decision itself as a separate decision not made by this output. Inferring a saleable price from economic value alone is a failure of this output, in any wording.
Field 6. Cascade placement: which of the six Value Cascade choices (value creation; value communication; price structure; pricing policy; price competition; price setting) this audit informs, and which it does not touch. The audit's home is value creation; price setting is named as a later, separate choice. [A: Chapter 1, Exhibit 1.2 and book pp. 12-21.]
Field 7. Pyramid note: if the Strategic Pricing Pyramid is mentioned at all, it is stated only as the five-level device of Hogan and Nagle (2005) and the 5th edition (value creation; price structure; price and value communication; pricing policy; price level) [secondary], never as 7th-edition content. The 7th edition's organizing device is the Value Cascade. Omitting this field is preferred to misstating it.
Field 8. HOLD and uncertainty audit: every HOLD this audit touched (named from the Master's HOLD register), every member left not supplied, the uncertainty on each monetized element, and the observation that would settle or reopen the estimate.
Field 9. Decision trail: field, then element, then the source or evidence state it rests on (held primary with locator, [secondary] with its mark, supplied case fact, or not supplied). Reasoning stays traceable from this trail alone.
出典行：最後に次の1行をそのまま書く。
出典：Thomas T. Nagle、Georg Müller、Evert Gruyaert『The Strategy and Tactics of Pricing』（7th edition、Routledge）。経済価値の考え方の起源はForbis and Mehta（1981）として別に記す。
=== OUTPUT SPECIFICATION ENDS ===

## Procedure (how the skill runs; Master sections 7 and 13)

1. Fix the pin set first: customer, application or use, offer, reference alternative, currency, time basis, unit of use. Each member comes from supplied facts or is written "not supplied". Never assume a customer, an alternative or a price. A request that names no alternative is still run: the audit's first finding is the missing pin members and the observations that would supply them.
2. State the reference value from the alternative's own supplied or observed price only. The seller's own price is recorded as the seller's own price, in Field 1's context, never in Field 2. A supplied range stays a range.
3. List differentiation elements: one row per difference that matters to this customer in this application, signed, kind stated (monetary or psychological). Consider start-up costs and post-purchase costs in every run and record them, as negative elements where they apply. A difference with no evidence keeps its row with money value "not supplied"; it is never monetized from enthusiasm.
4. Monetize only what a stated basis supports (observed cost, observed revenue effect, supplied figure, labelled arithmetic). Psychological value without a money basis is described in its row, not summed.
5. Compute the total only on completeness: reference supplied and every material element monetized. Otherwise Field 4 is HOLD and lists exactly what is missing. Any arithmetic shown is labelled as arithmetic on supplied figures.
6. Record capture as a separate decision not made here, naming the inputs it would need (competition, policy, sensitivity), none of which this audit supplies. Never convert a total into a price, a discount or a rise, in any wording.
7. Place the audit on the Value Cascade: its home is value creation; name the choices it does not touch, with price setting a later separate choice. Mention the Strategic Pricing Pyramid only under its edition bound (Hogan and Nagle 2005 / 5th edition) [secondary], or omit Field 7.
8. Close with the HOLD and uncertainty audit (every HOLD touched, every not-supplied member, the settling or reopening observation) and the decision trail. Then assemble the reader layers of F8, run the F4 self-check in full and the F9 gate, and record the gate result with the build. Stop rule: any step that would need a Chapter 2 body rule, worked number or case stops at the hold and flags it; the audit continues only on what the held and [secondary] material supports. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Buyer stakes check before a price is quoted

Run this beside the procedure, before any price or scope is recommended. It adds a check and changes no output field: record its result inside the fields the output already has.

- Set the buyer's whole outlay against the size of the buyer's operation (or of the budget unit that pays), the other needs competing for the same working money, and what doing nothing would cost this buyer over the next three to nine months (or the period this buyer's own cycle makes realistic).
- If the buyer's operation cannot plausibly earn the outlay back, recommend a smaller scope that it can, or recommend declining, and say why in plain words. A sale the buyer cannot carry tends to end in haggling or regret.
- If the seller has no verified market price for this size of buyer, do not state one fixed figure. Draft the two questions the seller can put to the buyer (the budget range, and the commercial result expected), and until they are answered show a range marked 推定 with its basis. This holds the fixed figure only, not the draft.
- Don't use when: the item is a low-priced impulse purchase with a posted price, or the person asked only for a narrow edit of an existing price sheet or message.

Lineage: this check draws on Blair Enns (Pricing Creativity) and Peter Drucker on profit and risk. The wording and the steps are this library's own, not theirs.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master template section 16, Master section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (summary; the Master's section 3 is the record); Source facts (Master sections 0, 8 and 13.2, summary); Canonical Living-Doc Exit Save and Delta-Update Contract; Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27).
