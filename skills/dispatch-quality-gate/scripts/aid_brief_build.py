#!/usr/bin/env python3
"""Generate a delegation brief from a passing dispatch-stage run manifest.

Runs aid_dispatch_gate.py --stage dispatch first and refuses to build a brief if
the gate fails. Embeds the full current SKILL.md text of every skill listed in
skills_loaded (fetched from local clone or main), records their sha256 digests,
attaches a verifiable DISPATCH_GATE_RECEIPT: PASS block, and writes the exact
show-stage gate command the worker must run and attach before returning.

Standard library only (Python 3.8+).
"""

import argparse
import datetime as dt
import hashlib
import os
import sys
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import aid_dispatch_gate as gate_mod

VERSION = "1.1.0"
JST = dt.timezone(dt.timedelta(hours=9))
BT = chr(96)


def fetch_skill_text(repo, skill, opts):
    if repo == opts.public_repo and opts.public_clone:
        p = Path(opts.public_clone) / "skills" / skill / "SKILL.md"
        if not p.is_file():
            raise FileNotFoundError(f"Skill not found in public clone: {p}")
        raw = p.read_bytes()
        return raw.decode("utf-8", errors="replace"), hashlib.sha256(raw).hexdigest()
    if repo == opts.private_repo:
        if not opts.private_clone:
            raise FileNotFoundError(f"No --private-clone provided for private repo '{repo}' (skill '{skill}')")
        p = Path(opts.private_clone) / "skills" / skill / "SKILL.md"
        if not p.is_file():
            raise FileNotFoundError(f"Skill not found in private clone: {p}")
        raw = p.read_bytes()
        return raw.decode("utf-8", errors="replace"), hashlib.sha256(raw).hexdigest()
    if opts.offline:
        raise FileNotFoundError(f"Offline mode: cannot fetch {repo}/{skill} without --public-clone")
    url = opts.public_raw.rstrip("/") + f"/skills/{skill}/SKILL.md"
    with urllib.request.urlopen(url, timeout=20) as r:
        raw = r.read()
    return raw.decode("utf-8", errors="replace"), hashlib.sha256(raw).hexdigest()


