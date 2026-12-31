---
name: perception-flow
legacy_id: perception-flow
description: "Map and design customer perception shifts step by step using the Perception Flow Model (パーセプションフロー・モデル)."
version: "0.3.8"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# SKILL: perception-flow Perception Flow® Model （パーセプションフロー・モデル) v0.3.5

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** with no Brand Holotype Model, build it first. Fill every state and stimulus with your best design, and list what is assumed (budget and calendar too) in the working record instead of leaving `Not assessed` or stopping. The customer-voice file and reader panel are not entry conditions: use the real customer language you can find, however little, and carry on.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Show the filled sheet in the conversation

For chat, append `--chat` to the render command. Keep 推定 or 未確認 in cells. Only final print forbids these marks. See [rules](references/rules.md).

Fill `template/sheet-data.example.json` with finished values, preserve every field and credit, and use the run's [theme](../../templates/theme.md). Render the A4 PNG with `template/render_sheet.py`. For a browser copy, replace only `null` in [the chat template](template/chat-sheet.html) with the sheet data plus decision notes. Capture the filled result as an image. Check the actual picture and attach it inline with decisions, reasons, sources and rejected options beside it. An HTML page or text fallback alone leaves the picture outstanding. Keep the original A4 data free of chat-only fields.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **SKILL: perception-flow Perception Flow® Model （パーセプションフロー・モデル) v0.3.3** (`perception-flow`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Map and design customer perception shifts step by step using the Perception Flow Model (パーセプションフロー・モデル)):

