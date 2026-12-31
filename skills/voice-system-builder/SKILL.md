---
name: voice-system-builder
legacy_id: voice-system-builder
version: "1.0.4"
description: "Engineer a testable brand voice and writing-style system for any brand or in-house marketing team: six explicit parameters, a 5+1 strategy-aligned golden corpus, a 100-point rubric, blind cold testing, and a 2 to 4 week closed-loop upgrade cycle. Use when defining or checking a brand voice."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Voice System Builder

**No voice yet?** Start with [tone-of-voice](../tone-of-voice/SKILL.md): its one page fills Field 1, the three rules and the reference paragraph here, open marks included.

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The brand, its strategy, and examples of how it should sound.

**Outputs**
- A voice system with six parameters, an example corpus, a 100-point rubric, and a blind cold-test result.

**Failure behaviour**
- If strategy or examples are missing, do not lock a voice from one untested draft.

## F1 Header block
Skill ID: voice-system-builder | Skill: Voice System Builder (generic reusable master skill) | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v1.0.4 (2027-01-01) | Scope: reusable voice and writing-style architecture for any company, brand, or in-house marketing team.
Scope statement: this skill produces only the six-field Voice System Contract and verification plan at F3. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope as voice definition, testing, and upgrade steps. This skill never generates published marketing copy; it builds the governing voice contract that drafting, line-editing, and release-gate skills enforce. It pairs with ja-en-anti-slop and line-editing-ja for Japanese drafts, with humanizer and line-editing-en for English drafts, and with fact-checking-ja or fact-checking-en for claim verification.

## F2 Source pin and evidence discipline
- Basis: [Local] the library process-first marketing methodology (2026-12-28). Built to replace ad-hoc selection of raw legacy example articles with a repeatable, testable voice architecture.
- Evidence labels: [Local] the library methodology and contract rules; [SUPPLIED] brand strategy, target audience, Category Entry Points (CEPs), and existing approved or failed pieces provided by the user.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never invented. Open brand decisions (such as unsettled brand words or unapproved golden examples) are marked [OPEN: OWNER DECISION REQUIRED] and block production sign-off until settled.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Operating Mode Selector & Intake research (運用モードと会話ペース):
- **Intake research:** use available evidence without further intake questions.
- **Mode A: Fast-Start Voice Card (初回クイック版  -  15分で記事執筆へ接続):** Default for first-time runs, solo marketers, and time-boxed pilots. Lock only (1) 3 plain-Japanese Do / Don't voice rules (例: 断定しすぎない・具体数値を先に置く・専門用語に日本語補足を添える), (2) 1 approved reference paragraph (社内で「このトーンならOK」と合意された1段落、未整備なら仮作成して`暫定`マーク), and (3) a 5-item banned-phrase list. This unlocks Stage 6 drafting immediately without waiting for a full corpus.
- **Mode B: Full Enterprise Voice System (本格運用・2-4週間後の拡張版):** Run Fields 1 through 6 below in full (6 parameters, 5+1 Golden Corpus, 100-point Voice Rubric, and Blind Cold-Test) during the 2 to 4 week scale-up cycle once live articles are in market.
Field 1. Strategy and Anchor Lock: the brand or organization name; the current strategy anchor and primary objective; the target audience and their real-world Category Entry Points (CEPs, such as recurring work triggers); explicit audience exclusions (who this voice is NOT written for); and the active publishing surfaces covered by this contract (for example: long-form story articles, framework or playbook articles, institutional statements, short-form social posts). Any missing strategy anchor or unsettled target audience is recorded as a HOLD in this field.

