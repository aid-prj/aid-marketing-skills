#!/usr/bin/env python3
"""Draw one step's output as a horizontal 16:9 slide (2560 x 1440 PNG).

  python3 scripts/render_slide.py slide.json slide.png [--font FILE] [--bold FILE] [--force]

The data holds finished words only, in one language. Rules and every layout: templates/slide.md.
Each skill's own shape is its template/slide.json. Keys that start with "_" are notes to the writer.
{
 "lang": "ja" or "en", "layout": "statement" | "boxes" | "table" | "flow" | "map",
 "kind": name of the output, "title": what was decided, in one sentence, "brand": "...", "date": "...",
 "statement": "...",                                             (statement)
 "boxes": [["box name", "text"], ...],                           (boxes; optional beside statement and map)
 "table": {"head": ["...", ...], "rows": [["...", ...], ...]},   (table)
 "steps": [["step name", "text"], ...],                          (flow)
 "map": {"x": {"low": "...", "high": "..."}, "y": {"low": "...", "high": "..."},
         "points": [{"name": "...", "x": 0-10, "y": 0-10, "role": "other" | "now" | "aim"}]},   (map)
 "takeaway": optional, the one line to remember, "credit": optional,
 "theme": optional {"bg", "ink", "accent", "reason": why these fit this brand}
}
Needs Pillow and a font that has the language. Says what to shorten when the slide is too full.
Colours without a reason fall back to grey.
"""
import argparse, json, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
try:
    from render_chat_sheet import holds_together
except ImportError:  # the file was fetched alone
    def holds_together(tokens, i):
        return tokens[i] in "、。，．,.」』）!?！？)ー…%：:;" or tokens[i - 1] in "（(「『"

W, H, M, S = 1920, 1080, 80, 4 / 3          # drawn on a 1920 x 1080 grid, saved at 4/3 of it
SMALLEST, LARGEST = 24, 34                  # body text on the grid; under 24 isn't read on a slide
LAYOUTS = ("statement", "boxes", "table", "flow", "map")
CJK = re.compile(r"[぀-ヿ一-鿿]")


def words(value, path=""):
    """Every word that will be drawn, with where it sits."""
    if isinstance(value, dict):
        for k, v in value.items():
            if not k.startswith("_") and k not in ("theme", "lang", "layout", "role", "date"):
                yield from words(v, path + "." + k if path else k)
    elif isinstance(value, list):
        for i, v in enumerate(value, 1):
            yield from words(v, "%s %d" % (path, i))
    elif isinstance(value, str):
        yield path, value


def check(d):
    """Return what is missing or out of bounds. An empty list means the data may be drawn."""
    bad = []
    lang, layout = d.get("lang"), d.get("layout")
    if lang not in ("ja", "en"):
        bad.append("lang: ja or en")
    if layout not in LAYOUTS:
        return bad + ["layout: one of " + ", ".join(LAYOUTS)]
    for k in ("kind", "title", "brand", "date"):
        if not str(d.get(k) or "").strip():
            bad.append(k + ": empty")
    pairs = lambda v: isinstance(v, list) and all(isinstance(p, list) and len(p) == 2 for p in v)
    if layout == "statement" and not str(d.get("statement") or "").strip():
        bad.append("statement: empty")
    if layout == "boxes" and not d.get("boxes"):
        bad.append("boxes: empty")
    if d.get("boxes") and not (pairs(d["boxes"]) and len(d["boxes"]) <= 8):
        bad.append("boxes: up to eight pairs of name and text")
    if layout == "flow" and not (pairs(d.get("steps")) and 2 <= len(d["steps"]) <= 8):
        bad.append("steps: two to eight pairs of name and text")
    if layout == "table":
        t = d.get("table") or {}
        head, rows = t.get("head") or [], t.get("rows") or []
        if not (2 <= len(head) <= 6 and rows and all(isinstance(r, list) and len(r) == len(head) for r in rows)):
            bad.append("table: two to six columns, at least one row, every row as wide as the head")
    if layout == "map":
        m = d.get("map") or {}
        for axis in ("x", "y"):
            for end in ("low", "high"):
                if not str((m.get(axis) or {}).get(end) or "").strip():
                    bad.append("map.%s.%s: empty" % (axis, end))
        points = m.get("points") or []
        if len(points) < 2 or any(not isinstance(p, dict) or not str(p.get("name") or "").strip()
                                  or not all(isinstance(p.get(k), (int, float)) and 0 <= p[k] <= 10 for k in ("x", "y"))
                                  for p in points):
            bad.append("map.points: two or more, each with a name and x and y from 0 to 10")
    for where, text in words(d):
        if not text.strip() or re.fullmatch(r"(?i)\s*(tbd|todo|未入力|[.…ー—\-]+|<[^>]*>)\s*", text):
            bad.append(where + ": empty or a placeholder")
        elif where == "brand" or where == "credit":
            continue
        elif lang == "en" and CJK.search(text):
            bad.append(where + ": Japanese on an English slide. One language per slide")
        elif lang == "ja" and len(text) > 24 and not CJK.search(text):
            bad.append(where + ": English on a Japanese slide. One language per slide")
    return bad


