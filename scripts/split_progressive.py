#!/usr/bin/env python3
"""Split oversized SKILL.md files into a short SKILL.md plus a few references/ files.

Usage: python3 split_progressive.py <repo> <skill> [<skill> ...] [--budget 19000] [--dry-run]

SKILL.md keeps the frontmatter, title, inputs, procedure, handoff and output
contract, and the mandatory output rules when they fit the budget. Everything
else moves verbatim, in its original order, into at most three files:
references/rules.md (rules, gates, checks), references/background.md (sources,
examples, profiles) and references/HISTORY.md (changelogs and version notes).
Relative links are rewritten so they still resolve from references/.
SKILL.md ends with a required-reading map that says when to read each file.
"""
import os, re, sys

FENCE = chr(96) * 3
CORE = re.compile(r"required evidence inputs|^## inputs|procedure|handoff|output contract|failure|when to use|skills executed", re.I)
RULES_CORE = re.compile(r"mandatory output rules", re.I)
HIST = re.compile(r"changelog|version note|history|revision", re.I)
BACK = re.compile(r"source pin|example|profile|background|reference material|sources", re.I)

def split_sections(text):
    lines = text.split("\n")
    fm_end = 0
    if lines and lines[0] == "---":
        for i in range(1, len(lines)):
            if lines[i] == "---":
                fm_end = i + 1
                break
    head, secs, cur, fence = [], [], None, False
    for l in lines[fm_end:]:
        if l.startswith(FENCE):
            fence = not fence
        if not fence and l.startswith("## "):
            cur = [l, []]
            secs.append(cur)
        if cur is None:
            head.append(l)
        else:
            cur[1].append(l)
    return "\n".join(lines[:fm_end]), "\n".join(head), [(h, "\n".join(b)) for h, b in secs]

LINK = re.compile(r"\]\(([^)\s]+)\)")

def fix_links(body):
    def rep(m):
        u = m.group(1)
        if re.match(r"[a-z]+:", u) or u.startswith(("#", "/", "<")):
            return m.group(0)
        return "](../" + u + ")"
    return LINK.sub(rep, body)

def process(repo, name, budget, dry):
    sd = os.path.join(repo, "skills", name)
    p = os.path.join(sd, "SKILL.md")
    text = open(p, encoding="utf8").read()
    before = len(text.encode())
    fm, head, secs = split_sections(text)
    if not secs:
        return dict(skill=name, before=before, after=before, note="no sections")
    refdir = os.path.join(sd, "references")
    keep, rules, back, hist = [], [], [], []
    for i, (h, b) in enumerate(secs):
        if HIST.search(h):
            hist.append((i, h, b))
        elif CORE.search(h):
            keep.append((i, h, b))
        elif BACK.search(h):
            back.append((i, h, b))
        else:
            rules.append((i, h, b))

    def assemble(keep, groups):
        parts = [fm, head.rstrip("\n"), ""]
        for i, h, b in sorted(keep):
            parts += [b.rstrip("\n"), ""]
        live = [(fn, items, note) for fn, items, note in groups if items]
        if live:
            parts += ["## Required reading (part of this skill)", "",
                      "The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.", ""]
            for fn, items, note in live:
                titles = "; ".join(h[3:].strip() for _, h, _ in sorted(items))
                parts.append(f"- [references/{fn}](references/{fn}): {note} It holds: {titles}.")
            parts.append("")
        return "\n".join(parts).rstrip("\n") + "\n"

    def groups():
        return [("rules.md", rules, "read before you produce the output, and again before you finish."),
                ("background.md", back, "read when you need the source, evidence labels or a worked example."),
                ("HISTORY.md", hist, "read only to see what changed.")]

    out = assemble(keep, groups())
    # Bring the mandatory output rules back into SKILL.md when they fit.
    for item in [r for r in rules if RULES_CORE.search(r[1])]:
        trial_rules = [r for r in rules if r is not item]
        trial = assemble(keep + [item], [("rules.md", trial_rules, ""), ("background.md", back, ""), ("HISTORY.md", hist, "")])
        if len(trial.encode()) <= budget:
            rules = trial_rules
            keep = keep + [item]
    out = assemble(keep, groups())
    # Still over budget: move the largest kept sections, except the procedure.
    while len(out.encode()) > budget:
        cand = [(len(b.encode()), i) for i, (idx, h, b) in enumerate(keep) if not re.search(r"procedure", h, re.I)]
        if not cand:
            break
        _, i = max(cand)
        rules.append(keep.pop(i))
        out = assemble(keep, groups())

    files = {}
    for fn, items, note in groups():
        if not items:
            continue
        body = "\n\n".join(fix_links(b.rstrip("\n")) for _, h, b in sorted(items)) + "\n"
        fp = os.path.join(refdir, fn)
        if fn == "HISTORY.md" and os.path.exists(fp):
            body = open(fp, encoding="utf8").read().rstrip("\n") + "\n\n" + body
        files[fn] = body
    if not dry:
        if files:
            os.makedirs(refdir, exist_ok=True)
        for fn, c in files.items():
            open(os.path.join(refdir, fn), "w", encoding="utf8").write(c)
        open(p, "w", encoding="utf8").write(out)
    return dict(skill=name, before=before, after=len(out.encode()), files=sorted(files))

def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    budget = 19000
    if "--budget" in args:
        i = args.index("--budget"); budget = int(args[i+1]); del args[i:i+2]
    repo, names = args[0], args[1:]
    for n in names:
        r = process(repo, n, budget, dry)
        print(f"{r['skill']}: {r['before']} -> {r['after']} bytes {r.get('files','')}")

if __name__ == "__main__":
    main()
