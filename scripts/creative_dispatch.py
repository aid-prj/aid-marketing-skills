#!/usr/bin/env python3
"""Require creative scope and choice before the existing manifest gate.

Pass the unmodified manifest arguments after --. Only one manifest per
decision. Reading, packet preparation and diagnostics grant no authority.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
if __package__:
    from .check_creative import check
else:
    from check_creative import check


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("record", type=Path)
    p.add_argument("manifest", type=Path)
    p.add_argument("--images", type=Path, required=True)
    p.add_argument("--stage", choices=["dispatch", "show"], required=True)
    argv = sys.argv[1:]
    end = argv.index("--") if "--" in argv else len(argv)
    args = p.parse_args(argv[:end])
    rest = argv[end+1:]
    if any(a.startswith(("--stage", "--receipt", "--summarize")) for a in rest):
        p.error("Use one stage and manifest")
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        if record["creative"]["manifest"] != args.manifest.name:
            raise ValueError("Check the current stage's own manifest")
        check(record, args.images, "choose" if args.stage == "dispatch" else "finish")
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
