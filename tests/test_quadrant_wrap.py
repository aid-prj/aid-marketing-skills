import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills/ficc-strategy-quadrant/template/render_quadrant.py"
SPEC = importlib.util.spec_from_file_location("render_quadrant_wrap", PATH)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class Fixed:
    def getlength(self, text):
        return 10 * len(text)


class QuadrantWrapTest(unittest.TestCase):
    def test_words_and_figures_stay_whole(self):
        text = 'Sheets that show each reason (57.8%) and ask "why this?" clearly.'
        lines = MOD.wrap(text, Fixed(), 120)
        self.assertEqual(" ".join(lines).split(), text.split())
        self.assertTrue(all(len(line) <= 12 for line in lines))

    def test_japanese_still_wraps_and_closing_mark_stays(self):
        lines = MOD.wrap("自分でできるようにする。", Fixed(), 50)
        self.assertEqual("".join(lines), "自分でできるようにする。")
        self.assertFalse(any(line.startswith("。") for line in lines))


if __name__ == "__main__":
    unittest.main()
