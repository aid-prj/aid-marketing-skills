## F2 Source pin and evidence discipline
- Basis: feedback-to-system loop standard (2026-12-29): every piece of human feedback or output flaw is treated as a signal about the system that produced the output, and is closed only when the system has been upgraded, affected outputs have been rebuilt from the upgrade, and an independent verifier has confirmed the result.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or run; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a root cause or objective that cannot be reconstructed from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Signals are evidence, not noise.** Record every signal, including small ones and ones that look like one-off edge cases. A signal dismissed as one-off is lost as evidence of a system gap.
  2. **Fix the cause, not only the symptom.** A corrected output is a by-product of the loop, never its completion.
  3. **Objectives are outcomes.** An objective names a change for a user, reader, or system. Restating the requested edit is not an objective.
  4. **No invented causes.** If the root cause or objective cannot be reconstructed from evidence, record it as unknown and ask the Owner for confirmation.
  5. **Layer by distribution.** Classify a lesson by who can reuse it, not by where the feedback happened.
  6. **Separation of duties.** The author of a change does not verify it.
  7. **Model-agnostic and tool-agnostic.** Any execution environment, repository host, or review process the requester chooses may be used.

## Worked Example (brand-agnostic)
Illustrative example only. Feedback Signal: a reviewer writes "The guide explains the setup steps, but I could not tell which step depends on which, so I gave up halfway." Source: review notes, dated. Affected Output: a setup guide, version 3. Deliverable Objective: readers complete the setup themselves. Target CTA: readers finish setup and start using the product. Owner for confirmation: the documentation owner. Independent Verifier: a reviewer who did not write the guide or the skill change.

1. **Capture the Signal.** A ledger entry records the verbatim comment. The ledger shows one earlier entry where readers said a multi-step guide was hard to follow. The new entry is linked as a repeat.
2. **Root Cause and Underlying Objective.** The Production Chain Map shows the guide-writing skill asks for numbered steps but never asks the writer to show dependencies between steps, and the review check looks only at completeness. Root cause: the producing skill and its review check do not address step dependencies. Underlying objective: readers understand how the steps relate well enough to finish setup.
3. **Objective-First Lesson.**
   - **Objective:** Readers can see which steps depend on earlier steps and follow the sequence without guessing.
   - **Why It Matters:** When dependencies are hidden, readers stall or make errors partway through and abandon the setup before the Target CTA.
   - **Guiding Principle:** Where the order or dependency between steps affects whether readers can proceed, make that relationship visible in the form that shows it most clearly.
   - **Example Implementation:** A short dependency diagram, or step labels that name the earlier step each one requires. These are examples, not quotas.
   No hard invariant applies.
4. **Meta Layer.** The lesson applies to any organization writing procedural guides in this domain, and project specifics can enter through generic slots. Layer 1, brand-agnostic domain capability.
5. **Pave and Wire.** The principle is added to the guide-writing skill as a new version, and a dependency check is added to the review skill. Both changes go on a feature branch and are proposed in one pull request. Nothing is pushed to the default branch.
6. **Cascade and Rebuild.** Tier 1: no foundational document changes. Tier 2: the guide template is marked targeted align to add a place for dependencies. Tier 3: the setup guide and two other procedural guides are marked high impact and rebuilt by rerunning them through the upgraded skill.
7. **Independent Verification and Knowledge Capture.** The Independent Verifier reads the rebuilt guides against the objective, confirms that dependencies are visible, and asks one fresh reader to follow the setup guide. The result is recorded as PASS, the ledger entry is marked VERIFIED, and the documentation owner accepts closure.
