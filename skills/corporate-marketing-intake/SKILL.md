---
name: corporate-marketing-intake
legacy_id: SK-RT-001
version: "1.0.8"
description: "Build a verified minimum corporate fact sheet for Japanese in-house marketing teams (B2B, B2C, SaaS, or brand teams) before chain routing or diagnosis. Captures commercial baseline, customer and channel evidence, stakeholder constraints, and open unknowns without diagnosing or choosing tactics."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Corporate Marketing Intake (In-House B2B/B2C/SaaS Fact Sheet)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** fill the record yourself from what was given and what you find, instead of asking the intake questions. Mark each guess as assumed, hand the record to the next step, and continue.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Corporate Marketing Intake (In-House B2B/B2C/SaaS Fact Sheet)** (`corporate-marketing-intake`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build a verified minimum corporate fact sheet for Japanese in-house marketing teams (B2B, B2C, SaaS, or brand teams) before chain routing or diagnosis. Captures commercial...):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
- **Entry Step Roadmap (directors, 1 line):** at the first intake turn, right after the opening and the Turn 1 provisional draft below, show busy directors the remaining path in one plain-Japanese line: 「上に、いまのご依頼だけで作った仮の下書きを置きました。このあと、下の3問の確認と戦略の整理を経て、1枚メモに仕上げます。」 Do not add steps, codes, or skill names to that line.
- **Turn 1 provisional draft (first-turn value):** on Turn 1, when the requester asks for a deliverable, return a short provisional draft first, built only from the facts in the prompt, and mark every missing item `[要確認: <missing item>]`. Place the 3-question Fast-Track Core under that draft, so the marketer gets immediate draft value on the very first turn instead of questions alone. Keep the 3-question limit. The provisional draft restates the requested deliverable from prompt facts only: it does not diagnose a root cause, name a constraint, choose a tactic, or invent figures, and it never presents itself as a finished or approved deliverable. On later turns, update the same draft with the answers received and replace filled `[要確認: ...]` slots with supplied facts.

**Interactive Pacing Rule (mandatory for live turns):** Never dump all sub-items of Fields 1 to 4 in one turn. use available evidence without further intake questions, starting with the **3-question Fast-Track Core**:
1. 今回決めたいことと期限（いつまでに、誰の判断が必要か）
2. 決める人とその人の気がかり（上司や関係者が気にしている点）
3. 今わかる範囲の数字・感覚（正確な記録が手元になければ「おおよその感覚」でも可）
Allow the requester to skip any unavailable item directly into Field 5 (Evidence-Gap Register) without blocking Turn 2 progression. Ask follow-up questions (at most 3 to 4 per turn) only for items required to unlock routing.

Field 1. Request and organizational context: the requester's pain or request quoted or closely restated in their own words without framework jargon; company, business unit, and brand or product line; business model (B2B, B2C, SaaS, subscription, enterprise, or hybrid); requester role and decision authority; hard deadline and time horizon; stated budget and headcount limits; and any active executive request or proposed tactic (recorded strictly as a stakeholder statement, not as evidence). Missing elements are marked "not supplied".

Field 2. Verified commercial baseline: internal commercial numbers supplied for the scoped product or unit, each tagged with its source record, date range, and status (`supplied` or `not supplied`):
- Revenue, unit volume, pipeline, or ARR/MRR trend over the relevant period.
- Pricing structure, list vs. realized price, discount or rebate records, and gross margin or unit economics (CAC, LTV, payback) where relevant to the problem.
- Customer base, cohort retention, renewal rate, churn rate, or expansion/upsell records where relevant.
- Current marketing spend by major category and committed agency or media contracts.
No figure may be invented or inferred. **Provisional Estimate Mode** (aligned with `boss-agreement-kit` and `ficc-strategy-quadrant`): when the requester has a same-day or imminent deadline and provides rough verbal operational figures (e.g., approximate monthly inquiries, rough spend, or field-sales reports) without Finance/CRM exports on hand, carry each figure explicitly tagged `【仮値・本人感覚】` alongside its retrieval task in Field 5 rather than discarding it as `not supplied`. Never upgrade a `【仮値・本人感覚】` figure to a verified `[SUPPLIED]` record.

Field 3. Customer and channel evidence: verified behavioural and market records, each tagged with source, date, and status (`supplied` or `not supplied`):
- Direct customer evidence: CRM win/loss logs, churn/cancellation reasons, sales call notes, customer interview records, support tickets, or NPS/CSAT verbatim logs.
- Channel and funnel evidence: web/product analytics, conversion rates by stage, search demand or share-of-search records, organic/content inflow, email/CRM engagement, or paid media performance.
- Competitive and substitution evidence: named competitors customers actually compare against or switch to, public pricing/offer shifts, and observed buyer alternatives.
- For content or SEO/GEO cases (C6 entry): current search-demand records, existing content inventory, and current AI-answer presence.

