import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "scripts", "check_skill_size.py")

def make(root, sizes):
    for name, n in sizes.items():
        d = os.path.join(root, "skills", name)
        os.makedirs(d)
        with open(os.path.join(d, "SKILL.md"), "w", encoding="utf8") as f:
            f.write("x" * n)
    os.makedirs(os.path.join(root, "scripts"), exist_ok=True)

def run(root, *extra):
    return subprocess.run([sys.executable, SCRIPT, root, *extra], capture_output=True, text=True)

class SizeBudget(unittest.TestCase):
    def test_new_oversized_skill_fails(self):
        with tempfile.TemporaryDirectory() as root:
            make(root, {"small": 100, "big-old": 25000})
            self.assertEqual(run(root, "--write-baseline").returncode, 0)
            make(root, {"big-new": 21000})
            r = run(root)
            self.assertEqual(r.returncode, 1)
            self.assertIn("big-new", r.stdout)

    def test_listed_skill_may_not_grow(self):
        with tempfile.TemporaryDirectory() as root:
            make(root, {"big-old": 25000})
            run(root, "--write-baseline")
            with open(os.path.join(root, "skills", "big-old", "SKILL.md"), "a") as f:
                f.write("y")
            r = run(root)
            self.assertEqual(r.returncode, 1)
            self.assertIn("ceiling", r.stdout)

    def test_listed_skill_within_ceiling_passes_and_shrunk_is_noted(self):
        with tempfile.TemporaryDirectory() as root:
            make(root, {"big-old": 25000, "shrunk": 22000})
            run(root, "--write-baseline")
            with open(os.path.join(root, "skills", "shrunk", "SKILL.md"), "w") as f:
                f.write("x" * 500)
            r = run(root)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("trim", r.stdout)

if __name__ == "__main__":
    unittest.main()
