---
name: manga-page-inspection-ja
version: "1.0.1"
description: "Mandatory page-by-page visual inspection and QA gate for Japanese business and marketing explainer manga. Adapts manga-production inspection discipline into a model-agnostic, tool-agnostic checklist covering right-to-left panel reading flow, speech-bubble readability and tail accuracy, character/clothing/background consistency, page-layout variety, and educational marketing payoff per page. Strictly model-agnostic and tool-agnostic. Use before delivering a Japanese explainer manga."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Business Manga Page Inspection (Japanese QA Gate)

For visuals, follow the [theme rules](../../templates/theme.md). Show how colors, type and style fit the brand strategy, identity or user input. Use neutral grayscale only as fallback. Never copy slide colors into logos.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Skill slug: manga-page-inspection-ja | Skill: Business Manga Page Inspection (Japanese QA Gate) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-28) | Scope: mandatory visual inspection of rendered Japanese business and marketing manga pages (every single page opened and visually verified) before publishing on Note, an owned hub, X, or PDF handouts.
Scope statement: this skill produces only the seven-field Japanese Business Manga Page Inspection Report at F3 (manuscript intake and page-count parity, right-to-left panel flow and layout variety audit, speech-bubble readability and lettering audit, character/wardrobe/background continuity audit, educational payoff and marketing accuracy audit, page-by-page defect ledger with retake instructions, and 30-point gate score and publish disposition). It is strictly model-agnostic and tool-agnostic: it applies equally to hand-drawn, vector-assembled, or AI-assisted manga pages produced in any illustration workflow without naming or requiring any specific rendering engine or AI model. It does not write the original manga script or storyboard (handled by `business-manga-explainer-ja` and `storyboard-and-shot-list`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `sa-san10/rimochan-nyamuru-manga-forge` (MIT License): mandatory eye-on-every-page inspection protocol (page count vs. rendered image count check, page-number order, readable Japanese dialogue, speech-bubble tail pointing to the actual speaker, character/clothing/season continuity, background density variation across panels, no repeated panel skeleton on adjacent pages, no literal parentheses drawn for inner monologue, and bubble avoidance around character faces).
  2. `business-manga-explainer-ja` (live the library skill): Japanese business manga structure, character roles, and framework-explainer pedagogy.
  3. `storyboard-and-shot-list` and `publishing-qa` (live the library skills): shot continuity and final release verification.
- Evidence labels: `[SUPPLIED]` the rendered page images (`page1` through `pageN`), the approved script/storyboard, and the character reference sheet; `[Local]` Japanese business manga QA and educational payoff rules in this skill.
- Never approve a page that has not been visually inspected. If any page image is missing or unreadable, record "not supplied" (in Japanese reader text: 材料なし) and issue `BLOCK`.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order. Inspect every rendered page individually before issuing a disposition.

Field 1. Manuscript intake and page-count parity:
- Record manga title, target publication channel (Note companion, owned hub, X swipe/carousel, or PDF), expected page count, and actual rendered image count.
- **Duplicate / stray-retake guard:** confirm `actual rendered pages == expected pages` with zero duplicate page-1 retakes, zero missing pages, and sequential page numbering (if page numbers are printed, verify none are skipped, inverted, or garbled).

Field 2. Right-to-left panel flow and layout-variety audit:
Check every page (`PASS` / `FIX` / `BLOCK`):
1. **Japanese right-to-left (右上 -> 左下) reading order:** confirm a Japanese reader's eye naturally moves top-right to top-left, then down to the next tier without ever hesitating or reading panels out of sequence.
2. **Panel count discipline:** 3 to 6 panels per page (flag cramped 7+ panel pages that collapse on smartphones).
3. **Adjacent-page skeleton variety:** confirm no two consecutive pages repeat the exact same panel grid skeleton (e.g., identical top-wide / two-middle / bottom-wide layout on Page 1 and Page 2).
4. **Gutter and margin hygiene:** horizontal gutters clearly wider than vertical gutters where needed to lock row grouping; clean outer margins with zero clipped artwork or cropped panel borders.

Field 3. Speech-bubble readability and Japanese lettering audit:
Check every speech bubble and caption box on every page:
1. **Character accuracy (zero garbled kanji/kana):** read every single Japanese character aloud against the approved script. Flag any broken kanji stroke, missing dakuten, duplicated word, or typo as `BLOCK`.
2. **Bubble length and mobile legibility:** target `20 to 40` full-width Japanese characters per speech bubble; split walls of text across two bubbles or panels. Minimum text size must remain cleanly readable on a 375px smartphone screen.
3. **Speaker-tail accuracy:** confirm every speech-bubble tail points unmistakably to the speaking character (never crossing over another character's face or pointing to the wrong speaker).
4. **Character-center rule (人物センター原則):** when a bubble collides with a character's face, move or reshape the bubble rather than shrinking or pushing the character into a corner.
5. **Inner-monologue formatting:** verify inner thoughts use the proper thought/monologue bubble style without accidentally drawing literal parentheses `（）` around dialogue text.
6. **Bubble-order reading flow:** within each panel, the first spoken bubble sits upper-right and the reply sits lower-left.

Field 4. Character, wardrobe, and background continuity audit:
Check consistency across all panels and pages:
1. **Character model lock:** hair style, facial proportions, glasses/accessories, and age impression stay consistent from Panel 1 to the final panel.
2. **Wardrobe and season consistency:** business attire, collar/jacket details, and office season cues do not randomly morph between panels (unless an explicit time skip is captioned).
3. **Background density rhythm:** verify each page mixes background detail levels (full scene establishment, light contextual props such as window frame or whiteboard, and clean emotional/focus panels). Flag pages where every single panel is overloaded with dense background clutter OR where every panel is a blank flat gradient lacking any workplace anchor.
4. **Style lock across pages:** line weight, tone/shading method, and ink discipline (justified `ink` on `bg`, `accent` if used) stay uniform across all pages.

Field 5. Educational payoff and marketing accuracy audit:
Business manga exists to help a corporate marketer understand and apply a real concept, not merely decorate an article:
1. **One clear payoff per page:** state in one plain-Japanese sentence what marketing insight, friction, or framework step each page lands (flag any "filler page" that neither advances the workplace tension nor teaches a concrete concept).
2. **Framework fidelity:** confirm any framework term, sequence, or distinction (for example, `Brand Holotype Model`, Category Entry Points, or Jobs-to-be-Done) matches the approved source accurately with zero oversimplified distortion.
3. **Realistic Japanese corporate setting:** confirm office dialogue, meeting dynamics, and stakeholder concerns feel authentic to a Japanese mid-to-large company (zero caricature stereotypes, zero invented company metrics).
4. **Fictional-scene honesty:** confirm illustrative characters and scenarios are clearly understood as teaching examples (`架空の例`) and never imply unverified real-company outcomes.

Field 6. Page-by-page defect ledger and retake instructions:
List every page in a structured table: `Page # | Panel # | Severity (BLOCK / FIX / OK) | Exact observed defect | Minimal retake or lettering fix`.
- Distinguish **lettering-only fixes** (typo or bubble position that can be corrected cleanly without redrawing artwork) from **full-page retakes** (broken reading order, character identity drift, or wrong scene).

Field 7. Gate score and publish disposition:
- Score the complete manga set on 6 dimensions (1 to 5 each, max 30):
  1. Right-to-Left Reading Flow and Page Rhythm
  2. Japanese Lettering Accuracy and Mobile Bubble Legibility
  3. Speaker-Tail Precision and Character-Center Framing
  4. Character, Wardrobe, and Background Continuity
  5. Workplace Authenticity and Framework Accuracy
  6. Educational Payoff ("Does a corporate marketer leave with a usable insight?")
- **Passing bar:** `>= 27/30` (90%+), zero dimension below `4/5`, at least three dimensions at `5/5`, and zero `BLOCK` defects (zero garbled Japanese characters, zero wrong speaker tails, zero broken reading order).
- Output exact disposition: `PASS (ready to publish)` or `RETAKE / FIX REQUIRED`.

Credit: Library maintainers
END OUTPUT SPEC
Reader and setting for this manga: where a line says "corporate marketer", "office" or "workplace", judge against the reader, the setting and the lesson named in the approved script, and check that setting's own clothing, talk and customs. Score dimensions 5 and 6 for that reader.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every single rendered page (`page1` to `pageN`) was visually opened and checked.
- Page-count parity verified (zero duplicate or missing pages).
- Every Japanese speech bubble checked character-by-character against the approved script.
- Speaker tails, right-to-left order, adjacent-page layout variety, and character/wardrobe continuity checked.
- Passing bar `>= 27/30` with zero dimension `< 4/5`, at least three `5/5`, and zero `BLOCK` defects enforced strictly.
- Zero AI model/vendor/tool names, zero personal names, zero em dashes (U+2014) or horizontal bars (U+2015), and zero internal IDs in output.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not write the manga story or panel script (handled by `business-manga-explainer-ja`).
- Does not invoke or prescribe any specific image-generation model, CLI script, or drawing software.
- Does not replace legal copyright/trademark clearance for external references.

## F6 No additions rule
No uninspected pages approved, no garbled Japanese text waived as "minor", no vendor tool commands, and no unverified real-company claims.

## F7 Deviation classes
- D1: Approving pages based on script text or thumbnails without inspecting every full-resolution page.
- D2: Passing a page with garbled Japanese kanji/kana, wrong speaker-bubble tail, or broken right-to-left flow.
- D3: Allowing consecutive pages to repeat the exact same panel grid skeleton without flagging.
- D4: Passing a manga set with filler pages that deliver zero educational marketing payoff.
- D5: Passing a set scoring `< 27/30` or with any dimension `< 4/5`.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 retake or lettering fixes) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a page with one garbled kanji and a bubble tail pointing to the wrong character is flagged `BLOCK`, (b) two adjacent pages with identical 4-panel grids are flagged `FIX` in Field 2, (c) a duplicate page-1 file in the output folder is caught in Field 1, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Verify rendered page count against expected script pages and sequential numbering in Field 1.
2. Inspect right-to-left panel flow, panel count (3 to 6/page), gutters, and adjacent-page skeleton variety in Field 2.
3. Read every speech bubble character-by-character and verify mobile legibility, tail direction, and character-center framing in Field 3.
4. Audit character model, wardrobe, season, background density rhythm, and visual style continuity across all pages in Field 4.
5. Verify per-page educational marketing payoff, framework accuracy, and Japanese corporate realism in Field 5.
6. Compile the Field 6 page-by-page defect ledger separating lettering fixes from full retakes.
7. Score all 6 dimensions in Field 7 against the `>= 27/30` bar and complete the F4 self-check.

## Skills Executed
- `storyboard-and-shot-list` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
