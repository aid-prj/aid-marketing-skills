---
name: executive-memo-critical-review-ja
version: "1.0.2"
description: "Adversarial approver-perspective review for Japanese corporate decision memos (ringi, budget requests, proposals, strategy plans, executive reports). Audits internal logic consistency and external premise validity (counterfactuals, unstated assumptions, kill/reversal conditions) using line-numbered questions grounded strictly in supplied document facts, enforcing a >= 27/30 approver-readiness bar. Pairs with one-page-memo and line-editing-ja. Strictly model-agnostic and tool-agnostic."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Executive Memo Critical Review (Approver Perspective, Native Japanese)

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

## F1 Header block
Skill: Executive Memo Critical Review (Approver Perspective, Native Japanese) | Canonical slug: executive-memo-critical-review-ja | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-28) | Scope: pre-submission adversarial review of Japanese corporate decision documents (`稟議書`, `予算申請書`, `提案書`, `企画書`, `経営報告書`) from the decision-maker's perspective (`決裁者の目`).
Scope statement: this skill produces only the seven-field Executive Memo Critical Review Record specified at F3. It audits the thinking, logic, premises, counterfactuals, and actionability of a decision document, and is explicitly distinct from prose/style editing (use `line-editing-ja`) and initial memo construction (use `one-page-memo`). It is strictly model-agnostic and tool-agnostic: it never names, ranks, or recommends specific AI models or vendor tools, and works inside whatever tool or workflow the corporate marketer already uses. It uses ONLY facts and numbers present in the supplied document, never fabricates business metrics, never rewrites the author's judgment silently, and frames every review finding as a line-numbered question to the author.

## F2 Source pin and evidence discipline
- Basis: [Local] the library corporate decision-memo quality standard (2026-12-28), paired with `one-page-memo` (`skills/one-page-memo/SKILL.md`) and `line-editing-ja` (`skills/line-editing-ja/SKILL.md`).
- External craft principles adapted (see References and Adaptation Notes below): approver-perspective dual-track inspection (`logic` and `somosomo`), strict "questions, not rewrites" discipline, line-numbered findings, and 3-question author escalation cap adapted from `coji/natural-japanese` (`critical-thinking`, MIT).
- Evidence labels: [DOC] verbatim line and line number (`L##`) from the supplied draft; [AUTHOR] explicit answer supplied by the author during follow-up; [MISSING] fact or evidence category absent from the document.
- Zero invention rule: never invent costs, conversion rates, benchmarks, competitor actions, or executive quotes. When external premise checks (`somosomo`) reveal a gap, specify only the *type* of evidence needed to close the question, leaving both the evidence and the conclusion to the author.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Review Lock, Mode, and Approver Profile:
- Target document type (`稟議書`, `予算申請書`, `提案書`, `企画書`, `経営報告書`) and named approver role (for example: `マーケティング部長`, `事業部長`, `CFO`, `役員会`; if not supplied, mark "not supplied" and state default Japanese corporate approver lens).
- Review mode selected (default `full`):
  - `full`: run `logic` + `somosomo` inspection -> isolate up to 3 author-only questions -> produce a separate revised draft only for issues solvable strictly inside existing document facts, plus an external confirmation checklist.
  - `logic`: internal consistency audit only (no rewrite; returns line-numbered questions + structured finding list).
  - `somosomo`: external premise & counterfactual audit only (no rewrite; returns line-numbered questions + evidence category needed to close each question).
  - `fix`: apply author-confirmed answers to produce a clean revised draft alongside the original.
  - `short` / `detail`: compress or expand the body length while keeping every verified fact and decision ask intact.
  - `rebuild`: propose distinct, viable logical spines while keeping facts and decision ask intact, letting the author choose.
- Confirmation that the original document is preserved untouched for side-by-side comparison. If no draft text is supplied, hold in this field.

