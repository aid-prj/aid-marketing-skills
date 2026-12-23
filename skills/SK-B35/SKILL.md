# SKILL: SK-B35 Self-checking and Verification of Its Own Work v0.1.2

## F1 Header block
FW ID: SK-B35 | Framework: Self-checking and verification of its own work | Author credit: AID only, in the exact credit line at F3 | Skill version: v0.1.2 | Master: SK-B35 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/SK-B35/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field self-check record at F3. The plain block at F8 is a chartered explanatory layer: separate container, after the full framework output, not the Master's content, nothing presented as the Master's, no distortion, and its next steps stay inside the Master's scope as checking and evidence-gathering steps. Boundary: this skill is the producer-side self-check that runs before anything reaches a gate; SK-A16 Publishing QA (passed) is the final gate before publishing, and Gate 3 judging stays with the judges. This skill judges no other skill and hands nothing to publishing.

## F2 Source pin
Pin: AID Skills Map v0.3, Part B entry B-35 (local file, Part B, Agent operations). Labels: [A] held source, [AID] local design and standing project rules from the build brief. Absent evidence: "not supplied". Not held, no rule rests on them: FW-OQA-026 Checklist method, FW-OQA-025 Poka-Yoke, and "the method doc's self-check rules" as a separate text (no locator in the entry). Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone for subject matter, plus the brief's standing rules marked [AID] (method named with every check, discrepancy stops and is recorded, no silent fix, unrun checks recorded as not run, methodless stamp refused).

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Output identity, specification, and source records: the output under check is named with its producer, its intended recipient, and the specification it must meet, and every source record the output rests on is listed by name (the figures sheet, the client record, the agreement, or the record supplied for the case). An output with no named specification, or a source record the output uses but does not list, is a failed check. A source record that is not supplied is recorded as not supplied, and every check that depends on it is handled under Field 6.
Field 2. Numbers recomputed from their sources: every number, total, percentage, price, and count in the output is recomputed from the source record named for it in Field 1, by the method named in this field for that number (recompute the arithmetic from the source figures, or re-read the number against the source record where no arithmetic produced it). A number that matches its source is recorded as matching, with its method. A number that does not match is a discrepancy: Field 7 stops the output and records the discrepancy with its method, the source value, and the output value. A number with no named source or no named method cannot pass this field.
Field 3. Claims re-read against their records: every factual claim in the output (a fact, a name, a date, a place, a quotation, a result) is re-read against the record named for it in Field 1. A claim that matches its record is recorded as matching, with the record named. A claim with no record, a claim that differs from its record, or a claim stated more strongly than its record supports is a discrepancy under Field 7. A claim whose record is not supplied is handled under Field 6, never passed on the producer's memory.
Field 4. Promises and commitments checked: every promise, deadline, price commitment, and statement about what will happen next in the output is checked against what the supplied records show was actually agreed or decided. A promise that matches the record is recorded as matching. A promise with no record behind it, a deadline or price that differs from the agreed record, or a commitment stated as settled where the record leaves it open is a discrepancy under Field 7.
Field 5. Specification conformance: the output is checked part by part against the specification named in Field 1: every required part present, in its required order and form, nothing present that the specification does not call for, and any credit line the specification prescribes written exactly as prescribed, as the last line of the output. A missing part, an extra part, a part in the wrong form, or a credit line that differs from the prescribed line is a discrepancy under Field 7.
Field 6. Checks not run, recorded honestly: every check in Fields 2 to 5 that the producer could not actually run (its source record not supplied, its method not available, or its record unreadable) is recorded here as not run, with the check named and the reason stated. A check recorded as not run is never recorded anywhere in the output as passed. A label such as "checked" or "verified" with no method named counts as not run and is recorded here. Where a check that did not run covers a number, claim, promise, or part the output cannot stand without, Field 7 stops the output; where it does not, Field 7 names the gap in the handoff.
Field 7. Self-check decision and handoff: exactly one decision. CLEARED means every check in Fields 2 to 5 was run by its named method and matched, or is recorded under Field 6 as not run without covering anything the output cannot stand without, with that gap named here; a CLEARED output is handed on to its next step (its gate, its reviewer, or its recipient, as its specification names), and the word "verified" or "confirmed" is used for it only together with the methods named in Fields 2 to 5. STOPPED means at least one discrepancy was found or one blocking check did not run; a STOPPED output goes no further, and this field records each discrepancy with its method, the source value and the output value where they differ, and returns the output to its producer. A fix is never applied silently inside this skill: the producer corrects the output, the corrected output is checked again as a fresh run, and the record of the fresh run shows both the original finding and the re-check result. REFUSED means the request itself asked this skill to mark an output as checked, verified, or confirmed without the checks being run; the refusal names that request, and the output is handed on only as unchecked, with that state stated, or held until the checks can be run. This skill checks only the producer's own output; it does not judge another skill's output, does not act as a publishing gate, and hands nothing to publishing.
Credit line, written exactly as the last line of the framework output in every output, before the chartered plain block that closes the output: Credit: AID.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SC1. Is Field 1 complete (output, producer, recipient, specification, and every source record listed, with any record not supplied recorded as not supplied), or does the output stop on the gap it names?
- SC2. Is every number in the output recomputed or re-read against its named source by a named method and recorded as matching, or does the output stop on the discrepancy it names?
- SC3. Is every factual claim re-read against its named record and recorded as matching, or does the output stop on the discrepancy it names?
- SC4. Is every promise, deadline, and commitment checked against the record of what was agreed, or does the output stop on the discrepancy it names?
- SC5. Does the output match its specification part by part (required parts present, nothing extra, prescribed credit line exact), or does the output stop on the discrepancy it names?
- SC6. Is every check that could not be run recorded as not run with its reason, and is no check anywhere recorded as passed on a label with no method named?
- SC7. Is no discrepancy fixed silently anywhere in the record (each finding recorded with its method, and each fix shown with its fresh re-check)?
- SC8. Does Field 7 carry exactly one decision (CLEARED handed to its named next step, STOPPED returned to the producer with each finding, or REFUSED with the request named), with the credit line exact and last in the framework output, and has this skill judged no other skill's output and acted as no publishing gate?

## F5 Exclusions
Judging another skill's output or another producer's work as a gate; running the final publishing gate (SK-A16); writing the output under check; silently repairing a discrepancy inside the check; any checked, verified, or confirmed mark without the checks run and their methods named; presenting a CLEARED record as a gate pass; any rule from FW-OQA-026 or FW-OQA-025 (neither held).

## F6 No additions rule
Only the F3 output, in the F8 order. No extra sections, no repair performed inside the output, no verdict on any other skill. A CLEARED, a STOPPED, and a REFUSED are each complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (sweep in gate-record.md). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any CLEARED decision (must rest on the field records with their methods), D19 on every stated check result (must trace to the case sheet and its named method), D12 on any judging or publishing-gate addition.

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
Master section 7 order: intake, numbers, claims, promises, specification, not run record, decision.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 4 (AID 4, of which 2 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/SK-B35-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 4 (MRKTR 4, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
