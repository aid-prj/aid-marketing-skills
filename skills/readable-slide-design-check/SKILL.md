---
name: readable-slide-design-check
legacy_id: SK-EX-READABLE-SLIDES
version: "1.0.2"
description: "Strictly model-agnostic, tool-agnostic PASS / FIX / HOLD acceptance gate for finished corporate marketing slides. Enforces Logical Structure First (horizontal storyline test, vertical proof test, standalone page test) before auditing all 6 visual craft principles (logic-matched layouts with so-what callouts, 1 message + evidence on same page, fair charts and number honesty, max 4 colors + single-hue hierarchy, mode-matched density, visible grouping and Japanese typography/overflow check) plus anti-slop layout inspection."
---

# Readable Slide Design Check (PASS / FIX / HOLD Slide Acceptance Gate)

## F1 Header block
Skill: Readable Slide Design Check (PASS / FIX / HOLD Slide Acceptance Gate) | Slug: readable-slide-design-check | Author credit: AID, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-28) | Scope: Paired `PASS` / `FIX` / `HOLD` acceptance gate downstream of `corporate-slide-deck-architecture-and-design` and standalone pre-release audit for any finished corporate slide deck (executive/ringi approval, strategy readout, B2B/B2C sales briefing, monthly KPI review, campaign plan, external partner pitch).
Scope statement: this skill inspects finished slides (rendered pages, exported images/PDFs, or structured slide copy/layout drafts) and issues one deterministic verdict: `PASS`, `FIX`, or `HOLD`, accompanied by a Slide-by-Slide Defect Log. It is strictly model-agnostic and tool-agnostic: it evaluates finished slide logic and visual craft regardless of which presentation editor or AI workflow produced them. It enforces Logical Structure First, Visuals Second as a hard gate: visual craft checks never rubber-stamp a deck whose storyline has logical leaps, topic-only titles, or misleading charts. It does not rebuild the entire deck from scratch (structural rebuilds route back to `corporate-slide-deck-architecture-and-design`) and does not replace legal/compliance review. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [AID] Corporate Slide Visual Craft and Readability Standards Synthesis (2026-12-28), upgrading the prior readable-slide preparation/design/finishing checklist with hard Logical Structure First gating and all 6 transferable visual execution principles.
- Evidence discipline:
  1. Visual polish cannot rescue a broken argument: storyline checks (horizontal title flow, vertical proof, standalone page clarity) must run before visual styling checks.
  2. Real corporate slide defects concentrate in six recurring failure modes: decorative templates/bullet walls divorced from logic, split claim-and-evidence pages, distorted or unsourced charts, color/font chaos, density mismatched to live vs. read-ahead use, and broken Japanese line wraps or overflow.
  3. Every audit finding must cite the exact slide number, observable defect, fix category, and concrete keep/remove action so the owner can fix it in one pass.
  4. All criteria are strictly principles-only, model-agnostic, and tool-agnostic, with zero personal, creator, or vendor attributions.

## F3 MANDATORY OUTPUT RULES
Credit line (required once in every delivery): `Credit: AID`

### 1. Intake Pacing and Provisional Audit Mode (UX Guardrails)
- **3 to 4 questions per turn cap**: if the deck's Reading Mode (Projected/Live vs. Read-Ahead/Approval vs. Executive) or target approver is unspecified, ask at most 3 to 4 plain-Japanese questions or proceed immediately in Provisional Audit Mode.
- **Provisional Audit Mode**: when context is missing, do NOT block. State the inferred mode explicitly (defaulting to `【仮定モード：配布・稟議資料として判定】` for text-rich decks or `【仮定モード：投影・口頭説明用として判定】` for sparse decks), log it in the Assumption Ledger, and run the complete audit.
- **Plain Japanese in user dialogue**: avoid internal codes or unexplained English jargon in user-facing verdicts and defect descriptions.
- **Dual-Layer Display Rule (plain-Japanese audit labels)**: every label in the delivered audit is written in plain Japanese. Use `判定` (`合格` / `修正` / `保留` / `論理合格・描画後確認待ち`), `閲覧モード`, `論理ゲート（論理構造優先）`, `横の論理テスト`, `縦の証明テスト`, `単体ページ自立テスト`, `視認ゲート（6つの視覚原則）`, `描画後確認`, `スライド別指摘一覧`, `スライド番号`, `ゲート`, `修正区分`, `確認できた不備`, `残す点`, `直す点`, `仕上げ確認`, and `前提・仮値台帳`. English keys (`Verdict Banner`, `PASS`, `FIX`, `HOLD`, `LOGIC PASS - VISUAL CHECK PENDING`, `Fix Classification`, `Observable Defect`, `Keep`, `Remove / Change`) appear only inside an optional collapsible English metadata footer placed after the Japanese audit, and only when requested or during team handoff.

