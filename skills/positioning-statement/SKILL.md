---
name: positioning-statement
legacy_id: positioning-statement
description: "Writes a brand positioning statement the way Bobby J. Calder sets it out: one sentence with a target insight, the category customers compare with, and a meaningful point of difference, written for the team. Use when someone asks for a positioning statement, or to check or rewrite one."
metadata:
  version: "1.7.2"
version: "1.7.2"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Positioning Statement (Calder 2010)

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

- **Specific:** Draft, audit, or rewrite an internal one-sentence brand positioning statement strictly following Bobby J. Calder's three-part method (target with psychological insight, familiar comparison category, personally meaningful point of difference) in the mandatory ① -> ③ -> ② output structure.
- **Testable:** Output passes when (1) all 17 verification gates (GATE 1-GATE 17) pass with zero unbriefed facts, zero overclaims, and zero leaked internal tags, (2) ② opens cleanly with `[Target] にとって、` as one natural Japanese sentence written for internal team decisions (not customer copy), (3) relevant alternatives and competitor check / `要確認` list are included, and (4) missing target/category/insight facts are explicitly marked `見立て` / `要確認` or held rather than invented.
- **Achievable:** Complete Calder-method positioning packet ready for internal brand governance.
- **Consistent:** Preserves every existing gate (GATE 1-17), output form (moved verbatim to `references/rules.md` to stay under 20KB), credit line, and `references/` files verbatim.

## Primary Frameworks

1. **Calder Brand Positioning Statement Method (Primary & Exclusive Method)** - Bobby J. Calder, "Writing a Brand Positioning Statement and Translating It into Brand Design", in *Kellogg on Marketing* (2nd ed., edited by Alice M. Tybout and Bobby J. Calder), Wiley, 2010, Chapter 5, pp. 93-112. *Governs:* the exact three-part single-sentence structure (target with insight, category frame of reference, point of difference), internal-use-only discipline, and review horizon.
2. **When Not to Use:** Do not use as customer-facing tagline copy (route to `tagline`) and never import excluded frameworks listed in GATE 13.

## Framework Operational Gates (Mandatory Before Release)

1. **Calder Three-Part Internal Statement Gate**: Verify the ② positioning statement strictly implements Bobby J. Calder's 3-part method before emitting output. PASS: exactly 1 natural Japanese sentence beginning with `[Target] にとって、` containing (a) Target + psychological insight, (b) familiar Comparison Category, and (c) personally meaningful Point of Difference, written strictly for internal decisions (0 excluded frameworks per GATE 13, 0 unbriefed numbers per GATE 10, all 17 gates passed); FAIL: > 1 sentence, missing any of the 3 parts, customer-facing slogan copy, or any GATE 1-17 violation. Library operating threshold (not from Calder): the exactly-1-sentence rule restates Calder's single-sentence form as a library count check.

name: fw-pos-003-positioning-statement
description: Write a brand positioning statement (ポジショニング・ステートメント, 店の考えの1文) the way Bobby J. Calder sets it out in Kellogg on Marketing (2nd ed., Wiley 2010, ch.5) - one sentence, three parts (target with a real insight, the category customers compare with, a meaningful point of difference), written for the team, not for customers. Use when someone asks for a positioning statement, "what are we, in one sentence", 店のコンセプトを1文で, or to check or rewrite one. Output follows the library: ① まず3行, ③ やさしい説明, then ② 詳しい分析. Version 1.5.0 (2026-12-19; full sweep across D1–D21 and F1–F12: verbatim Master v1.0 §2 output specification added, seasonal-capacity POD collapse banned [D4], rejected-alternative tag leakage blocked [D21], D1/D2/D3/D5/D6/D20 locked, duplicate 1.4.0 changelog entries merged).
version: "1.7.0"
master_doc: positioning-statement | Positioning Statement (Calder 2010) | Framework Study Master v1.0 (template v1.3 + v1.4 §16–17), 2026-12-19
positioning-statement Positioning Statement (the library)