def find(style, sample):
    lang = ":lang=ja" if CJK.search(sample) else ""
    out = subprocess.check_output(["fc-match", "-f", "%{file}\n%{index}", "sans" + style + lang], text=True)
    path, _, index = out.partition("\n")
    return path, int(index or 0)


def fill(text, ft, width):
    lines = []
    for para in str(text).split("\n"):
        tokens = re.findall(r"[A-Za-z0-9¥$%.,’'\-]+|.", para)
        runs = []
        for i, t in enumerate(tokens):
            if i and holds_together(tokens, i): runs[-1] += t
            else: runs.append(t)
        line = ""
        for r in runs:
            if line and ft.getlength((line + r).rstrip()) > width:
                lines.append(line.rstrip()); line = r.lstrip()
            else: line += r
            while len(line) > 1 and ft.getlength(line.rstrip()) > width:   # one run wider than its box
                n = len(line) - 1
                while n > 1 and ft.getlength(line[:n]) > width: n -= 1
                lines.append(line[:n]); line = line[n:]
        lines.append(line.rstrip())
    return lines


def wrap(text, ft, width):
    lines = fill(text, ft, width)
    # one or two characters alone on the last line: take a little more down from the line above
    for tighter in range(1, 9):
        if len(lines) < 2 or len(re.sub(r"[。、.,!?！？）」)]", "", lines[-1])) > 2:
            break
        closer = fill(text, ft, width * (1 - tighter * .03))
        if len(closer) > len(lines):
            break
        lines = closer
    return lines