### 2. Hard Gate A: Logical Structure First (Run BEFORE Visual Craft)
Evaluate these three logic gates before scoring visual craft. A severe failure here forces `HOLD` (or `FIX` if isolated to 1-2 slides) regardless of visual polish.

1. **Horizontal Storyline Test (`横の論理テスト：だから / なぜなら検定`)**:
   - Cover all slide bodies and read ONLY the action titles from Slide 1 to the final slide.
   - Pass condition: titles alone form a complete, airtight SCQA / Pyramid argument leading directly to the decision ask, with every consecutive pair connected by `だから` (therefore) or `なぜなら` (because), zero logical leaps, and zero duplicate claims.
   - Defect triggers: topic-only noun headings (`市場環境`, `スケジュール`, `売上推移`), missing decision ask, solution disconnected from opening problem, or unanswered major approver objection.
2. **Vertical Proof Test (`縦の証明テスト`)**:
   - Inspect each slide body against its own action title.
   - Pass condition: every chart, table, diagram, and bullet directly proves that slide's action title with MECE grouping and an explicit causal/evidence link. Zero orphaned facts or tangent trivia.
3. **Standalone Page Readability Test (`単体ページ自立テスト`)**:
   - Mentally detach every high-forward page (pricing/estimates, competitor/option comparisons, schedules/roadmaps) and inspect it alone.
   - Pass condition: each detached page carries its own crisp conclusion headline ("so what") and enough written context to make sense to an approver who was not in the room.

### 3. Hard Gate B: All 6 Visual Craft Principles (Run After Gate A)
Audit every slide against all six visual principles:

#### Visual Principle 1: Logic-Matched Layouts (`論理連動レイアウト`)
- Verify the layout mirrors the slide's logical relationship (2-column contrast for trade-offs/before-after, matrix/table for multi-criteria comparison, process flow for causation, timeline for sequence, chart-with-callout for magnitude/trend, KPI hero for headline metric, decision gate for approval).
- **Mandatory "so what" rule**: every comparison table and data chart MUST include an explicit `示唆列（So What列）` or direct callout highlighting the takeaway.
- Flag generic bullet walls and decorative templates that do not match the slide's logic.

#### Visual Principle 2: One Message + Evidence on the Same Page (`1メッセージ＋同一ページ根拠`)
- Confirm the conclusion headline and its supporting evidence live together on the exact same slide (never place a claim on Slide N and hide its proof on Slide N+1).
- Confirm the specific data point, table row, or diagram node proving the headline is visually emphasized, and objective facts are clearly separated from implications.
- For printed read-ahead handouts, one coherent, clearly grouped cluster per page is acceptable as long as the page conclusion stays singular.

#### Visual Principle 3: Fair Charts and Number Honesty (`誠実なグラフと数値規律`)
- **Uncut axes**: bar and column charts MUST start at zero (flag truncated axes or distorted scales that exaggerate small differences).
- **Consistent units and definitions**: verify consistent units, time periods, currency, and category definitions across slides; include unfavorable comparison axes where omitting them would mislead.
- **Attribution and provisional tagging**: every data slide must show source, period, and sample/scope. Any provisional estimate must carry `【仮値・本人感覚】` or `【要確認】` (flag unattributed estimates presented as confirmed facts as `HOLD`).
- **Callout-data match**: verify headline numbers and callout text match the plotted chart/table values exactly.

#### Visual Principle 4: Max 4 Colors + Single-Hue Hierarchy (`最大4色＋単一色相の階層`)
- Enforce a strict **maximum 4-color system**: (1) light neutral background base, (2) dark high-contrast text, (3) 1 main structural/brand hue, (4) 1 emphasis accent color.
- Verify visual hierarchy uses lightness/saturation steps of a single hue rather than rainbow palettes.
- Emphasize key phrases with color + bold (avoid low-contrast pastel text, red-green clashes, or gratuitous gradients/shadows).
- Check cover-to-close motif consistency and sufficient text-background contrast.

#### Visual Principle 5: Mode-Matched Density (`閲覧モード別の密度適合`)
Check font sizes, word count, and whitespace against the deck's actual Reading Mode:
- **Projected / Live Presentation (`投影・口頭説明用`)**: body >= 18pt (titles >= 24-28pt), minimal scan text, 1 focal visual, >= 35-40% whitespace. Flag dense prose walls.
- **Standalone Read-Ahead / Approval (`配布・稟議資料用`)**: body >= 12-14pt (tables >= 10.5-11pt; titles >= 18-20pt), self-contained written explanation, >= 25-30% whitespace. Flag cryptic fragments that require live voiceover.
- **Executive Summary (`経営層向け要旨`)**: concise core page count (3-7 slides + Appendix), body >= 14-16pt, >= 30-35% whitespace, conclusion and decision ask upfront.

