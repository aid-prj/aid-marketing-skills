---
name: decision-journal-and-kill-criteria
legacy_id: SK-RP-005
version: "1.0.3"
description: "Record pre-commitment predictions, load-bearing governing assumptions, confidence levels, leading indicators, review dates, and pre-agreed kill/rollback criteria right after strategic-decision-check and Owner approval, then compare actual outcomes against predictions at review and route broken governing assumptions straight back into Stage 0 double-loop-learning."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Decision Journal and Kill Criteria (Pre-Commitment Prediction and Assumption Review)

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

## F1 Header block
Skill ID: this skill | Skill: Decision Journal and Kill Criteria (Annie Duke, Thinking in Bets and Quit; Farnam Street Decision Journal practice) | Author credit: Annie Duke and Farnam Street Decision Journal practice, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: reusable post-commitment decision logging and outcome-vs-prediction review for any organization, brand, or Japanese corporate in-house marketing team.
Scope statement: this skill produces only the Decision Journal and Kill Criteria record specified at F3, in two timed parts: the Commitment Record (written immediately after strategic-decision-check and Owner approval, before launch) and the Review Record (written at the scheduled review date or when a kill criterion fires). It closes Chain 1 by preventing hindsight bias and sunk-cost drift, and by routing any invalidated governing assumption straight back into Stage 0 double-loop-learning. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [A] Annie Duke, Thinking in Bets (Portfolio, 2018) on separating decision quality from outcome quality ("resulting") and recording pre-decision beliefs, and Annie Duke, Quit (Portfolio, 2022) on pre-agreed kill criteria (state-plus-date exit triggers set before commitment); [P] Shane Parrish / Farnam Street Decision Journal practice on logging predictions, key assumptions, confidence, and scheduled review dates before outcomes are known. [Local] wiring the Commitment Record immediately after strategic-decision-check plus Owner approval and routing broken governing assumptions back into Stage 0 double-loop-learning via workflow-reporting and workflow-iteration are the library design choices, labelled as such and never presented as an external author's doctrine.
- Evidence labels: [A] the pinned sources; [C] a documented case; [I] interpretation; [P] named practitioner material; [SUPPLIED] case facts, records, approved strategy outputs, and observed results provided for the run; [Local] a local design choice.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never filled in, never inferred. A pre-commitment prediction is locked at commitment and never edited retroactively during review.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Decision Journal and Kill Criteria (Pre-Commitment Prediction and Assumption Review)** (`decision-journal-and-kill-criteria`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Record pre-commitment predictions, load-bearing governing assumptions, confidence levels, leading indicators, review dates, and pre-agreed kill/rollback criteria right after...):

