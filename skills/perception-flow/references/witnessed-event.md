# Witnessed-event form (moved word for word from SKILL.md, 2026-12-31; part of the skill)

The box forms here apply to the samples a reader meets. The sheet's box holds the general stimulus: [stimulus and samples](stimulus-level.md).

## Witnessed-event form and intended-shift scoring (v0.2.31, evidence checks v0.2.32)

- **Reading the stimulus rules for any offer:** the reader is the locked Target Reader of this brand, and "work" or "task" means the moment of that reader's life or job in which the offer matters. A stimulus may be any of the 4P. Where it is not words, write the observable event the reader meets, and test that description. `solo_viable` means that one such reader can take the box 7 step alone with what they have; it does not call for a sole trader.

- Objective: every box causes its intended perception shift in at least 6 of 10 blind readers.
- Boxes 3 to 7 require `statement_form: "witnessed_event"` and a declared `observed_event`. A general claim, capability statement or comparison in those boxes fails `GENERAL_CLAIM_IN_EVENT_BOX`. The per-box form policy is configurable data (`form_policy` or `--form-policy`).
- Past or completed witnessed endings are allowed in event boxes only. Inner-state narration, quoted inner thoughts, ad-style before/after wording, 今回は anecdotes, hook questions, and an anonymised or hidden company name (`COMPANY_NAME_HIDDEN` backstop) stay refused.
- Each blind reaction records `reaction_type`: `intended_shift`, `recognition_only` or `none`. Only `intended_shift` counts toward the 6/10 floor. `recognition_only` is logged separately and cannot pass boxes 2 to 7 (`RECOGNITION_ONLY_NOT_SHIFT`). Agreement is computed on `intended_shift`.
- A term from a locked upstream record is accepted in any box only as a documented deliberate paraphrase: source record ID or file, lock version or date, and the source text cited. Undocumented entries fail `DELIBERATE_PARAPHRASE_UNDOCUMENTED`. The CTA-only `--brand-terms` mechanism stays for everything else.
- Each transition lists `required_evidence` entries with stable ids; each candidate declares `evidence_id` and a literal `evidence_span`, and a blind verifier records `evidence_judgement` for the selected candidate. Boxes 6 and 7 together cover the request-and-verify pair. Box 7 declares `solo_viable: true` and a rationale, and must work for a solo practitioner.
- A transition's `required_evidence` names the observable cause that produces the `to` perception, never the literal act or end state in the `to` text. Objective: when the evidence describes the end state, every candidate reads as a report of that end state, and readers it does not apply to have nothing to react to. Backstop traced to that objective: `REQUIRED_EVIDENCE_RESTATES_TARGET` flags a description whose key verb or noun mirrors the `to` clause. See references/writing-stimuli.md.