Field 2. Track A Inspection: Internal Logic & Actionability Audit (`logic`, every finding anchored to `L##`):
Audit strictly within the supplied document's own facts and structure, framing EVERY finding as a question to the author (never a prescriptive rewrite):
1. Decision Ask Specificity: is the exact decision requested (`何を・いくら・いつまでに承認してほしいか`) stated unambiguously, separated from downstream campaign wishes?
2. Claim-to-Evidence Tightness: where does a conclusion jump ahead of the numbers or facts actually written in the document?
3. Internal Contradictions & Scope Drift: do budgets, timelines, headcount, KPIs, or target segments conflict between sections?
4. Risk & Tolerable-Range Realism: are downside scenarios, failure costs, and mitigation bounds stated clearly enough for an approver to judge tolerability?
5. Actionability & Accountability: are named owners, milestones, and review checkpoints concrete, or left as vague verbs (`検討する`, `強化する`, `連携する`)?

Field 3. Track B Inspection: External Premise & Counterfactual Challenge (`somosomo`, every finding anchored to `L##`):
Step outside the document's framing to ask the tough questions an experienced Japanese executive asks before signing off:
1. Unstated Assumptions: what hidden premise must be true for this plan to work (for example: sales capacity, lead-to-close conversion, customer demand)?
2. Missing Counterfactual / Status-Quo Baseline: what happens if the company does nothing, or keeps current spend unchanged, and how does this proposal beat that baseline?
3. Unexamined Alternatives: what simpler, cheaper, or faster alternative was ruled out without comparison (for example: fixing conversion before increasing ad spend)?
4. Reversal / Kill Condition (`何が起きたら覆るか`): what concrete signal or threshold would invalidate this proposal or trigger a stop?
For each Track B question, specify (a) line anchor `L##`, (b) the question to the author, and (c) the *category* of material that would close the question (never inventing the material itself).

Field 4. Top 3 Author-Only Escalation Questions (Hard Cap: Maximum 3):
- Filter out every issue that can be clarified using facts already inside the document.
- Select at most 3 high-leverage questions that ONLY the human author can answer (because they require internal numbers, strategic judgment, or stakeholder agreement).
- Rank them by approver-rejection risk (1 = highest likelihood of immediate pushback or hold).

Field 5. Separate Working Revision and Confirmation Sheet (modes `full`, `fix`, `short`, `detail`, `rebuild` only; mark "not applicable in audit-only mode" for `logic` / `somosomo`):
- **Revised Draft (Separate Copy):** restructure and tighten ONLY what can be fixed from facts already in the document (or author-supplied answers in `fix` mode). Place explicit `【要確認：〜の数値／判断】` markers wherever an author-only question remains open. Never fabricate figures.
- **External Confirmation List:** a concise checklist of open items to confirm with stakeholders (Finance, Sales, Agency, Legal) before final submission.

Field 6. the library 30-Point Approver Readiness Rubric (before -> after if revised):
Score on 6 dimensions x 5 points (passing bar: >= 27/30, no dimension < 4/5, at least three at 5/5):
1. Decision Clarity & Ask Specificity (1-5)
2. Premise & Counterfactual Rigor (1-5)
3. Evidence-to-Claim Tightness (1-5)
4. Risk & Tolerable-Range Realism (1-5)
5. Actionability & Owner/Timeline Lock (1-5)
6. Japanese Executive Scannability & Zero Fluff (1-5)
- **Approver Gate Verdict:** explicit Yes/No on "Would a real Japanese corporate approver either approve this memo on the spot or know the exact single fact required to approve?"

