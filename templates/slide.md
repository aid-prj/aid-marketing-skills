# One horizontal slide for each output

Every step's output is also delivered as a horizontal 16:9 slide, so it can be read, shown and passed on without the chat around it. A skill that has its own locked sheet keeps that sheet. For every other output, the skill's `template/slide.json` says which layout to use and what goes where.

1. Copy the skill's `template/slide.json`, fill it from this run's output only, and drop the `_fill` note or leave it (keys that start with `_` aren't drawn).
2. Draw it: `python3 scripts/render_slide.py slide.json slide.png`. It saves 2560 x 1440. Open the picture and read every part.
3. A skill with no `template/slide.json` uses the layout that fits its output: `statement` (one sentence and the boxes under it), `boxes` (named parts), `table` (rows to compare), `flow` (steps in order) or `map` (two axes).

## Rules

- **One language per slide.** The language of the work. Brand names and credits stay as they are.
- **Read at first sight.** The title is what was decided, in one sentence, not the name of the framework. Short plain lines. When the drawing says it is too full, shorten the words or split the output over two slides. Never make the print smaller.
- **Finished words only.** No placeholders. An estimate or an untested point that changes how far the slide can be trusted is said in plain words, once.
- **The method's own names and credit.** Keep the framework's box names and order, and put who made it in `credit`.
- **The look comes from the run.** Give a `theme` with a `reason`, as [theme.md](theme.md) sets out. Without one the slide is grey.

## The data

| Key | For |
| --- | --- |
| `lang` | `ja` or `en` |
| `layout` | `statement`, `boxes`, `table`, `flow`, `map` |
| `kind`, `title`, `brand`, `date` | every slide |
| `statement` | the one sentence of a `statement` slide |
| `boxes` | up to eight pairs of name and text; optional beside `statement` and `map` |
| `table` | `head` (two to six columns) and `rows` |
| `steps` | two to eight pairs of name and text |
| `map` | `x` and `y`, each with `low` and `high`; `points`, each with `name`, `x` and `y` from 0 to 10, and `role` (`other`, `now`, `aim`) |
| `takeaway`, `credit` | optional |
| `theme` | optional `bg`, `ink`, `accent`, `reason` |

Where Python or a font for the language is missing, lay the same parts out in the same order in whatever can draw a 16:9 picture, and check it the same way.
