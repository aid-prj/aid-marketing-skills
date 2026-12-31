---
name: diagram-clarity-and-taste-gate-ja
version: "1.0.1"
description: "Pre-output clarity, honesty, and visual taste gate for Japanese marketing framework diagrams, architecture maps, and data charts. Adapts editorial diagram-design taste rules for dual-audience delivery (human readers and vision-based AI readers): enforces style-token lock, semantic pattern selection, complexity budgets, connector and label legibility, chart honesty checks, and mandatory paired Markdown twins. Use before delivering a Japanese framework diagram, map or chart."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Diagram Clarity and Taste Gate (Japanese Dual-Audience QA)

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Skill slug: diagram-clarity-and-taste-gate-ja | Skill: Diagram Clarity and Taste Gate (Japanese Dual-Audience QA) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-28) | Scope: pre-publish visual hierarchy, Japanese label legibility, connector hygiene, chart honesty, and paired Markdown twin verification for marketing framework sheets, process diagrams, and data visualizations.
Scope statement: this skill produces only the seven-field Diagram Clarity and Taste Gate report at F3 (asset intake and style-token lock, semantic pattern and complexity-budget audit, connector and Japanese label-legibility audit, anti-slop visual taste gate, chart honesty and encoding audit, dual-audience paired Markdown twin check, and pass/fix disposition). It is strictly model-agnostic and tool-agnostic: every rule applies to static SVG, PNG, PDF, slide graphics, or HTML diagrams authored in any drawing, charting, or publishing environment without naming or requiring any vendor tool. It does not invent data, does not replace upstream framework analysis, and does not perform statutory legal clearance. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `cathrynlavery/diagram-design` (MIT License): style-guide gate, semantic-pattern-first selection, universal anti-pattern list, complexity budget (max 9 nodes, max 12 transitions, max 2 accent elements, max 2 annotation callouts), mandatory connector rules, and pre-output taste gate checklist.
  2. `graphical-perception` (live the library skill): perceptual encoding accuracy (position along common scale over area or angle), honest baselines, and distortion-free labeling.
  3. `grid-systems` (live the library skill): structural grid alignment, hierarchy, and whitespace discipline.
  4. `publishing-qa` (live the library skill): final pre-release asset completeness and consistency gate.
- Evidence labels: `[SUPPLIED]` the submitted diagram asset, source data table, brand color tokens, and paired Markdown twin; `[Local]` Japanese dual-audience readability and honesty rules in this skill.
- Missing source data or missing paired Markdown twin is recorded as "not supplied" (in Japanese reader text: 材料なし) and blocks a PASS verdict until resolved.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order. Every check must end with an explicit status (`PASS`, `FIX`, or `BLOCK`) and a concrete one-line remediation when not `PASS`.

Field 1. Asset intake and style-token lock:
- Record diagram title, target channel (Note article, owned hub, executive deck, or X visual card), canvas aspect ratio, and primary takeaway (one sentence in plain Japanese stating what the reader must understand in 5 seconds).
- **Style-guide check:** Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides. Check the diagram against this theme, with at most one accent on no more than two elements.
- **No-hidden-disclosure rule:** confirm the default static frame carries every essential fact without requiring hover tooltips, accordions, or click-to-reveal panels (static PNG, PDF, print, and vision AI readers capture only the default frame).

Field 2. Semantic pattern and complexity-budget audit:
- **Semantic pattern match:** verify the visual grammar matches the underlying logic (sequence/process -> left-to-right flow; trade-off -> 2x2 quadrant; hierarchy -> tree or layer stack; comparison -> aligned horizontal bar; loop -> cycle with labeled trigger). Flag generic identical-box grids that hide hierarchy.
- **Complexity budget gate (per single diagram):**
  - Nodes / primary blocks: `<= 9` (if `> 9`, split into Overview + Detail diagrams).
  - Arrows / transitions: `<= 12`.
  - Accent-colored emphasis elements: `<= 2` (accent is editorial focus, not a rainbow signaling system).
  - Annotation callouts: `<= 2`.
  - Font families: `<= 2` (one justified Japanese-capable font for prose labels and a second only for literal code, URLs or numeric IDs).

Field 3. Connector geometry and Japanese label-legibility audit:
- **Connector hygiene (adapted from MIT `diagram-design`):**
  1. Orthogonal or clean straight routing only; no sloppy diagonal slants between off-axis boxes.
  2. Every arrow label sits cleanly off its stroke with an opaque background mask and a visible gap (6 to 10px equivalent); never let a line bleed through characters.
  3. Zero stacked or overlapping connector paths; offset parallel lines clearly.
  4. Separate attach points when multiple arrows enter or exit the same box edge.
  5. Zero transit behind a non-endpoint box (reroute cleanly).
- **Japanese label legibility:**
  - Labels stay concise (target `<= 14` full-width Japanese characters per node title or arrow tag; break into 2 short lines at semantic boundaries, never mid-word or mid-unit).
  - Zero vertical `writing-mode` text on connectors or narrow bars where horizontal reading breaks scannability.
  - Minimum readable body/label size preserved at mobile width (equivalent to `>= 12px` rendered on a 375px phone screen; no microscopic footnotes inside the canvas).
  - Contrast ratio `>= 4.5:1` for all text labels against their immediate background.

