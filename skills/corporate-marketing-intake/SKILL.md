---
name: corporate-marketing-intake
legacy_id: SK-RT-001
version: "1.0.4"
description: "Build a verified minimum corporate fact sheet for Japanese in-house marketing teams (B2B, B2C, SaaS, or brand teams) before chain routing or diagnosis. Captures commercial baseline, customer and channel evidence, stakeholder constraints, and open unknowns without diagnosing or choosing tactics."
---

# Corporate Marketing Intake (In-House B2B/B2C/SaaS Fact Sheet)

## F1 Header block
Skill ID: corporate-marketing-intake | Skill: Corporate Marketing Intake (In-House B2B/B2C/SaaS Fact Sheet) | Author credit: AID, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28, Chain C1 V4 Round 2 polish on v1.0.3) | Scope: reusable corporate pre-routing intake for Japanese in-house corporate marketing teams (B2B, B2C, SaaS, multi-product, and brand organizations).
Scope statement: this skill produces only the six-field corporate intake fact sheet specified at F3 (request and organizational context, verified commercial baseline, customer and channel evidence, stakeholder and governance constraints, open unknowns and evidence-gap register, intake readiness verdict and re-entry handoff). It is invoked by `front-door-triage` at R3 whenever a corporate marketing case fails the thin-facts gate. It does not diagnose constraints, run root-cause trees, choose a marketing strategy, or recommend tactics. For local small businesses (single shops, clinics, local trades), route to `little-data-intake` instead. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [AID] AID original intake protocol built from the 2026-12-28 Front-Door Router and Chains C7 to C11 meta-audit findings, which established that small-business map/review intake (`little-data-intake`) cannot supply the internal CRM, renewal, pricing/discount, pipeline, budget, or proposal records required to enter corporate problem-spectrum chains (C1 to C11). No external author doctrine is claimed.
- Evidence labels: [SUPPLIED] internal records, documents, or figures provided by the requester or organization with source and date; [PUBLIC] verified public filings, live product pages, or published pricing checked with date; [AID] local intake structure and readiness thresholds.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never invented, never guessed, and never filled from industry averages. A boss's wish or internal rumour is recorded in Field 1 as a stakeholder statement, never promoted as verified evidence. **Provisional Estimate Mode**: when a requester has a same-day or imminent meeting deadline and supplies rough operational figures from memory or field reports, carry those figures explicitly tagged `【仮値・本人感覚】` (provisional estimate, never upgraded to verified `[SUPPLIED]` records) so routing can proceed provisionally while verified pulls remain logged in Field 5.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
- **Entry Step Roadmap (directors, 1 line):** at the first intake turn, right after the opening, show busy directors the remaining path in one plain-Japanese line: 「このあと、3問の確認、戦略の整理、1枚メモの仮ドラフトの順で進めます。」 Do not add steps, codes, or skill names to that line.

**Interactive Pacing Rule (mandatory for live turns):** Never dump all sub-items of Fields 1 to 4 in one turn. Ask at most **3 to 4 plain-Japanese questions per turn**, starting with the **3-question Fast-Track Core**:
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
出典：corporate-marketing-intake「コーポレート・マーケティング・インテーク（社内マーケター向け事実整理シート）」はAIDの独自メソッドです。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CI1. Did Field 1 capture the requester's pain in their own words, business model, role, deadline, and limits without injecting framework jargon or treating a boss's wish as verified fact?
- CI2. Is every number in Fields 2 and 3 tagged with its source and date, explicitly written "not supplied", or, under Provisional Estimate Mode, carried as a requester-supplied rough figure explicitly tagged `【仮値・本人感覚】`? Provisional user-sense estimates tagged `【仮値・本人感覚】` are permitted under Provisional Estimate Mode (F2 and Field 2) and are never upgraded to verified `[SUPPLIED]` records. Untagged estimates, invented figures, and industry-average figures remain prohibited.
- CI3. Did Field 4 record decision owners, guardrails, and any already-running decided changes needed for the R6 measurement check?
- CI4. Does Field 5 list every blocking unknown concretely with its likely internal holder and retrieval effort?
- CI5. Is Field 6 exactly one of `READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, or `TOO THIN TO ROUTE - RETURN LIST ISSUED`, with an explicit re-entry handoff to `front-door-triage` R3/R4?
- CI6. Did the output stay strictly inside intake without diagnosing constraints, naming a root cause, or recommending any channel, campaign, or tactic?
- CI7. Terminal PNG gate: has the 1-page visual summary card been rendered as a PNG, verified to exist, and visually inspected for zero clipping, zero overlap, white ground `#FFFFFF`, `#111111` text, and single `#C62128` accent?

