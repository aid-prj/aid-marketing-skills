#!/usr/bin/env python3
"""Draw the brand voice as one horizontal slide (16:9), and a second slide behind it for the people who write.

  python3 render_page.py page.json page.png [--back behind.png] [--font FILE] [--bold FILE] [--fetch-font] [--force]

page.json holds finished words only. Every key is needed unless it says optional.
{
 "lang": "ja" or "en", "brand": "...", "date": "...", "status": "draft" or "approved" in the page's language,
 "reader": "...", "difference": "...", "benefit": "...",          from the strategy, one short line each
 "personality": "...",                                            who this would be as a person, from the brand sheet
 "phrase": "...",                                                 the voice in a few words
 "contrasts": [{"rule": "We're X", "never": "never Y", "ours": "...", "wrong": "the same message as others write it"}, three of them],
 "situations": {"good": "...", "bad": "...", "act": "..."},       one text each, ready to send
 "back": {"positioning": "...", "too_safe": "...", "too_far": "...", "who": "...", "stands_by": "what this person takes on, and what they'd never say to get out of it",
          "endings": "how polite, and how sentences end",
          "use": "...", "avoid": "...", "good": "...", "bad": "...", "act": "...",
          "pieces": [["whose, and where", "what we take"], one to three], "rival_test": "whose lines, how many got through, who read them", "open": "..."},
 "theme": optional {"ink": "#111111", "bg": "#ffffff", "accent": "#...", "panel": "#...", "reason": "why these fit this brand"}
}
Put \\n where a reader would pause, in any language. Japanese lines break only after 、 or 。 or there. A line that doesn't fit is refused, never squeezed:
the slide has to be read at a glance, so the type keeps its size and the words get fewer.
Needs Pillow and a real text face with its own bold. --fetch-font gets Noto Sans JP (SIL Open Font License) once.
"""
import argparse, json, pathlib, re, subprocess, urllib.request
from PIL import Image, ImageDraw, ImageFont

W, H, M, GAP = 1920, 1080, 80, 56
COL = (W - 2 * M - 2 * GAP) // 3
NOTO = "https://raw.githubusercontent.com/google/fonts/main/ofl/notosansjp/NotoSansJP%5Bwght%5D.ttf"
# faces with a drawn bold that read well small. Fallback faces (IPA, WenQuanYi, Unifont, Droid) are left out on purpose.
FACES = {"ja": ("Noto Sans JP", "Noto Sans CJK JP", "Source Han Sans JP", "Hiragino Sans", "BIZ UDPGothic", "Yu Gothic", "Meiryo"),
         "en": ("Inter", "Noto Sans", "Source Sans 3", "Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans")}
WORDS = {
 "ja": dict(title="{}の話し方", strat=("相手", "ほかとの違い", "相手が得ること"), person="人にたとえると", voice="話し方をひと言で", ours="こう書く", wrong="こう書かない",
  t=("いい知らせ", "悪い知らせ", "お願い"), pieces="手本にした文章",
  btitle="{}の話し方　書く人のための決まり", b=(("positioning", "ポジショニング"), ("too_safe", "無難すぎる文"), ("too_far", "やりすぎた文"),
  ("who", "主語"), ("stands_by", "引き受けること"), ("endings", "丁寧さと文の形"), ("use", "使う言葉"), ("avoid", "使わない言葉"), ("good", "いい知らせ"), ("bad", "悪い知らせ"), ("act", "お願い"), ("rival_test", "他社の文と比べて"), ("open", "まだ書けないこと"))),
 "en": dict(title="How {} talks", strat=("For", "Unlike others", "They get"), person="As a person", voice="The voice in a phrase", ours="We write", wrong="We don’t write",
  t=("Good news", "Bad news", "Asking"), pieces="Learned from",
  btitle="How {} talks: rules for writers", b=(("positioning", "Positioning"), ("too_safe", "Too safe"), ("too_far", "Too far"),
  ("who", "Who speaks"), ("stands_by", "Stands behind"), ("endings", "How polite"), ("use", "Words we use"), ("avoid", "Words we don’t"), ("good", "Good news"), ("bad", "Bad news"), ("act", "Asking"), ("rival_test", "Rivals’ lines"), ("open", "Can’t say yet"))),
}
FRONT = ("brand", "date", "status", "reader", "difference", "benefit", "personality", "phrase")


