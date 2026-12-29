---
name: threads-organic-growth-ja
version: "1.1.0"
description: "Plan and check organic Japanese Threads posts and weekly slot plans grounded in Ehrenberg-Bass Mental Availability, Jonah Berger STEPPS, and Cialdini Reciprocity. Enforces <= 500 char cap, at most 1 topic tag, link-free multi-part threads, and format triage rejecting verbatim X cross-posts and bare link drops. Holds if required inputs are missing. Use for Japanese Threads planning. Do not use for X posts (use x-single-posts-je or first-week-on-x)."
---

# Threads Organic Growth (Japanese) / Threadsオーガニック成長設計（日本語）

## 1. Objective and Test (STAC)

- **Specific Objective:** Plan and draft organic Japanese Threads posts that earn conversational replies and reach light category buyers (Mental Availability) through Threads-native formats rather than lazy X cross-posts or bare link drops.
- **Testable Pass/Fail Gate:**
  1. Every post fits Threads' 500-character limit and uses **at most 1 topic tag** (never hashtag stuffing).
  2. Format triage rejects verbatim X cross-posts (text similarity >= 85% to a supplied X draft) and rejects bare link drops with no standalone native value.
  3. Every post anchors on a named Ehrenberg-Bass Category Entry Point and at least one Jonah Berger STEPPS share/reply driver (Practical Value, Social Currency, or Stories).
  4. Multi-part threads stay link-free in the opener and close with a genuine, low-friction reply prompt (Cialdini Reciprocity).
  5. **Refusal condition:** Hold if target audience, Category Entry Point, or weekly objective is missing; refuse verbatim X cross-posts, > 1 topic tag, or bare URL drops.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Mental Availability, Reach, and Category Entry Points**
   - **Primary Sources:** Byron Sharp, *How Brands Grow* (Oxford University Press, 2010); Jenni Romaniuk, *Better Brand Health* (Oxford University Press, 2023), Ehrenberg-Bass Institute.
   - **Application:** Threads' algorithmic feed surfaces posts to non-followers (light category buyers). Build reach by linking posts to universal buyer situations (CEPs) rather than insider jokes only loyal followers decode.
2. **STEPPS Contagion and Conversation Drivers**
   - **Primary Source:** Jonah Berger, *Contagious: Why Things Catch On* (Simon & Schuster, 2013).
   - **Application:** Drive organic replies and reposts via Practical Value (immediately useful checklists/distinctions), Triggers (daily work moments), and Stories (specific workplace friction scenes).
3. **Reciprocity and Conversational Norms**
   - **Primary Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion* (Harper Business, 1984; rev. ed. 2021).
   - **Application:** Give complete, usable value inside the Threads post itself before inviting replies; never extract clicks with hollow link teasers.
4. **When Not to Use:** Do not use for X posts (`first-week-on-x`, `x-single-posts-je`), automated posting, or paid Threads ads.

## 3. Input and Output Contract

### Required Inputs (Gated by Readiness)
- **Target Japanese audience & Category Entry Points (CEPs):** Who the post reaches and what daily work situation triggers attention.
- **Core message & verified proof/observation** (and any parallel X post text, if cross-channel, to run the anti-verbatim check).
- **Weekly slot objective & capacity** (drafts only; never auto-publishes).
- **Missing-Input Rule:** If audience, CEP, or verified point is missing, **HOLD** and ask for the missing inputs.

### Required Output Contract
1. **Format Triage Verdict:** Selected native format (Conversational Single, Link-Free Multi-Part Thread, Carousel Prompt, or Reply-Starter) + anti-verbatim/anti-bare-link PASS check.
2. **Threads Post Drafts (Japanese):** Each <= 500 chars, <= 1 topic tag, named CEP + Berger STEPPS driver, and zero bare link drops.
3. **Reply-Handling Plan:** 2 sample follow-up replies that deepen conversation with zero hard pitch.
4. **Mechanical Check Output:** Pass/fail from `scripts/check_copy_and_threads.py --mode threads`.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Gate Required Inputs:** Confirm audience, CEP, and verified observation exist; otherwise HOLD.
2. **Run Format Triage:** Reject any request to paste an X post verbatim or drop a bare link; reframe for conversational Threads discovery.
3. **Draft Native Japanese Copy:** Open with a relatable work trigger (CEP + Berger Practical Value/Story), keep <= 500 chars, add at most 1 topic tag, and end with a concrete reply invitation.
4. **Run Mechanical Validator:** Execute `python3 skills/threads-organic-growth-ja/scripts/check_copy_and_threads.py --mode threads <packet.json>`.

## 5. Quality Checks and Refusal Conditions

- **Anti-Verbatim Gate:** Hard fail if Threads draft is >= 85% identical to a supplied X post.
- **Tag & Link Gate:** Hard fail if topic tags > 1, char count > 500, or opener contains a bare external URL.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Sharp (2010), Romaniuk (2023), Berger (2013), and Cialdini (1984/2021). Added mechanical validator `scripts/check_copy_and_threads.py`, unit tests, and `evals/threads-organic-growth-ja/cases.yaml`.
