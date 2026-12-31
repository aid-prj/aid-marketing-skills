---
name: consumer-decision-journey
version: "0.1.12"
description: "Map how customers choose, buy and come back with the consumer decision journey: trigger, first candidates, active comparison, purchase, after purchase and loyalty loop. Use to see where a business drops out of consideration."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# The Consumer Decision Journey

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

- Canonical slug: consumer-decision-journey
- Framework: The Consumer Decision Journey, Court, Elzinga, Mulder and Vetvik, McKinsey Quarterly 2009. Basis: PRIMARY (the publisher's own PDF of the 2009 article, fetched in full and verified 2026-12-21; see Master v1.1 and primary-fetch-record-2026-12-21.md).
- Skill version: v0.1.12 (2026-12-21)
- Master: consumer-decision-journey Master v1.1 (v1.0 settled 2026-12-20; basis amendment 2026-12-21); Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: Court, Elzinga, Mulder and Vetvik, The consumer decision journey, McKinsey Quarterly 2009 No. 3, held as the publisher's own PDF (printed pages 2 to 11), fetched in full 2026-12-21 and verified against the line's secondary record on every element (primary-fetch-record-2026-12-21.md; Master v1.1 comparison register). Evidence labels: [A] the pinned source record; [C] an author's documented case; [I] interpretation; [P] named practitioner material; [Local] a local design choice of this skill line. Framework elements are primary-verified paraphrase; the skill does not present paraphrase as the article's verbatim text.
- Locators: the held article as printed in the publisher PDF, McKinsey Quarterly 2009 Number 3, printed pages 2 to 11; governing Master v1.1 sections 2 to 4 and the v1.1 comparison register.
- Absent evidence is written "not supplied" in working notes, never filled in. It is never written as a knowledge-state word inside reader outputs: on a delivered sheet, a field the facts do not support carries only what the facts do support, in plain reader language, or is left clean if it is optional, and the gap is recorded in the internal working record only (Delivered-Sheet Gate below, Condition 4).
- Author-side flag: the 2010 Edelman restatement in the record is author-side, not independent; it is never the sole support for an element, and its wording is never merged into the 2009 phase list.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **The Consumer Decision Journey** (`consumer-decision-journey`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Map how customers choose, buy and come back with the consumer decision journey: trigger, first candidates, active comparison, purchase, after purchase and loyalty loop. Use to...):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：店・会社、商品・サービス、お客さんが買う場面を書く。
2. 決めること：今回の買い物で、いちばんの勝負どころはどの段階か（最初の候補、比べている途中、買う瞬間、買った後のどれか）を一文で書く。やらないことも同じ行に書く。
3. きっかけ：買い物が始まるきっかけを、材料にあるものだけ書く。材料にないきっかけは作らず、そのことは内部の作業記録にだけ記す。届けるシートには、材料が支えるきっかけだけを平易な文で書き、知識状態を示す語は書かない。
4. 最初の候補（initial consideration）：お客さんが最初に思い出す顔ぶれを書く。自社がその中に入っているか、入っていないかを、材料の事実で書く。入っていない場合は、その根拠を書く。最初の候補に入ったブランドは、入らなかったブランドより最終的に買われやすい（最大で約3倍）ことを、この場面に当てはめて書く。数字は材料にある場合だけ使う。
5. 比べている途中（active evaluation）：お客さんが候補を増やしたり減らしたりする様子を書く。誰の声や情報で比べているか（口コミ、ネットの評判、店での体験など、材料にあるもの）を書く。この段階では候補が増えることもあること、後から入ったブランドが先の候補を押し出すこともあることを、この場面に当てはめて書く。
6. 買う瞬間（closure）：お客さんが最終的に1つを選ぶ場面を書く。材料にない購入条件や価格は作らない。
7. 買った後（postpurchase）：買った後の体験と、次の買い物へのつながりを書く。体験が材料にない場合は、そのことと確かめる手順を内部の作業記録にだけ記す。届けるシートには、材料が支える体験だけを平易な文で書き、知識状態を示す語は書かない。
8. リピートの輪（loyalty loop）の判定：買った後の体験が強い結びつきになっている場合は、次の買い物で最初の候補と比較を飛ばして買う輪に入る、と書く。判定は「輪に入っている」「惰性で続いているだけの可能性がある」「まだ分からない」の3つから選び、根拠を材料の事実で書く。選んだ判定が「まだ分からない」になる場合は、その判定を内部の作業記録にだけ記す。届けるシートには、買った後の体験について材料が支える事実だけを平易な文で書き、知識状態を示す語は書かない。
9. 固定客の2つの型の判定：進んで選び、人にも勧める固定客（active loyalists）か、なんとなく続いているだけで、他社に理由を示されれば移る固定客（passive loyalists）か、材料の事実で判定する。両方が混ざる場合は分けて書く。材料がなければ、そのことは内部の作業記録にだけ記す。届けるシートには、材料が支える事実だけを平易な文で書き、知識状態を示す語は書かない。
10. やらないこと：この枠組みで見て、今回やらないことを名前で挙げ、理由を一言添える。特に、勝負どころでない段階への投資と、惰性の固定客を強い結びつきとみなす読み違いを、該当する場合はここで止める。
11. 出典行：最後に次の行をそのまま置く。
出典：Court、Elzinga、Mulder、Vetvik「The consumer decision journey」McKinsey Quarterly、2009年。
END OUTPUT SPEC

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order ① まず3行 box, ② the framework output exactly as specified above, ③ plain-explanation block. The plain layers are a chartered explanatory layer of the slide template, not the Master's framework content, and they claim no more than ②. Limits: at most 2 numbers in ①, at most 3 in ③; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in ① and ③; the plain block's next steps are only observations, counts, and checks the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 9 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- The traditional funnel as the output's shape or method: the superseded model; never used as the framework.
- Edelman and Singer 2015 update material: journey design capabilities (automation, proactive personalisation, contextual interaction, journey innovation) and the compress-or-eliminate-by-design programme: never presented as 2009 content.
- The 2010 enjoy, advocate, bond sequence as 2009 phase names: never merged into the phase list.
- Media planning, channel tactics, and budget allocation frameworks of any kind: outside the model's job, never produced.
- Customer journey mapping as a touchpoint inventory exercise, personas, and empathy maps: never imported or named as method.
- SlideShare, Scribd, and Studypool copies as sources: excluded on lawfulness grounds, never used.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Read the case facts. List, phase by phase, only what the facts support; record every unsupported phase as a gap in the internal working record, never as a knowledge-state word on the delivered sheet.
2. Identify the trigger from the facts; if none is supported, record the gap and the observation step in the internal working record; the delivered sheet writes only the trigger the facts support, with no knowledge-state word.
3. Map the initial consideration set on case facts: who is first recalled, and whether this business is in it. Never assume entry or exclusion.
4. Map active evaluation: additions, subtractions, and the consumer-driven touch points the facts support (reviews, word of mouth, store experience). Apply the expansion and interruption rule to this case.
5. State closure on the facts only. State postpurchase on the facts only; if the facts do not support it, record the gap and the checking step in the internal working record, and the delivered sheet carries no knowledge-state word.
6. Judge the loyalty loop from the 3 named options, then judge active against passive loyalty separately. Repeat purchase alone never settles either judgment.
7. Decide the one battleground phase from the phase map (earlier phase first where two compete), write the exclusions by name, add the credit line exactly as F3 prescribes.
8. Build ① and ③ from ② only, under the limits in F3. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Trigger: the starting event, outside the four phases. Initial consideration: the small first-recalled set, formed from accumulated impressions and recent touch points, carrying an up to three times purchase likelihood advantage. Active evaluation: adding and subtracting brands while researching, dominated by consumer-driven touch points. Closure: the moment one brand is selected. Postpurchase: experiencing the brand, with ongoing exposure, building expectations for the next decision. Loyalty loop: the shortcut that skips initial consideration and active evaluation on the next purchase when the bond is strong. Active loyalists: stick and recommend. Passive loyalists: stay from laziness or confusion and can be won by a competitor who gives them a reason to switch.

## Conflicts register

- C-1: RESOLVED 2026-12-21. The primary is held (publisher PDF, fetched in full and verified; primary-fetch-record-2026-12-21.md). The skill rests on the primary from v0.1.2; paraphrase is still never presented as verbatim 2009 wording.
- C-2: RESOLVED 2026-12-21 against the primary: the 60 percent postpurchase research figure (facial skin care) stands in the 2009 article itself (printed page 7). It is still not used by this skill's output specification.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.
- C-4: CLOSED 2026-12-21, superseded by the direct comparison against the held primary (Master v1.1 comparison register), a stronger check than the owed republication fetch. No record change beyond the basis upgrade and the D5 correction resulted.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

- v0.1.2 (2026-12-21, value fix track 2): built against Master v1.1. Basis upgraded from SECONDARY to PRIMARY (publisher PDF held and verified); F3 item 11 credit line follows Master v1.1 section 2 and no longer carries the SECONDARY sentence; F1, F2 and the conflicts register updated to the held primary. No output item, self-check, or exclusion is changed. Fidelity verdict: a working file.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `consumer-decision-journey` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Consumer decision journey / 消費者の意思決定ジャーニー
- **Subject:** How people come to buy
- **Core question:** When customers choose a shop, where do we drop out?
- **Template slide count:** 3
- **Visual layout and drawing structure:** big loop of four steps, thick short loop that skips comparing

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (clear contrast, one accent, brand colours or neutral greys). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

5. **Condition 4 pre-output check (2026-12-28, required before delivery):** After the filled sheet is rendered and before it is delivered, read every word on the sheet face, including headings, field entries, the ① 3-line box, the plain-explanation block, captions, and the credit line. The run FAILS and the sheet is not delivered if the sheet face carries any knowledge-state word or disclaimer mark, including `未確認`, `未判定`, `未評価`, `（案）`, `（仮説）`, `要確認`, `まだ分からない`, `Not assessed`, `not checked`, `hypothesis`, `unverified`, `inferred`, `provisional`, a confidence badge, or a caveat footnote. Record the check result (pass or fail, with each word found) in the internal working record. A failed check is corrected by re-running the fill under this gate; the sheet image is never hand-edited. All knowledge-state, hypothesis, and verification tracking stays in the separate working record outside the sheet face.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Master Section 13.1 Runtime Self-Check List
Source: consumer-decision-journey Master v1.0 (Drive ID `not public`), reproduced verbatim in original wording and order:

### **13.1 Runtime self-check list (the Master's list, in order)**

1. 4つの段階（最初の候補、比べている途中、買う瞬間、買った後）が2009年の名前と順序で書けているか。2010年の言い方と混ざっていないか。

2. きっかけが段階の外の始まりとして書けているか。材料にないきっかけを作っていないか。

3. 最初の候補について、自社が入っているかどうかが材料の事実で書けているか。

4. 比べている途中で、候補が増えることと、後から入ったブランドが押し出すことが、この場面に当てはめて書けているか。

5. 買った後の体験が、材料にない場合は、内部の作業記録にだけ記され、届けるシートに知識状態を示す語が書かれていないか。

6. リピートの輪の判定が、指定の3つから選ばれ、根拠が書けているか。

7. 固定客の2つの型の判定が、繰り返し買っていることだけで決められていないか。

8. やらないことが名前で挙がっているか。

9. 2015年の更新内容（旅の設計の話）が混ざっていないか。出典行が指定どおりに最後に置けているか。

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
  - Delivered-sheet note (2026-12-28): any provisional or 要確認 marking for D19 lives in the internal working record only and is never printed on a delivered sheet.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (`release-gate check`, framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate (`release-gate check`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.

## Version note (2026-12-28)
- v0.1.7 (2026-12-28): specialist reviewer batch 1 class fix applied: Item 3 (verbatim 13.1); Item 3 (verbatim S1-S5); Item 3 (verbatim D1-D21); Item 4 (design tokens + release-gate check + aid_design_standards v1.2).
- v0.1.8 (2026-12-28): release-gate check one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 release-gate check values, with their roles. No other change.
- v0.1.9 (2026-12-28): delivered-sheet knowledge-state fault (Run 8 sheet carried the knowledge-state word on the sheet face): the honest-fill sentences in F2, F3 items 3, 7, 8 and 9, Procedure steps 1, 2 and 5, and Master self-check item 5 reworded so a gap is recorded in the internal working record only and no knowledge-state wording prints on the delivered sheet face; D19 delivered-sheet note added; Condition 4 pre-output check added to the Delivered-Sheet Gate. No other change.
