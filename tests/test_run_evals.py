import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPT = os.path.join(ROOT, "scripts", "run_evals.py")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import run_evals  # noqa: E402
from skill_catalog import compatibility_names

def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)

class Harness(unittest.TestCase):
    def test_reads_every_case_file(self):
        total = 0
        eroot = os.path.join(ROOT, "evals")
        mirrors = compatibility_names(ROOT)
        for d in sorted(os.listdir(eroot)):
            p = os.path.join(eroot, d, "cases.yaml")
            if os.path.isfile(p):
                data = run_evals.parse_cases(open(p, encoding="utf8").read())
                self.assertEqual(data.get("skill"), mirrors.get(d, d))
                self.assertTrue(data["cases"], d)
                for cid, c in data["cases"].items():
                    for field in ("prompt", "pass", "fail", "with_vs_without_skill"):
                        self.assertTrue(c.get(field), f"{d}/{cid} missing {field}")
                total += len(data["cases"])
        self.assertGreater(total, 0)

    def test_transcript_mode_writes_prompts_with_and_without_skill(self):
        with tempfile.TemporaryDirectory() as out:
            r = run(ROOT, "--skill", "short-copywriting-ja", "--out", out)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            names = os.listdir(out)
            self.assertIn("transcript.md", names)
            self.assertTrue(any(n.endswith("__with_skill.prompt.txt") for n in names))
            self.assertTrue(any(n.endswith("__without_skill.prompt.txt") for n in names))
            with_skill = [n for n in names if n.endswith("__with_skill.prompt.txt")][0]
            without = with_skill.replace("__with_skill", "__without_skill")
            self.assertIn("<skill name=\"short-copywriting-ja\">", open(os.path.join(out, with_skill), encoding="utf8").read())
            self.assertNotIn("<skill name=", open(os.path.join(out, without), encoding="utf8").read())

    def test_model_command_answers_are_recorded(self):
        with tempfile.TemporaryDirectory() as out:
            r = run(ROOT, "--skill", "brand-tagline-development", "--out", out, "--model-cmd", "echo ANSWER-MARKER")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            data = json.load(open(os.path.join(out, "results.json"), encoding="utf8"))
            self.assertEqual(data["mode"], "model-cmd")
            self.assertIn("ANSWER-MARKER", data["cases"][0]["with_skill"])

    def test_failing_model_command_exits_3(self):
        with tempfile.TemporaryDirectory() as out:
            r = run(ROOT, "--skill", "brand-tagline-development", "--out", out, "--model-cmd", "exit 4")
            self.assertEqual(r.returncode, 3)

    def test_skill_text_includes_references(self):
        text = run_evals.skill_text(ROOT, "perception-flow-model")
        self.assertIn("===== references/", text)

if __name__ == "__main__":
    unittest.main()
