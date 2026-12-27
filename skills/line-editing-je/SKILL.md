---
name: line-editing-je
legacy_id: SK-W13-JE
description: "Edit English written by a Japanese writer: signs of AI, translated phrasing, and sentences the writer can defend. Use after SK-W36 or a translation. For native English drafts, use SK-W13-EN."
version: "0.1.1"
---

# Line Editing and AI-Tell Removal (Japanese-writer variant)

## F1 Header block
FW ID: SK-W13-JE | Framework: Line editing and AI-tell removal | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.2 | Master: SK-W13-JE Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field editing output at F3 (claims record, tell and drift inventory, edited text, claim preservation check, defendability pass and flags, decision). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as editing and checking steps. JE variant only: the translationese classes and the defendability pass live in this file; the EN variant is a separate line and file with none of that material. The drift classes and the defendability pass are referenced from SK-W36 and SK-W18, both passed lines, and are not rebuilt here.

## F2 Source pin
Pin: channel drafting plan 2026-12-20, Section 5.5, SK-W13 entry; Natural Japanese Gate, a working file; SK-W36 lane files (passed); SK-W18 master.md (passed); all read first-hand in this lane, passages in Master source-gate. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Source and claims record: the draft as received, copied in full, and, where a source text exists (the writer's Japanese note or an earlier draft), that source copied beside it. Every claim in the draft is listed with its strength as written (settled, cautious, or unsure), every number and date, and every commitment (a promise, a price, a date, a quantity). Where no source text exists, the source is written "not supplied" and the draft itself is the claim record. Nothing is edited before this field is complete.
Field 2. Tell and drift inventory: every candidate edit listed before any edit is made, each tied to its line and classified as one of: AI tell (generic hype, empty transition, over-smooth parallelism, filler intensifier, vague booster with no named source, stock closing), translationese drift (strength upgrade, generalization, invented detail, subject shift, register shift, referenced from SK-W36 and SK-W18 and not rebuilt here), or wording only (meaning, strength, and subject unchanged). An item that fits no class is not edited.
Field 3. The edited text: AI tells removed or rewritten in plain words, translationese drift restored to the Field 1 source wording, wording-only edits made. Claims are never changed by an edit: strength, numbers, dates, and commitments stay exactly as Field 1 records them. A sentence whose only clean edit would change its claim is left in its source wording and carried to Field 5 as a flag.
Field 4. Claim preservation check: the edited text compared with Field 1 claim by claim. For each claim: strength equal, numbers and dates equal, commitments equal, subject equal. Any difference found is classified by the Field 2 classes, restored to the source, or, where restoration is not possible without the writer, flagged in Field 5. The check result is stated per claim, never as a general pass.
Field 5. Defendability pass and flags: each remaining sentence is one the writer can defend, meaning the writer can say in Japanese where it came from (their own experience or a checked source) and what it does and does not claim (the pass referenced from SK-W36, not rebuilt here). A sentence the writer cannot defend, and every sentence carried from Field 3 or Field 4 whose clean edit would change its claim, is flagged here for the writer with the reason and the exact wording at stake. A flagged sentence is never edited silently, sharpened, softened, or cut by this skill; the writer decides.
Field 6. Result and decision: one decision (release, release with flags for the writer to settle, or return to the writer), the tells removed and the drift restored stated in one line, the flags from Field 5 listed or stated as none, and one sentence on what this edit did not change.
Credit line, written exactly as the last line of every output: 出典：AID
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- LE1. Is Field 1 complete (draft copied, claims with strengths, numbers, dates, commitments; source copied or "not supplied") before any editing?
- LE2. Is every edit in Field 3 inventoried in Field 2 under a named class, with no unclassed edit made?
- LE3. Does the edited text pass the read-aloud standard (no re-read phrase, subjects present, sounds like a person)?
- LE4. Is every drift item restored to the Field 1 source wording, with no invented detail kept?
- LE5. Does Field 4 prove claim preservation per claim (strength, numbers, dates, commitments, subject equal)?
- LE6. Is every claim-changing edit flagged in Field 5 with its reason and exact wording, and none made silently?
- LE7. Was the defendability pass run sentence by sentence, and does Field 6 list every flag or state none?

## F5 Exclusions
Structural revision and reordering of sections; drafting a new text (SK-W36); glossary and register decisions as a standing record (SK-W18); strengthening, softening, or completing a claim for effect; cutting a claim-carrying sentence to remove a tell; settling a flag in the writer's place; growth, posting, and scheduling; EN variant material; any presentation of the sibling lines' methods as this line's invention.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A flag list is part of Field 5 and Field 6, never a separate advice section.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any release decision, D19 on every claim, number, and commitment (must trace to Field 1).

## F8 Reader layers
Order: layer 1, layer 2, layer 3, credit line exact and last. Layer 1: three lines in plain Japanese (conclusion, this week's action, today's decision), at most 2 numbers. Layer 2: the six fields in order. Layer 3: plain block in plain English for English readers: Conclusion / Why / Next steps (up to 3, this week, in scope, with who, when, what, effort and money) / How to say it. At most 3 jargon terms in layers 1 and 3, explained at first use. Plain wording: a tell is a set phrase that marks the text as machine written; drift is a place where the English moved away from the Japanese source; a flag is a mark asking the writer to decide.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: record the claims, inventory by class, edit and restore, prove preservation claim by claim, run the defendability pass and raise flags, decide.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

### Master Section 14 Fidelity Test Pack
NOT HELD: Master Section 14 fidelity test pack is not held in the accessible Drive/repo sources for `SK-W13-JE`. Settling source: SK-W13-JE Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.. Never reconstruct missing test items; hold Section 14 certification open until the settling source is supplied.

## Version note (2026-12-28)
- v0.1.1 (2026-12-28): Astra batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim D1-D21); Item 3 (Sec 14 NOT HELD note).
