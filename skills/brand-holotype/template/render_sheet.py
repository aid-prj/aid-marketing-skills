#!/usr/bin/env python3
"""Fill the locked Brand Holotype Model sheet (v1.2) and save it as a PNG (3508 x 2480).

  python3 render_sheet.py run.json out.png
  python3 render_sheet.py --blank out.png
"""
import base64, json, os, re, shutil, sys, tempfile, pathlib

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    html = (here / "brand-holotype-sheet.html").read_text(encoding="utf-8")
    data = None
    if sys.argv[1] == "--blank":
        out = sys.argv[2]
    else:
        data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
        out = sys.argv[2]
        block = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
        html, n = re.subn(r'(<script id="data" type="application/json">)null(</script>)', lambda m: m[1] + block + m[2], html)
        if n != 1:
            sys.exit("template damaged: data block not found once")
    if os.path.exists(out):
        sys.exit(f"{out} exists already. Choose a new name.")
    try:
        from playwright.sync_api import sync_playwright
        with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
            f = pathlib.Path(t) / "sheet.html"
            f.write_text(html, encoding="utf-8")
            exe = next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
            b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
            page = b.new_page()
            page.goto(f.as_uri())
            page.wait_for_function("window.RESULT", timeout=60000)
            r = page.evaluate("window.RESULT")
            b.close()
    except Exception as e:
        print("BLOCKED/INCOMPLETE:", str(e).splitlines()[0])
        sys.exit(2)
    if not r["ok"]:
        print("NO SHEET SAVED. Mend these:")
        print("\n".join(" - " + x for x in r["errors"]))
        sys.exit(1)
    pathlib.Path(out).write_bytes(base64.b64decode(r["png"].split(",")[1]))
    print(f"saved {out} ({os.path.getsize(out)} bytes, 3508 x 2480)")

if __name__ == "__main__":
    main()
