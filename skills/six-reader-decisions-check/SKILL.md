---
name: six-reader-decisions-check
version: "0.2.1"
legacy_id: SK-EX-READER-DECISIONS
description: "Check a post or article against six decisions a reader makes, from stopping to acting, and rewrite what fails. Use before publishing on social media or a blog. Draft."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Six Reader Decisions Check and Rewrite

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

- **Specific:** Audit one supplied social post or blog article against the six sequential decisions a reader makes (from stopping the scroll to acting) and deliver the exact rewrite (including story rewrite and 4-pass edit where needed) plus the run record under the F3 contract.
- **Testable:** Output passes when (1) all six reader decisions are evaluated with quoted evidence from the supplied draft, (2) every failing decision receives a concrete rewrite without inventing unbacked claims, (3) F4-F12 rules and no-leakage constraints hold, and (4) a missing draft or missing target reader/action triggers `HOLD` instead of fabricated copy.
- **Achievable:** Deterministic pre-publish editorial check and rewrite packet (never publishes or posts).
- **Consistent:** Preserves every existing F1-F12 rule, Section W weekly update, and Procedure verbatim.

## Primary Frameworks

1. **Five Stages of Market Awareness & Reader Progression** - Eugene M. Schwartz, *Breakthrough Advertising*, Prentice-Hall, 1966. *Governs:* diagnosing where a cold reader drops off between initial attention, problem recognition, and action.
2. **System 1 Triage vs. System 2 Scrutiny** - Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011. *Governs:* the first-second stop decision (System 1) versus credibility and proof scrutiny (System 2).
3. **Behavior Model (B = MAP: Motivation, Ability, Prompt)** - BJ Fogg, *Tiny Habits: The Small Changes That Change Everything*, Houghton Mifflin Harcourt, 2019. *Governs:* Decision 6 (acting now) by testing whether the prompt is frictionless and matched to reader motivation.
4. **When Not to Use:** Do not use as a 10-persona binary conversion gate (route to `cta-achievement-reader-test`) or for full-page web UX audits (route to `web-page-ux-and-trust-simulator-ja`).

## Framework Operational Gates (Mandatory Before Release)

1. **Schwartz Awareness Progression Gate (Decisions 1-3)**: Map the opening and problem framing to the reader's Schwartz Awareness Stage (1-5). PASS: Decision 1 (Stop) and Decision 2 (Read on) match Stage 1-3 buyer friction before naming the offer; FAIL: opening assumes Stage 5 awareness for a cold reader -> rewrite Decisions 1-2.
2. **Kahneman System 1/2 Transition Gate (Decisions 1-4)**: Audit the handoff from fast System 1 scroll-stop (first 1-2 lines) to System 2 credibility scrutiny (proof/evidence). PASS: Decision 1 states 1 concrete hook in <= 15 words (<= 40 JA chars) AND Decision 4 supplies >= 1 verifiable fact/example; FAIL: vague hype hook or 0 concrete proof under System 2 scrutiny. Library operating threshold (not from Kahneman): the <= 15 words / <= 40 JA chars hook cap is a library limit, not a figure stated by Kahneman.
3. **Fogg B=MAP Actionability Gate (Decision 6)**: Score the final CTA on Motivation (clear reader payoff), Ability (<= 2 low-friction steps), and Prompt (explicit single action). PASS: all 3 B=MAP elements present with 1 concrete next action; FAIL: missing prompt, > 1 competing CTA, or high-friction ask without earned trust. Library operating threshold (not from Fogg): the <= 2 step ability limit is a library friction rule, not a figure stated by Fogg.
Numbering: the source's six decisions are Stop scrolling, Care, Keep reading, Remember, Feel easy, Come back, and Field 2 uses these only. The gates above are extra tests. Record the proof test under decision (1), where the source puts credibility, and the action test under decision (6), as part of giving the reader something to do; use it only where the piece asks for an action.
Decision (2), Care, for a piece that is not about a problem: find out what this reader wants from this subject, and judge whether the piece starts there. Label this as a library reading, since the source speaks of pain points.

Status: DRAFT v0.2, built 2026-12-21 from the execution discovery (Batch B, Row 6, writing that sells). Source: queue entry Q06-08. Fidelity self-check written beside this file (fidelity-self-check-SK-EX-READER-DECISIONS-v0.1.md). Independent fidelity judging and the value read are still owed before this line is offered through the front door (F12). Execution layer: the weekly update applies (Section W). This skill publishes nothing and posts nothing; it produces a six-decision check of one post or article, the rewrite the check calls for (including a story rewrite and a 4-pass edit where those decisions fail), and its run record.

