import base64
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "show_stop.py"
spec = importlib.util.spec_from_file_location("show_stop", SCRIPT)
show = importlib.util.module_from_spec(spec)
spec.loader.exec_module(show)


def svg(width, height, words=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"><text>{words}</text></svg>'


class ShowStop(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def hook(self, said=(), **event):
        """The hook exactly as Claude Code calls it: JSON in, exit code 2 stops it."""
        log = self.root / "transcript.jsonl"
        log.write_text("\n".join(json.dumps({"type": "user", "message": {"content": s}}) for s in said), encoding="utf-8")
        event = dict({"session_id": "one", "transcript_path": str(log), "cwd": str(self.root)}, **event)
        done = subprocess.run([sys.executable, "-B", str(SCRIPT)], input=json.dumps(event), text=True, capture_output=True,
                              env=dict(os.environ, TMPDIR=str(self.root)))
        return done.returncode, done.stderr + done.stdout

    def send(self, name, content, said=()):
        path = self.root / name
        path.write_bytes(content if isinstance(content, bytes) else content.encode())
        return self.hook(said, hook_event_name="PreToolUse", tool_name="SendUserFile", tool_input={"files": [name], "status": "normal"})

    def reply(self, text, said=("hello",), **event):
        return self.hook(said, hook_event_name="Stop", last_assistant_message=text, **event)

    def deck(self, cx, cy, words="Hello"):
        path = self.root / "make.pptx"
        with zipfile.ZipFile(path, "w") as package:
            package.writestr("ppt/presentation.xml", f'<p:sldSz cx="{cx}" cy="{cy}"/>')
            package.writestr("ppt/slides/slide1.xml", f"<p:sld><a:p><a:t>{words}</a:t></a:p></p:sld>")
        return path.read_bytes()

    def test_a_tall_page_or_slide_is_refused_and_a_wide_one_goes(self):
        for name, tall, wide in (("a.svg", svg(900, 1600), svg(1600, 900)),
                                 ("a.pptx", self.deck(900, 1600), self.deck(1600, 900)),
                                 ("a.pdf", b"%PDF-1.4\n" + self.pdf(595, 842), b"%PDF-1.4\n" + self.pdf(842, 595)),
                                 ("a.html", "<style>.slide{width:1080px;height:1350px}</style>", "<style>.slide{width:1600px;height:900px}</style>"),
                                 ("b.html", "<style>@page{size:A4}</style>", "<style>@page{size:A4 landscape}</style>")):
            code, why = self.send(name, tall)
            self.assertEqual(code, 2, name)
            self.assertRegex(why, "taller than wide|upright page", name)
            code, why = self.send(name, wide)
            if name == "a.pdf" and not (shutil.which("pdftotext") or importlib.util.find_spec("pypdf")):
                self.assertEqual(code, 2)  # words that cannot be read are never a pass
                self.assertIn("to read the words of a PDF", why)
            else:
                self.assertEqual((code, why), (0, ""), name)

    @staticmethod
    def pdf(width, height):
        body = (f"1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
                f"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 {width} {height}]>>endobj\n").encode()
        return body + b"trailer<</Root 1 0 R/Size 4>>\n%%EOF\n"

    def test_a_tall_picture_goes_only_when_the_owner_asked_for_that_format(self):
        self.assertEqual(self.send("a.svg", svg(900, 1600), ["Make a vertical story picture"])[0], 0)
        self.assertEqual(self.send("a.svg", svg(900, 1600), ["Never make it vertical"])[0], 2)
        self.assertEqual(self.send("a.pptx", self.deck(900, 1600), ["Make a vertical deck"])[0], 2)

    def test_a_disclaimer_in_an_output_is_refused_and_a_clean_one_goes(self):
        for name, make in (("a.md", str), ("a.html", lambda w: f"<p>{w}</p>"), ("a.svg", lambda w: svg(1600, 900, w)),
                           ("a.pptx", lambda w: self.deck(1600, 900, w))):
            for words in ("Results may vary.", "※効果には個人差があります", "These numbers are not yet verified."):
                code, why = self.send(name, make(words))
                self.assertEqual(code, 2, (name, words))
                self.assertIn("disclaimer", why)
            self.assertEqual(self.send(name, make("Sales rose 12% in March. まだ使っていない方へ。")), (0, ""), name)

    def test_the_owners_own_line_stays(self):
        self.assertEqual(self.send("a.md", "Results may vary.", ["Add this line: Results may vary."])[0], 0)

    def test_what_goes_to_a_connector_is_read_too(self):
        def tool(name, given):
            return self.hook(hook_event_name="PreToolUse", tool_name=name, tool_input=given)[0]
        docs = "mcp__Google_Docs__update_doc"
        self.assertEqual(tool(docs, {"requests": [{"insertText": {"text": "For reference purposes only."}}]}), 2)
        self.assertEqual(tool(docs, {"requests": [{"insertText": {"text": "Three steps."}}]}), 0)
        self.assertEqual(tool(docs, {"requests": [{"replaceAllText": {"containsText": {"text": "Results may vary."}, "replaceText": ""}}]}), 0)
        drive = "mcp__Google_Drive__create_file"
        for height, want in ((1600, 2), (500, 0)):
            self.assertEqual(tool(drive, {"title": "a.svg", "base64Content": base64.b64encode(svg(900, height).encode()).decode()}), want)

    def test_a_disclaimer_in_a_reply_is_held_and_a_plain_report_goes(self):
        for words in ("Please note that this may change.", "I'm not a lawyer, but yes.", "Disclaimer: a sketch.", "This is just a draft.",
                      "I might be wrong here.", "あくまで参考です。", "成果を保証するものではありません。"):
            self.assertEqual(self.reply(words, session_id=words)[0], 2, words)
        for words in ("Two tests failed. I did not test it on a phone.", "It now blocks disclaimers.", "It catches `results may vary`.",
                      "The draft is in the folder. 確認はまだ終わっていません。"):
            self.assertEqual(self.reply(words), (0, ""), words)

    def test_a_reply_that_names_a_tall_file_is_held(self):
        (self.root / "tall.svg").write_text(svg(900, 1600))
        (self.root / "wide.svg").write_text(svg(1600, 900))
        self.assertEqual(self.reply("See tall.svg for the page.")[0], 2)
        self.assertEqual(self.reply("See wide.svg for the page.")[0], 0)

    def test_it_lets_go_after_three_holds_and_tells_the_owner(self):
        bad = "Results may vary."
        self.assertEqual([self.reply(bad)[0] for _ in range(3)], [2, 2, 2])
        code, out = self.reply(bad)
        self.assertEqual(code, 0)
        self.assertIn("Results may vary", json.loads(out)["systemMessage"])
        self.assertEqual(self.reply(bad, said=("hello", "next"))[0], 2)

    def test_a_broken_check_stops_the_handover(self):
        self.assertEqual(self.send("a.png", b"\x89PNG\r\n\x1a\nbroken")[0], 2)

    def test_it_is_wired_in(self):
        hooks = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
        commands = [h["command"] for h in hooks["Stop"][0]["hooks"]] + [hooks["PreToolUse"][0]["hooks"][0]["command"]]
        self.assertEqual(sum("show_stop.py" in c for c in commands), 2)
        self.assertTrue(all(c.endswith("|| exit 2") for c in commands))
        self.assertTrue(re.fullmatch(hooks["PreToolUse"][0]["matcher"], "SendUserFile"))


if __name__ == "__main__":
    unittest.main()
