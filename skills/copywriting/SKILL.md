---
name: copywriting
legacy_id: FW-CN-009
version: "0.2.1"
description: "Write or improve marketing copy for a page, unit by unit, after Corey Haines's copywriting skill: diagnosis, claims that can be supported, headline and button options. Use for web pages, ads and product text. To correct a finished text, use copy-editing."
---

# Copywriting, skill

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Write or improve marketing copy unit by unit (diagnosis line, claim and gap ledger, unit-by-unit copy, and headline/CTA alternatives) using only verifiable evidence from the supplied brief or draft.
- **Testable:** Output passes when (1) the three-layer output order (1 box, full framework output, plain-explanation block) holds, (2) every requested claim is audited in the Claim and Gap Ledger and any unsupported claim is declined or flagged `[NEED: ...]`, (3) Situation A/B/C rules preserve working lines in Situation B and untouched lines in Situation C, and (4) missing offer/audience/evidence inputs trigger explicit `[NEED: ...]` or `HOLD` rather than invented proof.
- **Achievable:** Deterministic copywriting packet executable from a supplied brief or draft without fabricating claims.
- **Consistent:** Preserves every existing Mandatory Output Rule and `references/` rule verbatim.

## Primary Frameworks

1. **Five Stages of Market Awareness & Sophistication** - Eugene M. Schwartz, *Breakthrough Advertising*, Prentice-Hall, 1966. *Governs:* matching headline and opening-unit framing to the reader's actual awareness stage rather than jumping prematurely to product claims.
2. **Fact-Based Persuasion & Specific Proof** - David Ogilvy, *Ogilvy on Advertising*, Crown Publishers, 1983. *Governs:* the Claim and Gap Ledger, declining vague superlatives in favor of specific, verifiable facts.
3. **Tested Headline & CTA Options** - John Caples, *Tested Advertising Methods* (5th ed.), Prentice Hall, 1997. *Governs:* generating 2-3 evidence-backed headline and primary CTA alternatives in Field 4.
4. **When Not to Use:** Do not use for line-level proofreading of already-locked prose (route to `copy-editing`) or long-form Japanese Note articles (route to `note-long-form-article-ja`).

## Framework Operational Gates (Mandatory Before Release)

1. **Schwartz Awareness & Sophistication Stage Gate**: Before drafting Unit 1 (Hero), classify the target reader's Schwartz Awareness Stage (1-5) and Market Sophistication Level (1-5) from brief evidence. PASS: opening unit explicitly matches the classified stage (problem/mechanism first for Stages 1-3; differentiator/proof for Sophistication >= 3); FAIL: Stage 5 buy-now copy aimed at cold Stage 1-2 readers or bare claims in a Sophistication >= 3 market. Library operating threshold (not from Schwartz): the Sophistication >= 3 cutoff is a library routing rule; Schwartz defines the levels but no numeric cutoff.
2. **Ogilvy Fact-Based Proof Gate**: Audit every headline and benefit claim in the Claim and Gap Ledger. PASS: 100% of published claims cite a verifiable brief fact/number, and 0 unbacked superlatives ('No. 1', 'best', 'triples revenue') remain outside Declined rows; FAIL: >= 1 unbacked superlative enters the Copy by Unit. Library operating threshold (not from Ogilvy): the 100% claim-citation rule is a library completeness check, not a figure stated by Ogilvy.
3. **Caples Tested Headline & CTA Variant Gate**: Generate 2-3 distinct headline and primary CTA variants in Field 4 (Situations A & B) testing different proof/benefit angles. PASS: >= 2 structurally distinct headline variants + >= 2 CTA variants, each with a 1-line claim-verified rationale; FAIL: < 2 variants or variants differing only by synonyms. Library operating threshold (not from Caples): the 2-3 variant range is a library drafting rule, not a count stated by Caples.

Header: FW ID FW-CN-009. Framework name: Copywriting. Author credit: Corey Haines, marketingskills collection, copywriting skill version 2.4.1, as prescribed by Master FW-CN-009 v1.0. Skill version: v0.2.1. Master: local settled Master v1.0, 2026-12-20 (no Drive Doc; local only lane).

## Mandatory output rules
BEGIN OUTPUT SPEC (Master section 2S, verbatim in the skill)
Output order in every run: first the 1 box (section 16 layer 1), then the full framework output (layer 2), then the plain-explanation block (layer 3). The framework output carries exactly these fields, in this order:
1. Diagnosis line: the situation (A blank or slop, B real voice present, or C point edit), in one line, with the evidence from the input that decides it.
2. Claim and gap ledger: one row per claim the brief or draft asks for, with the claim, its state (supportable, or declined), and, for a declined claim, why it falls short, the closest supportable alternative, and the exact evidence that would unlock it. A gap that blocks a line is flagged in the copy as [NEED: ...]. If no claim was declined and no gap exists, this field carries the single line: no claim declined, no gap.
3. Copy by unit: the copy, unit by unit, each unit named. In situation A, each unit is drafted from candidates and locked. In situation B, lines that already work are kept as written and marked kept; only lines that fail the three-question gate are changed, and each change is shown with its reason. In situation C, only the requested lines are returned, changed, with a one-line reason each, and every other line is stated as untouched.
4. Alternatives: for a full page run (situations A and B), two or three options for the headline and for the primary CTA, each with a one-line rationale held to the same claim standard as the copy. For a point edit (situation C), this field carries the single line: not applicable to a point edit.
5. Not done line: what this run deliberately did not change or do, named: sections left untouched, claims not written, and any excluded work (see the exclusions) that the brief asked for and this framework does not do.
6. Credit line, exactly: Credit: copywriting.
END OUTPUT SPEC

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: How to run; Elements in brief; Exclusions, named (Master section 13.3); No additions rule; Plain layer drafting rules; Deviation classes checked in the build sweep; Custody; Runtime self-check list (Master section 13.1, reproduced for the builder; run at the end of every output, recorded with the build records, never reproduced in any reader facing output); Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); Summary-Card Design Specification (Self-Contained; Certification Gate).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Schwartz Awareness/Sophistication, Ogilvy Fact-Based Proof (0 unbacked superlatives), and Caples Tested Variant (>= 2 distinct headline & CTA variants) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Schwartz 1966; Ogilvy 1983; Caples 1997), and `evals/copywriting/cases.yaml` + `assertions.json`.
- Preserved all existing Mandatory Output Rules and `references/` files verbatim. Retired rules: none.
