#!/usr/bin/env python3
"""Draw the one-page brand voice as a PNG (one tall page, 2400 x 3394).

  python3 render_page.py page.json page.png [--font FILE] [--bold FILE] [--force]

page.json holds finished words only. Every key below is needed unless it says optional.
{
 "lang": "ja" or "en",
 "brand": "...", "date": "...", "status": "draft" or "approved ..." in the page's language,
 "phrase": "...", "too_safe": "...", "too_far": "...",
 "strategy": {"reader": "...", "positioning": "...", "benefit": "...", "speaker": "..."},
 "contrasts": [{"rule": "We're X, never Y", "ours": "...", "wrong": "..."}, three of them],
 "situations": {"good": {"shift": "...", "line": "..."}, "bad": {...}, "act": {...}},
 "writers": {"who": "...", "endings": "...", "use": "...", "avoid": "..."},
 "pieces": [["whose, and where", "what we take"], two or three],
 "rival_test": "...", "open": "...",
 "theme": optional {"ink": "#111111", "bg": "#ffffff", "accent": "#...", "reason": "why these fit this brand"}
}
Needs Pillow and a font that has the page's language. Prints what to shorten when a box is too full.
Colours without a reason fall back to grey.
"""
import argparse, json, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "scripts"))
try:
    from render_chat_sheet import holds_together
except ImportError:  # the file was fetched alone
    def holds_together(tokens, i):
        return tokens[i] in "、。，．,.」』）!?！？)ー…%：:;" or tokens[i - 1] in "（(「『"

W, H, M = 2400, 3394, 120
WORDS = {
 "ja": dict(kind="ブランドの声", safe="おとなしすぎる", far="やりすぎ", strat="戦略から",
  s=("読む人と、その場面", "ポジショニング", "ベネフィット", "話している人"),
  con="3つの線引き", ours="うちの書き方", wrong="うちではない", sit="同じ声で、別の日",
  t=("いい知らせ", "悪い知らせ", "動いてもらう"), wri="書く人みんなが守ること",
  w=("主語", "文の終わり", "使う言葉", "使わない言葉"), pie="元にした本物の文章",
  test="競合の文で試した結果", open="まだ決まっていないこと"),
 "en": dict(kind="Brand voice", safe="Too safe", far="Too far", strat="From the strategy",
  s=("Reader, and the moment", "Positioning", "Benefit", "Who is speaking"),
  con="Three contrasts", ours="Our way", wrong="Not us", sit="Same voice, another day",
  t=("Good news", "Bad news", "Asking someone to act"), wri="For every writer",
  w=("Who speaks", "Sentences", "Words we use", "Words we don't"), pie="The real pieces it comes from",
  test="Rival test", open="Still open"),
}


def check(d):
    """Return what is missing or out of bounds. An empty list means the data may be drawn."""
    bad = []
    def need(value, name):
        if not isinstance(value, str) or not value.strip() or re.fullmatch(r"(?i)\s*(tbd|todo|未入力|[.…ー—\-]+|<[^>]*>)\s*", value):
            bad.append(name + ": empty")
    for k in ("brand", "date", "status", "phrase", "too_safe", "too_far", "rival_test", "open"):
        need(d.get(k), k)
    for group, keys in (("strategy", ("reader", "positioning", "benefit", "speaker")),
                        ("writers", ("who", "endings", "use", "avoid"))):
        for k in keys:
            need((d.get(group) or {}).get(k), group + "." + k)
    contrasts = d.get("contrasts") or []
    if len(contrasts) != 3:
        bad.append("contrasts: exactly three are needed, %d given" % len(contrasts))
    for n, c in enumerate(contrasts, 1):
        for k in ("rule", "ours", "wrong"):
            need(c.get(k), "contrasts %d %s" % (n, k))
        if c.get("ours") and c.get("ours") == c.get("wrong"):
            bad.append("contrasts %d: both lines are the same" % n)
    for s in ("good", "bad", "act"):
        for k in ("shift", "line"):
            need(((d.get("situations") or {}).get(s) or {}).get(k), "situations.%s.%s" % (s, k))
    pieces = d.get("pieces") or []
    if not 1 <= len(pieces) <= 3:
        bad.append("pieces: name the one to three pieces that were picked")
    for n, p in enumerate(pieces, 1):
        if not isinstance(p, (list, tuple)) or len(p) != 2:
            bad.append("pieces %d: give whose it is, and what we take" % n)
        else:
            need(p[0], "pieces %d whose" % n); need(p[1], "pieces %d take" % n)
    phrase = d.get("phrase") or ""
    if d.get("lang") == "en" and not 2 <= len(phrase.split()) <= 5:
        bad.append("phrase: two to five words")
    if d.get("lang", "ja") == "ja" and len(re.sub(r"[、。\s]", "", phrase)) > 18:
        bad.append("phrase: too long to be remembered (about 15 characters)")
    if d.get("lang", "ja") not in WORDS:
        bad.append("lang: ja or en. For another language add its labels to WORDS")
    return bad


