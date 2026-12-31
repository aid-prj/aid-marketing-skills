---
name: slide-quality-review-simulator-ja
version: "1.1.2"
description: "Strictly model-agnostic, tool-agnostic Japanese executive presentation craft reviewer simulator. Audits any slide deck or slide outline (PowerPoint, Google Slides, Keynote, PDF, rendered images, or Markdown blueprint) through a rigorous 3-second executive scan, 7-dimension 35-point rubric, instant red-flag triggers, slide-by-slide Before-to-After tear-down, and surgical rewrite loop until PASS before delivery."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Slide Quality Review Simulator (日本語プレゼン資料 厳格レビュー・シミュレーター)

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

## Objective and Test (STAC)

- **Specific:** Simulate a strict Japanese executive reviewer on any reviewable slide deck or outline using a 3-second executive scan, 7-dimension 35-point rubric, instant red-flag triggers, and Before-to-After surgical rewrite loop until PASS.
- **Testable:** Output passes when (1) every score cites observable slide evidence from the supplied deck, (2) all instant red flags are checked, (3) every failing slide receives a concrete Before-to-After tear-down, and (4) an uninspectable or missing deck triggers an immediate refusal/HOLD with zero fabricated scores.
- **Achievable:** Model-agnostic and tool-agnostic executive craft review grounded solely in inspectable slide artifacts.
- **Consistent:** Preserves every existing Input/Output/Failure contract and `references/` rubric verbatim.

## Primary Frameworks

1. **The Pyramid Principle (Executive Scan & Top-Down Logic)** - Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed.), Financial Times Prentice Hall, 2009. *Governs:* the 3-second executive scan and top-down claim-evidence clarity.
2. **Verification Checklists & Red-Flag Discipline** - Atul Gawande, *The Checklist Manifesto: How to Get Things Right*, Metropolitan Books, 2009. *Governs:* instant red-flag triggers that catch fatal executive defects before delivery.
3. **Storytelling with Data** - Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals*, Wiley, 2015. *Governs:* scoring data-slide focus, takeaway clarity, and Before-to-After tear-downs.
4. **When Not to Use:** Do not score a deck that cannot be inspected (no file, outline, or rendered images); hold and request inspectable slides.

## Framework Operational Gates (Mandatory Before Release)

1. **Minto Pyramid 3-Second Executive Scan Gate**: Test Slide 1 and each section opener in 3 seconds. PASS: governing recommendation and decision ask are explicit on Slide 1 and every section opener states 1 assertive claim backed by 3-5 MECE proof points; FAIL: Slide 1 omits the decision ask or uses topic-only headers. Library operating threshold (not from Minto): the 3-second scan timer and 3-5 proof-point range are library review limits, not figures stated by Minto.
2. **Gawande Verification Checklist Red-Flag Gate**: Run all instant red-flag items before summing rubric points. PASS: 0 red flags triggered across the deck (no missing decision ask, no unbacked numbers, no unreadable dense slide); FAIL: >= 1 instant red flag triggered -> deck automatically fails executive PASS regardless of raw point sum. Library operating threshold (not from Gawande): the >= 1 red-flag trigger is a library rule, not a count stated by Gawande.
3. **Knaflic Data-Storytelling Focus Gate**: Inspect every quantitative slide for focal emphasis and takeaway clarity. PASS: 100% of chart/table slides highlight 1 focal data series/cell and state its business implication in the header; FAIL: any raw data dump lacking visual focus or implication. Library operating threshold (not from Knaflic): the 100% focal-highlight coverage rule is a library completeness check, not a figure stated by Knaflic.
Before the gates run, state what this deck is for and what its reader should know, believe, decide or do afterwards. Where the deck asks for no decision, read "decision ask" and "recommendation" in every gate as that intended result, and test for it just as strictly.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The slide deck or outline, rendered or in a reviewable form.

**Outputs**
- A score on the executive review rubric, red flags, and slide-by-slide fixes.

**Failure behaviour**
- If the deck cannot be inspected, do not score it. A score without the slide evidence is not a result.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Dual-Mode Terminal Output (Markdown Default + Optional Visual Summary).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Minto 3-Second Scan, Gawande Red-Flag Checklist (0 red flags), and Knaflic Data-Storytelling Focus gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Minto 2009; Gawande 2009; Knaflic 2015), and `evals/slide-quality-review-simulator-ja/cases.yaml` + `assertions.json`.
- Preserved all existing contracts and `references/` files verbatim. Retired rules: none.
