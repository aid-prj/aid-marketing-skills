---
name: x-long-form-article-ja
version: "1.1.0"
description: "Draft and package a native Japanese X long-form Article with a 5-Card visual summary for Japanese corporate marketers, grounded in Minto Pyramid/SCQA, Schwartz Awareness Stages, and NN/g scanning readability. Enforces composer-access verification (HOLD if unverified), zero bare external links in main post/first self-reply, and manual publishing. Use for flagship Japanese X Articles; not for single posts or Note articles."
---

# X Long-Form Article and 5-Card Hybrid (Japanese Corporate Marketers)

## 1. Objective and Test (STAC)

- **Specific Objective:** Package a flagship native Japanese X Long-Form Article and 5-Card visual summary hybrid that a busy Japanese corporate marketer can scan on mobile in under 90 seconds, grasp the core argument immediately, and act on one concrete workflow takeaway without being pushed off-platform by a bare external link.
- **Testable Pass/Fail Gate:**
  1. **Composer Access Gate:** Dated verification of X Article composer access on the target account is present; if unverified, status is `HOLD: Research Required` with an explicit fallback packet (Note + X pair or 5-Card carousel).
  2. **SCQA & Pyramid Structure:** Article opens with Situation, Complication, Question, Answer (Minto SCQA) inside the first screen, and every H2 heading states a takeaway rather than a vague topic label.
  3. **Link-Placement & Manual-Publish Compliance:** Zero bare external Note/blog URLs in the main X post and first self-reply; publishing mode is 100% manual.
  4. **Mobile Scannability (NN/g):** Short paragraphs (<= 3 lines on mobile), concrete numbers/examples, and a 5-Card summary where each card carries one single claim.
  5. **Refusal condition:** Refuse to output a "Ready to Publish" packet if composer access is unverified, if a bare external link appears in the main post or first self-reply, or if the opening fails to state the reader's problem and answer.

## 2. Field-Proven Frameworks (Primary Sources)

1. **The Pyramid Principle and SCQA Opening**
   - **Primary Source:** Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed., Financial Times Prentice Hall, 2009).
   - **Application:** Busy corporate readers read top-down. Open with SCQA (shared Situation, concrete Complication, implicit Question, clear Answer) and group supporting arguments into MECE sections with governing-thought headings.
2. **Five Stages of Market Awareness**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** X feed readers encountering a flagship article are typically Stage 2 (Problem Aware) or Stage 3 (Solution Aware). Anchor the headline and lead in the corporate marketer's daily bottleneck before introducing the framework.
3. **Web Scannability and F-Pattern Reading**
   - **Primary Source:** Jakob Nielsen, *Designing Web Usability* (New Riders, 1999) and Nielsen Norman Group (NN/g) Eyetracking and Concise Web Writing studies (1997 to 2020).
   - **Application:** Users scan rather than read word-for-word on screens. Front-load meaning in the first two words of every heading and bullet, keep paragraphs concise, and pair prose with scannable 5-Card visual summaries.
4. **When Not to Use:** Do not use for short single posts, automated posting pipelines, or accounts without verified X Article composer access (unless outputting the explicit HOLD + fallback packet).

## 3. Input and Output Contract

### Required Inputs
- **Core thesis and verified evidence** (real friction seed, observed numbers, or worked example).
- **Target Japanese corporate marketer segment** and Perception Flow Model stage served.
- **X Article Composer Access Verification:** `verified (YYYY-MM-DD)` or `unverified`.
- **Optional:** Brand voice guide, 5-Card visual token specs.
- **Missing-Input Rule:** If core thesis/evidence is missing, stop and ask. If composer access is missing or `unverified`, do not fabricate access; emit `HOLD: Research Required` plus the fallback route.

### Required Output Contract (7-Field Execution Packet)
1. **Access & Compliance Gate Status:** `READY (Manual Publish Only)` or `HOLD: Research Required` + fallback route.
2. **SCQA Article Brief:** Situation, Complication, Question, Answer, target Schwartz stage, and STAC reader outcome.
3. **Native X Article Draft (Japanese):** Takeaway H2 headings, mobile-scannable paragraphs (<= 3 lines), concrete worked example, and one clear next step.
4. **5-Card Visual Summary Spec:** Card 1 (Hook/Complication), Cards 2 to 4 (3 MECE governing points with one number or contrast each), Card 5 (Concrete next action).
5. **Main X Launch Post + First Self-Reply:** Native teaser + value summary with **zero bare external Note/blog links** in either slot; weighted length <= 280 chars.
6. **Dual-Audience Markdown Twin:** Clean Markdown summary of any framework diagram for human accessibility and AI parsing.
7. **Manual Publish Checklist:** Pre-publish verification items (mobile preview, link check, zero emoji if required by brand overlay).

## 4. Execution Steps

1. **Check Composer Access First:** If unverified, set Field 1 to `HOLD: Research Required` and specify the fallback path before drafting.
2. **Build the Minto Pyramid:** Lock the SCQA opening and 3 MECE governing points before writing prose.
3. **Draft for Mobile Scanning (NN/g):** Write concise Japanese paragraphs, front-load every H2 with the conclusion, and strip abstract corporate jargon.
4. **Distill the 5-Card Hybrid:** Compress each governing point into one visual card (headline <= 18 JP chars, body <= 45 JP chars per card).
5. **Draft Launch Post & First Self-Reply:** Verify zero bare external links in both slots and run `skills/social-hook-test/scripts/check_social_packet.py`.

## 5. Quality Checks and Refusal Conditions

- **Composer Gate:** Hard fail if marked READY without a dated verification record.
- **Zero-Bare-Link Gate:** Hard fail if `https://note.com` or any bare external URL appears in the main X post or first self-reply.
- **Pyramid Gate:** Hard fail if H2 headings are generic labels ("はじめに", "まとめ") instead of takeaway statements.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, no primary framework citations, and zero evals). Grounded in Minto Pyramid/SCQA (2009), Schwartz Awareness Stages (1966), and Nielsen Norman Group scanning readability (1999). Added mechanical bare-link/length checker integration and `evals/x-long-form-article-ja/cases.yaml`.
