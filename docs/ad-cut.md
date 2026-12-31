# Review an exported ad

**Ad generation takes precedence.** Apply [the model and connection rules](ad-models.md) for new assets, retakes, handoffs and final checks. Local motion files below are private previews only. Ask for any missing connection, then continue preparation. A technical pass cannot certify a provider delivery.

Use this after actual rendering. Compare the file with the chosen concept, strategy, brand and perception sheets, current evidence, rights and placement requirements. Reopen [the decision rules](creative-decisions.md) when a repair changes an audience-facing decision. Keep the original and repaired cuts separately. Work locally with permitted materials. A storyboard, prompt list, project file or generation receipt cannot stand in for the export. When no file exists, report that plainly, give the ordered production prompts and continue all possible draft work without claiming a file review.

## Inspect and repair

Play each complete export at delivery size with and without sound. Pause at transitions and at the shortest text exposures. Check the actual first and last frames, crops, spelling, pronunciation, intelligibility and the intended effect. Match each written, spoken and implied claim to confirmed facts for this offer. Check that every invitation has a verified action and destination. Check audio rights and playback even when intentional silence is the brief.

Keep a private JSON record with these fields.

- `target` contains positive integer `width` and `height` in display pixels, positive `duration_s` in seconds and `sound` set to `required` or `silent`. Use the brief decided before the first review.
- `before` and `after` each contain the exact file's lowercase `sha256` and an `observations` object. Record `story`, `brand`, `claims`, `text` and `sound` separately. Each holds a numeric `at_s` inside the cut, a specific `note` about what was seen or heard there and a Boolean `passed`. Explain the checked absence of any intentionally omitted element. A time identifies the evidence for a finding. It never substitutes for watching the whole cut.
- `repair` contains `weakest`, one of those five keys, and `change`, the actual edit. Address failures first. Repair every failed area. Improve the weakest part even when the original passed. The changed stream defaults to picture for visual work and audio for sound. Use `stream` set to `a` for a spoken repair of story, brand or claims, or `v` for a visual repair.
- Export again, inspect all five areas afresh and record the effect of the change. If a check fails, retain the observations, repair and review again. Recheck changed evidence and rights. Stay within the authorized spend.

## Check the files

From the repository root with local FFmpeg and FFprobe installed, run `python3 scripts/check_ad_cut.py review.json first.mp4 final.mp4`. Both inputs must be actual local MP4 files with a single picture track and at most one mixed sound track. The tool checks hashes, reads the MP4 metadata and decodes both files. It compares the affected decoded stream, final dimensions, video and container times (within 0.1 seconds of the target) and expected sound. A nonzero signal is a technical check only. It does not establish audibility, mix quality, rights, storytelling or accuracy. The reviewer must inspect those directly. Without the tools, perform the same checks with available playback and inspection tools and disclose any unverified part.

Return the checked file for final client approval. A successful check always leaves authorization outstanding. Keep the private review out of the client answer. Never infer permission to publish, send or pay from the file, selected concept or prior draft approval.