0. **Upstream foundation: Brand Holotype Model (required, upstream layer):** the written Brand Holotype Model sheet (`brand-holotype-lock.md` or equivalent) that passed its check, with version or date, including the Target Reader and the current and target perception handed off by the Brand Holotype Model. If it is missing, stale, or provisional, stop and output `HOLD: Research Required`, naming the Brand Holotype Model, and route to the brand definition stage. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
1. **Target-buyer media-presence and reach data**: Verified audience reach, platform usage, and category-buyer media habits from credible industry or platform sources (dated within 6 months).
2. **Historical channel efficiency and effectiveness baselines**: Actual CPM, reach/frequency, incremental lift, or conversion performance across active channels (last 2 to 4 quarters).
3. **Confirmed total media budget and flighting calendar**: Approved spend envelope, seasonality peaks, and buying-cycle timing constraints (current planning cycle).
4. **Creative and operational production capacity**: Verified ability to supply platform-native creative at the required cadence without quality collapse (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (target-buyer channel-presence audit, historical channel efficiency/effectiveness review, and budget/creative-capacity check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## Procedure (how the skill runs)

Apply the [brand sequence](../../docs/Marketer_Problem_Spectrum_Chain_Router_v6.md#0b-strategy-before-every-brand-sheet) first. Reuse current approved decisions. Resolve missing strategy → market → target → benefit → Brand Holotype Model in that order. Label estimates 推定 in the decision notes. Draft perceptions before actions. At purchase, prioritise a positive motive unless verified intent meets a concrete obstacle.

Use [five steps](references/build.md) throughout steps 1 to 4.

1. Pin the scope: the canonical-source boundary, the objective interpreted into marketing-role units (people, counts, usage, not a revenue figure alone), the target, geography, time and learning purpose; collect the actual current evidence. Hold on missing decisive scope (Master section 7, step 1).
2. Follow the Perception Flow Model v5.0 two-pass build order (book pp. 251-269; [references/sources.md](references/sources.md)): first draft the four core anchor states from consumer research (`現状 -> 興味 -> 購入 -> 愛着`), then logically fill the four bridge states (`使用体験 -> 発信 -> 第一印象 -> 課題認知`). Apply the Elevator Model by recording who to avoid acquiring (`target_exclusion`, book p. 174).
3. Write the eight state records of F3: behavior and perception separately, actual versus intended distinct, evidence and owner or uncertainty per state; a state with no evidence is Not assessed, never invented.
4. For each stimulus ① to ⑦ derive the perception change (letter to letter) first, then the concrete stimulus (any of the 4P), then the carrier chosen for that stimulus, then a construct-valid KPI (numerals (i) to (vii)) and an owner (Master section 7, step 3). A channel label alone in a stimulus field is a failed record. Boxes 1 and 2 may be a checkable statement or a witnessed event. Boxes 3 to 7 must be a witnessed event: a declarative sentence, addressed to the reader, that shows an observable event or result, and each records `statement_form: "witnessed_event"` and `observed_event`. A checkable statement on boxes 1 or 2 records `statement_form: "checkable_statement"` and `reader_check`. Objective: every box causes its intended perception shift in at least 6 of 10 blind readers, because later readers move when they watch an event or result, not when they read an explanation. The stimulus is a statement that creates the shift, not first-person narration, and it never narrates the reader's inner state. A past anecdote or a 今回は ("this time") story fails; "When you leave out conditions, you rewrite the first draft yourself" passes. Apply the stimulus anatomy, the one-box versus sequence rule, and the skeptic writing patterns and the rule that concrete means objects and situations inside the message to the reader, not a story narrated from the reader's head, in [references/writing-stimuli.md](references/writing-stimuli.md) to every box, and run the read-aloud test in the same file, with the reader panel locked before drafting and the judging rubric in [references/reader-panel-and-rubric.md](references/reader-panel-and-rubric.md), used by both the maker pretest and the non-maker review: ten simulated target readers, each starting in the from-perception, read only that box; judge with the 4-state rubric and the calibrated floors: non-skeptics at least 4 of 5 reached, the panel at least 6 of 10 reached and at least 7 of 10 reached or softened, named skeptics at least 2 of 5 reached or softened, and the sequence must cover every named skeptic. Hold the stimulus and write a new one if it fails.
5. Complete the terminal State 8 contract of F3: content, recipient, motive, occasion, channel, behavior, KPI, window, method, owner, evidence, uncertainty, each defined or explicitly unknown; outgoing stimulus not applicable; recipient effects scoped as a separate journey.
6. Check the plan against invariants INV1-INV7 (Master section 6): any no or unknown is repaired or held, with the reversing observation named.
7. Assemble the output in the F3 order, then the reader layers of F8, then run the F4 self-check in full and the F9 gate. Record the gate result with the build.
8. Fill the locked sheet from the finished records, draw it, open the image and check it (Section T). The run is complete here and not before.
9. Reality check (named step, v0.2.12): after the flow is drafted and its sheet is drawn, and before any downstream step consumes the flow, run the reality check of the section "Step 9. Reality check" and keep its record with the working record. The sheet delivery of step 8 is unchanged; downstream use waits for this step.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; COMPLETION CONDITION (read this first); F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2); F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output); F5 Exclusions (named); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master template section 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Section T. The locked sheet (added in v0.2.6); Runtime record patterns (enforcement templates); Elements (summary; the Master's section 3 is the record); Step 9. Reality check (named step, added in v0.2.12, 2026-12-28); Canonical Living-Doc Exit Save and Delta-Update Contract; Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Unverified & Honesty Gate（未確認データの扱い）; Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.2.4); Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog; Version note (2026-12-27); Version note (2026-12-28).

## Voice-of-Customer Grounding and Screened Reaction Panel (v0.2.30)

- If the sourced voice-of-customer file (< 30 rows) or any box's `voc_refs` is missing, or if the lexicon backstop flags terms absent from customer statements, stop before scoring and rebuild from real customer language. Only box 7, the final call-to-action box, may use documented brand terms supplied through `--brand-terms FILE`, each with `term`, `objective`, and `source` or `date`; an undocumented entry fails (`BRAND_TERM_EXEMPTION_INVALID` backstop).
- If the locked 10-reader screened reaction panel (with file and SHA-256 in the lock) is missing, unscreened, or mismatched between maker and blind records, refuse the record.
- If any reaction reader reacts to 0 boxes across two builds, return `PANEL_REVIEW_REQUIRED` (exit 4) and review the panel instead of rewriting again.
- If the blind reaction pretest is missing, fails the locked 6/10 (60%) screened-panel floor, drifts from the locked floor, disagrees with the maker pretest below 80 percent on the same reader IDs, or fails the per-box standalone read check, return to drafting; do not treat maker reaction scores as a pass.

- If the candidate pool (`candidates.json`, evidence-based alternatives with declared mechanisms per box) is missing or incomplete (`CANDIDATE_POOL_MISSING`), or if a maker role selected or scored candidates (`MAKER_SELECTED`), refuse the record.
- If the blind packet omits from-to transitions (`BLIND_TRANSITIONS_MISSING`), if a reaction reader fails mechanical screening criteria (`PANEL_SCREEN_FAIL` backstop), if a box uses narration/question form, declares a form the box policy does not allow (`GENERAL_CLAIM_IN_EVENT_BOX` or `STIMULUS_NARRATION` backstop), or if boxes reuse a sentence or key phrase (`ADJACENT_PHRASE_REUSE` backstop), return to drafting or panel screening before locking.
- Use `--blind-only BLIND.json` to validate a standalone blind pretest file without a full maker record (`standalone_read` may live inside `blind_reaction_pretest` or at top level).

## Witnessed-event form and intended-shift scoring (v0.2.31, evidence checks v0.2.32)

- **Reading the stimulus rules for any offer:** the reader is the locked Target Reader of this brand, and "work" or "task" means the moment of that reader's life or job in which the offer matters. A stimulus may be any of the 4P. Where it is not words, write the observable event the reader meets, and test that description. `solo_viable` means that one such reader can take the box 7 step alone with what they have; it does not call for a sole trader.

- Objective: every box causes its intended perception shift in at least 6 of 10 blind readers.
- Boxes 3 to 7 require `statement_form: "witnessed_event"` and a declared `observed_event`. A general claim, capability statement or comparison in those boxes fails `GENERAL_CLAIM_IN_EVENT_BOX`. The per-box form policy is configurable data (`form_policy` or `--form-policy`).
- Past or completed witnessed endings are allowed in event boxes only. Inner-state narration, quoted inner thoughts, ad-style before/after wording, 今回は anecdotes, hook questions, and an anonymised or hidden company name (`COMPANY_NAME_HIDDEN` backstop) stay refused.
- Each blind reaction records `reaction_type`: `intended_shift`, `recognition_only` or `none`. Only `intended_shift` counts toward the 6/10 floor. `recognition_only` is logged separately and cannot pass boxes 2 to 7 (`RECOGNITION_ONLY_NOT_SHIFT`). Agreement is computed on `intended_shift`.
- A term from a locked upstream record is accepted in any box only as a documented deliberate paraphrase: source record ID or file, lock version or date, and the source text cited. Undocumented entries fail `DELIBERATE_PARAPHRASE_UNDOCUMENTED`. The CTA-only `--brand-terms` mechanism stays for everything else.
- Each transition lists `required_evidence` entries with stable ids; each candidate declares `evidence_id` and a literal `evidence_span`, and a blind verifier records `evidence_judgement` for the selected candidate. Boxes 6 and 7 together cover the request-and-verify pair. Box 7 declares `solo_viable: true` and a rationale, and must work for a solo practitioner.
- A transition's `required_evidence` names the observable cause that produces the `to` perception, never the literal act or end state in the `to` text. Objective: when the evidence describes the end state, every candidate reads as a report of that end state, and readers it does not apply to have nothing to react to. Backstop traced to that objective: `REQUIRED_EVIDENCE_RESTATES_TARGET` flags a description whose key verb or noun mirrors the `to` clause. See references/writing-stimuli.md.

## Control items for panel calibration (v0.2.32)

- Objective: a known past item calibrates the panel without becoming a candidate. A control item can never become a winner, selection or lock, whatever it is renamed or re-punctuated to; the checker and renderer match controls on normalised text and resolve candidate ids through the candidate pool. A control can't win under any punctuation, spacing, case, symbol or invisible-character edit, and duplicate candidate ids fail `CANDIDATE_ID_DUPLICATE`.
- A candidate or extra box item with `control: true` skips the form and lexicon lints. It can never be selected or locked (`CONTROL_ITEM_SELECTED`). Its reactions do not count toward box floors or agreement; its blind reactions appear in the separate panel calibration section. Only the key `control` with a boolean value is accepted; any other control-like key or non-boolean value fails `CONTROL_FLAG_INVALID` in the checker and the renderer. See references/writing-stimuli.md.

## Perception Flow Model v5.0 upgrades (v0.3.0)

- **Objective:** Reason from the latest canonical Perception Flow Model v5.0 framework (book pp. 166-298; full bibliographic entry in [references/sources.md](references/sources.md)) while keeping all v0.2.32 stimulus, tournament, blind-panel, control-item, and evidence-span checks intact.
- **Canonical eight states:** `現状 -> 課題認知 -> 興味 -> 購入 -> 第一印象 -> 使用体験 -> 愛着 -> 発信` with terminal advocacy loop `h -> ①-⑦へ` (book pp. 166-167, 177-178; locked sheet template v1.5 in [template-spec.md](template-spec.md)).
- **Elevator Model, Step 4 checklist, and Transition 7 advocacy criteria:** Define `target_exclusion` (book p. 174), pass the 5-item Step 4 stimulus checklist (book p. 280), and score Transition 7 against the 4 advocacy ("gossip") criteria (book p. 279; see [references/writing-stimuli.md](references/writing-stimuli.md)).
- **Read-aloud order, 3 KPI types, plane check, and 50-touchpoint media grid:** Trace `a -> 1 -> ① -> b -> 2 -> ② ... -> h -> 8` aloud (book pp. 283-284), tag every KPI with one of the 3 canonical types plus objective roll-up and the "plane check" (book pp. 284-288), and choose media across `paid / owned / earned / その他` (including AI advice) under the "symphony, not unison" rule (book pp. 297-298; see [references/rules.md](references/rules.md)).
- **Deterministic check:** Run `python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py --v5-check RECORD.json` (or include `"pfm_version": "5.0"` in the record) to verify the v5.0 stage split, read-aloud order, 3 KPI types, plane check, Step 4 checklist, 4 advocacy criteria, and target exclusion mechanically. The default check and the show gate also reject the superseded 2021 labels with `LEGACY_LABELS_UNDECLARED`, unless the record or sheet sets `"legacy_variant": true`.
- **Companion skills:** see `satisfaction-and-expectation-design`, `competitive-perception-flow-wargame`, and `perception-flow-three-stage-verification`.
