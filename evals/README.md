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
