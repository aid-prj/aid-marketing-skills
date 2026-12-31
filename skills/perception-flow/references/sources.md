# Sources for perception-flow

## Primary canonical source (Perception Flow Model v5.0)

- **Author:** 音部 大輔 (Daisuke Otobe), Coup Marketing Company
- **Title:** 『The Art of Branding : beyond Marketing ブランディングの文法 意味と市場の創造』
- **Publisher:** 株式会社宣伝会議 (Sendenkaigi)
- **Publication date:** First printing 2026-12-27 (on-sale 2026-12-25)
- **ISBN-13:** 978-4-88335-674-4

All page citations written as `(book p. N)` or `(book pp. N-M)` in this skill refer to numbered book pages in the primary canonical source above, verified against page images and transcripts with page-offset checks applied (including pp. 279, 280, 284, and 285). Concepts are paraphrased in our own words; no figures, tables, or extended passages are reproduced.

### Key page map used by this skill

- Official Perception Flow Model v5.0 sheet structure and eight canonical states: book pp. 166-167 (chart 4-1), pp. 177-178.
- Elevator Model versus Funnel Model and target exclusion: book pp. 172-174 (chart 4-3).
- Spontaneous perception change and three reasons the model works: book pp. 175-176, 182-186 (chart 4-6).
- Perception Flow Model versus Customer Journey Map: book pp. 187-194.
- Two blueprints of brand management (Brand Holotype Model and Perception Flow Model): book p. 195.
- Competitive wargaming workshop: book pp. 223-228 (chart 5-1; see `competitive-perception-flow-wargame`).
- Three mechanisms of emotional satisfaction: book pp. 235-240 (chart 6-1; see `satisfaction-and-expectation-design`).
- Five-step build procedure, including Step 2 anchor states first and Step 3 logical bridge states second: book pp. 246-288.
- Switching costs at Transition 6 (Usage experience to Attachment): book pp. 277-278.
- Four advocacy ("gossip") criteria at Transition 7 (Attachment to Advocacy): book p. 279.
- Step 4 five-item stimulus diagnostic checklist: book p. 280.
- Read-aloud flow verification order (`a -> 1 -> ① -> b -> 2 -> ② ... -> h -> 8`), three KPI types, and objective roll-up: book pp. 283-284.
- Stage KPI examples and "do not build a plane that does not fly" diagnostic check: book pp. 285-288.
- Fifty-touchpoint media catalog (including AI advice) and "symphony, not unison" principle: book pp. 297-298 (chart 6-3).
- Three-stage verification loop (pre-launch, in-flight, post-launch): book pp. 307-321 (see `perception-flow-three-stage-verification`).

## Superseded prior edition (historical traceability only)

- **Author:** 音部 大輔 (Daisuke Otobe), Coup Marketing Company
- **Title:** 『The Art of Marketing マーケティングの技法』
- **Publisher:** 株式会社宣伝会議 (Sendenkaigi), 2021
- **Note:** Prior editions of this skill (up to v0.2.32) used the 2021 eight-state labels (現状, 認知, 興味, 購入, 試用, 満足, 再購入, 発信). Starting in v0.3.0, this skill uses the updated Perception Flow Model v5.0 labels (現状, 課題認知, 興味, 購入, 第一印象, 使用体験, 愛着, 発信) from the 2026 primary source (book pp. 166-167, 177-178).

## Page-cite verification

Verified on 2026-12-29. This record lists every page citation in `skills/perception-flow/**` added or changed on this branch, plus one test comment. Total: 113 citations, 45 correct and 68 fixed. Paths are relative to `skills/perception-flow/`, except tests/test_perception_flow_v03_0.py, which is relative to the repository root. Line numbers refer to commit `669f9a75`, the version audited.

Sources:

- Page images of the primary canonical source. For numbered body pages, printed page = image file number minus 2 (for example, `page-286.png` shows printed p. 284). Chapter opening pages and the chart 4-1 spread (pp. 166-167) carry no printed folio; their numbers follow their position between numbered pages.
- `CITATION_CHECK.md` (2026-12-29), used as a cross-check for every book citation on this branch. The printed folio and the content shown on the page image take precedence.
- The page images, `CITATION_CHECK.md` and its C-numbers are working records that are not in this repository. Check a cite against the printed page of the primary canonical source.