1. **Verified fact base on the problem or proposal**: Primary financial, operational, or customer data establishing the current baseline and why a decision is needed now (dated within 60 days).
2. **Named decision owners, stakeholders, and veto holders**: Confirmed list of who recommends, agrees, executes, and approves, plus their stated priorities and constraints (current cycle).
3. **Explicit alternatives and downside/risk evidence**: At least two concrete options with dated cost, timeline, and failure-mode evidence rather than a single pre-baked choice (current cycle).
4. **Pre-committed kill criteria and review milestones**: Measurable indicators and review dates that define success, course-correction, or stop conditions (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (primary fact-base verification, stakeholder/decision-rights mapping, and multi-option risk/kill-criteria review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Decision identity and scope (Commitment Record): the approved strategy decision in one line, the decision owner, the date of strategic-decision-check clearance and Owner approval, the business scope, and the decision horizon. If approval or decision details are missing, write "not supplied" and hold.

Field 2. Pre-commitment prediction and target observables (Commitment Record): what the team predicts will happen if this strategy executes as planned, stated with concrete observable metrics, units, baseline or comparator, and target measurement window. Predictions must be falsifiable and locked before launch.

Field 3. Load-bearing governing assumptions (Commitment Record): the 3 to 5 governing assumptions that must hold true for Field 2 to materialize (drawing from Stage 0 double-loop-learning and Stage 1-to-2 playing-to-win "What would have to be true"), with each assumption's current evidence status and the exact observation that would prove it false.

Field 4. Calibrated confidence and alternatives not chosen (Commitment Record): an explicit confidence percentage or range for Field 2 with the concrete reasons supporting it and the main reasons it could be wrong, plus the 1 to 2 main alternatives rejected and why.

Field 5. Leading indicators and scheduled review date (Commitment Record): early warning signs and leading indicators (carried from pre-mortem and scenario-planning) that will move before lagging revenue or share numbers arrive, paired with a fixed calendar review date and the person responsible for running the review.

Field 6. Pre-agreed kill and rollback criteria (Commitment Record): explicit state-plus-date thresholds agreed before launch that trigger pause, pivot, or rollback (linking to rollback), naming the exact condition, the trigger deadline, the pre-authorized fallback action, and the owner empowered to execute the kill criterion without renegotiating sunk costs.

Field 7. Actual outcome versus prediction (Review Record; marked "pending review until [scheduled date]" at commitment): at review, place observed results side by side against the locked Field 2 prediction in the same units and window, and separate decision quality from outcome quality (noting whether variance came from execution, external luck, or a flawed model). Never rewrite Field 2.

Field 8. Assumption audit and Stage 0 return routing (Review Record; marked "pending review until [scheduled date]" at commitment): classify every Field 3 governing assumption as confirmed, weakened, or broken; state whether any Field 6 kill criterion fired; and issue the exact return route:
- If all load-bearing assumptions hold and no kill criterion fired: continue or run single-loop adjustment via workflow-iteration and pdca-pdsa-cycle.
- If any load-bearing governing assumption is broken or any kill criterion fired: route straight back to Stage 0 double-loop-learning (inside workflow-strategy) with the broken assumption and observed evidence attached, so the team rewrites the governing rule one layer up instead of patching symptoms.

Credit line, written exactly as the last line of the Field 1 to Field 8 output: Source: Annie Duke, Thinking in Bets (Portfolio, 2018) and Quit (Portfolio, 2022); Farnam Street Decision Journal practice; the library closed-loop routing design.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CR1. Does Field 1 name the approved decision, owner, approval date, scope, and horizon, with "not supplied" if missing?
- CR2. Is Field 2 a concrete, falsifiable prediction with units, comparator, and window locked before launch?
- CR3. Does Field 3 list 3 to 5 load-bearing governing assumptions with explicit falsification signals?
- CR4. Does Field 4 state calibrated confidence with reasons it could be wrong, plus rejected alternatives?
- CR5. Does Field 5 name leading indicators (from pre-mortem or scenario-planning where supplied) and a fixed calendar review date?
- CR6. Does Field 6 define concrete state-plus-date kill/rollback criteria and the trigger authority before launch?
- CR7. On a review run, does Field 7 preserve Field 2 unchanged while comparing actuals against prediction and separating decision quality from luck?
- CR8. On a review run, does Field 8 audit every Field 3 assumption and route any broken governing assumption or triggered kill criterion straight back to Stage 0 double-loop-learning, with the credit line exact and last?

## F5 Exclusions
- Rewriting or softening the original Field 2 prediction or Field 6 kill criteria after results arrive.
- Judging a decision purely by its outcome without checking whether the pre-decision reasoning and assumptions were sound (resulting).
- Vague kill criteria without observable thresholds and dates ("if it feels like it is not working").
- Recording only owner instructions without falsifiable predictions, assumptions, or kill criteria.
- Approving new strategy or creative work inside the journal: strategy rework belongs to workflow-strategy Stage 0 and Stage 1.

## F6 No additions rule
Only the F3 output in the F8 reader layers. No campaign plan, no creative copy, no ad-hoc strategy redesign inside the journal. A Commitment Record with Fields 7 and 8 marked pending review is a complete pre-launch output.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on importing strategy or reporting templates into the journal; D10 and D11 bind on the eight fields in order; D17 binds on any review verdict that ignores a broken Field 3 assumption or triggered Field 6 kill criterion; D19 binds on every metric, date, and assumption status.

## F8 Reader layers
Order: layer 1 (three plain lines: the decision logged or reviewed, the single most load-bearing assumption or kill trigger, and the next review date or return route; at most 2 numbers), layer 2 (Fields 1 to 8 in order, credit line exact and last), layer 3 (plain block: conclusion / why / next steps up to 3, this week / how to tell the team). At most 3 jargon terms in the reader layers, each explained in plain words at first use. Evidence tags and field IDs stay out of reader-facing text.

## F9 Internal self-check gate
Check F3 (field order and completeness, credit line exact and last), F4 (all eight items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order and caps), plus the D sweep, before delivery. Record the result with the build. A failed or unrun gate never advances.

## F10 Test hooks
Test cases: (a) a pre-launch commitment entry with no kill threshold or date, which must be rejected or held until state-plus-date kill criteria are supplied; (b) a post-launch review where a load-bearing assumption failed even though short-term vanity clicks rose, which must flag the broken assumption and route back to Stage 0 double-loop-learning; (c) a review attempt that tries to edit Field 2 retroactively to match actuals, which must be refused and preserve Field 2 verbatim.

## F11 No leakage
Internal tags, field IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader-facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure
1. At commitment (immediately after strategic-decision-check and Owner approval): fill Fields 1 to 6 in full, locking predictions, governing assumptions, confidence, leading indicators, review date, and state-plus-date kill/rollback criteria; mark Fields 7 and 8 as pending review until the scheduled date.
2. At review (on the scheduled date, or earlier if a leading indicator or kill criterion fires): keep Fields 1 to 6 locked verbatim; fill Field 7 comparing actuals against Field 2; fill Field 8 auditing every Field 3 assumption and checking Field 6 triggers.
3. Route any broken governing assumption or triggered kill criterion straight back to Stage 0 double-loop-learning (inside workflow-strategy), coordinated with workflow-reporting, after-action-review, pdca-pdsa-cycle, and workflow-iteration. Build the reader layers, run F4 and F9, and record them.

## Elements
Commitment Record; falsifiable prediction; load-bearing governing assumption; calibrated confidence; leading indicator; state-plus-date kill criterion; rollback trigger; Review Record; resulting check; Stage 0 double-loop-learning return loop.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`kpi-and-decision-journal.md`):** Save the dated decision record, governing assumptions, and kill criteria to `kpi-and-decision-journal.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `kpi-and-decision-journal.md` when present. When new relevant input arrives, detect the delta against the loaded `kpi-and-decision-journal.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog
- v1.0.2 (2026-12-29): Added Canonical Living-Doc Exit Save (`kpi-and-decision-journal.md`) and Load -> Detect Delta -> Versioned Update contract.
- v1.0.0 (2026-12-28): first build of the standalone post-commitment Decision Journal and Kill Criteria skill closing Chain 1 in aid-marketing-skills.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags, or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
