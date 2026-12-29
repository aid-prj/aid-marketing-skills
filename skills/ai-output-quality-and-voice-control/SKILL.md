---
name: ai-output-quality-and-voice-control
legacy_id: SK-AI-003
version: "1.0.3"
description: "Strictly model-agnostic, tool-agnostic corporate AI output quality and Japanese brand-voice control system. Prevents AI-sounding prose upstream (stance and primary-fact brief, 1 to 3 real company voice reference samples, negative-constraint list, uneven-weight skeleton, surface format rules) and runs separated downstream review passes (structure/facts via fact-checking-ja, fabricated-experience check, translationese pass, read-aloud rhythm and symmetric-block check, stock-phrase cleanup via stop-ai-slop-jp then line-editing-ja and publishing-qa) with findings-only human decisions and drift logging."
---

# AI Output Quality and Voice Control (Corporate Brand-Voice System)

## F1 Header block
Skill ID: SK-AI-003 | Skill: AI Output Quality and Voice Control (Corporate Brand-Voice System) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: Stage 4 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams.
Scope statement: this skill produces only the eight-field AI Output Quality Standard and Review Protocol specified at F3 (Voice Reference Pack, Pre-Draft Brief Template, paste-ready Drafting Instruction Block, Negative-Constraint List, Structural Skeleton and Surface Format Contract, separated Downstream Review Points and Pass Order, Acceptance Thresholds by Content Type, and Sample Set with Drift Logging and Boss-Ready Line). It is strictly model-agnostic and tool-agnostic: every upstream brief, voice anchor, and downstream check works by what the writer supplies, asks, and verifies inside whatever AI chat or editor the marketer already uses. It never names, ranks, compares, or recommends specific AI models or vendors, and never uses AI-detector tools as a quality gate. It keeps `stop-ai-slop-jp` (v0.1.8) fixed output contracts untouched, placing upstream prevention, fabricated-experience inventory, translationese checks, and measurable rhythm checks inside this skill while wiring canonical native Japanese downstream checks (`fact-checking-ja`, `stop-ai-slop-jp`, `line-editing-ja`, `publishing-qa`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] library original corporate quality-control standard built for Chain C12 Stage 4 in Marketer Problem-Spectrum Chain Router v4 (2026-12-28) and the 2026-12-28 Japanese AI Text Humanization Research and Skill-Upgrade Brief.
- Core editorial principle (structure -> content -> expression): surface tells are symptoms; the root cause of AI-sounding Japanese corporate prose is missing writer stance, missing primary facts (一次情報), flat sentence-length variation, and unanchored style instructions. Upstream prevention outranks downstream patching.
- Shared canonical native Japanese downstream skills wired cleanly: `fact-checking-ja` (v1.0.1), `stop-ai-slop-jp` (v0.1.8, untouched fixed contract), `line-editing-ja` (v1.0.1), `publishing-qa` (v0.1.2), and `voice-system-builder` (v1.0.0, when a brand voice system is in use).
- Evidence labels: [SUPPLIED] company-published voice reference texts, brand definitions, primary facts, and Stage 3 Locked AI Governance Mandate; [Local] upstream brief structure, pass order, acceptance thresholds, and drift-logging protocol.
- Absent evidence is never invented: missing primary facts are marked `【要確認】` or "not supplied" (材料なし); missing voice reference samples are marked `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]`.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Voice Reference Pack (`voice_reference`):
- Collect **1 to 3 real company-published approved texts** per active surface (taken from `voice-system-builder` golden corpus where it exists, otherwise supplied directly by the marketing owner).
- Explicitly forbid vague mood-word instructions (such as 「人間らしく」, 「自然な日本語で」, 「親しみやすく」) as standalone style direction; real company prose is the anchor.
- Attach a concise 2-line structural note to each reference sample specifying: (a) sentence endings (常体/敬体 and variation), (b) sentence-length mix, (c) pronoun / narrator distance, and (d) emotional temperature.
- Include an annotated rejected-versus-approved example pair when available. Mark any missing sample slot `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]` rather than inventing a sample.