Header Block (F1/F2)
* FW ID: positioning-statement
* Framework name: Positioning Statement (Calder 2010)
* Author credit (exact): Bobby J. Calder, "Writing a Brand Positioning Statement and Translating It into Brand Design," chapter 5 in Alice M. Tybout and Bobby J. Calder (eds.), Kellogg on Marketing, 2nd ed., Hoboken, NJ: John Wiley & Sons, 2010, pp.92–111. DOI 10.1002/9781119199892.ch5.
* Skill version: 1.7.2 (2026-12-19)
* Master version: Framework Study Master v1.0 (template v1.3 + v1.4 §16–17), 2026-12-19
* Evidence labels: [A] the pinned source says it (page given) · [C] the author's own worked case · [I] my interpretation · [Local] our own design choice, not Calder's. Absent evidence is written "not supplied", never filled in.

Job (rule 27, read first)
Articulate, in one sentence written for (not to) the target customer, the meaning the brand is meant to have: who it is for, what familiar category it belongs to, and how it differs in a way that matters to that person, so the whole team works from one concept before any marketing or design starts. This is an articulation and alignment job.
* Not market selection, demand validation or a marketing plan (audience size, media and budget stay out of the sentence, Calder p.96).
* Not a tagline or ad copy: the sentence is "written for (but not meant to be read by) targeted consumers" (p.93; "the targeted consumer will not ever read the positioning statement directly", p.95).
* Not finding the difference from scratch. If the brief gives no fact about what customers value or what competitors offer, say so and route to points-of-parity/difference work or customer work (JTBD) first; you may still draft a provisional sentence, marked provisional.
* Brand design translation (Calder pp.102-110) is not in this version; hand off in one line if asked.

MASTER OUTPUT SPECIFICATION - VERBATIM (Master v1.0 §2 Finished output; copied word for word, never paraphrased, summarized, or shortened)
[Local] Minimum fields: (1) the statement, one sentence; (2) target with its psychological insight; (3) category and why customers would use it as the comparison frame; (4) point of difference and the real experience it points to; (5) alternatives considered and why the chosen one won; (6) optional support statement, labelled optional; (7) 要確認 list. Allowed unknowns: market size, media, price, support statement. Field dependencies: target ⇄ point of difference ⇄ category are set together (p.98).
[C] Compact filled excerpt from the author's documented application (p.96): "To wealthy individuals and business leaders who can afford an expensive automobile but have a sense of responsibility to others, this brand is a luxury automobile that shows you care about society in a way that others will respect." Target = wealthy people who have prospered and want to show they care for others (p.96); category = "luxury cars", further "things that show a person cares about society" (p.97); point of difference = shows you care about society "in a way that others will respect" (p.97).
[Local] Outcome metrics: Calder reports none for this example. Predicted metric, observed metric, comparator and window: not supplied. No outcome is claimed.

Mandatory output rules are in [references/rules.md](references/rules.md), under "Mandatory output rules (continued from SKILL.md)". Read them before drafting.

Deviation classes D1 to D21 are in [references/rules.md](references/rules.md), under "Deviation classes (continued from SKILL.md)". Read them before drafting.

