# Carry a decision from one stage to the next

Use this with Router v6, direct skills and delegated work. Reuse the route, brief, evidence and review records by reference. The person needs no form. Keep private records with the project and show only shareable reasons.

Before each reply, reread every headline, supporting line, button and follow-up from the reader’s point of view. What can they do or receive? Remove unsupported implications about capabilities, who can act, ease of use or available materials. Invite only a supported action. Keep unresolved facts as research tasks and finish the draft without an extra question. For each implied promise write down the exact supporting observation and its scope. Remove a claim if replacing the business would leave only a category assumption. Repeat on the final draft, including working mockups. Compare a proposed action with what the business can actually deliver. A proposed new offer belongs in internal notes until verified.

Use a single problem question without a second rephrasing. Check rendering and attachment capability at stage entry. Attach each filled framework inline as you use it. Reference photos and status lists do not count. For each missing picture record the cause and filled fields, then continue all supported text work. Save unfinished images as the next work to resume when rendering is available.

## Continue the right work

Identify the business, output and audience. Recover each applicable decision's exact wording, revision, scope and approval. Preserve rejected and superseded items outside the options. A newer draft or similar filename does not replace an approved decision. “Locked” for calculation or drafting means stable input within the run. Only an actual recorded decision establishes approval or permission to act.

On continuation restore the selected route, stage and dependencies. Compare current facts to the premises used. Keep valid work, resolve a missing fact at its source, and reopen only steps that depend on a changed premise. Preserve the previous decision and explain the change. Recheck affected steps through the exit. Resume an interruption at the saved step. A new business gets a separate record.

Compare each selectable example with the accepted audience, promise, exclusions, voice and identity. Repeat on the finished artifact and supporting line. Keep contrary research as evidence against the choice, outside the options.

## Check the purpose

State the outcome or failure the check protects against. Try a plausible wrong answer satisfying the surface rule and a supported answer that should pass. Repair the producer or check when either verdict is wrong and rerun from there. A missing observation or a failed protected gate stays open even after a draft is complete.

For a name, identify each root, sense, pronunciation, pun and blended part. Compare the origin with the researched language territory and any allowed exception. Ask a separate reader who sees only the name and its line what sound and meaning they take from it. Compare their answer with the declared derivation. A Roman spelling alone cannot establish a language. An unsupported origin remains unresolved.

## Research before selection

Before proposing even a first example, tie every product or service feature to the person's explicit statement or a source opened for this exact offer. Track the words supported, scope, source and observation in the working record. Check again before making comparisons, sheets, headlines, buttons or samples. A goal, category, comparable success or assumption cannot substantiate a feature. If evidence is missing, omit the claim and work with facts already available. Do not spend an intake question on identifiers.

Use pre-flight skill discovery and the decision research readiness check. Reuse existing methods. For a gap, identify the nearest method, what it cannot answer and the basis for extending it. Open successful work and counterexamples before committing to a topic, style, plan or wording. Distinguish observed success from a visible example of unknown performance. Record source, date, observation, limit and affected decision. If dropping the support changes nothing, find the actual basis or reopen that decision. Keep the wider field open while selecting a topic for an individual piece.

## Choose values for this run

Use the requested scope. The comparison targets are about 16 names shown as individually lettered logos together on one image, about three taglines and about three visual directions when requested. Show fewer when evidence or distinctness runs out. Keep rejected work separate. These are flexible targets, not minimum gates. Preserve the defining components of the named method and evidence requirements.

Distinguish a named method's structure and real technical constraints from business choices. Derive each audience, product, example, quantity, language, channel, cadence, layout and visual choice from the request, verified identity, strategy or research. Show why. Derive scope from evidence and what the reader can compare. A worked example or a grid's capacity supplies no demand for extra work. Use neutral presentation without support for a style. Derive identity separately from presentation. Check again with the business changed and the support removed.

## Make the idea legible

