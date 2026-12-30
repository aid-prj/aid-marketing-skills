
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: corporate-marketing-intake | Skill: Corporate Marketing Intake (In-House B2B/B2C/SaaS Fact Sheet) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.8 (2026-12-28, Output Quality UX conciseness patch on v1.0.4) | Scope: reusable corporate pre-routing intake for Japanese in-house corporate marketing teams (B2B, B2C, SaaS, multi-product, and brand organizations).
Scope statement: this skill produces only the six-field corporate intake fact sheet specified at F3 (request and organizational context, verified commercial baseline, customer and channel evidence, stakeholder and governance constraints, open unknowns and evidence-gap register, intake readiness verdict and re-entry handoff). It is invoked by `marketing-problem-triage` at R3 whenever a corporate marketing case fails the thin-facts gate. It does not diagnose constraints, run root-cause trees, choose a marketing strategy, or recommend tactics. For local small businesses (single shops, clinics, local trades), route to `small-business-market-research` instead. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CI1. Did Field 1 capture the requester's pain in their own words, business model, role, deadline, and limits without injecting framework jargon or treating a boss's wish as verified fact?
- CI2. Is every number in Fields 2 and 3 tagged with its source and date, explicitly written "not supplied", or, under Provisional Estimate Mode, carried as a requester-supplied rough figure explicitly tagged `【仮値・本人感覚】`? Provisional user-sense estimates tagged `【仮値・本人感覚】` are permitted under Provisional Estimate Mode (F2 and Field 2) and are never upgraded to verified `[SUPPLIED]` records. Untagged estimates, invented figures, and industry-average figures remain prohibited.
- CI3. Did Field 4 record decision owners, guardrails, and any already-running decided changes needed for the R6 measurement check?
- CI4. Does Field 5 list every blocking unknown concretely with its likely internal holder and retrieval effort?
- CI5. Is Field 6 exactly one of `READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, or `TOO THIN TO ROUTE - RETURN LIST ISSUED`, with an explicit re-entry handoff to `marketing-problem-triage` R3/R4?
- CI6. Did the output stay strictly inside intake without diagnosing constraints, naming a root cause, or recommending any channel, campaign, or tactic?
- CI7. Dual-mode terminal output gate: copy-pasteable Japanese Markdown summary delivered by default; optional 1-page PNG visual summary card rendered and visually verified (zero clipping, zero overlap, this run’s `bg`, `ink` and `accent`) when requested or at final chain exit in a rendering-capable runtime.

## F5 Exclusions
Diagnosing the binding constraint (that belongs to `sales-bottleneck-diagnosis` at R4); assigning a Cynefin domain (that belongs to `cynefin-framework` at R2); choosing a chain or recommending any channel, campaign, creative, price change, or budget allocation; using small-business map/review listing fields from `small-business-market-research` for a corporate team; promoting verbal wishes or executive assumptions into verified facts; inventing baseline numbers or filling gaps from memory or generic benchmarks; drafting marketing content, articles, or posts.

## F6 No additions rule
Deliver only the six F3 fields in the F8 reader layers. Do not perform root-cause analysis, strategy quadrant work, or downstream chain execution inside intake.

## F7 Deviation classes
- D1 (Unverified fact promoted): treating a stakeholder opinion or verbal guess as a supplied commercial or customer record.
- D2 (Premature diagnosis): naming a constraint, root cause, or tactic inside the intake sheet.
- D3 (Wrong intake scope): applying local-shop fields to a corporate B2B/B2C/SaaS team, or applying enterprise CRM fields to a single local shop.
- D4 (Silent gap): omitting a missing baseline record instead of logging it in Field 5 as "not supplied".
- D5 (Broken re-entry): issuing `TOO THIN TO ROUTE` without naming the exact `intake_return_facts` needed to resume `marketing-problem-triage` at R3.
- D6 (Leakage): letting internal tags, rule numbers, or evidence codes leak into reader layers ① or ③ or onto the delivered PNG sheet.

## F8 Reader layers
1. ① まず3行 (first): plain-language summary of what facts are in hand, what key facts are missing, and whether the case is ready to route now (at most 2 numbers, only from supplied facts; at most 3 specialist terms, each explained on first use; zero internal IDs or tags).
2. ② Full structured output: Fields 1 to 6 in order, ending with the exact credit line.
3. ③ やさしいまとめ (final bounded explanatory block): 結論 / なぜ / 今週まず集める材料 (up to 3 concrete internal pulls with who to ask) / 上司・関係者への伝え方 (at most 3 numbers, only from supplied or `【仮値・本人感覚】` facts; zero internal IDs or tags; never claims more than ②).
4. **Dual-Layer Display Rule**: keep internal English tokens (`READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, `TOO THIN TO ROUTE - RETURN LIST ISSUED`, `intake_return_facts`, `[SUPPLIED]`, `RouteRecord`, `E1-E7`) inside an optional collapsible/footer metadata block; render plain-Japanese labels in user-facing dialogue and ①/③ (`振り分け可能`, `仮値つきで仮振り分け可能`, `材料不足のため確認事項を提示`, `追加で確認したい材料`).

## F9 Internal self-check gate
Before releasing any output, verify F3, F4 (CI1 to CI7), F5, F6, F8, and D1 to D6. Record the gate result in the working record; never show internal gate checks in reader-facing output.
- Dual-mode terminal output gate (UX-LIB-01): default output inside multi-stage chains and text-only runtimes is a clean, copy-pasteable Japanese Markdown memo/table ready for corporate ringi or slides; an optional PNG visual summary card is rendered and visually verified (readable text, zero clipping/overlap, clear contrast, brand colours or neutral greys) when explicitly requested by the user or at final chain exit in a rendering-capable runtime. Never abort a text-only run because PNG rendering is unavailable.

## F10 Test hooks
- T1 (Corporate SaaS renewal drop with thin facts): requester says "enterprise renewals dropped this quarter, should we run a webinar?" without cohort renewal data or cancellation reasons -> Field 1 quotes request, Field 2/3 mark cohort renewal and cancellation logs "not supplied", Field 5 names RevOps/CS pulls, Field 6 issues `TOO THIN TO ROUTE - RETURN LIST ISSUED` with exact `intake_return_facts`, zero tactic advice.
- T2 (Corporate B2B pricing pressure with records supplied): requester supplies 4 quarters of invoice discount logs, win/loss notes, and Finance margin targets -> Field 6 issues `READY FOR ROUTING` and re-enters `marketing-problem-triage` cleanly at R3 (which advances directly into R4 diagnosis).
- T3 (Local shop misrouted here): single neighborhood bakery with no CRM -> Field 6 redirects cleanly to `small-business-market-research`.

## F11 No leakage
Internal tags (`[SUPPLIED]`, `[PUBLIC]`, `[Local]`), legacy skill IDs, self-check codes (CI1 to CI7), and deviation codes (D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized when adding or renaming skills.

## Elements
- Six mandatory output fields (Context, Commercial Baseline, Customer & Channel Evidence, Stakeholder & Governance Constraints, Evidence-Gap Register, Readiness Verdict & Re-Entry Handoff).
- Three readiness states: `READY FOR ROUTING`, `READY WITH PROVISIONAL GAPS`, `TOO THIN TO ROUTE - RETURN LIST ISSUED`.
- Strict separation from `small-business-market-research` (local small business) and from R4 diagnosis (`sales-bottleneck-diagnosis`).

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `corporate-marketing-intake` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the brand palette (else neutral greys) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
