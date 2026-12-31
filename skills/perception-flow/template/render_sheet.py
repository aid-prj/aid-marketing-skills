#!/usr/bin/env python3
"""Fill the locked Perception Flow sheet and save it as a PNG.

  python3 render_sheet.py run.json out.png      the filled sheet
  python3 render_sheet.py run.json out.png [--candidates candidates.json] [--record record.json] [--lock lock.json]
  python3 render_sheet.py run.json out.png --chat   working picture with uncertainty labels
  python3 render_sheet.py run.json out.png --mobile reflow all fields for a narrow display
  python3 render_sheet.py --blank ja out.png    the empty sheet (ja or en)

The renderer also reads candidates.json, record.json and lock.json beside the sheet when they exist.

Exit 0: the picture exists. Exit 1: the data breaks the template, nothing was saved, every fault is listed.
Exit 2: no drawing backend completed the run.
Use Playwright and Chrome or Chromium. Node with @napi-rs/canvas is an optional local fallback."""
import subprocess
import base64, json, os, re, shutil, sys, tempfile, pathlib

STAMPS = {
    "not_run": {"ja": "読者テスト未実施（下書き）", "en": "DRAFT: reader test not run"},
    "failed": {"ja": "読者テスト未合格（下書き）", "en": "DRAFT: reader test not passed"},
}
TEST_FILES = (("--panel", "panel.json"), ("--voc", "voc.json"), ("--reaction-panel", "reaction_panel.json"),
              ("--lock", "lock.json"), ("--candidates", "candidates.json"))
