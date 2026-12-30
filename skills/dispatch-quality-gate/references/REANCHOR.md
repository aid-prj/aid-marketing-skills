# Session Re-Anchor: Dispatch Quality Gate 2.0.3

Read at the start of each session and after a context summary.

1. Foundation order first: Strategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> Brief. Never infer a Perception Flow Model stage when the sheet itself is not LOCKED.
2. Lock STAC objective and scoring criteria BEFORE any draft. A lock time later than a draft is a hard FAIL.
3. Run pre-design research before the first draft. A missing research record holds the output.
4. Generate every delegation brief with aid_brief_build.py from a PASSing dispatch manifest; never write briefs from memory. Receivers refuse briefs without an attached PASS receipt.
5. Every deliverable shown to the owner or published requires a non-maker reviewer who writes a separate review file, plus live-page desktop and mobile verification for visuals.
6. Delete and rebuild from scratch on QA failure: fix the upstream skill first, never patch a failed output in place.
7. Apply the [shared creative rules](../../../docs/creative-decisions.md). The team picks references and tactics using evidence, a target-reader test against locked STAC criteria and a non-maker check. Group important strategy questions with reasons and recommendations. Ask once about complete alternatives. If unanswered, continue with the recommended draft as unapproved. Seek explicit final approval separately before spending, sending, publishing or irreversible changes.
8. Onboard every new output type with output-type-onboarding before its first piece ships.
9. For saved commits (frozen_main_sha), every skill hash must match that commit. A later file change with the same version is a warning; a newer skill version fails and requires a re-run. With no saved commit, compare directly with current main.
10. For the first piece of a new output type, set output_type.first_piece: true and record a passing output_type.reader_test and a passing non-maker reviewer. It can then be shown with a pending-exemplar notice. Register it on approval. Refuse first_piece if that template already has an approved exemplar.
11. Private skill pins must be verified before showing. The gate locates the private library automatically as described in HOWTO. Frozen private pins use quoted Git commit IDs, never snapshot labels.
