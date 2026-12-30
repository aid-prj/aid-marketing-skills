
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill: Readable Slide Design Check (PASS / FIX / HOLD Slide Acceptance Gate) | Slug: readable-slide-design-check | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: Paired `PASS` / `FIX` / `HOLD` acceptance gate downstream of `corporate-slide-deck-architecture-and-design` and standalone pre-release audit for any finished corporate slide deck (executive/ringi approval, strategy readout, B2B/B2C sales briefing, monthly KPI review, campaign plan, external partner pitch).
Scope statement: this skill inspects finished slides (rendered pages, exported images/PDFs, or structured slide copy/layout drafts) and issues one deterministic verdict: `PASS`, `FIX`, or `HOLD`, accompanied by a Slide-by-Slide Defect Log. It is strictly model-agnostic and tool-agnostic: it evaluates finished slide logic and visual craft regardless of which presentation editor or AI workflow produced them. It enforces Logical Structure First, Visuals Second as a hard gate: visual craft checks never rubber-stamp a deck whose storyline has logical leaps, topic-only titles, or misleading charts. It does not rebuild the entire deck from scratch (structural rebuilds route back to `corporate-slide-deck-architecture-and-design`) and does not replace legal/compliance review. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Did Gate A (Horizontal Storyline, Vertical Proof, Standalone Page) run BEFORE Gate B (6 Visual Principles)?
2. Was every single one of the 6 Visual Principles plus the Anti-Slop Layout Check explicitly evaluated?
3. Did chart/number honesty verify uncut bar axes, consistent units, source attribution, `【仮値】` tags, and callout-data match?
4. Did the verdict strictly follow the deterministic `PASS` / `FIX` / `HOLD` rubric (no soft `PASS` when a `HOLD` trigger exists)?
5. Is every defect in the Slide-by-Slide Defect Log classified into one of the 4 exact buckets (`構成やり直し` / `論拠・要素不足` / `表現修正` / `視認性・レイアウト修正`) with concrete Keep and Remove/Change actions?
6. Is the output 100% model-agnostic, tool-agnostic, free of personal names/handles/vendor names/em dashes, and delivered in Japanese Markdown default?

## F5 Exclusions
- Does NOT silently rewrite or fabricate missing business data to force a `PASS`.
- Does NOT recommend specific slide software, design vendors, or AI models.
- Does NOT replace full structural deck architecture (when `HOLD` is triggered by `構成やり直し`, route back to `corporate-slide-deck-architecture-and-design`).
- Does NOT replace legal, privacy, or compliance sign-off.

## F6 No additions rule
- Report only verifiable, observable defects tied to Gate A or Gate B criteria. Do not invent subjective aesthetic preferences outside the 6 Visual Principles and Reading Mode caps.

## F7 Deviation classes
- **Class A (Logic / Honesty Blocker -> `HOLD`)**: broken horizontal storyline, widespread topic-only titles, truncated/misleading chart axes, callout-data contradiction, or fabricated/unattributed facts.
- **Class B (Localized Craft / Clarity Defect -> `FIX`)**: isolated weak headline, missing "so what" column, bullet wall on 1-2 slides, color cap breach (>4 colors), density mismatch, Japanese wrap/overflow, or decorative slop.
- **Class C (Export Hygiene -> Finishing Note)**: minor slide-number inconsistency or unembedded font warning on an otherwise `PASS` deck.

## F8 Reader layers
- **Plain layer (default user view)**: clear Japanese Verdict Banner, Gate A/B summary table, and actionable Slide-by-Slide Defect Log with Keep and Remove/Change columns.
- **Technical / Governance layer (optional footer)**: audit metadata and handoff status back to `corporate-slide-deck-architecture-and-design`, shown only when requested.

## F9 Internal self-check gate
- Confirm F4 items 1-6 all pass before emitting the verdict. Never downgrade a Class A blocker from `HOLD` to `FIX` or `PASS`.

## F10 Test hooks
- **Test 1 (Pretty Deck, Broken Logic -> `HOLD`)**: given visually polished slides whose titles are bare nouns (`市場環境`, `施策`, `まとめ`) with a logical leap, Gate A triggers `HOLD` and classifies fixes as `構成やり直し` before visual commentary.
- **Test 2 (Truncated Bar Axis -> `HOLD`)**: given a chart exaggerating a 2% lift with a non-zero bar baseline, Visual Principle 3 triggers `HOLD` and requires zero-baseline correction.
- **Test 3 (Japanese Wrap & Color Cap -> `FIX`)**: given a logically sound read-ahead deck with 6 colors, missing "so what" table column, and orphan 1-char Japanese line wraps, issues `FIX` with exact slide-level Keep/Remove actions.
- **Test 4 (Clean Deck -> `PASS`)**: given a deck passing Gate A and all 6 Visual Principles for its Reading Mode, issues `PASS` with the finishing export checklist.

## F11 No leakage
- Never expose internal self-check notes, raw framework IDs, or personal/client/vendor names in user-facing output.

## F12 Custody
- Owned and maintained by the library under the corporate marketing execution skill suite. Serves as the mandatory deterministic visual/readability acceptance gate paired with `corporate-slide-deck-architecture-and-design` and `slide-quality-review-simulator-ja` (order: `corporate-slide-deck-architecture-and-design` -> `slide-quality-review-simulator-ja` -> `readable-slide-design-check`).

## Elements
- Reading Mode Confirmation / Provisional Mode Tag
- Gate A Checklist (Horizontal Storyline, Vertical Proof, Standalone Pages)
- Gate B Checklist (6 Visual Principles + Anti-Slop Layout Check)
- Deterministic `PASS` / `FIX` / `HOLD` Rubric
- Slide-by-Slide Defect Log (4-bucket classification + Keep / Remove)
- Pre-Distribution Finishing Checklist

## Dual-Mode Terminal Output (Markdown Default + Optional Visual Card)
- **Default (always delivered, works in every text-only runtime)**: deliver the complete, copy-pasteable Japanese Markdown Verdict Banner, Gate A/B Summary, and Slide-by-Slide Defect Log directly in the response. Never block or mark output incomplete when image rendering is unavailable.
- **Optional visual summary card**: only when an image-rendering runtime is explicitly available and requested, optionally render a compact verdict summary card alongside the Markdown report.