def reader_test_status(here, source, files):
    """passed only when the skill's own checker passes on the test files saved beside the run."""
    folder = source.parent
    record = pathlib.Path(files.get("record", folder / "record.json"))
    paths = {flag: pathlib.Path(files.get(flag[2:].replace("-", "_"), folder / name)) for flag, name in TEST_FILES}
    if not record.is_file() or record.resolve() == source or not all(p.is_file() for p in paths.values()):
        return "not_run"
    command = [sys.executable, "-B", str(here.parent / "scripts" / "check_stimulus_read_aloud.py"), str(record), str(source)]
    for flag, path in paths.items():
        command += [flag, str(path)]
    for name in ("transitions.md", "brand_terms.json"):
        if (folder / name).is_file():
            command += ["--transitions" if name == "transitions.md" else "--brand-terms", str(folder / name)]
    try:
        done = subprocess.run(command, capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return "failed"
    return "passed" if done.returncode == 0 else "failed"
def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    here = pathlib.Path(__file__).resolve().parent
    mode = sys.argv.pop(3) if len(sys.argv) > 3 and sys.argv[3] in ("--chat", "--mobile") else None
    if mode and sys.argv[1] == "--blank":
        sys.exit("Chat needs filled model data")
    html = (here / "perception-flow-sheet.html").read_text(encoding="utf-8")
    query, data = "", None
    if sys.argv[1] == "--blank": query, out = "?lang=" + sys.argv[2], sys.argv[3]
    else:
        data, out = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2]
        # Objective: a known past item calibrates the panel without becoming part of the locked sheet.
        import importlib.util
        checker_path = here.parent / "scripts" / "check_stimulus_read_aloud.py"
        spec = importlib.util.spec_from_file_location("perception_flow_render_checker", str(checker_path))
        checker = importlib.util.module_from_spec(spec)
        previous = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        try:
            spec.loader.exec_module(checker)
        finally:
            sys.dont_write_bytecode = previous

        context = {"sheet": data}
        source = pathlib.Path(sys.argv[1]).resolve()
        files = {}
        for key, filename in (("candidates", "candidates.json"), ("record", "record.json"), ("lock", "lock.json")):
            sibling = source.parent / filename
            if sibling.is_file() and sibling.resolve() != source:
                files[key] = sibling
        rest = sys.argv[3:]
        if len(rest) % 2:
            sys.exit(__doc__)
        for i in range(0, len(rest), 2):
            flag, value = rest[i], rest[i + 1]
            if flag not in ("--candidates", "--record", "--lock"):
                sys.exit(__doc__)
            files[flag[2:]] = pathlib.Path(value)
        for key, path in files.items():
            try:
                context[key] = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                print(f"NO SHEET SAVED. CONTROL_CONTEXT_UNREADABLE: {path}: {e}")
                sys.exit(1)

        if isinstance(data, dict):
            flagged = isinstance(data.get("stimuli"), list) and any(
                isinstance(x, dict) and x.get("control") is True for x in data["stimuli"])
            _, control_errors, _, _ = checker.prepare_controls(context)
            blocking = [e for e in control_errors
                        if e.startswith("CONTROL_ITEM_SELECTED:") or e.startswith("CANDIDATE_ID_UNRESOLVED:")
                           or e.startswith("CONTROL_FLAG_INVALID:")
                           or e.startswith("CANDIDATE_ID_DUPLICATE:")]
            if flagged or blocking:
                if flagged or any(e.startswith("CONTROL_ITEM_SELECTED:") for e in blocking):
                    print("NO SHEET SAVED. CONTROL_ITEM_SELECTED: a control calibrates the panel and can never be locked or rendered as a locked sheet.")
                if any(e.startswith("CONTROL_FLAG_INVALID:") for e in blocking):
                    print("NO SHEET SAVED. CONTROL_FLAG_INVALID: correct the control declaration before rendering.")
                if any(e.startswith("CANDIDATE_ID_DUPLICATE:") for e in blocking):
                    print("NO SHEET SAVED. CANDIDATE_ID_DUPLICATE: every candidate id must be unique.")
                for e in blocking:
                    print(e)
                sys.exit(1)
        # Objective: a sheet whose reader test has not run or has not passed never looks finished.
        # The status is decided here, from the saved test files, never from the run data.
        if isinstance(data, dict):
            status = reader_test_status(here, source, files)
            data = {k: v for k, v in data.items() if k != "reader_test_stamp"}
            if status != "passed":
                data["reader_test_stamp"] = STAMPS[status]["en" if data.get("lang") == "en" else "ja"]
                print(f"READER TEST {status.upper().replace('_', ' ')}: the sheet is stamped as a draft. Do not hand it over as finished.")
        if mode:
            sys.path.insert(0, str(here.parents[2] / "scripts"))
            from render_model_chat import prepare, mobile
            stamp = data.pop("reader_test_stamp", None) if isinstance(data, dict) else None
            try:
                data = prepare(here, data)
            except (TypeError, ValueError) as exc:
                sys.exit(str(exc))
            if stamp:
                data["reader_test_stamp"] = stamp
            if mode == "--mobile":
                return mobile(data, out, "Narrow display")
            query = "?chat=1"
        block = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
        html, n = re.subn(r'(<script id="data" type="application/json">)null(</script>)', lambda m: m[1] + block + m[2], html)
        if n != 1: sys.exit("template damaged: the data block was not found once")
    if os.path.exists(out): sys.exit(f"{out} exists already. Choose a new name; an old sheet is never overwritten.")
    launched = False
    try:
        from playwright.sync_api import sync_playwright
        with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
            f = pathlib.Path(t) / "sheet.html"; f.write_text(html, encoding="utf-8")
            exe = next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
            b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
            launched = True
            page = b.new_page(); page.goto(f.as_uri() + query); page.wait_for_function("window.RESULT", timeout=60000)
            r = page.evaluate("window.RESULT"); b.close()
    except Exception as e:
        # A failed browser validation or page error must never trigger another verdict.
        fallback = here.parent.parent.parent / "scripts" / "render_sheet_canvas.cjs"
        node = shutil.which("node")
        if launched or not node or not fallback.is_file():
            if mode:
                return mobile(data, out, "Browser unavailable")
            print("BLOCKED/INCOMPLETE: the sheet could not be drawn:", (str(e) or type(e).__name__).splitlines()[0]); sys.exit(2)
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
        print("NO SHEET SAVED. Mend these:"); print("\n".join(" - " + x for x in r["errors"])); sys.exit(1)
    if mode:
        print("Working picture only. Print and approval remain open.")
    pathlib.Path(out).write_bytes(base64.b64decode(r["png"].split(",")[1]))
    print(r["reason"])
    print(f"saved {out} ({os.path.getsize(out)} bytes, 3508 x 2480)")
    if data: print(f"{len(r['fields'])} fields drawn. Open the picture and compare it with the records before the run is called complete.")
main()
