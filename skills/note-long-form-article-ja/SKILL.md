---
name: note-long-form-article-ja
legacy_id: SK-W07
version: "0.8.0"
description: "Write a complete long-form Japanese Note article from an approved brief and Friction Seed, grounded in Minto Pyramid/SCQA, Schwartz Awareness Stages, Nielsen Norman Group scanning readability, and Heath SUCCESs concreteness. Enforces Note title length (<= 40 JP chars), takeaway H2 headings, mobile-scannable paragraphs, and zero invented facts. Use when drafting long-form Japanese Note articles. Do not use for X Articles (use x-long-form-article-ja) or Threads posts (use threads-organic-growth-ja)."
---

# Note Long-Form Articles (JA)

## 1. Objective and Test (STAC)

- **Specific Objective:** Produce a long-form Japanese Note article that holds a busy Japanese corporate marketer's attention on mobile, moves them across the target Perception Flow Model stage, and earns a concrete next step ("try it / bookmark / share") with >= 27/30 reader-simulation quality.
- **Testable Pass/Fail Gate:**
  1. **Title Check:** Japanese title is <= 40 characters, names the concrete reader friction or benefit (Caples/Schwartz), and avoids clickbait exaggeration.
  2. **SCQA Lead:** First 3 paragraphs establish the reader's recognized Situation, concrete Complication (Friction Seed), Question, and clear Answer before the first H2.
  3. **Scannable Structure (Minto + NN/g):** Every H2 heading states a takeaway (not generic labels like "はじめに" or "まとめ"), paragraphs stay <= 3 to 4 lines on mobile, and concrete worked examples ground every abstract claim (Heath SUCCESs).
  4. **Evidence & Handoff:** Zero fabricated statistics or quotes; ends with a low-friction concrete next step and hands off to `line-editing-ja` and `output-quality-reader-simulator-ja`.
  5. **Refusal condition:** Hold if no approved brief, Friction Seed, or target reader/objective is supplied; fail if title > 40 JP chars or if unsupported statistics are invented.

## 2. Field-Proven Frameworks (Primary Sources)

1. **The Pyramid Principle and SCQA Opening**
   - **Primary Source:** Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed., Financial Times Prentice Hall, 2009).
   - **Application:** Structure long-form prose top-down so mobile readers immediately know why the article matters and what each H2 section proves.
2. **Five Stages of Market Awareness**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Match the opening to the Note reader's cold awareness stage (typically Stage 2 Problem Aware): start from their daily work bottleneck, never from an internal brand manifesto.
3. **Web Scannability and Credibility**
   - **Primary Source:** Jakob Nielsen, *Designing Web Usability* (New Riders, 1999) and Nielsen Norman Group (NN/g) Concise & Scannable Web Writing studies (1997 to 2020).
   - **Application:** Break walls of text into short mobile blocks, front-load takeaways in headings and bold leads, and cite concrete verifiable sources to earn credibility.
4. **SUCCESs Concrete Narrative (Simple, Unexpected, Concrete, Credible, Emotional, Stories)**
   - **Primary Source:** Chip Heath and Dan Heath, *Made to Stick: Why Some Ideas Survive and Others Die* (Random House, 2007).
   - **Application:** Anchor every abstract marketing principle in one concrete, observable workplace scene so the reader can picture using it tomorrow morning.
5. **When Not to Use:** Do not use without an approved brief/Friction Seed, or for X native Articles (`x-long-form-article-ja`) or short social posts.

## 3. Input and Output Contract

### Required Inputs
- **Approved Marketing Brief & Friction Seed:** Target reader, Perception Flow Model stage, STAC objective, core thesis, and verified evidence/examples.
- **Note Channel Spec:** Title cap (<= 40 JP chars), target length, voice rules, and Target CTA.
- **Missing-Input Rule:** If the brief, Friction Seed, or target objective is missing, **HOLD** and request the approved brief. Never write topic-born generic essays.

### Required Output Contract
1. **Title & Mechanical Check:** Title (<= 40 JP chars verified) + 2 backup title options + exact character count.
2. **Full Japanese Note Article Draft:** SCQA lead, takeaway H2 sections, concrete worked example, and low-friction Target CTA.
3. **Evidence & Source Audit:** List of every number/source used (zero unverified claims).
4. **Handoff Block:** Explicit handoff checklist for `line-editing-ja`, `stop-ai-slop-jp`, and `output-quality-reader-simulator-ja`.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Gate the Brief:** Confirm Friction Seed, STAC objective, and evidence exist; otherwise HOLD.
2. **Lock Title (<= 40 JP chars) & SCQA Lead:** Front-load the reader's problem and the article's concrete promise.
3. **Draft Takeaway H2 Sections:** Ground every section in one concrete workplace example (Heath SUCCESs) and keep mobile paragraphs short (NN/g).
4. **Verify Mechanical Limits:** Run `skills/threads-organic-growth-ja/scripts/check_copy_and_threads.py --mode note-article` to verify title <= 40 JP chars, takeaway H2s, and zero hygiene violations.

## 5. Quality Checks and Refusal Conditions

- **Title Budget Gate:** Hard fail if title > 40 Japanese characters.
- **Topic-Born Refusal Gate:** Hard HOLD if no real Friction Seed or brief is supplied.

## 6. Changelog and Fix Record

- **v0.8.0 (2026-12-29):** Hardened from Audit score 16/30 (missed Objective+Test gate, lacked primary citations in SKILL.md, and had zero evals). Grounded in Minto (2009), Schwartz (1966), Nielsen Norman Group (1997/1999), and Heath & Heath (2007). Added mechanical checker integration and `evals/note-long-form-article-ja/cases.yaml`.
