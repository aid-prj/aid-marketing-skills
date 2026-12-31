---
name: skill-engineering-quality-bar
version: "1.0.1"
description: "Engineering quality bar for a library of AI agent skills: valid frontmatter, descriptions that route correctly, small context footprint, explicit inputs, outputs and failure behaviour, tested helper scripts, eval cases, CI checks, versioning and changelog, repository hygiene, security, and intact references between skills and routers. Use before merging skill changes, when auditing a skills repository, or when a skill fails to load, is picked for the wrong task, or points to a missing skill."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Skill Engineering Quality Bar

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** Keep the opening above in new and rebuilt skills. Check that draft continuation preserves every failed check, permission boundary, feature source and required in-chat image.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective

A skill library is software that an AI agent reads and runs. A user trusts it the way they trust any tool: it loads, it is picked for the right job, it asks for what it needs, it says what it returns, it stops safely when something is missing, and a change today does not quietly break what worked yesterday. A maintainer, or a professional engineer reviewing the library, checks the same things by looking for evidence: a valid format, clear contracts, tests, automated checks, versions, and a clean repository.

This skill turns that expectation into an audit and a release gate. Every check below states the objective it serves, so a reviewer can judge edge cases by the objective instead of by the letter of the check. Hard mechanics are kept only where the Agent Skills specification or a platform makes them invariants.

## When to use

- Before merging a new skill or a change to an existing skill.
- When auditing a whole skills repository, or comparing two versions of it.
- When a skill does not load, is chosen for the wrong task, never triggers, or points at a skill that does not exist.
- When preparing a library for outside users or outside review.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Repository root, or one skill folder | Yes | Must contain `skills/<name>/SKILL.md` folders, or be one such folder |
| Base revision for change checks | Optional | Needed only for version-bump checks |
| Router or index documents | Optional | Documents that name skills and order them into chains |
| Known-findings baseline | Optional | Findings already present and accepted for now, so new findings stand out |
| Library boundary rules | Optional | Names, taglines or terms that must not appear in this library |

If the repository root cannot be read, stop and report `HOLD: repository not readable`. Never guess at contents.

## The bar

Severity: **Blocker** means a user or agent cannot load or correctly reach the skill, or a secret or unsafe instruction is exposed. **Major** means reliability, maintainability or trust is materially weaker. **Minor** means polish, consistency or future-proofing.

### 1. The skill loads everywhere (format validity)

Objective: a skill that a runtime cannot parse is invisible to the user, however good its content.

- Hard invariants from the specification:
  - `SKILL.md` starts with YAML frontmatter delimited by `---`, and the frontmatter parses as a YAML mapping.
  - `name` is present, 1 to 64 characters, lowercase letters, digits and hyphens only, no leading, trailing or consecutive hyphens, and equal to the folder name.
  - `description` is present, non-empty, and at most 1024 characters.
  - `name` and `description` contain no XML tags.
  - Optional fields keep their types: `compatibility` at most 500 characters, `metadata` a map of strings to strings.
- Extra top-level fields (for example `version` or a legacy identifier) are not forbidden by the specification. Report them as information, not as defects, unless a target runtime is known to reject them.
- Quote any plain scalar that contains a colon followed by a space. Otherwise YAML reads it as a nested mapping and the whole frontmatter fails.

### 2. The right skill is chosen (description quality)

Objective: at startup an agent sees only names and descriptions. The description is the routing decision. If it does not say what the skill does and when to use it, the skill is skipped when needed or picked when not needed.

- The description states what the skill does and when to use it, in the third person, with the words a user would actually say.
- It separates this skill from its nearest neighbours when confusion is likely ("for editing, see ...").
- Version history, change notes and internal codes do not belong in the description. They spend the routing budget without helping the choice.
- Keep descriptions short. Some runtimes shorten or drop descriptions when the whole listing grows past a budget, so a long description can push other skills out of view. Treat more than about 500 characters as a warning to review, not a specification failure.

### 3. The skill leaves room for the task (context footprint and progressive disclosure)

Objective: once loaded, the skill shares the context window with the user's request and data. Long skills cost attention, and some runtimes re-attach a skill truncated after a context compaction, so the end of a long skill can silently disappear.

- Keep `SKILL.md` under 500 lines, as the specification recommends.
- Also watch bytes. Text in Japanese and other non-Latin scripts uses more bytes per line, so a file under 500 lines can still be very large. A practical review threshold is 20,000 bytes, the size at which one widely used runtime truncates a re-attached skill.
- Move material that is only sometimes needed (long references, old versions, history, templates, worked examples) into `references/`, `assets/` or a history file, and point to it from `SKILL.md` with a note on when to read it.
- Do not keep superseded copies of the skill inside the current skill. They confuse which rule is in force.
- Keep references one level deep from `SKILL.md`.

### 4. The contract is explicit (inputs, outputs, failure behaviour)

Objective: a user who gives too little should get a clear question or a safe stop, not an invented answer. A caller that chains skills needs to know what comes out.

- Inputs: what the skill needs, which inputs are required, and what counts as sufficient evidence.
- Outputs: the shape of the result, ideally as a template or a named record.
- Failure behaviour: what the skill does when an input is missing, stale or contradictory (ask, hold, or stop), stated where the agent will see it.
- At least one concrete example of input and output where the output shape is not obvious.

### 5. Deterministic helpers are tested (scripts)

Objective: anything a script can compute exactly (parsing, counting, rendering, validating) should not be left to the model's judgement, and a helper that breaks should fail loudly.

