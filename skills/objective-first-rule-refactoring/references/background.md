## F2 Source pin and evidence discipline
- Basis: objective-first rule refactoring standard (2026-12-29): every rule is kept, rewritten, or retired according to the current outcome it serves, and the refactored rule set is adopted only after a logged comparison shows that fresh agents make better edge-case judgments with it.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded run; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` an objective that cannot be reconstructed from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Objectives are outcomes.** An objective names a change for a user, reader, or system. Restating the action ("include 3 images so that the article has 3 images") is not an objective.
  2. **No invented objectives.** If the objective cannot be reconstructed from evidence, record it as unknown. A plausible guess may be written only as a question to the Owner for confirmation.
  3. **Current validity.** An objective that was valid when the rule was written must still apply to the current Deliverable Objective / Target CTA and environment.
  4. **Invariants are exceptions.** Only legal or compliance requirements, platform technical constraints, and safety or security boundaries qualify as hard invariants. Preference, habit, and house style do not.

     Decide by the test in SKILL.md: someone other than the requester sets the constraint, and the requester alone cannot waive it. A binding constraint from another source that meets the test also qualifies.
  5. **Trace every rule.** Every original rule appears in the classification table, including rules retained unchanged and rules removed.
  6. **Model-agnostic and tool-agnostic.** Any execution environment and any grader the requester chooses may be used.

## Worked Example (brand-agnostic)
Illustrative example only. Input: a content checklist for an explanatory article. Deliverable Objective: help readers understand a process. Target CTA: readers try the process themselves. Owner for confirmation: the editorial owner.
- Rule 1: "Include 3 images." Reader feedback records that readers got lost in multi-step processes when the article was text only.
- Rule 2: "Show a disclosure before any paid recommendation." The supplied compliance record states that applicable advertising law requires the disclosure before the recommendation.
- Rule 3: "Keep each paragraph under 200 characters." Change history shows this matched a retired publishing system's field limit. The current system has no such limit.
- Rule 4: "Always copy the archive mailbox." No origin evidence exists. It may relate to record retention.

| # | Original rule | Objective | Failure mode | Evidence | Classification | Disposition |
|---|---|---|---|---|---|---|
| 1 | Include 3 images. | Readers understand the process quickly. | Readers lose track of how the steps connect. | [SUPPLIED] reader feedback | OBJECTIVE_DERIVED | rewritten |
| 2 | Show a disclosure before any paid recommendation. | Readers know a recommendation is paid before they consider it. | Readers are misled and the publisher breaks the law. | [SUPPLIED] compliance record | HARD_INVARIANT | kept |
| 3 | Keep each paragraph under 200 characters. | Fit a retired system's field limit. | Nothing breaks in the current system. | [SUPPLIED] change history | OBSOLETE | removed after owner approval |
| 4 | Always copy the archive mailbox. | unknown | unknown | [UNKNOWN] | PENDING_CONFIRMATION | retained pending owner |

Refactored rule 1:
- **Objective:** Readers understand the process quickly enough to try it themselves.
- **Why It Matters:** Text alone can make the order and connections between steps hard to follow. Images that add nothing distract readers and slow them down.
- **Guiding Principle:** Add an image only where it explains a point better than text, and leave it out where text is already clear.
- **Example Implementation:** A flow diagram showing the steps of the process. This is an example, not a quota; an article may use no images or several.

Retained rule 2:
- **Rule:** Show a disclosure before any paid recommendation.
- **Why This Is Non-Negotiable:** Legal requirement. The supplied compliance record states that applicable advertising law requires disclosure before a paid recommendation; omitting it misleads readers and breaks the law.

Owner question for rule 4: What does copying the archive mailbox protect, and is it required for record retention or security? The rule stays in place until the editorial owner answers.

Verification plan: pre-register three edge cases. (1) A short article whose single idea is already clear in text: use no images. (2) An article describing a complex process with several branches: add a diagram that explains the branches. (3) A paid recommendation placed in the middle of an article: show the disclosure before it. Run fresh, isolated agents on the raw checklist and on the refactored rule set, grade blind, and log the scores. Until that log exists, the record is provisional and verification is `HOLD: Research Required`.
