# Private record for a creative stage

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

Run the [decision procedure](creative-decisions.md) first. Use the same revision throughout. These are field definitions, not content to reuse. Keep records, paths and receipts private. Never supply an approval or a result on the person's behalf.

## Research and presentation

Use the existing [record](run-evidence.md) with offer, events, frameworks and pictures. Keep inspected files in the current attachment folder. Before any creative choice add a creative object with stage, reader, placement, strategy and brand (the two distinct framework names in the record), exclude (what the brand rules out), image (fresh board PNG filename, separate from frameworks) and mode. Keep the board object in creative.board and also as board.json. Its fields are:

- title, goal, brand (the governing fit criteria), language (ja or en), decisions (all open decisions for this stage), recommended (one coherent set of source IDs covering all decisions), reason and examples.
- For every example give a unique id, label, original url, accessed (ISO date), location in the original, opened and inspected booleans, local picture filename, rights basis, kind (original or diagram), decisions covered, result (observed or unknown), evidence, limits, structure, mechanism, balance, fit and exclude. An observation describes an outcome with its basis. Explicitly flag unknowns. The board shows the mechanism and fit. Put the source links, limits and exclusions beside it. Diagrams can document a gap but do not clear the image check. Never reuse third-party material in new creative work.
- In interactive mode include question, a single grouped selection ending in a question mark. Do not include options, rounds of rewrites or a choice yet. In delegated or unattended mode record delegation (the actual instruction or job basis) and automatic_note (plain disclosure of which recommendation the assistant used and why). Never infer delegation. Keep ordinary intake separate. For a review first research, then diagnose the untouched original. Show that verdict and the reason alongside the board. Do not send execution output to the person.

For verbal decisions only, if the actual authorized written original has been opened but cannot be captured as an image, the renderer can place one short exact passage on the same illustrated board. Label the re-typeset excerpt. Use kind original, picture pointing to a local UTF-8 .txt containing the inspected source passage, excerpt (one contiguous line, at most 100 characters and 20 words, subject to rights), text_only, verbatim and quote_permitted all true. Keep the author in label, exact source link in url, precise passage in location and a valid basis in rights. Verify the passage before and after rendering. Use the renderer's supported verbal decision names. Separate visual judgments and provide real original imagery for those on the same board. A paraphrase, article describing the work, uninspected text or placeholder cannot represent the work. Keep the extraction private and the new work independent. Unknown outcomes and access restrictions still apply.

For a notebook use the actual one-call presentation below. Execute now, within the current visible conversation, not in another process. This call reads each actual file and emits its bytes. Copy the returned message unchanged into the choice part of the reply. Keep the receipt private. To verify the planned text pass that exact part as the third argument. Do not print the dictionary or show the receipt.

```python
# Earlier, before researching examples, with just the current filled sheets:
from scripts.check_creative import present_foundations
sheet_lines = present_foundations(record, folder)
print("\n\n".join(sheet_lines))

# After research, check the complete board turn. Attach each sheet once.
from scripts.check_creative import present_board
presentation = present_board(record, folder)
choice_text = presentation["message"]
```

Run in the project root, using the actual working directory and filenames:

```sh
python3 scripts/render_reference_board.py board.json images/board.png --folder images
python3 scripts/check_creative.py record.json --images images --stage board --receipt stage.receipt
```

Open each inspected PNG with display_sheet in the visible notebook and insert the emitted image lines as standalone paragraphs. For sandbox attachments use the actual path, never a guessed URL. Verify that the board and each sheet load separately. Use the [recovery steps](run-evidence.md#recover-a-missing-picture) on a missing sheet. For a different board re-render, check its pixels and generate a new receipt. If the originals are unavailable give the missing evidence and continue noncreative work. In a normal conversation **stop here**. A receipt identifies the exact material. It grants no consent.

## Selection and work

Record creative.choice only after the real choice. Fields are receipt (exact saved value), shown (true only for an actual presentation), selected (source IDs covering the open decisions) and source. Interactive requires source user and response from the person. If the person delegates in reply to the board, use source delegated, their response and automatic_note. Previously delegated and unattended jobs require the corresponding source and the exact recommendation. Never treat a tool invocation as an unattended job. Run the choice check before drafting.

```sh
python3 scripts/check_creative.py record.json --images images --stage choose
```

Keep one record per stage. Keep the previous record and selection with its outputs when carrying them forward. Only reuse it within the exact same scope. For a changed stage, show a new board for the changed decisions. Keep unchanged authorized decisions. Verify any linked prior stages again before delivery. The fingerprint binds the stage, examples, displayed material, reader, placement, offer and recommendation. Changing the record cannot replace real permission or the original research.

For a review put a trace on every scored row of every rewrite round, using the [preflight contract](preflight-rebuild.md). Use the same reader, channel, objective and opened URLs in preflight.samples, with each observation's limits. In other work put the options within creative.options. Give each a unique id, angle, text or local file and SHA-256 digest, and trace. For every decision the trace maps its exact name to a selected ref, a short change explaining how the work uses and transforms that reference, and original true after an independent non-copying check. Include the source by name with the transformation beside the option. Keep one preferred ID in creative.preferred, a public recommendation with reason and next (the assistant's next proposed work). Record count_reason if the count differs from three. When effectiveness remains unverified state provisional and keep any release on hold. Verify every other product and rights check independently.

