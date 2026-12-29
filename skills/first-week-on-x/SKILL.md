---
name: first-week-on-x
legacy_id: SK-GROWTH-X
version: "0.5.0"
description: "Plan and finish the first week on X for a marketing team or business: channel-fit verdict, profile, pinned post, three launch posts, five reply phrases, and sustainable cadence grounded in Mental Availability, CEPs, and Awareness Stages. Use when starting or resetting an X account. Do not use for ongoing weekly calendars (use weekly-social-content-loop) or single-post cutting (use x-single-posts-en/je)."
---

# The First Week on X, Finished

## 1. Objective and Test (STAC)

- **Specific Objective:** Produce a complete, sustainable Week 1 X launch packet that earns initial Mental Availability with the target buyer's real Category Entry Points (CEPs) without over-promising follower growth or exceeding the operator's weekly hours.
- **Testable Pass/Fail Gate:**
  1. Channel-fit verdict is explicitly justified from buyer presence and operator capacity (not an automatic "yes").
  2. Every post and the pinned post anchors on a named Category Entry Point and matches Eugene Schwartz Awareness Stages 1 to 3 (never assumes Stage 5 brand familiarity on Day 1).
  3. Profile, pinned post, and three launch posts all respect X length limits and zero unverified claims.
  4. Weekly workload fits the operator's stated hours with an explicit stop/review metric locked before publishing.
  5. **Refusal condition:** Refuse to generate posts if the business's target buyer, core offer, or realistic weekly hours are missing or contradictory, or if the prompt demands follower guarantees or automated spam replies.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Mental Availability and Category Entry Points (CEPs)**
   - **Primary Sources:** Byron Sharp, *How Brands Grow: What Marketers Don't Know* (Oxford University Press, 2010); Jenni Romaniuk, *Better Brand Health: Measures and Metrics for a How Brands Grow World* (Oxford University Press, 2023), Ehrenberg-Bass Institute.
   - **Application:** New accounts have near-zero mental availability. Week 1 posts must link the brand to concrete buying situations (CEPs: when, where, why a buyer notices a problem), not internal product announcements or vanity slogans. Reach light category buyers rather than preaching only to existing fans.
2. **Five Stages of Market Awareness**
   - **Primary Source:** Eugene M. Schwartz, *Breakthrough Advertising* (Prentice-Hall, 1966).
   - **Application:** Cold X readers are at Stage 1 (Unaware) or Stage 2 (Problem Aware). Pinned posts and launch posts must open with the buyer's recognized problem or work friction before naming the solution or brand.
3. **Reciprocity and Earned Attention**
   - **Primary Source:** Robert B. Cialdini, *Influence: The Psychology of Persuasion* (Harper Business, 1984; rev. ed. 2021).
   - **Application:** Early replies and threads earn attention by giving concrete, immediately useful answers to live questions in the buyer's feed rather than asking for follows or links on Day 1.
4. **When Not to Use:** Do not use when the target buyers are absent from X, when the operator has fewer than 2 hours per week and cannot sustain manual engagement, or for automated reply bots.

## 3. Input and Output Contract

### Required Inputs
- **Business summary:** Name, market/geography, what is sold, and price range (or "not supplied").
- **Target buyer and 2+ real customer questions/problems (CEPs):** Exact situations that trigger a search or purchase.
- **Operator weekly hours:** Honest hours available per week for drafting and manual replies.
- **Optional:** Existing voice rules, Perception Flow Model stage target, Brand Holotype Model anchor.
- **Missing-Input Rule:** If target buyer, offer, or weekly hours are missing, stop and return a targeted 3-question intake list. Never invent prices, testimonials, or customer numbers.

### Required Output Packet (7 Sections)
1. **Channel-Fit Verdict:** One plain-language Go / Hold / No-Go sentence backed by buyer presence and operator hours.
2. **Profile Block (Ready to Paste):** Bio (<= 160 chars) stating who it helps, which CEP it solves, and one concrete proof point; zero buzzwords.
3. **Pinned Post:** Stage 2 Problem-Aware opening, clear value promise, and one low-friction next step.
4. **Three Launch Posts (CEP-Mapped):** Each labeled with its target CEP, Schwartz Awareness Stage (1 to 3), weighted character check (<= 280 weighted chars for standard X), and one concrete observable fact or example.
5. **Five Reply-Search Phrases + Two Sample Replies:** Queries to find real buyers asking category questions, plus helpful non-pitch replies.
6. **Sustainable Weekly Cadence:** Exact post and reply count bounded by operator hours (never 9 posts/day).
7. **Pre-Locked Week 1 Review Metric:** One observable signal (e.g., profile visits per impression, substantive replies from target buyers) written before posting.

## 4. Execution Steps

1. **Run the Fit Gate:** Evaluate whether the buyer uses X for category discovery and whether operator hours support manual participation. If No-Go, stop at Section 1 and recommend a higher-fit channel.
2. **Map 3 Category Entry Points:** Translate customer questions into specific situations (trigger, frustration, desired relief).
3. **Draft Profile and Pinned Post:** Write for a cold Stage 2 reader who has never heard of the brand. Lead with the buyer's problem, not the company's history.
4. **Draft 3 Launch Posts:**
   - Post 1 (Problem Recognition, Stage 2): Name a recurring work/buying friction with one specific example.
   - Post 2 (Practical Relief, Stage 2 to 3): Share one immediately usable checklist, number, or distinction.
   - Post 3 (Proof of Fit, Stage 3): Show how the offer handles one concrete edge case or common buyer objection.
5. **Build Reply Radar:** Write 5 search queries targeting real buyer questions and 2 helpful replies with zero unsolicited links.
6. **Lock Cadence and Review Metric:** Match volume to hours and lock the Week 1 observable before publishing.

## 5. Quality Checks and Refusal Conditions

- **Framework Fidelity Check:** Every post names its CEP and Schwartz stage; no Stage 5 brand-first bragging.
- **Honesty Check:** Zero invented metrics, zero follower guarantees, zero automation scripts.
- **Mechanical Check:** Run `skills/social-hook-test/scripts/check_social_packet.py` on JSON packet drafts to verify weighted character limits and bare-link rules.
- **Supporting References:** See `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 6. Changelog and Fix Record

- **v0.5.0 (2026-12-29):** Hardened from Audit score 8/30 (missed Objective+Test gate, missing primary framework citations, and zero evals). Rebuilt objective-first with Ehrenberg-Bass Mental Availability/CEPs (Sharp 2010; Romaniuk 2023), Schwartz Awareness Stages (1966), and Cialdini Reciprocity (1984/2021). Added explicit I/O refusal contract and `evals/first-week-on-x/cases.yaml`.
