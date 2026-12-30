"""Exercise the complete reply path with anonymous identifiers only."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from PIL import Image

if __package__:
    from .test_check_preflight import record
else:
    from test_check_preflight import record

ROOT = Path(__file__).resolve().parents[1]


class PublicReply(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.data = record()
        self.p = self.data["preflight"]
        rows = self.p["rounds"][-1]
        rows[1]["reader"] = [5] * 6
        rows[2]["reader"] = [3] * 6
        self.data.update(frameworks=["X1", "X2"], pictures={"X1": "a.png", "X2": "b.png"},
                         delivery=dict(verdict="V", original_label="O", why="[S](https://example.org/)",
                                       labels={r["id"]: r["id"] for r in rows}, pick_label="P",
                                       notes={"X1": "N1", "X2": "N2"}, next="D"))
        for n, name in enumerate(self.data["pictures"].values()):
            im = Image.new("RGB", (32, 32), "white")
            im.putpixel((n, 0), (0, 0, 0))
            im.save(self.root / name)
        (self.root / "draft.md").write_text("\n\n".join(r["text"] for r in rows), encoding="utf-8")

    def check(self, *args, ok=True):
        (self.root / "record.json").write_text(json.dumps(self.data), encoding="utf-8")
        r = subprocess.run([sys.executable, ROOT / "scripts/chat_reply.py", "record.json",
                            "--images", ".", "--draft", "draft.md", *args],
                           capture_output=True, text=True, cwd=self.root, timeout=30)
        self.assertEqual(ok, r.returncode == 0, r.stderr)
        return r.stdout

    def test_score_binding_images_and_public_boundary(self):
        out = self.check("--preflight")
        self.assertIn("O  9/30", out)
        self.assertIn("P  B  30/30\n\nB detail", out)
        self.assertIn("A  27/30\n\nA detail", out)
        self.assertIn("C  18/30\n\nC detail", out)
        self.assertLess(out.index("B detail"), out.index("A detail"))
        self.assertLess(out.index("![X1]"), out.index("![X2]"))
        self.assertNotIn("claim", out)
        path = self.root / "reply.md"
        path.write_text(out, encoding="utf-8")
        self.assertEqual(self.check("--reply", path.name), out)
        for bad in (out.replace("30/30", "SWAP").replace("27/30", "30/30").replace("SWAP",
                     "27/30"), out + "log",
                    out.replace("![X1]", "[X1]"), out.replace("B detail", "B")):
            path.write_text(bad, encoding="utf-8")
            self.check("--reply", path.name, ok=False)

    def test_blank_leak_and_unscored_content(self):
        for value in ("", "  ", "C19", "v1.2.3", "https://example.org/", "| |", "実行ログ"):
            self.data["delivery"]["labels"]["C"] = value
            self.check(ok=False)
        self.data["delivery"]["labels"]["C"] = "C"
        with (self.root / "draft.md").open("a") as f:
            f.write("extra")
        self.check(ok=False)
        del self.data["preflight"]
        self.check("--preflight", ok=False)

    def test_partial_output_keeps_working_sheet(self):
        (self.root / "a.png").unlink()
        self.check(ok=False)
        out = self.check("--available", ok=False)
        self.assertIn("![X2]", out)
        self.assertNotIn("![X1]", out)

    def test_hold_shows_specific_gap(self):
        self.p.update(selected=None, fixable=False, preferred="A", hold="G", gap="G")
        self.assertIn("\n\nG\n\nP  A  27/30", self.check())


if __name__ == "__main__":
    unittest.main()
