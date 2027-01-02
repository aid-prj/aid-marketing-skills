#!/usr/bin/env python3
"""Render an approved-for-production local motion design. Does not distribute it."""
import argparse
import array
import json
import math
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile
import unicodedata
import wave
from urllib.parse import urlsplit

from PIL import Image, ImageDraw, ImageFont, ImageOps


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def text(value, label):
    need(isinstance(value, str) and value.strip().casefold() not in
         {"", "unknown", "pending", "unverified", "不明", "未確認", "?", "tbd"}, label)
    return value


def asset(base, name, font=False):
    path = Path(text(name, "Missing local file"))
    if not path.is_absolute():
        path = base / path
    need(path.is_file() and not path.is_symlink(), "Use an existing local regular file")
    if not font:
        need(base in path.resolve().parents, "Keep media beside the input or in a subfolder")
    return path


def contrast(rgb):
    channels = [int(rgb[k:k+2], 16) / 255 for k in (1, 3, 5)]
    light = [n/12.92 if n <= .04045 else ((n+.055)/1.055)**2.4 for n in channels]
    return sum(n * w for n, w in zip(light, (.2126, .7152, .0722))) + .05


def check_references(spec):
    # These are pointers into the prior creative review. Never download a
    # reference into the ad, use it as claim evidence, or claim it performed.
    references = spec.get("references")
    need(isinstance(references, dict) and references, "Research is required before production")
    seen = set()
    for ident, ref in references.items():
        text(ident, "Missing reference identifier")
        need(isinstance(ref, dict) and ref.get("opened") is True, "Open each creative source")
        url = urlsplit(text(ref.get("url"), "Missing published source"))
        need(url.scheme in ("http", "https") and url.hostname and url.username is None,
             "Supply a public reference link")
        key = (url.hostname, url.path.rstrip("/"), url.query)
        need(key not in seen, "Do not count a repeated reference")
        seen.add(key)
        text(ref.get("borrowed"), "Identify the mechanism used")
        text(ref.get("fit"), "Check against the brand and strategy sheets")
    return references


def plan(spec, base):
    need(spec.get("rights_checked") is True and spec.get("claims_checked") is True,
         "Clear rights and substantiate the complete cut before rendering")
    w, h, rate = spec["width"], spec["height"], spec["fps"]
    need(all(type(n) is int and 240 <= n <= 3840 and n % 2 == 0 for n in (w, h))
         and type(rate) is int and 12 <= rate <= 60, "Check dimensions and frame rate")
    need(h <= w or str(spec.get("tall_asked") or "").strip(),
         "A video is landscape or square. For a tall one, quote the person's own request under tall_asked")
    need(spec.get("style", "center") in {"left", "center"}, "Check alignment")
    palette = spec["palette"]
    bg, ink, accent = [palette[k] for k in ("background", "ink", "accent")]
    need(all(re.fullmatch("#[0-9A-Fa-f]{6}", c) for c in (bg, ink, accent)), "Check palette")
    ratio = contrast(bg) / contrast(ink)
    need(max(ratio, 1/ratio) >= 4.5, "Insufficient text contrast")
    text(spec.get("font_rights"), "Check permission to use the font")
    font = asset(base, spec["font"], font=True)
    evidence = spec["evidence"]
    need(isinstance(evidence, dict) and evidence, "Missing source record")
    references = check_references(spec)
    scenes = spec["scenes"]
    need(isinstance(scenes, list) and scenes, "No shots")
    counts = []
    for row in scenes:
        duration = row["seconds"]
        need(type(duration) in (float, int) and .75 <= duration <= 180, "Check shot duration")
        counts.append(round(rate * duration))
        need(row.get("checked") is True and isinstance(row["sources"], list) and row["sources"],
             "Each shot requires a completed review against specific sources")
        refs = row.get("references")
        need(isinstance(refs, list) and refs and all(r in references for r in refs),
             "Connect every shot to the chosen creative sources")
        proof = " ".join(text(evidence.get(i), "Missing or unknown source") for i in row["sources"])
        title = text(row["title"], "Missing title")
        subtitle = row.get("subtitle", "")
        need(isinstance(subtitle, str) and len(title) + len(subtitle) <= 512,
             "Split long shots before fitting type")
        numbers = lambda s: set(re.findall(r"\d+(?:[.,]\d+)*(?:%|倍|円)?", unicodedata.normalize("NFKC", s)))
        need(numbers(title + " " + subtitle) <= numbers(proof), "Number not in the cited material")
        if "artwork" in row:
            text(row.get("artwork_rights"), "Check artwork rights")
            asset(base, row["artwork"])
    need(sum(counts) <= rate * 180, "Split a longer project into separate cuts")
    return (w, h), rate, font, counts