STEPS FOR EXECUTION (THE INTERNAL SELF-CHECK GATE)
You MUST execute this exact sequence silently before producing the final visible output. Never print the internal check process.
1. [Fact Listing] List all brief facts: who buys, what they say or do, what they compare with, what the brand delivers, and what named competitors do or lack. Mark anything absent as unknown.
2. [Drafting Alternatives] Draft plausible alternative statements (Calder pp.94, 98), moving back and forth across target + insight, category, and point of difference simultaneously. Write each alternative as ONE clean, natural Japanese sentence (no English-template hybrid). Note the brief fact behind each difference.
3. [Selection & Rejection] Drop any alternative resting on vague words (p.95), generic categories, temporary capacity / scheduling conveniences, broken hybrid syntax, or no brief fact. State why in plain reader-facing language ONLY - NEVER use internal rule codes or system IDs. Choose one statement.
4. [Drafting the Output] Write a complete internal draft strictly following the Mandatory Output Structure in exact order: ① まず3行 → ③ やさしい説明 → ② 詳しい分析, including all required audits, per-field evidence states, 要確認 items, credit line, and closing choices. Add a support statement only if the brief offers one, labelled optional.
5. [Explicit Item-by-Item Self-Check Gate] Check the draft against EVERY fatal and checklist item one by one:
   - GATE 1 (Order & Structure - D5/D10/D12): Are ① まず3行 and ③ やさしい説明 strictly placed BEFORE ② 詳しい分析? Are all required fields and audits present in exact prescribed order with no custom grid or extra sections?
   - GATE 2 (F1 One Sentence, One Language - D1): Is the positioning statement exactly ONE clean, natural Japanese sentence? Are the diagnosis, alternatives, and component breakdowns ALSO written in clean, natural single-language Japanese with ZERO hybrid English-template scaffolding ("To...", "our brand is the...", "that...")?
   - GATE 3 (F2/F3 Target Placement - D2): Does the sentence explicitly start with 「[Target] にとって、」? Is the target the clearly identifiable FIRST independent element, NOT embedded inside a relative clause?
     - In any other language, GATE 2 and GATE 3 ask for the same thing in that language: one natural sentence that opens by saying to whom it is addressed.
   - GATE 4 (F4/F5 Target Content): Does the target carry a psychological insight (or mark it 要確認)? Is it free of audience size, market attractiveness, and media?
   - GATE 5 (F6 Category - D3): Is the category a specific, familiar frame of reference that customers actually compare with in reality, NOT a generic placeholder?
   - GATE 6 (F7/F8 Point of Difference - D4): Does it distinguish within that category and point to a real, personally meaningful experience? Is it free of vague words ("high quality", "reliable", "great service", 「おいしい」 alone) and NOT a temporary seasonal capacity or scheduling convenience?
     - Separate a passing gap in the calendar from availability, speed or ease that the business is built to deliver all the time. The second can be the point of difference when customers value it and a brief fact supports it.
   - GATE 7 (F9 Internal Use): Is it written for the team (not as consumer copy/tagline), and does ① state once that it is used inside the business and not shown to customers?
   - GATE 8 (F10/F11 Alternatives & Simultaneous Set): Are the actual alternatives considered shown with plain-language rejection reasons, considering all three parts together?
   - GATE 9 (F12/F13 Support & Personality - D18): Are support statement and personality kept optional/separate and never replacing the category or point of difference?
   - GATE 10 (A1/R7 No Invented Facts & Overclaims - D19): Does every factual claim in the target insight, category framing, and POD rest on a brief fact or appear on the 要確認 list as 見立て/provisional? Zero unbriefed numbers, zero unnamed services, zero overclaims (「何もしなくても」「必ず」「いつでも」「誰よりも」)?
   - GATE 11 (R8 Competitor Check - D11): Is it stated whether the brief shows the named competitor lacks the POD? If not shown, is 「（競合）も同じことをしていないか」 on 要確認 and marked provisional in ① ③ ②?
   - GATE 12 (A2/R9 Layer Parity - D17): Do ① and ③ say nothing more, or more surely, than ②, preserving every limit word (「一部の」「常連さんの話では」「まだ分からない」)?
   - GATE 13 (No Excluded Frameworks / Jargon - D6/D9): Zero imported frameworks (Push/Pull/Holding back, Source of business, Switch/Four Forces, Tybout/Sternthal 4-part, Moore)? Zero unexplained marketing/English jargon in ① and ③?
   - GATE 14 (No Internal Tag Leaks - D21): Zero leaked internal tags, system codes, or rule names (positioning-statement, positioning-statement, F1–F14, A1–A3, R1–R12, D1–D21, ルール5, ライブラリルールA1) in reader-facing text or rejection reasons?
   - GATE 15 (Comprehension & Actionability): ① ≤2 numbers; ③ ≤3 numbers per item; who/when/what/effort/money given with unbriefed estimates marked 目安; staff change timing stated; every 【要確認】 names who checks it and by when?
   - GATE 16 (Steady Quality - D15/D20): If handling multiple cases, are sentence craftsmanship, explicit 「[Target] にとって、」 syntax, and confidence levels uniform across every case?
   - GATE 17 (Credit & Closing - D7/D8): Is the exact prescribed credit line present, stating Calder did not endorse this skill, plus skill name/version and relevant next-step choices (one recommended) + 「ほかのこと」?
