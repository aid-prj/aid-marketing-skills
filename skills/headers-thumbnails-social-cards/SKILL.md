---
name: headers-thumbnails-social-cards
version: "0.3.4"
legacy_id: headers-thumbnails-social-cards
description: "Specify one header image, thumbnail or social card: what it shows, its words, order of importance and credit. Use before the image is made. It does not make the image."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Headers, thumbnails and social cards

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## One picture made fresh for each size

Compose every header, thumbnail and social card for the size and shape it is seen at, from the approved picture and references. Never crop, cut out or stretch an existing picture into another size. The [shared rule](../../docs/creative-decisions.md#one-picture-made-fresh-for-each-size) gives the details.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The surface, the message, the words that must appear, and the credit if any.

**Outputs**
- A specification for one header, thumbnail, or social card: what it shows, its words, order of importance, and credit. This skill does not make the image.

**Failure behaviour**
- If the surface or the message is missing, stop and say so.
- Do not treat the specification as a finished image.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=Surface request check | Type=the surface requested (header, thumbnail, or social card), the piece it belongs to, the platform slot named, and each gap named, or none | Allowed unknowns=a gap is named and stops or limits the specification, never filled by inventing a title, a term, a size, or a result | Dependencies=the finished piece and its title as handed over | Next decision=a piece with no finished title is not specified; the output is a stop specification naming what is missing
[Local] Table=Output specification | Field=Decision | Type=one line: specify, refuse, or stop, with the reason in the same line | Allowed unknowns=none: where the words or the image cannot be honest, the decision is refuse or stop, never a weakened specify | Dependencies=surface request check | Next decision=the renderer works only from a specify decision, and only through the owner presentation gate recorded below
[Local] Table=Output specification | Field=Surface and size status | Type=the surface type, the platform slot, and the size status for that slot: either the size as stated in a held official platform source named here, or the words not held, with the instruction that the size is confirmed from the official platform document before rendering | Allowed unknowns=the size itself may be not held; its status may never be unstated | Dependencies=surface request check | Next decision=no size is invented, remembered, or copied from another platform; a not held size is confirmed before any rendering starts
[Local] Table=Output specification | Field=Words on the image | Type=the big English word where the surface carries one, the Japanese line where the surface carries one, and the connecting concept term check: the term that connects the concepts in the piece, named, and shown present in the header or card title wording, or the specification stops | Allowed unknowns=none: a surface whose title wording carries no connecting concept term is not specified until the wording carries it | Dependencies=the finished piece and its title | Next decision=wording is fixed here; the renderer sets exactly these words and no others
[Local] Table=Output specification | Field=Visual hierarchy and composition | Type=what the image shows, in reading order: the first thing seen, the second, the third; the focal subject; what is left out; the library logo position where the Map composite applies (article headers), or the statement that this surface carries no logo | Allowed unknowns=none | Dependencies=words on the image and the image source field | Next decision=the renderer composes in this order; a composition that needs a different order returns to this skill
[Local] Table=Output specification | Field=Image source and rendering route | Type=where the picture comes from and who renders it: photographic image by the standing photographic route, article graph or diagram by the standing diagram route, video by the standing video route, slide or design-tool layout work by the person responsible for it, or a figure inherited from the figure specification skill; the route is named, the prompt or specification handed over is stated, and no rendering is claimed by this skill | Allowed unknowns=none | Dependencies=visual hierarchy | Next decision=rendering starts only from this field and the handoff field
[Local] Table=Output specification | Field=Figure and credit inheritance | Type=any figure used inside the piece or named on the surface, with its figure specification reference, its title, caption and alt wording reference, and its credit state: a data figure carries its data source line; a book figure is tested here against the standing conditions and is never specified as cover, header, thumbnail, or card art | Allowed unknowns=a missing figure reference or credit element is named and the dependent surface is held | Dependencies=the figure specification and wording handed over with the piece | Next decision=a surface built on an uncredited or unreferenced figure is not released
[Local] Table=Output specification | Field=Honesty and claim check | Type=each check named with its result: every word on the image states only what the piece contains; no result, number, ranking, or outcome is claimed that the piece does not contain; no word promises an effect the piece does not support | Allowed unknowns=none: a check that cannot be run against the finished piece is named, and the surface is not specified until it can | Dependencies=the finished piece | Next decision=a failed check is cured in the wording or the decision becomes refuse for that wording
[Local] Table=Output specification | Field=Owner presentation gate | Type=the gate record for this image item: not yet rendered, awaiting the owner's view of the finished form, or passed by the owner, with the date where passed; the record states that no image item publishes before the owner sees the finished form and passes it, and that this record is a schedulable step before any scheduling | Allowed unknowns=none: an unrecorded gate state blocks release | Dependencies=whole specification and the rendered form, when it exists | Next decision=scheduling waits for a passed record; a specification alone never counts as passed
[Local] Table=Output specification | Field=Handoff to renderer | Type=the instruction the renderer follows: render exactly this specification, set exactly these words, change no word, term, hierarchy, figure, or credit, confirm any not held size from the official platform document first, and return any impossibility to this skill instead of solving it in the rendering | Allowed unknowns=none | Dependencies=whole specification | Next decision=rendering starts only from this handoff, and the rendered form returns for the owner presentation gate
[Local] Item=Decision trail | Value=Every word traces to the finished piece or reads not supplied. A change to the piece title, the connecting term, the figure, or any claimed result reopens this specification; a change to layout alone does not, unless it changes the reading order.
Credit: Library maintainers.
END OUTPUT SPEC
Where the surface does not belong to an article, the approved message and copy for that product, campaign, profile or place take the role of the finished piece and its title, and the connecting term is the word its audience uses for what is shown. "Library logo" means this business's own mark, placed by its own rules. "Standing route" means the way this business gets that kind of picture; name the route actually used. Where a surface needs no large word or second-language line, say so in the words field.

The ten fields are produced in the block's order: Surface request check; Decision; Surface and size status; Words on the image; Visual hierarchy and composition; Image source and rendering route; Figure and credit inheritance; Honesty and claim check; Owner presentation gate; Handoff to renderer. Every output opens with the decision in one line, then carries the framework output in that field order, then the plain explanation block, and the credit line as the output's last element, character exact.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers, fixed shape; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Small-operation mode (the library extension, chartered by Master v1.1 amendment 2026-12-21); The library Graphic Standards Alignment (Design standards v1.2 / Graphic quality standard v1.1); Small-size readability and promise-alignment check (the library extension, 2026-12-28); Live visible-area measurement and live-render verification (v0.3.0).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
