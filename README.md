# Marketing Skills

This is a library of marketing skills for people who ended up in charge of marketing without ever training for it: people who make and sell products, offer a service, sell to other companies, built an app or run a shop, people about to start, small nonprofits, and staff who were handed the job. Each skill does real marketing work with a proven framework, then explains the result in plain words the reader can act on.

## How to use a skill

For a direct run, include [the shared handoff procedure](docs/run-evidence.md) at this revision. Give the task in ordinary words. The skill looks up recoverable facts, keeps drafts separate from approvals, shows each used framework with its reasons, and offers next outputs. If this is a continuation, start from the accepted work. Reopen the instructions after an update.


1. Open the skill you need from the [skill directory](DIRECTORY.md).
2. Paste the contents of its `SKILL.md` into the AI chat you already use.
3. Describe your product, service, app, shop, company, organization, or work situation.
4. Confirm the problem once on a new job. Skip this if already answered, continuing or urgent. Review the draft and the filled pictures in chat.

Paste the instructions to start. For inline framework pictures use a chat that can actually render and display images. See [drawing and attachment](docs/run-evidence.md#make-the-work-inspectable) for the local option.

Start with the front door skill, [Marketer](https://github.com/aid-prj/marketer). It has its own page: open its [SKILL.md](https://github.com/aid-prj/marketer/blob/main/SKILL.md) and paste it the same way. It is there in English too: [SKILL.en.md](https://github.com/aid-prj/marketer/blob/main/SKILL.en.md). Give it a name, a website, a photo or one sentence. It looks up what it can, works out which step of the marketing work is actually missing, and routes you to the one skill that fits, with the reason in plain words. If you already know the skill you want, open it directly.

## What is in the library

491 skill files, all in the [skills](./skills) folder, named by framework, author, or task slug so each skill is self-explanatory. Legacy code IDs (such as legacy framework and method codes) are preserved in each file's `legacy_id` frontmatter field and mapped in [LEGACY_ID_MAP.csv](./LEGACY_ID_MAP.csv). The front door skill is kept [on its own page](https://github.com/aid-prj/marketer). 320 of the files were checked against their named source before they were admitted. The other 37 are drafts and still wait for that check. Every skill carries its source, its version, and its working assumptions inside its own `SKILL.md`. To set and lock the objective of a piece of work, and the scoring rubric derived from it, before drafting, use [STAC Objective Setting](./skills/stac-objective-setting/SKILL.md). Every answer follows the same shape: the conclusion first, why, the next steps for this week (at most three), and words you can pass on to your staff or your boss as they are.

The framework skills are the stable layer. The library also grows an execution layer (tool-based, practical skills), which is reviewed on a weekly cycle because the tools behind it change fast.

### Finding skills by name or code

Use the [skill directory](DIRECTORY.md) or the [machine-readable index](skills-index.json) for discovery. Look up a current name, previous name or full legacy code. Read the matching path, following an existing redirect directly to its target. A directory scan also sees generated copies kept for old links. Do not install or count these as separate skills. The two front-door names and the supporting files are indexed separately.

For a local checkout, run `python3 scripts/sync_skill_paths.py --lookup FW-JO-001`. The returned path is the current source. Old URLs serve the full text with the same relative files. [Maintenance instructions](CONTRIBUTING.md#keeping-published-urls-readable) explain how to keep both paths in sync.

## Version and changes

The library is at version 0.2.0 (27 December 2026). It has [slides](./slides) for seven frameworks, in Japanese and English. The [list of changes](./CHANGELOG.md) says what changed and when. Each skill also has a version of its own inside its `SKILL.md`. To update a skill you pasted earlier, copy its `SKILL.md` again.

## Work by others

Three skills contain text from other people's work. Their names and license stand in [this file](./THIRD_PARTY_NOTICES.md) and in the folder of each skill.

## Something wrong?

[Report a fault here](https://github.com/aid-prj/aid-marketing-skills/issues/new?template=report-a-fault.yml): a dead link, a wrong fact, or a skill that gave you a bad answer. You need a free GitHub account. Everything you write there is public, so leave out names, customer details and passwords.

## Status

This repository is in preparation and is not yet launched. Contents are updated as the checking process advances.