```sh
python3 scripts/check_creative.py record.json --images images --stage finish
python3 scripts/chat_reply.py record.json --images images --draft draft.md --reply reply.md
```

Use --preflight for a scored review. Omit --reply to get the checked assembly to inspect first. For file-based work use the finish check and embed actual outputs and the returned source notes. The raw scorer alone only diagnoses. The sole noncreative draft handoff requires verbatim matching an exact verified supplied observation without changes. A review cannot use that path. Partial image recovery cannot pass a rewrite. Keep inspection, note preparation and tests separate from release.

For dispatch also set creative.manifest_scope with run_id from the manifest and id, type and platform from its deliverable. Bind these before presenting the board. Do not reuse an identically named manifest in another run. A preferred or winning option must have its own evidence per decision. An observation on another source cannot validate its unknown results.

Pass --creative-record with that JSON and --creative-images with its local image directory to aid_brief_build.py. The generated show command carries both. The legacy command without these flags reports only manifest diagnostics. A passing manifest with creative_choice HOLD is never a usable delegation or show receipt. Check the same stage selection and record again on return. Do not forward private material outside the authorized environment.

For dispatch-controlled work set creative.manifest before preparing the board. Use scripts/creative_dispatch.py with record path, manifest path, --images directory and --stage dispatch before production. Repeat with --stage show before showing a finished item. Pass the existing gate's options after a separate -- argument. Neither the old manifest validator nor the board check alone clears both gates. A held review can show the provisional comparisons without dispatching them for release.

A local check cannot prove that a source is authentic, that rights are available, that research happened at the stated time, that the user saw the pictures, or that they made a choice. Confirm each against the real source and conversation. Do not fabricate a record to satisfy a check.

## Recover and continue

A check that fails sends the task back to the assistant performing that step. Act now. Do not turn a technical problem into an owner task or a promise to work later. Keep intact evidence, other usable pictures, all true specifics and completed scores. Never bypass a real source, a rights restriction or the person's choice.

1. Identify what failed. Retry that part by a different permitted method and inspect the result before handing it back. For a bad source, open the original on the publisher's site or archive, then look for other works serving that reader and decision. Search by reader task and placement, then broaden within that purpose and identify the mismatch. Inspect each new piece and seek its own outcome. Missing performance is different from a missing work. Show the uncertainty, continue provisional comparisons and writing after selection, withhold any claim of effectiveness.
2. For a failed image, recover the same source in an authorized format or use the verified written excerpt procedure for verbal decisions only. If needed, compare different real pieces before selection. Never silently exchange an already selected reference. For an unanswered board retain the same choice. A technical retry does not create a new question. Verify a restored board against the original record. Reuse a prior decision only after verifying unchanged substance and original authorization. An actual change of scope requires a new grouped choice unless covered by delegation.
3. For missing or clipped sheets, run the notebook helpers below from [the recovery module](../scripts/recover_creative.py). Keep all fields, measure each line and expand the page. Keep working images distinct from print approval. Preserve every valid page and inspect each new image. If a helper is unavailable, execute the same steps with the current host's drawing and attachment tools. Repair the exact outgoing reply including missing judgments and repeat the original check.
4. If no version passes, locate the concrete misunderstanding or weak discovery. Within the chosen direction change the underlying approach, proof placement or balance, write again, blind-score again. On exhausting a stage's local fix allowance, return to the responsible upstream decision with the failed evidence and replace the failing idea. Preserve prior rounds. Start a new comparison only for a materially changed approach, retaining the original reader, goal, channel, scale and text. Do not reset attempts to repeat the same approach. Never make the person supply new facts just to fix poor copy. A missing transaction route affects the invitation and release, not the ability to produce grounded options.
5. Continue until the work passes or the next substantive improvement depends on genuinely unavailable evidence, rights, or a real choice. State the single decision-changing gap in plain language, with every safe completed part. Do not return a score for unseen work, manufacture evidence or claim release. The assistant remains responsible for production.

For a notebook, repair only the affected sheets. Use the original full ordered fields in affected_sheets. Inspect each returned image. If issues remain, correct those specific inputs and repeat. Use inspected_boards in ranked order before choice only. Start with the current candidate, then alternative captures or newly opened sources. Pass complete boards including their own recommendation, evidence, exclusions and rationale. Refresh the reviewed sample list and score the original against the recovered comparison before choice. Preserve and use the returned record, then follow the normal selection and reply checks. A successful render neither decides the choice nor establishes that the recipient saw it.

```python
from scripts.recover_creative import redraw_sheets, recover_board
record, issues = redraw_sheets(record, folder, affected_sheets)
if not issues:
    record, prepared = recover_board(record, folder, inspected_boards)
    print(prepared["message"])
```
