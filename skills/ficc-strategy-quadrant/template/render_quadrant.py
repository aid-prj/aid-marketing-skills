#!/usr/bin/env python3
"""Draw a filled strategy loop as a PNG: four boxes, a centre and four arrows.

Usage: python3 render_quadrant.py data.json out.png [--font /path/to/font]

data.json holds only what this run found for this brand:
  title, date (optional), purpose, source, resource, benefit, target,
  note (optional source or credit line added under the standard credit).
"""
import json
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 2400, 1500
INK, ACCENT, GREY, RULE = "#111111", "#C62128", "#5A5A5A", "#BDBDBD"
KEYS = ("title", "purpose", "source", "resource", "benefit", "target")
CLOSING = "、。，．,.」』）】〕》！？!?)]・：；ー"


def find_font(explicit=None):
    if explicit:
        return explicit
    path = subprocess.check_output(["fc-match", "-f", "%{file}", ":lang=ja"], text=True)
    if not path:
        raise SystemExit("BLOCKED/INCOMPLETE: no Japanese font found; pass --font.")
    return path


OPENING = "([{「『（【〈《〔“‘"
# A Latin word or a number stays whole with its sign and unit; other characters wrap one by one.
TOKEN = re.compile(r"[A-Za-z0-9¥$€£%.,:;'’/+\-–_@#&=®]+ ?|[\s\S]")


def tokens(paragraph):
    out = []
    pending = ""
    for piece in TOKEN.findall(paragraph):
        if piece in OPENING or piece == '"' and not pending and (not out or out[-1].endswith(" ")):
            pending += piece
        elif out and not pending and (piece.strip() in CLOSING or piece == '"') and piece.strip():
            out[-1] += piece
        else:
            out.append(pending + piece)
            pending = ""
    if pending:
        out.append(pending)
    return out


def wrap(text, font, width):
    lines = []
    for paragraph in str(text).split("\n"):
        line = ""
        for token in tokens(paragraph):
            if line and font.getlength(line + token.rstrip()) > width:
                lines.append(line.rstrip())
                line = ""
            while len(token) > 1 and font.getlength(token.rstrip()) > width:
                cut = len(token) - 1
                while cut > 1 and font.getlength(token[:cut]) > width:
                    cut -= 1
                lines.append(token[:cut])
                token = token[cut:]
            line += token
        lines.append(line.rstrip())
    return lines


def draw(data, out, font_file=None):
    missing = [k for k in KEYS if not str(data.get(k, "")).strip()]
    if missing:
        raise ValueError("Fill every field: " + ", ".join(missing))
    face = find_font(font_file)

    def font(size):
        return ImageFont.truetype(face, size)

    image = Image.new("RGB", (W, H), "#FFFFFF")
    pen = ImageDraw.Draw(image)

    def block(x, y, w, h, head, body):
        pen.line((x, y, x + w, y), fill=INK, width=4)
        pen.text((x, y + 22), head, font=font(46), fill=INK)
        for size in (36, 32, 28):
            lines = wrap(body, font(size), w - 40)
            if y + 100 + len(lines) * size * 1.5 <= y + h:
                break
        else:
            raise ValueError("Shorten the text in the box: " + head)
        for n, line in enumerate(lines):
            pen.text((x, y + 100 + n * size * 1.5), line, font=font(size), fill=INK)

    def arrow(a, b, label, at, anchor):
        pen.line((*a, *b), fill=INK, width=5)
        x, y = b
        dx = (b[0] > a[0]) - (b[0] < a[0])
        dy = (b[1] > a[1]) - (b[1] < a[1])
        if dx:
            pen.polygon([(x + dx * 24, y), (x, y - 15), (x, y + 15)], fill=INK)
        else:
            pen.polygon([(x, y + dy * 24), (x - 15, y), (x + 15, y)], fill=INK)
        pen.text(at, label, font=font(36), fill=INK, anchor=anchor)

    left, bw, bh, top, bottom = 80, 820, 400, 200, 930
    right = W - 80 - bw
    pen.text((left, 60), data["title"], font=font(56), fill=INK)
    if data.get("date"):
        pen.text((W - 80, 84), str(data["date"]), font=font(32), fill=GREY, anchor="ra")
    block(left, top, bw, bh, "競合・収益源", data["source"])
    block(right, top, bw, bh, "独自機能・資源", data["resource"])
    block(right, bottom, bw, bh, "ベネフィット", data["benefit"])
    block(left, bottom, bw, bh, "ターゲット", data["target"])
    cx, cy = W // 2, 765
    pen.text((cx, cy - 90), "大義・ビジネス目的", font=font(38), fill=GREY, anchor="mm")
    for size in (50, 40, 32):
        lines = wrap(data["purpose"], font(size), 1000)
        if len(lines) <= 3:
            break
    else:
        raise ValueError("Shorten the purpose.")
    for n, line in enumerate(lines):
        pen.text((cx, cy - 20 + n * size * 1.4), line, font=font(size), fill=ACCENT, anchor="mm")
    arrow((left + bw + 60, 330), (right - 90, 330), "模倣できない", (cx, 290), "mm")
    arrow((right + bw // 2 + 100, 640), (right + bw // 2 + 100, 870), "提供可能にする",
          (right + bw // 2 + 130, 755), "lm")
    arrow((right - 60, 1130), (left + bw + 90, 1130), "欲求を刺激する", (cx, 1090), "mm")
    arrow((left + 200, 890), (left + 200, 660), "購入・検討する", (left + 230, 775), "lm")
    pen.line((80, 1380, W - 80, 1380), fill=RULE, width=2)
    if data.get("note"):
        pen.text((80, 1445), str(data["note"]), font=font(26), fill=GREY)
    image.save(out)


def main(argv):
    font_file = None
    if "--font" in argv:
        i = argv.index("--font")
        font_file = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            draw(json.load(handle), argv[1], font_file)
    except (OSError, ValueError) as error:
        print("BLOCKED/INCOMPLETE:", error)
        return 1
    print("Saved", argv[1], "- open it, check wrapping and attach it inline.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
