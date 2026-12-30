#!/usr/bin/env python3
"""Generate a short re-anchoring file (standing rules + open manifests).

Re-read by the orchestrator at the start of each work session and after context
summaries so standing rules and live manifest states never fade into the middle
of a long conversation.

Standard library only (Python 3.8+).
"""

import argparse
import datetime as dt
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import aid_dispatch_gate as gate_mod

VERSION = "1.0.0"
JST = dt.timezone(dt.timedelta(hours=9))
BT = chr(96)

# Plain gate results below are diagnostics. They cannot authorize a creative handoff.
STANDING_RULES = [
    "For creative choices this rule precedes the numbered rules. Follow docs/creative-decisions.md. The team chooses the references on the illustrated board. Require a checked choice on the brief. A manifest-only PASS is insufficient.",
    "Resume the saved business, route, output and stage. Reopen the active entry, router and docs/run-evidence.md on revision change. Retain valid approvals and distinguish drafts, rejected work and missing observations.",
    "1. Foundation order first: Strategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> Brief. Never infer a Perception Flow Model stage when the sheet itself is not LOCKED.",
    "2. Lock STAC objective and scoring criteria BEFORE any draft. A lock time later than a draft is a hard FAIL.",
    "3. Run pre-design research before the first draft. A missing research record holds the output.",
    "4. Generate every delegation brief with aid_brief_build.py from a PASSing dispatch manifest; never write briefs from memory. Receivers refuse briefs without an attached PASS receipt.",
    "5. Every deliverable shown to the owner or published requires a non-maker reviewer who writes a separate review file, plus live-page desktop and mobile verification for visuals.",
    "6. Delete and rebuild from scratch on QA failure: fix the upstream skill first, never patch a failed output in place.",
    "7. Decide tactics with a target-reader test against locked STAC criteria and a non-maker check. Group strategic questions with recommendations and reasons. Ask once about complete alternatives. If unanswered, continue with the recommended draft as unapproved. Require explicit final approval separately before paying, sending, publishing or irreversible changes.",
    "8. Onboard every new output type with output-type-onboarding before its first piece ships.",
    "9. For saved commits (frozen_main_sha), every skill hash must match that commit. A later file change with the same version is a warning; a newer skill version fails and requires a re-run. With no saved commit, compare directly with current main.",
    '10. For the first piece of a new output type, set output_type.first_piece: true and record a passing output_type.reader_test and a passing non-maker reviewer. It can then be shown with a pending-exemplar notice. Register it on approval. Refuse first_piece if that template already has an approved exemplar.',
    '11. Private skill pins must be verified before showing. The gate locates the private library automatically as described in HOWTO. Frozen private pins use quoted Git commit IDs, never snapshot labels.',
]


def discover_manifests(paths):
    found = []
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            found.append(p)
        elif p.is_dir():
            for mp in sorted(p.rglob("aid-run-manifest.yaml")):
                found.append(mp)
    return found


def build_reanchor(manifests, opts):
    g = gate_mod.Gate(opts)
    ts = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M JST")
    rows = []
    for mp in manifests:
        stage = opts.stage
        rep, m = g.run(str(mp), stage)
        run_id = (m or {}).get("run_id") or mp.parent.name
        dtype = ((m or {}).get("deliverable") or {}).get("type", "?")
        status = "PASS" if not rep.missing else f"FAIL ({len(rep.missing)} missing)"
        top_gaps = ", ".join(sorted({f for f, _ in rep.missing})[:4]) if rep.missing else "none"
        rows.append(f"| {BT}{run_id}{BT} | {BT}{dtype}{BT} | {BT}{stage}{BT} | {status} | {top_gaps} |")

    lines = [
        "# Session Re-Anchor: Standing Rules and Open Manifests",
        "",
        f"Generated: {ts} | Tool: {BT}aid_reanchor.py{BT} v{VERSION} | Gate: {BT}aid_dispatch_gate.py{BT} v{gate_mod.VERSION}",
        "",
        "## Standing Rules (Read Before Acting and After Every Summary)",
        "",
        *STANDING_RULES,
        "",
        f"## Open Run Manifests ({len(rows)})",
        "",
    ]
    if rows:
        lines.extend([
            "| Run ID | Type | Checked Stage | Status | Top Missing Fields |",
            "|---|---|---|---|---|",
            *rows,
        ])
    else:
        lines.append("_No open aid-run-manifest.yaml files found._")

    lines.extend([
        "",
        "## Gate Commands",
        "",
        "- For creative work add --creative-record and --creative-images with the matching paths to both commands. Without them the following checks are diagnostic only.",
        f"- Build brief (runs dispatch gate first): {BT}python3 scripts/aid_brief_build.py <manifest> -o <brief.md>{BT}",
        f"- Check before showing: {BT}python3 scripts/aid_dispatch_gate.py <manifest> --stage show{BT}",
        f"- Review repeated misses: {BT}python3 scripts/aid_dispatch_gate.py --summarize-failures <failure_log.jsonl>{BT}",
        "",
    ])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate a short standing-rules + open-manifests re-anchoring file.")
    ap.add_argument("paths", nargs="+", help="Manifest files or directories to scan for aid-run-manifest.yaml")
    ap.add_argument("-o", "--out", help="Output Markdown path (default: stdout)")
    ap.add_argument("--stage", choices=["dispatch", "show"], default="show")
    ap.add_argument("--root")
    ap.add_argument("--versions-file")
    ap.add_argument("--frozen-versions-file", help="JSON records of skill versions and hashes at frozen commits")
    ap.add_argument("--public-clone")
    ap.add_argument("--private-clone")
    ap.add_argument("--public-repo", default="aid-marketing-skills")
    ap.add_argument("--private-repo", default="project-overlay-skills")
    ap.add_argument("--public-raw", default="https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main")
    ap.add_argument("--require-sha256", action="store_true")
    ap.add_argument("--require-visual-design", action="store_true")
    ap.add_argument("--visual-gate-script")
    ap.add_argument("--failure-log")
    ap.add_argument("--output-registry", help="Project output-type registry (JSON)")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--version", action="version", version=VERSION)
    a = ap.parse_args(argv)

    manifests = discover_manifests(a.paths)
    content = build_reanchor(manifests, a)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(content, encoding="utf-8")
        print(f"REANCHOR_WRITTEN: {a.out} ({len(manifests)} manifests)")
    else:
        print(content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
