import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_before_show as gate  # noqa: E402


class BeforeShow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = str(Path(self.tmp.name) / "page.txt")
        self.write("これは見せる文です。\n")

    def write(self, text):
        Path(self.file).write_text(text, encoding="utf-8")

    def record(self):
        r = gate.template([self.file])
        r["finish"]["read"] = ["skills/ja-en-anti-slop/SKILL.md", "references/japanese-review.md", "references/rules.md"]
        r["finish"]["checks"] = {c: "read every line, nothing to mend here" for c in gate.CHECKS}
        r["voice"] = {"source": "the locked voice page and tone rules", "found": "each line keeps the rules of the voice"}
        r["disclaimers"] = {"reader": "a second reader who did not write it", "found": "no disclaimer in any line", "kept": []}
        r["register"] = {"none": "a one-off line, made from no earlier decision"}
        return r

    def test_complete_record_passes(self):
        self.assertEqual(gate.check(self.record(), [self.file]), [])

    def test_edit_after_the_pass_fails(self):
        r = self.record()
        self.write("直した文です。\n")
        self.assertTrue(any("not the text on record" in p for p in gate.check(r, [self.file])))

    def test_heading_search_is_not_a_read(self):
        r = self.record()
        r["finish"]["read"] = []
        self.assertTrue(any("was not read" in p for p in gate.check(r, [self.file])))

    def test_missing_or_empty_check_fails(self):
        r = self.record()
        r["finish"]["checks"]["conduct"] = "ok"
        self.assertTrue(any("conduct" in p for p in gate.check(r, [self.file])))

    def test_lines_not_read_against_the_voice_fail(self):
        r = self.record()
        r["voice"] = {"source": "", "found": ""}
        self.assertTrue(any("voice." in p for p in gate.check(r, [self.file])))

    def test_disclaimer_marks_fail(self):
        for line in ["まだ、その姿にはなっていません。", "効果は未確認です。", "AIDは便利です（仮説）", "This is not yet tested."]:
            self.write(line + "\n")
            self.assertTrue(any("disclaimer mark" in p for p in gate.check(self.record(), [self.file])), line)

    def test_kept_words_need_a_reason(self):
        self.write("承認済みの行：未確認は書かない。\n")
        r = self.record()
        r["disclaimers"]["kept"] = [{"text": "未確認は書かない", "because": ""}]
        self.assertTrue(gate.check(r, [self.file]))
        r["disclaimers"]["kept"][0]["because"] = "approved wording quoted as it stands"
        self.assertEqual(gate.check(r, [self.file]), [])

    def test_every_skill_and_source_of_the_task_is_on_record(self):
        plan = {"tasks": [{"name": "draft", "skills": ["brand-holotype", "ja-en-anti-slop"], "sources": ["the owner's corrections"]}]}
        r = self.record()
        problems = gate.check_task(r, plan, "draft")
        self.assertEqual(len(problems), 3)
        r["task"] = {"skills": {"brand-holotype": {"status": "blocked", "missing": "the locked sheet is not readable", "tried": "opened the Drive link twice"},
                                "ja-en-anti-slop": {"status": "run", "found": "two lines mended on this text"}},
                     "sources": {"the owner's corrections": "no line repeats what they turned down"}}
        self.assertEqual(gate.check_task(r, plan, "draft"), [])

    def test_plan_without_the_task_fails(self):
        self.assertTrue(gate.check_task(self.record(), {"tasks": []}, "draft"))

    def test_no_record_fails(self):
        self.assertEqual(gate.main([str(Path(self.tmp.name) / "none.json"), self.file]), 1)


if __name__ == "__main__":
    unittest.main()
