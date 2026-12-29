---
name: output-type-onboarding
version: "1.0.1"
description: "Use before producing the first piece of a new output type, such as a new header, article format, carousel, slide, diagram, or video, and when improving the approved example for an existing type. Builds a reusable library from dated best-practice research, live platform measurements, a registered template, locked STAC criteria, and an approved exemplar, so readers receive consistent work that fits the place they see it."
---

# Output Type Onboarding

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- Skill slug: output-type-onboarding | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 1 (brand-agnostic, domain-agnostic, tool-agnostic)

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The new output type, or the existing type whose approved example is being improved.
- Dated best-practice research, live platform measurements, and the locked STAC criteria.

**Outputs**
- A registered template, locked criteria, and, after the first piece passes the reader test and a non-maker review, an approved exemplar.

**Failure behaviour**
- Do not ship the first piece of a new type before onboarding is done.
- If live measurements or the non-maker review are missing, the exemplar is not approved.

## Objective

Every reader should get work that is easy to see, understand, and act on, whatever form it takes. A new output type therefore starts with evidence about where readers will see it and what will help them. The results become a reusable template and an approved example. Later pieces build on that example and replace it only when a new piece serves the same reader objective better.

Start from the locked upstream foundation: Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, then the brief.

## Inputs and Outputs

Inputs:
- The output type, its platform, and the reader objective it serves.
- The project's output-type registry, a JSON file shaped like the template registry used by `visual-template-and-token-gate`. See [registry example](assets/output_type_registry.example.json).
- The locked foundation records.

Outputs:
- One active registry entry for the output type, containing dated research, live safe-zone measurements, the registered template, locked STAC criteria, and one current approved exemplar.
- A history of earlier exemplars when a better piece is promoted.

## Procedure

1. **Look for an existing type.** If the registry already has a complete entry for this output type and platform, reuse it after checking that it is still valid against the current strategy and platform. If the platform or the upstream strategy changed, measure and validate again.

2. **Research current best practice.** Find out what helps the target readers understand this kind of output and take the intended action. Record the research date and the sources. Keep the reasons behind each chosen practice, rather than copying a checklist.

3. **Measure the live platform.** Measure the actual area readers can see on desktop and mobile, including cropping and overlapping interface elements. Record the live URL, measurement time, and visible area. A mock, an upload size, or a platform help page is not a live measurement. If a surface cannot be measured yet, hold the type.

   For an output met off screen, the live platform is the real place and object: measure what can be seen, heard or handled at the real distance, light, size and time, on the finished surface or its production proof. In the live URL field give the address where the dated record of that measurement is kept.

4. **Lock the STAC objective and criteria.** Write a Specific, Testable, Achievable, and Consistent objective with `stac-objective-setting`: the Perception Flow Model stage, the perception change, and the Target CTA. Derive scoring dimensions with observable reader evidence. Lock the criteria before drafting the first piece.

5. **Register the template.** Create a reusable template that puts the reader's most important information inside the measured safe area. Register it with `scripts/output_type_registry.py register`. All paths inside the registry are relative to the registry file.

6. **Make and test the first piece.** Dispatch the first piece with `output_type.first_piece: true` and include this skill in the brief. Test the finished piece with simulated or real target readers against the locked STAC criteria. Then have someone who did not make it review it against the same criteria. Register the first passing piece with the `exemplar` command. It becomes the approved exemplar. The unified gate does not release the first piece until that exemplar is registered.

7. **Improve the library.** Score each later piece on the same locked criteria. Run the `exemplar` command for a later passing piece. It is promoted when its total score is higher and no dimension is worse than the current exemplar. Keep the previous exemplar as history. A tie, a lower score, or a piece that improves one dimension while weakening another leaves the current exemplar in place.

Decide creative choices, such as taglines, sub-lines, banner content, and layouts, through target-reader tests against the locked criteria and a non-maker check. Do not ask the owner to choose them.

## Existing Registries

The registry extends the existing `templates` list. Keep existing identifiers, tokens, and reference images. Complete an older entry that lacks research, dated measurements, or locked criteria with `complete-existing`, then register a reviewed exemplar. Earlier reference images, unreviewed candidates, and stale pieces are not approved exemplars.

## Commands

```bash
python3 skills/output-type-onboarding/scripts/output_type_registry.py register --registry <registry.json> --input <entry.json>
python3 skills/output-type-onboarding/scripts/output_type_registry.py exemplar --registry <registry.json> --template-id <id> --input <candidate.json>
python3 skills/output-type-onboarding/scripts/output_type_registry.py check --registry <registry.json> --template-id <id>
```

`dispatch-quality-gate` reads the same registry at dispatch and before showing a deliverable. If the deliverable type has no registered template or no approved exemplar, the gate fails.

## Changelog

- v1.0.0 (2026-12-29): Initial release of output-type onboarding, the shared template and exemplar registry, exemplar promotion, and integration with `dispatch-quality-gate`.
