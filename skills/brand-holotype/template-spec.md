# Brand Holotype sheet: locked template specification v1.0 (AQ4 Settled)

For FW-BR-001 Brand Holotype（ブランドホロタイプ）, skill v1.19.0. Date: 2026-12-27.
Status: **SETTLED LOCKED TEMPLATE v1.0** (AQ4 provisional status lifted 2026-12-27 against owner-supplied original figure `brand-holotype-original-template.jpg`, Drive ID `1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`).
Author of the framework: 音部大輔 (Daisuke Otobe), Coup Marketing Company, 『The Art of Marketing マーケティングの技法』（宣伝会議、2021年）.
Template file: `template/brand-holotype-sheet.html`, SHA-256 `0e69c0002bb60836a8ca55cf57213600b510a4d094fa38437f9af3a8cacf5d01`.

This specification describes the locked template. A sheet is always drawn by the template file via `template/render_sheet.py`, never from prose description.

## 1. Page & 3-Tier Geometry

A4 landscape, 842 x 595 pt, exported as a PNG of 3508 x 2480 pixels (300 dpi). White ground (`#FFFFFF`). One page, always.

| Tier | Box(es) | Exact Underlined Heading | Fill | Border | Contents |
| --- | --- | --- | --- | --- | --- |
| Top (full width) | 1 box (y 34, h 128) | `大義：` | `#F7F7F7` | `#777777` | `Vision`, `Mission`, `Value` (singular), `Role` (portfolio only). **No `Purpose` row** (`Purpose` stays working-record umbrella only). |
| Middle (3 equal cols) | Col 1 (y 171, h 190) | `市場・競合：` | `#EBF2E0` | `#A3AF7F` | `製品カテゴリー市場：` and `ベネフィット市場：` |
| Middle (3 equal cols) | Col 2 (y 171, h 190) | `ターゲット消費者：` | `#FFF1CE` | `#DFC056` | `ブランド・ターゲット：` and `プロモーション・ターゲット：` |
| Middle (3 equal cols) | Col 3 (y 171, h 190) | `ベネフィット：` | `#F9E6E2` | `#7A1B1F` | Consumer-subject benefit text |
| Bottom (4 equal cols) | Col 1 (y 370, h 190) | `エクイティ：` | `#FEEBDA` | `#D4A06E` | Brand-subject long-term exclusive meaning |
| Bottom (4 equal cols) | Col 2 (y 370, h 190) | `パーソナリティ：` | `#DCE6F2` | `#485063` | Brand personification |
| Bottom (4 equal cols) | Col 3 (y 370, h 190) | `アイコン：` | `#DCE6F2` | `#485063` | Perceptible symbols, colours, design |
| Bottom (4 equal cols) | Col 4 (y 370, h 190) | `機能・性能：` | `#DCE6F2` | `#485063` | Physical/performance requirements (verbatim `機能・性能`, eighth / bottom-right as in the original figure) |

## 2. Author Meaning Colours (AQ8c Preserved)

The five semantic box tints (`#F7F7F7`, `#EBF2E0`, `#FFF1CE`, `#F9E6E2`, `#FEEBDA`, `#DCE6F2`) and their paired borders are sampled directly from the original figure `brand-holotype-original-template.jpg` (`1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`). Per AQ8c, where the author's colours carry meaning, those colours stay and are NOT overridden by AID's structural greys or single accent tint.

## 3. Prohibitions (Conditions 1 to 5)

- No `Purpose` row on the delivered sheet (`Purpose` stays working-record umbrella only).
- No arrows, no box numbers, no question-style labels, no parenthetical glosses, and no separate `「もうかっても、しないこと」` box.
- No disclaimer marks (`未確認`, `未判定`, `（案）`, `（仮説）`, `実際`, `設計`, `Not assessed`) or placeholders.
- Type never shrinks to fit (body 9.2 to 9.5 pt, headings 12.5 pt bold underlined, credit 7.0 pt; all above AQ8d A4 minimums). Overflow refuses rendering and lists every fault.
