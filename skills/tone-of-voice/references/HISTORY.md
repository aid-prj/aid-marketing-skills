# History

## 1.4.0 (2027-01-01)

The owner went one step further: no brand should sound irresponsible or have any negative trait. 1.3.0 had a floor for responsibility only, and a personality with a fault in it could still be written as given.

- Section 2: no personality may hold a fault. What a reader would hold against a person is replaced by the strength that was meant, before any line is written, and the owner is told.
- Section 4: the edge never lands on the reader; the X of a contrast is never a fault, not even a proud one.
- Section 7: the customer says in one word what sort of person is speaking.
- The same floor stands in the library's shared document, the brand sheet's personality test and the wording pass.

**What was tried,** with new AI readers, on two made-up brands whose sheets ask for trouble: a skincare shop as "the brutally honest friend who doesn't care what you think" (English) and a bathhouse as a foul-mouthed stubborn old man who says "leave if you don't like it" (Japanese). Both faults were named, replaced and reported. A blind reader gave every line of both a good word, said "yes, I'd take it badly" to none, and still found a clear edge in both. Small gaps stayed: a fault owned up to, without a word on what the people it reached do today.

**What wasn't tried:** real owners and customers, a smaller AI.

## 1.3.0 (2027-01-01)

An owner turned down a page because its phrase and a sample line sounded irresponsible: they offered help and then left the decision with the reader. The owner's remark on it: shouldn't the personality and the voice set such standards?

**How it got through.** The brand sheet said "the user decides", and the writer said that to the user. The personality was used only for how the brand sounds. No step asked what this person does when somebody counts on them, and every check looked at something else: grammar, the personality, politeness, rivals. One reader did say that a line "feels a bit like being let go", but they had been asked about politeness, so the remark was filed as small.

- New in section 2: **conduct,** worked out from the personality before any line is written, over one floor for every brand: the speaker keeps their own part.
- Section 4: every line shows the conduct; say it whole, then shorten; what stays when it can't all fit.
- Section 7: a reader who is asked openly whether this person at their best would say the line, and how it could be taken badly. Remarks outside a reader's question are carried over.
- The second slide has a row for it ("Stands behind", 「引き受けること」). Data made for 1.2.0 needs the field `stands_by`.
- The same rule and check stand in the library's shared document and in the wording pass, for every other skill that writes lines.

**What was tried,** with new AI readers, on three made-up brands that have nothing in common: a bookkeeping help (Japanese), a cheeky bike hire (English), a quiet vet (Spanish). *The check:* three pages with ten bad lines planted. The 1.2.0 steps caught seven and passed all three phrases that stepped back. The new ones caught all ten and failed no good line. A blind reader given the page that was turned down put its phrase first among the lines they'd take badly. *The writing:* in the first try the new steps did little better than the old, because short boxes cut the apology and the next step. After "what stays" was added, a blind reader preferred the new lines for all three brands; lines this person wouldn't say went from six to two, lines really taken badly from four to two. The two left would have gone to the reader of section 7, which these runs skipped.

**What wasn't tried:** real owners and customers, a smaller AI, a whole run with every reader, regulated trades.

## 1.2.0 (2027-01-01)

A page whose personality was "a colleague" came out in the plain, familiar speech colleagues use with each other, and the owner turned it down as too casual. A reader had already called one line "a little familiar", and that had been taken as a pass. The cause: the step never decided how polite a brand is, so the tone was taken from the metaphor.

- "How polite" is now a decision of its own in section 4, with a ground in the reader and the trade, made before a line is written. In doubt the more polite step.
- A third reader takes the customer's place and marks each line as too casual, right or too stiff. A small mark is a finding.
- Politeness may not be the contrast that carries the rival test: a rule about endings stops rivals' lines without saying anything about the brand.
- The second slide and the voice file have a place for it.

**What was tried,** with new AI readers, on that same page: moved one step up, to spoken polite Japanese. *First round:* the customer reader marked five of six lines right and the apology slightly too casual; one of four rival lines got through, because the old contrast had only been about endings. *Second round,* after the apology and two contrasts were redone: all six lines right, "would trust it with preparatory work", four of four rival lines failed, and three of them for what they say and not for how they end. Both times a reader picked the brand's personality out of five from the lines alone. The apology still reads as anybody's.

**What wasn't tried:** this step in English, a brand that rightly speaks plainly to strangers, a smaller AI, real customers.