Field 2. Six Explicit, Testable Voice Parameters (locked before selecting golden examples):
1. Three Brand Words with Contrast Pairs: exactly three brand personality words, each paired with an explicit "We are X, never Y" boundary (for example: clear, never academic; direct, never aggressive; grounded, never hype-driven). If any of the three words is not yet decided by the owner, mark it [OPEN: OWNER DECISION REQUIRED]. If the owner already has an approved voice set (for example voice pairs and a personality line), use it in place of the three words and do not ask for three words.
2. Surface Register Matrix: a structured specification for every active publishing surface, locking pronoun choice (for example: わたし vs. 私たち vs. first-person plural), verb ending and register (for example: plain spoken だ・である vs. polite です・ます), target cadence and sentence length, point density (for example: one observation per short-form social post), and CTA policy (permitted, quiet-only, or banned per surface).
3. Hard Lexical and Format Guardrails: an explicit banned-word list (insider marketing jargon, vague corporate filler, retired taglines or legacy closing lines); punctuation and formatting rules (including zero em dashes U+2014 and zero horizontal bars U+2015, explicit bold/list/hashtag/emoji permissions or bans per surface); and any mandatory naming rules (for example, writing framework names such as Brand Holotype Model in full).
4. Anti-AI-Slop Rules: explicit prose-quality constraints wired directly to ja-en-anti-slop (for Japanese surfaces) or humanizer and line-editing-en (for English surfaces), covering concrete openings, varied sentence rhythm, active ownership of stance, and zero textbook transitions or hedging.
5. Evidence and Quotation Rules: verifiable facts only; primary sources and denominators attached to numbers; direct quotations verbatim inside 「」 or quotation marks with attribution; zero invented statistics, customer quotes, or case outcomes; wired to fact-checking-ja (Japanese) or fact-checking-en (English).
6. Audience Peer-Fit Rules: the exact peer stance toward the target reader (peer-to-peer at the target's actual job level, matching their Monday-morning triggers and vocabulary, never talking down and never writing for an excluded audience).

Field 3. Strategy-Aligned Golden Corpus Specification (5+1 structure):
A curated corpus of 5 positive example sets plus 1 negative counter-example pair, all aligned with the current strategy and target audience, with zero legacy lines that writers must be told to ignore:
- Set 1: Two strategy-aligned long-form narrative or story articles written for the current target audience.
- Set 2: One strategy-aligned long-form framework or playbook article demonstrating the voice under structured teaching or technical explanation.
- Set 3: One institutional piece (such as a manifesto, about page, or policy statement) demonstrating the institutional register.
- Set 4: One approved short-form social post set (5 to 10 posts spanning hooks, single observations, and visual pairings) demonstrating social cadence and format guardrails.
- Set 5: One additional high-priority surface example set if the brand runs a fifth active surface (such as newsletter or video script), or explicitly marked "not applicable" with a second framework/story example holding the fifth slot.
- Counter-Example Pair (+1): One rejected or failed draft paired side by side with an approved piece on a comparable topic, annotated line by line to show the exact failure boundary (what drift looks like and why it fails).
Every slot not yet populated with a clean, current-strategy piece is recorded as [GAP: NEEDS CLEAN GOLDEN EXAMPLE] rather than filled with an off-strategy legacy piece.

Field 4. 100-Point Piece-Level Voice Rubric (separate from binary pass/fail release gates):
Five weighted scoring dimensions totaling 100 points:
- Read-to-end pull and opening hook (30 points): concrete opening, clear narrative or logical tension, sustained momentum without padding.
- Spoken rhythm and zero AI slop (25 points): natural cadence, varied sentence length, zero textbook transitions or AI tells, aligned with ja-en-anti-slop or humanizer.
- Target audience CEP peer-fit (20 points): speaks directly to the target reader's real work trigger at peer level, with zero drift into excluded personas.
- Concrete proof and zero fluff (15 points): verifiable specifics, clear denominators, zero unsubstantiated hype or filler modifiers.
- Surface register and guardrail compliance (10 points): exact pronoun, verb ending, banned-word clearance, and formatting rules for the declared surface.
Graduation threshold: 85/100 minimum to graduate a piece into the Golden Corpus or pass a cold test. Any piece scoring below 85 returns for voice rebuild, with the lowest-scoring dimension named as the fix target.

Field 5. Blind Cold-Test Verification Protocol:
- Test input: hand ONLY the locked Voice Contract (Field 2) and Golden Corpus (Field 3), with zero extra verbal coaching, to a fresh writer or a fresh AI session that has no prior context on the brand.
- Test task: produce 1 long-form article opening (first 300 to 500 characters in Japanese, or 150 to 250 words in English) and 3 short-form social posts on a supplied factual brief.
- Evaluation sequence: (a) automated format, banned-word, and punctuation gate; (b) scoring against the Field 4 100-point Voice Rubric (must hit 85/100 or higher); (c) independent non-maker review checking for register drift, AI slop, and audience peer-fit; (d) owner sign-off on any open brand words and on the final contract.
- Failure rule: if the cold test scores below 85 or fails any hard guardrail, fix the Voice Contract one layer up (never patch only the test draft) and re-run the blind cold test.

Field 6. Closed-Loop Improvement Cadence (2 to 4 Week Cycle):
- Review window: every 2 to 4 weeks after launch.
- Inputs collected: live long-form read-through and completion signals, short-form saves/bookmarks/replies, release-gate rejection logs, and every recurring editorial diff made by reviewers or the owner.
- Upgrade rule: any editorial fix that recurs two or more times becomes a permanent rule update in Field 2 (parameters) or a new annotated entry in Field 3 (golden corpus or counter-example pair), bumped to a new minor version with a fresh blind cold test.
- Open items and holds: every unsettled brand word, unpopulated golden corpus slot, and pending owner approval listed with its owner and next check.

Credit line, written exactly as the last line of the Field 1 to Field 6 output: 出典：ライブラリ管理者「voice-system-builder Voice System Builder」v1.0.1、2026-12-28。ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC

**Fit the system to this brand's real surfaces:** the example sets in Field 3 and the test pieces in Field 5 follow the surfaces locked in Field 1. Rank those surfaces by how much they shape what the target audience thinks of the brand, give each high-ranked surface its own approved example, cover both a longer and a very short form where the brand has them, and keep the failed-versus-approved pair. Test on the two surfaces that matter most. Read "work trigger" and "job level" as the real situation in which this audience meets, chooses or uses the offer. A slot for a surface the brand does not use is recorded as not applicable, not as a gap. Include any wording this category requires or forbids.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- VS1. Does Field 1 lock the current strategy, target audience with CEPs, explicit exclusions, and all active surfaces, holding the run if strategy or audience is missing?
- VS2. Does Field 2 define all six explicit, testable parameters before selecting examples, marking any undecided brand word as [OPEN: OWNER DECISION REQUIRED]?
- VS3. Does Field 3 specify the full 5+1 strategy-aligned golden corpus including a negative counter-example pair, with zero off-strategy legacy pieces admitted without a gap flag?
- VS4. Does Field 4 specify the exact 100-point Voice Rubric (30/25/20/15/10) with the 85/100 graduation threshold?
- VS5. Does Field 5 specify the blind cold test with zero extra coaching, automated gate, rubric threshold, non-maker review, and one-layer-up fix rule?
- VS6. Does Field 6 define the 2 to 4 week closed-loop upgrade cadence tying live performance and recurring edit diffs back into permanent contract upgrades, and is the credit line exact and last?

## F5 Exclusions
Using one or two legacy example articles as the sole definition of brand voice; admitting off-strategy examples that require manual "copy this, ignore that" warnings; writing published marketing copy inside this skill; inventing brand words, facts, or performance baselines not supplied by the owner; patching individual drafts to compensate for a broken voice contract; skipping the blind cold test before production use; using em dashes (U+2014) or horizontal bars (U+2015); publishing, posting, or scheduling anything.

## F6 No additions rule
Only the F3 output in F8 layers. No extra marketing copy, no unrequested content calendar, and no ad-hoc style advice outside the six fields.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D10 and D11 on the six fields; D17 on any unverified performance claim; D19 on every supplied strategy anchor and parameter.

## F8 Reader layers
Order: layer 1 (three plain lines: conclusion, this week's action, today's decision, at most 2 numbers), layer 2 (Fields 1 to 6 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps this week / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before delivery; record with build; a failed gate never reaches production.

## F10 Test hooks
Verify with a worked brand contract run (strategy anchor supplied, 6 parameters locked, 5+1 corpus mapped, blind cold test executed by a fresh session, rubric scored at 85/100 or higher).

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Every version bump records what recurring defect triggered the upgrade.

## Procedure
Lock strategy, audience, CEPs, exclusions, and surfaces (Field 1); lock all six testable parameters before touching examples (Field 2); assemble or gap-flag the 5+1 strategy-aligned golden corpus and negative counter-example pair (Field 3); set the 100-point rubric and 85/100 threshold (Field 4); run the blind cold test with a fresh session and non-maker review (Field 5); install the 2 to 4 week closed-loop feedback cadence (Field 6); run the F4 self-check.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`brand-voice-lock.md`):** Save the locked Voice Card to `brand-voice-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `brand-voice-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `brand-voice-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog

- v1.0.4 (2027-01-01): Added the pointer to tone-of-voice. No rule or gate changed.
- v1.0.2 (2026-12-29): Added Canonical Living-Doc Exit Save (`brand-voice-lock.md`) and Load -> Detect Delta -> Versioned Update contract.
