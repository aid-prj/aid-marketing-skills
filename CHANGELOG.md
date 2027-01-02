# Changes

This list covers the library as a whole. The newest version is at the top.

## 2027-01-02: tall pages and disclaimers are stopped by code

- `scripts/show_stop.py`, run by Claude Code before something is handed over and on every finished reply (`.claude/settings.json`): a page or slide taller than wide, or one that cannot be measured, is not handed over; nor is a text with a disclaimer. A reply with a disclaimer is held, at most three times in a row, then goes out with a note to the owner. What failed or was not tested is still said. No text was removed.

## 2027-01-02: a reply out of plan order is held back

- `scripts/plan_order_stop.py`, run by Claude Code on every finished reply (`.claude/settings.json`): a reply that works on, proposes or asks about a later step of the plan while an earlier one is open does not go out. It reads the same `work-plan.json` as the check before showing, which stays on the owner's side and out of this repository. Only words the owner typed in the session move the order. No text was removed.

## 2027-01-02: work stays in the order of its plan

- [The shared creative board](./docs/creative-decisions.md#the-next-step-comes-from-the-plan-in-order): the plan is opened before a step is proposed or started; the step is the first one still open; only the owner's own words move the order; every report names the next step.
- `scripts/check_before_show.py` now needs `step`: the plan (`work-plan.json`), the step the text belongs to, the next one and the words that name it, or why there is no plan. It fails a step with an earlier one open, a step closed without the owner's yes, and "no plan" while one lies beside the work. No text was removed.

## 2027-01-02: every example on a board fits the brand before it hangs

- [The shared creative board](./docs/creative-decisions.md#every-piece-on-a-board-fits-the-brand-before-it-hangs): before searching, the locked lines an example can be held to are written as yes-or-no questions; each candidate is answered from the opened piece; one no and it is not hung, and the search goes on. Also number 15 of the last pass.
- `scripts/check_before_show.py` now needs `board`: the questions, each piece with its link and answers, or why no board is shown. Every outside link in a deck or page must be a screened piece or be explained. No text was removed.

## 2027-01-02: the reader's own words, and no step they do not need

- [The last pass](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 14: every word a reader sees is one that reader uses, found in their own writing; [the check before showing](./scripts/check_before_show.py) now asks for it under `words`. [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 2.1.3 checks single words, not only pairs.
- Number 13 and [perception-flow](./skills/perception-flow/references/stimulus-level.md): the help goes in the reply to the thank-you, with its link and a short explanation; nothing is offered and then held back. The reply is short, spoken as a person sharing something they made, and true on the day it is sent; [consent-based-outreach](./skills/consent-based-outreach/SKILL.md) and [cold-email-scripts](./skills/cold-email-scripts/SKILL.md) say so, and [perception-flow](./skills/perception-flow/SKILL.md) is 0.4.6. No text was removed.

## 2027-01-02: earning customers through people who know you

- A referral is treated as borrowed trust that every unasked pitch, shallow reading or broken promise uses up, and the skills now carry that from first contact to the next referral. The rules are the library owner's own practice; their effect as a whole has not been measured.
- [referrals-testimonials-case-studies](./skills/referrals-testimonials-case-studies/SKILL.md) 0.2.0: one person to find, trusted people first, help before asking, thanks before the ask, the introduced person's yes before any introduction, stages recorded ([method](./skills/referrals-testimonials-case-studies/references/earning-the-introduction.md)).
- [discovery-interview](./skills/discovery-interview/SKILL.md) 0.2.0: ask why it is a problem, say it back, then ask whether to propose.
- [one-page-memo](./skills/one-page-memo/SKILL.md) 1.1.0: proposals to a buyer start from why the thing was asked for and compare real alternatives.
- [objection-handling](./skills/objection-handling/SKILL.md) 0.2.0: three different kinds of "too expensive", and a proposal that did not pass.
- [negotiation](./skills/negotiation/SKILL.md) 0.2.0: free finished work, success-only pay, impossible dates and future work as payment.
- [expectation-setting](./skills/expectation-setting/SKILL.md) 0.2.0: what must be settled before work starts.
- [satisfaction-and-expectation-design](./skills/satisfaction-and-expectation-design/SKILL.md) 1.1.0: delivered client work goes one step past what the client expects.
- The source pins of three skills moved word for word into their references/background.md to keep them within the size budget. No text was removed.

## 2027-01-02: comment first, and offer only after a thank-you

- [The last pass](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 13: a first contact is a short comment on the person's own post; help is proposed only after they say thank you, simply; no pitches. [consent-based-outreach](./skills/consent-based-outreach/SKILL.md), [cold-email-scripts](./skills/cold-email-scripts/SKILL.md) and [follow-up-without-nagging](./skills/follow-up-without-nagging/SKILL.md) point to it. No text was removed.

## 2027-01-02: types stay wide, styles stay narrow

- [The shared creative board](./docs/creative-decisions.md#types-stay-wide-styles-stay-narrow): wherever types and styles are chosen, every type that applies is kept and styles are narrowed to one or two of the locked tone. The person is asked about style, not to choose between types.
- `scripts/check_before_show.py` now needs `range`: types kept, each dropped one with why it does not apply, and at most two styles with their tone. The same line is in content-type-optimizer's [content kinds](./skills/content-type-optimizer/references/content-kinds.md). No text was removed.

## 2027-01-02: nothing tall is shown, and no line is written before the pick

- [The last pass](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown), numbers 11 and 12: `scripts/check_before_show.py` now takes the pictures and files too and fails on any page taller than wide or one it cannot measure (`scripts/landscape.py`), and on a newly written message without a board of real examples and the person's pick.
- The chat sheet renderer and the reference board renderer lay long content out in landscape columns, so the narrow `--mobile` view is landscape too. The video renderer and the template renderer refuse a tall canvas unless the person's own request is quoted.
- Each of these points to the same rules: [brand-holotype](./skills/brand-holotype/SKILL.md) 1.33.1, [brand-syntax-model](./skills/brand-syntax-model/SKILL.md) 1.0.3, [ficc-strategy-quadrant](./skills/ficc-strategy-quadrant/SKILL.md) 1.3.15, [perception-flow](./skills/perception-flow/SKILL.md) 0.4.5, [strategic-syntax-model](./skills/strategic-syntax-model/SKILL.md) 1.0.4, [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.4.1, [visual-template-and-token-gate](./skills/visual-template-and-token-gate/SKILL.md) 1.0.4, [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.5.2, [business-manga-explainer-ja](./skills/business-manga-explainer-ja/SKILL.md) 1.0.4, [social-image-and-carousel-packet](./skills/social-image-and-carousel-packet/SKILL.md) 1.1.3, [social-execution-packet-spec](./skills/social-execution-packet-spec/SKILL.md) 1.0.5, [visual-copy-conciseness](./skills/visual-copy-conciseness/SKILL.md) 1.1.2, [headers-thumbnails-social-cards](./skills/headers-thumbnails-social-cards/SKILL.md) 0.3.4, [carousel-and-diagram-sequence-brief](./skills/carousel-and-diagram-sequence-brief/SKILL.md) 1.0.2, [data-figures-and-charts](./skills/data-figures-and-charts/SKILL.md) 0.1.3, [short-form-vertical-video-packet](./skills/short-form-vertical-video-packet/SKILL.md) 1.0.4, [product-video-plan](./skills/product-video-plan/SKILL.md) 0.1.10, [corporate-slide-deck-architecture-and-design](./skills/corporate-slide-deck-architecture-and-design/SKILL.md) 1.1.4, [consent-based-outreach](./skills/consent-based-outreach/SKILL.md) 0.1.1, [cold-email-scripts](./skills/cold-email-scripts/SKILL.md) 0.1.2, [follow-up-without-nagging](./skills/follow-up-without-nagging/SKILL.md) 0.1.2, [four-email-win-back-sequence](./skills/four-email-win-back-sequence/SKILL.md) 0.1.3, [b2b-newsletter-sequence-ja](./skills/b2b-newsletter-sequence-ja/SKILL.md) 1.0.4, [social-native-post-and-caption-writing](./skills/social-native-post-and-caption-writing/SKILL.md) 1.0.5, [copywriting](./skills/copywriting/SKILL.md) 0.2.4, [copywriting-craft-ja](./skills/copywriting-craft-ja/SKILL.md) 1.0.4, [x-single-posts-en](./skills/x-single-posts-en/SKILL.md) 0.2.2, [x-single-posts-je](./skills/x-single-posts-je/SKILL.md) 0.2.2, [x-long-form-article-ja](./skills/x-long-form-article-ja/SKILL.md) 1.1.3. No text was removed.

## 2027-01-02: a change early in a chain reaches everything built on it

- [The decision register](./docs/decision-register.md): decisions and made pieces are recorded with what they were made from. A change lists what is out of date in redo order, nothing is recorded on top of it, and a redo is a new run of the skill.
- `scripts/check_before_show.py` now needs the register entries shown (or why there are none) and fails on anything out of date or still carrying replaced wording. `scripts/check_step_record.py --chain` reopens later steps when an earlier result changes; before, a step once done stayed done.
- The cascade rule in brand-holotype, brand-holotype-check, category-entry-points, ficc-strategy-quadrant, front-door-triage, kernel-of-strategy, perception-flow, playing-to-win and workflow-strategy no longer asks which pieces to update. The old lines are kept in `docs/not_read_by_runs/`.
- `scripts/check_replaced_rules.py`: a replaced rule fails the tests while any page still says it.

## 2027-01-02: nothing is shown without a record, and every task names its skills

- [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 2.1.2 and [the last pass](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown): the exact texts about to be shown are recorded and read by `scripts/check_before_show.py`; one-off drafts count; brand lines, published content and delivered sheets carry no disclaimers; each line is read against the locked voice and tone and manner, and a childish or talking-down register fails.
- [Plans and tasks](./docs/creative-decisions.md#the-plan-names-the-skills-and-each-task-is-done-from-its-sources): each task names every skill it needs and the sources to reopen, is not done until the skills are on record, and each finished step ends with the next one. No text was removed.

## 2027-01-02: every line on a journey sheet stays general

- [perception-flow](./skills/perception-flow/SKILL.md) 0.4.4: states, behaviours, perceptions, media and KPI lines hold for everyone the offering serves, not only stimulus boxes; each line is read for two unlike users before the sheet is shown. No text was removed.

## 2027-01-02: every size of a picture is made fresh

- [The shared creative board](./docs/creative-decisions.md#one-picture-made-fresh-for-each-size): each size and shape of a picture is composed and made for itself from the approved picture and references; no finished picture is cropped, cut out or stretched into another size. [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.5.1, [brand-visual-lock-and-series-consistency](./skills/brand-visual-lock-and-series-consistency/SKILL.md) 1.0.4 and [headers-thumbnails-social-cards](./skills/headers-thumbnails-social-cards/SKILL.md) 0.3.3 point to the same rule. No text was removed.

## 2027-01-02: a lesson earns a new skill, and skills can be flagged for retirement

- [feedback-to-system-loop](./skills/feedback-to-system-loop/SKILL.md) 1.1.0: a lesson that needs a new skill waits until it has helped in two separate projects, while the owner's own corrections apply at once; skills reported wrong or unused get a retirement review, which removes nothing by itself. No text was removed.

## 2027-01-02: fixes made to finished identity work, written into the method

- [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.5.0: the feeling the look must give is named apart from personality and benefit and approved with the tone page; overall look and feel is compared brand against brand; boards show only what exists today; after a look is chosen it is carried into slide templates, every framework and working document, title headers where a platform does not set them and profile icons; a part the person says to keep stays locked. No text was removed.
- [tagline](./skills/tagline/SKILL.md) 0.1.11: words that only stress are cut, and the line's roles match the strategy. No text was removed.

## 2027-01-02: one brand board and one key visual

brand-identity-director 0.4.3: a run delivers one brand board and one key visual for each brand direction, each made in a single generation, the key visual following its own board.

## 2027-01-02: a brand board is not a key visual

brand-identity-director 0.4.2: asking for a board returns the board, never a key visual or poster, and no single picture dominates the sheet. The board is made in a single generation from the references, not assembled from separately generated elements.

## 2027-01-02: what a brand board holds

- [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.4.1: [the brand board](./skills/brand-identity-director/references/brand-board.md) is one composed sheet with the wordmark, the brand in use where it really meets its people, each colour with its job and code, the lockup and type hierarchy, and one photo treatment. No text was removed.

## 2027-01-02: build from the picked brands' own pictures, and deliver a brand board

- [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.4.0: when the picks are whole brands, the run attaches those brands' own pictures, names each design element's job in the prompt without looks or ideas of its own, checks for anything copied, and varies the liked result one thing at a time ([method](./skills/brand-identity-director/references/from-picked-brands.md)). The skill's output is now a brand board that reads on a phone. No text was removed.
- New test: tests/test_picked_brands_board.py.

## 2027-01-02: when checks cut the choices, find more

- [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.3.1: when checks leave fewer references, directions or boards than the person needs to choose from, the run searches or drafts again before showing. The checks stay as they are, and a short set is shown only after new passes bring nothing more, with how short it is and what was searched. No text was removed.
- New test: tests/test_refill_after_checks.py.

## 2027-01-01: a look follows a shown order from the strategy

- [brand-identity-director](./skills/brand-identity-director/SKILL.md) 0.3.0: new [look order](./skills/brand-identity-director/references/look-order.md). A changed strategy, target, benefit or personality reopens an approved look; visual jobs and tensions, the reader's world and category codes, then one page of tone and manner the person approves before any example search; then their picks, a direction and the full look. Every shown step says what the person is meant to do. No text was removed.
- [creative decisions](./docs/creative-decisions.md), which every creative skill follows first, and the chain router point to it.
- New test: tests/test_look_order.py.
- [creative decisions](./docs/creative-decisions.md): a run of several steps shows its list of steps, skills and answer points at the start, rereads it before each step and does not start a step before the last one's output and the person's pick exist. `scripts/check_step_record.py --chain` fails a record that does. New test: tests/test_chain_step_list.py.

## 2027-01-01: the pick is a stop everywhere

- brand-identity-director 0.2.2: the library run rule and two reference files said showing references is no approval stop. Each now says the person's pick from them stops the work before any direction is made.
- docs/creative-decisions.md: a line anywhere that says to keep drafting without waiting, or that references are not a stop, never covers the pick.
- docs chain router: settling a voice does not skip the pick.
- New test: tests/test_pick_is_a_stop.py.

## 2027-01-01: a tagline keeps the reader's situation in play

- [tagline](./skills/tagline/SKILL.md) 0.1.10: record what the reader has in hand when the benefit matters and draft with and without it; a guess about the picks cannot rule ideas out; a word pointing at nothing on the page, or a line a rival could say, is mended and retested. No text was removed.

## 2027-01-01: named steps run, on record

- [creative decisions](./docs/creative-decisions.md): every step a skill names is recorded as it happens; it is left out only on the person's word or a missing input, never for time or because it looks small.
- `scripts/check_step_record.py` stops a result whose record leaves out a row, runs a before-drafting row afterwards or gives a reason of convenience. It cannot force a step or judge its quality.
- [tagline](./skills/tagline/SKILL.md) 0.1.9: the step record, a research receipt, and separate tests for wanting and recall and for the moment of use. No text was removed.

## 2027-01-01: you pick the real examples before anything creative is made

- [creative decisions](./docs/creative-decisions.md), every skill's opening lines, the router and the shared guides: the AI finds real examples and the person picks which to work from, before any words, names, pictures, logos, video, slides or posts are made. The AI picks only when nobody can be asked, and marks it "my guess". A new last-pass check stops a creative result that has no shown board.
- `scripts/check_creative.py` refuses a record where the maker picked for a person who could be asked.
- [tagline](./skills/tagline/SKILL.md) 0.1.8: a board of six to eight real lines and the owner's picks come before any line.
- This replaces the earlier rule that the AI chose the references itself. No other rule was removed.

## 2027-01-01: the tagline step runs the skills that write and test a line

- [tagline](./skills/tagline/SKILL.md) 0.1.7: names the objective, awareness, voice, copy craft, proposition, honesty, fact, sway, finish and score skills at their place in the step, and records each as run or explained. No text was removed.

## 2027-01-01: a tagline stands for the whole offer

- [tagline](./skills/tagline/SKILL.md) 0.1.6: before drafting, list every function and every journey stimulus; write the one benefit they all serve; drop a line a cold reader takes as one feature or one step. No text was removed.

## 2027-01-01: a journey's stimuli are general, not examples

- [perception-flow](./skills/perception-flow/SKILL.md) 0.4.3: the sheet's stimulus box holds what reaches the reader at that step, stated generally, and the seven cover the whole offering. Sample copy, cases and figures are made from it for testing and production, off the sheet. The box wording rules apply to those samples. No text was removed.

## 2027-01-01: a target is the people who share a need

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.33.0 ([the target line](./skills/brand-holotype/references/target-line.md)), [ficc-strategy-quadrant](./skills/ficc-strategy-quadrant/SKILL.md) 1.3.14, [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.16, [positioning-statement](./skills/positioning-statement/SKILL.md) 1.10.1, [insight-definition](./skills/insight-definition/SKILL.md) 0.1.9 and [perception-flow](./skills/perception-flow/SKILL.md) 0.4.2: the target line names the need and who has it. What blocks the need moves to the journey's first state. The need is asked of readers before they see the line. No text was removed.

## 2027-01-01: words are finished before anything is shown

- [The stage board](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown), which every skill opens: the last pass now runs the ja-en-anti-slop Finish on every piece before it is shown, whichever skill made it, and reads each line once as somebody who was not in the work. Before this, only the Marketer entry called it. No text was removed.

## 2027-01-01: wanting is tested before the reader sees the line

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.32.0 and [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.15: each part of a benefit is tested by what readers say they want before they see it, and agreeing once shown no longer passes. Settling the competitor now also finds who judges the result, what the buyer must be able to stand behind and whom they measure themselves against.
- [perception-flow](./skills/perception-flow/SKILL.md) 0.4.1: the click test checks each part of a stated want the same way. No text was removed.

## 2027-01-01: every decision is derived, never made up

- [The stage board](./docs/creative-decisions.md#every-decision-is-derived-never-made-up), which every skill opens, and the [chain router](./docs/Marketer_Problem_Spectrum_Chain_Router_v6.md): each decision shows the earlier decisions and research it comes from and why they lead to it. With no source it is researched, and marked unproven if nothing turns up. No text was removed.

## 2027-01-01: a reader journey has to click before it is shown

- [perception-flow](./skills/perception-flow/SKILL.md) 0.4.0: "it clicks" is the first requirement, ahead of the reader test and the format. The reader changes their own view at every step, each line follows from the line before and the approved steps upstream, and it ties to the brand and strategy. A stimulus that only states the answer now fails, in the scoring rules and in the checker. Nothing is shown until it clicks. No text was removed.

## 2027-01-01: writing and slides are planned from the reader's side

- [The stage board](./docs/creative-decisions.md#plan-how-it-will-be-read-before-writing-or-building-it), which every drafting and slide skill opens: before drafting, decide what the reader gets at a glance and what from a full read, then sketch the whole piece and check it from the reader's side before producing it. No new step, stop or question.

## 2027-01-01: no brand shows a fault, whatever its personality

- [The stage board](./docs/creative-decisions.md): a floor that no personality, wish for edge or habit of the trade overrides. The personality decides how a brand is responsible, honest and respectful, never whether. Edge stays as far as the reader enjoys or respects it. The last pass asks of every line which trait the reader would give the speaker.
- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.31.0: a personality that carries a fault no longer passes the sheet's own test.
- [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.4.0: a fault in the personality, the phrase or a contrast is replaced by the strength that was meant before any line is written, and the owner is told.
- [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 2.1.1: the same floor in its sixth check.

## 2027-01-01: the personality sets how a brand behaves, and every line is held to it

- [The stage board](./docs/creative-decisions.md), which every skill opens, has a new rule for any line a brand or owner says to someone: work out from the personality how this person recommends, gives an uncertain number, owns a mistake, refuses and asks, before the first line. Under every personality lies one floor: the speaker keeps their own part.
- Its [last pass](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown) has a sixth check, conduct: would this person, at their best, say this, and how could the reader take it badly? One "no" fails the line, whatever else it passed.
- [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.3.0: conduct is worked out before the contrasts, stands on the second slide, and has a reader of its own.
- [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 2.1.0: the same check in the wording pass.

## 2027-01-01: how polite a brand is, is decided and checked

- [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.2.0: politeness is settled on its own, from the reader and the trade, and no longer follows from the personality. A reader in the customer's place marks every sample line as too casual, right or too stiff before the page is shown.

## 2027-01-01: the competitor is settled before the brand sheet

- brand-holotype 1.30.0: `references/competitor-choice.md` finds what the reader would really hand in, buy or do without the offer, and tells the source of growth, category competitor, benefit competitor and tools apart. Router Section 0B runs it before the sheet.
- positioning-statement 1.10.0: the comparison comes from the sheet; a different finding is reported for the person to decide.

## 2027-01-01: the voice page is a horizontal slide that reads like a person wrote it

- [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.1.0: the page is a 16:9 slide with less on it and larger type, in a real text face. It shows the brand's personality from the brand sheet beside the voice phrase. What only writers need stands on a second slide.
- Every line goes through [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md). One stranger marks odd lines; another says who wrote them, and should describe the brand's personality.
- Run again on the three made-up businesses with AI readers. Two passed; the insurance one failed, was redone and passed narrowly. Not yet tried with a real owner's customers or a smaller model.

## 2027-01-01: a horizontal slide for every output, and four checks for positioning

- Every chain skill without its own sheet now has `template/slide.json`, drawn by `scripts/render_slide.py` as a 16:9 slide; rules in `templates/slide.md`, pointed to from `docs/run-evidence.md`.
- positioning-statement 1.9.0: two slides (statement and map, then checks), and four required checks from Lafley and Martin's *Playing to Win*: where it does not play, what would have to be true, how rivals respond, and head-on.

## 2027-01-01: the voice page keeps to one language

- [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.0.1: the page, its samples and its pictures stay in the language of the brand's earlier sheets, whatever language the chat is in. The drawn page no longer leaves one or two characters alone on a last line.

## 2027-01-01: the brand's voice on one page

- New [tone-of-voice](./skills/tone-of-voice/SKILL.md) 1.0.0: sets a brand's voice from its positioning and from real writing, and writes every later text in it. It comes right after positioning and before any tagline or copy.
- Its result is [one page](./skills/tone-of-voice/references/voice-page.md), drawn as a picture: a voice phrase with its two edges, what comes from the strategy, three "We're X, never Y" contrasts with sample lines, the same voice for good news, bad news and asking someone to act, rules for every writer, the real pieces it comes from, and a test with rivals' own lines.
- Wired into the router (Section 0B, C2, C6), positioning-statement 1.8.1, voice-system-builder 1.0.4, front-door-triage 0.5.17 and the two brand architects 1.0.1. No text was removed from any of them.
- Run on three made-up businesses with AI readers; two of the three first pages failed the rival test and were redone. Not yet tried with a real owner, real customers or a smaller model.

## 2027-01-01: a positioning statement is read once

- [positioning-statement](./skills/positioning-statement/SKILL.md) 1.8.0: each statement is one short sentence that ends on the decided benefit and is checked with a fresh reader; the output no longer assumes a shop; a two-axis map is now part of the step, with axes that must rest on how people choose and must not build the win in; an internal statement needs no reference works; the version line reads the current number; missing evidence holds release without stopping the draft; the non-endorsement sentence is gone and the credit stays.
- Tried once on one business with AI readers, not with real people or a smaller model.

## 2027-01-01: two brand architects, for a person and for a company or product

- New [aid-personal-brand-architect](./skills/aid-personal-brand-architect/SKILL.md) 1.0.0: builds a person's own brand from very little input.
- New [aid-brand-architect](./skills/aid-brand-architect/SKILL.md) 1.0.0: builds positioning and voice for a company, product or service.
- Both combine this library's evidence discipline with Chris Do's Un-Bland differentiation framework.
- The personal one names a distinctive edge, fails a position anyone could say, checks it against how the person wants to work and earn, and drafts voice only after the position passes.
- Not yet run on three different businesses or on a smaller model.

## 2027-01-01: the function box lists features only

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.29.0 and [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.14: the function box holds short feature names, never what a feature does for the buyer.

## 2027-01-01: a progress log carries the work between chats

- [Carry a decision from one stage to the next](./docs/run-evidence.md), which every skill links, now says how to keep one log per business: connected storage, memory or a block the person keeps, asking to connect once without holding the work.
- Not yet tried in a real chat with a connector or on a smaller model.

## 2027-01-01: the brand sheet suggests what would make it click

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.28.0: on every sheet, also one that passes, it suggests a missing or better element for market and competition, target, benefit and functions, says which connection each one works on, and keeps a function that is not built off the sheet.
- Not yet run on three different businesses or on a smaller model.

## 2027-01-01: the brand sheet keeps examples out of features

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.27.0 and [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.13: an example the owner gives never becomes a function on the sheet, and every line must be clear to a first-time reader. The loop slide's subtitle now names the four arrows it means.
- Not yet run on three different businesses or on a smaller model.

## 2026-12-31: the brand sheet's benefit must be wanted

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.26.0 and [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.12: before naming a benefit, [the benefit ladder](./skills/brand-holotype/references/benefit-ladder.md) asks why until it reaches something the buyer wants. A benefit that only justifies a purchase, or that no function delivers, goes on the fix list. No text was removed.
- Not yet run on three different businesses or on a smaller model.

## 2026-12-31: a wording check for the brand sheet

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.25.0 and [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.11: every box is checked for whose voice it is in, whether it fits that box's definition, and which words can go. No text was removed.
- Not yet run on three different businesses or on a smaller model.

## 2026-12-31: a last pass before anything is shown

- [The stage board](./docs/creative-decisions.md#the-last-pass-before-anything-is-shown), which every skill opens before a creative choice, now ends each finished piece with five checks: purpose, cut, hierarchy, keep and proof. Proof also reads each line for who is speaking and whether it fits its box. Cutting never takes out an article's pictures and examples or the explanation a strategy needs.
- Not yet run on a smaller model.

## 2026-12-31: a brand's second face passes the visual check

- [visual-template-and-token-gate](./skills/visual-template-and-token-gate/SKILL.md) 1.0.3: a logo or tagline face declared in the design tokens now passes the token check. The check had rejected every face but the main one. A declared variable that holds a different font still fails.

## 2026-12-31: held fixes from a full chain run

- [category-entry-points](./skills/category-entry-points/SKILL.md) 0.1.10: names no channel or place for a moment until media selection is approved, and `scripts/render_slide_link.cjs` draws its slide locally. The output specification moved word for word to its references folder. No text was removed.
- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.24.1: the four connections are also drawn as one checking slide, and an approved purpose is never dropped. [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.10 says which verdict wins when two fit.
- [one-page-memo](./skills/one-page-memo/SKILL.md) 1.0.14: a memo that asks for money or approval gets one backup page.
- [brand-syntax-model](./skills/brand-syntax-model/SKILL.md) 1.0.2: the brand grammar is drawn as a one-page slide, and the front door now runs this step.
- [perception-flow](./skills/perception-flow/SKILL.md) 0.3.9: a journey sheet whose reader test has not run or has not passed is stamped as a draft. One section moved word for word to its references folder. No text was removed.

## 2026-12-31: a request for money gets its return in the first reply

- [one-page-memo](./skills/one-page-memo/SKILL.md) 1.0.13: two sums come before the memo when it asks for money. A missing return is estimated and marked, not left blank. The delivered memo has a place for the return, and states which of its two length and order rules wins. The slide outline comes only when slides are asked for.
- [unit-economics-cac-roas-backwards](./skills/unit-economics-cac-roas-backwards/SKILL.md) 1.1.2: a budget payback sum, and which rule wins between "never estimated" and a marked estimate.
- [purpose-sharpening](./skills/purpose-sharpening/SKILL.md) 0.1.2, front-door-triage 0.5.16 and Router v6.0.50: Row 10D-2 for a budget or plan to be approved with no memo yet, in four stages, without spending a reply on the purpose.
- `scripts/render_chat_sheet.py` and its offline copy draw the source, the reason, what was not chosen and what it changes at the foot of each picture. Before, they were required and then left out. Existing skill text was not removed.

## 2026-12-31: finishing text without a licence removed

- [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 2.0.0 no longer holds the Japanese and English finishing rules that came from another author without a licence. Finishing a Japanese draft now runs the Japanese review's passes; an English draft goes to [humanizer](./skills/humanizer/SKILL.md); the five checks run on both. The skill no longer translates between the two languages.

## 2026-12-31: one skill for AI-sounding writing

- Added [ja-en-anti-slop](./skills/ja-en-anti-slop/SKILL.md) 1.0.0. It joins Minoru's unslop (finishing Japanese and English drafts) and the Japanese review that was `stop-ai-slop-jp`, with the five checks. The review, its rules, source notes and history moved there whole. No text was removed.
- [stop-ai-slop-jp](./skills/stop-ai-slop-jp/SKILL.md) is now a short page that points to the new skill, so old links and FW-CN-019 keep working. Skills and routing documents now name the new skill.

## 2026-12-31: an insight step before the customer journey

- [insight-definition](./skills/insight-definition/SKILL.md) 0.1.8 now sets the first state of a customer journey from real voices: [the method](./skills/insight-definition/references/journey-start.md) keeps quotes apart from readings, looks for counter-evidence and offers about three starting states to pick from. It needs only ordinary web search.
- [perception-flow](./skills/perception-flow/SKILL.md) 0.3.8 and Router v6 run that step before the journey is drawn.
- The output specification of insight-definition moved word for word to its references folder. No text was removed.
- Not yet run on three different businesses or on a smaller model.

## 2026-12-31: five more checks for Japanese AI-sounding text

- [stop-ai-slop-jp](./skills/stop-ai-slop-jp/SKILL.md) 0.1.13 also checks for leftovers of the work, unclear referents and mixed names, pairs of words nobody says, unchecked counts and claims, and too many commas and brackets. The checks are library additions, marked apart from the original work. No text was removed.

## 2026-12-31: mend weak brand sheets, and a strategy slide

- [brand-holotype](./skills/brand-holotype/SKILL.md) 1.24.0: a weak connection is changed, not only marked, and the sheet loops with fresh readers until they get who it is for, why this brand and why not the rival. [brand-holotype-check](./skills/brand-holotype-check/SKILL.md) 0.1.9 gives a working version with its fix list.
- [strategic-syntax-model](./skills/strategic-syntax-model/SKILL.md) 1.0.3: the 4P step and role, evaluation and participation are written as decisions, and the picked strategy is drawn as a 16:9 slide.
- Long blocks moved word for word into each skill's references folder. No text was removed.
- Not yet run on three different businesses or on a smaller model.

## 2026-12-31: story checks from The Story Paradox

- Added eleven skills (0.1.0, draft): `sway-audit`, `narrative-transportation`, `story-war-and-virality`, `story-grammar-checker`, `villain-audit`, `myth-mirror`, `heider-simmel-self-test`, `storyverse-and-polarization`, `infocalypse-evidence-check`, `sniff-your-own-story`, `bespoke-persuasion-threat-model`.
- Added docs/story-checks.md and a conditional Story checks table in Router v6.0.49 Section 2.7.
- front-door-triage 0.5.15, preflight rebuild the shared creative decision procedure and these skills call them when their condition is true: `publishing-qa` 0.1.17, `copywriting` 0.2.3, `landing-page-conversion-diagnosis` 1.0.5, `one-page-memo` 1.0.12, `eighteen-beat-ad-script` 0.1.2, `storyboard-and-shot-list` 0.1.9, `case-study-writing` 0.1.2, `incident-fact-base` 1.0.5, `moderation-and-crisis` 0.1.1, `error-recovery-and-apology` 0.1.4, `difficult-conversations` 0.1.1, `complaint-handling` 0.1.1, `root-cause-before-action` 1.0.3, `workflow-reporting` 0.1.8, `quote-and-proposal-audit` 0.1.13. Existing text was not removed.

## Unreleased - 2026-12-31

- The strategy loop is now part of the [Brand Holotype Model](./skills/brand-holotype/SKILL.md): four of its elements are filled and checked as one loop around 大義. Router v6 Section 0B points there, so no separate quadrant step is run. The quadrant skill stays in the library.
- [ficc-strategy-quadrant](./skills/ficc-strategy-quadrant/SKILL.md): its picture no longer breaks English words or figures in the middle, and a resource the owner has settled on is kept with its gap recorded. [category-entry-points](./skills/category-entry-points/SKILL.md) can draw its picture with the local renderer when the slide link cannot be used. No text was removed.
- Gathering facts before a strategy. Objective: a run that only needs facts gets a usable record without stopping, and separate passes can be joined. No text was removed.
  - [research-protocol](./skills/research-protocol/SKILL.md) v0.1.4 adds a fact-bank mode with its own entry form and output shape. Router v6 Section 0T adds how to draw the map, what a new kind of find is, source type and survey wording, how to label figures that disagree, and how passes are merged.
  - [competitor-review-mining-to-copy](./skills/competitor-review-mining-to-copy/SKILL.md) v0.1.2 adds a gathering-only mode, a question on what the people around a buyer ask or refuse, a check on who is speaking, and counting by people. Having no competitor reviews no longer ends a run.
  - [competitor-ad-creative-research](./skills/competitor-ad-creative-research/SKILL.md) v0.1.2 adds a work-and-alternatives mode: prices, use, unpaid work set against its maker's usual result, and failures. Router v6 Section 0S item 10 now names the gathering mode of each skill in step (1).
  - The size ceilings of research-protocol and competitor-ad-creative-research were raised by the length of these pointers and scope lines; the modes themselves are in `references/`.
- [strategic-syntax-model](./skills/strategic-syntax-model/SKILL.md) v1.0.2: for an offer with no price the benefit lever is what the person gives up or saves; each option shows its evidence and its sum against the goal; added how to compare paths when no base rate exists. These are library additions, marked apart from the book. No text was removed.
- `scripts/render_chat_sheet.py` and its offline copy in [run evidence](./docs/run-evidence.md): a line no longer breaks inside a number or between a number and its sign, unit or currency, and no longer ends with an opening bracket or quote. A closing bracket at the right edge no longer stops the sheet with "Oversized glyph".
- [Purpose Sharpening](./skills/purpose-sharpening/SKILL.md) v0.1.1 checks the sum before writing a candidate up (step 2a). A candidate that cannot close the gap on known figures is not developed; one with missing figures stays in as cannot be judged yet. No text was removed.
- Added [Purpose Sharpening](./skills/purpose-sharpening/SKILL.md), a layer between the front door and the framework skills. It writes two or three customer-side purposes, runs each thinly through strategy, 4P, perception change and market, rewrites the purpose where the choices split, and hands over a purpose card for the person to pick from. Router v6 adds Section 0P and front-door-triage v0.5.14 points to it. The book's part (音部大輔『ブランディングの文法』) and this library's extension are named separately. No text was removed.

## Unreleased - 2026-12-30

- Added operating guidance for 音部大輔’s branding models. Draft from available input, connect seven perception changes to media, separate independent review from approval, and carry observations through three phases of campaign verification. Creative briefs now have a separate Ver.4.0 structural check. Existing release gates and contract versions stay in place.

- Every chain: a finished output ends with suggested next outputs, and a pick or any other request continues from the approved work.
- Sample boards: every step that shows samples keeps them inside the brand direction decided before it and says which direction filtered them.
- Every chain: finished work in the chat or files is reused; a request to move on builds only what is missing, and a stage is redone only on a contradicting fact or on request.
- Naming and identity: checks on each logo and board before it is shown (lettering as the logo with a clear order, one wordmark on every real item, shown in its real moment of use, no disclaimer lines).
- Extended [per-run design choices](templates/theme.md) to the remaining templates, slide decks, style checks and examples. Derive visuals from the brand’s objectives and strategy, existing identity or user input and show the reason. Use neutral grayscale if unsupported. Keep logos independent of slide styling. Sheet and slide templates now take theme variables and case-specific answers. The visual checks use those same roles.

## Unreleased - 2026-12-29

- Naming loop: names are shown as logos together on one landscape picture (4 by 4 by default), each lettered for its name; ones that did not pass are marked.
- Naming loop: the one-step gate is replaced by a one-jump gate: restating the benefit fails, the name must show something else that clicks with the line under it, readers are asked for an "ah", and craft is judged against real names the person finds elegant.
- No fixed colours or looks: the 12/27 palette lock is replaced in every skill; colours and type come from the person, the client's identity or the strategy, with the reason; templates take them as data and fall back to neutral greys. Removed lines are in docs/not_read_by_runs/removed-2026-12-30-looks.md.
- Naming loop: checks used only when the buyers are Japanese (docs/naming_japan_checks.md): kana reading, beats, sounds that merge, unintended words, spoken sentences and nicknames, J-PlatPat search lines.
- Naming loop: a shown naming brief with required and forbidden meanings; experiential and descriptive lanes; search and mishearing tests; grouped longlist, side-by-side comparison and a list of checks still open.
- Naming loop: find what else does the job before any name; name the brands it must stand beside; when two ideas do not fit one word, the name carries one and the line under it the other. After GlacierPhonk/naming and Cofoundy brand-skills (both MIT).
- Naming loop: meaning is now the hub, not the fourth node; a one-step gate with fresh readers; sound, shape and culture must add to the meaning.
- Naming loop: a board of real names to pick from before any candidate; joined words no longer the default; only real blockers cut; near misses shown by what broke.
- From 音部大輔『ブランディングの文法』: the strategy sheet (Strategic Syntax Model) comes before Brand Holotype when a goal is given; the strategy skill adds the success-already-happened question, a wider view of resources, a one-sentence drafting shape and what deployment means; Perception Flow adds reasons to buy before barriers.
- Naming loop: seed from any element; all four arrows in one pass; hear-and-write and unprompted-association tests; how each buyer language handles names; gates outside the loop (trademark, language disaster check, internal acceptance); ease and distinctiveness shown openly with a verdict per name.
- Added [Brand Identity Director](./skills/brand-identity-director/SKILL.md): full brand boards as images, run right after naming, one board per passing name with no preset number.
- Naming: where a name's words come from is the first gate on every candidate (the chat language is not a source unless the product belongs to that culture or the person asks), and there is no preset number of names.
- Titles come from a bank of finds (router Section 0T): the bank is collected before any sheet, titles are written from it and ranked, sheets judge but never filter, and no post count or calendar is set unless the person gives one. Replaced text is kept word for word in docs/not_read_by_runs/removed-2026-12-30.md.
- Any product, service or company. Objective: a skill pasted on its own works for any business, not only for the kind it was first written for. Every skill now carries an "Any product, service or company" section: named examples, channels, lists, figures and data sources show what kind of thing is needed and are not complete or preset. [content-kinds](./skills/content-type-optimizer/references/content-kinds.md) now builds content kinds from two questions (which change in perception, from the Perception Flow Model, and where the material comes from) and keeps the earlier list only as a last check for misses; content-type-optimizer, Router v6 Section 0S and both editions of the front door point to it again, which replaces the note in docs/not_read_by_runs that no run points to that file. Hundreds of single lines were added beside closed lists, preset answers, one-business assumptions and pointers that led nowhere. Text was only added. Skill version numbers were not raised. The size baseline was regenerated because the additions make files longer.
- Method only. Objective: a chain run derives its plan from its own research, not from answers written in the skills. [Router](./docs/Marketer_Problem_Spectrum_Chain_Router_v6.md) v6.0.48 Section 0S, content-type-optimizer v1.0.8, monthly-marketing-calendar v0.3.5. Preset text moved word for word to docs/not_read_by_runs/removed-2026-12-29.md.
- Show the sheet. Objective: a chain run shows why it decided what it did. [Router](./docs/Marketer_Problem_Spectrum_Chain_Router_v6.md) v6.0.47 adds Section 0S: each framework sheet is filled and shown before the next stage, with decision, reason and rejected option, and publishing plans are built backwards from successful examples, choose from the whole [list of content kinds](./skills/content-type-optimizer/references/content-kinds.md), and carry a story, series, proof posts and a full first week. [brand-holotype](./skills/brand-holotype/SKILL.md) v1.22.3 and [perception-flow](./skills/perception-flow/SKILL.md) v0.3.6 add a short chat copy of each sheet. [front-door-triage](./skills/front-door-triage/SKILL.md) v0.5.13 and [content-type-optimizer](./skills/content-type-optimizer/SKILL.md) v1.0.7 point to it. No rule text was removed.
- Naming fit loop (docs/naming_fit_loop.md), a library addition run by the three naming skills and the router: the Brand Naming Quadrant (FICC's Strategy Quadrant® applied to naming) with a core tension, four nodes, four gate arrows and four guardrails.
- For each part of the reader's job the run researches what the product changes there, without narrowing the topic range or writing advertising.
- Plans stay wide. Strategy sheets settle who, against what and why, never one topic for everything; the topic map covers the reader's whole world with no preset count; a kept title needs a real finding and every piece is reread by a reader who does not know the business; time and volume limits come only from the person.
- Every framework sheet is delivered as a slide picture. New common template `templates/chat-slide.html` for frameworks without their own; the two chat sheets keep their look when a drawing tool drops the body tag.
- Topics from the reader. Objective: what gets published answers what the reader is stuck on and curious about, not the wording of the request. [Router](./docs/Marketer_Problem_Spectrum_Chain_Router_v6.md) v6.0.48 adds Section 0T (reader first, several sources, wide map, cut by what the reader would open without the business, product last) and, in Section 0S, free routes for missing tools and the use of the business's own assets.

- Framework template design pass. Objective: the sheets and slides follow design standards v1.2.2, with no change to words or structure. [brand-holotype](./skills/brand-holotype/SKILL.md) v1.22.2 (template v1.5) and [perception-flow](./skills/perception-flow/SKILL.md) v0.3.5 (template v1.6) use thin rules in place of heavy boxes and black blocks, and one heavy type level. The files in [slides](./slides), [slide.html](./slide.html) and [lay](./lay) use the standard greys. Fix: in the How Brands Grow PowerPoint files, the chart on slides 3 and 4 had its columns on top of each other; it now runs the full width.

- Run-on rule. Objective: each step works from whatever it is given, even one line, and finishes without stopping for the requester. Every skill with a stop, hold or approval step now carries a "Run from whatever you are given" section under its title that overrides them: it looks up what is missing, runs a missing earlier step itself, lists best guesses as assumed, and asks for approval once, on the finished result. Publishing, sending, spending and irreversible steps still wait for a yes, and the holds in publishing-qa, fact-checking-ja, dispatch-quality-gate, consent-based-outreach, corporate-crisis-communication, moderation-and-crisis and resisting-prompt-injection are unchanged. No rule text was removed or shortened. Each changed skill got a patch version, [Router](./docs/Marketer_Problem_Spectrum_Chain_Router_v6.md) v6.0.46 carries the same rule, and the size baseline was regenerated because the added section makes files longer.
- Router v6.0.45 pins [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.9. Objective: only exact per-post publication approval lines pass to the owner as irreversible decisions; every creative choice still fails. Fix record: at the approval packet check, the classifier blocked a 31-slot publication approval field, and the first fix with broad publication patterns let creative choices through. [front-door-triage](./skills/front-door-triage/SKILL.md) v0.5.11 routes to the same gate.

- Router v6.0.44 pins [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.8 and [note-long-form-article-ja](./skills/note-long-form-article-ja/SKILL.md) v0.8.3. Objective: Note checks fail closed, so a Japanese Note cannot skip the SEO and title checks through a missing platform or an unknown language value, and Japanese output-type names receive the same skills check. Fix record: at the brief dispatch and show stages, any language value other than a few Japanese forms skipped the Japanese Note checks, a missing platform was accepted, and Japanese output-type names did not require `SKILLS_USED`. Hedge check: Objective: public Japanese drafts remove knowledge hedges in either spelling, and only an exact required disclosure is exempt. Fix record: at the pre-publish hedge check, 「わかりません」 passed, and a disclosure line with other text attached could exempt that text. Added 「わかりません」 with the same quotation scoping as 「分かりません」, and limited exemptions to exact disclosure lines.

- [note-long-form-article-ja](./skills/note-long-form-article-ja/SKILL.md) v0.8.2: Objective: public Japanese drafts speak directly to the reader without narrating the limits of the article's own knowledge. Added A7 and `scripts/check_hedge_disclaimers.py` (`HEDGE_DISCLAIMER_FOUND`), allowing required advertising, associate and review-copy disclosure lines. Fix record: at the drafting and pre-publish check stage, public drafts retained hedge lines about the article's own knowledge because the zero-disclaimer pass did not detect those phrases. Router v6.0.43 pins v0.8.2 in current routes.

- Rule preservation check: Objective: catch lost rule text without flagging version pins that moved. Fix record: at the router pin update stage, a third pin-only bump was flagged as a lost rule, in front-door-triage Field 8 (dispatch-quality-gate v2.5.6 to v2.5.7). The checker now accepts a removed line when an added line in the same file is identical after normalizing semantic version tokens; any other text difference is checked as before. Recorded the Field 8 change as a mapped disposition and added tests.

- Router v6.0.43 pins [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.7. Objective: a content brief records which skills shaped it, and Japanese Note articles do not skip the SEO and title gates. The gate adds `SKILLS_USED_MISSING`, `SEO_LOCK_MISSING` and `TITLE_GATE_MISSING`. [front-door-triage](./skills/front-door-triage/SKILL.md) v0.5.10 routes to the same gate.

- Router v6.0.42: Objective: current routes send work to the current skill versions. Updated the active router and C6 pins for output-quality-reader-simulator-ja to v1.1.2 and research-skills-before-iterating-output to v1.2.2, and the reported current pins for copywriting-craft-ja to v1.0.2 and delegation-contract-enforcer to v1.2.1; historical changelog entries and records of earlier checks keep their original versions.

- Router v6.0.41 pins [delete-and-rebuild-rule](./skills/delete-and-rebuild-rule/SKILL.md) v1.0.1, which adds Step 0b to name the Gulf before fixing, and moves 13 current delete-and-rebuild-rule pins from v1.0.0 to v1.0.1. [research-skills-before-iterating-output](./skills/research-skills-before-iterating-output/SKILL.md) v1.2.1 adds step 2a, reading up to 10 recent real outputs during a due refresh. [output-quality-reader-simulator-ja](./skills/output-quality-reader-simulator-ja/SKILL.md) v1.1.1 adds a diagnostic binary failure note that does not change scores. [perception-flow](./skills/perception-flow/SKILL.md) v0.3.3 requires `record.maker` on a panel override so the reviewer-is-maker check can run, and current router pins name perception-flow v0.3.3.

- Router v6.0.40 pins [perception-flow](./skills/perception-flow/SKILL.md) v0.3.2 and [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.6. Objective: foundation sheets use proportionate reader checks and are completed before their downstream briefs.

- Router v6.0.39 refreshes current skill pins in the router and its addenda. Objective: every chain sends readers to the current skill versions.

- Router v6.0.38 wires seven new branding-grammar skills into Chain 1 and Chain 2, routes Customer Journey Map versus Perception Flow Model selection at C2 Stage 9, and pins [workflow-iteration](./skills/workflow-iteration/SKILL.md) v0.4.5. Current pins for perception-flow v0.3.0, marketing-brief v1.2.0, and dispatch-quality-gate v2.5.5 stay in place. Objective: every strategy, brand-architecture, and Perception Flow Model stage reasons from the latest canonical branding grammar without duplicating existing skills.

- New skills: [strategic-syntax-model](./skills/strategic-syntax-model/SKILL.md), [brand-syntax-model](./skills/brand-syntax-model/SKILL.md), [market-creation-attribute-rank-shift](./skills/market-creation-attribute-rank-shift/SKILL.md), [brand-dynamic-equilibrium-audit](./skills/brand-dynamic-equilibrium-audit/SKILL.md), [satisfaction-and-expectation-design](./skills/satisfaction-and-expectation-design/SKILL.md), [competitive-perception-flow-wargame](./skills/competitive-perception-flow-wargame/SKILL.md), and [perception-flow-three-stage-verification](./skills/perception-flow-three-stage-verification/SKILL.md), each v1.0.0.

- Router v6.0.37 pins [marketing-brief](./skills/marketing-brief/SKILL.md) v1.2.0 and [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.5. marketing-brief v1.2.0 adds the Perception Flow Model transition fields (transition row, before and after perception, Brand Holotype Model personality tone, action standards, client and agency sign-offs, and the no-unbriefed-rework rule), enforced by the checker under the transition contract, and ships `assets/creative-brief-template.md`. Briefs written under 1.1.x still pass when they meet every 1.1 requirement. [stac-objective-setting](./skills/stac-objective-setting/SKILL.md) v1.1.0 and [objective-discovery](./skills/objective-discovery/SKILL.md) v0.1.9 route business and post-launch KPI objectives to SMAC and pre-release creative objectives to STAC.

- Router v6.0.35 pins [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.4. perception-flow v0.2.32 compares control items on normalised text and resolves every selected or locked candidate id. Objective: a control item can never become a winner, selection or lock, whatever it is renamed or re-punctuated to.

- Router v6.0.34 pins [perception-flow](./skills/perception-flow/SKILL.md) v0.2.32 in the router's nine handoffs and in two places in the research gate wiring note. Objective: current routing refers to the current perception-flow rules. Fix record: those pins previously named v0.2.30 and v0.2.19. perception-flow v0.2.32 verifies evidence ids and spans, reads fenced json transitions, and adds control items that calibrate the panel and cannot be selected or locked.

- perception-flow v0.2.32 requires each transition's required_evidence to name the observable cause that produces the to perception, never the literal act or end state in the to text. Objective: when the evidence describes the end state, every candidate reads as a report of that end state, and readers it does not apply to have nothing to react to. Fix record: a final box failed a blind test (best 5/10) because the evidence was the procedure being passed on, every candidate read as a handover report, and solo readers had no one to hand it to. Backstop `REQUIRED_EVIDENCE_RESTATES_TARGET` flags a description whose key verb or noun mirrors the to clause.

- Router v6.0.33 updates the nine current perception-flow pins in the router (the Stage 9 read-aloud handoff and rows PF-RA-01 to PF-RA-08) from v0.2.28 to [perception-flow](./skills/perception-flow/SKILL.md) v0.2.30, the version on main. Objective: the router routes to the current perception-flow rules on main.

- Router v6.0.32 pins [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.3. Objective: when the owner has decided on one design, the show packet proves that decision with a dated owner record, shows exactly one design, and renders exact type by code, while the full-brief and complete-lockup checks still hold. `visual_identity.mode: single_design` waives the stylistic-range check only.

- Router v6.0.31 pins [marketing-brief](./skills/marketing-brief/SKILL.md) v1.1.2 and [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.2. The strategy record value stops at the next field label, a brief with no labelled strategy line fails `UPSTREAM_LOCK_UNVERSIONED`, and a cascade waiver dated after the run date fails `CASCADE_WAIVER_FUTURE_DATED`.

- Router v6.0.30 keeps [marketing-brief](./skills/marketing-brief/SKILL.md) v1.1.1 and [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.1 as the per-piece brief and gate. The strategy lock is compared only with the brief's strategy record line, a cited lock with no comparable version or date fails `UPSTREAM_LOCK_UNVERSIONED`, and `require_cascade: false` holds only with a dated overlay waiver that cites its objective. Briefs written under marketing-brief 1.0.0 will HOLD until reissued, as expected.

- Router v6.0.29 makes [marketing-brief](./skills/marketing-brief/SKILL.md) v1.1.0 the required per-piece brief and gate in every chain that produces or reviews reader-facing work (including C10 written public statements and customer responses, and C2 Stage 9 tagline revalidation), updates the Brief Reconciliation Rule, and adds Section 7.12 handoff contracts to [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.5.0 (default objective cascade, upstream strategy and Perception Flow Model lock verification, `STATUS_MISSING`, and `MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED` exit 3). [front-door-triage](./skills/front-door-triage/SKILL.md) v0.5.3 routes to the same brief.

- New skill: Marketing Brief ([marketing-brief](./skills/marketing-brief/SKILL.md), v1.0.0). An objective-first brief for one piece of creative work, with twelve sections that each state the objective they serve, a template, a checker, tests with a known-bad brief, and evals. [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.2.0 requires reader-facing work to name `marketing_brief.path` and checks the brief's required sections.

- [dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md) v2.0.3 lets a reviewed first piece of a new output type be shown before it becomes the approved example, and requires private skills to be verified before showing.
- Restored the Inputs / Outputs / Failure behaviour sections on the next 20 chain skills. A later progressive-disclosure pull request had been built from the previous main and dropped those sections.
- Split the next 20 largest oversized public skills with progressive disclosure. Each SKILL.md is now within the 20,000-byte budget, and the moved text stays in references/. Skills that are no longer over budget were removed from the size baseline.
- Added an Inputs / Outputs / Failure behaviour section to the next 20 public chain skills, ranked by how often the router documents name them.
- Shortened the 42 descriptions that were over 500 characters, keeping what each skill does and when to use it.
- Added tests for the two sheet render helpers (perception-flow and brand-holotype). They check missing arguments and that an existing picture is not overwritten.
- Added a judging rubric and deterministic checks for all 34 eval cases. CI confirms each case has a rubric, an answer check, and a skill check. No model judged the cases.
- Split the 20 largest oversized public skills with progressive disclosure. Each SKILL.md is now within the 20,000-byte budget, and the moved text stays in references/. Skills that are no longer over budget were removed from the size baseline.
- Added an Inputs / Outputs / Failure behaviour section to the 20 public chain skills named most often by the chain router. Three of those skills were split with progressive disclosure so they stay within the size budget, and headers-thumbnails-social-cards was removed from the size baseline.
- Added tests for the three shared visual helper scripts (token_lint.py, visual_gate.py, template_render.py), including failure and usage-error cases and a real render. CI installs Pillow so the render tests run there.
- Added a top-level version field (1.3.12) to ficc-strategy-quadrant, which kept its version only under metadata.
- Added a "Use when" sentence to the 73 descriptions that did not say when to use the skill. Long descriptions were shortened so they stay within the size budget.
- Router v6.0.23 requires a passing read-aloud record from [perception-flow](./skills/perception-flow/SKILL.md) v0.2.19, at least 8 of 10 target readers for each of the seven stimuli, before any downstream stage uses the Perception Flow ([wiring note](./docs/Chain_Router_v6_0_23_PFM_Read_Aloud_Wiring.md)).
- Fixed 21 skill descriptions whose pointer to a neighbouring skill named the skill itself or an old code ID. Each now names the right neighbouring skill, so the description routes to the intended skill.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.20 locks a fixed reader panel and a judging rubric before stimuli are drafted, requires the maker pretest and the non-maker review to use the same panel and rubric, and makes the read-aloud checker enforce the same panel_id in both records.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.21 states what one stimulus box must do versus the sequence, adds a writing pattern for each skeptic type, and clarifies judging against a hedged next perception. The pass bar stays at least 8 of 10.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.22 says not to use a fix count as the main proof of a stimulus, and to show the discovery the reader made because of the order of asking.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.26 adds a pre-panel gate from the stimulus objective: form, a fresh busy-reader one-read test of at least 8 of 10, plainness, and causation for so/therefore claims. Skeptic shift judgments must cite moves_when.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.25 states the stimulus objective first: a statement that creates the desired perception shift in the reader's mind. The primary test is outcome-based: after one read, the simulated reader moves from the before perception to the after perception and can restate the statement. First-person, inner-state and length checks remain only as a secondary mechanical backstop.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.23 replaces the 8 of 10 reached bar with the preregistered calibration rule: a softened judgment, per-box floors, sequence coverage, and panel schema v2 with moves_when.
- Added a runnable eval harness, scripts/run_evals.py. It builds prompts with and without each skill, runs them against a model when one is configured, and otherwise writes a reviewable transcript. Added eval cases for the 11 of the 20 most-used chain skills that had none, so all 20 now have cases. evals/README.md explains how to run them.
- Progressive disclosure, batch 3: 20 more long skills, the next most often named in the chain documents, now keep a short SKILL.md with their other sections moved word for word into references/. The size baseline was trimmed to the 153 skills still over 20,000 bytes.
- Progressive disclosure, batch 2: 20 more long chain skills, including perception-flow, japanese-note-channel, x-hook-and-post-scorer-ja and the slide and reader review skills, now keep a short SKILL.md with their other sections moved word for word into references/. The size baseline was trimmed to the skills still over 20,000 bytes.
- Progressive disclosure, batch 1: 20 long skills used in the chains now keep a short SKILL.md and move their other sections word for word into references/rules.md, references/background.md and references/HISTORY.md, with a required-reading list in SKILL.md. The pattern is described in docs/progressive-disclosure.md. CI now enforces a 20,000-byte size budget for SKILL.md (scripts/check_skill_size.py); skills already over the budget are listed in scripts/skill_size_baseline.json and cannot grow.
- Router v6.0.19 wires `visual-template-and-token-gate` v1.0.0 into Section 4D and the numbered chains that produce or review programmatic visuals. Template and tokens lock before rendering; first-of-type onboarding registers the template, measures live safe zones, locks STAC criteria, and promotes the first passing piece to the approved exemplar; the 5-field visual manifest runs before the non-maker final check.
- New skill: Dispatch Quality Gate ([dispatch-quality-gate](./skills/dispatch-quality-gate/SKILL.md), v1.0.0). A Layer 0 mechanical gate: every delegation brief and deliverable carries an `aid-run-manifest.yaml`, and `aid_dispatch_gate.py` refuses, with a plain-language list, when a required step is missing. Router v6.0.17 lists it in Section 2.7; `delegation-contract-enforcer` v1.0.1 and `publishing-qa` v0.1.15 reference it.
- New skill: STAC Objective Setting ([stac-objective-setting](./skills/stac-objective-setting/SKILL.md), v1.0.0). It writes a creative output's objective in STAC form (Specific, Testable, Achievable, Consistent), the restatement of SMAC with Measurable replaced by Testable, and derives and locks the scoring rubric from the objective before drafting. Includes a record template, worked examples, a structural validator with tests and fixtures, and behaviour evals.
- Scoring and ledger skills now point to the STAC Objective Record: `cta-achievement-reader-test` v1.0.3, `output-quality-reader-simulator-ja` v1.0.9, `slide-quality-review-simulator-ja` v1.0.6, `copywriting-craft-ja` v1.0.2, `output-score-ledger` v1.0.2, and `research-skills-before-iterating-output` v1.0.1.
- Router v6.0.14 lists `stac-objective-setting` in Section 2.7. `foundation-order-gate` v1.0.1 now names `stac-objective-setting` by slug instead of "planned slug".
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.18 writes each perceptual stimulus as the concrete thing the reader meets and gates it with a ten-persona read-aloud test, at least 8 of 10 per stimulus, with a record checker and tests.
- [perception-flow](./skills/perception-flow/SKILL.md) v0.2.19 adds the stimulus anatomy (visible before state, in-box outcome signal, self-contained referents, cross-industry recognition, shareable thing at later stages) with generic bad and good pairs, and makes the read-aloud checker reject records that are not in the documented free-text format.

## 0.2.0 - 2026-12-27

- Renamed all 356 skill folders, YAML frontmatter `name:` values, and H1 display titles from code IDs (`FW-*`, `MT-*`, `SK-*`, `WF-*`) to self-explanatory framework, author, or task slugs.
- Added YAML frontmatter to the 13 framework skills that lacked it, and preserved every original code in `legacy_id` inside each `SKILL.md` frontmatter.
- Added [LEGACY_ID_MAP.csv](./LEGACY_ID_MAP.csv) at the repository root mapping every legacy code to its new slug and path.
- Updated `README.md`, `THIRD_PARTY_NOTICES.md`, and internal cross-references while keeping existing `slides/` and `lay/` asset paths intact.

## 0.1.7, 26 December 2026

- How Brands Grow ([FW-SC-024](./skills/how-brands-grow/SKILL.md)) now ends its answer with a link that opens the finished slide, filled in with your own answer and ready to save as a picture, in Japanese or English. Everything else in it is unchanged.
- New: the same slides as PowerPoint files, in [Japanese](./slides/how-brands-grow_ja.pptx) and [English](./slides/how-brands-grow_en.pptx). Each file has blank slides to fill in, a made-up example and what to do next.
- `slide.html` can now draw a slide from a small file of its own, in the [lay](./lay) folder. The six slides it drew before look the same.

## 0.1.6, 26 December 2026

- 22 skills are easier to use when you work alone: they ask for less at the start and say what to do when a number is missing. They are [FW-AD-007](./skills/fluent-devices-art-direction/SKILL.md), [FW-BR-017](./skills/brand-personality-dimensions/SKILL.md), [FW-BR-022](./skills/brand-extension-fit/SKILL.md), [FW-CB-010](./skills/gacc-marketing-brief/SKILL.md), [FW-CN-019](./skills/stop-ai-slop-jp/SKILL.md), [FW-CN-029](./skills/clear-useful-essay/SKILL.md), [FW-CPT-001](./skills/system1-creative-pre-test/SKILL.md), [FW-CPT-005](./skills/pact-copy-testing/SKILL.md), [FW-DM-026](./skills/boss-agreement-kit/SKILL.md), [FW-OQA-017](./skills/theory-of-constraints/SKILL.md), [FW-POS-004](./skills/obviously-awesome-positioning/SKILL.md), [FW-PR-013](./skills/hero-hub-help/SKILL.md), [FW-PR-015](./skills/double-diamond/SKILL.md), [FW-SC-001](./skills/ficc-strategy-quadrant/SKILL.md), [FW-SC-002](./skills/playing-to-win/SKILL.md), [FW-SC-005](./skills/porter-tradeoffs/SKILL.md), [FW-SC-014](./skills/reason-to-believe-audit/SKILL.md), [FW-TI-002](./skills/outcome-driven-innovation/SKILL.md), [FW-TI-020](./skills/empathy-map/SKILL.md), [MT-003](./skills/recency-rules/SKILL.md), [MT-004](./skills/objective-discovery/SKILL.md) and [MT-005](./skills/constraint-closest-to-sales/SKILL.md).
- New versions of three skills: the first week on X ([SK-GROWTH-X](./skills/first-week-on-x/SKILL.md), v0.3.4), the first letter on Substack ([SK-GROWTH-SUBSTACK](./skills/first-letter-on-substack/SKILL.md), v0.3.3) and trend and news use ([SK-S13](./skills/trend-and-news-use/SKILL.md), v0.2.2).
- For a few hours on 26 December, 22 of these 25 files had no name and description at the top, so an AI could not load them as skills. If you copied one that day, copy it again.

## 0.1.5, 26 December 2026

- Six skills now end their answer with a link that opens the finished slide, filled in with your own answer and ready to save as a picture. The slides are in Japanese for now. The six are [FW-TI-001](./skills/jobs-to-be-done-demand/SKILL.md), [FW-TI-003](./skills/switch-interview-four-forces/SKILL.md), [FW-TI-004](./skills/category-entry-points/SKILL.md), [FW-SC-008](./skills/blue-ocean-errc/SKILL.md), [FW-OP-005](./skills/pretotyping/SKILL.md) and [FW-MB-006](./skills/jobs-based-competition/SKILL.md). Everything else in them is unchanged.
- The empty table in the category entry points slides (FW-TI-004) explains more clearly which moments to keep.

## 0.1.4, 26 December 2026

No skill has changed.

- New: finished slides for six frameworks, as PowerPoint files in Japanese and English, in the [slides](./slides) folder. Each file has blank slides to fill in, a made-up example and what to do next.
  - Jobs to be done (FW-TI-001): [Japanese](./slides/jobs-to-be-done_ja.pptx), [English](./slides/jobs-to-be-done_en.pptx)
  - Switch interview and four forces (FW-TI-003): [Japanese](./slides/switch-interview_ja.pptx), [English](./slides/switch-interview_en.pptx)
  - Category entry points (FW-TI-004): [Japanese](./slides/category-entry-points_ja.pptx), [English](./slides/category-entry-points_en.pptx)
  - ERRC grid (FW-SC-008): [Japanese](./slides/errc-grid_ja.pptx), [English](./slides/errc-grid_en.pptx)
  - Pretotyping (FW-OP-005): [Japanese](./slides/pretotyping_ja.pptx), [English](./slides/pretotyping_en.pptx)
  - Jobs-based competition (FW-MB-006): [Japanese](./slides/jobs-competition_ja.pptx), [English](./slides/jobs-competition_en.pptx)
- `slide.html` now draws these same slides, in Japanese, from the words in its link.

## 0.1.3, 25 December 2026

No skill has changed.

- The README links the English edition of the front door skill.

## 0.1.2, 25 December 2026

No skill has changed.

- The front door skill has a new name. Its address is the same. The README and the fault form use the new name.
- The README now speaks to people with a product, a service, an app or a company as well as to shops.

## 0.1.1, 25 December 2026

No skill has changed.

- New: the notices for three skills that contain text from other people's work (FW-CN-009, FW-CN-010 and FW-CN-016), in one [file](./THIRD_PARTY_NOTICES.md) and in the folder of each skill.

## 0.1.0, 25 December 2026

The first version with a number. The skills are the same as on 24 December.

- The README now leads to the front door skill, on its own page. The old pointer led to a folder that does not exist.
- New: this list of changes, and a form for reporting a fault.

## Before version numbers

- 24 December 2026: FW-OP-012 (inclusive design) updated to version 0.1.3, with twelve new examples written by the library maintainers.
- 24 December 2026: a name and a short description added at the top of 352 skills, so that an AI app can tell what each one is for.
- 24 December 2026: wording tidied in the skill files.
- 23 December 2026: 355 skills in the library.