## 1.1.0 (2027-01-01)

An owner looked at the Japanese sample page and found it very hard to read: the font, the layout and the grammar. They asked whether the clean-up skill had been used (no sign of it), whether the writing showed the brand's personality as well as its voice (the page left the personality out), and for a horizontal slide.

- The page is now a horizontal slide, 16:9, with the brand's personality beside the voice phrase. The five boxes meant only for writers (the two edges, the rules, the pieces, the rival test, what's open) moved to a second slide behind it.
- The tool needs a real text face with a real bold, sets large type, breaks lines only where the writer does, and refuses a slide that is too full. It names the rows to cut.
- New section 7: the clean-up skill on every line, reading aloud, a stranger who marks each odd line, and a second stranger who describes the writer from our lines alone.
- A "never" has to be something that can be judged inside one line.

**What was tried,** with new AI readers and the three made-up businesses. *A:* the reader picked the brand's personality out of five from the lines alone, in two rounds; four real rival lines each broke a rule and none of ours did; the last proofreader left one line to mend on the slide. *C:* the personality was picked; three of three rival lines failed, though one contrast decided nothing. *B:* the reader picked the wrong person. After the lines were redone, the right one was picked by a small margin and four of four rival lines failed, but one line still read as a company notice with a kind phrase in front. So a regulated business needs more rounds than one.

**What wasn't tried:** the same list as for 1.0.0, below.

## 1.0.1 (2027-01-01)

- One language for the whole piece of work: page, samples, pictures and voice file. An owner whose brand works in Japanese had been shown a sample in English.
- The drawn page no longer leaves one or two characters alone on the last line of a box.

## 1.0.0 (2027-01-01)

First version in this library. The skill was built on 25 December 2026 as one file and kept outside the library. Its text is all here, sorted into files by job: part 1 is `set-the-voice.md`, part 2 `write-a-text.md`, part 3 `test-and-mend.md`, then the shelf and the thirty tips. Nothing was dropped; headings, links and a few joining words changed.

**Added now:**

- the one-page brand voice (`voice-page.md`) and the tool that draws it (`template/render_page.py`)
- the start from the strategy: reader, positioning, benefit and personality come in as decided
- three contrasts, and a voice phrase of two to five words with its two edges. This form follows the brand architect specification in this library, which draws on Chris Do
- the test with rivals' real lines, and what to redo for each result
- the way for an owner who doesn't want to pick: about three finished voices to choose from
- the library's "Run from whatever you are given" and "Any product, service or company" sections

**What was tried**

*25 December 2026, texts:* three voices, twelve texts, AI readers who knew nothing of the work: every text was matched to its voice. A weak text put in on purpose was caught three times out of three. Story posts written by an AI from bare facts came out fourth to sixth among six or seven, behind the real ones, and were called too neat.

*1 January 2027, the page:* three made-up businesses, each run by a separate AI from the files alone, with real rivals and real pieces from the web:

| | Sells | Buyer | Rules | Voice phrase it reached |
|---|---|---|---|---|
| A | repair of compressed-air leaks | a maintenance lead in a factory | open business | 先に動く、できない所も短く言う |
| B | pet insurance app | a cat owner on the evening after the vet | regulated | となりで、保険が出ない話もする |
| C | cleaning concentrate | a tenant before handing back the keys | product labels | Leave it, I tried |

The three pages differ in phrase, contrasts and in what the brand notices.

- *First rival test:* readers were asked which lines were the brand's. They sorted all eighteen correctly, but in A and B two of the three rival lines broke no contrast: the readers went by which lines sounded alike. A deliberately empty page ("kind, clear, sincere") got its lines sorted correctly too, while it stopped only one of three. So the question was changed to "which words of the page does this line break?", and pages A and B were redone.
- *Second rival test,* with that question. A and B: new lines, and real lines from other companies in the trade. C: its first page and lines. None of the nine rival lines passed, and none of our nine broke a contrast. One new AI reader each.
- *What was mended after the runs:* room per box, what to do with a promise the facts deny, the personality isn't a biography, harder rival lines, a contrast about how sentences sound, wording that nobody has to read twice, the order of mending, the voice file changes with the page.

**What wasn't tried:** a real owner choosing, real customers reading, a smaller AI doing the page, the page in a language other than Japanese or English, texts written from the new page over several weeks.
