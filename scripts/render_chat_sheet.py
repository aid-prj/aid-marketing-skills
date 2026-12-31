#!/usr/bin/env python3
"""Render ordered worksheet data as PNG. Display the resulting image in chat.

python3 scripts/render_chat_sheet.py sheet.json sheet.png [--font-file PATH]
Uses Pillow and a local font. Fontconfig selects the system face by default.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageColor


def filled(value):
    if not isinstance(value, str) or not value.strip() or re.fullmatch(
            r"(?i)(?:tbd|todo|未入力|[.?…ー—\-]+|<[^>]+>)", value.strip()):
        raise ValueError("A label, value or source is missing. Fill it from the run.")
    return value.strip()


def render(data, target, font_file=None):
    if target.exists():
        raise ValueError("Choose a fresh output path.")
    title = filled(data["title"])
    rows = data["fields"]
    if not isinstance(rows, list) or not rows or any(
            not isinstance(row, list) or len(row) != 2 for row in rows):
        raise ValueError("Supply ordered labels and filled values.")
    words = [title] + [filled(v) for row in rows for v in row]
    if "credit" in data:
        words.append(filled(data["credit"]))
    notes = {k: filled(data[k]) for k in ("source", "reason", "rejected", "impact")}
    theme = data.get("theme") or {}
    if not isinstance(theme.get("reason"), str) or not theme["reason"].strip():
        theme = {}
    bg, ink = (ImageColor.getrgb(theme[k]) if k in theme else (neutral,) * 3
               for k, neutral in (("bg", 255), ("ink", 0)))
    def luminance(rgb):
        return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
                   for w, v in zip((.2126, .7152, .0722), (c / 255 for c in rgb)))
    light, dark = sorted([luminance(bg), luminance(ink)], reverse=True)
    if (light + .05) / (dark + .05) < 4.5:
        raise ValueError("Select a legible pair from the supplied theme.")
    face, index = font_file, 0
    if not face:
        family = str(theme.get("font", "")).split(",")[0].strip(" '")
        lang = ":lang=ja" if re.search(r"[぀-ヿ一-鿿]", "".join(words)) else ""
        match = subprocess.check_output(
            ["fc-match", "-f", "%{file}\\n%{index}", "--", family + lang], text=True)
        face, _, index = match.partition("\n")
    def font(size):
        return ImageFont.truetype(str(face), size, index=int(index or 0))
    probe = font(48)
    absent = bytes(probe.getmask(chr(0x10ffff)))
    if any(bytes(probe.getmask(c)) == absent for c in set("".join(words))
           if not c.isspace()):
        raise ValueError("Missing glyph. Select a font covering the whole sheet.")
    width = 1170  # three device pixels per CSS pixel at 390px
    margin = width // 18
    usable = width - 2 * margin
    planned, cursor = [], margin
    def add(text, size):
        nonlocal cursor
        ft = font(size)
        def put(line):
            nonlocal cursor
            left, top, right, bottom = ft.getbbox(line)
            if right - left > usable:
                raise ValueError("Oversized glyph. Check font coverage.")
            planned.append(((margin - left, cursor - top), line, ft))
            cursor += max(bottom - top, size) + size // 3
        for paragraph in text.splitlines():
            line = ""
            for token in re.findall(r"[a-zA-Z0-9]+|.", paragraph):
                parts = list(token) if ft.getlength(token) > usable - size else [token]
                for part in parts:
                    closing = part in "、。，．,.」』）】〕》！？!?）)]・：；ー"
                    if line and not closing and ft.getlength(line + part) > usable - size // 2:
                        put(line.rstrip())
                        line = ""
                    line = (line + part) if line else part.lstrip()
            if line:
                put(line)
    add(title, 66)
    rules = []
    for label, value in rows:
        cursor += margin // 2
        rules.append(cursor)
        cursor += margin // 2
        add(label, 43)
        add(value, 51)
    if "credit" in data:
        cursor += margin // 2
        add(words[-1], 40)
    height = cursor + margin
    if width * height > Image.MAX_IMAGE_PIXELS:
        raise ValueError("Split at a field boundary and preserve the title and credit.")
    im = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(im)
    for y in rules:
        draw.line((margin, y, width - margin, y), fill=ink, width=2)
    for xy, line, ft in planned:
        draw.text(xy, line, fill=ink, font=ft)
    with target.open("xb") as out:
        im.save(out, format="PNG")
    with Image.open(target) as saved:
        saved.load()
        if saved.tobytes() != im.tobytes():
            raise ValueError("Image readback failed.")
    return dict(png=str(target), title=title, fields=len(rows), notes=notes,
                theme_reason=theme.get("reason") or "No identity supplied. Neutral grayscale and local type.",
                next_step="Inspect and embed this actual image inline. Chat display is unverified.")


def display_sheet(path):
    """Emit the actual PNG bytes in a visible notebook, separately from Markdown."""
    from IPython.display import Image as InlineImage, display
    from io import BytesIO

    payload = Path(path).read_bytes()
    with Image.open(BytesIO(payload), formats=["PNG"]) as png:
        png.verify()
    with Image.open(BytesIO(payload), formats=["PNG"]) as png:
        png.load()
        paper = Image.new("RGBA", png.size, "white")
        if Image.alpha_composite(paper, png.convert("RGBA")).getcolors(1) is not None:
            raise ValueError("Blank picture")
    display(InlineImage(data=payload, format="png", embed=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--font-file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(render(json.loads(args.source.read_text(encoding="utf-8")),
                                args.output, args.font_file), ensure_ascii=False))
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
