# Render a local motion ad

**Ad generation takes precedence.** Apply [the model and connection rules](ad-models.md) for new assets, retakes, handoffs and final checks. Local motion files below are private previews only. Ask for any missing connection, then continue preparation. A technical pass cannot certify a provider delivery.

Use this path for a concept expressed through animated type, optionally with cleared original still artwork. It can produce an actual MP4 on a machine with Pillow, FFmpeg including libx264 and FFprobe. It does not generate filmed action, people or voices. Preserve a chosen live-action treatment when it matters. If it cannot be produced, supply the ordered shot and edit prompts and identify what remains unmade.

Follow [the creative procedure](creative-decisions.md) first, including the selected finished concept or a clearly identified unapproved recommendation. Record the decision, actual references, verified copy, brand requirements, medium, current delivery dimensions and safe areas. Obtain the requested spending authorization before any paid production. This local renderer makes no network request, purchase, release, upload or delivery to a third party.

## Build the private render input

Use UTF-8 JSON. No built-in marketing text, product imagery, claims, simulated screens or music are added.

- Set `width` and `height` as even pixels from 240 to 3840 and `fps` as an integer from 12 to 60. Set `style` to `left` or `center`. The measured default margins are 9% horizontally and 10% vertically. Review platform overlays separately. Adapt the composition if the destination requires more space.
- Set `font` to a local font path, optionally `font_index` for a collection, with the licensing basis in `font_rights`. Provide `palette.background`, `palette.ink` and `palette.accent` as six-digit hexadecimal colors including the hash. Text requires a contrast ratio of at least 4.5 to 1. The accent is decorative. Use the client's approved identity or a neutral treatment if the identity is unknown.
- Map `references` keys from the creative review to objects with the inspected work's `url`, `opened` set to true after inspection, `borrowed` describing the mechanism and `fit` explaining alignment with the brand. This subset traces the chosen treatment. Retain the full comparison and evidence in the preceding review.
- Map `evidence` keys to source-specific substantiated statements including the basis for permitted numbers. Set `rights_checked` and `claims_checked` to true only after review. Keep confidential material outside the public repository.
- Provide `scenes` in timeline order. Each needs `seconds` of at least 0.75, `title`, optional `subtitle`, a nonempty list of `sources` keys from the evidence map, a nonempty list of `references` keys from the creative review and `checked` set to true after checking words and artwork. Total duration must fit 180 seconds. Timing is rounded to frames. Shorten the line or split the shot if the measured text cannot fit. Recheck any new wording.
- For a still, include `artwork` and its permission basis `artwork_rights`. Use one PNG, JPEG or WebP up to 24 megapixels. Keep the aspect ratio. Never use the inspiration board as an asset.
- Set `sound` to `silent` for intentional silence, `sfx` for a brief nonmusical noise on scene entrances, or an object containing `file` and `rights` for an authorized final mix. Supply mono or stereo 16-bit PCM WAV at 44.1 or 48 kHz aligned within one frame of the cut. Keep artwork and audio next to the input file or underneath that directory.

## Produce and inspect

Run `python3 scripts/render_motion_ad.py input.json output.mp4 --record record.json --images images` after preparing [the production record and shot instructions](ad-production.md#run-the-local-production-path) in the working environment with a new output path. The renderer checks media and inputs, fits type, animates each entrance, encodes, checks technical properties and decodes the finished file before exposing it. If a check fails, correct the affected input, render again and inspect the new cut. Never claim delivery from a plan or a failed render.

The technical checks cannot verify the truth of statements, copyright clearance, research quality, actual comprehensibility or audio quality. Watch the whole cut, including transitions, with sound and muted. Inspect titles and subtitles at viewing size, each claim in context, legibility, brand fit, story, pacing and any sonic cues. Revise the weakest part and compare both cuts. Check the new final file again. Return the playable file for approval. A rendered file never implies permission to publish, send or spend.
