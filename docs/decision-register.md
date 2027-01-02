# When something earlier changes

Work is built in steps, and later steps are made from earlier decisions. When an earlier decision, a rule or an approved file changes, everything made from it is out of date, whether or not it looks it. This page says how that is recorded and checked, so that nobody has to remember what depends on what.

It applies to every chain, every plan and any work that reuses something decided before. It replaces asking which later pieces to update: they are all redone, from the top down. The person is asked only for a yes on a redone line or piece they had approved, and for a choice their own step already asks for (such as picking real examples).

## The four moves

Run these from the project's folder. The program is [scripts/decision_register.py](../scripts/decision_register.py) and the register is `decision-register.json` beside the project's files.

1. **Something is decided.** Record it the moment it is agreed or drafted.
   `python3 scripts/decision_register.py set target "Office managers at firms of 20 to 50" --quote "yes, them"`
   A new decision, made after other things, also says which of the earlier items it changes: `--touches journey,price` names them and marks them out of date, and `--touches none` says it changes none (it is still counted as made from them; narrow that with `--uses target,price`). A decision every file follows (the look, a template, a ban on a format) takes `--all-files` instead.
2. **Something is made.** Record the file, the skill and the record of that run.
   `python3 scripts/decision_register.py made journey journey.pptx --skill perception-flow --record run.json`
   A picture or PDF also takes `--words "the words it shows"`, or `--words none`. Without `--uses`, a piece counts as made from everything recorded before it. The smallest run record is `{"events": [{"skill": "perception-flow", "status": "run", "found": "what this run found, in a sentence"}]}`; a skill with a "Skills this step runs" table needs the full record of [the step check](../scripts/check_step_record.py).
3. **Something changes.** Use `set` again with the new value. The program prints every piece that is now out of date, in the order to redo it, and `NEXT:` names the first one. If a short part of the old wording could survive in copies (a number, a name), add `--old "10 trials"`.
4. **Redo, top down.** For each item in that order, run its skill again from its own first step, with its own record, and `made` it. The old record and a hand edit are both refused. If an item is truly still right, say why, for that item alone: `holds benefit --because "..."`. A word that only the old value used (such as "office" after the target moves to parents) stops both `made` and `holds` until it is gone, or named as still right with `--keeps office`. Then ask for the yes on each redone item that had one, and record it in their words: `approve journey --quote "yes"`. `status` lists those still waiting.

`status` shows what is still out of date, and `check journey message` says whether those may be shown. The register refuses to record anything on top of an out-of-date item, so the order cannot be skipped.

## Before showing

[The check before showing](../scripts/check_before_show.py) takes the register in its record: `"register": {"file": "decision-register.json", "entries": ["journey"]}`. It fails when a shown entry is out of date, was edited after it was recorded, or when any shown text still carries replaced wording. Where nothing shown comes from an earlier decision, write `{"none": "why"}`; that is refused while a register lies beside the work.

A chain's run record ([the step check](../scripts/check_step_record.py) with `--chain`) does the same for steps: a new result on a step that later steps were built from, or a `{"step": "change", "name": ..., "quote": ...}` event, reopens those steps, and the record fails until each is run again or recorded `holds` with why.

## Without code

Keep a table in the progress log with one row for each decision and each piece: its name, its current words or file, what it was made from, and its date. When a row changes, go down the table: every later row made from it is marked out of date, is redone in order with its own skill, and is not shown until then. A row whose sources you did not write down counts as made from every row above it.

## A replaced rule in this library

The same holds for the skills. When a rule is replaced, add its old wording to [replaced-rules.json](replaced-rules.json) and run `python3 scripts/check_replaced_rules.py`: it fails while any skill or shared page still says it, including copies nobody remembered. Keep the old lines in `docs/not_read_by_runs/`.

## Its limit

The program compares what was recorded. It cannot tell whether a redo was done well, whether a picture's words were typed in truthfully, or find a changed decision that nobody recorded. Wording that means the same in other words is caught only through what a piece was made from.