## F1 Header block

- FW ID: SK-EX-READER-DECISIONS
- Framework name: Six Reader Decisions Check and Rewrite (Stop, Care, Keep Reading, Remember, Feel Easy, Come Back). Japanese working name: 読者の6つの決断チェックと書き直し.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v0.2 DRAFT (2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X Article, held in full in the discovery Doc export, and every decision below carries that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one post or article the reader has written (or is about to publish), check it against the source's six reader decisions in order, rewrite what fails (with the source's story method and 4-pass edit where those decisions call for them), and produce the run record of F3. This is the queue's CONVERTIBLE form for this entry: "Check and rewrite a post or article against the 6 decisions, with a story rewrite and a 4-pass edit."
- Scope statement: one post or article per run. Not a content strategy, not a posting schedule, and not a promise about reach: the results the source cites are the author's own posts, carried at F2 as the author's claims only.
- Disposition of the other Row 6 entries (recorded here per the build queue and gap inventory A9): Q06-02 is the cold email survivor, SK-EX-COLD-EMAIL, already built, with Q06-05 inside it as its template appendix; neither is rebuilt here. Q06-08 is this skill. Q06-01, Q06-03, Q06-04, Q06-06, and Q06-07 convert separately as their own lines in this batch.

## F2 Source pin and evidence discipline

Pinned source, held locally:

1. X Article by Jay Yang (@Jayyanginspires), 2026-12-18, https://x.com/Jayyanginspires/status/2133578052370416011. Popularity as read 2026-12-21: 154 saves, 11 reposts, 1 quote, 103 likes, 5,005 views. Held text: the candidate block in the shared discovery Doc export (372,090 characters), whose FORM record states the full text is held. Queue entry: Q06-08. Record difference, recorded here on the skill's face: the held Doc block records the popularity as 154 saves, 11 reposts, 1 quote, 103 likes, 5,005 views, while the queue entry omits the quote count (154 saves, 11 shares (reposts), 103 likes, 5,005 views). The block governs, and this skill follows the block, including the 1 quote.

The source's technique, in the source's own order (this is the whole of what the skill may teach). Readers make six decisions, in order:

