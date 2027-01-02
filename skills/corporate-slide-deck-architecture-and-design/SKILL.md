---
name: corporate-slide-deck-architecture-and-design
legacy_id: SK-SD-001
version: "1.1.4"
description: "Plans and designs corporate marketing slide decks with logic before visuals: storyline, action titles, conclusion lines on data pages, executive summary first, proof per slide, and layout chosen by logic. Outputs a slide-by-slide packet in Japanese Markdown. Use when planning or reviewing the structure of a corporate slide deck."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Corporate Slide Deck Architecture and Design (Universal Corporate Deck System)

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

- **Specific:** Architect a corporate marketing slide deck from decision logic before visuals (intake, 3 pre-design decisions, 5 premises, plain-text skeleton, horizontal storyline, vertical MECE proof, and logic-driven layouts) in a copy-pasteable Japanese Markdown Execution Packet.
- **Testable:** Output passes when (1) Slide 1..Sn action titles chain causally with `だから` / `なぜなら`, (2) executive summary and overall map appear first, (3) every price/comparison/schedule page has a standalone conclusion line, (4) an Assumption Ledger records every provisional value, and (5) missing approver/decision/evidence context either enters explicit Provisional Estimate Mode or holds on ambiguous objectives.
- **Achievable:** Complete single-pass structural packet ready for downstream `readable-slide-design-check`.
- **Consistent:** Preserves every existing procedure step and all `references/` rules verbatim.

## Primary Frameworks

1. **The Pyramid Principle & Action Titles** - Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed.), Financial Times Prentice Hall, 2009. *Governs:* executive-summary-first ordering, horizontal storyline causality (`だから` / `なぜなら`), and MECE vertical proof per slide.
2. **Data-Ink Ratio & Visual Integrity** - Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed.), Graphics Press, 2001. *Governs:* eliminating decorative clutter and selecting layouts strictly from logical relationships.
3. **Storytelling with Data** - Cole Nussbaumer Knaflic, *Storytelling with Data: A Data Visualization Guide for Business Professionals*, Wiley, 2015. *Governs:* standalone conclusion lines on data, pricing, comparison, and schedule slides.
4. **When Not to Use:** Do not use to audit already-rendered visual defects (route to `readable-slide-design-check` and `slide-visual-qa-loop-ja`).

## Framework Operational Gates (Mandatory Before Release)

1. **Minto Pyramid Principle Action-Title Gate**: Audit the Executive Summary and Slide 1..Sn titles. PASS: 1 governing thought stated first, supported by 3-5 MECE sections, and 100% of body slides use assertive action titles chaining with `だから` / `なぜなら`; FAIL: any slide uses a bare topic label (e.g., 'Q1 Results', '市場動向') or > 5 ungrouped sections. Library operating threshold (not from Minto): the 3-5 section range, 100% action-title coverage and > 5 ungrouped limit are library deck rules, not figures stated by Minto.
2. **Tufte Data-Ink Ratio Gate**: Inspect every slide's layout specification for non-data decoration. PASS: 0 decorative 3D effects, 0 redundant borders/gridlines, and <= 1 chart or structured visual per slide; FAIL: any decorative chartjunk or >= 2 competing visuals on one slide. Library operating threshold (not from Tufte): the <= 1 visual per slide limit is a library layout rule, not a figure stated by Tufte.
3. **Knaflic Storytelling-with-Data Takeaway Gate**: Audit every data, pricing, comparison, or schedule slide. PASS: 100% of quantitative slides carry a standalone conclusion line naming the single focal metric and highlight color; FAIL: any data slide presents a table/chart without a standalone takeaway line. Library operating threshold (not from Knaflic): the 100% takeaway coverage rule is a library completeness check, not a figure stated by Knaflic.

## Procedure
1. **Intake (max 3-4 plain-Japanese questions/turn)**: capture deck type, final approver, single decision ask, reading mode, and available evidence (or enter Provisional Estimate Mode).
2. **Lock 3 Pre-Design Decisions & 5 Premises**: define approver criteria, standalone pages, 1 factual champion line, scope, and "will not do" list.
3. **Draft Plain-Text Skeleton**: write 2-sentence reader/decision brief, 1 assertive sentence per slide, and 1 feedback question. **One-shot rule**: emit the skeleton with its feedback question and continue in the same response to the full Execution Packet, marking layouts `骨子確認前の仮配置`; revise from the skeleton if feedback changes it.
4. **Run Horizontal Storyline Test**: verify Slide 1..Sn titles connect with `だから` / `なぜなら`, place executive summary + overall map first, and apply executive contrast/causality.
5. **Run 10-Point Storyline-First Review**: classify every defect into `表現修正`, `論拠・要素不足`, or `構成やり直し` and resolve structural issues first.
6. **Build Vertical Proof & Logic-Driven Layouts**: verify MECE proof per slide, assign Section 4 layouts, enforce standalone conclusion lines on price/comparison/schedule pages, and apply Section 3 mode-matched density + Section 5 visual guardrails.
7. **Emit Execution Packet & Assumption Ledger**: output the copy-pasteable Japanese Markdown packet and route finished slides to `readable-slide-design-check`.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Dual-Mode Terminal Output (Markdown Default + Optional Visual Card).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v1.1.1 (2026-12-29)
- Objective: a failed deck is handed to the current failure-handling rule. Updated the active failure handoff in references/rules.md to delete-and-rebuild-rule v1.0.1. Fix record: the handoff still named v1.0.0.

### v1.1.0 (2026-12-29)
- Operationalized Minto Pyramid (3-5 MECE + 100% action titles), Tufte Data-Ink (0 chartjunk, <= 1 visual/slide), and Knaflic Takeaway (100% standalone conclusion lines) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Minto 2009; Tufte 2001; Knaflic 2015), and `evals/corporate-slide-deck-architecture-and-design/cases.yaml` + `assertions.json`.
- Preserved all existing Procedure steps and `references/` files verbatim. Retired rules: none.
