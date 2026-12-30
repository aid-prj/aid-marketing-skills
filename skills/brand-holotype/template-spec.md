# Brand Holotype Model Locked Sheet Specification (Template v1.7, Skill v1.22.4)

**Status:** LOCKED (Owner Role-row fix 2026-12-28 04:43 JST: the Role row inside `大義` is a permanent field, always rendered. Owner correction 2026-12-27 20:22 JST: original figure `brand-holotype-original-template.jpg`, Drive ID `1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`, governs structure and content only; the run’s theme governs visual design).
**Template file:** `template/brand-holotype-sheet.html`
**Current template (v1.7, 2026-12-30, runtime theme):** SHA-256 `ed657b40ea11ea7238c141701b3a4434ea4379764898bf6313dc143bbfb2ea71`. Section 6 governs the look; the v1.4 line below is kept as history.
**Template SHA-256:** `50ea21b3b0ecae4d27543cef9b8576e3ccbc2d71f1915afdcb86c666a2df962a`
**Canvas:** A4 landscape `3508 x 2480` px (`842 x 595` pt @ 300 DPI), deterministic HTML-to-PNG via `template/render_sheet.py` (framework sheets are rendered from code, not generated as images).

## 1. Structure & Content (Faithful to Original Figure)

| Tier | Box | Bare Heading | Sub-labels / Contents |
| --- | --- | --- | --- |
| Top (full width) | Tier 1 (y 38, h 126) | `大義` | `Vision`, `Mission`, `Value` (singular), `Role`. **All four rows are always rendered**, in blank and filled runs; the `Role` row is a permanent field and is never omitted. **Optional `Purpose` row (template v1.4, Section T5):** a fifth row `Purpose` may appear as the first row of `大義`, above `Vision`, only when `taigi.purpose` is given together with `taigi.purpose_shown_because` (the working-record reason why Vision, Mission and Value do not make the reason for existing clear). The blank sheet keeps the four rows. `Role` is filled with the brand's own role where a portfolio exists; where the brand stands alone, `Role` states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no `該当なし`-style placeholder. A filled run whose `taigi.role` is empty, missing, or a `該当なし`-style value is refused. **NO `Purpose` row on delivered sheet.** [Superseded in part by template v1.4, Section T5, 2026-12-29: the Purpose row is now optional under the condition above; Role stays always rendered.] |
| Middle (3 equal cols) | Col 1 (y 174, h 188) | `市場・競合` | `製品カテゴリー市場`, `ベネフィット市場` |
| Middle (3 equal cols) | Col 2 (y 174, h 188) | `ターゲット消費者` | `ブランド・ターゲット`, `プロモーション・ターゲット` |
| Middle (3 equal cols) | Col 3 (y 174, h 188) | `ベネフィット` | Consumer-subject benefit text |
| Bottom (4 equal cols) | Col 1 (y 372, h 188) | `エクイティ` | Brand-subject long-term exclusive meaning |
| Bottom (4 equal cols) | Col 2 (y 372, h 188) | `パーソナリティ` | Brand personification |
| Bottom (4 equal cols) | Col 3 (y 372, h 188) | `アイコン` | Perceptible symbols, colours, design |
| Bottom (4 equal cols) | Col 4 (y 372, h 188) | `機能・性能` | Physical/performance requirements (verbatim `機能・性能`, eighth / bottom-right as in the original figure) |

## 2. Visual Design (library Template Design, Owner Ruling 2026-12-27 20:22 JST)

- **Runtime palette:** `ink` (foreground), `accent` (2.8 pt top rule and `大義` heading on Tier 1), `bg` (ground and Tier 2/3 cards), `soft_fill` (Tier 1), `rule` (Tier 2/3 1.0 pt card frames, never text), `secondary_label` (sub-labels, subtitle, credit and blank prompts).
- **Zero author per-box colour tints:** Source figure box fills/borders are NOT copied into the library's template.
- **Zero underlined headings:** Headings use the run’s typographic hierarchy (the run’s Japanese-capable `font`, 11.5 pt bold) with generous spacing and no decorative underlines.

## 3. Prohibitions & Legibility Gate (Conditions 1 to 5, framework-sheet legibility)

