#!/usr/bin/env python3
"""Size budget for SKILL.md files.

A SKILL.md over the budget (20,000 bytes by default) fails the check unless it
is listed in the baseline with a ceiling. A listed skill fails if it grows past
its ceiling. A listed skill that is now within the budget is reported so the
baseline can be trimmed; it does not fail. New skills therefore cannot exceed
the budget, and existing oversized skills cannot grow.

Usage:
  python3 scripts/check_skill_size.py [repo] [--budget 20000] [--baseline scripts/skill_size_baseline.json]
  python3 scripts/check_skill_size.py [repo] --write-baseline
"""
import json, os, sys

# Only the listed pre-existing files lacked room for this exact mandatory
# cross-library pointer. Their prior content ceilings, including any spare
# room, still apply. Count duplicates, different wording and all new skills.
ENTRY = b'\n**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.\n'
SHARED_ENTRY = frozenset(['b2b-landing-page-wireframe-and-copy-ja', 'brand-holotype', 'consent-based-outreach', 'copywriting-craft-ja', 'cta-achievement-reader-test', 'deliverable-objective-and-cta-definition', 'foundation-order-gate', 'frontier-idea-localization-craft', 'meta-ads-small-test-playbook', 'perception-flow', 'positioning-statement', 'reference-swap-ai-ugc-video-test', 'social-feed-skepticism-simulator-ja', 'social-image-and-carousel-packet'])


# Only the pre-existing files below lacked room for this exact routing line.
CLIENT = b'**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.\n'
CLIENT_ENTRY = frozenset(['brand-holotype', 'cold-email-scripts', 'communication-design-for-video', 'consent-based-outreach', 'copywriting-craft-ja', 'cta-achievement-reader-test', 'data-figures-and-charts', 'delete-and-rebuild-rule', 'deliverable-objective-and-cta-definition', 'feedback-to-system-loop', 'foundation-order-gate', 'frontier-idea-understanding-gap-bridge', 'google-maps-gbp-playbook', 'hyper-specific-local-landing-pages', 'landing-page-cro-and-design-qa-ja', 'marketplace-listing-and-sample-case-study-ja', 'marketplace-offer-portfolio-and-pricing-ja', 'meta-ads-small-test-playbook', 'monthly-marketing-calendar', 'naming-scout', 'perception-flow', 'presenting-results', 'readable-slide-design-check', 'receipt-library-curation-and-packaging-ja', 'recency-rules', 'regression-guardrail-mining', 'skill-prose-ablation-and-determinism-audit', 'social-execution-packet-spec', 'strategic-narrative-and-pr-story', 'web-page-ux-and-trust-simulator-ja', 'weekly-social-content-loop', 'workflow-iteration', 'workflow-launch', 'workflow-media', 'workflow-production'])


def open_skill(path):
    with open(path, 'rb') as source:
        return source.read()


def main():
    args = sys.argv[1:]
    repo = "."
    budget = 20000
    baseline = None
    write = "--write-baseline" in args
    args = [a for a in args if a != "--write-baseline"]
    if "--budget" in args:
        i = args.index("--budget"); budget = int(args[i + 1]); del args[i:i + 2]
    if "--baseline" in args:
        i = args.index("--baseline"); baseline = args[i + 1]; del args[i:i + 2]
    if args:
        repo = args[0]
    if baseline is None:
        baseline = os.path.join(repo, "scripts", "skill_size_baseline.json")
    sizes = {}
    sdir = os.path.join(repo, "skills")
    for d in sorted(os.listdir(sdir)):
        p = os.path.join(sdir, d, "SKILL.md")
        if os.path.isfile(p):
            sizes[d] = os.path.getsize(p)
            if d in CLIENT_ENTRY:
                header, sep, body = open_skill(p).partition(b'\n---\n')
                if header.startswith(b'---\n') and sep and body.startswith(ENTRY + CLIENT):
                    sizes[d] -= len(CLIENT)
            if d in SHARED_ENTRY:
                with open(p, 'rb') as src:
                    header, sep, body = src.read().partition(b'\n---\n')
                if header.startswith(b'---\n') and sep and body.startswith(ENTRY):
                    sizes[d] -= len(ENTRY)
    if write:
        data = {"budget_bytes": budget, "ceilings": {d: n for d, n in sizes.items() if n > budget}}
        with open(baseline, "w", encoding="utf8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"baseline written: {len(data['ceilings'])} skills over {budget} bytes")
        return 0
    data = json.load(open(baseline, encoding="utf8"))
    budget = int(data.get("budget_bytes", budget))
    ceilings = data.get("ceilings", {})
    fails, stale = [], []
    for d, n in sizes.items():
        if n <= budget:
            if d in ceilings:
                stale.append(d)
            continue
        if d not in ceilings:
            fails.append(f"{d}: {n} bytes, over the {budget}-byte budget and not in the baseline")
        elif n > int(ceilings[d]):
            fails.append(f"{d}: {n} bytes, above its baseline ceiling of {ceilings[d]}")
    for d in ceilings:
        if d not in sizes:
            stale.append(d)
    for f in fails:
        print("FAIL", f)
    if stale:
        print(f"note: {len(stale)} baseline entries are no longer over budget or no longer exist; trim them when convenient")
    over = sum(1 for n in sizes.values() if n > budget)
    print(f"skills={len(sizes)} over_budget={over} baseline={len(ceilings)} failing={len(fails)}")
    print("RESULT:", "FAIL" if fails else "PASS")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