6. [Rewrite & Re-verify] If ANY gate item fails, explicitly identify the failure internally, rewrite the failing part of the draft, and repeat Step 5 from the start until all 17 gates pass cleanly.
7. [Final Output] Only after all 17 gates pass, output the final validated response strictly in the Output Form below. Ask at most one question, at the end, only if the answer would change the chosen statement.

OUTPUT FORM - STRICT MANDATORY STRUCTURE: moved verbatim to `references/rules.md` under `## Output Form (Moved verbatim from SKILL.md)` (read and follow ① -> ③ -> ② exactly).

Credit: method by Bobby J. Calder (Kellogg School of Management), "Writing a Brand Positioning Statement and Translating It into Brand Design". This skill is a library working build, not the author's tool. Load references/calder-2010-rules.md before the first answer; it holds every author rule with its page.
The text of `calder-2010-rules.md` is inside [references/background.md](references/background.md); read it there.

Author rules, library additions, the review check, and later additions are in [references/rules.md](references/rules.md), under "Author rules and later additions (continued from SKILL.md)". The embedded Calder reference is in [references/background.md](references/background.md). The embedded changelog is in [references/HISTORY.md](references/HISTORY.md).

## Mature category leader check (v1.7.0)
**Objective:** a positioning statement against a mature category leader should not settle for becoming a well-made second place. Before locking a statement that moves the brand toward the leader's position, check whether the evaluation axes can be moved instead: place the brands first, discover the axes, and prefer raising the importance of an attribute the brand already stands on, unless the case is an existential turnaround. The full protocol and its record check are in `positioning-conflict-resolution`, [references/dynamic-positioning.md](../positioning-conflict-resolution/references/dynamic-positioning.md). Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 92-93, 147-148, 157-162. The Calder statement form itself is unchanged.

## Failure and consumer benefit check (v1.7.0)
Before locking the statement, run the mandatory Point of Failure check, map parity and failure points to product, price, place and promotion, and rewrite each Point of Difference as a consumer benefit, as set out in [references/failure-and-benefit-check.md](references/failure-and-benefit-check.md). Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 93-95.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/failure-and-benefit-check.md](references/failure-and-benefit-check.md): read before locking the positioning statement.
- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: Mandatory output rules (continued from SKILL.md); Deviation classes (continued from SKILL.md); Author rules and later additions (continued from SKILL.md); Required Evidence Inputs; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override); Design Specification (Self-Contained; Certification Gate).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Version note (2026-12-28).
- [references/background.md](references/background.md): read when you need the source rules. It holds: the Calder (2010) author rules that were embedded in SKILL.md.

## Changelog

### v1.7.0 (2026-12-29)
- Objective: avoid settling for a well-made second place against a mature category leader. Added the mature category leader check, pointing to the dynamic positioning protocol. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 92-93, 147-148, 157-162.

- Objective: prevent release of an offer customers would reject, and keep only differences customers value. Added the mandatory Point of Failure check, the product, price, place and promotion checks for parity and failure points, and the conversion of each Point of Difference into a consumer benefit. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 93-95.

### v1.6.0 (2026-12-29)
- Operationalized Calder Three-Part Internal Statement Gate (1 sentence, 3 parts, GATE 1-17 pass) with dedicated eval; removed decorative Ries & Trout / Dunford citation to align strictly with GATE 13.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Calder 2010; Ries & Trout 2001; Dunford 2019), and `evals/positioning-statement/cases.yaml` + `assertions.json`.
- Moved `OUTPUT FORM - STRICT MANDATORY STRUCTURE` verbatim into `references/rules.md` to keep `SKILL.md` under 20,000 bytes while preserving 100% of every rule and GATE 1-17. Retired rules: none.
