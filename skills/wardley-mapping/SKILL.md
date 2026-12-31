---
name: wardley-mapping
version: "0.1.8"
description: "Draw a map of the parts a service depends on, how visible each is to the user and how mature it is, after Simon Wardley. Use when deciding what to build, buy or outsource. It produces only the map."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Wardley Mapping (Simon Wardley)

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

## F1. Header block

- Canonical slug: wardley-mapping
- Framework: Wardley Mapping, Simon Wardley, "Wardley Maps: Topographical Intelligence in Business" (author published, CC BY-SA 4.0).
- Skill version: v0.1.8 (2026-12-20)
- Master: wardley-mapping Master v1.1 (settled 2026-12-20); Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: Simon Wardley, "Wardley Maps", SWARDLEYMAPS LTD, author published at swardleymaps.com, Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). Pin limited to chapters 1 to 3 (the mapping core). Evidence labels: [A] the pinned book text; [C] an author's documented case in the book; [I] interpretation; [P] named practitioner material; [Local] a local design choice of this skill line.
- Locators: chapter and step locators in chapters 1 to 3. No rule rests on a secondary.
- Absent evidence is written "not supplied" in working notes and as unconfirmed inside reader outputs, never filled in.
- Held and never used: the doctrine catalogue (chapter 4), the gameplay catalogue (chapter 5 onward), scenario planning chapters, and any Wardley material outside the pinned book.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Wardley Mapping (Simon Wardley)** (`wardley-mapping`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Draw a map of the parts a service depends on, how visible each is to the user and how mature it is, after Simon Wardley. Use when deciding what to build, buy or outsource. It...):

1. **Named competitor set and current market-move records**: Dated review of direct and indirect rivals' public offers, pricing, distribution, financial/filing disclosures, and recent launches (dated within 90 days).
2. **Verified industry demand and structural trend data**: Primary trade statistics, government/association reports, or credible market-research series with source and publication date (dated within 12 months).
3. **Internal company capability and performance baseline**: Verified revenue mix, win-loss rates against named rivals, cost structure, and resource constraints (last 4 quarters).
4. **Channel, supplier, and regulatory context facts**: Documented distributor/platform terms, supplier dependencies, and active legal or regulatory changes affecting the category (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (dated competitor offer/pricing audit, primary industry-data verification, and internal win-loss/capability review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

BEGIN OUTPUT SPEC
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
END OUTPUT SPEC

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

Fix note, 2026-12-21 (governing reader order pass): this version follows wardley-mapping Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `wardley-mapping` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Wardley Map / ウォードリーマップ
- **Subject:** Deciding
- **Core question:** What do we make ourselves, and what do we buy?
- **Template slide count:** 3
- **Visual layout and drawing structure:** the author's map: the customer's need on top, parts under it by how visible they are, left to right from brand new to everyday, lines for what rests on what, a highlighted arrow for movement

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (clear contrast, one accent, brand colours or neutral greys). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