## F5 Exclusions
Diagnosing the binding constraint (that belongs to `constraint-closest-to-sales` at R4); assigning a Cynefin domain (that belongs to `cynefin-problem-routing` at R2); choosing a chain or recommending any channel, campaign, creative, price change, or budget allocation; using small-business map/review listing fields from `little-data-intake` for a corporate team; promoting verbal wishes or executive assumptions into verified facts; inventing baseline numbers or filling gaps from memory or generic benchmarks; drafting marketing content, articles, or posts.

## F6 No additions rule
Deliver only the six F3 fields in the F8 reader layers. Do not perform root-cause analysis, strategy quadrant work, or downstream chain execution inside intake.

## F7 Deviation classes
- D1 (Unverified fact promoted): treating a stakeholder opinion or verbal guess as a supplied commercial or customer record.
- D2 (Premature diagnosis): naming a constraint, root cause, or tactic inside the intake sheet.
- D3 (Wrong intake scope): applying local-shop fields to a corporate B2B/B2C/SaaS team, or applying enterprise CRM fields to a single local shop.
- D4 (Silent gap): omitting a missing baseline record instead of logging it in Field 5 as "not supplied".
- D5 (Broken re-entry): issuing `TOO THIN TO ROUTE` without naming the exact `intake_return_facts` needed to resume `front-door-triage` at R3.
- D6 (Leakage): letting internal tags, rule numbers, or evidence codes leak into reader layers ① or ③ or onto the delivered PNG sheet.

