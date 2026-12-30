#!/usr/bin/env python3
"""Require creative scope and choice before the existing manifest gate.

Pass the unmodified manifest arguments after --. Only one manifest per
decision. Reading, packet preparation and diagnostics grant no authority.
"""
import argparse
import json
import runpy
from pathlib import Path
import subprocess
import sys
if __package__:
    from .check_creative import check
else:
    from check_creative import check


def manifest_scope(path):
    """Use the same YAML reader as the manifest gate, excluding mutable review fields."""
    gate = Path(__file__).resolve().parents[1] / "skills/dispatch-quality-gate/scripts/aid_dispatch_gate.py"
    module = runpy.run_path(str(gate))
    try:
        obj = module["parse_yaml"](path.read_text(encoding="utf-8"))
        return dict(run_id=obj["run_id"], **{k: obj["deliverable"][k]
                                            for k in ("id", "type", "platform")})
    except (module["YamlError"], KeyError, TypeError) as exc:
        raise ValueError("Missing or malformed manifest identity") from exc


def check_forwarded(rest):
    """Permit gate options only, never a second manifest or an early exit mode."""
    gate = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    for name in ("root versions-file frozen-versions-file public-clone private-clone public-repo "
                 "private-repo public-raw visual-gate-script failure-log output-registry packet "
                 "marketing-brief-checker").split():
        gate.add_argument("--" + name, action="append")
    for name in ("require-sha256 require-objective-cascade require-visual-identity "
                 "require-visual-design offline require-marketing-brief json").split():
        gate.add_argument("--" + name, action="store_true")
    gate.parse_args(rest)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.allow_abbrev = False
    p.add_argument("record", type=Path)
    p.add_argument("manifest", type=Path)
    p.add_argument("--images", type=Path, required=True)
    p.add_argument("--stage", choices=["dispatch", "show"], required=True)
    argv = sys.argv[1:]
    end = argv.index("--") if "--" in argv else len(argv)
    args = p.parse_args(argv[:end])
    rest = argv[end+1:]
    check_forwarded(rest)
    rest.extend(["--creative-record", str(args.record), "--creative-images", str(args.images)])
    if any(a.startswith(("--stage", "--receipt", "--summarize")) for a in rest):
        p.error("Use one stage and manifest")
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        if record["creative"]["manifest"] != args.manifest.name:
            raise ValueError("Check the current stage's own manifest")
        if record["creative"].get("manifest_scope") != manifest_scope(args.manifest):
            raise ValueError("This board belongs to a different run or deliverable")
        check(record, args.images, "choose" if args.stage == "dispatch" else "finish")
        if args.stage == "show" and record["creative"].get("provisional"):
            raise ValueError("Effectiveness remains unconfirmed. Show the comparison only")
        if args.stage == "show" and "preflight" in record:
            if __package__:
                from .check_preflight import check_preflight
            else:
                from check_preflight import check_preflight
            if check_preflight(record)["selected"] is None:
                raise ValueError("Release is on hold. Return the comparison only")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.error(str(exc))
    gate = Path(__file__).resolve().parents[1] / "skills/dispatch-quality-gate/scripts/aid_dispatch_gate.py"
    return subprocess.run([sys.executable, str(gate), str(args.manifest),
                           "--stage", args.stage, *rest]).returncode


if __name__ == "__main__":
    sys.exit(main())
