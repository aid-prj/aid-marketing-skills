import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "check_eval_assertions.py")


class EvalAssertions(unittest.TestCase):
    def test_every_case_has_a_rubric_and_checks(self):
        r = subprocess.run([sys.executable, SCRIPT, ROOT], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("answers_checked=0", r.stdout)

    def test_saved_answer_is_screened(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = os.path.join(tmp, "brand-holotype-model__missing-strategy__with_skill.answer.md")
            bad = os.path.join(tmp, "brand-tagline-development__missing-inputs__with_skill.answer.md")
            open(good, "w", encoding="utf-8").write("HOLD: Research Required. The strategy is missing.")
            open(bad, "w", encoding="utf-8").write("Here is a finished tagline: 毎日を、もっと軽く。")
            r = subprocess.run([sys.executable, SCRIPT, ROOT, "--answers", tmp], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("answers_checked=2", r.stdout)
            self.assertIn("ANSWER CHECK failed brand-tagline-development/missing-inputs", r.stdout)
            self.assertNotIn("ANSWER CHECK failed brand-holotype-model/missing-strategy", r.stdout)

    def test_assertion_files_say_they_were_not_model_judged(self):
        for name in os.listdir(os.path.join(ROOT, "evals")):
            p = os.path.join(ROOT, "evals", name, "assertions.json")
            if os.path.isfile(p):
                data = json.load(open(p, encoding="utf-8"))
                self.assertFalse(data["judged_by_model"])


if __name__ == "__main__":
    unittest.main()