#### Visual Principle 6: Visible Grouping, Alignment, and Japanese Typography (`余白・整列・カードと日本語組版`)
- **Visible grouping**: verify clean grid alignment, generous outer margins, clear proximity/cards/subheads so groups read at a glance, and tables with clear headers and light rules.
- **Japanese typography and overflow check**:
  - Check line wrapping and `禁則処理` (no awkward 1-2 character orphan lines, no broken compound words or punctuation at line starts).
  - Check for box overflow, clipped text, overlapping chart labels, or cramped padding that breaks under minor edits.
  - Check consistent full-width/half-width numerals, punctuation, and terminology across all slides.

#### Anti-Slop Layout Check (`AIテンプレ・装飾過多の排除`)
Explicitly flag and reject:
- Meaningless English section headers or buzzword sublabels that add zero clarity for Japanese corporate readers.
- Unrelated stock imagery or decorative icons that provide no evidentiary proof.
- Repetitive 3-card icon walls with generic filler copy.
- Layout spacing so fragile that a single wording edit breaks alignment.

### 4. Deterministic Verdict Rubric (`PASS` / `FIX` / `HOLD`)
Issue exactly ONE top-level verdict:

| Verdict | Exact Trigger Conditions | Required Next Action |
|---|---|---|
| **`PASS`** | Gate A (Horizontal + Vertical + Standalone) passes completely; all 6 Visual Principles pass with zero high-severity defects; zero chart dishonesty; all provisional figures tagged; Japanese wrapping and overflow clean. | Ready for executive/client delivery and final file export check (font embedding, link/pagination check). |
| **`FIX`** | Core horizontal storyline and decision ask hold, but localized defects exist (1-2 weak headlines, missing "so what" column/callout, isolated bullet wall, >4 colors, minor density mismatch, Japanese wrap/overflow, or missing source note on non-critical slide). | Apply concrete Keep / Remove fixes from the Slide-by-Slide Defect Log and re-verify fixed pages. |
| **`論理合格・描画後確認待ち`** (`LOGIC PASS - VISUAL CHECK PENDING`, English key in optional footer only) | Markdown-only packet audit: Gate A passes completely, every Gate B principle observable in Markdown passes, and no `FIX` or `HOLD` trigger is present, but one or more rendered-only checks cannot be observed. | Deliver the Markdown packet with the pending visual checks listed, then re-run this gate on the rendered slides before distribution. Never report `PASS` while any rendered-only check is still `描画後確認`. |
| **`HOLD`** | Horizontal storyline fails (logical leaps, missing decision ask, widespread topic-only titles), severe vertical proof breakdown, misleading/truncated chart axes, callout contradicts data, or unverified/fabricated numbers presented as confirmed facts. | Stop visual polish immediately. Route structural defects back to `corporate-slide-deck-architecture-and-design` or verify data before re-submitting. |

**Markdown packet audit (`描画後確認` status)**: when the audited input is a Markdown Execution Packet or structured slide copy/layout draft rather than rendered slides, Gate B principles that need rendering (Principle 4 colors, Principle 5 density/font size, Principle 6 wrapping/overflow) are marked `描画後確認` wherever they cannot be observed. Checks that are observable in the Markdown specification (for example a stated color count above 4, or a stated font size below the Reading Mode floor) are still judged normally. If Gate A passes, every observable Gate B principle passes, and no `FIX` or `HOLD` trigger exists, the top-level verdict is `論理合格・描画後確認待ち` (`LOGIC PASS - VISUAL CHECK PENDING`) instead of `PASS`. If an observable defect triggers `FIX` or `HOLD`, that verdict takes precedence and the unobservable checks are still listed as `描画後確認`.

### 5. Required Output Schema (Slide-by-Slide Defect Log)
Every audit output MUST contain:
1. **Verdict Banner**: `PASS` / `FIX` / `HOLD` / `LOGIC PASS - VISUAL CHECK PENDING` (displayed in plain Japanese as `合格` / `修正` / `保留` / `論理合格・描画後確認待ち`), Audited Reading Mode (or Provisional Mode note), and 2-3 sentence executive summary of why.
2. **Gate A Summary (Logical Structure First)**:
   - Horizontal Storyline Test (`だから` / `なぜなら` chain status + exact break points if any)
   - Vertical Proof Test status
   - Standalone Page Test status (price / comparison / schedule pages)
