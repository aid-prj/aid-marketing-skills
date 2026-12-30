
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: this skill | Skill: Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: Stage 1 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams (B2B, B2C, SaaS, and brand organizations).
Scope statement: this skill produces only the seven-field AI Adoption Readiness Record specified at F3 (Stage 0 root-problem and organizational context verification, marketing workflow inventory and AI-fit matrix, human-in-the-loop checkpoints and accountability map, adoption blockers and anti-AI-for-AI's-sake gate verdict, scope boundaries and exclusions, Stage 1 to Stage 2 handoff contract to `corporate-ai-marketing-guidelines`, and boss-ready line with immediate next action). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or vendors, and works inside whatever tool or model the corporate marketer already uses. It does not draft internal governance rules (Stage 2 `corporate-ai-marketing-guidelines`), lock executive sign-off (Stage 3 `rapid-and-daci-decision-roles` and `internal-approval-proposal`), set text quality standards (Stage 4 `ai-writing-brand-voice-check`), or audit external vendor contracts (Chain C9). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AR1. Did Field 1 verify a concrete Stage 0 workflow bottleneck from supplied facts rather than accepting "we should adopt AI" as sufficient justification?
- AR2. Did Field 2 evaluate every scoped workflow across all five matrix dimensions (frequency, error cost, data sensitivity, verification burden, leverage) and assign exactly one disposition (`AI-CANDIDATE (HITL)`, `HUMAN-ONLY`, `BLOCKED / HOLD`)?
- AR3. Does every `AI-CANDIDATE (HITL)` workflow in Field 3 name a human input owner, mandatory review checkpoint, reviewer with stop authority, and fallback workflow, except in Provisional Executive Draft Mode, where `[REVIEWER PLACEHOLDER - TO BE APPOINTED AT EXECUTIVE MEETING]` satisfies the reviewer field for skeleton drafting only?
- AR4. Did Field 4 issue one exact readiness verdict (`GO TO GUIDELINES`, `PILOT ONLY (PROBE FIRST)`, `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`, or `HOLD / NO-GO`), honoring `probe_first_mode: true` for Complex cases and hard-blocking "AI for AI's sake" rollouts?
- AR5. Are zero specific AI model names, vendor names, model rankings, or vendor comparisons present anywhere in the output?
- AR6. Does Field 6 emit all required handoff fields for `corporate-ai-marketing-guidelines` (Stage 2), and are C9/C6/C10/C1 boundaries respected?
- AR7. Are zero facts invented, all missing inputs marked "not supplied" / 材料なし, and the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Recommending, naming, ranking, or comparing specific AI models or model vendors; approving an "AI for AI's sake" rollout without a verified workflow bottleneck; bypassing `corporate-marketing-intake` when organizational facts are thin; drafting full legal/company guidelines inside Stage 1 (belongs to Stage 2 `corporate-ai-marketing-guidelines`); auditing external AI-vendor quotes or contracts (belongs to C9); editing a single article (belongs to C6); softening a `HOLD / NO-GO` verdict into an ungoverned pilot; inventing time-savings estimates or benchmark numbers.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no vendor comparison tables, no model-selection advice, and no downstream guideline text drafted inside Stage 1.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming or recommending a specific AI model or vendor.
- D10/D11 (structure): omitting any of the seven F3 fields or handoff fields.
- D13 (scope drift): writing full governance policies (Stage 2) or prompt templates (Stage 4) inside Stage 1.
- D17 (strength inflation): approving `GO TO GUIDELINES` when no verified bottleneck exists or when facts are thin.
- D19 (fact provenance): inventing team hours, error rates, or time savings not supplied in the case record.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 7, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AR1 to AR7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified 7-field AI Adoption Readiness Record is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is also requested and rendering is available, verify readability, zero clipping/overlap, this run’s `bg`, `ink` and `accent`.

## F10 Test hooks
- T1 (AI for AI's sake): Executive asks team to "use AI everywhere" with zero bottleneck data and no reviewer capacity -> Field 4 issues `HOLD / NO-GO` and blocks rollout until a verified bottleneck and named reviewers exist.
- T2 (Corporate B2B team with verified bottleneck): Team spends 15 hours/week drafting recurring webinar follow-ups and blog outlines while legal/pricing copy stays high-risk -> Field 2 separates `AI-CANDIDATE (HITL)` from `HUMAN-ONLY`, Field 3 sets HITL checkpoints, Field 4 issues `GO TO GUIDELINES`, Field 6 hands off to `corporate-ai-marketing-guidelines`.
- T3 (Complex domain with internal resistance): `probe_first_mode: true` -> Field 4 issues `PILOT ONLY (PROBE FIRST)` scoped to 1 to 2 low-risk workflows before team-wide rollout.
- T4 (External vendor quote audit): Requester asks to evaluate an external AI agency proposal -> Field 5 redirects to C9 (`quote-and-proposal-audit`).

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where Field 1, Field 5, or Field 6 handoff contracts require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Elements
1. Stage 0 root-problem and organizational context verification
2. Marketing workflow inventory and five-dimension AI-fit matrix
3. Human-in-the-loop checkpoints and accountability map
4. Adoption blockers and anti-"AI for AI's sake" gate verdict
5. Scope boundaries and tool/model-neutrality guard
6. Stage 1 to Stage 2 handoff contract (`AI Adoption Readiness Record`)
7. Boss-ready line and immediate next action

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `marketing-ai-readiness-assessment` is **complete** once the verified 7-field readiness record and workflow table are delivered in copy-pasteable Japanese Markdown ready for ringi/executive document paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block ringi or guideline drafting on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the readiness verdict, workflow disposition counts (`AI-CANDIDATE`, `HUMAN-ONLY`, `BLOCKED`), key HITL checkpoints, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or readiness verdict.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
