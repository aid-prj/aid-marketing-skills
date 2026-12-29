# Progressive disclosure for long skills

A skill shares the context window with the user's request and data. A long SKILL.md costs attention, and some runtimes re-attach a skill truncated after a context compaction, so the end of a long skill can silently disappear. The review threshold used here is 20,000 bytes.

## Pattern

- SKILL.md keeps the frontmatter, the title, the required inputs and the stop rule, the procedure, the handoff, and the mandatory output rules when they fit under 19,000 bytes.
- Everything else moves word for word, in its original order, into at most three files beside the skill:
  - references/rules.md: rules, gates, checks, exclusions and overrides. Read before producing the output, and again before finishing.
  - references/background.md: source pins, evidence labels, profiles and worked examples. Read when needed.
  - references/HISTORY.md: changelogs and version notes. Read only to see what changed.
- SKILL.md ends with a section "Required reading (part of this skill)". It names each file, says when to read it, and lists the section titles inside it. It tells the agent to stop and say so if a file cannot be read, rather than continue without it.
- Relative links inside moved text are rewritten with ../ so they still resolve from references/.
- References stay one level deep.

## Checks

- scripts/split_progressive.py applies the pattern: python3 scripts/split_progressive.py . <skill> ...
- scripts/check_skill_size.py enforces the budget in CI. Skills already over 20,000 bytes are listed in scripts/skill_size_baseline.json with their current size as a ceiling. A skill that is not listed cannot exceed 20,000 bytes, and a listed skill cannot grow. When a listed skill is brought under the budget, remove it from the baseline.
