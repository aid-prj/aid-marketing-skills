# FW-DM-020 Skill v0.1.3: Wardley Mapping (Simon Wardley)

## F1. Header block

- FW ID: FW-DM-020
- Framework: Wardley Mapping, Simon Wardley, "Wardley Maps: Topographical Intelligence in Business" (author published, CC BY-SA 4.0).
- Skill version: v0.1.3 (2026-12-20)
- Master: FW-DM-020 Master v1.1 (settled 2026-12-20), local master.md in this line's work folder; Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: Simon Wardley, "Wardley Maps", SWARDLEYMAPS LTD, author published at swardleymaps.com, Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). Pin limited to chapters 1 to 3 (the mapping core). Evidence labels: [A] the pinned book text; [C] an author's documented case in the book; [I] interpretation; [P] named practitioner material; [AID] a local design choice of this skill line.
- Locators: chapter and step locators in chapters 1 to 3. No rule rests on a secondary.
- Absent evidence is written "not supplied" in working notes and as unconfirmed inside reader outputs, never filled in.
- Held and never used: the doctrine catalogue (chapter 4), the gameplay catalogue (chapter 5 onward), scenario planning chapters, and any Wardley material outside the pinned book.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 範囲と起点：地図の範囲（どの事業、どの仕組みか）、利用者、その利用者の必要なことを書く。必要なことが材料にない場合は「利用者の必要なことは未確認」と書き、利用者に直接聞く手順を置く。自分たちの売りたいものや利益を、利用者の必要なこととして書かない。
2. 決めること：部品ごとに、どう扱うか（自分で探りながら作るか、買うか借りるか、決まったものを使うか）を一文でまとめ、作らないものも同じ行に書く。
3. 部品の一覧とつながり：必要なことを満たす部品を挙げ、部品ごとに、それが何に頼っているか（下にある部品）を書く。部品は一度だけ書く。範囲の外に出た部品は、それ以上分けずに止める。
4. 部品ごとの見え方：部品ごとに、利用者からどれだけ見えるか（よく見えるか、あまり見えないか、ほとんど見えないか）を、材料にある根拠と一緒に書く。
5. 部品ごとの進み具合：部品ごとに、次の4つのうち一つを当てる。生まれたて（新しく、珍しく、不確かで、絶えず変わる）。手作り（珍しく、まだ学んでいる途中の一品もの）。製品（繰り返し作られ、定義が固まり、複数の売り手から買えるか借りられる）。当たり前のもの（標準化され、大量にあり、取り替えがきく）。判定は、広まっているか、定義が固まっているか、競合も使っているか、製品や決まったサービスとして買えるか、という材料で決める。自分たちがどう扱っているかでは決めない。根拠が材料にない部品は「進み具合は未確認」と書き、確かめる手順を置く。
6. 動きと変わること：全部品は競争によって左から右へ進むことを前提に、動いている部品と、その部品の扱いがどう変わるかを書く。いつ変わるかという日付は書かない。
7. やらないこと：この範囲で自分で作らない部品を名前で挙げ、理由を一言添える。たとえば、当たり前になっている部品を自分で一から作ること。逆に、生まれたてや手作りの部品を、定義が固まった前提で扱うことも挙げる。
8. 見直しの進め方と出典行：地図を見直す日と、見直しを始める合図（部品の進み具合が変わったと分かる出来事）を決める。最後に次の行をそのまま置く。
出典：Simon Wardley "Wardley Maps"（Creative Commons Attribution-ShareAlike 4.0 International、CC BY-SA 4.0）。
<!-- END OUTPUT SPEC -->

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order 1. plain conclusion box, 2. the framework output exactly as specified above, 3. plain-explanation block. The plain layers are a chartered explanatory layer of the template, not the Master's framework content, and they claim no more than layer 2. Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in layers 1 and 3; the plain block's next steps are only observations, market checks, splits, and map checks the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 8 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- Doctrine and gameplay catalogues from the held chapters: never imported, named as steps, or recommended.
- SWOT, Porter's Five Forces, 2x2 matrices, and any other strategy framework: never imported or mixed in.
- A value chain, org chart, or component list presented as a map without evolution placement.
- A date, timeline, or roadmap reading of the evolution axis.
- Stage assignment from current treatment, marketing description, or the maker's pride.
- The strategy cycle as a whole process as this skill's output: this skill produces only the map.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. State the scope. Name the user and the user's need from the facts; an unknown need is written unconfirmed with a step to ask users directly, and nothing is placed until the anchor exists.
2. Build the component chain from the need: what components build each capability, recursively, until outside the scope. Write each component once, with its dependencies.
3. Order the chain by visibility to the user.
4. Place each component in genesis, custom built, product, or commodity using only the market basis in the facts (ubiquity, definition, competitor use, availability as a product or utility service). A missing basis is written unconfirmed with a checking step. Never place by current treatment.
5. Challenge contested placements; split a component that argues both ways and judge the parts.
6. Read the treatment off the stages and name what will not be built. Note movement without dates. Set the review date and signal. Add the credit line exactly as F3 prescribes.
7. Build layers 1 and 3 from layer 2 only, under the limits in F3. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Anchor: the user and their need, the fixed point. Value chain: components by visibility, each needing the one below. Evolution stages: genesis (unique, rare, uncertain, constantly changing, exploration), custom built (uncommon, still learned, bespoke, learning and craft), product including rental (common, repeatable, defined, refining), commodity including utility (standardised, volume, undifferentiated, efficiency). Movement: all components move left to right under supply and demand competition. Component types: activities, practices, data, knowledge.

## Conflicts register

- C-1: doctrine and gameplay chapters HOLD; the mapping core in chapters 1 to 3 governs this skill.
- C-2: later Wardley material outside the pinned book HOLD; never used.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

Fix note, 2026-12-21 (governing reader order pass): this version follows FW-DM-020 Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-DM-020-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
