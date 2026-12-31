# Perception Flow sheet: locked template specification v1.8

Template v1.8 (skill v0.3.7, 2026-12-30, runtime theme): see Section 9. Current template file: `template/perception-flow-sheet.html`, SHA-256 `5251b79190f26549223be2bc1ef9e5a69cdae787c3bf5f0ff25f11e6301f062f`. The v1.5 lines below are kept as history.

For Perception Flow® Model （パーセプションフロー・モデル), skill v0.3.0. Date: 2026-12-29.
Template v1.5 (skill v0.3.0, 2026-12-29): **verified against the official Perception Flow Model v5.0 template** in 『The Art of Branding : beyond Marketing ブランディングの文法』 (chart 4-1, book pp. 166-167, 177-178; see [references/sources.md](references/sources.md)). Closed the pending verification note. Confirmed: 8 states (`現状 -> 課題認知 -> 興味 -> 購入 -> 第一印象 -> 使用体験 -> 愛着 -> 発信`), 7 stimuli (`①` to `⑦`) plus the terminal advocacy feedback loop (`h -> ①-⑦へ`), the `paid` / `owned` / `earned` / `その他` media grid, and the frame fields (`ブランド名 (ID/ver.)`, `キャンペーン名 (期間)`, `戦略`, plus the top-right box `目的`, `エリア`, `ターゲット人口`, `ラーニング目的`). Updated the locked sheet's 8 state labels from the superseded 2021 names (`認知/試用/満足/再購入`) to v5.0 (`課題認知/第一印象/使用体験/愛着`) and updated the footer source credit while preserving the 59-field schema and A4 landscape layout.
Template v1.4 (skill v0.2.9, 2026-12-27, AQ2): removed the 発信の中身 band (dropping its 8 fields: 67 -> 59 fields), the band footnote, and the top-left colour key from the delivered sheet; freed vertical space given to the 8 state rows (height 50.0 pt, gap 4 pt), 7 stimulus rows, and type (body 9.0 pt, KPI 8.5 pt, sub-labels 7.4 pt, credit 6.8 pt). The eight State 8 advocacy items stay in the F3 working record. Template v1.2 (skill v0.2.8, SHA-256 `0d02b251d5f4d062a785b025bc469c54042fdc5f3d6bad9798bf60c394e122e3`) is kept unchanged beside it.
Template v1.2 (skill v0.2.8, 2026-12-27): foreground updated under the former palette ruling (superseded). Template v1.1 (skill v0.2.7, SHA-256 `d8dbb84752c4e7e3b2cecb08eadf2b8de6c7fd22fe064d7f939942dd4c53da79`) is kept unchanged beside it.
Template v1.1 (skill v0.2.7, 2026-12-27): the 実際／設計／未確認 mark system and its top-left legend are removed from the sheet. The delivered sheet carries finished values only. Template v1.0 (skill v0.2.6, SHA-256 `0c32a261b5cdd149b32b53bd90dfe5dbefe18aa3f8c74ae3b3c3387c4e7b715f`) is kept unchanged beside it.
Author of the framework: 音部大輔 (Daisuke Otobe), Coup Marketing Company.
Template file: `template/perception-flow-sheet.html`, SHA-256 `5e0d34da37ea621f76c341ceb71f103cafa90a6b42c1f261a138f46b6f5f97a2` (template v1.5, skill v0.3.0).

This page describes the template. It does not replace it. A sheet is drawn by the file, never from this description.
Section T and its parts (T4, T5, T8), named below as parts of SKILL.md, are in [references/rules.md](references/rules.md).

## 1. The page

A4 landscape, 842 x 595 pt, saved as a PNG of 3508 x 2480 pixels (300 dpi). Use `bg` for the ground. One page, always.

