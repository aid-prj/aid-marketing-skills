"""Check a provider asset ledger against a reviewed export. No external actions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from subprocess import TimeoutExpired

from PIL import Image

if __package__:
    from .ad_access import plan
    from .check_ad_cut import check as check_cut, digest, inspect, LOCAL, run
    from .check_preflight import filled, require
    from .check_creative import check
    from .produce_ad import bind
    from .concept_gate import final_view
else:
    from ad_access import plan
    from check_ad_cut import check as check_cut, digest, inspect, LOCAL, run
    from check_preflight import filled, require
    from check_creative import check
    from produce_ad import bind
    from concept_gate import final_view


def media_key(role, path, expected):
    """Inspect the actual media and ignore metadata-only differences."""
    if role == "video":
        info = inspect(path, expected)
        frames = run(["ffprobe", "-v", "error", *LOCAL, "-select_streams", "v:0",
                      "-count_frames", "-show_entries", "stream=nb_read_frames",
                      "-of", "csv=p=0", str(path.resolve())]).stdout.strip()
        require(frames.isdigit() and int(frames) >= 2, "Check the generated clip has multiple frames")
        return ("video", info["width"], info["height"], info["hashes"]["v"])
    try:
        with Image.open(path, formats=["PNG", "JPEG", "WEBP"]) as img:
            img.verify()
        with Image.open(path, formats=["PNG", "JPEG", "WEBP"]) as img:
            require(getattr(img, "n_frames", 1) == 1, "Supply a single still image")
            pixels = img.convert("RGBA")
            return ("image", pixels.size, sha256(pixels.tobytes()).digest())
    except (OSError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValueError("Cannot decode the supplied still image") from exc


def assets(access, folder, protected=()):
    info = plan(access)
    require(not info["connect"], "Request the missing connections together before production")
    require(not info["privacy_blocked"], "Verify private output before production")
    require(info["eligible"] and set(access["assets"]) == set(info["eligible"]),
            "Match every required asset type")
    jobs = {}
    seen = set()
    for role, choices in info["eligible"].items():
        rows = access["assets"][role]
        require(isinstance(rows, list) and rows, "Missing provider output")
        for row in rows:
            require(row["provider"] in choices and choices[row["provider"]] == row["model"],
                    "Check the actual service and model")
            require(access["connections"][row["provider"]].get("private_output") is True,
                    "Verify private output on the selected account")
            job = filled(row["job"], "generation job")
            require(job not in jobs and row["reviewed"] is True, "Inspect each distinct job")
            if role == "overlay":
                require(row["text_verified"] is True, "Proofread the actual overlay")
            path = folder / row["file"]
            require(folder.resolve() in path.resolve().parents and path.is_file()
                    and not path.is_symlink() and path.stat().st_size and digest(path) == row["sha256"],
                    "Inspect the original provider output again")
            require(row["sha256"] not in protected, "Do not reuse research material as generated output")
            key = media_key(role, path, row["sha256"])
            require(key not in seen, "Duplicate media under different generation jobs")
            seen.add(key)
            jobs[job] = role
    return jobs


def _frame(path, at_s):
    """One small grayscale frame for a rough source-to-export comparison."""
    data = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", *LOCAL, "-ss", "%.3f" % at_s,
                           "-i", str(path.resolve()), "-frames:v", "1", "-vf", "scale=16:16,format=gray",
                           "-f", "rawvideo", "pipe:1"], capture_output=True, timeout=120).stdout
    require(len(data) == 256, "No frame at the recorded time")
    return data


def _distance(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def timeline_check(timeline, scenes, clips, final, limit=48.0):
    """Require shot order, contiguous ranges and footage that matches its claimed job.

    The picture comparison is coarse. It catches swapped or unrelated footage,
    not subtle edits, and never replaces watching the export.
    """
    require(isinstance(timeline, list) and len(timeline) == len(scenes)
            and all(isinstance(row, dict) for row in timeline),
            "Record each shot with its job, source range and output range")
    require({row["job"] for row in timeline} == set(clips), "Connect every shot to generated footage")
    length = inspect(final, digest(final))["duration"]
    end = 0.0
    for index, row in enumerate(timeline):
        require(row["shot"] == index, "Shots are out of storyboard order")
        a, b, c, d = (row[k] for k in ("source_in", "source_out", "out_in", "out_out"))
        require(all(type(v) in (int, float) for v in (a, b, c, d)) and 0 <= a < b and c < d
                and abs(c - end) <= 0.1, "Record contiguous source and output ranges")
        end = d
        got = _frame(final, (c + d) / 2)
        source = a + (b - a) / 2
        scores = {job: _distance(got, _frame(path, source if job == row["job"] else
                                             inspect(path, digest(path))["duration"] / 2))
                  for job, path in clips.items()}
        mine = scores[row["job"]]
        require(mine <= limit and mine <= min(scores.values()) + 4,
                "The export does not show the recorded footage at shot %d" % index)
    require(abs(end - length) <= 0.1, "Unrecorded material in the export")


def delivery(record, images, spec, access, folder, review, first, final):
    checked = check(record, images, "finish")
    result = bind(record, checked, spec)
    require(access["video"] is True and access["options_key"] == spec["options_key"],
            "Use footage for the actual selection")
    require(spec["rights_checked"] is True and spec["claims_checked"] is True,
            "Verify rights and claims on the actual export")
    require(access["overlay"] or not any(s.get("title") or s.get("subtitle") for s in spec["scenes"]),
            "Check the lettering source")
    protected = {card["recheck"]["digest"] for card in record["creative"]["board"]["examples"]}
    protected.add(digest(Path(images) / record["creative"]["image"]))
    jobs = assets(access, folder, protected)
    require(access["final_sha256"] == digest(final), "Edit changed after source review")
    clips = {row["job"]: folder / row["file"] for row in access["assets"].get("video", [])
             if jobs.get(row["job"]) == "video"}
    timeline_check(access["timeline"], spec["scenes"], clips, final)
    seen = final_view(record.get("concept"), record["creative"]["selection"]["id"],
                      {row["shot"] for row in access["timeline"]}, access["final_sha256"])
    return dict(result, **check_cut(review, first, final), **seen)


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
    except (OSError, ValueError, TypeError, AttributeError, KeyError, TimeoutExpired) as error:
        p.error(str(error))