For a name, line, title, concept or persuasive copy, start with the existing craft and naming methods. Capture the promise in ordinary words for comparison. Seek a connection a reader can make in one step beyond a restatement, using what worked in real examples without copying them. Give an independent reader only the output and supporting line. Record the unaided interpretation and discovery before comparing it with the intended meaning. A paraphrase needs a discovery. An obscure idea needs a clearer route back to the promise. Show the closest misses and the evidence that ruled them out. Respect factual labels and wording the user has locked.

## Deliver and continue

Keep the front door's question on a new job, once. Skip it if the person has already answered, work is continuing, or the situation is urgent. Look up missing facts first. Label a defensible estimate and show its basis. If an unrecoverable fact would reverse the decision, record the dependency and keep drafting the supported work without waiting. Keep safety, consent, evidence and release gates intact. Drafting confers no authority to publish, send, spend or change a live system.

Offer relevant next outputs with reasons and recommend the one resolving the most consequential issue. Continue from the person's pick or plain request. Keep this guidance outside customer copy and credited framework fields.

## Make the work inspectable

1. At each step list the frameworks actually used. Render one filled picture for each, using only this run's fields, original labels, order and attribution. An optional summary card is separate.
2. For general frameworks, use [render_chat_sheet.py](../scripts/render_chat_sheet.py) with Pillow. Write UTF-8 JSON containing `title`, ordered `fields` (pairs of label and value), `source`, `reason`, `rejected`, `impact`, the applicable `credit` and the supported `theme`. Run `python3 scripts/render_chat_sheet.py sheet.json sheet.png` with fresh local paths. For missing glyphs select a suitable local file with `--font-file`. Keep the evidence returned alongside the picture. For model-specific sheets use the dedicated templates below.
3. Open each PNG and compare it to its fields, check credit, legibility and cropping. Repair and render again if needed. Attach the actual picture inline with the chat's image facility. Where supported, insert a Markdown image for the real attachment (for example `![Filled sheet](sandbox:/mnt/data/sheet.png)` when that file exists). Do not invent a path or upload case data to an external image service.
4. Match the pictures to the frameworks. If local rendering is unavailable, use an available in-chat renderer or capture the filled chat template. Verify the content. A link, code, HTML, text fallback, reference photo or a file alone leaves the display check open. Check actual chat visibility when accessible and distinguish attachment from verified display. Keep drafting even if image delivery remains incomplete.


For the two A4 sheets, run the original Python entry points below. If Playwright or the browser cannot start, they can use a local Node runtime with `@napi-rs/canvas` and [the Canvas backend](../scripts/render_sheet_canvas.cjs). Keep that file and the two template folders in their repository locations. Both paths use the same checked-in drawing scripts and sheet checks. Leave invalid data with the original validator. Inspect actual glyphs and line breaks on the device because font metrics can differ. A successful local drawing is still pending until attached and seen in chat.

Show real examples before a choice. Put each filled framework picture in the conversation. In the chat template supply decisions as a list of records with field, choice, source, reason, rejected and impact strings in the reader's language. Cite the observation and show how changing the field affects a later decision. Include links beside the picture. Inspect the actual posted view on a narrow screen, including evidence, rejected options and credit. When a picture is unavailable, give readable text and record which image is missing. A local file or link alone does not prove display.

Keep the filled model and its decision notes separate. For Brand Holotype and Perception Flow, prepare the A4 data from the skill's `template/sheet-data.example.json` and include the run's `theme`. Perception Flow also takes `lang`. Give the print template this data for the saved PNG. Add `decisions` to a copy for `chat-sheet.html` only. Both print templates reject that extra key.

When showing the A4 PNG, put the decision notes and source links directly beside it in the conversation. For a slide link or file, identify the sheet and include the same notes in the message so the reader can see why the choice was made even if the export omits it. Check that each note still names the matching field and choice.

## Verify changes

Record the public revisions of the entry and library. Reopen both and affected dependencies after a revision change in a running chat. Keep valid project decisions. Exercise the route through its exit, the counterexample, control, continuation and visible result. In separate fresh real chats use only public links with different businesses. Record the request, differences attributable to evidence, failures and retest for each of the seven checks. Keep automated tests, simulations and real chats separate. Earlier untested routes stay open until observed.
