# Private record for a creative stage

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
