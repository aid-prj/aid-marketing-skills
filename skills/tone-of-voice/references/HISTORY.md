# History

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
