#!/usr/bin/env python3
"""Render one reference board for one stage. No network, selection or approval.

python3 scripts/render_reference_board.py board.json new.png --folder DIR
Use --display only in a visible notebook. Render the original reference image
only when permitted. For a restricted source, supply your own structure diagram
and record the restriction in rights. A diagram never counts as an original.
The board is always wider than tall: examples run in columns, read left to right.
Review and redact inputs before use. Verify authorship, evidence and permissions
separately. The renderer cannot establish them from pixels or declarations.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

if __package__:
    from .render_chat_sheet import display_sheet, filled, landscape_columns
else:
    from render_chat_sheet import display_sheet, filled, landscape_columns


def _need(condition, message):
    if not condition:
        raise ValueError(message)


def _field(row, key, *, allow_unknown=False):
    text = filled(row.get(key))
    unknown = {"?", "unknown", "unconfirmed", "unverified", "不明", "未確認", "未定"}
    _need((allow_unknown or text.casefold() not in unknown)
          and not re.search(r"[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069]|(?:https?://|www\.)", text, re.I),
          f"Enter a plain description for {key}")
    return text


def _names(row, key):
    items = row.get(key)
    _need(isinstance(items, list) and items, f"List {key}")
    names = [_field({"name": v}, "name") for v in items]
    _need(names == items and len(set(names)) == len(names), f"Check distinct {key}")
    return set(names)


def _source(card):
    label = _field(card, "label")
    _need(not re.search(r"[][<>\\`|*_!]", label), "Use a plain source name")
    url = filled(card.get("url"))
    parsed = urlsplit(url)
    _need(parsed.scheme in {"https", "http"} and parsed.hostname and parsed.username is None
          and not re.search(r"[\s\x00-\x1f\\()\[\]<>\"|`]", url),
          "Supply a public, Markdown-safe source link without credentials")
    return f"[{card['id']} · {label}]({url})"


def _image(folder, name):
    _need(isinstance(name, str) and re.fullmatch(r"[\w.-]+\.(png|jpe?g|webp)", name, re.I),
          "Expected a safe local image name")
    path = Path(folder) / name
    _need(path.is_file() and not path.is_symlink(), "Supply an inspected, local image")
    with Image.open(path, formats=["PNG", "JPEG", "WEBP"]) as src:
        _need(src.width * src.height <= 20_000_000 and getattr(src, "n_frames", 1) == 1,
              "Use a still image or an inspected frame")
        rgba = ImageOps.exif_transpose(src).convert("RGBA")
        im = Image.new("RGB", rgba.size, "white")
        im.paste(rgba, mask=rgba.getchannel("A"))
    im.thumbnail((1044, 1280), Image.Resampling.LANCZOS)
    _need(im.getcolors(1) is None, "A blank image cannot show a reference")
    return im


class _Excerpt(str):
    """A verified text source has no image pixels. Typeset it at board size."""
    width = height = 0


def _excerpt(row, folder, covers):
    words = {"topic", "angle", "hook", "copy", "tagline", "name", "wording", "headline", "subject",
             "テーマ", "話題", "切り口", "フック", "冒頭", "コピー", "文案", "本文", "タグライン",
             "名前", "名称", "表現", "見出し", "件名"}
    _need(row["kind"] == "original" and all(row.get(flag) is True for flag in
          ("verbatim", "quote_permitted", "text_only")) and covers <= words,
          "Require permission and an inspected text original for verbal decisions only")
    name = row.get("picture")
    _need(isinstance(name, str) and re.fullmatch(r"[\w.-]+\.txt", name), "Supply local UTF-8 text")
    path = Path(folder) / name
    quote = _field(row, "excerpt")
    _need(quote == row["excerpt"] and len(quote) <= 100 and len(quote.split()) <= 20
          and len(quote.splitlines()) == 1, "Quote one short, exact passage")
    _need(path.is_file() and not path.is_symlink() and path.stat().st_size <= 4_000_000
          and quote in path.read_text(encoding="utf-8"), "Excerpt must occur verbatim in the opened work")
    return _Excerpt(quote)


def _read(board, folder):
    _need(isinstance(board, dict) and board.get("language", "ja") in ("ja", "en"),
          "Supply a board in ja or en")
    for key in ("title", "goal", "brand", "reason"):
        _field(board, key)
    pending = _names(board, "decisions")
    picks = _names(board, "recommended")
    rows = board.get("examples")
    _need(isinstance(rows, list) and rows, "Open real examples first")
    info = dict(links=[], originals=[], diagrams=[], observed=[], unknown=[])
    pictures = {}
    urls = set()
    for row in rows:
        _need(isinstance(row, dict) and row.get("opened") is True and row.get("inspected") is True,
              "Open each piece and inspect its picture first")
        ident = _field(row, "id")
        _need(ident == row["id"] and re.fullmatch(r"[\w.-]+", ident) and ident not in pictures,
              "Use distinct, plain source identifiers")
        info["links"].append(_source(row))
        _need(row["url"].strip() not in urls, "Do not count the same source twice")
        urls.add(row["url"].strip())
        for key in ("rights", "structure", "mechanism", "balance", "fit"):
            _field(row, key)
        _need(row.get("result") in ("observed", "unknown"), "Separate observations from unknown results")
        _field(row, "evidence", allow_unknown=row["result"] == "unknown")
        info[row["result"]].append(ident)
        _need(row.get("kind") in ("original", "diagram"), "Label each original or diagram")
        info[row["kind"] + "s"].append(ident)
        covers = _names(row, "decisions")
        _need(covers.issubset(board["decisions"]), "Unlisted creative decision")
        if ident in picks:
            pending -= covers
        if "excerpt" in row:
            quote = _excerpt(row, folder, covers)
            _need(quote not in pictures.values(), "Repeated excerpt")
            info["originals"].remove(ident)
            info.setdefault("excerpts", []).append(ident)
            pictures[ident] = quote
            continue
        try:
            picture = _image(folder, row.get("picture"))
        except (OSError, SyntaxError, Image.DecompressionBombError) as exc:
            raise ValueError(f"Unreadable reference image for {ident}") from exc
        _need(all(picture != old for old in pictures.values()), "Repeated reference picture")
        pictures[ident] = picture
        _need(sum(i.width * i.height for i in pictures.values()) < 24_000_000,
              "Use compact, legible previews on this stage board")
    _need(picks.issubset(pictures) and not pending, "Recommend sources for every decision together")
    return info, pictures


def validate(board, folder):
    """Validate local inputs. Return named links and source IDs by kind and evidence."""
    return _read(board, folder)[0]


def _draw(board, folder, font_file):
    info, pictures = _read(board, folder)
    ja = board.get("language", "ja") == "ja"
    if font_file:
        face, index = str(font_file), 0
    else:
        match = subprocess.check_output(["fc-match", "-f", "%{file}\\n%{index}", "--",
                                         ":lang=ja" if ja else "sans-serif"], text=True)
        face, _, index = match.partition("\n")
    fonts = {n: ImageFont.truetype(face, n, index=int(index or 0)) for n in (43, 49, 55, 64)}
    y, left, available = 54, 63, 1044
    lines, rules, tiles = [], [], []
    starts = [y]

    def add(text, size=43):
        nonlocal y
        f = fonts[size]
        for paragraph in text.splitlines():
            line = ""
            words = re.findall(r"[A-Za-z0-9]+|.", paragraph)
            for word in words:
                for part in (list(word) if f.getlength(word) > available else [word]):
                    if line and f.getlength(line + part) > available - 10:
                        lines.append((len(starts) - 1, line, y, f))
                        y += size + 18
                        line = ""
                    line += part if line else part.lstrip()
            if line:
                lines.append((len(starts) - 1, line, y, f))
                y += size + 18
        y += 5

    add(board["title"], 64)
    add(("目的　" if ja else "Goal   ") + board["goal"])
    add(("判断の軸　" if ja else "Brand criteria   ") + board["brand"])
    add(("今回決めること　" if ja else "Decisions   ") + " / ".join(board["decisions"]))
    add(("おすすめ　" if ja else "Recommended   ") + " + ".join(board["recommended"]), 49)
    add(board["reason"])
    for row in board["examples"]:
        starts.append(y)
        y += 26
        rules.append((len(starts) - 1, y))
        y += 35
        add(row["id"] + "   " + row["label"], 55)
        original = row["kind"] == "original"
        quote = isinstance(pictures[row["id"]], _Excerpt)
        (add("原文抜粋・再組版（画面の撮影ではありません）" if ja else
             "Verbatim excerpt (retypeset, not a screenshot)") if quote else
        add(("実例の画像" if ja else "Original image") if original else
            ("構成を示す図（原物の掲載に制限あり）" if ja else "Structure diagram (original restricted)"))
        )
        if quote:
            add(row["excerpt"], 55)
        pic = pictures[row["id"]]
        tiles.append((len(starts) - 1, pic, y))
        y += pic.height + 26
        observed = row["result"] == "observed"
        note = ("確認した反応" if ja else "Observed") if observed else ("成果は不明" if ja else "Outcome unknown")
        add(note + "   " + row["evidence"])
        add(("使う箇所　" if ja else "Applies to   ") + " / ".join(row["decisions"]))
        for key, jp, en in (("structure", "構成", "Structure"), ("mechanism", "働き", "Mechanism"),
                            ("balance", "配分", "Balance"), ("fit", "合う理由", "Brand fit")):
            add((jp if ja else en) + "   " + row[key])
    page, height, shifts = landscape_columns(starts, y, 1170, 48)
    _need(page * height <= 40_000_000, "Condense notes without dropping decisions or sources")
    probe = fonts[43]
    missing = bytes(probe.getmask(chr(0x10ffff)))
    for ch in set("".join(text for _, text, _, _ in lines)):
        _need(ch.isspace() or bytes(probe.getmask(ch)) != missing, "Choose a font covering all fields")
    im = Image.new("RGB", (page, height), "white")
    draw = ImageDraw.Draw(im)
    for block, top in rules:
        right, down = shifts[block]
        draw.line((right + left, top + down, right + left + available, top + down), fill="black", width=3)
    for block, text, top, font in lines:
        right, down = shifts[block]
        x0, y0, x1, y1 = font.getbbox(text)
        _need(x1 - x0 <= available and y1 - y0 < font.size + 18, "Check font size and spacing")
        draw.text((right + left - x0, top + down - y0), text, font=font, fill="black")
    for block, pic, top in tiles:
        if isinstance(pic, _Excerpt):
            continue
        right, down = shifts[block]
        im.paste(pic, (right + (1170 - pic.width) // 2, top + down))
    return info, im


def _compare(path, expected):
    _need(path.is_file() and not path.is_symlink(), "Missing board")
    try:
        with Image.open(path, formats=["PNG"]) as saved:
            _need(not getattr(saved, "is_animated", False), "Use one static board")
            _need(saved.size == expected.size and saved.mode == expected.mode
                  and not ImageChops.difference(saved, expected).getbbox(),
                  "Board differs from inspected inputs")
    except (OSError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValueError("Unreadable board") from exc


def verify(board, folder, target, font_file=None):
    """Check actual board pixels. Check returned links in the visible reply separately."""
    info, expected = _draw(board, folder, font_file)
    _compare(Path(target), expected)
    return info


def render(board, target, folder=None, font_file=None):
    """Write one fresh PNG. No display, approval, publication or uploads implied."""
    path = Path(target)
    _need(path.suffix.casefold() == ".png", "Choose a PNG target")
    info, im = _draw(board, folder or path.parent, font_file)
    with path.open("xb") as out:
        im.save(out, "PNG")
    _compare(path, im)
    return dict(info, png=str(path))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--font-file", type=Path)
    parser.add_argument("--display", action="store_true")
    args = parser.parse_args()
    try:
        result = render(json.loads(args.source.read_text(encoding="utf-8")), args.output,
                        args.folder, args.font_file)
        if args.display:
            display_sheet(args.output)
        print(json.dumps(result, ensure_ascii=False))
    except (OSError, ImportError, ValueError, TypeError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
