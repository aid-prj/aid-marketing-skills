---
name: japanese-x-channel
legacy_id: FW-MED-021
version: "0.1.5"
description: "Cut a finished Japanese note article into Japanese X posts, with a claim sheet and character count. Use after the article is finished. For English posts, use SK-W08-EN or SK-W08-JE."
---

# Japanese X channel skill

## F1 Header block
FW ID: FW-MED-021 | Framework: Japanese X channel skill (catalogue entry 601, proposal P7) | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.4 | Master: FW-MED-021 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Japanese X cut at F3, from a finished Japanese note draft taken as given, in the AID voice. Where its rules restate the SK-W08-JE or SK-W09-JE discipline, the Master credits the channel plan basis on its face; this skill contains none of the siblings' English-publication or cross-language material. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as cutting and checking steps.

## F2 Source pin
Pin: audit reconciliation 2026-12-20, section 3 proposal P7 and finding A3; channel drafting plan 2026-12-20, Section 3.1 (X counting rules: 280 weighted characters, link 23, emoji 2, threads open to every account, self-contained units), Section 8.4 (the Japanese cutting forms) and Section 7.1 (the cutting job). Labels: [A] reconciliation and plan basis, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Article claim sheet: the article's title, its one-sentence conclusion in the article's own terms, every claim a post may rest on (each pointed to where the article states it), every number exactly as the article states it, and the article's stated limits and unknowns. A claim the article does not make is never listed.
Field 2. Cut decision: one of three, with its reason stated from Field 1. Single posts, where the article carries standalone claims that each fit one post. A thread, where the article's claims need a sequence and each unit can stand alone. No honest cut, where nothing in the article survives cutting honestly; the reason names which test failed (a claim that needs its context to stay true, a number the article itself leaves unsettled, or a conclusion the article itself leaves undecided), and Fields 3, 4 and 5 then record that no posts are returned.
Field 3. Cut map and posts: for a single-post cut, the finished Japanese posts, numbered, each printed alone, each carrying one idea only and naming its cutting form (judgment line, misunderstanding cut, one thing to do this week, or red flag) and the Field 1 claim it rests on. For a thread cut, the units, numbered in order, each self-contained, each naming what it talks about inside the unit, the first unit standing alone as a complete post and the last unit closing to the article named in Field 1. For a no-cut return, this field states that no posts are returned and repeats the Field 2 reason in one sentence.
Field 4. Weighted count: for each post or unit, its weighted character count under the X counting rules (280 maximum, every link counts as 23, every emoji counts as 2), and whether it complies. A post over 280 weighted characters is cut again or dropped, never escaped by splitting one idea across posts. For a no-cut return, this field records zero posts and no counts.
Field 5. Fidelity verdict and exclusions surfaced: the verdict that no claim, number, or cause appears in any post that Field 1 does not carry, checked post by post; what the cut leaves out and why; and the exclusions for this case, naming what the posts do not claim. For a no-cut return, this field records the fidelity reason no post could pass: the claim, number, or conclusion that could not be carried honestly.
Field 6. Handover note: the posts are drafts only; nothing is posted or scheduled by this skill, and publication stays held. For a no-cut return, this field names what would have to change in the article for a cut to become possible, as an observation about the article, not as an instruction to rewrite it.
Credit line, written exactly as the last line of every output: 出典：AID
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SC1. Does each post carry one idea only, statable in one sentence in Field 3?
- SC2. Is each post at or under 280 weighted characters, with links counted as 23 and emoji as 2?
- SC3. Does every claim, number, and cause in every post trace to a Field 1 claim, with nothing added?
- SC4. Does Field 1 carry the title, the conclusion, the claims with pointers, the numbers as written, and the limits, from the article only?
- SC5. Does the Field 2 decision match the article, and, for a no-cut return, are there no posts anywhere in the output, with the failed honesty test named?
- SC6. Does each single post perform its named form, and is every thread unit self-contained, the first standing alone and the last closing to the article?
- SC7. Is the output free of English-channel material, article rewriting, and posting or scheduling, with exclusions surfaced, the handover note present, and the credit line exact and last?

## F5 Exclusions
English posts and threads (SK-W08-JE, SK-W09-JE, and their EN variants); X Articles and Premium long posts; finishing, editing, or rewriting the note article; summarising the article instead of cutting it; growth, scheduling, posting, or publishing of any kind; any claim, number, cause, or example not in the article; splitting one idea across posts to escape the budget; padded posts for a case that fails the honesty tests.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A no-cut return, with its reason, is a complete output for that article.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any keep or no-cut decision, D19 on every claim and count (must trace to the case sheet or a shown count), D20 on uniform quality across cases.

## F8 Reader layers
Order ①, ②, ③. ① three lines, in Japanese, at most 2 numbers. ② Fields 1 to 6 in order, posts in Japanese, credit line exact and last. ③ plain block, in Japanese: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 文字数の数え方 for weighted count, つなげた短い投稿 for thread.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: build the claim sheet from the article, run the honesty tests and decide the cut form, name the form and one idea per post, draft in the AID voice from article claims only, count weighted, check fidelity post by post, close with the handover note. A case failing the honesty tests returns no posts and says why.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-MED-021` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Template status:** No pre-built slide template exists for `FW-MED-021` in the AID 249-framework slide index (The result is the posts. The post templates belong to the social calendar). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