Field 4. Anti-slop visual taste gate:
Inspect the rendered image (never only source code) against all 8 automatic-fail anti-patterns:
1. Decorative effects used to look "technical" without support from the objective, identity or brief.
2. Identical box size and weight for every node (erases primary vs. secondary hierarchy).
3. Floating legend colliding with diagram nodes or arrows.
4. Box shadows, border weights or corner treatments unsupported by the brief, identity or objective, or obscuring the hierarchy.
5. Accent color applied to every "important" box instead of 1 to 2 focal points.
6. Raw default auto-layout spacing imported from a text-to-diagram renderer without editorial alignment.
7. Text clipping, box overflow, or uneven outer margins (`< 24px` breathing room).
8. Unnecessary decorative icons or stock clip-art that add visual noise without carrying meaning.

Field 5. Chart honesty and encoding audit (mandatory whenever numbers appear):
- **Zero-baseline rule:** bar and area charts start at zero; if a line chart uses a non-zero baseline, the axis break and scale are explicitly labeled.
- **Honest encoding:** quantitative comparisons use position along a common scale or bar length rather than distorted 3D perspective, pie slices with `> 5` segments, or area-scaled bubbles without direct value labels.
- **Source and scope pin:** every numeric chart states unit, time window, sample scope, and source directly below the chart (or explicitly marks `架空の例` when illustrating a mechanism with a fictional example).
- **No cherry-picked axis or dual-axis illusion:** dual Y-axes are blocked unless both series are explicitly justified and visually disambiguated.

Field 6. Dual-audience paired Markdown twin check:
- **Human + AI twin parity:** verify that a clean Markdown table, structured bullet list, or concise text summary accompanies the diagram in the host document.
- **Fact parity:** confirm every node name, relationship, sequence order, and numeric value in the Markdown twin matches the rendered diagram verbatim (zero silent drift between image and prose).
- **Alt-text quality:** write one plain-Japanese `alt` description (60 to 120 full-width characters) that states the diagram's conclusion and key relationship rather than "図1" or "フレームワーク図".

Field 7. Gate score and pass/fix disposition:
- Score the diagram on 6 dimensions (1 to 5 each, max 30):
  1. 5-Second Takeaway Clarity
  2. Visual Hierarchy and Complexity Discipline
  3. Connector and Japanese Label Legibility
  4. Editorial Taste (Zero AI Slop)
  5. Chart Honesty and Source Pin (score 5 if non-numeric diagram with zero unverified claims)
  6. Dual-Audience Paired Markdown Twin Parity
- **Passing bar:** `>= 27/30` (90%+), zero dimension below `4/5`, at least three dimensions at `5/5`, and zero `BLOCK` flags.
- Output exact disposition: `PASS (ready to publish)` or `FIX REQUIRED` with an ordered list of exact edits to apply before re-rendering.

Credit: Library maintainers
END OUTPUT SPEC
**Relationship not named in Field 2:** state in one sentence what relationship the reader must see, then choose the form in which that relationship is visible with the labels hidden. Judge the match on that sentence, not on the nearest named pair.

**Style elements that belong to the brand:** where the business has a written visual identity, check Field 4 against it. An element the identity calls for is not a failure by itself; fail it only when it hides the hierarchy, the meaning or the text.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Rendered image was visually inspected (not inferred from source text alone).
- All 7 fields completed in exact order with explicit `PASS / FIX / BLOCK` tags.
- Complexity budget (`<= 9` nodes, `<= 12` arrows, `<= 2` accents, `<= 2` callouts) checked numerically.
- Paired Markdown twin parity and plain-Japanese `alt` text verified.
- Passing bar `>= 27/30` with zero dimension `< 4/5` and at least three `5/5` enforced strictly.
- Zero AI model/vendor/tool names, zero personal names, zero em dashes (U+2014) or horizontal bars (U+2015), and zero internal IDs in output.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not fabricate data, benchmarks, or citations for charts.
- Does not prescribe or require any specific drawing software, browser extension, or AI image generator.
- Does not replace full-article copyediting (`line-editing-ja`) or factual verification (`fact-checking-ja`).

## F6 No additions rule
No extra decorative elements, no unverified numbers, no vendor tool lock-in, and no hidden interactive layers required to read core facts.

## F7 Deviation classes
- D1: Approving a diagram from source code without inspecting the rendered output.
- D2: Exceeding the complexity budget (`> 9` nodes or `> 12` arrows) without splitting into Overview + Detail.
- D3: Shipping a numeric chart with a truncated bar baseline, missing units, or unlabeled fictional numbers.
- D4: Shipping a diagram without a fact-matched Markdown twin and conclusion-bearing Japanese `alt` text.
- D5: Passing a diagram scoring `< 27/30` or with any dimension `< 4/5`.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 concrete visual fixes) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a 12-node messy flowchart is flagged `FIX` under Field 2 and split into Overview + Detail, (b) a truncated-axis bar chart is flagged `BLOCK` under Field 5, (c) missing Markdown twin is flagged `BLOCK` under Field 6, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Inspect the rendered diagram image and source data/tokens to lock Field 1.
2. Audit semantic pattern fit and count nodes, arrows, accents, and callouts for Field 2.
3. Verify connector routing, mask gaps, mobile Japanese legibility, and `>= 4.5:1` contrast for Field 3.
4. Run the 8-item anti-slop taste gate in Field 4.
5. Run the chart honesty audit in Field 5 whenever numbers or comparisons appear.
6. Verify exact parity between the diagram and its paired Markdown twin plus `alt` text in Field 6.
7. Score all 6 dimensions in Field 7 against the `>= 27/30` bar, issue `PASS` or `FIX REQUIRED`, and complete the F4 self-check.

## Skills Executed
- `graphical-perception` v1.0.0: PASS
- `grid-systems` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