| Part | Place (x, y, width, height in pt) | What stands there |
| --- | --- | --- |
| Head, left | 28, 20, 250, 95 | name of the model and date. No legend of marks (removed v1.1) and no colour key (removed v1.3, AQ2) |
| 枠外 block, top right | 346, 18, 468, 90.5 | heading bar (10.5 pt, 7.0 pt bold) and eight fields (four 20.0 pt rows per column; values 8.5 pt, sub-labels 7.0 pt, A4 floor) |
| Column heads | y 117 to 126 | 状態, 行動, パーセプション（認識）, 知覚刺激, KPI（確認指標）, メディア／媒体 |
| Eight state rows | from y 128, each 51.25 high, 4 apart | one row for each state |
| Seven stimulus rows | half a row lower, same height | ① stands between rows 1 and 2, ⑦ between rows 7 and 8 |
| Foot | y 581 | credit line only (発信の中身 band and its footnote removed in template v1.4, AQ2) |

| Column | x | Width | Look |
| --- | --- | --- | --- |
| 状態 | 28 | 74 | soft fill, bold name in `ink`, no number |
| 行動 | 106 | 108 | thin `rule` frame, number 1. to 8. |
| パーセプション（認識） | 218 | 168 | `ink` frame 1.5 pt, letter (a). to (h). and the perception. No mark (removed in template v1.1) |
| the step | 390 | 44 | `ink` arrow down from one perception to the next, letters (a)→(b), `accent` arrow in from the stimulus |
| 知覚刺激 | 438 | 158 | `accent` frame 1.5 pt, `accent` numeral ① to ⑦ |
| KPI（確認指標） | 600 | 132 | `soft_fill`, numeral (i). to (vii)., then 分母 and 期間 in small type |
| メディア／媒体 | 736 | 78 | `soft_fill` |

The 枠外 block, left column from the top: ブランド名（ID／版）, キャンペーン名（期間）, 戦略, 地域. Right column: 目的, 目的（人数、回数などの単位で）, 対象となる人たち, 学習の目的.
The 発信の中身 band was removed from the delivered sheet in template v1.3 (AQ2); all eight State 8 advocacy items remain required in the F3 working record.

## 2. Colour

| Use | Value |
| --- | --- |
| Text, state boxes, perception frames, 枠外 frame | `ink` |
| The stimuli, and nothing else | `accent` |
| Ground | `bg` |
| Thin frames and rules / soft ground / small printed names | `rule` / `soft_fill` / `secondary_label` |

The accent marks only what the brand does to move the person on. Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.

## 3. Type

Set `font` per run and verify Japanese glyphs. Field text 9.0 pt (A4 minimum 8.5 pt); KPI 8.5 pt (minimum 8.0 pt); 分母 and 期間 7.4 pt (minimum 7.0 pt); printed names 6.8 to 7.4 pt; foot 6.8 pt (minimum 6.5 pt); title 15.5 pt. Bold only for the title, column heads, state names, numerals and marks. The type never shrinks to fit.

## 4. Fields

59 places on the page (8 frame + 16 state + 35 stimulus), all of them filled. The data shape, what goes into each field and its length stand in Section T4 of SKILL.md. Sources of each group:

| Group | Where it comes from |
| --- | --- |
| 枠外 fields, state names, numbering, seven stimuli between eight states | F3 and the Elements list of the skill （B1, §2-2 and 図表2-6) |
| 枠外 at the top right, over the states | the build order for this template |
| 発信の中身 | Removed from the delivered sheet in template v1.3 (AQ2); retained in the F3 working record under the State 8 advocacy contract |
| 実際／設計／未確認 | not on the sheet from template v1.1. In template v1.0 this came from the state-record pattern of the skill: actual and design kept apart, unknown said openly. That pattern still governs the working record only |
| Left out of the page, kept in the F3 record | evidence and owner of each state, owner and method of each stimulus KPI, targets, reversal, claim trail |

## 5. What the template refuses