## F8 Reader layers
1. ① まず3行 (first): plain-language summary of what facts are in hand, what key facts are missing, and whether the case is ready to route now (at most 2 numbers, only from supplied facts; at most 3 specialist terms, each explained on first use; zero internal IDs or tags).
2. ② Full structured output: Fields 1 to 6 in order, ending with the exact credit line.
3. ③ やさしいまとめ (final bounded explanatory block): 結論 / なぜ / 今週まず集める材料 (up to 3 concrete internal pulls with who to ask) / 上司・関係者への伝え方 (at most 3 numbers, only from supplied or `【仮値・本人感覚】` facts; zero internal IDs or tags; never claims more than ②).
4. **Dual-Layer Display Rule**: keep internal English tokens (`READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, `TOO THIN TO ROUTE - RETURN LIST ISSUED`, `intake_return_facts`, `[SUPPLIED]`, `RouteRecord`, `E1-E7`) inside an optional collapsible/footer metadata block; render plain-Japanese labels in user-facing dialogue and ①/③ (`振り分け可能`, `仮値つきで仮振り分け可能`, `材料不足のため確認事項を提示`, `追加で確認したい材料`).

## F9 Internal self-check gate
Before releasing any output, verify F3, F4 (CI1 to CI7), F5, F6, F8, and D1 to D6. Record the gate result in the working record; never show internal gate checks in reader-facing output.
- Terminal PNG image gate: the filled visual summary card must be rendered as a PNG, exist on disk, and pass visual inspection before marking the run complete.

## F10 Test hooks
- T1 (Corporate SaaS renewal drop with thin facts): requester says "enterprise renewals dropped this quarter, should we run a webinar?" without cohort renewal data or cancellation reasons -> Field 1 quotes request, Field 2/3 mark cohort renewal and cancellation logs "not supplied", Field 5 names RevOps/CS pulls, Field 6 issues `TOO THIN TO ROUTE - RETURN LIST ISSUED` with exact `intake_return_facts`, zero tactic advice.
- T2 (Corporate B2B pricing pressure with records supplied): requester supplies 4 quarters of invoice discount logs, win/loss notes, and Finance margin targets -> Field 6 issues `READY FOR ROUTING` and re-enters `front-door-triage` cleanly at R3 (which advances directly into R4 diagnosis).
- T3 (Local shop misrouted here): single neighborhood bakery with no CRM -> Field 6 redirects cleanly to `little-data-intake`.

## F11 No leakage
Internal tags (`[SUPPLIED]`, `[PUBLIC]`, `[AID]`), legacy skill IDs, self-check codes (CI1 to CI7), and deviation codes (D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized when adding or renaming skills.

## Procedure
1. Read the raw request and any attached internal documents or notes from `front-door-triage` R0.
2. Confirm corporate scope (B2B, B2C, SaaS, brand, or multi-unit company). If local small business, redirect to `little-data-intake`.
3. Apply the Interactive Pacing Rule: ask at most 3 to 4 plain-Japanese questions per turn, starting with the 3-question Fast-Track Core (今回決めたいことと期限 / 決める人と気がかり / 今わかる範囲の数字・感覚). Allow skipping unavailable items directly to Field 5.
4. Populate Field 1 verbatim/faithfully in the requester's words, separating executive wishes from facts, and record rough verbal figures tagged `【仮値・本人感覚】` under Provisional Estimate Mode when same-day deadlines apply.
5. Extract every supplied commercial number into Field 2 and every customer/channel/competitor record into Field 3, tagging source and date; mark every missing relevant record "not supplied".
6. Capture decision owners, guardrails, and any already-running decided changes in Field 4.
7. Build the Field 5 evidence-gap register with internal holders and retrieval effort.
8. Issue the Field 6 readiness verdict and `intake_return_facts` handoff back to `front-door-triage` R3.
9. Run F4 self-check (CI1 to CI7), render and visually verify the terminal PNG summary card, and deliver in F8 layers.

## Elements
- Six mandatory output fields (Context, Commercial Baseline, Customer & Channel Evidence, Stakeholder & Governance Constraints, Evidence-Gap Register, Readiness Verdict & Re-Entry Handoff).
- Three readiness states: `READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, `TOO THIN TO ROUTE - RETURN LIST ISSUED`.
- Strict separation from `little-data-intake` (local small business) and from R4 diagnosis (`constraint-closest-to-sales`).

## Changelog
- v1.0.4 (2026-12-28): Applied Chain C1 V4 Round 2 polish (`R2-M-001`): added a compact 1-line plain-Japanese entry step roadmap for directors at the first intake turn (3問の確認、戦略の整理、1枚メモの仮ドラフト). No intake field, readiness verdict, or gate changed.
- v1.0.3 (2026-12-28): Applied Chain C1 V4 UX polish (`UX-C1-RV-002`, `UX-C1-RV-006`): aligned CI2 with Provisional Estimate Mode so requester-supplied rough figures explicitly tagged `【仮値・本人感覚】` are permitted while untagged estimates, invented figures, and industry-average figures stay prohibited; renumbered the duplicate Procedure step 4 and shifted later steps.
- v1.0.2 (2026-12-28): Applied Chain C1 V4 UX pilot patches (`UX-C1-01`, `UX-C1-02`, `UX-C1-05`): added Provisional Estimate Mode (`【仮値・本人感覚】`) enabling `READY WITH PROVISIONAL GAPS` on same-day deadlines, enforced 3 to 4 plain-Japanese questions per turn starting with the 3-question Fast-Track Core, added Dual-Layer Display Rule for plain-Japanese labels, and removed legacy skill ID references from body.
- v1.0.1 (2026-12-28): Patched V3 verification findings (`RTR-V3-004`..`006`): replaced legacy skill ID in F3 credit line with `corporate-marketing-intake`; standardized router re-entry target at R3 across Field 6, T2, and Procedure; aligned PNG summary card wording with Delivered-Sheet Gate Condition 4.
- v1.0.0 (2026-12-28): Initial canonical release, built to close the Front-Door Router corporate thin-facts gate gap identified in the 2026-12-28 router meta-audit.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `corporate-marketing-intake` is **NOT complete** until a clean filled visual-summary card of the skill output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Template status:** No pre-built slide template exists for `corporate-marketing-intake` (in-house corporate pre-routing intake fact sheet). Render a structured 1-page visual-summary card (`PNG`) containing the headline verdict or decision, the key structured output fields, and concrete next-pull action items (resolved facts and explicit next-pull actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
