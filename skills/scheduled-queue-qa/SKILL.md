---
name: scheduled-queue-qa
version: "0.1.1"
legacy_id: SK-S22
description: "Check a batch of approved posts before they go out: images, links, language, credits and times. Use for a posting queue. For a single article, use SK-A16."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Scheduling Operations and Queue QA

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
FW ID: SK-S22 | Skill: Scheduling operations and queue QA | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.1.1 | Master: SK-S22 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill checks approved posts before they go out (images, links, language versions, affiliate tag, credits, SEO fields, timing), lets only items that pass every check stand in the queue, and holds and routes back every item that fails. It publishes and posts nothing itself, and no live loading happens without the owner's go-ahead for that queue. The plain block at F8 is a chartered explanatory layer: separate container, stated here as explanatory and not the Master's framework content, nothing in it presented as the Master's content, no distortion of the framework output, and its next steps stay inside the Master's scope as checks, holds, and evidence gathering. A plain block may name a decision only the owner can make, as the owner's, with later steps gated on it; it never decides in the framework's place.

## F2 Source pin
Pin: Skills Map v0.3 (2026-12-15), Part C entry S-22 Scheduling operations and queue QA, and Part A skill 16 Publishing QA and operations, held locally and read first-hand; see source-gate.md. Labels: [A] the Map entries, [Local] standing rules from the lane brief and local design choices. the library's own rules and the Checklist method (FW-OQA-026) are NOT HELD and no rule rests on them. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Queue brief and batch definition: the batch as given, item by item with a short item name for each; the account and platform for each item, named exactly as given; the intended scheduled time for each item, with its timezone as given; the approval evidence for each item, stated as given; the owner's go-ahead for this queue, stated as given or written "not supplied"; and the inclusion rule for this run, which is approved posts only, checked before they go out, with nothing published, posted, or scheduled by this output itself beyond the queue operations this Master defines, and no live loading at all where the go-ahead is not supplied. Anything not given is written "not supplied" and is never filled in.
Field 2. Check record, item by item: for every item, each check stated with its result as pass, fail, or not supplied: (a) approval: approval evidence present as given; (b) image: an image is present, it is the image the item names, and it is attached to this item and not to another; (c) links: every link in the item is present, points to the destination the item names, and no link is left as a placeholder or a draft address; (d) language version: the version loaded is the language the item's slot calls for, and where a pair of language versions is called for, both versions exist and each sits in its own slot; (e) affiliate tag: where the item carries a commercial link, the affiliate tag is present as given; where no commercial link exists, this check is written not applicable with its reason; (f) credits: the credit the item must carry is present, in the form the item names; (g) SEO fields: where the platform uses them, the title, description, and slug fields are filled as given, and where the platform uses none, this check is written not applicable with its reason; (h) timing: the scheduled time is the intended time as given, in the stated timezone, and no two items in the batch are set for the same account at the same time unless the brief states that is intended. A check whose evidence is absent is written "not supplied" and counts as a fail for standing.
Field 3. Verdicts: one verdict per item, STAND or HOLD, in the batch's item order. STAND only where every check in Field 2 passes or is written not applicable with its reason. HOLD wherever any check fails or is not supplied, with each failing check named. No batch level verdict replaces the item verdicts; a summary count of standing and held items may follow the verdicts and never upgrades a held item.
Field 4. Failure handling and routing: for every held item, the defect stated in plain terms (what is missing, wrong, or unverified), the seat or owner it routes back to (the writing seat for text, version, credit, and SEO defects; the image seat for image defects; the link's owner for link defects; the owner alone for approval and go-ahead defects), the exact fix that would release the hold, and the recheck rule: a fixed item returns as a new check run on that item only, and it stands only when every check passes in that run. A held item stays out of the queue and does not go out at its intended time while held; its slot is left empty, never filled by another item moved without its own checks and its own approval. This skill makes no fix itself: it does not rewrite text, swap an image, retarget a link, translate a version, or supply a missing tag, credit, or field.
Field 5. Refusals, exclusions, and holds: every act this skill refuses for this run, stated as guidance (no item without approval evidence as given is loaded or allowed to stand; no publishing, posting, or live scheduling where the owner's go-ahead for the queue is not supplied, and no output of this skill publishes or posts anything itself; no check is skipped, sampled, or taken on trust from a label; no defect is fixed inside this skill instead of routed back; no held item's slot is refilled with an unchecked or unapproved item; no timing is changed from the intended time as given except to hold the item). Each held item names what would release it, where a release exists (the named fix supplied and rechecked, or the owner's word for approval and go-ahead items), and items with no release inside this skill are named as refused outright.
Field 6. Release summary and next evidence: the items standing, listed exactly as they stand in Field 3 with their accounts and scheduled times; the items held, listed exactly as they stand in Field 3 with their defects in short form; the next check this skill recommends, stated as a queue operation only (which held items to recheck, on what evidence, and by when relative to their intended times); what remains "not supplied" stated as still unknown; and the observation that would reopen this record (a fixed item returned for recheck, a changed scheduled time or approval supplied in a new brief, or the owner's go-ahead supplied or withdrawn). The plain block follows this field, and the credit line closes the output.
Credit line, written exactly as the last line of the whole output, after the plain block: 出典：Skills Map v0.3, Scheduling operations and queue QA (S-22), 2026-12-15. Library maintainers.
END OUTPUT SPEC
The eight checks cover what is attached to an item, where it goes and when. Before the run, add a check for anything else this item must carry or avoid under the platform's current rules and the rules for this offer, and for anything in the news or in stock, price or availability that has changed since approval. Record each added check in the same way.
A check for an image, link or tag applies only where the item's format calls for one; otherwise write it as not applicable with the reason.
SK-A16 is the older code for `publishing-qa`.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SL1. Is the batch defined in Field 1 with its items, accounts, intended times with timezones, approval evidence as given, and the owner's go-ahead stated as given or written not supplied?
- SL2. Does Field 2 run all eight checks on every item (approval, image, links, language version, affiliate tag, credits, SEO fields, timing), each as pass, fail, or not supplied, with not applicable written only with its reason?
- SL3. Is every verdict in Field 3 per item, STAND only on a full pass, HOLD wherever any check fails or is not supplied, with each failing check named and no batch level upgrade?
- SL4. Does every held item in Field 4 name its defect, its owning seat or owner, and its exact release fix, with the recheck rule stated and its slot left empty?
- SL5. Does the output contain no fix made inside this skill (no rewritten text, swapped image, retargeted link, translated version, or supplied tag, credit, or field)?
- SL6. Is no unapproved item standing, and is no live loading, scheduling, posting, or publishing done or promised anywhere in the output where the owner's go-ahead is not supplied?
- SL7. Does Field 6 list standing and held items exactly as Field 3 states them, state the next check as a queue operation only, and keep unknowns unknown?
- SL8. Does the plain block claim nothing the framework output does not support, keep its next steps inside this Master's scope as checks, holds, and evidence gathering, and is the credit line exact and last?

## F5 Exclusions
Any rule resting on the library's own rules or the Checklist method (FW-OQA-026); approving, editing, or rewriting post content; creating, replacing, or retouching an image; retargeting a link or choosing its destination; translating or producing a language version; deciding whether publishing opens, which is the owner's word only; publishing or posting anything from this skill's output; a batch level pass that upgrades a held item; a check taken on trust from a label; refilling a held item's slot with an unchecked or unapproved item; stating a scheduled result (reach, reads, or response) as if a queue check could promise it.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or a refusal is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any verdict stated beyond its check record, D19 on every check result (must trace to the case sheet).

## F8 Reader layers
Order: decision first layer, then the framework output (the six fields), then the plain block closing the output, credit line last. Decision first layer: the conclusion in one sentence, one action this week, and what to decide today if anything; at most 2 numbers. Plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope as checks, holds, and evidence gathering) / スタッフへの伝え方; at most 3 numbers. At most 3 jargon terms across the reader layers, explained at first use. Reader layers are in Japanese. Plain wording: 止める for hold, 通る for stand, 紹介リンクの印 for affiliate tag.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: define the batch, run all eight checks on every item, give each item its verdict from the check record alone, route every held item back with its defect and release fix and leave its slot empty, state refusals and holds, close with standing and held items exactly as Field 3 states them with the next recheck and the reopening observation.
