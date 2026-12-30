#!/usr/bin/env python3
"""Verify two local MP4 cuts and their private review. No approval or delivery."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import subprocess

AREAS = ("story", "brand", "claims", "text", "sound")
LOCAL = ["-protocol_whitelist", "file", "-f", "mov", "-enable_drefs", "0",
         "-use_absolute_path", "0"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def note(value):
    require(isinstance(value, str) and value.strip().casefold() not in
            {"", "?", "tbd", "none", "ok", "pass", "n/a", "未確認", "不明", "未定"},
            "Record a specific observation or change")
    return " ".join(value.casefold().split())


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def digest(path):
    result = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def run(args):
    result = subprocess.run(args, capture_output=True, timeout=300, text=True, errors="replace")
    require(result.returncode == 0, "Cannot read or fully decode the MP4 with " + args[0])
    return result


def inspect(path, expected):
    path = Path(path)
    require(path.suffix.lower() == ".mp4" and path.is_file() and not path.is_symlink(),
            "Supply an actual local MP4 cut")
    require(digest(path) == expected, "Review digest does not match this file")
    name = str(path.resolve())
    fields = ("stream=duration,width,height,codec_type:stream_side_data=rotation:"
              "stream_disposition=attached_pic:format=duration:format_tags=major_brand")
    info = json.loads(run(["ffprobe", "-v", "error", *LOCAL, "-show_entries", fields,
                           "-of", "json", name]).stdout)
    brand = info["format"]["tags"]["major_brand"].strip().lower()
    require(re.fullmatch(r"iso.|mp4.|avc1|dash|msnv|m4v|f4v", brand), "Expected an MP4 container")
    videos = [s for s in info["streams"] if s["codec_type"] == "video"]
    audio = [s for s in info["streams"] if s["codec_type"] == "audio"]
    require(len(videos) == 1 and not videos[0]["disposition"]["attached_pic"] and len(audio) <= 1,
            "Supply a single picture track and at most one final sound mix")
    v = videos[0]
    duration = float(v["duration"])
    require(0 < duration and math.isfinite(duration), "Missing video duration")
    width, height = v["width"], v["height"]
    angle = next((s["rotation"] for s in v.get("side_data_list", []) if "rotation" in s), 0)
    require(angle % 90 == 0, "Normalize the frame rotation")
    if angle % 180:
        width, height = height, width
    args = ["ffmpeg", "-nostdin", "-nostats", "-v", "info", "-xerror", "-err_detect",
            "explode", *LOCAL, "-i", name, "-map", "0:v:0"]
    if audio:
        args += ["-map", "0:a:0", "-af", "astats=measure_overall=Peak_level:measure_perchannel=none"]
    decoded = run(args + ["-f", "streamhash", "-hash", "sha256", "pipe:1"])
    hashes = dict(re.findall(r"^\d+,([va]),SHA256=([0-9a-f]{64})$", decoded.stdout, re.M))
    require(set(hashes) == ({"v", "a"} if audio else {"v"}) and
            sha256(b"").hexdigest() not in hashes.values(), "Empty or undecodable stream")
    levels = re.findall(r"^\[Parsed_astats_.*?Peak level dB: (\S+)", decoded.stderr, re.M)
    require(not audio or levels, "Cannot verify the decoded sound level")
    peak = float(levels[-1]) if audio else -math.inf
    require(math.isfinite(peak) or peak == -math.inf, "Invalid sound level")
    audible = math.isfinite(peak)
    require(digest(path) == expected, "Cut changed during review")
    return dict(width=width, height=height, duration=duration, hashes=hashes, audible=audible,
                runtime=float(info["format"]["duration"]))


def observations(section, seconds):
    records = section["observations"]
    require(isinstance(records, dict) and set(records) == set(AREAS), "Review all five areas")
    for area, item in records.items():
        require(number(item["at_s"]) and 0 <= item["at_s"] < seconds,
                "Observation outside the cut: " + area)
        require(type(item["passed"]) is bool, "Give an explicit verdict for " + area)
        note(item["note"])
    return records


def check(record, first, final):
    target, repair = record["target"], record["repair"]
    require(target["sound"] in ("required", "silent"), "Specify the expected sound")
    require(number(target["duration_s"]) and target["duration_s"] > 0 and all(
        type(target[k]) is int and target[k] > 0 for k in ("width", "height")), "Invalid delivery target")
    require(record["before"]["sha256"] != record["after"]["sha256"], "Rebuild the weakest part")
    old = inspect(first, record["before"]["sha256"])
    new = inspect(final, record["after"]["sha256"])
    require((new["width"], new["height"]) == (target["width"], target["height"]),
            "Final dimensions differ from the brief")
    require(all(abs(new[k] - target["duration_s"]) <= 0.1 for k in ("duration", "runtime")),
            "Final duration differs from the brief")
    require(new["audible"] == (target["sound"] == "required"), "Final sound differs from the brief")
    before = observations(record["before"], old["duration"])
    after = observations(record["after"], new["duration"])
    require(all(v["passed"] for v in after.values()), "Repair failed checks and review the new cut")
    area = repair["weakest"]
    require(area in AREAS, "Identify the weakest area")
    require(all(v["passed"] for v in before.values()) or not before[area]["passed"],
            "Prioritize an actual failed area")
    stream = repair.get("stream", "a" if area == "sound" else "v")
    require(stream in ("v", "a") and (area != "sound" or stream == "a")
            and (area != "text" or stream == "v"), "Identify the repaired picture or sound stream")
    require(old["hashes"].get(stream) != new["hashes"].get(stream), "The affected stream did not change")
    require(len({note(repair["change"]), note(before[area]["note"]), note(after[area]["note"])}) == 3,
            "Record the repair and a fresh observation of its effect")
    return dict(file_review="checked", sha256=record["after"]["sha256"],
                approval="required", authorized=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("review", "first", "final"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        report = check(json.loads(args.review.read_text(encoding="utf-8")), args.first, args.final)
    except (OSError, KeyError, IndexError, TypeError, ValueError, OverflowError,
            AttributeError, subprocess.TimeoutExpired) as problem:
        parser.error(str(problem))
    print(json.dumps(report))


if __name__ == "__main__":
    main()