3. **Gate B Summary (6 Visual Principles + Anti-Slop)**: Pass / Fix / Hold status per principle, or `描画後確認` for a rendered-only principle that cannot be observed on a Markdown packet.
4. **Slide-by-Slide Defect Log** (ordered by severity: `構成やり直し` -> `論拠・要素不足` -> `表現修正` -> `視認性・レイアウト修正`):
   - `Slide #`
   - `Gate` (Logic / Visual)
   - `Fix Classification` : strictly one of:
     - **`構成やり直し` (rebuild structure)**
     - **`論拠・要素不足` (missing content / evidence)**
     - **`表現修正` (wording)**
     - **`視認性・レイアウト修正` (visual craft)**
   - `Observable Defect` (exact element, text, or chart issue)
   - `Keep` (what works on this slide and should stay)
   - `Remove / Change` (single concrete, verifiable action)
5. **Finishing Check** (for `PASS` or post-fix export): pagination/slide numbers consistent, fonts embedded or standard system sans-serif, file size clean for distribution, zero leftover draft comments or hidden scratch slides.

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
- Owned and maintained by AID under the corporate marketing execution skill suite. Serves as the mandatory deterministic visual/readability acceptance gate paired with `corporate-slide-deck-architecture-and-design` and `slide-quality-review-simulator-ja` (order: `corporate-slide-deck-architecture-and-design` -> `slide-quality-review-simulator-ja` -> `readable-slide-design-check`).

## Procedure
1. **Confirm Reading Mode (or set Provisional Mode)**: identify Projected/Live, Read-Ahead/Approval, or Executive mode (max 3 to 4 plain-Japanese questions if unclear, otherwise state Provisional Mode).
2. **Run Gate A (Logical Structure First)**: perform Horizontal Storyline Test (titles only, `だから` / `なぜなら`), Vertical Proof Test (MECE proof per slide), and Standalone Page Test (price/comparison/schedule).
3. **Run Gate B (6 Visual Principles + Anti-Slop)**: audit logic-matched layouts + "so what" callouts, 1 message + evidence on same page, fair charts & number honesty, max 4 colors + single-hue hierarchy, mode-matched density, visible grouping + Japanese wrapping/overflow, and anti-slop discipline.
4. **Determine Verdict**: apply the deterministic `PASS` / `FIX` / `HOLD` rubric; for a Markdown-only packet, mark unobservable rendered-only checks `描画後確認` and use `論理合格・描画後確認待ち` instead of `PASS` when no `FIX` or `HOLD` trigger exists.
5. **Emit Defect Log & Finishing Check**: output the ordered Japanese Markdown Verdict Banner, Gate summaries, Slide-by-Slide Defect Log (4-bucket classification with Keep and Remove/Change), and finishing export check.

## Elements
- Reading Mode Confirmation / Provisional Mode Tag
- Gate A Checklist (Horizontal Storyline, Vertical Proof, Standalone Pages)
- Gate B Checklist (6 Visual Principles + Anti-Slop Layout Check)
- Deterministic `PASS` / `FIX` / `HOLD` Rubric
- Slide-by-Slide Defect Log (4-bucket classification + Keep / Remove)
- Pre-Distribution Finishing Checklist

## Changelog
- v1.0.2 (2026-12-28): Wired `slide-quality-review-simulator-ja` as the mandatory upstream simulated executive review gate in the universal executive slide deck trio (`corporate-slide-deck-architecture-and-design` -> `slide-quality-review-simulator-ja` -> `readable-slide-design-check`).
- v1.0.1 (2026-12-28): Polish pass. Restored legacy_id SK-EX-READABLE-SLIDES; aligned the question cap to 3 to 4 questions per turn; added Dual-Layer Display Rule with plain-Japanese audit labels and optional English metadata footer; added `描画後確認` status for rendered-only Gate B checks and the `論理合格・描画後確認待ち` verdict for Markdown-only packet audits.
- v1.0.0 (2026-12-28): Upgraded from v0.2.1 Draft to v1.0.0 production acceptance gate. Removed all personal names, creator handles, and tool/vendor lock-in; added hard Logical Structure First gating (horizontal storyline, vertical proof, standalone page test); baked in all 6 visual craft principles, anti-slop layout inspection, deterministic `PASS` / `FIX` / `HOLD` rubric, 4-bucket Slide-by-Slide Defect Log, and dual-mode Markdown-first output.
- v0.2.1 (2026-12-21): Draft preparation, typography/layout rules, and finishing checks.

## Dual-Mode Terminal Output (Markdown Default + Optional Visual Card)
- **Default (always delivered, works in every text-only runtime)**: deliver the complete, copy-pasteable Japanese Markdown Verdict Banner, Gate A/B Summary, and Slide-by-Slide Defect Log directly in the response. Never block or mark output incomplete when image rendering is unavailable.
- **Optional visual summary card**: only when an image-rendering runtime is explicitly available and requested, optionally render a compact verdict summary card alongside the Markdown report.

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