- No `Purpose` row on the delivered sheet (`Purpose` stays working-record umbrella only). [Superseded in part by template v1.4, Section T5, 2026-12-29: an optional `Purpose` row is allowed only when Vision, Mission and Value do not make the reason for existing clear.]
- No arrows, no box numbers, no question-style labels, no parenthetical glosses, and no separate `「もうかっても、しないこと」` box.
- `taigi.role` is required on every filled run (template v1.2, unchanged in template v1.3).
- No disclaimer marks (`未確認`, `未判定`, `（案）`, `（仮説）`, `実際`, `設計`, `Not assessed`) or placeholders.
- Type never shrinks to fit (body 9.2 to 9.5 pt, sub-labels 8.5 pt, headings 11.5 pt bold, credit 7.0 pt; all strictly above the A4 minimum type sizes for framework sheets: fields >= 8.5 pt, sub-labels >= 7.0 pt, footer >= 6.5 pt). Overflow refuses rendering and lists every fault.

## 4. Template v1.4: Optional Purpose Row (Section T5, 2026-12-29)

- **Objective:** the delivered sheet states why the brand exists. Vision, Mission and Value usually do this together, so the default sheet stays the four rows Vision, Mission, Value, Role. When they do not make the reason for existing clear, one Purpose sentence is added as the first row of `大義`. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 99-101, where the Purpose line is described as a one-sentence statement of the reason for existing that may be left out when Vision, Mission and Value are already clear.
- **Role unchanged:** Role is always rendered and required on every filled run, including runs that show Purpose.
- **Data fields:** `taigi.purpose` (drawn) and `taigi.purpose_shown_because` (not drawn; the working-record reason). Both or neither. A Purpose that repeats Vision, Mission or Value word for word is refused, because it adds nothing those rows do not already say.
- **Layout:** with Purpose, the rows are Purpose, Vision, Mission, Value, Role, with the row step reduced from 17 to 14 units and the first baseline moved up by 4 units. Type stays 9.5 pt. Without Purpose the layout is pixel-identical to template v1.3. Overflow still refuses rendering.
- **Mechanical backstop:** `template/render_sheet.py` checks the Purpose fields before the browser starts, and the template repeats the check.
- **Template SHA-256 (v1.4):** `50ea21b3b0ecae4d27543cef9b8576e3ccbc2d71f1915afdcb86c666a2df962a`.

## 5. Template v1.5: Design Pass to Design Standards v1.2.2 (2026-12-29)

Design only. Words, fields, the 1-3-4 structure, row heights, order, the refusal rules and the credit line are those of v1.4. Where this section and Section 2 differ on the look, this section applies.

- **Rules instead of boxes:** the 大義 tier stands under one 2.4 pt `accent` rule across the full width (no frame, no fill). Each of the seven columns stands under one 0.75 pt `ink` rule (no frame).
- **Columns:** 18 pt between columns (10 pt between tiers). Text starts on the column edge and shares it with the title and the credit line. Every field holds at least as many characters as in v1.4.
- **Type:** one heavy level, the title (18 pt bold). The 大義 heading and box headings are 13 pt, medium (Regular where no medium weight is installed). Row names and sub-labels are regular `secondary_label` (ink on the blank sheet, where prompts use the secondary label color). Field text stays 9.5 and 9.2 pt.
- **Colour:** `ink`, `accent` (the 大義 rule and heading only), `secondary_label`, `bg`.
- **Template SHA-256 (v1.5):** `52f32038e60dacbc428d43488ad44ca8e72911da92c5dd48a09e5b01cc7501f7`.

## 6. Template v1.7 (2026-12-30)

Set the optional `theme` metadata following the [theme rules](../../templates/theme.md). Explain each color, font and style using the brand objective and strategy, client identity or user input. Show the reason outside the sheet. Use neutral grayscale and device type where unsupported. Never inherit slide colors in logos. Shape, content fields, order, checks and credit are unchanged. This supersedes all earlier appearance defaults.

Previous template v1.6 (2026-12-30), SHA-256 `9836cc0c256e2338edaf5fe0b208a9dc26693aff7995ea5c89208262a9d396b1`, accepted brand ink and accent. The current version also takes the ground, structural colors, type and visible reason per run.
