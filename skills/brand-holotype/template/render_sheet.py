#!/usr/bin/env python3
"""Fill the locked Brand Holotype Model sheet (template v1.7) and save it as a PNG (3508 x 2480).

  python3 render_sheet.py run.json out.png
  python3 render_sheet.py run.json out.png --chat   working picture with uncertainty labels
  python3 render_sheet.py run.json out.png --mobile reflow all fields for a narrow display
  python3 render_sheet.py --blank out.png

Use Playwright and Chrome or Chromium. Node with @napi-rs/canvas is an optional local fallback.
"""
import subprocess
import base64, json, os, re, shutil, sys, tempfile, pathlib

import unicodedata

# Template v1.4 (2026-12-29): optional Purpose row inside 大義.
# Objective: the delivered sheet states the brand's reason for existing. Vision, Mission and
# Value usually do that together; when they do not, one Purpose sentence may be added as the
# first row (book: 音部大輔『ブランディングの文法』 pp. 99-101). Role stays always rendered.
PURPOSE_KEYS = ("purpose", "purpose_shown_because")


def _blank(v):
    return v is None or (isinstance(v, str) and not v.strip())


def check_purpose_row(data):
    """Return a list of faults for the optional Purpose row. Empty list means the data is acceptable."""
    errs = []
    if not isinstance(data, dict):
        return errs
    t = data.get("taigi")
    if not isinstance(t, dict):
        return errs
    has_p = "purpose" in t and not _blank(t.get("purpose"))
    has_why = "purpose_shown_because" in t and not _blank(t.get("purpose_shown_because"))
    if "purpose" in t and _blank(t.get("purpose")):
        errs.append("taigi.purpose: empty. Write the finished Purpose sentence, or leave the Purpose row out.")
    if has_p and not has_why:
        errs.append("taigi.purpose_shown_because: missing. A Purpose row is shown only when Vision, Mission and Value do not make the reason for existing clear; record why they do not (working record, not drawn).")
    if has_why and not has_p:
        errs.append("taigi.purpose_shown_because: given without taigi.purpose. Add the Purpose sentence or remove the reason.")
    if has_p and isinstance(t.get("purpose"), str):
        pv = unicodedata.normalize("NFKC", t["purpose"]).strip()
        for k in ("vision", "mission", "value"):
            o = t.get(k)
            if isinstance(o, str) and unicodedata.normalize("NFKC", o).strip() == pv:
                errs.append("taigi.purpose: repeats taigi." + k + ". A Purpose row summarises Vision, Mission and Value; it does not copy one of them.")
    return errs


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    mode = sys.argv.pop(3) if len(sys.argv) > 3 and sys.argv[3] in ("--chat", "--mobile") else None
    if mode and sys.argv[1] == "--blank":
        sys.exit("Chat needs filled model data")
    html = (here / "brand-holotype-sheet.html").read_text(encoding="utf-8")
    query = ""
    data = None
    if sys.argv[1] == "--blank":
        out = sys.argv[2]
    else:
        data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
        out = sys.argv[2]
        faults = check_purpose_row(data)
        if faults:
            print("NO SHEET SAVED. Mend these:")
            print("\n".join(" - " + x for x in faults))
            sys.exit(1)
        if mode:
            sys.path.insert(0, str(here.parents[2] / "scripts"))
            from render_model_chat import prepare, mobile
            try:
                data = prepare(here, data)
            except (TypeError, ValueError) as exc:
                sys.exit(str(exc))
            if mode == "--mobile":
                return mobile(data, out, "Narrow display")
            query = "?chat=1"
        block = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
        html, n = re.subn(r'(<script id="data" type="application/json">)null(</script>)', lambda m: m[1] + block + m[2], html)
        if n != 1:
            sys.exit("template damaged: data block not found once")
    if os.path.exists(out):
        sys.exit(f"{out} exists already. Choose a new name.")
    launched = False
    try:
        from playwright.sync_api import sync_playwright
        with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
            f = pathlib.Path(t) / "sheet.html"
            f.write_text(html, encoding="utf-8")
            exe = next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
            b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
            launched = True
            page = b.new_page()
            if mode:
                page.add_init_script("window.chatDraft = true")
            page.goto(f.as_uri())
            page.wait_for_function("window.RESULT", timeout=60000)
            r = page.evaluate("window.RESULT")
            b.close()
    except Exception as e:
        # A failed browser validation or page error must never trigger another verdict.
        fallback = here.parent.parent.parent / "scripts" / "render_sheet_canvas.cjs"
        node = shutil.which("node")
        if launched or not node or not fallback.is_file():
            if mode:
                return mobile(data, out, "Browser unavailable")
            print("BLOCKED/INCOMPLETE:", (str(e) or type(e).__name__).splitlines()[0])
            sys.exit(2)
        try:
            result = subprocess.run(
                [node, str(fallback), here.parent.name],
                input=json.dumps({"data": data, "query": query}), encoding="utf-8",
                capture_output=True, timeout=60, check=True)
            r = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, ValueError) as failure:
            if mode:
                return mobile(data, out, "Drawing backends unavailable")
            print("BLOCKED/INCOMPLETE:", (str(e) or type(e).__name__).splitlines()[0])
            message = getattr(failure, "stderr", None) or str(failure)
            print("Local Canvas failed:", message.splitlines()[0])
            print("If the drawing library (@napi-rs/canvas) is installed elsewhere, set NODE_PATH to its node_modules folder.")
            sys.exit(2)
        print("Used local Canvas. Inspect type, wrapping and the actual inline attachment.")
    if not r["ok"]:
        if mode and r["errors"] and all(
                "overflows" in error or "too long for its place" in error or "credit does not fit" in error
                or "line break" in error
                for error in r["errors"]):
            return mobile(data, out, "The working layout needs more space")
        print("NO SHEET SAVED. Mend these:")
        print("\n".join(" - " + x for x in r["errors"]))
        sys.exit(1)
    if mode:
        print("Working picture only. Print and approval remain open.")
    pathlib.Path(out).write_bytes(base64.b64decode(r["png"].split(",")[1]))
    print(r["reason"])
    print(f"saved {out} ({os.path.getsize(out)} bytes, 3508 x 2480)")

if __name__ == "__main__":
    main()