Field 2. Pre-Draft Brief Template (`pre_draft_brief`):
- Require five concrete upstream inputs before any AI-assisted draft begins:
  1. **Stance / debatable claim**: one clear claim a reasonable peer could disagree with (eliminates fence-sitting mid-range prose).
  2. **Choices and trade-offs**: what was chosen, what was dropped or rejected, and why.
  3. **First-hand primary facts (一次情報)**: 1 to 3 supplied facts (what was measured, observed, tested, or failed) with exact source and date.
  4. **Target reader and reading moment**: exact job role, context, and what decision or action the reader faces.
  5. **Target surface**: exact channel (社内資料, corporate owned media, Note, email, social).
- Mandatory drafting rule embedded in every brief: use ONLY supplied facts; never invent experiences, quotes, customer personas, or statistics; mark every missing fact `【要確認】`.

Field 3. Paste-Ready Drafting Instruction Block (`drafting_instruction`):
- Produce a clean, paste-ready Japanese instruction block that works in any AI chat or editor the marketer already uses (zero model or vendor names).
- Combine five explicit inputs in one structured block: (1) Voice Reference Pack excerpts, (2) filled Pre-Draft Brief, (3) Negative-Constraint List, (4) Structural Skeleton with uneven section weight, and (5) Surface Format Contract.
- Prohibit relying on mood words alone; require section-by-section drafting with human steering between sections on longer pieces so the writer's judgment stays in control.

Field 4. Negative-Constraint List (`banned_patterns`):
- Specify **3 to 8 company-specific bans** (supplied by the brand/team) PLUS the default corporate Japanese negative-constraint list:
  - **Era-background openers**: 「近年」「昨今」「現代社会において」「〜が注目されています」
  - **Summary outros**: 「いかがでしたか」「ぜひ参考にしてください」, and 「まとめると」 paragraphs that merely repeat the body
  - **Ungrounded hedge endings**: 「〜と言えるでしょう」「〜ではないでしょうか」「〜かもしれません」 used without genuine uncertainty
  - **Translationese constructions**: 「〜において」「〜することによって」「〜を通じて」「〜することが求められます」「名詞＋を行う」
  - **Connective chains**: 「また」「さらに」「加えて」「したがって」 starting three or more consecutive sentences
  - **Formatting overuse on prose surfaces**: unrequested headings, symmetric 3-item bullet lists, unsolicited bold emphasis, and divider lines.

Field 5. Structural Skeleton and Surface Format Contract (`skeleton_rule` and surface format rules):
- **Structural skeleton rule**: build and approve the outline BEFORE drafting prose; assign one clear claim per section; name the single **key section** and give it visibly greater weight than supporting sections; vary internal section shapes (avoid repeating the exact same opener-explanation-summary pattern in every section).
- **Surface format contract**: define per active surface (社内資料, owned media, Note, email, social): register (敬体/常体), allowed pronouns, permitted formatting elements (headings, bullets, bold), target length range, and tone boundaries (for example: internal reports retain precise technical terms and cut emotional padding; signed columns permit first-person perspective and spoken cadence).