Conflict: `CITATION_CHECK.md` C149 places the three reasons the model works on pp. 182-187. A second reading of the images showed that this discussion ends on p. 186; p. 187 begins the Customer Journey Map comparison. The corrected citation ends at p. 186.

| No. | Location | Topic | Original cite | Confirmed printed page | Result | Cross-check | Date |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `SKILL.md:26` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 2 | `SKILL.md:26` | Target exclusion | pp. 172-175 | p. 174 | fixed | C147 | 2026-12-29 |
| 3 | `SKILL.md:71` | Perception Flow Model v5.0 framework overview | pp. 166-298 | pp. 166-298 | correct | C144, C145, C188 | 2026-12-29 |
| 4 | `SKILL.md:72` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 5 | `SKILL.md:73` | Target exclusion | pp. 172-175 | p. 174 | fixed | C147 | 2026-12-29 |
| 6 | `SKILL.md:73` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 7 | `SKILL.md:73` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 8 | `SKILL.md:74` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 9 | `SKILL.md:74` | KPI types, objective roll-up and plane check | pp. 284-289 | pp. 284-288 | fixed | C176, C179, C180 | 2026-12-29 |
| 10 | `SKILL.md:74` | Media catalog and symphony principle | p. 298 | pp. 297-298 | fixed | C189, C191 | 2026-12-29 |
| 11 | `references/HISTORY.md:5` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 12 | `references/HISTORY.md:5` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 13 | `references/HISTORY.md:5` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 14 | `references/HISTORY.md:5` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 15 | `references/HISTORY.md:7` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 16 | `references/HISTORY.md:8` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 17 | `references/HISTORY.md:9` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 18 | `references/HISTORY.md:10` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 19 | `references/HISTORY.md:11` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 20 | `references/HISTORY.md:11` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 21 | `references/HISTORY.md:12` | KPI types, objective roll-up and plane check | pp. 284-289 | pp. 284-288 | fixed | C176, C179, C180 | 2026-12-29 |
| 22 | `references/HISTORY.md:13` | Switching costs and advocacy criteria | pp. 278-279 | pp. 277-279 | fixed | C174, C175 | 2026-12-29 |
| 23 | `references/HISTORY.md:14` | Media catalog and symphony principle | p. 298 | pp. 297-298 | fixed | C189, C191 | 2026-12-29 |
| 24 | `references/background.md:7` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 25 | `references/background.md:7` | Model variants and adaptable state names | p. 175 | p. 177 | fixed; citation removed in review follow-up | None | 2026-12-29 |
| 26 | `references/background.md:9` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 27 | `references/background.md:12` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 28 | `references/background.md:13` | Starting from interest in the Current State | pp. 165-172 | pp. 169-170 | fixed | C146 | 2026-12-29 |
| 29 | `references/background.md:14` | Attachment, First Impression and Usage Experience | pp. 165-172 | pp. 170-172 | fixed | C146 | 2026-12-29 |
| 30 | `references/background.md:15` | Target exclusion | pp. 172-175 | p. 174 | fixed | C147 | 2026-12-29 |
| 31 | `references/background.md:16` | Three mechanisms of emotional satisfaction | pp. 235-241 | pp. 235-240 | fixed | C164 | 2026-12-29 |
| 32 | `references/rules.md:9` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 33 | `references/rules.md:263` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 34 | `references/rules.md:293` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 35 | `references/rules.md:414` | Perception Flow Model v5.0 framework overview | pp. 166-298 | pp. 166-298 | correct | C144, C145, C188 | 2026-12-29 |
| 36 | `references/rules.md:418` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 37 | `references/rules.md:423` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 38 | `references/rules.md:426` | Three mechanisms of emotional satisfaction | pp. 235-241 | pp. 235-240 | fixed | C164 | 2026-12-29 |
| 39 | `references/rules.md:428` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 40 | `references/rules.md:430` | Step 2 anchor states | pp. 251-260 | pp. 251-260 | correct | C171 | 2026-12-29 |
| 41 | `references/rules.md:431` | Step 3 bridge states | pp. 261-269 | pp. 261-269 | correct | C172 | 2026-12-29 |
| 42 | `references/rules.md:433` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 43 | `references/rules.md:442` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 44 | `references/rules.md:444` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 45 | `references/rules.md:446` | KPI types, objective roll-up and plane check | pp. 284-289 | pp. 284-288 | fixed | C176, C179, C180 | 2026-12-29 |
| 46 | `references/rules.md:448` | KPI types | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 47 | `references/rules.md:452` | Objective roll-up | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 48 | `references/rules.md:453` | Plane check | pp. 288-289 | pp. 287-288 | fixed | C180, C206 | 2026-12-29 |
| 49 | `references/rules.md:453` | Competitive wargaming | pp. 223-229 | pp. 223-228 | fixed | C160 | 2026-12-29 |
| 50 | `references/rules.md:453` | Three-stage verification loop | pp. 307-321 | pp. 307-321 | correct | C194 | 2026-12-29 |
| 51 | `references/rules.md:455` | Media catalog and symphony principle | p. 298 | pp. 297-298 | fixed | C189, C191 | 2026-12-29 |
| 52 | `references/rules.md:457` | Fifty-touchpoint media catalog | p. 298 | p. 298 | correct | C191 | 2026-12-29 |
| 53 | `references/rules.md:462` | Symphony, not unison | p. 298 | pp. 297-298 | fixed | C189 | 2026-12-29 |
| 54 | `references/sources.md:11` | Examples of pages checked for image offset | pp. 279, 280, 284, and 285 | pp. 279, 280, 284, and 285 | correct | None | 2026-12-29 |
| 55 | `references/sources.md:15` | Official sheet, chart 4-1 | pp. 166-167 | pp. 166-167 | correct | C145 | 2026-12-29 |
| 56 | `references/sources.md:15` | Structure and eight canonical states | pp. 174-175 | pp. 177-178 | fixed | C029 | 2026-12-29 |
| 57 | `references/sources.md:16` | Elevator Model and target exclusion | pp. 172-175 | pp. 172-174 | fixed | C147 | 2026-12-29 |
| 58 | `references/sources.md:17` | Spontaneous perception change and three reasons the model works | pp. 178-180, 182-187 | pp. 175-176, 182-186 | fixed | C148, C149 (conflict) | 2026-12-29 |
| 59 | `references/sources.md:18` | Customer Journey Map comparison | pp. 187-194 | pp. 187-194 | correct | C150 | 2026-12-29 |
| 60 | `references/sources.md:19` | Two blueprints of brand management | p. 195 | p. 195 | correct | C151 | 2026-12-29 |
| 61 | `references/sources.md:20` | Competitive wargaming | pp. 223-229 | pp. 223-228 | fixed | C160 | 2026-12-29 |
| 62 | `references/sources.md:21` | Three mechanisms of emotional satisfaction | pp. 235-241 | pp. 235-240 | fixed | C164 | 2026-12-29 |
| 63 | `references/sources.md:22` | Five-step build procedure | pp. 246-269 | pp. 246-288 | fixed | C169 | 2026-12-29 |
| 64 | `references/sources.md:23` | Transition 6 and switching costs | p. 278 | pp. 277-278 | fixed | C174 | 2026-12-29 |
| 65 | `references/sources.md:24` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 66 | `references/sources.md:25` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 67 | `references/sources.md:26` | Read-aloud order, KPI types and objective roll-up | pp. 284-285 | pp. 283-284 | fixed | C178, C179 | 2026-12-29 |
| 68 | `references/sources.md:27` | Stage KPI examples and plane check | pp. 285-289 | pp. 285-288 | fixed | C176, C180 | 2026-12-29 |
| 69 | `references/sources.md:28` | Media catalog and symphony principle | p. 298 | pp. 297-298 | fixed | C189, C191 | 2026-12-29 |
| 70 | `references/sources.md:29` | Three-stage verification loop | pp. 307-321 | pp. 307-321 | correct | C194 | 2026-12-29 |
| 71 | `references/sources.md:36` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 72 | `references/writing-stimuli.md:392` | Stimulus and read-aloud rules | pp. 278-284 | pp. 277-284 | fixed | C174, C175, C178 | 2026-12-29 |
| 73 | `references/writing-stimuli.md:396` | Transition 6 and switching costs | p. 278 | pp. 277-278 | fixed | C174 | 2026-12-29 |
| 74 | `references/writing-stimuli.md:398` | Transition 6 and switching costs | p. 278 | pp. 277-278 | fixed | C174 | 2026-12-29 |
| 75 | `references/writing-stimuli.md:400` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 76 | `references/writing-stimuli.md:402` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 77 | `references/writing-stimuli.md:408` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 78 | `references/writing-stimuli.md:410` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 79 | `references/writing-stimuli.md:412` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 80 | `references/writing-stimuli.md:414` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 81 | `scripts/check_stimulus_read_aloud.py:3357` | Perception Flow Model v5.0 framework overview | pp. 166-298 | pp. 166-298 | correct | C144, C145, C188 | 2026-12-29 |
| 82 | `scripts/check_stimulus_read_aloud.py:3441` | Perception Flow Model v5.0 framework overview | pp. 166-298 | pp. 166-298 | correct | C144, C145, C188 | 2026-12-29 |
| 83 | `scripts/check_stimulus_read_aloud.py:3445` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 84 | `scripts/check_stimulus_read_aloud.py:3452` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 85 | `scripts/check_stimulus_read_aloud.py:3458` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 86 | `scripts/check_stimulus_read_aloud.py:3467` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 87 | `scripts/check_stimulus_read_aloud.py:3470` | Target exclusion | pp. 172-175 | p. 174 | fixed | C147 | 2026-12-29 |
| 88 | `scripts/check_stimulus_read_aloud.py:3481` | Target exclusion | pp. 172-175 | p. 174 | fixed | C147 | 2026-12-29 |
| 89 | `scripts/check_stimulus_read_aloud.py:3484` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 90 | `scripts/check_stimulus_read_aloud.py:3489` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 91 | `scripts/check_stimulus_read_aloud.py:3501` | Two-pass build order | pp. 251-269 | pp. 251-269 | correct | C171, C172 | 2026-12-29 |
| 92 | `scripts/check_stimulus_read_aloud.py:3504` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 93 | `scripts/check_stimulus_read_aloud.py:3508` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 94 | `scripts/check_stimulus_read_aloud.py:3513` | Step 4 five-item checklist | p. 280 | p. 280 | correct | C205 | 2026-12-29 |
| 95 | `scripts/check_stimulus_read_aloud.py:3518` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 96 | `scripts/check_stimulus_read_aloud.py:3524` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 97 | `scripts/check_stimulus_read_aloud.py:3533` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 98 | `scripts/check_stimulus_read_aloud.py:3533` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
| 99 | `scripts/check_stimulus_read_aloud.py:3536` | KPI types, objective roll-up and plane check | pp. 284-289 | pp. 284-288 | fixed | C176, C179, C180 | 2026-12-29 |
| 100 | `scripts/check_stimulus_read_aloud.py:3545` | KPI types | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 101 | `scripts/check_stimulus_read_aloud.py:3551` | KPI types | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 102 | `scripts/check_stimulus_read_aloud.py:3555` | KPI types | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 103 | `scripts/check_stimulus_read_aloud.py:3566` | Objective roll-up | p. 284 | p. 284 | correct | C179 | 2026-12-29 |
| 104 | `scripts/check_stimulus_read_aloud.py:3574` | Plane check | pp. 288-289 | pp. 287-288 | fixed | C180, C206 | 2026-12-29 |
| 105 | `scripts/check_stimulus_read_aloud.py:3580` | Plane check | pp. 288-289 | pp. 287-288 | fixed | C180, C206 | 2026-12-29 |
| 106 | `scripts/check_stimulus_read_aloud.py:3585` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 107 | `scripts/check_stimulus_read_aloud.py:3590` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 108 | `scripts/check_stimulus_read_aloud.py:3596` | Four advocacy criteria | p. 279 | p. 279 | correct | C175 | 2026-12-29 |
| 109 | `template-spec.md:4` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 110 | `template/perception-flow-sheet.html:8` | Structure and eight canonical states | pp. 166-167, 174-175 | pp. 166-167, 177-178 | fixed | C145 | 2026-12-29 |
| 111 | `template/perception-flow-sheet.html:17` | Official sheet, chart 4-1 | pp. 166-167 | pp. 166-167 | correct | C145 | 2026-12-29 |
| 112 | `template/perception-flow-sheet.html:24` | Official sheet, chart 4-1 | pp. 166-167 | pp. 166-167 | correct | C145 | 2026-12-29 |
| 113 | `tests/test_perception_flow_v03_0.py:97` | Read-aloud flow order | p. 284 | pp. 283-284 | fixed | C178 | 2026-12-29 |
