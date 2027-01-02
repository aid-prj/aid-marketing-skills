#!/usr/bin/env python3
"""Brand-agnostic template-only visual render pipeline with safe-zone overlays,
exemplar comparison sheets, and automated checks.

Part of visual-template-and-token-gate v1.0.0.
Requires: Python 3.9+, Pillow (PIL), and Google Chrome / Chromium for rendering.

Usage:
  python3 template_render.py --template-id ID --data data.json --out out.png \
      --registry template_registry.json --tokens design_tokens.json [--template-root DIR]

Refuses to render if --template-id is not registered or fails token lint.
Exit codes: 0 PASS (all automated checks passed), 1 FAIL (gate failed), 2 usage/env error.
"""
import argparse
import base64
import html as html_mod
from itertools import combinations
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import token_lint  # noqa: E402


def find_chrome():
    for cand in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser", "google-chrome", "chromium"):
        p = shutil.which(cand) or (cand if os.path.isfile(cand) else None)
        if p:
            return p
    return None


def build_root_css(tokens, surface_mode="standard"):
    tokens, colors, reason = token_lint.resolve_design(tokens, surface_mode)
    # Make rationale safe as a CSS string even if it contains markup, quotes or hex codes.
    escaped = re.sub(r'[\x00-\x1f"\\<{}#]', lambda m: f"\\{ord(m[0]):x} ", reason)
    lines = [":root {", f'  --design-reason: "{escaped}";']
    for k, v in colors.items():
        if isinstance(v, str):
            lines.append(f"  --color-{k.replace('_', '-')}: {v};")
    typo = tokens.get("typography", {})
    if typo.get("primary_stack"):
        val = typo["primary_stack"]
        if isinstance(val, list):
            val = ", ".join(val)
        lines.append(f"  --font-primary: {val};")
    for k, v in tokens.get("spacing", {}).items():
        lines.append(f"  --space-{k.replace('_', '-')}: {v};")
    for k, v in tokens.get("type_scale", {}).items():
        lines.append(f"  --text-{k.replace('_', '-')}: {v};")
    lines.append("}")
    return "\n".join(lines)