def find(style, sample):
    lang = ":lang=ja" if re.search(r"[぀-ヿ一-鿿]", sample) else ""
    out = subprocess.check_output(["fc-match", "-f", "%{file}\n%{index}", "sans" + style + lang], text=True)
    path, _, index = out.partition("\n")
    return path, int(index or 0)


def draw(d, regular, bold):
    L = WORDS[d.get("lang", "ja")]
    theme = d.get("theme") or {}
    theme = theme if str(theme.get("reason", "")).strip() else {}
    bg, ink, accent = theme.get("bg", "#ffffff"), theme.get("ink", "#1a1a1a"), theme.get("accent", "#1a1a1a")
    soft, grey, rule = "#f2f2f2", "#626262", "#c4c4c4"
    everything = json.dumps(d, ensure_ascii=False) + "".join(str(v) for v in L.values())
    faces = {}
    def font(size, b=False):
        if (size, b) not in faces:
            path, index = (bold if b else regular)
            faces[size, b] = ImageFont.truetype(path, size, index=index)
        return faces[size, b]
    fake = bold == regular  # no bold cut on this machine: thicken the strokes a little
    probe = font(40); blank = bytes(probe.getmask(chr(0x10ffff)))
    lost = sorted({c for c in everything if not c.isspace() and ord(c) > 32 and bytes(probe.getmask(c)) == blank})
    if lost:
        raise SystemExit("This font lacks: " + " ".join(lost[:20]) + ". Give one that has them with --font.")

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

    def fill(text, ft, width):
        lines = []
        for para in text.split("\n"):
            tokens = re.findall(r"[A-Za-z0-9’'\-]+|.", para)
            runs = []
            for i, t in enumerate(tokens):
                if i and holds_together(tokens, i): runs[-1] += t
                else: runs.append(t)
            line = ""
            for r in runs:
                if line and ft.getlength((line + r).rstrip()) > width:
                    lines.append(line.rstrip()); line = r.lstrip()
                else: line += r
            lines.append(line.rstrip())
        return lines

    def attempt(z):
        img = Image.new("RGB", (W, H), bg); g = ImageDraw.Draw(img)
        def put(x, y, width, text, size, colour=ink, b=False, lead=1.5):
            ft = font(size, b)
            for l in wrap(text, ft, width):
                g.text((x, y), l, font=ft, fill=colour, stroke_width=(max(1, size // 40) if b and fake else 0), stroke_fill=colour)
                y += int(size * lead)
            return y
        small, label = int(z * .84), int(z * .8)
        inner = W - 2 * M
        def heading(y, text):
            g.rectangle((M, y, W - M, y + 5), fill=ink)
            return put(M, y + 24, inner, text, int(z * .95), ink, True) + 10
        # head
        g.text((M, 84), d["brand"] + "  " + L["kind"], font=font(small, True), fill=ink, stroke_width=1 if fake else 0)
        right = d["status"] + "  " + d["date"]
        g.text((W - M - font(small).getlength(right), 84), right, font=font(small), fill=grey)
        big = 150
        while big > 96 and len(wrap(d["phrase"], font(big, True), inner)) > 1: big -= 6
        y = put(M, 170, inner, d["phrase"], big, accent, True, 1.3) + 24
        half = (inner - 80) // 2
        a = put(M, y, half, L["safe"], label, grey); b_ = put(M + half + 80, y, half, L["far"], label, grey)
        y = max(put(M, a, half, d["too_safe"], small), put(M + half + 80, b_, half, d["too_far"], small)) + 34
        # strategy
        y = heading(y, L["strat"])
        keys = ("reader", "positioning", "benefit", "speaker")
        for r in (0, 2):
            ends = []
            for c in (0, 1):
                x = M + c * (half + 80)
                e = put(x, y, half, L["s"][r + c], label, grey)
                ends.append(put(x, e, half, d["strategy"][keys[r + c]], z))
            y = max(ends) + 18
        y += 16
        # contrasts
        y = heading(y, L["con"])
        rw = int(inner * .27); cw = (inner - rw - 120) // 2
        x1, x2 = M + rw + 60, M + rw + 60 + cw + 60
        put(x1, y, cw, L["ours"], label, grey); y = put(x2, y, cw, L["wrong"], label, grey) + 6
        for n, c in enumerate(d["contrasts"]):
            if n: g.rectangle((M, y, W - M, y + 2), fill=rule); y += 22
            y = max(put(M, y, rw, c["rule"], z, accent, True),
                    put(x1, y, cw, c["ours"], z), put(x2, y, cw, c["wrong"], z, grey)) + 18
        y += 16
        # situations
        y = heading(y, L["sit"])
        tw = (inner - 120) // 3; pad = 36
        def situation(x, y0, name, s, paint=True):
            e = put(x + pad, y0 + 28, tw - 2 * pad, name, z, accent, True)
            e = put(x + pad, e + 4, tw - 2 * pad, s["shift"], small, grey)
            return put(x + pad, e + 12, tw - 2 * pad, s["line"], z) + 28
        top = y
        cells = [(M + i * (tw + 60), L["t"][i], d["situations"][k]) for i, k in enumerate(("good", "bad", "act"))]
        bottom = max(situation(x, top, n, s) for x, n, s in cells)
        for x, n, s in cells:
            g.rectangle((x, top, x + tw, bottom), fill=soft)
            situation(x, top, n, s)
        y = bottom + 44
        # writers and pieces
        start = y
        def block(x, text):
            g.rectangle((x, start, x + half, start + 5), fill=ink)
            return put(x, start + 24, half, text, int(z * .95), ink, True) + 10
        yl = block(M, L["wri"]); lw = int(half * .3)
        for name, k in zip(L["w"], ("who", "endings", "use", "avoid")):
            yl = max(put(M, yl, lw - 20, name, label, grey), put(M + lw, yl, half - lw, d["writers"][k], small)) + 8
        x = M + half + 80; yr = block(x, L["pie"])
        for n, (who, take) in enumerate(d["pieces"], 1):
            yr = put(x, yr, half, "%d  %s" % (n, who), small, ink, True)
            yr = put(x, yr, half, take, small) + 10
        y = max(yl, yr) + 28
        # foot
        g.rectangle((M, y, W - M, y + 2), fill=rule); y += 22
        fw = int(inner * .27)
        for name, k in ((L["test"], "rival_test"), (L["open"], "open")):
            y = max(put(M, y, fw, name, label, grey), put(M + fw + 60, y, inner - fw - 60, d[k], small)) + 8
        return img, y

    for z in range(54, 41, -2):
        img, end = attempt(z)
        if end <= H - 70:
            return img, z
    # name the boxes that are furthest over the room they have (Japanese characters, or half a letter each)
    size = lambda v: len(v) if re.search(r"[぀-ヿ一-鿿]", v) else len(v) // 2
    boxes = [("too_safe", d["too_safe"], 40), ("too_far", d["too_far"], 40)]
    boxes += [("strategy." + k, v, 60) for k, v in d["strategy"].items() if k in ("reader", "positioning", "benefit", "speaker")]
    for n, c in enumerate(d["contrasts"], 1):
        boxes += [("contrasts %d rule" % n, c["rule"], 25), ("contrasts %d ours" % n, c["ours"], 40), ("contrasts %d wrong" % n, c["wrong"], 40)]
    for k, v in d["situations"].items():
        boxes += [("situations.%s.shift" % k, v["shift"], 30), ("situations.%s.line" % k, v["line"], 50)]
    boxes += [("writers." + k, v, 30) for k, v in d["writers"].items()]
    boxes += [("pieces %d %s" % (n, w), v, 25) for n, p in enumerate(d["pieces"], 1) for w, v in zip(("whose", "take"), p)]
    boxes += [(k, d[k], 70) for k in ("rival_test", "open")]
    over = sorted(((size(v) - room, name) for name, v, room in boxes if size(v) > room), reverse=True)[:6]
    raise SystemExit("NOT DRAWN. The page is about %d%% too full. Shorten these first: %s. A page that has to be small print isn't read."
                     % (max(1, round((end - H + 70) * 100 / H)), ", ".join("%s (%d over)" % (n, o) for o, n in over) or "the longest boxes"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data"); p.add_argument("out"); p.add_argument("--font"); p.add_argument("--bold")
    p.add_argument("--force", action="store_true", help="draw over a picture that is already there")
    a = p.parse_args()
    d = json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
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
    print("Saved %s. Smallest main text %d px on a 2400 px wide page. Open it and read every box." % (a.out, z))
    if not str((d.get("theme") or {}).get("reason", "")).strip():
        print("Grey, because no brand colours with a reason were given.")


if __name__ == "__main__":
    main()
