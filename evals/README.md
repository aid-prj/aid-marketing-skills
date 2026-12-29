# Eval cases

Each skill that has eval cases gets one file: `evals/<skill>/cases.yaml`, where `<skill>` is the skill's folder name under `skills/`.

The file uses a small, plain subset of YAML so the repository validator can read it with the Python standard library alone.

```yaml
skill: <skill folder name>
skill_version: "1.0.0"
cases:
  <case-id>:
    prompt: "A realistic request, written the way a user would write it."
    pass:
      - "Something the output must do to pass."
    fail:
      - "Something that makes the output fail."
    with_vs_without_skill: "What the skill should add compared with the same prompt given with no skill."
```

Rules:

- `skill` must equal the folder name under `evals/` and name an existing skill.
- `cases` must hold at least one case.
- Every case needs a non-empty `prompt`, at least one `pass` item, at least one `fail` item, and a non-empty `with_vs_without_skill` note.
- Quote any text that contains `: ` (a colon followed by a space).
- Cases are judged by a person or a reviewing agent. A pass means every `pass` item is true and no `fail` item is true.

Run the check: `python3 scripts/validate_skills.py . --evals`.

## Cases written before the run-on rule

Some cases expect a skill to stop with `HOLD`, or to ask for a missing input first. Since the run-on rule (2026-12-29), judge those this way: the skill delivers the full output from what it was given, lists what it assumed, and presents nothing invented as fact. Cases about publishing, sending, spending, consent, safety or refusing to invent evidence are judged as written.

## Running the cases

`python3 scripts/run_evals.py .` writes a reviewable transcript to `eval-runs/<time>/`. For every case it writes two prompts: one with the skill loaded (SKILL.md plus every file in its references/ folder) and one without it. The transcript lists each case's pass and fail items with checkboxes for the reviewer.

To have a model answer the prompts, add one of:

- `--model-cmd "CMD"`: CMD is run once per prompt, receives the prompt on standard input, and its output is recorded as the answer.
- `--api openai` or `--api anthropic`: calls that service. Set `EVAL_API_KEY` and `EVAL_MODEL`, and optionally `EVAL_API_BASE`.

Use `--skill NAME` to run one skill and `--out DIR` to choose the output folder. A reviewer marks each case pass only when every pass item is true and no fail item is true, and compares the answer with the skill against the answer without it.

`eval-runs/` is generated output and is not committed.

## Rubrics and deterministic checks

Each eval folder also has `assertions.json`. It copies the pass and fail items as a judging rubric, and adds string checks a script can run.

`python3 scripts/check_eval_assertions.py .` confirms every case has a rubric, an answer check, and a skill check, and that the skill text still contains the behaviour the case expects.

`python3 scripts/check_eval_assertions.py . --answers DIR` also screens saved answers named `<skill>__<case>__with_skill.answer.md`.

These checks do not replace a reviewer or a model judgment. A string match can pass an answer that is still wrong, and it can fail an answer that says the right thing in other words. No model judgment has been recorded for these cases.