- (1) Stop scrolling. Virality = (Benefit × Relevance × Credibility) / Perceived Effort. Make a promise and open a question in the same breath; lead with proof you can point at (a number).
- (2) Care. Start from the reader's pain points.
- (3) Keep reading. Use a specific curiosity gap: the question sits in the hook and the answer in the body; write down the promise and the exact line that delivers it; rehook at every section break.
- (4) Remember. Write stories with "but" and "therefore", not "and then"; start in the middle of one scene; pair the story with a framework and credibility. Collect stories with a 5-minute daily voice note. Exercise 4, carried as the source gives it: voice-note the day, find the moment a lesson was learned, write it in 5 beats with but/therefore, and pair it with credibility and the framework.
- (5) Feel easy. Remove what is not clear; write what they can picture; write how people talk; vary sentence rhythm. Exercise 5, carried as the source gives it: the 4-pass edit, Clear, Concise, Concrete, Cadence.
- (6) Come back. The payoff must beat the hook's promise; put one clear peak in the piece and end strong; give the reader something to do, not only something to know; put the best line last; leave an exercise the reader will save.
- Tools named: Wispr Flow and Notion (optional, for the story notes), Claude (as the author's writing tool).

The queue's Caution, carried with the technique: the results cited in the article are the author's own posts. In this skill they are never stated as expected results; a check verdict rests only on the piece in front of the run and the source's six decisions.

Evidence discipline: the piece's promise, proof, pain, and story are the reader's real ones. A proof point the piece claims but the reader cannot point at is recorded as unproven and the decision (1) verdict says so. A fact the reader does not supply is recorded as not supplied and never filled.

## F3 MANDATORY OUTPUT RULES

BEGIN OUTPUT SPEC
The output is one run record with the following fields in this order, followed by the credit line as the last line. The rewritten piece accompanies the record; the record is what is checked.

Field 1. Piece record. The post or article as supplied (its text, its surface, its promise as written), each as supplied or recorded as not supplied. No piece, no run.

Field 2. Six-decision check. One verdict per decision, in the source's order (1) Stop scrolling, (2) Care, (3) Keep reading, (4) Remember, (5) Feel easy, (6) Come back, each verdict naming the exact line or absence it rests on. Decision (1) records the piece against the source's formula terms (benefit, relevance, credibility, perceived effort) and whether its lead proof is one the reader can point at. Decision (3) records the promise and the exact line that delivers it, as written down in the check. A verdict with no line named is not a verdict.

Field 3. Rewrite record. For each decision that failed: the rewrite as made. Where decision (4) failed, the story rewrite in the source's form (5 beats with but/therefore, started in the middle of one scene, paired with the framework and credibility), with Exercise 4 named as its method. Where decision (5) failed, the 4-pass edit (Clear, Concise, Concrete, Cadence), with each pass's changes named. A decision that passed is recorded as passed, not rewritten for its own sake.

Field 4. Hold and open line. Every unproven proof point, every unsupplied fact, and every decision left failing with its reason, listed plainly.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「SK-EX-READER-DECISIONS 読者の6つの決断チェックと書き直し」v0.2、2026-12-21。土台はX記事1件（Jay Yang @Jayyanginspires、2026-12-18、保存154件）であり、外部の著者の理論ではない。6つの決断と2つの練習は記事の順序と形のままに記した。記事が挙げる成果は著者自身の投稿のものであり、期待値としては記していない。内容は2026-12-21時点の記録であり、使用前に再確認する。
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

- CL1. Does Field 1 record the piece as supplied or as not supplied?
- CL2. Do all six verdicts stand in the source's order, each naming the exact line or absence it rests on?
- CL3. Does decision (1) record the formula terms and whether the lead proof can be pointed at?
- CL4. Does decision (3) record the promise and the exact line that delivers it?
- CL5. Does every failed decision (4) carry a story rewrite in the source's form, and every failed decision (5) a 4-pass edit with each pass named?
- CL6. Does Field 4 name every unproven proof point, unsupplied fact, and decision left failing?
- CL7. Is the credit line exact and last?

## F5 Exclusions

Promising reach, saves, or any result from passing the check; stating the author's cited results as expectations; inventing a proof point, a pain, or a story event; rewriting a decision that passed; publishing or posting the piece; a content calendar or posting schedule.

## F6 No additions rule

Only the F3 output, in the F8 layers. No addition is admitted in this skill; the convertible form at F1 (check and rewrite, with the story rewrite and the 4-pass edit) is the queue's own CONVERTIBLE line for this entry, and the exercises it uses are the source's own.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number stated without its F2 locator; D19 on the source's formula, its six decision names, and its two exercises, carried in the source's own terms.

## F8 Reader layers

Order: ① the governing box (the F1 header facts and the F2 caution note in short form), ② the full output (the F3 fields in order, credit line exact and last), ③ the plain block in the standard shape: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. The plain block explains the run to the reader in plain words; it never adds a decision or an exercise the source does not have.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks

No test pack exists yet for this line. The first judged run builds one from a worked run on a fictional post, and records it beside this skill before the line is offered.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in the reader-facing record. Locators live in F1 and F2 only. (The disposition record at F1 is build record, not reader output.)

## F12 Custody

New version beside old, never shorter. This draft is local only; independent checking is still owed.

Correction record for v0.2: the v0.1 source pin gave a wrong article URL, did not record the queue versus block quote count difference, and added two wordings the held block does not carry (a number described as best, and a causal gloss at decision (2)). All are corrected in v0.2 to the held block. The correction is recorded in the independent fidelity verdict for this line; the six decisions, their order, and both exercises are unchanged.

## Section W: weekly update (execution layer)

This skill sits on social writing practice and on the tools the source names (Wispr Flow, Notion, Claude), which change. Its last-checked date is in F1. A weekly refresh re-checks: the source article itself for edits; whether the named tools still do the jobs the source assigns them (voice notes, story notes, drafting); and whether the surfaces the reader writes for still present posts the way the six decisions assume. Moved ground means a new version of this skill and a fresh fidelity check. Framework skills carry no such cadence; this one does.

## Procedure

Order of work: record the piece (Field 1); check it against the six decisions in the source's order, naming the line each verdict rests on (Field 2); rewrite each failed decision, with the story rewrite and the 4-pass edit where decisions (4) and (5) call for them (Field 3); close with the hold and open line (Field 4); then run the F4 self-check and record it with the build.

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Schwartz Awareness (Decisions 1-3), Kahneman System 1/2 Transition (<= 15 words hook + >= 1 proof), and Fogg B=MAP (Motivation/Ability/Prompt, 1 CTA) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Schwartz 1966; Kahneman 2011; Fogg 2019), and `evals/six-reader-decisions-check/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules, Section W, and Procedure verbatim. Retired rules: none.
