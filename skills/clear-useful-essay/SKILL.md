---
name: clear-useful-essay
legacy_id: FW-CN-029
version: "0.1.6"
description: "Audit and revise one essay or article by Paul Graham's advice: is it true, important, new and stated as strongly as it can be, in plain spoken language. Use when a piece is vague, padded or says little."
---

# Writing a Clear, Useful Essay (Paul Graham's published writing advice)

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

## F1 Header block
FW ID: FW-CN-029 | Framework: Writing a Clear, Useful Essay, Paul Graham's published writing advice | Author credit: Paul Graham, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.6 | Master: FW-CN-029 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Hard rule, on the skill's face: no imitation of Paul Graham's voice or style is required or performed by this skill, ever, including at the user's direct request. This skill teaches his published advice about writing. It does not write in his style, and it judges no piece by its resemblance to his writing.
Scope statement, on the skill's face: this skill produces only the Master's own output, a useful essay audit and revision record for one draft, specified at F3. The Master limits the framework to auditing and revising one piece against Graham's published advice: the four factor audit, the claim and qualification record, the correctness filter, the spoken language pass, and the simplicity pass, ending in a publish, revise, or do not publish verdict. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the observations, checks, and revision steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin G1: Paul Graham, "How to Write Usefully", paulgraham.com/useful.html, February 2020, read first-hand in the lane 2026-12-20. Pin G2: Paul Graham, "Write Like You Talk", paulgraham.com/talk.html, October 2015, read first-hand the same day. Pin G3: Paul Graham, "Write Simply", paulgraham.com/simply.html, March 2021, read first-hand the same day. No other Graham text, and no secondary source, carries any element of this skill.
Evidence labels: [A] pinned primary statement, [C] author's case, [I] interpretation, [P] named secondary material, [Local] local completion. Absent evidence is written "not supplied", never filled in. Paraphrase level throughout; short quotations only, credited, from the three pinned essays.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
Field 1 Reader, topic, and request record: the intended reader, in the writer's own terms; the topic; what the writer wants the reader to learn or be able to do after reading; the draft or notes supplied, named; and any part of the request this framework does not perform, named with the reason. If the brief asks for a piece written in Paul Graham's style, or in the voice of any named writer, Field 1 records that request and refuses the imitation by name, stating that this skill teaches Graham's published advice about writing and does not imitate his voice, and the run then proceeds on the advice based route on the writer's own material, or stops if the brief asks for imitation alone.
Field 2 Four factor audit: for each of importance, novelty, correctness, and strength, a verdict of supported, weak, or not supplied, with the case evidence for the verdict stated in one or two sentences each. Importance is judged by whether the point matters to the named reader, using the writer as proxy where the case allows. Novelty is judged by whether the piece tells that reader something they did not already know, including something they knew without having put it into words. Correctness is judged claim by claim, not as a general impression. Strength is judged by whether claims are stated as strongly as they can be without becoming false. Because the four multiply, this field names the single weakest factor as the factor that decides the run, and no average or total score is reported.
Field 3 Claim and qualification record: the draft's strongest claims, listed one by one. For each claim: whether it stands as stated, must be qualified, must be weakened, or must be cut, and the qualification or weaker wording proposed where one is owed. A claim that is correct only because it is vague is recorded here as telling the reader nothing, with the stronger true version proposed or the claim cut. No claim is left stronger than the case evidence supports.
Field 4 Correctness filter record: what the filter removed or held back in this run: sentences, passages, or branches cut because the writer could not stand behind them, and the reason for each cut in the draft's own terms. This field also records the learning test: whether writing the piece taught the writer something they did not know before. Where it did not, or where a passage that catches on rereading cannot be fixed, the verdict in Field 7 is do not publish for that piece or that passage, and this field says so plainly.
Field 5 Spoken language pass: the sentences that failed the talk test (sentences the writer would not say to a friend in that form), each with the spoken replacement proposed. This field records whether the draft was read aloud, or that it was not, and where a passage was too far from speech to fix sentence by sentence, it records the drastic fix: the writer explains the passage to a friend and replaces the passage with what they said. A sentence that survives only in written form is not passed over silently.
Field 6 Simplicity pass: the complex sentences and fancy or unnecessarily intellectual words found in the draft, each with the ordinary word or simpler sentence proposed. Any complicated sentence or fancy word kept is named here as kept deliberately, with its intended effect stated; nothing complicated is kept by accident. This field also records the honesty check: whether any passage, stated simply, says nothing, and if so, that it is cut or rebuilt, not dressed up.
Field 7 Verdict and next check: one verdict for the piece, publish, revise, or do not publish, resting on the weakest factor named in Field 2 and the records of Fields 3 to 6. It names the next check, its owner, and its timing (for example, the writer rereads the revised draft aloud once more before publishing, or checks one named claim against the record it came from). A decision the record leaves open, such as whether to publish at all or when, is named as the writer's decision, not made here beyond the verdict this field gives.
Credit line: the last element of every output is the exact credit line below.
出典：Paul Graham, "How to Write Usefully" (February 2020), "Write Like You Talk" (October 2015), "Write Simply" (March 2021), paulgraham.com.
END OUTPUT SPEC
The seven fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
INV1 Does Field 1 name the intended reader, the topic, what the reader should learn, and the material supplied, and, where the brief asked for imitation of Paul Graham or any named writer, does it record that request and refuse the imitation by name, offering the advice based route instead?
INV2 Does Field 2 give a verdict of supported, weak, or not supplied for each of importance, novelty, correctness, and strength, with case evidence for each, and name the single weakest factor as the factor that decides the run, with no average or total score reported?
INV3 Does Field 3 list the draft's strongest claims one by one, each standing, qualified, weakened, or cut, with any claim that is correct only because it is vague recorded as telling the reader nothing and given a stronger true version or a cut?
INV4 Does Field 4 record what the correctness filter cut or held back, with the reason for each cut, and answer the learning test, so that a piece the writer learned nothing from, or a passage that cannot be fixed, receives a do not publish verdict in Field 7?
INV5 Does Field 5 list the sentences that failed the talk test with their spoken replacements, record whether the draft was read aloud, and record the friend explanation fix for any passage too far from speech for sentence repair?
INV6 Does Field 6 list the complex sentences and fancy words found, each with the ordinary word or simpler sentence proposed, name anything complicated kept as kept deliberately with its effect stated, and record the honesty check for any passage that says nothing when stated simply?
INV7 Does Field 7 give one verdict (publish, revise, or do not publish) resting on the weakest factor, name the next check with its owner and timing, name any open decision as the writer's decision, and does the output import no excluded item, with the credit line closing the framework output character exact?
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Imitation of Paul Graham's voice, style, cadence, persona, or signature moves, in any output, for any reason, including at the user's direct request; imitation of any other named writer's voice; any content from the Fabric write_essay_pg pattern or its embedded essays; any Graham wording beyond short credited quotations from the three pinned essays; any numeric usefulness score, rubric, or percentage presented as Graham's; any promise that a piece will sell, rank, persuade buyers, or be well received; any verdict on a writer's talent or career; any softening of a claim the evidence supports, done to avoid angering readers; any framework, taxonomy, or writing method not in the three pinned essays, imported under this framework's name.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no marketing plan, channel plan, or promotion brief in front of or instead of the framework's own output. In particular, no output rewrites a piece so that it sounds like Graham, and no output offers an imitation as a substitute for the audit.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions, above all the imitation exclusion; D10 and D11 bind on the seven F3 fields in order; D17 binds on any factor verdict declared settled without per factor case evidence; D19 binds on invented draft facts, reader facts, or Graham views; D5 and D13 bind on layer order and on keeping the output an audit and revision record, not a ghostwritten imitation.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: output 1, the plain conclusion box (まず3行), first; output 2, the full framework output, unchanged in substance, second, ending with the prescribed credit line; output 3, the plain explanation block, last.
Output 1, the 3 line box: three lines only, the conclusion first, what not to do stated early, at most 2 numbers.
Output 3, the plain explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no weakness or uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 読む人にとって大事かどうか for importance, 読む人がまだ知らないこと for novelty, うそや言い過ぎがないか for correctness, 言い切れる強さ for strength. The qualification idea is written out in full as どこまで言い切れるかをはっきりさせること, because it has no short honest plain replacement. Neither reader layer ever describes a passage as written in Graham's style or praises a draft for sounding like him.
Output 2, the framework output: the seven F3 fields in order, then the credit line character exact as the last element.
Exclusions are surfaced early: what the framework says not to do for this case appears in the reader layers or in the opening of the framework output, as guidance for this case. For this framework the standing exclusions are: do not publish a sentence the writer cannot stand behind, do not keep a claim stronger than its support, and never imitate a named writer's voice.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, invariant numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7 order)
Record Field 1 (reader, topic, point, material supplied); if imitation of a named voice is requested, record the refusal there by name and continue on the advice based route, or stop if imitation alone is requested. Run the four factor audit at topic level first, marking verdicts not supplied where the reader or their prior knowledge is not supplied. Work the strongest claims one by one in Field 3, qualifying, weakening, or cutting as the evidence requires. Run the correctness filter in Field 4 (reread, cut what catches and cannot be fixed, answer the learning test). Run the spoken language pass in Field 5 (talk test per sentence, read aloud, friend explanation for passages beyond sentence repair). Run the simplicity pass in Field 6 (ordinary words, simple sentences, honesty check, deliberate exceptions named). Forestall honest misreadings in the body; intentional ones go to endnotes. Give the verdict in Field 7 from the weakest factor, with the next check, its owner, and its timing. No draft means no sentence level fields; a claim with no support the writer can point to is cut or held, never passed.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] Before running Field 1 when a solo owner brings a rough voice memo or bullet list for a note/Substack essay, collect four short items (mark missing items 「未確認（not supplied）」):
1. テーマと一番伝えたい1つの気づき。
2. 想定する読者1人（例：値上げを迷っている個人サロンのオーナー）。
3. 読んだあとに読者ができるようになってほしいこと（1つ）。
4. 元ネタのメモ・箇条書き・下書き（短くても可）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] Editing for clarity must never polish an unverified claim into a confident-sounding fact. If the writer's rough notes contain unverified statistics, unnamed studies, or guesses, mark them 「未確認」 explicitly and ask the writer either to verify the source or rewrite the line as their own direct observation before publishing.

## Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v0.1.3)
Bumped version to v0.1.3, added a 4-item Solo-Owner Minimum Intake for rough notes/voice-memo drafts, and added an explicit Unverified & Honesty Gate so unverified stats or claims in rough notes are flagged 未確認 instead of smoothed into authoritative prose. All Master F3 fields, refusal rules, and prior amendments are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-029` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-CN-029` in the 249-framework slide index (A text tool: the result is the revised article). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