def check(d):
    """Return what is missing or out of bounds. An empty list means the data may be drawn."""
    bad = []
    def need(v, name):
        if not isinstance(v, str) or not v.strip() or re.fullmatch(r"(?i)\s*(tbd|todo|未入力|[.…ー—\-]+|<[^>]*>)\s*", v):
            bad.append(name + ": empty")
    if d.get("lang") not in WORDS:
        bad.append("lang: ja or en. For another language add its labels to WORDS")
    for k in FRONT: need(d.get(k), k)
    cs = d.get("contrasts") or []
    if len(cs) != 3: bad.append("contrasts: exactly three are needed, %d given" % len(cs))
    for n, c in enumerate(cs, 1):
        for k in ("rule", "never", "ours", "wrong"): need(c.get(k), "contrasts %d %s" % (n, k))
        if c.get("ours") and c.get("ours") == c.get("wrong"): bad.append("contrasts %d: both lines are the same" % n)
    for k in ("good", "bad", "act"): need((d.get("situations") or {}).get(k), "situations." + k)
    b = d.get("back") or {}
    for k, _ in WORDS["en"]["b"]: need(b.get(k), "back." + k)
    ps = b.get("pieces") or []
    if not 1 <= len(ps) <= 3 or any(not isinstance(p, (list, tuple)) or len(p) != 2 for p in ps):
        bad.append("back.pieces: one to three pairs of whose it is and what we take")
    phrase = str(d.get("phrase") or "")
    if d.get("lang") == "en" and not 2 <= len(phrase.split()) <= 5: bad.append("phrase: two to five words")
    if d.get("lang") == "ja" and len(re.sub(r"[、。\s]", "", phrase)) > 15: bad.append("phrase: too long to be remembered (15 characters at most)")
    return bad


def faces(lang, args):
    """Two loaders, regular and bold. A variable font serves both."""
    if args.font:
        reg, bold = args.font, args.bold or args.font
    else:
        cache = pathlib.Path.home() / ".cache" / "brand-voice-page" / "NotoSansJP.ttf"
        reg = bold = None
        for name in FACES[lang]:
            got = []
            for style in ("Regular", "Bold"):
                try:
                    out = subprocess.check_output(["fc-match", "-f", "%{family}\n%{file}\n%{style}", name + ":style=" + style], text=True).split("\n")
                except (OSError, subprocess.CalledProcessError):
                    out = ["", "", ""]
                if name.lower() in out[0].lower() and style.lower() in out[2].lower(): got.append(out[1])
            if len(got) == 2 and got[0] != got[1]: reg, bold = got; break
        if not reg and args.fetch_font and not cache.exists():
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_bytes(urllib.request.urlopen(NOTO, timeout=120).read())
        if not reg and cache.exists(): reg = bold = str(cache)
        if not reg:
            raise SystemExit("NOT DRAWN. No readable %s text face with its own bold on this machine. Run again with --fetch-font (Noto Sans JP, open licence), "
                             "or name one with --font and --bold. Don't fall back to a system stand-in: it is what makes a page hard to read." % lang)
    def load(path, weight, size):
        f = ImageFont.truetype(path, size)
        try: f.set_variation_by_axes([weight])
        except (OSError, AttributeError, NotImplementedError): pass
        return f
    store = {}
    def font(size, b=False):
        if (size, b) not in store: store[size, b] = load(bold if b else reg, 700 if b else 400, size)
        return store[size, b]
    return font