def fit(wording, font, width, height, start, minimum, index):
    # Keep a whole word together, break unspaced scripts between clusters.
    units = re.findall(r"[a-zA-Z0-9]+(?:[-'’][a-zA-Z0-9]+)*|[\s\S]", wording)
    clusters = []
    for unit in units:
        if clusters and len(unit) == 1 and unicodedata.combining(unit):
            clusters[-1] += unit
        else:
            clusters.append(unit)
    for size in range(start, minimum-1, -1):
        face = ImageFont.truetype(str(font), size, index=index)
        lines, line = [], ""
        for chunk in clusters:
            if chunk == "\n":
                lines.append(line.rstrip())
                line = ""
            elif line and face.getlength(line + chunk) > width:
                move = ""
                if chunk[0] in "。、）】」』？！：；.!?,:" or line[-1] in "（【「『(":
                    line, move = line[:-1], line[-1]
                lines.append(line.rstrip())
                line = (move + chunk).lstrip()
            else:
                line += chunk
        lines.append(line.rstrip())
        boxes = [face.getbbox(part) for part in lines]
        pitch = max(max(b[3]-b[1] for b in boxes), round(size * 1.22))
        if (len(lines)*pitch <= height and all(part.strip() for part in lines)
                and all(b[2]-b[0] <= width for b in boxes)):
            missing = bytes(face.getmask(chr(0x10ffff)))
            for char in set(wording):
                if not char.isspace() and not unicodedata.combining(char):
                    need(bytes(face.getmask(char)) != missing, "Font lacks a needed glyph")
            return face, lines, boxes, pitch
    raise ValueError("Text overflows the safe area. Reflow, split the shot or revise the words")