Field 7. Handoff and Next-Step Contract:
- Readiness verdict: `READY FOR APPROVER SUBMISSION` (>= 27/30 and 0 open `【要確認】` blockers), `HOLD - AUTHOR ANSWERS REQUIRED` (awaiting answers to the <= 3 escalation questions), or `RETURN TO ONE-PAGE-MEMO REBUILD` (fundamental persuasion architecture missing; route to `one-page-memo`).
- Prose polish reminder: after logical blockers are closed, run `line-editing-ja` to lock natural Japanese cadence and formatting before submission.
- One sentence stating what this pass did not do (it did not verify external numbers against accounting records, did not speak for the approver, and did not send or submit the memo).

Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：ライブラリ管理者「executive-memo-critical-review-ja Executive Memo Critical Review (Approver Perspective, Native Japanese)」v1.0.0、2026-12-28。ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- EM1. Does Field 1 lock document type, approver lens, mode, and preserve the original document untouched?
- EM2. Is every single finding in Field 2 (`logic`) and Field 3 (`somosomo`) anchored to an exact line number `L##` and written as a question to the author rather than a prescriptive rewrite?
- EM3. Does Field 3 specify the *category* of closing evidence without inventing any facts, numbers, or conclusions?
- EM4. Does Field 4 cap author-only escalation questions at 3, ranked by rejection risk?
- EM5. Does Field 5 keep the revised copy strictly separate, mark every unresolved gap with `【要確認】`, and introduce zero fabricated numbers?
- EM6. Does Field 6 score all 6 dimensions on the 30-point rubric (>= 27/30 bar, no dimension < 4/5, at least three at 5/5) with an explicit approver-gate verdict?
- EM7. Does Field 7 issue a clear readiness verdict and end with the exact credit line?

## F5 Exclusions
Sentence-level Japanese polish and tone editing (use `line-editing-ja`); initial eight-part persuasion memo drafting from scratch (use `one-page-memo`); external vendor quote verification (use `quote-and-proposal-audit`); fabricating baseline metrics, ROI math, or executive quotes; silently overwriting the author's original file; submitting, emailing, or approving any ringi or budget request.

## F6 No additions rule
Only the F3 output in F8 layers. No generic management lectures or unsolicited rewrites of unrelated documents.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Memo-review-specific: D9 binds on F5; D10 and D11 on the seven fields; D17 on any invented metric or ungrounded claim; D19 on every preserved line number and original figure.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: verdict, top blocker to resolve this week, today's decision, at most 2 numbers), layer 2 (Fields 1 to 7 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before handoff; record with build; a failed gate never advances to release.

## F10 Test hooks
- T1: Run against a plain Japanese department-head budget request (`来期販促予算のご説明`) that lacks baseline numbers, counterfactuals, and a concrete ask -> confirm `logic` and `somosomo` catch the missing ROI/counterfactual/ask with exact `L##` anchors, cap questions at <= 3, and raise the 30-point score cleanly once gaps are structured.
- T2: Run in `logic` mode -> confirm zero unsolicited rewrite is produced and all findings are line-numbered questions.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Initial release v1.0.0 (2026-12-28).

## Procedure
1. Lock the document type, approver profile, and review mode while preserving the original text untouched (Field 1).
2. Run Track A (`logic`) line-by-line internal consistency inspection, writing every finding as an `L##`-anchored question (Field 2).
3. Run Track B (`somosomo`) external premise, counterfactual, alternative, and kill-condition inspection, naming only the evidence category needed to close each question (Field 3).
4. Distill at most 3 high-leverage author-only questions ranked by approver rejection risk (Field 4).
5. In revision modes, produce a separate working revision using only supplied facts plus `【要確認】` markers and an external confirmation list (Field 5).
6. Score the 30-point Approver Readiness Rubric and issue the approver-gate verdict (Field 6).
7. Issue the handoff verdict to approver submission, author follow-up, `one-page-memo`, or `line-editing-ja` (Field 7) and run the F4 self-check.

## References and Adaptation Notes
- `coji/natural-japanese` (`critical-thinking`, MIT): adapted the approver-perspective review lens (`決裁者の目`), `logic` vs. `somosomo` two-track separation, strict "questions, not rewrites" rule, line-number anchoring, zero-invention evidence-category discipline, 3-question author escalation cap, and multi-mode workflow (`full`, `logic`, `somosomo`, `fix`, `short`, `detail`, `rebuild`), extended with the library's 30-point Approver Readiness Rubric and `one-page-memo` handoff contract.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
