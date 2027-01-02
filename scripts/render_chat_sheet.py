#!/usr/bin/env python3
"""Render ordered worksheet data as PNG. Display the resulting image in chat.

python3 scripts/render_chat_sheet.py sheet.json sheet.png [--font-file PATH]
The picture is always wider than tall: long sheets run in columns, read left to right.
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


CLOSING = "、。，．,.」』）】〕》〉｝］}!?！？)]・：；:;ー…%％‰°℃”’"
OPENING = "（(「『【〔《〈｛［{[“‘¥￥$＄€£₩#＃"


def holds_together(tokens, i):
    """Whether a line must not break between tokens i - 1 and i."""
    a, b = tokens[i - 1], tokens[i]
    before = tokens[i - 2] if i > 1 else " "
    after = tokens[i + 1] if i + 1 < len(tokens) else " "
    def opens(k):  # a straight quote opens at a start, after a space or a bracket
        return tokens[k] in "\"'" and (
            k == 0 or tokens[k - 1].isspace() or tokens[k - 1] in OPENING)
    if b in CLOSING or b in "\"'" and not opens(i):
        return True
    if a.isspace():
        return False
    if b.isspace():  # a mark set off by a space stays with the text before it
        return after in CLOSING
    if a in OPENING or opens(i - 1) or b in "-‐":
        return True
    if a in "'’" and before[-1].isalpha() and b[0].isalpha() and b.isascii():
        return True
    if a[-1].isdigit():  # a number keeps its unit, separators and range
        return b[0].isdigit() or "一" <= b <= "鿿" or b in "/~〜～–−" and after[0].isdigit()
    if b[0].isdigit():
        return a in ".．,，:：/~〜～–-−" and before[-1].isdigit() or a in "+-−±＋－"
    return False


def landscape_columns(starts, end, column, edge):
    """Place whole blocks in columns so the page is wider than tall.

    starts are the tops of the blocks in one long strip. Returns the page width,
    height and each block's shift (right, down). Nothing is cut or shrunk.
    """
    spans = list(zip(starts, starts[1:] + [end]))
    for count in range(1, len(spans) + 1):
        target = (end - starts[0]) / count
        column_number, top, deepest, shifts = 0, starts[0], 0, []
        for first, last in spans:
            if last - top > target and first > top and column_number < count - 1:
                column_number, top = column_number + 1, first
            shifts.append((column_number * column, edge - top))
            deepest = max(deepest, last - top)
        width, height = count * column, deepest + 2 * edge
        if width > height:
            break
    else:
        width = height * 4 // 3
    return width, height, shifts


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
    japanese = re.search(r"[぀-ヿ一-鿿]", "".join(words))
    # A reading copy of another sheet sets show_notes to false. A decision sheet shows them.
    shown = [] if data.get("show_notes") is False else list(zip(
        ("根拠", "選んだ理由", "選ばなかったもの", "これで変わること") if japanese else
        ("Source", "Why this", "Not chosen", "What it changes"), notes.values()))
    words += [v for pair in shown for v in pair]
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
    starts = [margin]
    def add(text, size):
        nonlocal cursor
        ft = font(size)
        def put(line):
            nonlocal cursor
            left, top, right, bottom = ft.getbbox(line)
            if right - left > usable:
                raise ValueError("Oversized glyph. Check font coverage.")
            planned.append((len(starts) - 1, (margin - left, cursor - top), line, ft))
            cursor += max(bottom - top, size) + size // 3
        for paragraph in text.splitlines():
            line = ""
            tokens = re.findall(r"[a-zA-Z0-9]+|.", paragraph)
            runs = []
            for i, token in enumerate(tokens):
                if i and holds_together(tokens, i):
                    runs[-1] += token
                else:
                    runs.append(token)
            for run in runs:
                # Only a run wider than a line is cut between its characters.
                parts = list(run) if ft.getlength(run) > usable - size else [run]
                for part in parts:
                    if line and ft.getlength(line + part) > usable - size // 2:
                        put(line.rstrip())
                        line = ""
                    line = (line + part) if line else part.lstrip()
            if line:
                put(line)
    add(title, 66)
    rules = []
    for label, value in rows:
        starts.append(cursor)
        cursor += margin // 2
        rules.append((len(starts) - 1, cursor))
        cursor += margin // 2
        add(label, 43)
        add(value, 51)
    if shown:
        starts.append(cursor)
        cursor += margin // 2
        rules.append((len(starts) - 1, cursor))
        cursor += margin // 2
        for label, value in shown:
            add(label, 32)
            add(value, 40)
            cursor += margin // 4
    if "credit" in data:
        starts.append(cursor)
        cursor += margin // 2
        add(filled(data["credit"]), 40)
    page, height, shifts = landscape_columns(starts, cursor, width, margin)
    if page * height > Image.MAX_IMAGE_PIXELS:
        raise ValueError("Split at a field boundary and preserve the title and credit.")
    im = Image.new("RGB", (page, height), bg)
    draw = ImageDraw.Draw(im)
    for block, y in rules:
        right, down = shifts[block]
        draw.line((right + margin, y + down, right + width - margin, y + down), fill=ink, width=2)
    for block, (x, y), line, ft in planned:
        right, down = shifts[block]
        draw.text((x + right, y + down), line, fill=ink, font=ft)
    with target.open("xb") as out:
        im.save(out, format="PNG")
    with Image.open(target) as saved:
        saved.load()
        if saved.tobytes() != im.tobytes():
            raise ValueError("Image readback failed.")
    return dict(png=str(target), title=title, fields=len(rows), notes=notes,
                notes_shown=bool(shown), theme_reason=theme.get("reason") or "No identity supplied. Neutral grayscale and local type.",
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
