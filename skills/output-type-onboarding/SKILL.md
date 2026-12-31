---
name: output-type-onboarding
version: "1.0.1"
description: "Use before producing the first piece of a new output type, such as a new header, article format, carousel, slide, diagram, or video, and when improving the approved example for an existing type. Builds a reusable library from dated best-practice research, live platform measurements, a registered template, locked STAC criteria, and an approved exemplar, so readers receive consistent work that fits the place they see it."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Output Type Onboarding

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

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

Decide creative choices, such as taglines, sub-lines, banner content, and layouts, through target-reader tests against the locked criteria and a non-maker check. Do not ask the owner to decide tactics such as layout or length. Show about three finished candidates that pass and let the owner choose among them.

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