def draw(d, regular, bold):
    theme = d.get("theme") or {}
    theme = theme if str(theme.get("reason", "")).strip() else {}
    bg, ink, accent = theme.get("bg", "#ffffff"), theme.get("ink", "#1a1a1a"), theme.get("accent", "#1a1a1a")
    grey, rule = "#5a5a5a", "#c4c4c4"
    tint = tuple(int(a * .08 + b * .92) for a, b in zip(*[[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (accent, bg)]))
    faces = {}
    def font(size, b=False):
        if (size, b) not in faces:
            path, index = bold if b else regular
            faces[size, b] = ImageFont.truetype(path, round(size * S), index=index)
        return faces[size, b]
    fake = bold == regular  # no bold cut on this machine: thicken the strokes a little
    probe = font(40); blank = bytes(probe.getmask(chr(0x10ffff)))
    lost = sorted({c for _, t in words(d) for c in t if ord(c) > 32 and not c.isspace() and bytes(probe.getmask(c)) == blank})
    if lost:
        raise SystemExit("This font lacks: " + " ".join(lost[:20]) + ". Give one that has them with --font.")

    def attempt(z):
        img = Image.new("RGB", (round(W * S), round(H * S)), bg); g = ImageDraw.Draw(img)
        faults = []
        width = lambda t, size, b=False: max(font(size, b).getlength(part) for part in str(t).split("\n")) / S
        lines = lambda t, size, w, b=False: wrap(t, font(size, b), w * S)
        def put(x, y, w, t, size, colour=ink, b=False, lead=1.42, align="l"):
            for l in lines(t, size, w, b):
                dx = 0 if align == "l" else (w - width(l, size, b)) * (.5 if align == "c" else 1)
                g.text(((x + dx) * S, y * S), l, font=font(size, b), fill=colour,
                       stroke_width=(max(1, size // 40) if b and fake else 0), stroke_fill=colour)
                y += size * lead
            return y
        def tall(t, size, w, b=False): return len(lines(t, size, w, b)) * size * 1.42
        def box(x0, y0, x1, y1, outline=rule, thick=2, fill_=None):
            g.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), radius=10 * S, outline=outline, width=round(thick * S), fill=fill_)
        def line(a, b, colour=rule, thick=2):
            g.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=colour, width=round(thick * S))
        inner = W - 2 * M
        label = int(z * .82)
        # head
        put(M, 36, inner * .6, d["kind"], 24, grey, True)
        put(M, 36, inner, "%s  %s" % (d["brand"], d["date"]), 24, grey, align="r")
        line((M, 82), (W - M, 82), ink, 3)
        title = 56
        while title > 40 and len(lines(d["title"], title, inner, True)) > 1: title -= 2
        if len(lines(d["title"], title, inner, True)) > 2: faults.append("title")
        top = put(M, 102, inner, d["title"], title, ink, True, 1.32) + 28
        floor = H - 52
        if d.get("credit"):
            put(M, H - 36, inner, d["credit"], 17, grey)
        if d.get("takeaway"):
            h = tall(d["takeaway"], z + 4, inner - 56, True) + 30
            box(M, floor - h, W - M, floor, tint, 1, tint)
            put(M + 28, floor - h + 13, inner - 56, d["takeaway"], z + 4, accent, True)
            floor -= h + 24
        room = floor - top

        def grid(items, x, y, w, cols, numbered=False, arrows=False):
            """Named boxes in rows. Returns the bottom."""
            gap = 56 if arrows else 24
            bw = (w - gap * (cols - 1)) / cols
            for start in range(0, len(items), cols):
                row = items[start:start + cols]
                hs = [tall(n, label, bw - 48, True) + 8 + tall(t, z, bw - 48) for n, t in row]
                rh = max(hs) + 40
                for i, (name, text) in enumerate(row):
                    bx = x + i * (bw + gap)
                    box(bx, y, bx + bw, y + rh)
                    e = put(bx + 24, y + 18, bw - 48, name, label, grey, True) + 8
                    put(bx + 24, e, bw - 48, text, z)
                    if arrows and i < len(row) - 1:
                        ax, ay = bx + bw + 14, y + rh / 2
                        g.polygon([(ax * S, (ay - 14) * S), ((ax + 28) * S, ay * S), (ax * S, (ay + 14) * S)], fill=grey)
                y += rh + 24
            return y - 24

        layout = d["layout"]
        end = top
        if layout == "boxes":
            n = len(d["boxes"])
            end = grid(d["boxes"], M, top, inner, {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3}.get(n, 4))
        elif layout == "statement":
            big = z + 14
            h = tall(d["statement"], big, inner - 96, True) + 72
            box(M, top, W - M, top + h, accent, 3)
            put(M + 48, top + 36, inner - 96, d["statement"], big, ink, True)
            end = top + h
            if d.get("boxes"):
                end = grid(d["boxes"], M, end + 28, inner, min(len(d["boxes"]), 4))
        elif layout == "flow":
            n = len(d["steps"])
            end = grid(d["steps"], M, top, inner, n if n <= 4 else (n + 1) // 2, arrows=True)
        elif layout == "table":
            head, rows = d["table"]["head"], d["table"]["rows"]
            cells = [head] + rows
            need = [max(min(width(r[i], z), 26 * z) for r in cells) + 2 for i in range(len(head))]
            least = [min(n_, 5 * z) for n_ in need]
            free = inner - 28 * (len(head) - 1)
            spare = max(free - sum(least), 0)
            over = [n_ - l for n_, l in zip(need, least)]
            cw = [l + spare * (o / sum(over) if sum(over) else 1 / len(head)) for l, o in zip(least, over)]
            y = top
            def row(r, size, colour, first_bold):
                x, bottom = M, y
                for i, (cell, w) in enumerate(zip(r, cw)):
                    bottom = max(bottom, put(x, y + 9, w, cell, size, colour, first_bold and i == 0))
                    x += w + 28
                return bottom + 9
            line((M, y), (W - M, y), ink, 2)
            y = row(head, label, grey, False)
            line((M, y), (W - M, y), ink, 2)
            for r in rows:
                y = row(r, z, ink, True)
                line((M, y), (W - M, y))
            end = y
        else:  # map
            m = d["map"]
            side = d.get("boxes") or []
            mw = inner * .62 if side else inner
            lab, ew = int(z * .86), 230
            x0, x1 = M + ew, M + mw - ew
            y0 = top + tall(m["y"]["high"], lab, mw, True) + 6
            y1 = floor - tall(m["y"]["low"], lab, mw, True) - 6
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            line((x0, cy), (x1, cy), rule, 3); line((cx, y0), (cx, y1), rule, 3)
            put(x0, top, x1 - x0, m["y"]["high"], lab, ink, True, align="c")
            put(x0, y1 + 6, x1 - x0, m["y"]["low"], lab, ink, True, align="c")
            for key, x, align in (("low", M, "r"), ("high", x1 + 14, "l")):
                h = tall(m["x"][key], lab, ew - 14, True)
                put(x, cy - h / 2, ew - 14, m["x"][key], lab, ink, True, align=align)
            at = lambda p: (x0 + 30 + (x1 - x0 - 60) * p["x"] / 10, y1 - 30 - (y1 - y0 - 60) * p["y"] / 10)
            points = m["points"]
            now = [p for p in points if p.get("role") == "now"]
            aim = [p for p in points if p.get("role") == "aim"]
            if now and aim:
                (ax, ay), (bx, by) = at(now[0]), at(aim[0])
                n_ = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5
                if n_ > 60:
                    ux, uy = (bx - ax) / n_, (by - ay) / n_
                    ex, ey = bx - ux * 30, by - uy * 30
                    line((ax + ux * 24, ay + uy * 24), (ex, ey), accent, 4)
                    g.polygon([((ex + ux * 12) * S, (ey + uy * 12) * S), ((ex - uy * 10) * S, (ey + ux * 10) * S),
                               ((ex + uy * 10) * S, (ey - ux * 10) * S)], fill=accent)
            taken = [(at(p)[0] - 16, at(p)[1] - 16, at(p)[0] + 16, at(p)[1] + 16) for p in points]
            if now and aim:                       # names keep off the arrow too
                (ax, ay), (bx, by) = at(now[0]), at(aim[0])
                for i in range(1, 20):
                    cx_, cy_ = ax + (bx - ax) * i / 20, ay + (by - ay) * i / 20
                    taken.append((cx_ - 5, cy_ - 5, cx_ + 5, cy_ + 5))
            def clear(r):
                return r[0] >= M and r[2] <= M + mw and r[1] >= top and r[3] <= floor and all(
                    r[2] <= t[0] or r[0] >= t[2] or r[3] <= t[1] or r[1] >= t[3] for t in taken)
            for p in points:
                px, py = at(p)
                role = p.get("role", "other")
                g.ellipse(((px - 15) * S, (py - 15) * S, (px + 15) * S, (py + 15) * S),
                          fill=None if role == "aim" else (accent if role == "now" else ink),
                          outline=accent if role == "aim" else None, width=round(5 * S))
                b = role != "other"
                tw, th = width(p["name"], lab, b) + 6, lab * 1.42
                for tx, ty in ((px - tw / 2, py + 20), (px - tw / 2, py - 20 - th), (px + 24, py - th / 2),
                               (px - 24 - tw, py - th / 2)):
                    if clear((tx, ty, tx + tw, ty + th)):
                        break
                else:
                    faults.append("map point '%s' has no clear place for its name" % p["name"])
                taken.append((tx, ty, tx + tw, ty + th))
                put(tx, ty, tw + 8, p["name"], lab, accent if b else ink, b)
            end = floor
            if side:
                x, y = M + mw + 40, top
                w = W - M - x
                for name, text in side:
                    y = put(x, y, w, name, label, grey, True) + 4
                    y = put(x, y, w, text, z) + 12
                    line((x, y), (W - M, y)); y += 16
                end = max(end, y - 16)
        if end > floor + 1 or room < 200:
            faults.append("too full by about %d%%" % max(1, round((end - floor) * 100 / max(room, 1))))
        return img, faults

    for z in range(LARGEST, SMALLEST - 1, -2):
        img, faults = attempt(z)
        if not faults:
            return img, z
    longest = sorted(words(d), key=lambda item: -len(item[1]))[:4]
    raise SystemExit("NOT DRAWN: %s. Shorten these first: %s. Or split the output over two slides; small print isn't read."
                     % ("; ".join(faults), ", ".join("%s (%d characters)" % (n, len(t)) for n, t in longest)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data"); p.add_argument("out"); p.add_argument("--font"); p.add_argument("--bold")
    p.add_argument("--force", action="store_true", help="draw over a picture that is already there")
    a = p.parse_args()
    d = json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
    for optional in ("takeaway", "credit", "boxes"):
        if not d.get(optional):
            d.pop(optional, None)
    faults = check(d)
    if faults:
        raise SystemExit("NOT DRAWN. Mend these:\n" + "\n".join(" - " + f for f in faults))
    if pathlib.Path(a.out).exists() and not a.force:
        raise SystemExit(a.out + " exists already. Choose a new name, or add --force to draw over it.")
    sample = json.dumps(d, ensure_ascii=False)
    regular = (a.font, 0) if a.font else find("", sample)
    bold = (a.bold, 0) if a.bold else (regular if a.font else find(":bold", sample))
    img, z = draw(d, regular, bold)
    img.save(a.out)
    print("Saved %s (%d x %d). Smallest body text %d px on a 1920 grid. Open it and read every part." % ((a.out,) + img.size + (int(z * .82),)))
    if not str((d.get("theme") or {}).get("reason", "")).strip():
        print("Grey, because no brand colours with a reason were given.")


if __name__ == "__main__":
    main()
