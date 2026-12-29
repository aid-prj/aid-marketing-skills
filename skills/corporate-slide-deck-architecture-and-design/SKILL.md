---
name: corporate-slide-deck-architecture-and-design
legacy_id: SK-SD-001
version: "1.1.0"
description: "Plan and architect corporate marketing slide decks with logic before visuals: Pyramid storyline, action titles, executive summary first, proof per slide, and layout matched to argument structure. Grounded in Minto Pyramid Principle, Tufte Data-Ink Ratio, and Knaflic Storytelling with Data. Use when planning a corporate slide deck blueprint. Do not use for final visual QA of rendered slides (use slide-visual-qa-loop-ja or readable-slide-design-check)."
---

# Corporate Slide Deck Architecture and Design

## 1. Objective and Test (STAC)

- **Specific Objective:** Produce a decision-ready 16:9 corporate slide deck blueprint where a busy Japanese executive or approver can grasp the single decision ask and supporting logic by reading only the action titles in under 60 seconds.
- **Testable Pass/Fail Gate:**
  1. Executive Summary slide appears first (after cover) and states the decision ask, core recommendation, and 3 MECE supporting pillars.
  2. Every content slide carries an **action title** (a complete takeaway claim with verb/result, never a topic label like "Market Overview" or "市場環境").
  3. Every data slide pairs one governing conclusion line with one primary chart/proof and cites its source or marks `[Provisional Estimate]`.
  4. Reading only the slide titles top-to-bottom forms a coherent vertical and horizontal Minto Pyramid argument.
  5. **Refusal condition:** Refuse to invent financial figures or customer proof; refuse to generate visual layout polish before locking the plain-text storyline skeleton; refuse topic-label titles.

## 2. Field-Proven Frameworks (Primary Sources)

1. **The Pyramid Principle, SCQA, and Action Titles**
   - **Primary Source:** Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed., Financial Times Prentice Hall, 2009).
   - **Application:** Lead with the answer (Executive Summary first), structure supporting slides as MECE groups, and turn every slide title into the slide's governing thought so an approver scanning titles alone gets the full logic.
2. **Data-Ink Ratio and Visual Integrity**
   - **Primary Source:** Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed., Graphics Press, 2001).
   - **Application:** Maximize data-ink and strip decorative borders, 3D effects, and redundant gridlines. Never distort chart scales or omit baselines.
3. **Storytelling with Data (Visual Hierarchy & Preattentive Focus)**
   - **Primary Source:** Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals* (Wiley, 2015).
   - **Application:** Match chart type to comparison logic (horizontal bar for category rank, line for trend, waterfall for bridge), mute context in gray, and highlight the single takeaway series in one accent color.
4. **When Not to Use:** Do not use for social carousels (use `social-image-and-carousel-packet`) or rendered pixel defect QA (use `slide-visual-qa-loop-ja`).

## 3. Input and Output Contract

### Required Inputs
- **Deck purpose & single decision ask** (what the approver must decide or approve).
- **Final approver role & reading mode** (Projected/Live vs Read-Ahead/Approval; max 3 to 4 plain-Japanese intake questions if missing, or proceed in explicit Provisional Estimate Mode).
- **Available evidence/data** (or explicit list of missing data points).
- **Missing-Input Rule:** If data is missing, never fabricate numbers; enter Provisional Estimate Mode and mark every placeholder `[要確認: 実データ差し替え]`.

### Required Output Contract (Japanese Markdown Slide Blueprint)
1. **Pre-Design Lock:** Approver criteria, reading mode, 1 factual champion line, scope, and explicit "will not do" list.
2. **Plain-Text Storyline Skeleton:** 2-sentence reader/decision brief + 1 assertive action-title sentence per slide (16:9 default).
3. **Slide-by-Slide Blueprint:** For each slide: Action Title, Governing Proof/Data, Layout Pattern (chosen from logic), Visual/Chart Spec (Knaflic/Tufte rules), and Source/Provisional tag.
4. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Lock Decision and Premises:** Capture approver, single decision ask, and reading mode (max 4 questions per turn).
2. **Build the Minto Skeleton:** Write the executive summary and every slide's action title before touching layout.
3. **Map Proof and Chart Type:** Assign one proof element per slide using Knaflic chart selection and Tufte data-ink discipline.
4. **Verify Mechanical Blueprint Rules:** Run `skills/readable-slide-design-check/scripts/check_slide_packet.py` to verify action-title form, density caps, and zero topic-label titles.

## 5. Quality Checks and Refusal Conditions

- **Horizontal Logic Gate:** Titles read sequentially must tell the entire story without reading slide bodies.
- **Zero-Fabrication Gate:** Any unverified number must be flagged as provisional, never stated as observed fact.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Minto (2009), Tufte (2001), and Knaflic (2015). Added mechanical blueprint checker integration and `evals/corporate-slide-deck-architecture-and-design/cases.yaml`.