def build_brief(manifest_path, opts):
    g = gate_mod.Gate(opts)
    rep, m = g.run(manifest_path, "dispatch")
    if rep.missing:
        msg = gate_mod.format_text(manifest_path, "dispatch", rep)
        return 1, "REFUSED: cannot build delegation brief because dispatch gate FAILED.\n\n" + msg

    manifest_sha = gate_mod.sha256_file(manifest_path)
    ts = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M JST")
    d = m.get("deliverable") or {}
    run_id = m.get("run_id") or d.get("id") or "unnamed-run"
    dtype = d.get("type", "unknown")
    maker = d.get("maker", "assigned-worker")

    embedded = []
    skill_rows = []
    for entry in (m.get("skills_loaded") or []):
        if isinstance(entry, str):
            entry = {"name": entry}
        name = entry.get("name")
        repo = entry.get("repository") or entry.get("repo") or opts.public_repo
        if "/" in repo:
            repo = repo.split("/", 1)[1]
        if repo in gate_mod.PRIVATE_REPO_ALIASES and opts.private_repo in gate_mod.PRIVATE_REPO_ALIASES:
            repo = opts.private_repo
        ver = entry.get("version", "")
        rec_sha = (entry.get("sha256") or "").strip().lower()
        frozen = g.frozen_refs(m)
        if repo in frozen:
            fstate, info, _, raw = g.frozen_skill_info(repo, name, frozen[repo])
            if fstate == "ok" and raw is not None:
                text, sha = raw.decode("utf-8", errors="replace"), hashlib.sha256(raw).hexdigest()
            else:
                text, sha = fetch_skill_text(repo, name, opts)
                if sha != rec_sha and repo == opts.public_repo and not opts.offline:
                    from urllib.parse import quote
                    commit = frozen[repo]
                    if not isinstance(commit, str) or not gate_mod.re.fullmatch(r"[0-9a-fA-F]{7,40}", commit):
                        return 1, "REFUSED: invalid frozen commit for skill '%s'." % name
                    base = opts.public_raw.rstrip("/").rsplit("/", 1)[0]
                    url = base + "/" + commit + "/skills/" + quote(name, safe="") + "/SKILL.md"
                    with urllib.request.urlopen(url, timeout=20) as response:
                        raw = response.read()
                    text, sha = raw.decode("utf-8", errors="replace"), hashlib.sha256(raw).hexdigest()
        else:
            text, sha = fetch_skill_text(repo, name, opts)
        if rec_sha and rec_sha != sha:
            return 1, f"REFUSED: skill '{name}' sha256 in manifest ({rec_sha[:12]}...) does not match fetched SKILL.md ({sha[:12]}...)."
        skill_rows.append(f"| {BT}{name}{BT} | {BT}{repo}{BT} | v{ver} | {BT}{sha}{BT} |")
        embedded.append((name, repo, ver, sha, text))

    show_cmd = f"python3 {SCRIPT_DIR / 'aid_dispatch_gate.py'} {os.path.abspath(manifest_path)} --stage show"
    if getattr(rep, "choice", None) == "CHECKED":
        import shlex
        show_cmd = shlex.join(["python3", str(SCRIPT_DIR / "aid_dispatch_gate.py"),
                               os.path.abspath(manifest_path), "--stage", "show",
                               "--creative-record", os.path.abspath(opts.creative_record),
                               "--creative-images", os.path.abspath(opts.creative_images)])
    if getattr(opts, "output_registry", None):
        show_cmd += f" --output-registry {os.path.abspath(opts.output_registry)}"
    if getattr(opts, "frozen_versions_file", None):
        show_cmd += f" --frozen-versions-file {opts.frozen_versions_file}"
    if opts.versions_file:
        show_cmd += f" --versions-file {opts.versions_file}"
    if opts.private_repo != "project-overlay-skills":
        show_cmd += f" --private-repo {opts.private_repo}"
    if opts.private_clone:
        show_cmd += f" --private-clone {opts.private_clone}"

    stac = m.get("stac_objective") or {}
    sc = m.get("scoring_criteria") or {}
    rs = m.get("research") or {}

    oc = m.get("objective_cascade") if isinstance(m.get("objective_cascade"), dict) else None
    oc_lines = []
    if oc and isinstance(oc.get("chain"), dict):
        brief_blk = oc["chain"].get("brief") or oc["chain"].get("output") or {}
        if isinstance(brief_blk, dict):
            pref = brief_blk.get("parent_objective_ref") or {}
            oc_lines = [
                "## Objective Cascade (Lead with Objective)",
                "",
                f"- Objective ID: {BT}{brief_blk.get('objective_id', '')}{BT}",
                f"- Parent objective ref: {BT}{pref.get('objective_id', '')}{BT} (version: {BT}{pref.get('version', '')}{BT}, sha256: {BT}{pref.get('sha256', '')}{BT})",
                f"- Serves parent: {brief_blk.get('serves_parent', '')}",
                f"- Observable test: {gate_mod._extract_observable_test(brief_blk)}",
                "",
            ]

    lines = [
        f"# Delegation Brief: {run_id}",
        "",
        *oc_lines,
        "## Attached Dispatch Gate Receipt",
        "",
        f"- {BT}DISPATCH_GATE_RECEIPT: PASS{BT}",
        f"- {BT}gate_version: {gate_mod.VERSION}{BT}",
        f"- {BT}checked_at: {ts}{BT}",
        f"- {BT}manifest_path: {os.path.abspath(manifest_path)}{BT}",
        f"- {BT}manifest_sha256: {manifest_sha}{BT}",
        f"- Receiver rule ({BT}delegation-contract-enforcer{BT}): refuse any delegation brief that does not carry this PASS receipt.",
        "",
        "## Deliverable",
        "",
        f"- Run ID: {BT}{run_id}{BT}",
        f"- Type: {BT}{dtype}{BT}",
        f"- Public-facing: {BT}{d.get('public_facing')}{BT}",
        f"- Assigned maker: {BT}{maker}{BT}",
        f"- Locked STAC objective: {BT}{stac.get('path') if isinstance(stac, dict) else stac}{BT} (locked_at: {BT}{stac.get('locked_at') if isinstance(stac, dict) else ''}{BT})",
        f"- Locked scoring criteria: {BT}{sc.get('path') if isinstance(sc, dict) else sc}{BT}",
        f"- Research status: {BT}{rs.get('status') if isinstance(rs, dict) else rs}{BT}",
        "",
        "## Decisions to carry forward",
        "",
        "Read docs/run-evidence.md at the router revision. Check the business, selected route, resume stage and approved source revisions against the attached records. Keep drafts distinct from approval. Reopen only changed dependencies.",
        "Compare every selectable reference and finished sample to the approved promise, voice and exclusions. Return the supporting findings, rejected alternative, reader observation, visible sheet and next useful output. Report missing evidence separately.",
        "",
        "## Required Execution Steps",
        "",
        f"1. Read every embedded {BT}SKILL.md{BT} below in full before producing any draft.",
        "2. Complete and record the pre-design research step with dated sources before the first draft.",
        "3. Produce the deliverable against the locked STAC objective and scoring criteria without modifying them after drafting.",
        f"4. Hand the finished output to a **non-maker reviewer** who writes a separate review file ({BT}reviewer.review_file{BT}) and records a verdict.",
        "5. For any visual or profile item, capture live-page desktop and mobile screenshots with measured visible areas.",
        f"6. Update {BT}aid-run-manifest.yaml{BT} with drafts, reviewer review file, live-surface evidence, and score ledger row.",
        f"7. Run the show-stage gate below and attach its full {BT}PASS{BT} output to your handback. Do not return work that fails the gate.",
        "",
        "## Required Gate Command Before Returning Work",
        "",
        BT * 3 + "bash",
        show_cmd,
        BT * 3,
        "",
        "## Loaded Skills (Verified Against Main)",
        "",
        "| Skill | Repository | Version | SKILL.md SHA-256 |",
        "|---|---|---|---|",
        *skill_rows,
        "",
        "## Embedded Full Skill Texts",
        "",
    ]

    if getattr(rep, "choice", None) == "HOLD":
        # A historical manifest check is useful for inspection and pin recovery,
        # but must never issue a production brief or a valid handoff receipt.
        lines = [
            "# HOLD: manifest diagnostics only",
            "Do not delegate or start work. No creative choice was verified.",
            "MANIFEST_DISPATCH_GATE_RECEIPT: PASS (manifest inspection only). Creative handoff is blocked.",
            "Rebuild with --creative-record and --creative-images, then recheck at --stage show.",
            "## Pinned instructions for inspection only",
        ]
    elif getattr(rep, "choice", None) == "CHECKED":
        lines[2:2] = ["CREATIVE_CHOICE: CHECKED", "Board receipt: " + rep.choice_receipt,
                      "Use only the selected sources in the record. Trace each option before show.", ""]

    for name, repo, ver, sha, text in embedded:
        lines.extend([
            f"### SKILL: {name} ({repo} v{ver}, sha256: {sha[:12]})",
            "",
            BT * 4 + "markdown",
            text.rstrip(),
            BT * 4,
            "",
        ])

    return 0, "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build a delegation brief from a passing dispatch-stage run manifest.")
    gate_mod.creative_arguments(ap)
    ap.add_argument("manifest", help="Path to aid-run-manifest.yaml")
    ap.add_argument("-o", "--out", help="Write the generated brief to this path (default: stdout)")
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

    if not os.path.isfile(a.manifest):
        print(f"ERROR: manifest not found: {a.manifest}", file=sys.stderr)
        return 2
    try:
        code, content = build_brief(a.manifest, a)
    except FileNotFoundError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    if code != 0:
        print(content, file=sys.stderr)
        return code
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(content, encoding="utf-8")
        print(f"BRIEF_BUILT: {a.out}")
    else:
        print(content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
