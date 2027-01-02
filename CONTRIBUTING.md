# Contributing

Thank you for improving this library. This page explains how a skill is laid out, which checks to run, and how versions work.

## Skill layout

Each skill lives in its own folder:

    skills/<skill-name>/SKILL.md

The file starts with YAML frontmatter:

    ---
    name: skill-name
    version: "1.0.0"
    description: "What the skill does. Use when ..."
    ---

Rules that come from the Agent Skills specification (https://agentskills.io/specification):

- `name` is required, 1 to 64 characters, lowercase letters, digits and single hyphens, and equal to the folder name.
- `description` is required, non-empty, at most 1024 characters, and says what the skill does and when to use it.
- Keep `SKILL.md` under 500 lines. Put long reference material, templates and history in separate files and link to them.

Quote a description that contains a colon followed by a space, so that YAML readers do not fail on it.

## Run-on rule

A skill must run from whatever it is given, even one line. Do not add a stop that waits for the requester: missing inputs are looked up, then guessed and listed as assumed. Only publishing, sending, spending, things that cannot be undone, and the safety holds named in the rule wait for a yes. A new skill that has any stop, hold or approval step carries the "Run from whatever you are given" section right under its title; copy it from any skill.

## Any-business rule

A skill holds method only and must work for any product, service or company its name does not rule out. Do not write in a preset answer, mix, count, channel or audience: say what to find out, and let the framework's own fields decide what is researched. A list treated as complete names its axis or its source, with no overlaps and no gaps; otherwise call it a set of examples. Before opening a pull request, run a changed skill on at least three businesses that differ in what is sold, who buys and how it is regulated, and check that the answers differ for reasons found in the run.

## When you replace a rule

Add the old wording to `docs/replaced-rules.json` and run `python3 scripts/check_replaced_rules.py`. It fails while any other page still says it. Keep the old lines in `docs/not_read_by_runs/`.

## Checks to run before opening a pull request

    python3 -m unittest discover -s tests -v
    python3 scripts/validate_skills.py . --legacy-ids --baseline scripts/validate_skills_baseline.json

The validator checks frontmatter, relative links, references to other skills, and secret-like strings. Findings already present on main are listed in `scripts/validate_skills_baseline.json`. The check fails only on new errors, so existing debt does not block unrelated work. When you fix a known finding, remove it from the baseline in the same pull request. Do not add new findings to the baseline without saying why in the pull request.

The same checks run automatically on every pull request.

## Versions

- Give each skill a version in the form MAJOR.MINOR.PATCH, and bump it when the skill's behaviour changes.
- If the version is also written in the body of the skill, keep it the same as the frontmatter.
- Record library-wide changes in `CHANGELOG.md`.

## Quality bar

`skills/skill-engineering-quality-bar/SKILL.md` explains the full bar and why each check matters.
