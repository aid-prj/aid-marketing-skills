#!/usr/bin/env python3
"""Fill the Brand Holotype loop slide and save it as a PNG (3840 x 2160, 16:9).

  python3 render_loop_sheet.py run.json out.png
  python3 render_loop_sheet.py --blank out.png [theme.json]

Keys are listed at the top of brand-holotype-loop-sheet.html. theme.json holds one theme object.
Use Playwright and Chrome or Chromium. Node with @napi-rs/canvas is an optional local fallback.
"""
import base64, json, os, pathlib, re, shutil, subprocess, sys, tempfile


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    out = sys.argv[2]
    if os.path.exists(out):
        sys.exit(f"{out} exists already. Choose a new name.")
    read = lambda name: json.loads(pathlib.Path(name).read_text(encoding="utf-8"))
    if sys.argv[1] == "--blank":
        data = {"blank": True, "theme": read(sys.argv[3])} if len(sys.argv) > 3 else None
    else:
        data = read(sys.argv[1])
        if not isinstance(data, dict):
            sys.exit("The sheet data must be one JSON object")
    html = (here / "brand-holotype-loop-sheet.html").read_text(encoding="utf-8")
    block = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html, n = re.subn(r'(<script id="data" type="application/json">)null(</script>)', lambda m: m[1] + block + m[2], html)
    if n != 1:
        sys.exit("template damaged: data block not found once")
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
            page.goto(f.as_uri())
            page.wait_for_function("window.RESULT", timeout=60000)
            r = page.evaluate("window.RESULT")
            b.close()
    except Exception as e:
        fallback = here.parents[2] / "scripts" / "render_sheet_canvas.cjs"
        node = shutil.which("node")
        reason = (str(e) or type(e).__name__).splitlines()[0]
        if launched or not node or not fallback.is_file():
            print("BLOCKED/INCOMPLETE:", reason)
            sys.exit(2)
        try:
            done = subprocess.run([node, str(fallback), here.parent.name + "-loop"], input=json.dumps({"data": data}),
                                  encoding="utf-8", capture_output=True, timeout=60, check=True)
            r = json.loads(done.stdout)
        except (OSError, subprocess.SubprocessError, ValueError) as failure:
            print("BLOCKED/INCOMPLETE:", reason)
            print("Local Canvas failed:", (getattr(failure, "stderr", None) or str(failure)).splitlines()[0])
            print("If the drawing library (@napi-rs/canvas) is installed elsewhere, set NODE_PATH to its node_modules folder.")
            sys.exit(2)
        print("Used local Canvas. Inspect type, wrapping and the actual inline attachment.")
    if not r["ok"]:
        print("NO SHEET SAVED. Mend these:")
        print("\n".join(" - " + x for x in r["errors"]))
        sys.exit(1)
    pathlib.Path(out).write_bytes(base64.b64decode(r["png"].split(",")[1]))
    print(r["reason"])
    print(f"saved {out} ({os.path.getsize(out)} bytes, 3840 x 2160)")


if __name__ == "__main__":
    main()
