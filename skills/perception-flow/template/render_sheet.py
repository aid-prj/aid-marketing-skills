#!/usr/bin/env python3
"""Fill the locked Perception Flow sheet and save it as a PNG.

  python3 render_sheet.py run.json out.png      the filled sheet
  python3 render_sheet.py --blank ja out.png    the empty sheet (ja or en)

Exit 0: the picture exists. Exit 1: the data breaks the template, nothing was saved, every fault is listed.
Exit 2: no browser could be started, so the run is BLOCKED/INCOMPLETE.
Needs: pip install playwright, and Chrome or Chromium."""
import base64, json, os, re, shutil, sys, tempfile, pathlib

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    html = (here / "perception-flow-sheet.html").read_text(encoding="utf-8")
    query, data = "", None
    if sys.argv[1] == "--blank": query, out = "?lang=" + sys.argv[2], sys.argv[3]
    else:
        data, out = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2]
        # Objective: a known past item calibrates the panel without becoming part of the locked sheet.
        if isinstance(data, dict) and isinstance(data.get("stimuli"), list):
            controls = [x for x in data["stimuli"] if isinstance(x, dict) and x.get("control") is True]
            if controls:
                print("NO SHEET SAVED. CONTROL_ITEM_SELECTED: a control calibrates the panel and can never be locked or rendered as a locked sheet.")
                sys.exit(1)
        block = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
        html, n = re.subn(r'(<script id="data" type="application/json">)null(</script>)', lambda m: m[1] + block + m[2], html)
        if n != 1: sys.exit("template damaged: the data block was not found once")
    if os.path.exists(out): sys.exit(f"{out} exists already. Choose a new name; an old sheet is never overwritten.")
    try:
        from playwright.sync_api import sync_playwright
        with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
            f = pathlib.Path(t) / "sheet.html"; f.write_text(html, encoding="utf-8")
            exe = next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
            b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
            page = b.new_page(); page.goto(f.as_uri() + query); page.wait_for_function("window.RESULT", timeout=60000)
            r = page.evaluate("window.RESULT"); b.close()
    except Exception as e:
        print("BLOCKED/INCOMPLETE: the sheet could not be drawn:", str(e).splitlines()[0]); sys.exit(2)
    if not r["ok"]:
        print("NO SHEET SAVED. Mend these:"); print("\n".join(" - " + x for x in r["errors"])); sys.exit(1)
    pathlib.Path(out).write_bytes(base64.b64decode(r["png"].split(",")[1]))
    print(f"saved {out} ({os.path.getsize(out)} bytes, 3508 x 2480)")
    if data: print(f"{len(r['fields'])} fields drawn. Open the picture and compare it with the records before the run is called complete.")
main()
