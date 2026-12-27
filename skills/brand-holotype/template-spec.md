# Brand Holotype Locked Sheet Specification (Template v1.1, Skill v1.20.0)

**Status:** LOCKED (Owner correction 2026-12-27 20:22 JST: original figure `brand-holotype-original-template.jpg`, Drive ID `1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`, governs structure and content only; AID template design governs visual design).
**Template file:** `template/brand-holotype-sheet.html`
**Template SHA-256:** `b327e5f36daab9f9933a93bd2a510e7984ec44902f2b507ae059c7a5c5097e6e`
**Canvas:** A4 landscape `3508 x 2480` px (`842 x 595` pt @ 300 DPI), deterministic HTML-to-PNG via `template/render_sheet.py` (AQ8e).

## 1. Structure & Content (Faithful to Original Figure)

| Tier | Box | Bare Heading | Sub-labels / Contents |
| --- | --- | --- | --- |
| Top (full width) | Tier 1 (y 38, h 126) | `大義` | `Vision`, `Mission`, `Value` (singular), `Role` (portfolio only; omitted when empty). **NO `Purpose` row on delivered sheet.** |
| Middle (3 equal cols) | Col 1 (y 174, h 188) | `市場・競合` | `製品カテゴリー市場`, `ベネフィット市場` |
| Middle (3 equal cols) | Col 2 (y 174, h 188) | `ターゲット消費者` | `ブランド・ターゲット`, `プロモーション・ターゲット` |
| Middle (3 equal cols) | Col 3 (y 174, h 188) | `ベネフィット` | Consumer-subject benefit text |
| Bottom (4 equal cols) | Col 1 (y 372, h 188) | `エクイティ` | Brand-subject long-term exclusive meaning |
| Bottom (4 equal cols) | Col 2 (y 372, h 188) | `パーソナリティ` | Brand personification |
| Bottom (4 equal cols) | Col 3 (y 372, h 188) | `アイコン` | Perceptible symbols, colours, design |
| Bottom (4 equal cols) | Col 4 (y 372, h 188) | `機能・性能` | Physical/performance requirements (verbatim `機能・性能`, eighth / bottom-right as in the original figure) |

## 2. Visual Design (AID Template Design, Owner Ruling 2026-12-27 20:22 JST)

- **Palette (AQ1 + AQ8c only):** `#111111` (foreground), `#C62128` (brand accent: 2.8 pt top rule and `大義` heading on Tier 1), `#FFFFFF` (ground and Tier 2/3 cards), `#F2F2F2` (Tier 1 `大義` soft structural fill), `#BDBDBD` (Tier 2/3 1.0 pt card frames, never text), `#666666` (sub-labels, subtitle, credit line, blank prompts).
- **Zero author per-box colour tints:** Author green, yellow, pink, orange, and blue box fills/borders are NOT copied into AID's template.
- **Zero underlined headings:** Headings use clean AID typographic hierarchy (`Noto Sans JP`, 11.5 pt bold) with generous spacing and no decorative underlines.

## 3. Prohibitions & Legibility Gate (Conditions 1 to 5, AQ8d)

- No `Purpose` row on the delivered sheet (`Purpose` stays working-record umbrella only).
- No arrows, no box numbers, no question-style labels, no parenthetical glosses, and no separate `「もうかっても、しないこと」` box.
- No disclaimer marks (`未確認`, `未判定`, `（案）`, `（仮説）`, `実際`, `設計`, `Not assessed`) or placeholders.
- Type never shrinks to fit (body 9.2 to 9.5 pt, sub-labels 8.5 pt, headings 11.5 pt bold, credit 7.0 pt; all strictly above AQ8d A4 minimums: fields >= 8.5 pt, sub-labels >= 7.0 pt, footer >= 6.5 pt). Overflow refuses rendering and lists every fault.
