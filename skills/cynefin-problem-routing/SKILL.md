---
name: cynefin-problem-routing
legacy_id: SK-RP-004
version: "1.0.4"
description: "Classify an incoming business or marketing problem into Clear, Complicated, Complex, Chaotic, or Confused using Dave Snowden's Cynefin framework BEFORE entering Stage 0 root-cause diagnosis. Routes Clear and Complicated problems into Stage 0 (current-reality-tree, double-loop-learning, meadows-leverage-points), Complex problems into safe-to-fail probes (pdca-pdsa-cycle, pretotyping) before causal diagnosis, and Chaotic problems into immediate stabilization first."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Cynefin Problem Routing (Pre-Stage 0 Domain-Type Classification)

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
Skill ID: this skill | Skill: Cynefin Problem Routing (Dave Snowden, Cynefin Framework) | Author credit: David J. Snowden and Mary E. Boone, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28) | Scope: reusable Pre-Stage 0 problem-type classification and routing for any organization, brand, or Japanese corporate in-house marketing team.
Scope statement: this skill produces only the Cynefin domain classification and Pre-Stage 0 routing decision specified at F3. It serves as the Pre-Stage 0 domain-classification gate in Chain 1 (and as a fast-pass confirmation step in Chain 10 when invoked after front-door-triage R1). When invoked from `front-door-triage` R1 with `chain_id: C10` (live crisis or sudden competitive threat), inherit the R1/R2 domain in 1 line and hand off to `incident-fact-base` without re-asking Field 2. Its job is to prevent applying linear cause-and-effect root-cause trees to Complex or Chaotic problems where linear causality does not hold. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [A] David J. Snowden and Mary E. Boone, "A Leader's Framework for Decision Making," Harvard Business Review (November 2007), and Dave Snowden / The Cynefin Company sensemaking literature defining the five Cynefin domains (Clear, Complicated, Complex, Chaotic, and Confused) and their decision modes. [Local] the Pre-Stage 0 Chain 1 routing rules mapping Clear and Complicated to Stage 0, Complex to safe-to-fail probes (pdca-pdsa-cycle, pretotyping), and Chaotic to immediate stabilization are the library design choices, labelled as such and never presented as Snowden's doctrine.
- Evidence labels: [A] the pinned sources; [C] a documented case; [I] interpretation; [P] named practitioner material; [SUPPLIED] case facts, records, and observations provided for the run; [Local] a local design choice.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never filled in, never inferred. When cause-and-effect evidence is too thin to classify honestly, classify as Confused rather than guessing a domain.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Cynefin Problem Routing (Pre-Stage 0 Domain-Type Classification)** (`cynefin-problem-routing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Classify an incoming business or marketing problem into Clear, Complicated, Complex, Chaotic, or Confused using Dave Snowden's Cynefin framework BEFORE entering Stage 0...):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Fast-Pass Bypass (Chain 10 R1 Handoff): When invoked from `front-door-triage` R1 with `chain_id: C10` (live crisis or sudden competitive threat), do NOT re-run the four Field 2 predictability checks or ask duplicate intake questions. Inherit the R1/R2 domain in 1 line and hand off immediately to `incident-fact-base`. For a live crisis already screened as Chaotic, the inherited line reads "Inherited from front-door-triage R1: Chaotic / live crisis - immediate stabilization first"; for a sudden competitive threat, the inherited line records the R1/R2 domain as routed (for example "Inherited from front-door-triage R1: competitive threat routed to C10 - proceed to incident-fact-base"). For all non-bypass runs, cap interactive intake at 3-4 plain-Japanese questions per turn and use an explicit Assumption Ledger for thin facts.

Field 1. Situation and scope: the incoming problem or decision request, the organizational unit or brand involved, the time horizon, and the current observed state as supplied. If any element is missing, write "not supplied" and do not invent it.

Field 2. Cause-and-effect predictability evidence: concrete observations supplied for the run covering four checks: (a) whether cause and effect are repeatable and visible before acting, (b) whether qualified experts converge on one answer or hold competing hypotheses, (c) whether prior fixes behaved as predicted or produced unintended surprises, and (d) whether active operational, financial, or reputational damage is escalating right now. Each point carries its evidence or "not supplied".

Field 3. Primary Cynefin domain classification: assign exactly one primary domain with justification tied directly to Field 2:
- Clear (known knowns; decision mode: Sense, Categorize, Respond): cause and effect are obvious, stable, and repeatable; best practice applies.
- Complicated (known unknowns; decision mode: Sense, Analyze, Respond): cause and effect exist and can be discovered through structured analysis or expert investigation; good practice applies.
- Complex (unknown unknowns; decision mode: Probe, Sense, Respond): cause and effect are only coherent in retrospect; multiple interacting agents adapt when touched; emergent practice applies.
- Chaotic (no discernible cause and effect; decision mode: Act, Sense, Respond): active crisis with no stable constraints; immediate containment is required before analysis; novel practice applies.
- Confused (domain undetermined): multiple domains are entangled or evidence is insufficient to classify honestly; decompose into component sub-problems and classify each separately.

Field 4. Boundary and transition watch: identify whether the situation sits near a domain boundary (such as the Clear-to-Chaotic complacency cliff where rigid rules break under a market shift, or a Complex-to-Complicated transition where patterns are beginning to stabilize) and state the observable signal that would force reclassification.

Field 5. Pre-Stage 0 routing decision: select the exact route mandated by Field 3:
- If Clear or Complicated: proceed through Pre-Stage 0 intake (front-door-triage, problem-framing, and evidence intake via research-protocol, recency-rules, switch-interview-four-forces, the-mom-test, and evidence-inference-hypothesis-rules) into Stage 0 (current-reality-tree, then double-loop-learning, then meadows-leverage-points).
- If Complex: hold linear Stage 0 root-cause diagnosis; run parallel safe-to-fail probes using pdca-pdsa-cycle and pretotyping to surface repeatable patterns, amplify probes that work, dampen probes that fail, and re-enter cynefin-problem-routing once patterns stabilize enough for Complicated analysis.

**Run-on:** design the probes, list them as next checks, and continue to Stage 0 without waiting for their results.
- If Chaotic: hold all strategy and root-cause analysis; execute immediate stabilization actions to stop active bleeding and restore basic constraints, then re-triage with cynefin-problem-routing once stability is restored.
- If Confused: split the request into smaller component problems, classify each component separately, and route each component according to its own domain.

Field 6. Misclassification risk and guardrail: state the specific failure mode that would occur if the team forced the wrong domain's method onto this problem (for example, running a linear If-Then Current Reality Tree on a Complex market shift manufactures a false root cause; launching a full analysis during a Chaotic incident compounds damage) and name the single guardrail that prevents that mistake.

Field 7. Handoff: name the exact receiving skill(s), the evidence package handed forward, and the explicit entry condition before the next stage begins.

Credit line, written exactly as the last line of the Field 1 to Field 7 output: Source: David J. Snowden and Mary E. Boone, "A Leader's Framework for Decision Making," Harvard Business Review (November 2007), Cynefin Framework.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CR1. Does Field 1 state the situation, organizational scope, horizon, and current observed state, using "not supplied" for any missing item?
- CR2. Does Field 2 test all four cause-and-effect predictability checks using supplied evidence only, except on a Chain 10 R1 fast-pass, where Field 2 is inherited?
- CR3. Does Field 3 assign exactly one primary Cynefin domain (Clear, Complicated, Complex, Chaotic, or Confused) justified directly by Field 2, except on a Chain 10 R1 fast-pass, where Field 2 is inherited?
- CR4. Does Field 4 check boundary or complacency risk and name a concrete reclassification signal?
- CR5. Does Field 5 match Field 3 with the exact Pre-Stage 0 route (Clear/Complicated to Stage 0 via intake; Complex to safe-to-fail probes via pdca-pdsa-cycle and pretotyping; Chaotic to immediate stabilization first; Confused to decomposition)?
- CR6. Does Field 6 state the concrete misclassification failure mode and guardrail?
- CR7. Does Field 7 name the exact receiving skill(s) and entry condition, and is the credit line exact and last?

## F5 Exclusions
- Treating Cynefin as a maturity ladder or a two-by-two quadrant where one domain is "better" than another.
- Forcing a Complex or Chaotic problem directly into a linear Current Reality Tree or Strategy Quadrant without probes or stabilization.
- Designing full marketing strategies, creative briefs, or detailed action plans inside this classification step.
- Guessing a domain when evidence is absent instead of classifying as Confused and decomposing.

## F6 No additions rule
Only the F3 output in the F8 reader layers. No strategy recommendations, no root-cause trees, no campaign tactics. A Confused classification that holds for decomposition or evidence is a complete output.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on importing strategy or root-cause tree content into the routing output; D10 and D11 bind on the seven fields in order; D17 binds on any domain declared without Field 2 evidence; D19 binds on every factual claim in Field 1 and Field 2.

## F8 Reader layers
Order: layer 1 (three plain lines: the domain classified, why linear analysis does or does not apply right now, and the immediate next step; at most 2 numbers), layer 2 (Fields 1 to 7 in order, credit line exact and last), layer 3 (plain block: conclusion / why / next steps up to 3, this week / how to tell the team). At most 3 jargon terms in the reader layers, each explained in plain words at first use. Evidence tags and field IDs stay out of reader-facing text.

## F9 Internal self-check gate
Check F3 (field order and completeness, credit line exact and last), F4 (all seven items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order and caps), plus the D sweep, before delivery. Record the result with the build. A failed or unrun gate never advances.

## F10 Test hooks
Test cases: (a) a recurring B2B lead-to-sales drop with stable funnel data and traceable conversion steps, which must classify as Complicated and route through Pre-Stage 0 intake into Stage 0; (b) an emerging category shift caused by new buyer behavior with no historical baseline and conflicting expert views, which must classify as Complex and route to safe-to-fail probes (pdca-pdsa-cycle, pretotyping) before linear root-cause analysis; (c) a live PR or site-outage crisis actively losing customers, which must classify as Chaotic and route to immediate stabilization before re-triage.

## F11 No leakage
Internal tags, field IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader-facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure
1. Record the incoming problem, organizational scope, horizon, and observed state (Field 1).
2. Audit the four cause-and-effect predictability checks against supplied evidence (Field 2), except on a Chain 10 R1 fast-pass, where Field 2 is inherited.
3. Classify the primary Cynefin domain without guessing (Field 3).
4. Check boundary and complacency risk and define the reclassification signal (Field 4).
5. Issue the exact Pre-Stage 0 routing decision matching Field 3 (Field 5).
6. State the misclassification failure mode and guardrail (Field 6).
7. Hand off to the exact receiving skill(s) with the entry condition (Field 7). Build the reader layers, run F4 and F9, and record them.

## Elements
Sensemaking; Clear domain; Complicated domain; Complex domain; Chaotic domain; Confused domain; decision modes (Sense-Categorize-Respond, Sense-Analyze-Respond, Probe-Sense-Respond, Act-Sense-Respond); complacency cliff; safe-to-fail probe; Pre-Stage 0 routing.

## Changelog
- v1.0.0 (2026-12-28): first build of the standalone Pre-Stage 0 domain-type classification skill for Chain 1 in aid-marketing-skills.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags, or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Changelog (v1.0.1)
- v1.0.1 (2026-12-28, UX-C10-01): Added Chain 10 R1 fast-pass bypass inheriting Chaotic classification from `front-door-triage` in 1 line directly into `incident-fact-base`, plus 3-4 plain-Japanese questions/turn pacing cap.
- v1.0.2 (2026-12-28, BC-R2-001, BC-R2-002): Extended the Chain 10 R1 fast-pass bypass to any `front-door-triage` R1 run with `chain_id: C10` (live crisis or sudden competitive threat), inheriting the R1/R2 domain in 1 line; added the fast-pass exception (Field 2 is inherited) to CR2, CR3, and Procedure step 2.
