"""Check a provider asset ledger against a reviewed export. No external actions."""
import argparse
import json
from pathlib import Path

if __package__:
    from .ad_access import plan
    from .check_ad_cut import check as check_cut, digest
    from .check_preflight import filled, require
    from .check_creative import check
    from .produce_ad import bind
else:
    from ad_access import plan
    from check_ad_cut import check as check_cut, digest
    from check_preflight import filled, require
    from check_creative import check
    from produce_ad import bind


def assets(access, folder):
    info = plan(access)
    require(not info["connect"], "Request the missing connections together before production")
    require(info["eligible"] and set(access["assets"]) == set(info["eligible"]),
            "Match every required asset type")
    jobs = {}
    for role, choices in info["eligible"].items():
        rows = access["assets"][role]
        require(isinstance(rows, list) and rows, "Missing provider output")
        for row in rows:
            require(row["provider"] in choices and choices[row["provider"]] == row["model"],
                    "Check the actual service and model")
            job = filled(row["job"], "generation job")
            require(job not in jobs and row["reviewed"] is True, "Inspect each distinct job")
            if role == "overlay":
                require(row["text_verified"] is True, "Proofread the actual overlay")
            path = folder / row["file"]
            require(folder.resolve() in path.resolve().parents and path.is_file()
                    and not path.is_symlink() and path.stat().st_size and digest(path) == row["sha256"],
                    "Inspect the original provider output again")
            jobs[job] = role
    return jobs


def delivery(record, images, spec, access, folder, review, first, final):
    checked = check(record, images, "finish")
    result = bind(record, checked, spec)
    require(access["video"] is True and access["options_key"] == spec["options_key"],
            "Use footage for the actual selection")
    require(spec["rights_checked"] is True and spec["claims_checked"] is True,
            "Verify rights and claims on the actual export")
    require(access["overlay"] or not any(s.get("title") or s.get("subtitle") for s in spec["scenes"]),
            "Check the lettering source")
    jobs = assets(access, folder)
    timeline = access["timeline"]
    require(isinstance(timeline, list) and len(timeline) == len(spec["scenes"])
            and set(timeline) == {j for j in jobs if jobs[j] == "video"},
            "Connect every shot to generated footage")
    require(access["final_sha256"] == digest(final), "Edit changed after source review")
    return dict(result, **check_cut(review, first, final))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for field in ("record", "images", "spec", "access", "review", "first", "final"):
        p.add_argument(field, type=Path)
    a = p.parse_args()

    def read(path):
        return json.loads(path.read_text(encoding="utf-8"))

    try:
        print(json.dumps(delivery(read(a.record), a.images, read(a.spec), read(a.access),
                                  a.access.parent, read(a.review), a.first, a.final)))
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        p.error(str(error))