class Page:
    def __init__(self, d, font):
        t = d.get("theme") or {}
        t = t if str(t.get("reason", "")).strip() else {}
        self.bg, self.ink, self.accent, self.panel = (t.get(k, v) for k, v in (("bg", "#ffffff"), ("ink", "#141414"), ("accent", "#141414"), ("panel", "#f1f1f1")))
        self.grey, self.rule, self.ja, self.font = "#505050", "#cfcfcf", d["lang"] == "ja", font
        self.img = Image.new("RGB", (W, 6000), self.bg); self.g = ImageDraw.Draw(self.img); self.wide = []

    def lines(self, text, ft, width):
        out = []
        for para in text.split("\n"):
            bits = [b for b in (re.findall(r"[^、。！？]*[、。！？]+[」）]*|[^、。！？]+$", para) if self.ja else re.findall(r"\S+\s*", para))]
            line = ""
            for b in bits:
                if line and ft.getlength((line + b).rstrip()) > width: out.append(line.rstrip()); line = b
                else: line += b
            out.append(line.rstrip())
        return out

    def put(self, x, y, width, text, size, colour=None, b=False, lead=1.5):
        ft = self.font(size, b)
        for l in self.lines(text, ft, width):
            if ft.getlength(l) > width: self.wide.append("%s (%d%% too long)" % (l, round(ft.getlength(l) * 100 / width - 100) or 1))
            self.g.text((x, y), l, font=ft, fill=colour or self.ink); y += round(size * lead)
        return y

    def label(self, x, y, text, size=24, colour=None):
        self.g.text((x, y), text, font=self.font(size, True), fill=colour or self.grey)
        return y + round(size * 1.55)

    def line(self, y, thick=2, colour=None, x=M, width=W - 2 * M):
        self.g.rectangle((x, y, x + width, y + thick), fill=colour or self.rule)

    def done(self, y, what, room=H - 44):
        if self.wide:
            raise SystemExit("NOT DRAWN (%s). These lines don't fit. Say it in fewer words, or put \\n where a reader would pause:\n - %s" % (what, "\n - ".join(self.wide)))
        if y > room:
            raise SystemExit("NOT DRAWN (%s). About %d lines too many for one slide. Cut words. The type stays as it is." % (what, -(-(y - room) // 44)))
        return self.img.crop((0, 0, W, H))


def front(d, font, air=0):
    L, p = WORDS[d["lang"]], Page(d, font)
    xs = [M + i * (COL + GAP) for i in range(3)]
    right = d["status"] + "  " + d["date"]
    p.g.text((W - M - font(22).getlength(right), 66), right, font=font(22), fill=p.grey)
    p.put(M, 40, W // 2, L["title"].format(d["brand"]), 44, None, True)
    # what the strategy decided
    y = max(p.put(x, p.label(x, 122, n), COL, d[k], 28, None, False, 1.4) for x, n, k in zip(xs, L["strat"], ("reader", "difference", "benefit"))) + 18
    # the person, and the way that person talks: read first
    top, left = y, COL + GAP
    for paint in (False, True):
        if paint: p.g.rectangle((0, top, W, bottom), fill=p.panel)
        a = p.put(M, p.label(M, top + 22, L["person"]) + 4, left - 20, d["personality"], 36, None, True, 1.45)
        big = 76
        room = W - M - xs[1]
        while big > 60 and max(font(big, True).getlength(l) for l in d["phrase"].split("\n")) > room: big -= 2
        b = p.put(xs[1], p.label(xs[1], top + 22, L["voice"]) - 2, room, d["phrase"], big, p.accent, True, 1.3)
        bottom = max(a, b) + 20
    # three contrasts, side by side
    y = bottom + 28 + air
    ends = [p.put(x, p.put(x, y, COL, "%d  %s" % (n, c["rule"]), 38, p.accent, True, 1.4), COL, c["never"], 26, p.grey) for n, (x, c) in enumerate(zip(xs, d["contrasts"]), 1)]
    y = max(ends) + 8 + air
    y = max(p.put(x, p.label(x, y, L["ours"], 24, p.ink), COL, c["ours"], 33, None, False, 1.45) for x, c in zip(xs, d["contrasts"])) + 10
    y = max(p.put(x, p.label(x, y, L["wrong"]), COL, c["wrong"], 26, p.grey, False, 1.45) for x, c in zip(xs, d["contrasts"])) + 16 + air
    # the same voice on three different days
    p.line(y, 3, p.ink); y += 20 + air
    y = max(p.put(x, p.label(x, y, n, 28, p.ink), COL, d["situations"][k], 31, None, False, 1.45) for x, n, k in zip(xs, L["t"], ("good", "bad", "act")))
    rows = {"contrasts, our lines": [c["ours"] for c in d["contrasts"]], "contrasts, wrong lines": [c["wrong"] for c in d["contrasts"]], "situations": list(d["situations"].values())}
    sizes = {"contrasts, our lines": 33, "contrasts, wrong lines": 26, "situations": 31}
    tall = [k for k, v in rows.items() if max(len(p.lines(t, font(sizes[k]), COL)) for t in v) > 2]
    img = p.done(y, "slide" + (", more than two lines in: " + "; ".join(tall) if tall else ""))
    spare = (H - 56 - y) // 4
    return front(d, font, min(spare, 18)) if not air and spare > 4 else img


def back(d, font):
    L, p, b = WORDS[d["lang"]], Page(d, font), d["back"]
    p.put(M, 48, W - 2 * M, L["btitle"].format(d["brand"]), 40, None, True)
    right = d["status"] + "  " + d["date"]
    p.g.text((W - M - font(22).getlength(right), 66), right, font=font(22), fill=p.grey)
    names, half = dict(L["b"]), (W - 2 * M - 90) // 2
    y = p.put(M, p.label(M, 136, names["positioning"]), W - 2 * M, b["positioning"], 32) + 20
    p.line(y, 3, p.ink); y += 28
    def column(x, y, groups):
        for n, g in enumerate(groups):
            if n: p.line(y + 4, 2, None, x, half); y += 26
            for name, text in g:
                p.g.text((x, y + 9), name, font=font(24, True), fill=p.grey)
                who, _, take = text.partition("\0")  # whose piece it is stands in bold above what we take
                if take: y = p.put(x + 240, y, half - 240, who, 28, None, True, 1.4)
                y = p.put(x + 240, y, half - 240, take or text, 30, None, False, 1.4) + 8
        return y
    pick = lambda *ks: [(names[k], b[k]) for k in ks]
    l = column(M, y, [pick("too_safe", "too_far"), pick("who", "stands_by", "endings", "use", "avoid")])
    pieces = [(L["pieces"] if not i else "", who + "\0" + take) for i, (who, take) in enumerate(b["pieces"])]
    r = column(M + half + 90, y, [pick("good", "bad", "act"), pieces, pick("rival_test", "open")])
    return p.done(max(l, r), "slide behind, %s column" % ("left" if l > r else "right"))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("data"); a.add_argument("out"); a.add_argument("--back"); a.add_argument("--font"); a.add_argument("--bold")
    a.add_argument("--fetch-font", action="store_true", help="download Noto Sans JP once if no good face is installed")
    a.add_argument("--force", action="store_true", help="draw over a picture that is already there")
    a = a.parse_args()
    d = json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
    faults = check(d)
    if faults: raise SystemExit("NOT DRAWN. Mend these:\n" + "\n".join(" - " + f for f in faults))
    for o in (a.out, a.back):
        if o and pathlib.Path(o).exists() and not a.force: raise SystemExit(o + " exists already. Choose a new name, or add --force to draw over it.")
    font = faces(d["lang"], a)
    probe = font(40); blank = bytes(probe.getmask(chr(0x10ffff)))
    lost = sorted({c for c in json.dumps(d, ensure_ascii=False) if not c.isspace() and ord(c) > 32 and bytes(probe.getmask(c)) == blank})
    if lost: raise SystemExit("This font lacks: " + " ".join(lost[:20]) + ". Give one that has them with --font.")
    pages = [(front(d, font), a.out)] + ([(back(d, font), a.back)] if a.back else [])
    for img, o in pages: img.save(o)
    print("Saved %s. Now look at it at half size and read every line." % ", ".join(o for _, o in pages))
    if not str((d.get("theme") or {}).get("reason", "")).strip(): print("Black and grey, because no brand colours with a reason were given.")


if __name__ == "__main__":
    main()
