"""Use only abstract local cards. No example campaigns or network."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_reference_board import render, validate, verify
sys.path.pop(0)


def card(n):
    return dict(id=str(n), label=f"L{n}", url=f"https://example.org/{n}",
                opened=True, inspected=True, rights="R", picture=f"{n}.png",
                kind="original" if n == 1 else "diagram",
                result="observed" if n == 1 else "unknown",
                evidence="S" if n == 1 else "Unknown",
                structure="T", mechanism="M", balance="B", fit="F", decisions=[f"D{n}"])


class Board(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.out = self.folder / "board.png"
        self.board = dict(title="T", goal="G", brand="B", reason="R", language="en",
                          decisions=["D1", "D2"], recommended=["1", "2"], examples=[card(1), card(2)])
        for i in [1, 2]:
            im = Image.new("RGB", (480, 240), "white")
            im.paste("black", (40, 40, 160 * i, 160))
            im.save(self.folder / f"{i}.png")

    @unittest.skipUnless(shutil.which("fc-match"), "No system font lookup")
    def test_one_board_exact_pixels_and_separate_links(self):
        original = json.dumps(self.board)
        info = render(self.board, self.out)
        self.assertEqual(json.dumps(self.board), original)
        self.assertEqual(info.pop("png"), str(self.out))
        self.assertEqual(info["originals"], ["1"])
        self.assertEqual(info["diagrams"], ["2"])
        self.assertEqual(info["observed"], ["1"])
        self.assertEqual(info["unknown"], ["2"])
        self.assertEqual(info["links"], [f"[{i} · L{i}](https://example.org/{i})" for i in [1, 2]])
        self.assertEqual(info, verify(self.board, self.folder, self.out))
        with self.assertRaises(FileExistsError):
            render(self.board, self.out)
        self.board["examples"][0]["balance"] = "K"
        with self.assertRaises(ValueError):
            verify(self.board, self.folder, self.out)
        self.board["examples"][0]["balance"] = "B"
        im = Image.open(self.out)
        im.putpixel((250, 10), (0, 0, 0))
        im.save(self.out)
        with self.assertRaises(ValueError):
            verify(self.board, self.folder, self.out)

    def test_missing_research_rights_or_unmapped_decisions(self):
        invalid = [dict(opened=False), dict(inspected=1), dict(structure=""),
                   dict(mechanism=None), dict(balance="TBD"), dict(fit=" "),
                   dict(evidence="Unknown"), dict(rights=""), dict(kind="x"),
                   dict(id="2"), dict(url=card(2)["url"]), dict(decisions=["D3"])]
        for change in invalid:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(dict(self.board, examples=[{**card(1), **change}, card(2)]), self.folder)
        for patch in [dict(examples=[]), dict(brand=""), dict(recommended=["1"]),
                      dict(recommended=["1", "2", "3"]), dict(decisions=["D1", "D2", "D3"])]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate({**self.board, **patch}, self.folder)

    def test_bad_inputs_do_not_read_or_publish(self):
        Image.new("RGB", (128, 128)).save(self.folder / "blank.png")
        shutil.copy(self.folder / "1.png", self.folder / "dupe.png")
        (self.folder / "broken.png").write_bytes(b"x")
        for change in [dict(picture="broken.png"), dict(url="file:///tmp/a"), dict(url="https://u:p@example.org"),
                       dict(label="L](a)"), dict(picture="../err.png"),
                       dict(picture="blank.png"), dict(picture="dupe.png")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(dict(self.board, examples=[card(1), {**card(2), **change}]), self.folder)
        self.assertFalse(self.out.exists())

    @unittest.skipUnless(shutil.which("fc-list") and
                         subprocess.check_output(["fc-list", ":lang=ja"]).strip(), "No Japanese face")
    def test_japanese_cli_needs_no_notebook(self):
        self.board.update(language="ja", title="項目", reason="要素" * 20)
        source = self.folder / "input.json"
        source.write_text(json.dumps(self.board), encoding="utf-8")
        result = subprocess.run([sys.executable, ROOT / "scripts/render_reference_board.py",
                                 source, self.out], text=True, check=True, capture_output=True)
        self.assertEqual(json.loads(result.stdout)["png"], str(self.out))
        with Image.open(self.out) as out:
            self.assertGreater(out.width, out.height)
            self.assertEqual(out.format, "PNG")

    @unittest.skipUnless(shutil.which("fc-match"), "No system font lookup")
    def test_short_verbatim_text_has_its_own_label_and_cannot_supply_visual_choices(self):
        row = dict(card(1), decisions=["copy"], picture="p.txt", excerpt="A B",
                   quote_permitted=True, text_only=True, verbatim=True)
        b = dict(self.board, decisions=["copy"], recommended=["1"], examples=[row])
        src = self.folder / "p.txt"
        src.write_text("Z A B Q", encoding="utf-8")
        report = render(b, self.out)
        self.assertEqual(report["excerpts"], ["1"])
        self.assertFalse(report["originals"])
        verify(b, self.folder, self.out)
        for patch in [dict(excerpt="A C"), dict(text_only=False), dict(quote_permitted=False),
                      dict(verbatim=False), dict(kind="diagram"), dict(picture="../p.txt")]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate(dict(b, examples=[dict(row, **patch)]), self.folder)
        row["decisions"].append("layout")
        b["decisions"].append("layout")
        with self.assertRaises(ValueError):
            validate(b, self.folder)
        for value in ["A" * 101, "A " * 20 + "A"]:
            src.write_text(value, encoding="utf-8")
            with self.assertRaises(ValueError):
                validate(dict(b, decisions=["copy"], examples=[dict(row, decisions=["copy"],
                                                                    excerpt=value)]), self.folder)
