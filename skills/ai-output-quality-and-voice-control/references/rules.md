
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: SK-AI-003 | Skill: AI Output Quality and Voice Control (Corporate Brand-Voice System) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: Stage 4 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams.
Scope statement: this skill produces only the eight-field AI Output Quality Standard and Review Protocol specified at F3 (Voice Reference Pack, Pre-Draft Brief Template, paste-ready Drafting Instruction Block, Negative-Constraint List, Structural Skeleton and Surface Format Contract, separated Downstream Review Points and Pass Order, Acceptance Thresholds by Content Type, and Sample Set with Drift Logging and Boss-Ready Line). It is strictly model-agnostic and tool-agnostic: every upstream brief, voice anchor, and downstream check works by what the writer supplies, asks, and verifies inside whatever AI chat or editor the marketer already uses. It never names, ranks, compares, or recommends specific AI models or vendors, and never uses AI-detector tools as a quality gate. It keeps `ja-en-anti-slop` (Japanese review) fixed output contracts untouched, placing upstream prevention, fabricated-experience inventory, translationese checks, and measurable rhythm checks inside this skill while wiring canonical native Japanese downstream checks (`fact-checking-ja`, `ja-en-anti-slop`, `line-editing-ja`, `publishing-qa`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AQ1. Does Field 1 anchor voice in 1 to 3 real company-published texts (or mark `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]`) instead of relying on vague mood words like 「人間らしく」?
- AQ2. Does Field 2 require stance, chosen/rejected trade-offs, and 1 to 3 primary facts before drafting, with missing facts marked `【要確認】`?
- AQ3. Does Field 4 include both company-specific bans and the full corporate Japanese default ban list (era openers, summary outros, ungrounded hedges, translationese, connective chains, formatting overuse)?
- AQ4. Does Field 5 enforce outline-first uneven section weight and per-surface format contracts?
- AQ5. Does Field 6 enforce the exact separated downstream pass order (D1 structure/facts via `fact-checking-ja` -> D2 invented-experience check -> D3 translationese -> D4 read-aloud rhythm & symmetric blocks -> D5 `ja-en-anti-slop` BEFORE `line-editing-ja`, then `publishing-qa`), outputting findings and suggested fixes for human decision rather than blind full-text rewrites?
- AQ6. Are zero AI model names, zero vendor names, zero AI-detector gates, and canonical native Japanese slugs (`fact-checking-ja` and `line-editing-ja`) used throughout, while keeping `ja-en-anti-slop` Japanese review's fixed contract untouched?
- AQ7. Does Field 8 include the Drift Logging protocol feeding recurring patterns back into C12's weekly Living-Chain Refresh Protocol, and is the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Where this file names a version of another skill, use the version now in that skill's folder and leave its current output rules untouched.
Naming, ranking, comparing, or recommending specific AI models or model vendors; using automated AI-detector tools as a quality gate; issuing blind full-text rewrites instead of findings and suggested fixes for human decision; modifying `ja-en-anti-slop` Japanese review's fixed output contract; citing non-Japanese-native editing or fact-checking variants instead of canonical `fact-checking-ja` and `line-editing-ja` for Japanese corporate text; inventing primary facts, experiences, customer quotes, or voice reference samples; drafting single-article campaign copy in place of C6; bypassing Stage 3 Locked AI Governance Mandate.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no model/vendor comparisons, and no unrequested full-article rewrites.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming any AI model/vendor, using an AI-detector score as a gate, or performing a blind full-text rewrite.
- D10/D11 (structure): omitting any of the eight F3 fields, upstream brief elements, or downstream pass order steps.
- D13 (scope drift): running single-article C6 editorial production or rewriting Stage 2 governance rules inside Stage 4.
- D17 (strength inflation): passing a sample set without meeting Field 7 thresholds or without running `fact-checking-ja`, `ja-en-anti-slop`, `line-editing-ja`, and `publishing-qa`.
- D19 (fact provenance): inventing voice samples, experiences, quotes, or statistics.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 8, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AQ1 to AQ7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified 8-field AI Output Quality Standard and Review Protocol is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is requested and rendering is available, verify readability, zero clipping/overlap, this run’s `bg`, `ink` and `accent`.

## F10 Test hooks
- T1 (Mood-word prompt failure): Team prompts "人間らしく書いて" with no company examples or primary facts -> Field 1 requires 1 to 3 real company texts (marking missing slots `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]`) and Field 2 requires stance + primary facts before drafting.
- T2 (Fabricated experience in draft): AI-assisted draft inserts an unverified customer quote and 「近年、〜において」 opener -> Pass D1 flags the opener, Pass D2 flags the fabricated quote as `【要確認】` and hands numbers to `fact-checking-ja`, Pass D3 flags translationese, Pass D5 runs `ja-en-anti-slop` before `line-editing-ja`, outputting findings and suggested fixes for human decision.
- T3 (Recurring AI-slop drift): Same hedge pattern appears across 3 weekly drafts -> Field 8 Drift Log promotes it permanently into Field 4 `banned_patterns` and logs it for C12's weekly Living-Chain Refresh Protocol.
- T4 (Single-article request): Marketer only wants to fix one Note article without building a team system -> redirect to C6 (Row 11).

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where handoff contracts or downstream pass wiring require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Elements
1. Voice Reference Pack (1 to 3 real company-published texts)
2. Pre-Draft Brief Template (stance, trade-offs, primary facts)
3. Paste-ready model-agnostic Drafting Instruction Block
4. Negative-Constraint List (company bans + corporate Japanese defaults)
5. Structural Skeleton (uneven section weight) and Surface Format Contract
6. Separated findings-only Downstream Review Passes (D1 to D5)
7. Acceptance Thresholds by Content Type
8. Sample Set, Drift Logging, and weekly C12 Refresh Loop

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `ai-output-quality-and-voice-control` is **complete** once the 8-field quality standard and review checklist are delivered in copy-pasteable Japanese Markdown ready for team handbook/ringi paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block quality-standard delivery on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the upstream brief requirements, 5-pass downstream QC order, per-surface acceptance thresholds, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core quality gate or headline standard.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