def layers(spec, row, base, font, size):
    w, h = size
    u = min(size)
    left = spec.get("style") == "left"
    margin = round(.09*w)
    width = w - 2*margin
    index = spec.get("font_index", 0)
    art = None
    if "artwork" in row:
        with Image.open(asset(base, row["artwork"]), formats=["PNG", "JPEG", "WEBP"]) as im:
            need(im.width*im.height <= 24_000_000 and getattr(im, "n_frames", 1) == 1,
                 "Provide one still image within the size limit")
            art = ImageOps.exif_transpose(im).convert("RGBA")
            art.thumbnail((width, round(h*.32)), Image.Resampling.LANCZOS)
            need(art.getchannel("A").getbbox(), "Empty artwork")
    title = fit(row["title"], font, width, round(h*(.24 if art else .38)),
                round(.104*u), max(14, round(.044*u)), index)
    sub = None
    if row.get("subtitle"):
        sub = fit(row["subtitle"], font, width, round(h*.17), round(.053*u),
                  max(12, round(.032*u)), index)
    gap = round(u*.044)
    total = sum(len(g[1])*g[3] for g in (title, sub) if g) + gap * (1 + bool(sub))
    if art:
        total += art.height + gap
    need(total <= .8*h, "Artwork and copy exceed the safe area")
    y = (h-total)//2
    stack = []
    if art:
        stack.append((art, margin if left else (w-art.width)//2, y))
        y += gap + art.height
    rule = Image.new("RGBA", (round(.13*u), max(2, round(.007*u))), spec["palette"]["accent"])
    stack.append((rule, margin if left else (w-rule.width)//2, y))
    y += gap
    for block in (title, sub):
        if not block:
            continue
        face, lines, boxes, pitch = block
        for line, (x0, y0, x1, y1) in zip(lines, boxes):
            part = Image.new("RGBA", (x1-x0, y1-y0))
            ImageDraw.Draw(part).text((-x0, -y0), line, font=face, fill=spec["palette"]["ink"])
            need(part.getbbox(), "Blank text")
            stack.append((part, margin if left else (w-part.width)//2, y+(pitch-part.height)//2))
            y += pitch
        y += gap
    return stack


def frames(size, count, rate, color, stack):
    last = None
    for i in range(count):
        if last is None:
            canvas = Image.new("RGB", size, color)
            settled = True
            for j, (layer, x, y) in enumerate(stack):
                delay = j / len(stack) * min(.23*count, rate*.27)
                t = min(1., max(0., (i+1-delay)/min(count*.25, rate*.35)))
                if not t:
                    settled = False
                    continue
                ease = 1-(1-t)**3
                mask = layer.getchannel("A")
                if t < 1.:
                    settled = False
                    mask = mask.point(lambda v: round(v*ease))
                canvas.paste(layer, (x, y+round(min(size)*.028*(1-ease))), mask)
            blob = canvas.tobytes()
            if settled:
                last = blob
        yield last or blob


def soundtrack(sound, folder, base, counts, rate):
    if sound == "silent":
        return None
    if sound != "sfx":
        need(isinstance(sound, dict), "Choose an explicit sound treatment")
        text(sound.get("rights"), "Clear the sound recording and underlying rights")
        audio = asset(base, sound["file"])
        with wave.open(str(audio), "rb") as src:
            need(src.getnchannels() in (1, 2) and src.getsampwidth() == 2
                 and src.getframerate() in (44100, 48000) and src.getcomptype() == "NONE",
                 "Supply mono or stereo 16-bit PCM WAV")
            need(abs(src.getnframes()/src.getframerate() - sum(counts)/rate) <= 1/rate,
                 "Align authorized audio to the final timeline")
        return audio
    dest = folder / "effects.wav"
    rng = random.Random(654)
    with wave.open(str(dest), "wb") as src:
        src.setparams((1, 2, 48000, 0, "NONE", ""))
        cursor = 0
        for count in counts:
            # One non-tonal paper-like transient at each entrance.
            length = round((cursor+count)*48000/rate)-round(cursor*48000/rate)
            signal = array.array("h")
            value = 0
            for s in range(6400):
                value = .7*value + .3*rng.uniform(-1, 1)
                env = min(1, s/360) * math.exp(-s/1100)
                signal.append(round(7000*value*env))
            if sys.byteorder == "big":
                signal.byteswap()
            src.writeframes(signal.tobytes() + bytes(2*(length-len(signal))))
            cursor += count
    return dest


def render(source, output):
    source, output = Path(source).resolve(), Path(output)
    need(output.suffix.lower() == ".mp4" and output.parent.is_dir(), "Choose an existing output directory and MP4 name")
    need(not output.exists() and not output.is_symlink(), "Use a new output path")
    spec = json.loads(source.read_text(encoding="utf-8"))
    base = source.parent
    size, rate, font, counts = plan(spec, base)
    with tempfile.TemporaryDirectory(dir=output.parent.resolve()) as tmp:
        folder = Path(tmp)
        audio = soundtrack(spec["sound"], folder, base, counts, rate)
        dest = folder / "cut.mp4"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "%dx%d" % size, "-r", str(rate), "-i", "pipe:0"]
        if audio:
            cmd.extend(["-protocol_whitelist", "file", "-f", "wav", "-i", str(audio),
                        "-c:a", "aac", "-b:a", "160k"])
        cmd.extend(["-c:v", "libx264", "-threads", "2", "-pix_fmt", "yuv420p", "-preset", "fast",
                    "-crf", "17", "-movflags", "+faststart", "-map_metadata", "-1", str(dest)])
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
            try:
                for row, count in zip(spec["scenes"], counts):
                    stack = layers(spec, row, base, font, size)
                    for frame in frames(size, count, rate, spec["palette"]["background"], stack):
                        proc.stdin.write(frame)
            except BaseException:
                proc.kill()
                raise
            proc.stdin.close()
            need(proc.wait() == 0, "Encoding failed")
        streams = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(dest)]))["streams"]
        track = next(s for s in streams if s["codec_type"] == "video")
        need((track["width"], track["height"]) == size and int(track["nb_frames"]) == sum(counts),
             "Frame or size mismatch")
        need(any(s["codec_type"] == "audio" for s in streams) == bool(audio), "Sound track mismatch")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(dest),
                        "-f", "null", "-"], check=True)
        output.hardlink_to(dest)
    return {"file": str(output), "frames": sum(counts), "seconds": sum(counts)/rate,
            "audio": bool(audio), "publication_authorized": False, "private_preview": True, "ad_file_created": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--images", type=Path, required=True)
    args = parser.parse_args()
    try:
        if __package__:
            from .produce_ad import produce
        else:
            from produce_ad import produce
        record = json.loads(args.record.read_text(encoding="utf-8"))
        print(json.dumps(produce(record, args.images, args.input, args.output), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError, wave.Error, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
