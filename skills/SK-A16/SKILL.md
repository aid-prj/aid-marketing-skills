# SKILL: SK-A16 Publishing QA and Operations v0.1.2

## F1 Header block
FW ID: SK-A16 | Framework: Publishing QA and operations | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.2 | Master: SK-A16 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/SK-A16/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field QA record at F3. The plain block at F8 is a chartered explanatory layer: separate container, after the full framework output, not the Master's content, nothing presented as the Master's, no distortion, and its next steps stay inside the Master's scope as checking and evidence-gathering steps. Boundary: this skill checks and decides; it does not write, edit, design, check credits or numbers itself, schedule, or publish.

## F2 Source pin
Pin: AID Skills Map v0.3, Part A skill 16 (local file, item 16). Labels: [A] held source, [AID] local design and standing project rules from the build brief. Absent evidence: "not supplied". Not held, no rule rests on them: RULEBOOK, FW-OQA-026 Checklist method, and the internal checklists of SK-A21 and SK-W24 (only their passed records are required). Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone for subject matter.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Piece identity and version completeness: the piece named with its platform, its title, and its version set. Where the plan for the piece requires both language versions, the _JA and _EN versions are each present and each is the current version; a missing version, a stale version standing in for the current one, or a version whose language label does not match its contents is a failed check. Where the plan requires one language only, that requirement is stated and the absent version is recorded as not required, never as missing.
Field 2. Images present and passed: every image slot named in the piece plan is filled with the intended image in its finished form, in the right slot, at the size the platform requires as supplied. For every image item, the record shows the image was shown to the owner in its finished form and passed by him before any publishing step; an image with no such record, an image still in draft form, or an image in the wrong slot is a failed check. A piece with no image slot records that fact and this field is marked not applicable with its reason.
Field 3. Links and affiliate tags: every link in the piece is opened or otherwise verified against its named target as supplied, and resolves to that target; a link that fails, redirects to a different target, or has no named target is a failed check. Where the piece plan requires an affiliate tag, the tag is present on the links it covers and is the tag the plan names; a missing tag, a tag on a link it does not cover, or a tag that differs from the plan is a failed check. A piece with no links, or no affiliate requirement in its plan, records that fact and the affected part of this field is marked not applicable with its reason.
Field 4. Credits and licences: the piece carries a passed credit and licence check record under SK-A21 for every credited work, quotation, figure, and licensed asset it uses, and every credit line in the piece matches that record exactly. A piece with no passed SK-A21 record, a credit that differs from the record, or an asset whose licence the record does not cover is a failed check. A piece using no credited or licensed material records that fact and this field is marked not applicable with its reason.
Field 5. Numbers check: every number, statistic, ranking, price, and comparison in the piece carries a passed numbers check record under SK-W24. A number with no such record, a number that differs from the record, or a comparison the record does not cover is a failed check. A piece with no numbers records that fact and this field is marked not applicable with its reason.
Field 6. SEO fields: the search fields the platform requires as supplied (title field, description, and tags or their platform equivalents) are each present, filled with the piece's own settled text, and match the piece they describe. A missing field, an empty field, a field copied from a different piece, or a field that describes a different piece is a failed check. Where a platform supplies no such fields, that fact is recorded and this field is marked not applicable with its reason.
Field 7. QA decision and handoff: exactly one decision. READY means every applicable field above passed and every not applicable field carries its reason; a READY piece is handed to the scheduling step only, where it is scheduled and the scheduled batch is shown to the owner in chat under the publishing approval mechanic (his silence is approval and the posts fire at their scheduled times; a reply from him stops or changes them), and this skill itself publishes, posts, and schedules nothing. STOP means at least one check failed; a STOP piece goes no further, and this field names each failed check, the fix each failure needs, the owner of each fix, and the next check (a fresh run of this skill on the corrected piece). A failed check never waves a piece through, and no field may be marked passed on a promise that a fix will happen later.
Credit line, written exactly as the last line of the framework output in every output, before the chartered plain block that closes the output: Credit: AID.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- QA1. Is Field 1 complete (piece, platform, title, version set, and the language requirement as planned), or does the output STOP on the version failure it names?
- QA2. Is every image slot filled with the intended finished image, and does every image item carry the record that the owner saw it in finished form and passed it, or does the output STOP on the image failure it names?
- QA3. Does every link resolve to its named target, and is every required affiliate tag present and correct, or does the output STOP on the link or tag failure it names?
- QA4. Does every credited or licensed item carry a passed SK-A21 record with its credit matching that record exactly, or does the output STOP on the credit or licence failure it names?
- QA5. Does every number and comparison carry a passed SK-W24 record, or does the output STOP on the numbers failure it names?
- QA6. Is every required SEO field present, filled with this piece's own settled text, and matching this piece, or does the output STOP on the SEO failure it names?
- QA7. Is every not applicable field marked not applicable with its reason stated, and is no field marked passed on a promise of a later fix?
- QA8. Does Field 7 carry exactly one decision (READY handed to the scheduling step only, or STOP with each failed check, its fix, its owner, and the next check named), with the credit line exact and last in the framework output, and has this skill published, posted, and scheduled nothing?

## F5 Exclusions
Writing or editing the piece; making or retouching images; performing the SK-A21 or SK-W24 checks; writing SEO text; scheduling, posting, or publishing anything; a field passed on a promise or an impression; any rule from RULEBOOK or FW-OQA-026 (neither held).

## F6 No additions rule
Only the F3 output, in the F8 order. No extra sections, no fix performed inside the output, no scheduling performed. A READY and a STOP are each complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (sweep in gate-record.md). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any READY decision (must rest on the field records), D19 on every stated check result (must trace to the case sheet), D12 on any publishing or scheduling addition.

## F8 Reader layers
Order in every output: one opening decision line, then layer 2 (the seven fields in order, ending with the credit line exact as the last line of the framework output), then the plain block as the chartered closing layer that ends the output. Plain block shape, fixed: 結論 / なぜ / 次にやること (up to 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 numbers in the plain block, at most 3 jargon terms explained at first use, plain block claims no more than layer 2.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: intake, versions, images, links and tags, credits, numbers, SEO fields, decision.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 3 (AID 3, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/SK-A16-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 3 (MRKTR 3, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
