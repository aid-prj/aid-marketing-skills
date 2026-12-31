---
name: readable-slide-design-check
legacy_id: SK-EX-READABLE-SLIDES
version: "1.1.2"
description: "Checks finished corporate marketing slides and returns PASS, FIX, or HOLD. Use when reviewing a finished slide deck. Tests the storyline, the proof, and whether a page stands alone, then checks layout, charts, color, density, grouping, and Japanese text overflow."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Readable Slide Design Check (PASS / FIX / HOLD Slide Acceptance Gate)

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

## Objective and Test (STAC)

- **Specific:** Audit finished corporate marketing slides logic-first (Hard Gate A: horizontal storyline, vertical proof, standalone page test) before visual craft (Hard Gate B: 6 visual principles) and return a deterministic plain-Japanese verdict (`合格` / `修正` / `保留` / `論理合格・描画後確認待ち`).
- **Testable:** Output passes when (1) Hard Gate A runs before Hard Gate B, (2) every defect is logged with slide number, gate, fix classification, keep, and remove/change in plain Japanese, (3) missing reading-mode context uses explicit Provisional Audit Mode rather than silent guessing, and (4) unrendered text-only decks never receive full visual `合格` (must emit `論理合格・描画後確認待ち`).
- **Achievable:** Deterministic slide-by-slide acceptance gate executable on outlines, files, or rendered slide images.
- **Consistent:** Preserves every existing F3 rule, Dual-Layer Display Rule, Hard Gates A/B, and `references/` files verbatim.

## Primary Frameworks

1. **Data-Ink Ratio & Chartjunk Elimination** - Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed.), Graphics Press, 2001. *Governs:* Hard Gate B visual clarity, chart honesty, and removing non-data visual noise.
2. **Cognitive Load Theory** - John Sweller, "Cognitive Load During Problem Solving: Effects on Learning", *Cognitive Science*, Vol. 12, No. 2, pp. 257-285, 1988. *Governs:* density caps, visual grouping, and preventing split-attention overload on corporate slides.
3. **WCAG 2.1 Contrast & Legibility Standards** - W3C, *Web Content Accessibility Guidelines (WCAG) 2.1*, World Wide Web Consortium, 2018. *Governs:* readable text contrast and legibility checks across projected and read-ahead modes.
4. **When Not to Use:** Do not use to author a deck from scratch (route to `corporate-slide-deck-architecture-and-design`).

## Framework Operational Gates (Mandatory Before Release)

1. **Tufte Data-Ink & Chartjunk Gate**: Audit every chart and table slide in Hard Gate B. PASS: 0 3D effects, 0 dual-axis distortions, and non-data ink stripped so data marks carry >= 80% of visual ink; FAIL: any 3D chart, heavy redundant gridlines, or decorative filler -> verdict `修正` (FIX). Library operating threshold (not from Tufte): the >= 80% data-ink share is a library proxy for Tufte's data-ink principle, not a figure stated by Tufte.
2. **Sweller Cognitive Load Element-Cap Gate**: Count distinct visual element groups and bullets per slide. PASS: <= 4 distinct visual element groups per slide and <= 5 bullets per group with 0 split-attention legend jumps; FAIL: >= 5 competing element groups or dense wall-of-text blocks -> verdict `修正` (FIX). Library operating threshold (not from Sweller): the <= 4 group and <= 5 bullet caps are library slide-density limits, not figures stated by Sweller.
3. **W3C WCAG 2.1 AA Contrast & Legibility Gate**: Verify text contrast and minimum body font size on rendered slides. PASS: contrast ratio >= 4.5:1 for normal text (>= 3.0:1 for large text >= 18pt/14pt bold) and body font >= 12pt (read-ahead) / >= 18pt (projected); FAIL: any light-gray text < 4.5:1 or sub-threshold font size -> verdict `修正` (FIX). Library operating threshold (not from WCAG): the >= 12pt read-ahead and >= 18pt projected font floors are library legibility limits; WCAG 2.1 sets contrast ratios, not minimum font sizes.

## F3 MANDATORY OUTPUT RULES
Credit line (required once in every delivery): `Credit: Library maintainers`

### 1. Intake Pacing and Provisional Audit Mode (UX Guardrails)
- **Intake research**: if the deck's Reading Mode (Projected/Live vs. Read-Ahead/Approval vs. Executive) or target approver is unspecified, resolve intake from evidence and proceed in Provisional Audit Mode.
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
- Check hierarchy against the [theme rules](../../templates/theme.md).
- Emphasize key phrases beyond color alone (avoid low-contrast pastel text, red-green clashes, or gratuitous gradients/shadows).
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
5. **Finishing Check** (for `PASS` or post-fix export): pagination/slide numbers consistent, fonts embedded or available in the target environment, file size clean for distribution, zero leftover draft comments or hidden scratch slides.

## Procedure
1. **Confirm Reading Mode (or set Provisional Mode)**: identify Projected/Live, Read-Ahead/Approval, or Executive mode (max 3 to 4 plain-Japanese questions if unclear, otherwise state Provisional Mode).
   Also confirm what the deck is for and which brand or regulatory slide rules it must follow. If it asks for no approval, judge the storyline by the one thing its audience should do or understand afterwards, not by a missing decision ask. Where its own rules set colours, type sizes or required text, judge against those in place of the caps in this skill.
2. **Run Gate A (Logical Structure First)**: perform Horizontal Storyline Test (titles only, `だから` / `なぜなら`), Vertical Proof Test (MECE proof per slide), and Standalone Page Test (price/comparison/schedule).
3. **Run Gate B (6 Visual Principles + Anti-Slop)**: audit logic-matched layouts + "so what" callouts, 1 message + evidence on same page, fair charts & number honesty, max 4 colors + single-hue hierarchy, mode-matched density, visible grouping + Japanese wrapping/overflow, and anti-slop discipline.
4. **Determine Verdict**: apply the deterministic `PASS` / `FIX` / `HOLD` rubric; for a Markdown-only packet, mark unobservable rendered-only checks `描画後確認` and use `論理合格・描画後確認待ち` instead of `PASS` when no `FIX` or `HOLD` trigger exists.
5. **Emit Defect Log & Finishing Check**: output the ordered Japanese Markdown Verdict Banner, Gate summaries, Slide-by-Slide Defect Log (4-bucket classification with Keep and Remove/Change), and finishing export check.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Dual-Mode Terminal Output (Markdown Default + Optional Visual Card).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Tufte Data-Ink, Sweller Cognitive Load (<= 4 groups, <= 5 bullets), and W3C WCAG 2.1 AA Contrast (>= 4.5:1 / >= 3.0:1) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Tufte 2001; Sweller 1988; W3C WCAG 2.1 2018), and `evals/readable-slide-design-check/cases.yaml` + `assertions.json`.
- Preserved all existing F3 rules, Dual-Layer Display Rule, and `references/` files verbatim. Retired rules: none.
