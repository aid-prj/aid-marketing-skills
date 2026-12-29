---
name: structural-editing
legacy_id: SK-W27
version: "0.2.0"
description: "Audit and restructure the architecture of a draft (order, argument logic, missing proof, and sections to cut) before line editing, grounded in Minto Pyramid Principle/MECE logic and William Zinsser's unity and clutter removal. Use when a draft's flow or argument feels broken, repetitive, or buried. Do not use for sentence-level punctuation/polish (use line-editing-ja) or writing from scratch."
---

# Structural Editing (Developmental Edit)

## 1. Objective and Test (STAC)

- **Specific Objective:** Diagnose and repair the macro-architecture of a draft (opening, thesis placement, section sequence, MECE grouping, missing evidence, and dead sections) so the reader follows one unbroken logical path from problem to conclusion before any line-level polishing begins.
- **Testable Pass/Fail Gate:**
  1. Draft's governing thesis and reader objective are extracted and tested against the current opening (flagging buried leads).
  2. Reverse outline maps every section to its logical job and identifies overlaps, gaps, and deadweight sections to cut.
  3. Every major claim is checked for supporting proof; unsupported claims are flagged `[Evidence Missing]` rather than papered over with smoother prose.
  4. Produces an ordered Structural Revision Plan (Cut -> Reorder -> Fill Gaps -> Merge) before any sentence-level edits.
  5. **Refusal condition:** Refuse to perform cosmetic typo/wording polish on a structurally broken draft; hold if no draft text is supplied.

## 2. Field-Proven Frameworks (Primary Sources)

1. **The Pyramid Principle, SCQA, and MECE Logic**
   - **Primary Source:** Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed., Financial Times Prentice Hall, 2009).
   - **Application:** Test vertical logic (does each section actually prove the thesis above it?) and horizontal logic (are sections Mutually Exclusive and Collectively Exhaustive, ordered by time, structure, or importance?).
2. **Unity and Clutter Elimination**
   - **Primary Source:** William Zinsser, *On Writing Well* (Harper & Row, 1976; 30th anniversary ed., 2006).
   - **Application:** Enforce unity of pronoun, tense, and point of view ("What single point do I want to leave the reader with?") and ruthlessly cut whole paragraphs or detours that do not serve that single point.
3. **When Not to Use:** Do not use for sentence-level proofreading, Japanese keigo/punctuation checks (use `line-editing-ja`), or generating drafts from an empty brief.

## 3. Input and Output Contract

### Required Inputs
- **Full draft text** (article, memo, proposal, or script).
- **Intended reader and target outcome** (mark as inferred if obvious from the draft; hold if missing/ambiguous).
- **Missing-Input Rule:** If no draft text is provided, stop and request the draft.

### Required Output Contract (6 Sections)
1. **Thesis & Buried-Lead Diagnosis:** Current opening vs actual governing thesis (where the real point currently hides).
2. **Reverse Outline (Section-by-Section Job Map):** Section #, Current Heading, One-Sentence Summary, Logical Job, Keep / Cut / Move / Merge verdict.
3. **MECE & Evidence Gap Audit:** Overlapping sections, logical leaps, and unsupported claims tagged `[Evidence Missing]`.
4. **Zinsser Unity Check:** Point-of-view, tone, and scope drift violations.
5. **Proposed Revised Skeleton:** Ordered SCQA opening + takeaway headings for the rebuilt structure.
6. **Handoff Rule:** Explicit instruction to rebuild structure first and only then invoke `line-editing-ja`.

## 4. Execution Steps

1. **Build a Reverse Outline:** Summarize each existing paragraph/section in one sentence to expose hidden tangents and repetition.
2. **Locate the Real Lead (Minto):** Check whether the governing conclusion is buried in section 4 or the conclusion; pull it into an SCQA opening.
3. **Audit MECE and Proof:** Flag overlapping sections for merger and unsupported claims as `[Evidence Missing]`.
4. **Apply Zinsser Cuts:** Mark every detour that fails to advance the single reader outcome for deletion.
5. **Deliver Revised Skeleton:** Present the clean structural plan without wasting effort on sentence-level copyedits.

## 5. Quality Checks and Refusal Conditions

- **Structure-Before-Style Gate:** Hard fail if the output consists primarily of word-choice tweaks while leaving a buried lead or missing proof unaddressed.
- **Zero-Fabrication Gate:** Never invent missing evidence to fill a structural gap; flag it as `[Evidence Missing]`.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Minto Pyramid/MECE (2009) and Zinsser (1976/2006). Added reverse-outline contract and `evals/structural-editing/cases.yaml`.
