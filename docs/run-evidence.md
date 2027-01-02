# Carry a decision from one stage to the next

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

Fix and rerun recoverable failures now. Try the same original, another authorized publication and other relevant works in turn. Disclose unknown effects, then develop provisional options after selection. Redraw broken images from their fields. Keep the selected sources fixed. Omit unverified invitations and finish the alternatives and rescoring. Rebuild from the decision while writing remains fixable. Do not return a process report. Follow [the recovery procedure](creative-record.md#recover-and-continue) before treating a missing input as a blocker.

Before searching for examples, run Python to render and show each filled foundation sheet separately. Save the exact reply paragraphs now with present_foundations, or draw the same fields and use IPython.display locally. Never wait for reference images to attach these sheets. When previews cannot enter Python, group actual, attributable, source-matched previews on one native chat board with named links. Inspect each image against the opened piece. Never substitute unrelated pictures or drop the worksheets on a failed board.

When evaluating words alone, the opened original text is the work. If capture fails, compare a short permitted exact excerpt against it, label author and source and clearly mark it as a re-typeset excerpt. Draw all such excerpts on the single comparison PNG in Python even offline. Seek the actual work. Never substitute a summary, unrelated visual or results without the piece. Visual, type, layout and video choices still require original visuals. Measure text, wrap, grow the canvas and re-render any clipped sheet before attaching. Keep excerpts out of the new work.

**Use the visible code tool before answering the board turn.** Run present_board from [the decision check](../scripts/check_creative.py) in that notebook with the real sheets and [board](../scripts/render_reference_board.py). Print only its message field to obtain the exact image paragraphs. Never substitute a list of directions. If files cannot be fetched into Python, render sheets from the offline source in this revision and place authorized reference previews in a single comparison using the chat's actual image facility. Lead with one factual verdict on a review. If no real pictures are displayable, do not present a text-only selection as complete or start writing from it. Keep internal progress and test reports private.

**All creative work starts with [the stage board](creative-decisions.md).** It supersedes immediate drafting and no-wait language here, in the front door and in individual skills, including rewrites inside checks. Use this revision through all links. Prepare the governing sheets, open relevant successful work and show one illustrated comparison with named links. Ask one grouped choice question with a recommendation and wait before writing options unless the user delegated that choice or the job is explicitly unattended. Carry the selected sources into every option and retry. Keep all execution notes private.

**Pre-release work begins with an actual tool call.** Open the supplied piece and evidence, then use the current chat's Python notebook before composing the response. Prepare the first real sheet and call the following function immediately. Repeat as each framework is used. If imports are missing, load render and display_sheet from the Offline PNG renderer at the end of this page into the same notebook first. Use the complete model renderer for the dedicated layouts, passing its saved path with no second rendering. No image-generation tool or external write is needed.

```python
from pathlib import Path

def render_and_display(path, sheet=None, font_file=None):
    from PIL import Image as PillowImage
    target = Path(path)
    if sheet is not None:
        if "render" in globals():
            draw = globals()["render"]
        else:
            from scripts.render_chat_sheet import render as draw
        draw(sheet, target, font_file)
    with PillowImage.open(target, formats=["PNG"]) as saved:
        saved.load()
    if "display_sheet" in globals():
        show = globals()["display_sheet"]
    else:
        from scripts.render_chat_sheet import display_sheet as show
    show(target)
    return target
```

Pass a fresh attachment path and a filled general sheet containing title, ordered fields as label/value pairs, source, reason, rejected, impact and credit. Inspect the emitted PNG itself and embed it again as a separate image paragraph. Repair a failed page independently. When Python is genuinely unavailable try a native inline picture with the full original fields, split over legible pages if necessary. Identify the working format. Never treat a summary chart as a sheet, or another format as a PNG.

For a review in a notebook, call [show_review](../scripts/preflight_reply.py) with the complete record, attachment directory and exact draft and reply strings before handing off. It sends each validated image to the notebook display and returns the checked response. Inspect the actual final conversation separately. One failing image cannot suppress other working pictures or the safe draft. If direct file access is unavailable run the offline path below for each page.

**Final handoff for a scored review.** The worksheet-only preview above does not cover the comparison picture. After the choice and scoring, use this complete call instead of a second worksheet preview. Use the record, directory and exact strings checked by the command line. Keep the return value in a variable. Do not print a filename, a Python representation or an internal report to the reader.

```python
from scripts.preflight_reply import show_first_reply
checked = show_first_reply(record, folder, draft, reply)
```

The function checks the single comparison paragraph and every sheet, verifies the notebook image payload against the PNG and retries a text-only or failed preview from the verified bytes before emitting the picture. Use the returned Markdown unchanged in the first answer, including all independent image paragraphs. A successful notebook result does not establish that the chat viewer has loaded the pictures. Inspect the delivered reply when possible. Follow the recovery steps below only for missing pages. With no module access, reopen every saved PNG, call the offline display function for each and use the same image paragraphs. Separate any internal print or renderer checks from the reader's verdict, source notes and next step. Preserve the factual reason for an unresolved decision.

**Before-release review, any channel.** Open [rebuild and comparison](preflight-rebuild.md) first at this revision. Research real successful work for that reader before scoring. Score the untouched original and about three distinct full rewrites on the same 30-point reader scale. Rebuild and retest failures within the stage limits. Recommend one or state the precise gap. Keep the record private. Show only judgment, reasons, scored copy, filled pictures and the next artifact the assistant can make. This projection takes precedence over generic handoff formats.

**Start rendering in the current chat now.** Use the first actual filled sheet to test Python, a local font and inline attachment. If files cannot be fetched by the code tool, execute the source under Offline PNG renderer below in that tool. Do not stop at reading or listing the files. For chat drafts mark unverified cells explicitly, render every field and attach each inspected PNG. Strict print eligibility never gates the working view.

Use this with Router v6, direct skills and delegated work. Reuse the route, brief, evidence and review records by reference. The person needs no form. Keep private records with the project and show only shareable reasons.

An explicit answer in the opening request counts immediately. A medium or a business name alone leaves the problem open. Never reconfirm a stated problem.

After the problem is answered, show the filled pictures in this chat alongside the requested draft without waiting for another request. Before composing the reply, fill the fields at each stage, invoke the code tool to render the actual PNG and open it. Start with the first real sheet. Try Python and a suitable local font even without an image generator. Embed every successful picture immediately, even if another sheet fails.

If the code tool cannot fetch the public files, use the Offline PNG renderer included at the end of run evidence. Run that source with the actual fields and embed each filled chat PNG. Label chat views separately when the dedicated A4 is unavailable. Leave its validation open.

Before drawing, read each field in isolation, including results, track record, availability and quantities. Missing evidence leaves the fact unconfirmed (未確認). A claim of absence or zero needs a source that establishes that negative within the stated scope. Separate it from any estimate. Compare the filled fields with the final text before delivery. If a correction changes the evidence, fix the source field, render the affected pictures again under new names and check the visible result. A correction in surrounding prose leaves an inaccurate image unresolved.

Apply the evidence check to each variant. Knowing the object of an action does not establish its precise location, method or reach. Keep every qualifier within the observation. Put open research tasks in the record without turning them into more questions.

Before each reply, reread every headline, supporting line, button and follow-up from the reader’s point of view. What can they do or receive? Remove unsupported implications about capabilities, who can act, ease of use or available materials. Invite only a supported action. Keep unresolved facts as research tasks and finish the draft without an extra question. For each implied promise write down the exact supporting observation and its scope. Remove a claim if replacing the business would leave only a category assumption. Repeat on the final draft, including working mockups. Compare a proposed action with what the business can actually deliver. A proposed new offer belongs in internal notes until verified.

Use a single problem question without a second rephrasing. Check rendering and attachment capability at stage entry. Attach each filled framework inline as you use it. Reference photos and status lists do not count. For each missing picture record the cause and filled fields, then continue all supported text work. Save unfinished images as the next work to resume when rendering is available.

When moving copy into a layout, reuse only lines checked against the offer. Leave spare space empty. Never widen a single verified service to a whole category. Read each line with all caveats hidden. Exclude anything that then promises more than the evidence supports.

## Keep the flow version through review

Use the same stage names and transition as the actual sheet in every brief, objective, copy check, reader test and score ledger. For new work the [Perception Flow Model](../skills/perception-flow/references/build.md) by 音部大輔 uses 現状 → 課題認知 → 興味 → 購入 → 第一印象 → 使用体験 → 愛着 → 発信. Lists marked “legacy” belong only to an explicitly declared 2021 variant (`legacy_variant` set to true). Never silently apply those labels to a new sheet or change the meaning of an approved older one.

## Resume on the answer itself

When asking the one problem question, save the requested deliverable and return point. A reply, including a letter or a request to choose, immediately starts production. Use the evidence and strategy sequence, invoke the renderer and return the actual draft in this turn. A research update, a description of the intended audience or an incomplete display is never a reason to end the answer early. Keep delivery and permission pending independently.

For a requested line, heading or other text, put the checked wording alone in `draft.md` after the evidence check. Run `python3 scripts/chat_reply.py record.json --images OUTPUT_DIRECTORY --draft draft.md` to assemble image paragraphs and the actual copy. Add decision notes and recheck with `--reply reply.md` and the same draft. If pictures fail, use `--available` with the draft instead of `--reply`. Return the checked text and the working images even when the command reports missing pictures. When Python is unavailable, perform the same comparison manually. Omit unsupported claims and hold protected actions in every mode.

## Continue the right work

Identify the business, output and audience. Recover each applicable decision's exact wording, revision, scope and approval. Preserve rejected and superseded items outside the options. A newer draft or similar filename does not replace an approved decision. “Locked” for calculation or drafting means stable input within the run. Only an actual recorded decision establishes approval or permission to act.

On continuation restore the selected route, stage and dependencies. Compare current facts to the premises used. Keep valid work, resolve a missing fact at its source, and reopen only steps that depend on a changed premise. Preserve the previous decision and explain the change. Recheck affected steps through the exit. Resume an interruption at the saved step. A new business gets a separate record.

Compare each selectable example with the accepted audience, promise, exclusions, voice and identity. Repeat on the finished artifact and supporting line. Keep contrary research as evidence against the choice, outside the options.

## Keep a progress log

Each business keeps one log, so a later chat starts where this one stopped. This applies to every stage, inside a chain or in one skill alone.

- **Find it first.** Look for the log in the person's connected storage (Google Drive or whatever else is connected), then in the assistant's memory, then in what the person pasted or attached. Read it and check it against current facts as under Continue the right work.
- **Where it goes.** In a connected storage, one document for the business, updated and not copied. With none, in memory where the assistant keeps it between chats. With neither, end the reply with a short log block for the person to keep and paste next time.
- **Ask to connect once.** Where the assistant can connect a storage such as Google Drive and none is connected, ask once in one line, say what would be kept there, and carry on with the work in the same reply. The work never waits for it. After a no, don't ask again.
- **What it holds.** Date, stage, what was decided and whether it is approved or still a draft, sources, the measurement promise, results as reported, the next step. No passwords, card or account numbers, and nothing about people that the job doesn't need.
- **When.** After each stage's output and when results arrive.
- **Say what happened.** Say in one line where it was saved. Never say it was saved unless the write succeeded. The log stays the person's own: don't share it or change who can open it.

The log records. It approves nothing: publishing, sending, spending and anything that cannot be undone still wait for the owner's yes.

## Check the purpose

State the outcome or failure the check protects against. Try a plausible wrong answer satisfying the surface rule and a supported answer that should pass. Repair the producer or check when either verdict is wrong and rerun from there. A missing observation or a failed protected gate stays open even after a draft is complete.

For a name, identify each root, sense, pronunciation, pun and blended part. Compare the origin with the researched language territory and any allowed exception. Ask a separate reader who sees only the name and its line what sound and meaning they take from it. Compare their answer with the declared derivation. A Roman spelling alone cannot establish a language. An unsupported origin remains unresolved.

## Research before selection

Before proposing even a first example, tie every product or service feature to the person's explicit statement or a source opened for this exact offer. Track the words supported, scope, source and observation in the working record. Check again before making comparisons, sheets, headlines, buttons or samples. A goal, category, comparable success or assumption cannot substantiate a feature. If evidence is missing, omit the claim and work with facts already available. Do not spend an intake question on identifiers.

Use pre-flight skill discovery and the decision research readiness check. Reuse existing methods. For a gap, identify the nearest method, what it cannot answer and the basis for extending it. Open successful work and counterexamples before committing to a topic, style, plan or wording. Distinguish observed success from a visible example of unknown performance. Record source, date, observation, limit and affected decision. If dropping the support changes nothing, find the actual basis or reopen that decision. Keep the wider field open while selecting a topic for an individual piece.

### Check the first use of a feature

Use a private projection of the existing record. Do this before even the first helpful example, then repeat on the draft, buttons, sheets and continuation. Separate what the person wants from what their offer does. Start with supplied facts only. Inspect the exact offer before adding anything else. If there are no verified features, give a decision criterion or describe what to measure without naming a possible capability. Keep working with supported facts. New evidence applies going forward. Correct prior unsupported wording explicitly.

If the record already lists planned frameworks, use `python3 scripts/chat_reply.py record.json --claims-only` for the evidence step before rendering. It checks all events without requiring a picture. Keep the full record. Never use that flag for delivery. The plain command below takes the early record containing just the offer and events.

When Python is available run `python3 scripts/chat_reply.py record.json` using [the local check](../scripts/chat_reply.py). Never ask the user to fill it out. The JSON object has an `offer` identifier for the exact product and version, and an `events` list in actual observation and use order. Start a separate record for a different offer. An empty list means no feature was observed or used.

- For each fact record `kind` (`supplied` by the person or `opened` for the exact offer), `offer`, `source` (message or opened location), the actual `observation`, a precise `feature` including its limits and `verified` (true only after checking). A search snippet, plan or competitor cannot verify this offer.
- Before using a feature, append `kind` = `use`, that exact `feature` and the `surface` where it will appear. A stronger promise needs its own evidence. On contradiction record `kind` = `withdraw` with the affected `feature`. Hold the claim, trace dependent work and continue the supported draft. Keep a failed attempt separate from corrected uses. Never reorder the history to make a check pass.
- For a button or invitation record the use with `surface` = `cta`. Require a prior observation for the exact action with `available` = true and the verified `destination` (where or how the customer can act). A goal, an approved direction or a note about checking later cannot supply either. Without both, omit even a draft button. An explicit observation of unavailability invalidates the prior invitation and its checked layout copy. On continuation, recheck inherited invitations from the observations rather than treating earlier wording or the request to continue as evidence. Keep unknown details as research tasks without further intake. Record the unresolved check internally and finish the rest of the text.
- When moving checked copy to a layout, include the exact customer-facing `text` on the earlier `use` and again on the `use` with `surface` = `layout` for each claim. Record a fresh supported copy use first for any new wording, including small print and optional lines. Check invitations as `cta` before layout. Never use a hypothetical line and ask the person to delete it later. Read the visible result back against this record.
- For an absence or zero claim, set `absence` to true on both the observation and each use, including `surface` = `sheet`. Give both the same `scope` describing the relevant population, period or version. The source must explicitly support absence. No information, unsuccessful search or missing permission to read data cannot establish it. Withdraw the old feature before replacing it with a corrected observation. Recheck all dependent uses.
- This checks declared order and scope only. Read the actual text, verify the observation against the source and catch omitted or implied claims separately. Apply the same checks manually when the tool is unavailable.

## Choose values for this run

Use the requested scope. The comparison targets are about 16 names shown as individually lettered logos together on one image, about three taglines and about three visual directions when requested. Show fewer when evidence or distinctness runs out. Keep rejected work separate. These are flexible targets, not minimum gates. Preserve the defining components of the named method and evidence requirements.

Distinguish a named method's structure and real technical constraints from business choices. Derive each audience, product, example, quantity, language, channel, cadence, layout and visual choice from the request, verified identity, strategy or research. Show why. Derive scope from evidence and what the reader can compare. A worked example or a grid's capacity supplies no demand for extra work. Use neutral presentation without support for a style. Derive identity separately from presentation. Check again with the business changed and the support removed.

## Make the idea legible

For a name, line, title, concept or persuasive copy, start with the existing craft and naming methods. Capture the promise in ordinary words for comparison. Seek a connection a reader can make in one step beyond a restatement, using what worked in real examples without copying them. Give an independent reader only the output and supporting line. Record the unaided interpretation and discovery before comparing it with the intended meaning. A paraphrase needs a discovery. An obscure idea needs a clearer route back to the promise. Show the closest misses and the evidence that ruled them out. Respect factual labels and wording the user has locked.

## Deliver and continue

Keep the front door's question on a new job, once. Skip it if the person has already answered, work is continuing, or the situation is urgent. Look up missing facts first. Label a defensible estimate and show its basis. If an unrecoverable fact would reverse the decision, record the dependency and keep drafting the supported work without waiting. Keep safety, consent, evidence and release gates intact. Drafting confers no authority to publish, send, spend or change a live system.

Offer relevant next outputs with reasons and recommend the one resolving the most consequential issue. Continue from the person's pick or plain request. Keep this guidance outside customer copy and credited framework fields.

## Make the work inspectable

### Prepare the actual chat runtime

For working model sheets also stage [the chat helper](../scripts/render_model_chat.py), [the general renderer](../scripts/render_chat_sheet.py), the selected model's entire template directory and the [stimulus check](../skills/perception-flow/scripts/check_stimulus_read_aloud.py) in the original structure. Use the model schema, date, theme and required control records. Replace all sample values. Mark supported estimates with basis, unknown fields explicitly unknown. Preserve original row counts. Run the respective command, keeping all applicable control flags.

```sh
python3 skills/brand-holotype/template/render_sheet.py brand.json brand.png --chat
python3 skills/perception-flow/template/render_sheet.py flow.json flow.png --chat
```

Use --mobile for a narrow reading view. If the layout engine fails, keep the complete working PNG, leave print checks open and continue. For strict print omit the chat switches. Inspect, display and embed each file separately. For a review, include [the checker](../scripts/check_preflight.py) and [reply assembly](../scripts/preflight_reply.py) beside chat_reply.py. Follow the [private contract](preflight-rebuild.md#private-execution-contract) for final checks. Incomplete image recovery with --available never certifies a full reply.

Opening raw links in a browser leaves a separate code tool without local files. In a new working directory, use the selected revision of [the general renderer](../scripts/render_chat_sheet.py), [the response check](../scripts/chat_reply.py), [the optional Canvas backend](../scripts/render_sheet_canvas.cjs) and the required template folders ([Brand Holotype](../skills/brand-holotype/template/), [Perception Flow](../skills/perception-flow/template/)). Preserve relative paths, including each print HTML file alongside its Python entry point. Use sources available to this runtime and keep inputs private. Check the font against the actual text, render a real filled sheet first, reopen it, then repeat for the rest. Run in the repository root and direct PNGs to the actual attachment folder.

If the code tool cannot fetch files, use its available local copies of the same revision or the source text already opened. Try the supported in-chat rendering path for each missing output. Keep the original templates, labels, attribution and checks. Record the attempted operation and concrete obstacle for each failure. Never infer that all rendering is unavailable from a missing dependency on one path.

1. At each step list the frameworks actually used. Render one filled picture for each, using only this run's fields, original labels, order and attribution. An optional summary card is separate.
2. For general frameworks, use [render_chat_sheet.py](../scripts/render_chat_sheet.py) with Pillow. Write UTF-8 JSON containing `title`, ordered `fields` (pairs of label and value), `source`, `reason`, `rejected`, `impact`, the applicable `credit` and the supported `theme`. The four notes are drawn at the foot of the picture, so write them for the person who will read it: name the source with its date, and mark an estimate 推定 (in the reader's language). Set `show_notes` to `false` only for a reading copy of a sheet that already carries its own evidence. Run `python3 scripts/render_chat_sheet.py sheet.json sheet.png` with fresh local paths. For missing glyphs select a suitable local file with `--font-file`. Keep the evidence returned alongside the picture. For model-specific sheets use the dedicated templates below.
3. Open each PNG and compare it to its fields, check credit, legibility and cropping. Repair and render again if needed. Attach the actual picture inline with the chat's image facility. Where supported, insert a Markdown image for the real attachment (for example `![Filled sheet](sandbox:/mnt/data/sheet.png)` when that file exists). Do not invent a path or upload case data to an external image service.
4. Match the pictures to the frameworks. If local rendering is unavailable, use an available in-chat renderer or capture the filled chat template. Verify the content. A link, code, HTML, text fallback, reference photo or a file alone leaves the display check open. Check actual chat visibility when accessible and distinguish attachment from verified display. Keep drafting even if image delivery remains incomplete.


For the two A4 sheets, run the original Python entry points below. If Playwright or the browser cannot start, they can use a local Node runtime with `@napi-rs/canvas` and [the Canvas backend](../scripts/render_sheet_canvas.cjs). Keep that file and the two template folders in their repository locations. Both paths use the same checked-in drawing scripts and sheet checks. Leave invalid data with the original validator. Inspect actual glyphs and line breaks on the device because font metrics can differ. A successful local drawing is still pending until attached and seen in chat.

Show real examples before a choice. Put each filled framework picture in the conversation. In the chat template supply decisions as a list of records with field, choice, source, reason, rejected and impact strings in the reader's language. Cite the observation and show how changing the field affects a later decision. Include links beside the picture. Inspect the actual posted view on a narrow screen, including evidence, rejected options and credit. When a picture is unavailable, give readable text and record which image is missing. A local file or link alone does not prove display.

Keep the filled model and its decision notes separate. For Brand Holotype and Perception Flow, prepare the A4 data from the skill's `template/sheet-data.example.json` and include the run's `theme`. Perception Flow also takes `lang`. Give the print template this data for the saved PNG. Add `decisions` to a copy for `chat-sheet.html` only. Both print templates reject that extra key.

When showing the A4 PNG, put the decision notes and source links directly beside it in the conversation. For a slide link or file, identify the sheet and include the same notes in the message so the reader can see why the choice was made even if the export omits it. Check that each note still names the matching field and choice.

### Put the images into the outgoing reply

For each inspected sheet use the notebook’s visible output channel, then embed the same sheet in the reply. A path printed in a shell, an internal tool preview and the result of a Markdown check cannot establish display. Run this in the active notebook, with the verified PNG path from this run. Use the same function from the offline source below if necessary.

```python
from scripts.render_chat_sheet import display_sheet
display_sheet(path)
```

Pass PNG bytes directly, one page at a time, before drafting the final message. Match actual rendered pages against the ordered list, including continuation pages. For a missing page, try the recovery below in the same response when possible. Preserve all successful pages. With no visible notebook, use native inline attachment and the same reply check. If the client view is inaccessible, report only the evidence actually observed. A user report of a missing page reopens delivery, never the intake question.


Before drafting, keep the ordered display names of every framework used in this reply in `frameworks`. After rendering and visual inspection, add `pictures`, a mapping of those names to their distinct PNG filenames in this chat's attachment directory. Keep it outside the A4 inputs. Use Markdown-safe local filenames. Include the dedicated sheets as well as general sheets.

If an individual sheet cannot be repaired in this turn, run `python3 scripts/chat_reply.py record.json --images OUTPUT_DIRECTORY --available`. Read standard output even on a nonzero exit. Put the valid image lines in the reply, in order. Name missing or invalid sheets from standard error and keep delivery incomplete. Do not reduce the original list or combine this recovery mode with `--reply`. Rerun the strict check below on the full set.

On a host supporting sandbox image Markdown, use `python3 scripts/chat_reply.py record.json --images OUTPUT_DIRECTORY`. Insert each emitted line as its own paragraph in the answer, next to its decision notes. Do not wrap image lines in code. Add `--reply reply.md` to the same command to check the proposed response body in UTF-8 before returning that exact body. Repair missing, reused, blank, broken or fenced images at their source. With native image attachments, attach the inspected files in the same order. If a file is unavailable, still attach all working pictures and name the missing ones. Neither the exit status nor Markdown proves visibility. Inspect the posted pictures when possible. If only text is available, resume the missing images from the saved fields when the capability returns. Never repeat the problem question just to attach them.

### Recover a missing picture

If you can inspect the conversation, scroll each picture in the actual reply into view so that delayed loading can finish. Check for the filled sheet itself. A preview above the reply can fail independently. Record that separately and do not regenerate a picture that is already visible in the answer. If you cannot inspect the client, leave display unverified and continue drafting.

If only the label, file card or error appears, compare the posted pictures with the expected pages. Keep the visible ones. For the missing page, check the original PNG and fields first. Fix any rendering error at its source. For a correct PNG, make a fresh chat copy with additional outer space under a new name. Renaming alone can leave the same failure. Preserve every pixel of the sheet, including the credit. Leave the print original untouched.

Run this locally in the same chat with the inspected input and a new output path in its attachment directory. Set the margin from the sheet's available space and legibility at chat width. Use its existing paper color.

```python
from pathlib import Path
from PIL import Image, ImageOps

def chat_copy(source, destination, margin, paper):
    if type(margin) is not int or margin < 1:
        raise ValueError("Choose a positive margin in pixels.")
    with Image.open(source, formats=["PNG"]) as original:
        w, h = original.size
        if (w + 2 * margin) * (h + 2 * margin) > Image.MAX_IMAGE_PIXELS:
            raise ValueError("Use a smaller margin or split the view at a field boundary.")
        sheet = original.convert("RGBA")
    padded = ImageOps.expand(sheet, border=margin, fill=paper)
    with Path(destination).open("xb") as output:
        padded.save(output, format="PNG")
    with Image.open(destination, formats=["PNG"]) as saved:
        area = (margin, margin, margin + w, margin + h)
        if saved.size != padded.size or saved.crop(area).tobytes() != sheet.tobytes():
            raise ValueError("Chat copy failed readback.")
    return destination
```

Open and display the new PNG in the notebook. Check readability after fitting it to the chat. Update the affected page's attachment path and embed the new file as its own image paragraph, with a blank line on each side. Keep decision notes separate. If the host reports that the image is unavailable and offers Retry, use it when accessible. Check the picture in the actual reply. Record initial visibility and recovery separately. If the picture still cannot be seen, mark it pending and continue the draft.

## Verify changes

Record the public revisions of the entry and library. Reopen both and affected dependencies after a revision change in a running chat. Keep valid project decisions. Exercise the route through its exit, the counterexample, control, continuation and visible result. In separate fresh real chats use only public links with different businesses. Record the request, differences attributable to evidence, failures and retest for each of the seven checks. Keep automated tests, simulations and real chats separate. Earlier untested routes stay open until observed.

## A horizontal slide for every output

Besides the filled framework or the written output, deliver each step's output as one horizontal 16:9 slide, as [templates/slide.md](../templates/slide.md) sets out, with the layout in the skill's `template/slide.json`. A skill with its own locked sheet keeps that sheet as its slide.

## Offline PNG renderer

A chat may read public text while its separate Python runtime cannot download files. Use this included copy of `scripts/render_chat_sheet.py` in that case. Save just the source block to that path in a fresh directory. Run it there on each actual filled JSON record with the output path in this chat's attachment folder. Use the same field checks, include the original attribution, and inspect the PNG before inserting it in the response. Run a real render before reporting any limitation. If a font is missing, try a locally installed font for the language with `--font-file`.

For an unavailable A4, the additional chat view is a field-by-field reading copy. Label the view and retain every original field in order, including subfields. For Brand Holotype include the full purpose, market and audience sections and all remaining elements. For Perception Flow include the frame, each state’s behavior and perception and every transition’s stimulus, media, metric, base and window. Split long views at field boundaries into readable pages. Keep the original A4 data, drawings, credits, checks and unresolved print status separate. A summary or a picture of a headline cannot stand in for the filled framework.

```python
#!/usr/bin/env python3
"""Render ordered worksheet data as PNG. Display the resulting image in chat.

python3 scripts/render_chat_sheet.py sheet.json sheet.png [--font-file PATH]
The picture is always wider than tall: long sheets run in columns, read left to right.
Uses Pillow and a local font. Fontconfig selects the system face by default.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageColor


def filled(value):
    if not isinstance(value, str) or not value.strip() or re.fullmatch(
            r"(?i)(?:tbd|todo|未入力|[.?…ー—\-]+|<[^>]+>)", value.strip()):
        raise ValueError("A label, value or source is missing. Fill it from the run.")
    return value.strip()


CLOSING = "、。，．,.」』）】〕》〉｝］}!?！？)]・：；:;ー…%％‰°℃”’"
OPENING = "（(「『【〔《〈｛［{[“‘¥￥$＄€£₩#＃"


def holds_together(tokens, i):
    """Whether a line must not break between tokens i - 1 and i."""
    a, b = tokens[i - 1], tokens[i]
    before = tokens[i - 2] if i > 1 else " "
    after = tokens[i + 1] if i + 1 < len(tokens) else " "
    def opens(k):  # a straight quote opens at a start, after a space or a bracket
        return tokens[k] in "\"'" and (
            k == 0 or tokens[k - 1].isspace() or tokens[k - 1] in OPENING)
    if b in CLOSING or b in "\"'" and not opens(i):
        return True
    if a.isspace():
        return False
    if b.isspace():  # a mark set off by a space stays with the text before it
        return after in CLOSING
    if a in OPENING or opens(i - 1) or b in "-‐":
        return True
    if a in "'’" and before[-1].isalpha() and b[0].isalpha() and b.isascii():
        return True
    if a[-1].isdigit():  # a number keeps its unit, separators and range
        return b[0].isdigit() or "一" <= b <= "鿿" or b in "/~〜～–−" and after[0].isdigit()
    if b[0].isdigit():
        return a in ".．,，:：/~〜～–-−" and before[-1].isdigit() or a in "+-−±＋－"
    return False


def landscape_columns(starts, end, column, edge):
    """Place whole blocks in columns so the page is wider than tall.

    starts are the tops of the blocks in one long strip. Returns the page width,
    height and each block's shift (right, down). Nothing is cut or shrunk.
    """
    spans = list(zip(starts, starts[1:] + [end]))
    for count in range(1, len(spans) + 1):
        target = (end - starts[0]) / count
        column_number, top, deepest, shifts = 0, starts[0], 0, []
        for first, last in spans:
            if last - top > target and first > top and column_number < count - 1:
                column_number, top = column_number + 1, first
            shifts.append((column_number * column, edge - top))
            deepest = max(deepest, last - top)
        width, height = count * column, deepest + 2 * edge
        if width > height:
            break
    else:
        width = height * 4 // 3
    return width, height, shifts


def render(data, target, font_file=None):
    if target.exists():
        raise ValueError("Choose a fresh output path.")
    title = filled(data["title"])
    rows = data["fields"]
    if not isinstance(rows, list) or not rows or any(
            not isinstance(row, list) or len(row) != 2 for row in rows):
        raise ValueError("Supply ordered labels and filled values.")
    words = [title] + [filled(v) for row in rows for v in row]
    if "credit" in data:
        words.append(filled(data["credit"]))
    notes = {k: filled(data[k]) for k in ("source", "reason", "rejected", "impact")}
    japanese = re.search(r"[぀-ヿ一-鿿]", "".join(words))
    # A reading copy of another sheet sets show_notes to false. A decision sheet shows them.
    shown = [] if data.get("show_notes") is False else list(zip(
        ("根拠", "選んだ理由", "選ばなかったもの", "これで変わること") if japanese else
        ("Source", "Why this", "Not chosen", "What it changes"), notes.values()))
    words += [v for pair in shown for v in pair]
    theme = data.get("theme") or {}
    if not isinstance(theme.get("reason"), str) or not theme["reason"].strip():
        theme = {}
    bg, ink = (ImageColor.getrgb(theme[k]) if k in theme else (neutral,) * 3
               for k, neutral in (("bg", 255), ("ink", 0)))
    def luminance(rgb):
        return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
                   for w, v in zip((.2126, .7152, .0722), (c / 255 for c in rgb)))
    light, dark = sorted([luminance(bg), luminance(ink)], reverse=True)
    if (light + .05) / (dark + .05) < 4.5:
        raise ValueError("Select a legible pair from the supplied theme.")
    face, index = font_file, 0
    if not face:
        family = str(theme.get("font", "")).split(",")[0].strip(" '")
        lang = ":lang=ja" if re.search(r"[぀-ヿ一-鿿]", "".join(words)) else ""
        match = subprocess.check_output(
            ["fc-match", "-f", "%{file}\\n%{index}", "--", family + lang], text=True)
        face, _, index = match.partition("\n")
    def font(size):
        return ImageFont.truetype(str(face), size, index=int(index or 0))
    probe = font(48)
    absent = bytes(probe.getmask(chr(0x10ffff)))
    if any(bytes(probe.getmask(c)) == absent for c in set("".join(words))
           if not c.isspace()):
        raise ValueError("Missing glyph. Select a font covering the whole sheet.")
    width = 1170  # three device pixels per CSS pixel at 390px
    margin = width // 18
    usable = width - 2 * margin
    planned, cursor = [], margin
    starts = [margin]
    def add(text, size):
        nonlocal cursor
        ft = font(size)
        def put(line):
            nonlocal cursor
            left, top, right, bottom = ft.getbbox(line)
            if right - left > usable:
                raise ValueError("Oversized glyph. Check font coverage.")
            planned.append((len(starts) - 1, (margin - left, cursor - top), line, ft))
            cursor += max(bottom - top, size) + size // 3
        for paragraph in text.splitlines():
            line = ""
            tokens = re.findall(r"[a-zA-Z0-9]+|.", paragraph)
            runs = []
            for i, token in enumerate(tokens):
                if i and holds_together(tokens, i):
                    runs[-1] += token
                else:
                    runs.append(token)
            for run in runs:
                # Only a run wider than a line is cut between its characters.
                parts = list(run) if ft.getlength(run) > usable - size else [run]
                for part in parts:
                    if line and ft.getlength(line + part) > usable - size // 2:
                        put(line.rstrip())
                        line = ""
                    line = (line + part) if line else part.lstrip()
            if line:
                put(line)
    add(title, 66)
    rules = []
    for label, value in rows:
        starts.append(cursor)
        cursor += margin // 2
        rules.append((len(starts) - 1, cursor))
        cursor += margin // 2
        add(label, 43)
        add(value, 51)
    if shown:
        starts.append(cursor)
        cursor += margin // 2
        rules.append((len(starts) - 1, cursor))
        cursor += margin // 2
        for label, value in shown:
            add(label, 32)
            add(value, 40)
            cursor += margin // 4
    if "credit" in data:
        starts.append(cursor)
        cursor += margin // 2
        add(filled(data["credit"]), 40)
    page, height, shifts = landscape_columns(starts, cursor, width, margin)
    if page * height > Image.MAX_IMAGE_PIXELS:
        raise ValueError("Split at a field boundary and preserve the title and credit.")
    im = Image.new("RGB", (page, height), bg)
    draw = ImageDraw.Draw(im)
    for block, y in rules:
        right, down = shifts[block]
        draw.line((right + margin, y + down, right + width - margin, y + down), fill=ink, width=2)
    for block, (x, y), line, ft in planned:
        right, down = shifts[block]
        draw.text((x + right, y + down), line, fill=ink, font=ft)
    with target.open("xb") as out:
        im.save(out, format="PNG")
    with Image.open(target) as saved:
        saved.load()
        if saved.tobytes() != im.tobytes():
            raise ValueError("Image readback failed.")
    return dict(png=str(target), title=title, fields=len(rows), notes=notes,
                notes_shown=bool(shown), theme_reason=theme.get("reason") or "No identity supplied. Neutral grayscale and local type.",
                next_step="Inspect and embed this actual image inline. Chat display is unverified.")


def display_sheet(path):
    """Emit the actual PNG bytes in a visible notebook, separately from Markdown."""
    from IPython.display import Image as InlineImage, display
    from io import BytesIO

    payload = Path(path).read_bytes()
    with Image.open(BytesIO(payload), formats=["PNG"]) as png:
        png.verify()
    with Image.open(BytesIO(payload), formats=["PNG"]) as png:
        png.load()
        paper = Image.new("RGBA", png.size, "white")
        if Image.alpha_composite(paper, png.convert("RGBA")).getcolors(1) is not None:
            raise ValueError("Blank picture")
    display(InlineImage(data=payload, format="png", embed=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--font-file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(render(json.loads(args.source.read_text(encoding="utf-8")),
                                args.output, args.font_file), ensure_ascii=False))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
```
