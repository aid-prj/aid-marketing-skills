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

`skills/skill-release-checklist/SKILL.md` explains the full bar and why each check matters.

## Keeping published URLs readable

Use `skills-index.json` for discovery and check the current path with `python3 scripts/sync_skill_paths.py --lookup NAME_OR_CODE`. Work in the current folder under `skills/` or `evals/`. Keep prior names and identifiers searchable. Add each new canonical skill to the index with its own name in both name fields and a list of legacy IDs, empty when none exist.

Stage new source files before running `python3 scripts/sync_skill_paths.py --write`. This updates the directory and the compatibility copies from the canonical sources, including relative assets and evaluation cases. Inspect and stage those changes too. Run `python3 scripts/sync_skill_paths.py` to check the copies. If a source has gone missing, the checker reports it and leaves the published copies in place.

For a paired front-door update, merge the library first. For a rollback, restore the front door first and then the library. Keep both branches under review until separately approved.