Field 4. Stakeholder, governance, and operational constraints:
- Named decision owners and approvers (who signs off on strategy, budget, pricing, brand, legal, or publishing).
- Non-negotiable guardrails: legal, regulatory, compliance, disclosure, brand-voice, or channel restrictions.
- Active initiatives already running: any decided change, campaign, pricing test, or vendor engagement currently live whose results have not yet been read (needed for R6 measurement check in `front-door-triage`).
- Internal capacity and data-access limits (which teams or systems hold missing records).

Field 5. Open unknowns and evidence-gap register: a numbered table listing every fact marked "not supplied" in Fields 2 to 4 that blocks honest diagnosis or chain entry. Each row states:
1. Missing fact (concrete record name, e.g., "past 4 quarters renewal rate by customer tier").
2. Why it matters (which downstream routing signal or chain entry gate depends on it).
3. Internal owner or system most likely to hold it (e.g., CRM / RevOps, Finance, CS lead, Sales Ops).
4. Minimum effort to retrieve (same-day pull / 1 to 3 days / requires new research via `research-protocol` or `the-mom-test`).
5. Whether the gap is a hard blocker for routing or can be carried as a named provisional gap.

Field 6. Intake readiness verdict and re-entry handoff:
- Verdict: exactly one of:
  - `READY FOR ROUTING`: all minimum facts needed for `front-door-triage` R4 diagnosis and target chain entry are supplied and verified; re-enters `front-door-triage` at R3 to advance directly into R4.
  - `READY WITH PROVISIONAL GAPS`: core commercial and behavioural facts (including rough verbal figures tagged `【仮値・本人感覚】` under Provisional Estimate Mode when the requester faces a same-day or imminent meeting deadline) are sufficient to run R4 diagnosis provisionally; re-enters `front-door-triage` at R3 to advance into R4 provisionally with exact open gaps and post-meeting verification tasks carried forward in Field 5 and never upgraded to settled facts.
  - `TOO THIN TO ROUTE - RETURN LIST ISSUED`: even provisional core facts are absent so diagnosis would rest on pure invention; chain selection stays held at R3 until the named hard-blocker rows in Field 5 are returned.
- Re-entry contract: names the exact facts (`intake_return_facts`) passed back to `front-door-triage` R3 (or required from the requester to unlock R3 re-entry), confirms whether the case is corporate (stays on `corporate-marketing-intake`) or local small business (redirect to `little-data-intake`), and states zero diagnostic conclusions or tactic choices.

Credit line, written exactly as the last line of the framework output:
出典：corporate-marketing-intake「コーポレート・マーケティング・インテーク（社内マーケター向け事実整理シート）」はライブラリの独自メソッドです。
END OUTPUT SPEC

## Procedure
1. Read the raw request and any attached internal documents or notes from `front-door-triage` R0.
2. Confirm corporate scope (B2B, B2C, SaaS, brand, or multi-unit company). If local small business, redirect to `little-data-intake`.
   - Where the case is neither clearly corporate nor a local small business, choose by the records: if internal sales, customer or budget records exist or can be asked for, stay here; if only public sources exist, use `little-data-intake`. Record the choice and its reason. In Field 1, state who buys and how they pay as two separate facts.
3. On Turn 1, when the requester asks for a deliverable, return the short provisional draft with `[要確認: ...]` gaps first. Then apply the Interactive Pacing Rule: place at most 3 to 4 plain-Japanese questions per turn under the draft, starting with the 3-question Fast-Track Core (今回決めたいことと期限 / 決める人と気がかり / 今わかる範囲の数字・感覚). Allow skipping unavailable items directly to Field 5.
4. Populate Field 1 verbatim/faithfully in the requester's words, separating executive wishes from facts, and record rough verbal figures tagged `【仮値・本人感覚】` under Provisional Estimate Mode when same-day deadlines apply.
5. Extract every supplied commercial number into Field 2 and every customer/channel/competitor record into Field 3, tagging source and date; mark every missing relevant record "not supplied".
6. Capture decision owners, guardrails, and any already-running decided changes in Field 4.
7. Build the Field 5 evidence-gap register with internal holders and retrieval effort.
8. Issue the Field 6 readiness verdict and `intake_return_facts` handoff back to `front-door-triage` R3.
9. Run F4 self-check (CI1 to CI7), render and visually verify the terminal PNG summary card, and deliver in F8 layers.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