Field 6. Downstream Review Points and Pass Order (`review_points`):
- Enforce **separated downstream passes in exact order**, run separately from the drafting pass. Every review pass outputs **flagged issues and suggested fixes for human decision** (findings-only review; blind full-text rewrites are strictly forbidden so untouched sentences keep the writer's voice):
  1. **Pass D1 - Structure and facts**: inspect headings and section lengths first; verify the key section carries more weight; cut or merge filler sections; delete era-background openers and body-repeating summary outros; insert supplied primary facts where prose is abstract or mark `【要確認】`; hand factual and numeric claims to `fact-checking-ja`.
  2. **Pass D2 - Invented-experience, fabricated quote, and invented number check**: inventory every episode, quote, number, and example person in the draft; every item must trace to the Pre-Draft Brief or a supplied source; delete or mark `【要確認】` anything ungrounded; verify all numbers and citations through `fact-checking-ja`.
  3. **Pass D3 - Japanese syntax and translationese pass**: replace 「〜において」 with 「〜で」, 「〜することによって」 with 「〜すると」, 「〜を通じて」 with 「〜で」 or a concrete verb; open stiff 「名詞＋を行う」 phrases into direct verbs; check excessive kanji density and break 3+ connective chains (「また」「さらに」「加えて」).
  4. **Pass D4 - Read-aloud rhythm check and breaking symmetric bullet blocks**: measure and report sentence-length variation (shortest and longest sentence per paragraph group) to eliminate uniform monotonous cadence; flag 3+ identical sentence endings in a row; break symmetric 3-item bullet blocks and strip unrequested headings, bold, or divider lines on prose surfaces.
  5. **Pass D5 - Stock-phrase cleanup last and final release checks**: run `stop-ai-slop-jp` (fixed contract untouched) FIRST to catch remaining AI-slop tells, followed by `line-editing-ja` for native Japanese sentence rhythm and register polish, then `publishing-qa` for the final pre-release gate, closing with human read-aloud sign-off.

Field 7. Acceptance Thresholds by Content Type (`thresholds_by_content_type`):
- Define explicit pass/fail acceptance checks per active surface:
  - At least 1 verified primary fact per major section (or an explicit `【要確認】` resolved by the human writer before release).
  - Zero invented episodes, fabricated quotes, or unverified numbers (`fact-checking-ja` pass).
  - Zero sentence-ending runs of 3 or more identical endings.
  - Visible sentence-length variation reported per paragraph group (shortest vs. longest sentence).
  - Zero hits from the Negative-Constraint List (`banned_patterns`).
  - `stop-ai-slop-jp` five-axis total at or above **35 / 50**.
  - `voice-system-builder` rubric score at or above **85 / 100** where a brand voice system is active.
  - `publishing-qa` pre-release check passed.
  - **Detector exclusion rule**: automated AI-text detector scores are NEVER used as an acceptance gate.

Field 8. Sample Set, Drift Logging, and Continuous Refresh Loop (`sample_set`, Drift Log, Boss-Ready Line):
- **Single-Pass Combined Sample QA Checklist Option (UX-C12-04)**: for Stage 5 pilot samples under time constraints, allow running a single combined QA pass covering `stop-ai-slop-jp`, `line-editing-ja`, `fact-checking-ja`, and `publishing-qa` on the sample set instead of four separate sequential stops, while preserving each pass's pass/fail criteria.
- **Sample Set (Stage 5 handoff)**: name the concrete sample pieces tested through Stage 5 (`stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`). Any sample failing Field 7 thresholds returns to Stage 4 to tighten Fields 1, 4, or 5 before team rollout.
- **Drift Logging protocol**: log recurring editorial fixes, newly emerging Japanese AI-phrasing patterns, translationese drift, and surface-specific quality failures (strictly tool-agnostic; no vendor/model scoring). Any editorial fix recurring **2 or more times** is promoted permanently into Field 1 (rejected/approved pair), Field 4 (`banned_patterns`), or Field 7 thresholds, and fed back into Chain C12's weekly Monday 9:00 AM JST **Living-Chain Refresh Protocol** (and the 2 to 4 week `voice-system-builder` review cycle where active).
- **Exit handoff**: feeds the checked standard and passed sample set into C12 Stage 6 `AIAdoptionGovernancePack` (handing off to C11 at the review date and to C6 for governed owned-media production).
- **Boss-ready line and next action**: one concise sentence for leadership stating how AI-assisted drafts are anchored to real company prose and verified before publication, plus one concrete action for this week naming who runs the first sample-set check.

Credit line, written exactly as the last line of the framework output:
出典：ai-output-quality-and-voice-control「AI出力品質・ブランドボイス統制システム（社内テキスト品質基準と推敲プロトコル）」はライブラリの独自メソッドです。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AQ1. Does Field 1 anchor voice in 1 to 3 real company-published texts (or mark `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]`) instead of relying on vague mood words like 「人間らしく」?
- AQ2. Does Field 2 require stance, chosen/rejected trade-offs, and 1 to 3 primary facts before drafting, with missing facts marked `【要確認】`?
- AQ3. Does Field 4 include both company-specific bans and the full corporate Japanese default ban list (era openers, summary outros, ungrounded hedges, translationese, connective chains, formatting overuse)?
- AQ4. Does Field 5 enforce outline-first uneven section weight and per-surface format contracts?
- AQ5. Does Field 6 enforce the exact separated downstream pass order (D1 structure/facts via `fact-checking-ja` -> D2 invented-experience check -> D3 translationese -> D4 read-aloud rhythm & symmetric blocks -> D5 `stop-ai-slop-jp` BEFORE `line-editing-ja`, then `publishing-qa`), outputting findings and suggested fixes for human decision rather than blind full-text rewrites?
- AQ6. Are zero AI model names, zero vendor names, zero AI-detector gates, and canonical native Japanese slugs (`fact-checking-ja` and `line-editing-ja`) used throughout, while keeping `stop-ai-slop-jp` v0.1.8's fixed contract untouched?
- AQ7. Does Field 8 include the Drift Logging protocol feeding recurring patterns back into C12's weekly Living-Chain Refresh Protocol, and is the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Naming, ranking, comparing, or recommending specific AI models or model vendors; using automated AI-detector tools as a quality gate; issuing blind full-text rewrites instead of findings and suggested fixes for human decision; modifying `stop-ai-slop-jp` v0.1.8's fixed output contract; citing non-Japanese-native editing or fact-checking variants instead of canonical `fact-checking-ja` and `line-editing-ja` for Japanese corporate text; inventing primary facts, experiences, customer quotes, or voice reference samples; drafting single-article campaign copy in place of C6; bypassing Stage 3 Locked AI Governance Mandate.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no model/vendor comparisons, and no unrequested full-article rewrites.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming any AI model/vendor, using an AI-detector score as a gate, or performing a blind full-text rewrite.
- D10/D11 (structure): omitting any of the eight F3 fields, upstream brief elements, or downstream pass order steps.
- D13 (scope drift): running single-article C6 editorial production or rewriting Stage 2 governance rules inside Stage 4.
- D17 (strength inflation): passing a sample set without meeting Field 7 thresholds or without running `fact-checking-ja`, `stop-ai-slop-jp`, `line-editing-ja`, and `publishing-qa`.
- D19 (fact provenance): inventing voice samples, experiences, quotes, or statistics.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 8, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AQ1 to AQ7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified 8-field AI Output Quality Standard and Review Protocol is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is requested and rendering is available, verify readability, zero clipping/overlap, `#FFFFFF` ground, `#111111` text, and single `#C62128` accent.

## F10 Test hooks
- T1 (Mood-word prompt failure): Team prompts "人間らしく書いて" with no company examples or primary facts -> Field 1 requires 1 to 3 real company texts (marking missing slots `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]`) and Field 2 requires stance + primary facts before drafting.
- T2 (Fabricated experience in draft): AI-assisted draft inserts an unverified customer quote and 「近年、〜において」 opener -> Pass D1 flags the opener, Pass D2 flags the fabricated quote as `【要確認】` and hands numbers to `fact-checking-ja`, Pass D3 flags translationese, Pass D5 runs `stop-ai-slop-jp` before `line-editing-ja`, outputting findings and suggested fixes for human decision.
- T3 (Recurring AI-slop drift): Same hedge pattern appears across 3 weekly drafts -> Field 8 Drift Log promotes it permanently into Field 4 `banned_patterns` and logs it for C12's weekly Living-Chain Refresh Protocol.
- T4 (Single-article request): Marketer only wants to fix one Note article without building a team system -> redirect to C6 (Row 11).

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where handoff contracts or downstream pass wiring require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Procedure
1. Verify Stage 3 Locked AI Governance Mandate and collect 1 to 3 real company-published reference texts per active surface (Field 1, using `voice-system-builder` golden corpus where available).
2. Build the Pre-Draft Brief Template (stance, trade-offs, primary facts, reader/moment, surface) (Field 2) and assemble the paste-ready, model-agnostic Japanese Drafting Instruction Block (Field 3).
3. Lock company-specific bans plus the corporate default Negative-Constraint List (Field 4), Structural Skeleton Rule (uneven section weight), and Surface Format Contract (Field 5).
4. Configure the separated findings-only Downstream Review Passes in exact order: D1 structure/facts (`fact-checking-ja`) -> D2 fabricated-experience check -> D3 translationese -> D4 read-aloud rhythm and symmetric-block break -> D5 `stop-ai-slop-jp` BEFORE `line-editing-ja`, then `publishing-qa` (Field 6).
5. Set per-surface Acceptance Thresholds (Field 7), name the Stage 5 Sample Set, and initialize the Drift Log connected to C12's weekly Living-Chain Refresh Protocol (Field 8).
6. Run F4 self-check (AQ1 to AQ7), verify zero model/vendor names and canonical `-ja` slugs, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Elements
1. Voice Reference Pack (1 to 3 real company-published texts)
2. Pre-Draft Brief Template (stance, trade-offs, primary facts)
3. Paste-ready model-agnostic Drafting Instruction Block
4. Negative-Constraint List (company bans + corporate Japanese defaults)
5. Structural Skeleton (uneven section weight) and Surface Format Contract
6. Separated findings-only Downstream Review Passes (D1 to D5)
7. Acceptance Thresholds by Content Type
8. Sample Set, Drift Logging, and weekly C12 Refresh Loop

## Changelog
- v1.0.3 (2026-12-28, BC-R3-001): Switched the operational native Japanese QA wiring from `line-editing-je` / `fact-checking-je` to the canonical native Japanese QA slugs `line-editing-ja` / `fact-checking-ja` (L5, L12, L17, L58, L59, L62, L67, L77, L78, L92, L93, L97, L107, L120, L134), matching Procedure step 6. `-je` stays scoped to English written by Japanese writers. Merge dependency: `feat/ja-writing-and-voice-skills-20261228` (`cd522970`), which carries `line-editing-ja` / `fact-checking-ja` v1.0.1, merges into main first. Earlier changelog entries below are kept as history.
- v1.0.1 (2026-12-28, UX-C12-02, UX-C12-04): Aligned Stage 4->5 handoff slugs strictly to canonical `line-editing-je` and `fact-checking-je`; added Single-Pass Combined Sample QA Checklist option for Stage 5 pilot samples; converted terminal PNG hard gate to dual-mode Markdown default + optional PNG.
- v1.0.2 (2026-12-28, BC-R2-003, BC-R2-010): Marked the terminal PNG optional in AQ7 and Procedure step 6; kept canonical `-ja` slugs in Procedure step 6 per the canonical `-ja` / `-je` ruling (`BC-R2-004` stays `-ja`; merge dependency on the native Japanese QA skills branch); restored the original v1.0.0 changelog wording.
- v1.0.0 (2026-12-28): Initial production release for Chain C12 Stage 4 (`SK-AI-003`). Built strictly model-agnostic and tool-agnostic around upstream humanization controls, separated findings-only downstream passes (wiring `fact-checking-ja`, `stop-ai-slop-jp`, `line-editing-ja`, and `publishing-qa`), and Drift Logging connected to C12's weekly Living-Chain Refresh Protocol.

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `ai-output-quality-and-voice-control` is **complete** once the 8-field quality standard and review checklist are delivered in copy-pasteable Japanese Markdown ready for team handbook/ringi paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block quality-standard delivery on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the upstream brief requirements, 5-pass downstream QC order, per-surface acceptance thresholds, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core quality gate or headline standard.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