It draws nothing and saves nothing, and lists every fault, when: a field is missing, empty or still a placeholder; a field is unknown that decides the plan (brand, purpose, objective, target); there are not exactly 8 states and 7 stimuli; a content field is given that does not exist on the page; a value carries a disclaimer mark (未確認, 未判定, （案）, （仮説）, a 設計 or 実際 label, or Not assessed); a state is given a `mark` field (the field no longer exists on the sheet); a stimulus is only the name of its channel; the date is not YYYY-MM-DD; a text does not fit its place.

What it cannot see, and a reader must: whether the sheet says the same as the records, whether a perception is something the person would really think, whether a number is true. That is check 5 of Section T5.

## 6. What the sources do not fix

These are choices of this project. None of them is presented as the book's: page size; order of the KPI and media columns; the half-row offset as a measure; the place of each field inside the 枠外 block; colours; type; the marks (on the sheet in template v1.0 only; removed from the sheet in template v1.1); the band and its place; the prompts on the empty sheet; English names of the fields.

## 7. Changing it

A change is a new template version, a new SHA-256 here and in Section T8 of SKILL.md, and a new skill version. The empty sheets and the example are drawn again in the same step. The old version is kept.

## 8. Finished values only (template v1.1, skill v0.2.7, 27 December 2026)

The delivered sheet is a finished sheet. It states finished values and never the state of the maker's knowledge.

- No 実際／設計／未確認 label stands in any perception cell, and the legend that explained those marks is gone from the top left. In template v1.3 (AQ2), the colour key, the 発信の中身 band, and its footnote are also removed from the delivered sheet.
- No 未確認, 設計 or 実際 label, （案）, （仮説）, 未判定, or Not assessed stands anywhere on the sheet, in any cell, header or footnote.
- Where a run does not know a value, the sheet is not stamped with that fact. The run establishes the value from the work itself, or the field carries the plan's actual working value (a period is a period, an owner is an owner), with no mark after it. If a value genuinely cannot be set, the template draws nothing, and the run stops and reports the gap in its working record. It does not ship a sheet marked 未確認.
- The marks may live in the run's internal working record (the F3 records). They never reach the delivered sheet.
- The template refuses a data file that carries any of these marks, or a `mark` field, and saves no picture while one stands.

## 8. Template v1.6: design pass to design standards v1.2.2 (2026-12-29)

Design only. Words, the 59 fields, rows, columns, arrows, order, refusal rules and the credit line are those of v1.5. Where this section differs from Sections 1 to 3 on the look, this section applies.

- State names stand on `soft_fill` in ink, replacing the solid blocks.
- The 枠外 block has a 1.5 pt ink rule on top and a 0.75 pt ink rule below, with no frame and no solid bar. It is 92.5 pt high (was 90.5) and its rows start 2 pt lower.
- KPI and media cells stand on 0.75 pt lines in `rule` instead of filled boxes. Their text starts on the column edge and every field holds at least as many characters as before.
- Perception frames are 1 pt ink (was 1.5), stimulus frames 1.25 pt in `accent` (was 1.5), arrows 1 pt.
- Bold: the title (18 pt), the 枠外 label and the emphasized stimulus numerals. State names, column heads, (a) to (h), 1. to 8. and (i) to (vii) are regular.
- Template SHA-256 (v1.6): `62dd6d74e0b8c82933f1097dc3fe367a01c9abdf0dd80a888922d2b300eec32c`.

## 9. Template v1.8 (2026-12-30)

Set the optional `theme` metadata following the [theme rules](../../templates/theme.md). Explain each color, font and style using the brand objective and strategy, client identity or user input. Show the reason outside the sheet. Use neutral grayscale and device type where unsupported. Never inherit slide colors in logos. Shape, content fields, order, checks and credit are unchanged. This supersedes all earlier appearance defaults.

Previous template v1.7 (2026-12-30), SHA-256 `9a846c7f6c96aaed44c05643fc1b15dd0c610cc54d450ed47616a2d29bfb06cd`, accepted brand ink and accent. The current version also takes the ground, structural colors, type and visible reason per run.
