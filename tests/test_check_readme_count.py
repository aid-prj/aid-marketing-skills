import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "check_readme_count.py")


def make_repo(tmp, readme, skills):
    with open(os.path.join(tmp, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)
    for name in skills:
        os.makedirs(os.path.join(tmp, "skills", name))
        with open(os.path.join(tmp, "skills", name, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write("---\nname: x\n---\n")


def run(tmp, *args):
    return subprocess.run([sys.executable, SCRIPT, tmp, *args], capture_output=True, text=True)


class ReadmeCount(unittest.TestCase):
    def test_matching_count_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_repo(tmp, "This library has 2 skill files.\n", ["a", "b"])
            r = run(tmp)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_wrong_count_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_repo(tmp, "This library has 3 skill files.\n", ["a", "b"])
            r = run(tmp)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("holds 2", r.stdout)

    def test_fix_rewrites_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_repo(tmp, "This library has 3 skill files.\n", ["a", "b"])
            r = run(tmp, "--fix")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            with open(os.path.join(tmp, "README.md"), encoding="utf-8") as f:
                self.assertIn("2 skill files", f.read())

    def test_missing_phrase_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_repo(tmp, "No count here.\n", ["a"])
            r = run(tmp)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_repository_readme_is_current(self):
        r = subprocess.run([sys.executable, SCRIPT, ROOT], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