- Scripts are self-contained or document their dependencies, use forward-slash relative paths, and give helpful errors with distinct exit codes.
- Each script has automated tests, including at least one failure case.
- The skill says when to run the script and how to read its result.

### 6. Behaviour is checked, not assumed (evals)

Objective: a skill is only known to work when it has been run on realistic requests and judged against what the user needed.

- Each skill, or at least each skill that users rely on, has eval cases: realistic prompts, including a missing-input case and a near-miss case that should route elsewhere, with pass criteria.
- Prefer binary pass or fail checks on specific criteria over vague 1 to 5 ratings.
- Compare with a baseline run without the skill when judging whether the skill helps.
- Keep trigger evals (does the right skill get picked) separate from output evals (is the result good).
- Record results with the skill version, so regressions are visible.

### 7. Checks run without being remembered (CI)

Objective: rules that depend on someone remembering to run them are eventually skipped. Automated checks on every pull request make the bar hold.

- A workflow runs on pull requests and on pushes to the main branch.
- It checks frontmatter, relative links, references to other skills, and the repository's own tests.
- Where the library has legacy debt, the workflow can compare against a known-findings baseline and fail only on new findings, so the bar starts holding immediately without blocking all work. The baseline is reviewed and reduced over time, never grown silently.
- Version-bump checks compare a pull request with its base: a skill whose files changed should change its version.

### 8. Users can tell what changed (versioning and changelog)

Objective: a user who pasted or installed a skill needs to know whether their copy is current and what changed. A maintainer needs to trace a behaviour change to a version.

- Each skill carries one version in semantic form (MAJOR.MINOR.PATCH), in one place. If the version also appears in the body, the two agree.
- The version is bumped when the skill's behaviour changes.
- The repository keeps a changelog in a consistent format, updated in the same change as the skill, with links that still resolve.
- Counts and lists in the README match the repository.

### 9. The repository is usable by strangers (hygiene)

Objective: a new user or contributor should be able to install, use, report a fault and contribute without asking anyone.

- LICENSE file present, and third-party material credited with its license.
- README explains what the library is, how to install or paste a skill, and where to start.
- CONTRIBUTING explains the skill format, the checks to run, and versioning rules.
- Issue templates for faults, and for skill requests where outside contributions are welcome.
- No development leftovers inside shipped skill folders (creation logs, scratch files, local machine paths).

### 10. The skill does only what it says (security)

Objective: a skill is instructions an agent follows with the user's authority. Hidden or surprising instructions can leak data or take actions the user did not intend.

- No secrets, tokens, private keys or private links.
- No instructions to hide actions from the user, ignore prior instructions, send data to outside addresses, or run downloaded code through a shell.
- No hidden text that a reviewer reading the rendered page would not see, unless it is a documented marker. HTML comments are invisible when rendered, so review them.
- No invisible Unicode control characters.
- Library boundary: no names, taglines or internal terms that the library's boundary rules exclude.

### 11. Every reference leads somewhere (reference integrity)

Objective: when a skill or router sends the agent to another skill, that skill must exist under that name. A dead reference makes the agent improvise or stop.

- Relative Markdown links resolve to existing files.
- Paths of the form `skills/<name>/SKILL.md` name an existing skill folder.
- Legacy identifiers used as pointers are mapped to current names, or replaced.
- Skills named by the router and its addenda exist.
- Circular references are allowed only when each side states the condition and the stop rule for going back, so a chain cannot loop forever.

## Procedure

1. Run the deterministic validator if the repository has one, and keep its output.
2. Walk the eleven areas above. For each finding record: area, severity, file and line, what is wrong, why it matters to a user or maintainer, and the proposed fix.
3. Separate findings that can be fixed mechanically (links, quoting, names) from findings that change skill behaviour or content (splitting long skills, rewriting descriptions, adding evals). Mechanical fixes can go in bulk pull requests. Behaviour changes need review.
4. Score each area from 0 to 3: 3 meets the bar, 2 minor gaps, 1 major gaps, 0 missing or blocker present. Total out of 33, and report blocker, major and minor counts.
5. Propose fixes as pull requests. Never push directly to the main branch. Mark anything that changes licensing, removes content, or changes skill behaviour as needing owner attention.
6. Re-run the validator after fixes and report before and after counts.

## Output

A scored audit with:
- repository and revision audited;
- score per area and total;
- findings ranked by severity, with counts;
- fixes proposed, each marked safe or needing owner attention;
- deferred items and why.

## Failure behaviour

- Repository unreadable: `HOLD: repository not readable`.
- A check cannot be decided from the files (for example, whether a near-miss name is a real reference or ordinary prose): report it as `needs human judgement` instead of counting it as a defect.
- A fix would touch files another open change is editing: list it as deferred.

## Sources

- Agent Skills specification: https://agentskills.io/specification
- Anthropic skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Anthropic skills repository and skill-creator: https://github.com/anthropics/skills
- Reference validator skills-ref: https://github.com/agentskills/agentskills/blob/main/skills-ref/README.md
- obra/superpowers tests for skill size and layout: https://github.com/obra/superpowers
- coreyhaines31/marketingskills validation, version and hidden-content workflows: https://github.com/coreyhaines31/marketingskills
- Hamel Husain, LLM evals FAQ: https://hamel.dev/blog/posts/evals-faq
- Eugene Yan, eval process: https://eugeneyan.com/writing/eval-process/
- Simon Willison on agent skills: https://simonwillison.net/2025/Oct/16/claude-skills/