class _CDP:
    def __init__(self, ws_url):
        rest = ws_url[5:]
        hostport, path = rest.split("/", 1)
        host, port = hostport.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=20)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]
        self.mid = 0

    def _recv_exact(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("CDP closed")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def call(self, method, params=None):
        self.mid += 1
        cid = self.mid
        data = json.dumps({"id": cid, "method": method, "params": params or {}}).encode()
        mask = os.urandom(4)
        hdr = bytearray([0x81])
        L = len(data)
        if L < 126:
            hdr.append(0x80 | L)
        elif L < 65536:
            hdr.append(0x80 | 126)
            hdr += struct.pack("!H", L)
        else:
            hdr.append(0x80 | 127)
            hdr += struct.pack("!Q", L)
        hdr += mask
        self.sock.sendall(bytes(hdr) + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
        while True:
            b1, b2 = self._recv_exact(2)
            op = b1 & 0x0F
            m = (b2 & 0x80) != 0
            L = b2 & 0x7F
            if L == 126:
                L = struct.unpack("!H", self._recv_exact(2))[0]
            elif L == 127:
                L = struct.unpack("!Q", self._recv_exact(8))[0]
            mk = self._recv_exact(4) if m else b""
            pl = self._recv_exact(L)
            if m:
                pl = bytes(b ^ mk[i % 4] for i, b in enumerate(pl))
            if op == 1:
                msg = json.loads(pl.decode("utf-8", "replace"))
                if msg.get("id") == cid:
                    return msg.get("result", {})

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


BROWSER_STARTUP_SECONDS = 60


def render_and_measure_dom(chrome_bin, html_path, width, height, out_png):
    # Objective: every render starts an independent browser and waits for its page,
    # including on a slow runner. The browser chooses its own debugging port.
    profile_dir = tempfile.mkdtemp(prefix="template-render-")
    try:
        with tempfile.TemporaryFile() as log:
            return _render_with_profile(chrome_bin, html_path, width, height, out_png, profile_dir, log)
    finally:
        shutil.rmtree(profile_dir, ignore_errors=True)


def _render_with_profile(chrome_bin, html_path, width, height, out_png, profile_dir, log):
    proc = subprocess.Popen([
        chrome_bin, "--headless=new", "--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
        "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
        f"--user-data-dir={profile_dir}", "--remote-debugging-port=0",
        f"--window-size={width},{height}", "about:blank"
    ], stdout=subprocess.DEVNULL, stderr=log)
    try:
        pages = []
        deadline = time.monotonic() + BROWSER_STARTUP_SECONDS
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        port_file = os.path.join(profile_dir, "DevToolsActivePort")
        while time.monotonic() < deadline:
            if proc.poll() is not None:
                break
            try:
                with open(port_file, encoding="utf-8") as f:
                    port = int(f.readline().strip())
                remaining = max(0.1, min(2.0, deadline - time.monotonic()))
                with opener.open(f"http://127.0.0.1:{port}/json", timeout=remaining) as r:
                    targets = json.loads(r.read().decode())
                if isinstance(targets, list):
                    pages = [t["webSocketDebuggerUrl"] for t in targets
                             if isinstance(t, dict) and t.get("type") == "page" and t.get("webSocketDebuggerUrl")]
                if pages:
                    break
            except Exception:
                pass
            time.sleep(0.2)
        if not pages:
            log.seek(0)
            detail = log.read().decode("utf-8", "replace").strip()[-2000:]
            status = proc.poll()
            reason = (f"browser exited with code {status}" if status is not None
                      else f"browser did not provide a page within {BROWSER_STARTUP_SECONDS} seconds")
            raise RuntimeError("Headless browser startup failed: " + reason + (". " + detail if detail else ""))
        ws_url = pages[0]
        cdp = _CDP(ws_url)
        cdp.call("Page.enable")
        cdp.call("Emulation.setDeviceMetricsOverride", {
            "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False
        })
        cdp.call("Page.navigate", {"url": "file://" + os.path.abspath(html_path)})
        time.sleep(1.5)
        js = r"""
        (() => {
          const items = [];
          for (const el of document.querySelectorAll('body *')) {
            const cs = getComputedStyle(el);
            if (cs.display === 'none' || cs.visibility === 'hidden') continue;
            const r = el.getBoundingClientRect();
            if (r.width <= 0 || r.height <= 0) continue;
            const directText = Array.from(el.childNodes)
              .filter(n => n.nodeType === 3 && n.textContent.trim().length > 0)
              .map(n => n.textContent.trim()).join(' ');
            const isImg = el.tagName === 'IMG' || el.tagName === 'SVG';
            if (directText || isImg) {
              items.append;
              items.push({
                tag: el.tagName,
                cls: (el.className || '').toString(),
                text: directText.slice(0, 80),
                isImg,
                fontSizePx: parseFloat(cs.fontSize) || 0,
                rect: {x: r.x, y: r.y, w: r.width, h: r.height, right: r.right, bottom: r.bottom}
              });
            }
          }
          return items;
        })()
        """
        dom_res = cdp.call("Runtime.evaluate", {"expression": js, "returnByValue": True})
        shot = cdp.call("Page.captureScreenshot", {"format": "png", "clip": {"x": 0, "y": 0, "width": width, "height": height, "scale": 1}})
        with open(out_png, "wb") as f:
            f.write(base64.b64decode(shot["data"]))
        cdp.close()
        return dom_res.get("result", {}).get("value", []) or []
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()


def draw_safe_zone_overlay(png_path, safe_box, exclusions, label, out_path):
    im = Image.open(png_path).convert("RGBA")
    W, H = im.size
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    x0, y0, x1, y1 = safe_box["x"], safe_box["y"], safe_box["x"] + safe_box["w"], safe_box["y"] + safe_box["h"]
    # Neutral QA marks keep crop guides distinct from brand colors.
    shade = (0, 0, 0, 90)
    if y0 > 0:
        draw.rectangle([0, 0, W, y0], fill=shade)
    if y1 < H:
        draw.rectangle([0, y1, W, H], fill=shade)
    if x0 > 0:
        draw.rectangle([0, y0, x0, y1], fill=shade)
    if x1 < W:
        draw.rectangle([x1, y0, W, y1], fill=shade)
    # Draw safe zone border
    draw.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(255, 255, 255, 255), width=4)
    draw.rectangle([x0, y0, x1 - 1, y1 - 1], outline=(0, 0, 0, 255), width=2)
    for ex in exclusions or []:
        draw.rectangle([ex["x"], ex["y"], ex["x"] + ex["w"], ex["y"] + ex["h"]], fill=(128, 128, 128, 110), outline=(0, 0, 0, 255), width=3)
    draw.rectangle([8, 8, min(W - 8, 520), 42], fill=(0, 0, 0, 210))
    draw.text((16, 16), f"{label} | safe: ({x0},{y0})-({x1},{y1})", fill=(255, 255, 255, 255))
    out = Image.alpha_composite(im, overlay).convert("RGB")
    out.save(out_path)


def build_exemplar_comparison(render_png, exemplar_paths, out_path):
    imgs = [("CANDIDATE", Image.open(render_png).convert("RGB"))]
    used = [ep for ep in exemplar_paths if os.path.isfile(ep)]
    for ep in used:
        imgs.append((os.path.basename(ep), Image.open(ep).convert("RGB")))
    target_h = 420
    pad = 24
    hdr_h = 36
    scaled = []
    for label, im in imgs:
        w, h = im.size
        nw = max(120, int(w * (target_h / float(h))))
        scaled.append((label, im.resize((nw, target_h), Image.Resampling.LANCZOS)))
    total_w = sum(im.size[0] for _, im in scaled) + pad * (len(scaled) + 1)
    canvas = Image.new("RGB", (total_w, target_h + hdr_h + pad * 2), (242, 242, 242))
    draw = ImageDraw.Draw(canvas)
    x = pad
    for label, im in scaled:
        draw.rectangle([x, pad, x + im.size[0], pad + hdr_h], fill=(0, 0, 0))
        draw.text((x + 10, pad + 10), label[:48], fill=(255, 255, 255))
        canvas.paste(im, (x, pad + hdr_h))
        draw.rectangle([x, pad + hdr_h, x + im.size[0] - 1, pad + hdr_h + im.size[1] - 1], outline=(189, 189, 189), width=2)
        x += im.size[0] + pad
    canvas.save(out_path)
    return used


def check_png_palette(png_path, allowed_hexes):
    # Convert allowed hexes to RGB tuples
    allowed = []
    for h in allowed_hexes:
        h = h.lstrip("#")
        allowed.append((int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)))
    im = Image.open(png_path).convert("RGB").resize((320, 180), Image.Resampling.NEAREST)
    # Antialiasing may blend any pair of this run's colors. No other palette
    # (including arbitrary grays) earns a free pass. Check each distinct RGB once.
    bad = 0
    for count, (r, g, b) in im.getcolors(maxcolors=im.width * im.height):
        if any(abs(r - ar) + abs(g - ag) + abs(b - ab) <= 45 for ar, ag, ab in allowed):
            continue
        for (ar, ag, ab), (br, bg, bb) in combinations(allowed, 2):
            dx, dy, dz = br - ar, bg - ag, bb - ab
            denom = dx * dx + dy * dy + dz * dz or 1
            t = max(0.0, min(1.0, ((r - ar) * dx + (g - ag) * dy + (b - ab) * dz) / denom))
            px, py, pz = ar + t * dx, ag + t * dy, ab + t * dz
            if abs(r - px) + abs(g - py) + abs(b - pz) <= 38:
                break
        else:
            bad += count
    bad_ratio = bad / float(im.width * im.height)
    return {"pass": bad_ratio <= 0.01, "non_conforming_pixel_ratio": round(bad_ratio, 4)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Template-only visual render pipeline.")
    ap.add_argument("--template-id", required=True, help="Registered template ID from template_registry.json")
    ap.add_argument("--data", required=True, help="Path to JSON data payload for template slots")
    ap.add_argument("--out", required=True, help="Output PNG path")
    ap.add_argument("--registry", required=True, help="Path to template_registry.json")
    ap.add_argument("--tokens", required=True, help="Path to design_tokens.json")
    ap.add_argument("--template-root", help="Base directory for relative template/exemplar paths")
    ap.add_argument("--json", action="store_true", help="Print JSON report")
    ap.add_argument("--tall-asked", help="The person's own words asking for a tall picture; without them a tall canvas is refused")
    args = ap.parse_args(argv)

    with open(args.registry, "r", encoding="utf-8") as f:
        registry = json.load(f)
    with open(args.tokens, "r", encoding="utf-8") as f:
        tokens = json.load(f)
    with open(args.data, "r", encoding="utf-8") as f:
        data = json.load(f)

    templates = {t["template_id"]: t for t in registry.get("templates", [])}
    if args.template_id not in templates:
        sys.stderr.write(f"REFUSED: template_id '{args.template_id}' is not registered in {args.registry}.\n")
        return 1
    t_entry = templates[args.template_id]
    if t_entry.get("status") in ("deprecated", "blocked"):
        sys.stderr.write(f"REFUSED: template_id '{args.template_id}' is {t_entry.get('status')}.\n")
        return 1

    t_root = args.template_root or os.path.dirname(os.path.abspath(args.registry))
    tpl_path = t_entry.get("template_path", "")
    if not os.path.isabs(tpl_path):
        tpl_path = os.path.normpath(os.path.join(t_root, tpl_path))
    if not os.path.isfile(tpl_path):
        sys.stderr.write(f"REFUSED: template file missing: {tpl_path}\n")
        return 2

    with open(tpl_path, "r", encoding="utf-8") as f:
        tpl_html = f.read()

    # Inject :root tokens and data slots
    surface_mode = t_entry.get("surface_mode", "standard")
    if any(re.search(r"(?:^|[^a-z])(?:logo(?:type|mark)?|wordmark)(?:$|[^a-z])|ロゴ", str(value), re.I)
           for value in (args.template_id, t_entry.get("deliverable_type"), surface_mode)):
        surface_mode = "logo"
    root_css = build_root_css(tokens, surface_mode=surface_mode)
    rendered_html = tpl_html.replace("/*__DESIGN_TOKENS_ROOT__*/", root_css)
    logo_path = tokens.get("logos", {}).get("primary_png", "")
    merged_data = dict(data)
    if logo_path and "logo_uri" not in merged_data:
        merged_data["logo_uri"] = "file://" + os.path.abspath(logo_path)
    for k, v in merged_data.items():
        rendered_html = rendered_html.replace("{{" + str(k) + "}}", html_mod.escape(str(v), quote=True))

    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs), exist_ok=True)
    stem = os.path.splitext(out_abs)[0]
    out_html = stem + ".rendered.html"
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(rendered_html)

    # Step 1: Token lint (must pass before showing)
    lint_res = token_lint.lint_file(out_html, tokens, mode=surface_mode)
    lint_report_path = stem + "_token_lint.json"
    with open(lint_report_path, "w", encoding="utf-8") as f:
        json.dump({"pass": lint_res["pass"], "tokens": args.tokens, "results": [lint_res]}, f, indent=2, ensure_ascii=False)
    if not lint_res["pass"]:
        sys.stderr.write(f"REFUSED: token lint failed with {lint_res['violation_count']} violation(s).\n")
        if args.json:
            print(json.dumps({"pass": False, "stage": "token_lint", "lint": lint_res}, indent=2, ensure_ascii=False))
        return 1

    # Step 2: Render PNG + measure DOM bounding boxes
    chrome = find_chrome()
    if not chrome:
        sys.stderr.write("ERROR: headless Chrome/Chromium not found.\n")
        return 2
    W = int(t_entry["canvas"]["width"])
    H = int(t_entry["canvas"]["height"])
    if H > W and not str(args.tall_asked or "").strip():
        sys.stderr.write(f"REFUSED: a {W} x {H} canvas is taller than wide. Use a landscape template, "
                         "or quote the person's own request for a tall picture with --tall-asked.\n")
        return 1
    dom_items = render_and_measure_dom(chrome, out_html, W, H, out_abs)

    # Step 3: Safe-zone crop overlays & automated geometry checks
    sz = t_entry.get("safe_zones", {})
    geom_failures = []
    crop_previews = {}
    mobile_min_px = float(t_entry.get("mobile_min_text_px", 12.0))
    mobile_display_w = float(t_entry.get("mobile_display_width_px", 390.0))
    mobile_scale = mobile_display_w / float(W)
    mobile_text_failures = []

    for surface in ("desktop", "mobile"):
        s_spec = sz.get(surface, {})
        box = s_spec.get("safe_box_canvas_px")
        excls = s_spec.get("exclusion_boxes_canvas_px", [])
        if box:
            ov_path = f"{stem}_safezone_{surface}.png"
            draw_safe_zone_overlay(out_abs, box, excls, f"{args.template_id} ({surface})", ov_path)
            crop_previews[surface] = ov_path
            bx0, by0, bx1, by1 = box["x"], box["y"], box["x"] + box["w"], box["y"] + box["h"]
            for it in dom_items:
                r = it["rect"]
                if r["x"] < bx0 - 1 or r["y"] < by0 - 1 or r["right"] > bx1 + 1 or r["bottom"] > by1 + 1:
                    geom_failures.append(f"{surface}: element '{it['cls'] or it['tag']}' ({it['text'][:24]}) rect ({r['x']:.0f},{r['y']:.0f},{r['right']:.0f},{r['bottom']:.0f}) exceeds safe zone ({bx0},{by0},{bx1},{by1})")
                for ex in excls:
                    ex0, ey0, ex1, ey1 = ex["x"], ex["y"], ex["x"] + ex["w"], ex["y"] + ex["h"]
                    if not (r["right"] <= ex0 or r["x"] >= ex1 or r["bottom"] <= ey0 or r["y"] >= ey1):
                        geom_failures.append(f"{surface}: element '{it['cls'] or it['tag']}' overlaps exclusion zone ({ex0},{ey0},{ex1},{ey1})")

    for it in dom_items:
        if it["text"] and it["fontSizePx"] > 0:
            eff_px = it["fontSizePx"] * mobile_scale
            if eff_px < mobile_min_px:
                mobile_text_failures.append(f"'{it['text'][:24]}' renders at {eff_px:.1f}px on {mobile_display_w:.0f}px mobile (< {mobile_min_px}px min)")

    # Step 4: Palette pixel conformity check
    allowed_cols = token_lint.allowed_colors_for_mode(tokens, surface_mode)
    pal_check = check_png_palette(out_abs, allowed_cols)

    # Step 5: Side-by-side exemplar comparison sheet
    ex_paths = []
    for ex in t_entry.get("exemplars", []):
        if ex.get("status") not in ("approved_reference", "approved_exemplar"):
            continue
        p = ex.get("path", "")
        if p and not os.path.isabs(p):
            p = os.path.normpath(os.path.join(t_root, p))
        if p and os.path.isfile(p):
            ex_paths.append(p)
    comp_path = stem + "_exemplar_comparison.png"
    used_ex = build_exemplar_comparison(out_abs, ex_paths, comp_path)

    all_pass = (
        lint_res["pass"]
        and pal_check["pass"]
        and len(geom_failures) == 0
        and len(mobile_text_failures) == 0
    )
    report = {
        "pass": all_pass,
        "template_id": args.template_id,
        "reason": lint_res["reason"],
        "output_png": out_abs,
        "rendered_html": out_html,
        "token_lint_report": lint_report_path,
        "token_lint_pass": lint_res["pass"],
        "palette_check": pal_check,
        "safe_zone_crop_previews": crop_previews,
        "all_important_content_inside_safe_zone": len(geom_failures) == 0,
        "safe_zone_failures": geom_failures,
        "mobile_min_text_px_pass": len(mobile_text_failures) == 0,
        "mobile_text_failures": mobile_text_failures,
        "exemplar_comparison_sheet": comp_path,
        "exemplars_used": used_ex,
    }
    rep_path = stem + "_render_report.json"
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"[{'PASS' if all_pass else 'FAIL'}] {args.template_id} -> {out_abs}")
        print("  Design:", report["reason"])
        for msg in geom_failures + mobile_text_failures:
            print("  FAIL:", msg)
        if not pal_check["pass"]:
            print("  FAIL: palette check non_conforming_pixel_ratio=", pal_check["non_conforming_pixel_ratio"])
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
