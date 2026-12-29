#!/usr/bin/env python3
"""Tests for scripts/validate_skills.py. Run: python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "scripts", "validate_skills.py")
sys.path.insert(0, os.path.dirname(SCRIPT))
import validate_skills as vs  # noqa: E402


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def skill(name, desc='"Does a thing. Use when testing."', extra=""):
    return f"---\nname: {name}\ndescription: {desc}\n{extra}---\n\n# {name}\n\nBody.\n"


class Repo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def add(self, name, text):
        write(os.path.join(self.root, "skills", name, "SKILL.md"), text)

    def file(self, relpath, text):
        write(os.path.join(self.root, relpath), text)

    def run(self, *args):
        p = subprocess.run([sys.executable, SCRIPT, self.root, *args], capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr

    def close(self):
        self.tmp.cleanup()


class FrontmatterParser(unittest.TestCase):
    def test_quoted_and_plain(self):
        fm, _ = vs.parse_frontmatter('---\nname: a-b\ndescription: "Say \\"hi\\": now"\nversion: "1.2.3"\n---\n')
        self.assertEqual(fm["name"], "a-b")
        self.assertEqual(fm["description"], 'Say "hi": now')
        self.assertEqual(fm["version"], "1.2.3")

    def test_nested_metadata(self):
        fm, _ = vs.parse_frontmatter('---\nname: a\ndescription: d\nmetadata:\n  version: "1.0.0"\n---\n')
        self.assertEqual(fm["metadata"], {"version": "1.0.0"})

    def test_block_scalar(self):
        fm, _ = vs.parse_frontmatter("---\nname: a\ndescription: >\n  one\n  two\n---\n")
        self.assertEqual(fm["description"], "one two")

    def test_plain_colon_space_rejected(self):
        with self.assertRaises(vs.FrontmatterError):
            vs.parse_frontmatter("---\nname: a\ndescription: Write a post: the steps. Use when x.\n---\n")

    def test_duplicate_key_rejected(self):
        with self.assertRaises(vs.FrontmatterError):
            vs.parse_frontmatter("---\nname: a\nname: b\ndescription: d\n---\n")

    def test_unclosed_rejected(self):
        with self.assertRaises(vs.FrontmatterError):
            vs.parse_frontmatter("---\nname: a\ndescription: d\n")

    def test_comment_and_hash_in_quotes(self):
        fm, _ = vs.parse_frontmatter('---\nname: a # note\ndescription: "keep # here"\n---\n')
        self.assertEqual(fm["name"], "a")
        self.assertEqual(fm["description"], "keep # here")


class Validator(unittest.TestCase):
    def setUp(self):
        self.r = Repo()

    def tearDown(self):
        self.r.close()

    def test_clean_repo_passes(self):
        self.r.add("good-skill", skill("good-skill", extra='version: "1.0.0"\n'))
        code, out = self.r.run()
        self.assertEqual(code, 0, out)
        self.assertIn("RESULT: PASS", out)

    def test_missing_description(self):
        self.r.add("no-desc", "---\nname: no-desc\n---\nbody\n")
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-DESC", out)

    def test_name_must_match_folder_and_format(self):
        self.r.add("folder-a", skill("Folder A"))
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-NAME ", out)
        self.assertIn("E-NAME-DIR", out)

    def test_unquoted_colon_is_parse_error(self):
        self.r.add("colon", "---\nname: colon\ndescription: Write: things. Use when asked.\n---\n")
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-FM-PARSE", out)

    def test_description_too_long(self):
        self.r.add("long", skill("long", '"' + "Use when " + "x" * 1100 + '"'))
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-DESC-LEN", out)

    def test_missing_skill_md(self):
        os.makedirs(os.path.join(self.r.root, "skills", "empty"))
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-SKILLMD", out)

    def test_broken_link_and_missing_skill_reference(self):
        self.r.add("linker", skill("linker") + "\nSee [other](../missing/SKILL.md) and " + chr(96) + "skills/ghost-skill.md" + chr(96) + ".\n")
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-LINK", out)
        self.assertIn("E-XREF", out)

    def test_valid_links_and_external_links_pass(self):
        self.r.add("a-skill", skill("a-skill") + "\n[b](../b-skill/SKILL.md) [x](https://example.com/none) [t](#top)\n")
        self.r.add("b-skill", skill("b-skill"))
        code, out = self.r.run()
        self.assertEqual(code, 0, out)

    def test_links_inside_code_fence_ignored(self):
        fence = chr(96) * 3
        self.r.add("fenced", skill("fenced") + f"\n{fence}\n[example](../nowhere/SKILL.md)\n{fence}\n")
        code, out = self.r.run()
        self.assertEqual(code, 0, out)

    def test_secret_detected(self):
        self.r.add("leaky", skill("leaky") + "\ntoken ghp_" + "a" * 36 + "\n")
        code, out = self.r.run()
        self.assertEqual(code, 1)
        self.assertIn("E-SECRET", out)

    def test_warnings_do_not_fail(self):
        self.r.add("warn", skill("warn"))  # no version -> warning
        code, out = self.r.run()
        self.assertEqual(code, 0, out)
        self.assertIn("W-VERSION", out)
        code, out = self.r.run("--warnings-as-errors")
        self.assertEqual(code, 1)

    def test_baseline_allows_known_and_flags_new(self):
        self.r.add("no-desc", "---\nname: no-desc\n---\nbody\n")
        base = os.path.join(self.r.root, "baseline.json")
        code, out = self.r.run("--write-baseline", base)
        self.assertEqual(code, 0, out)
        code, out = self.r.run("--baseline", base)
        self.assertEqual(code, 0, out)
        self.r.add("Bad Name", skill("Bad Name"))
        code, out = self.r.run("--baseline", base)
        self.assertEqual(code, 1)
        self.assertIn("E-NAME", out)

    def test_json_output(self):
        self.r.add("good-skill", skill("good-skill"))
        code, out = self.r.run("--json")
        data = json.loads(out)
        self.assertEqual(data["skills"], 1)
        self.assertEqual(data["failing"], 0)

    def test_usage_error(self):
        p = subprocess.run([sys.executable, SCRIPT, os.path.join(self.r.root, "nope")], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


class BrandBoundary(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.r.add("good-skill", skill("good-skill"))

    def test_off_by_default(self):
        self.r.file("skills/good-skill/notes.md", "Made by " + "A" + "ID" + ".\n")
        code, out = self.r.run()
        self.assertNotIn("E-BRAND", out)

    def test_bare_name_is_an_error_once_per_file(self):
        b = "A" + "ID"
        self.r.file("skills/good-skill/notes.md", f"[{b}] choice\nCredit: {b}\n")
        self.r.file("NOTICE", "Notice for " + b + "\n")
        code, out = self.r.run("--brand-boundary")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.count("E-BRAND"), 2, out)

    def test_license_copyright_holder_is_allowed(self):
        b = "A" + "ID"
        self.r.file("LICENSE", "MIT License\n\nCopyright (c) 2026 " + b + " Project\n")
        code, out = self.r.run("--brand-boundary")
        self.assertEqual(code, 0, out)
        self.r.file("LICENSE", "Copyright (c) 2026 " + b + " Project\nUse only for " + b + "\n")
        code, out = self.r.run("--brand-boundary")
        self.assertEqual(code, 1, out)

    def test_lowercase_repository_name_is_not_flagged(self):
        self.r.file("skills/good-skill/notes.md", "See aid-prj/aid-marketing-skills and MAID and AIDs.\n")
        code, out = self.r.run("--brand-boundary")
        self.assertEqual(code, 0, out)
        self.assertNotIn("E-BRAND", out)

    def test_known_file_stays_known_after_partial_cleanup(self):
        b = "A" + "ID"
        p = "skills/good-skill/notes.md"
        self.r.file(p, f"{b}\n{b}\n")
        base = os.path.join(self.r.root, "baseline.json")
        self.r.run("--brand-boundary", "--write-baseline", base)
        self.r.file(p, f"{b}\n")
        code, out = self.r.run("--brand-boundary", "--baseline", base)
        self.assertEqual(code, 0, out)
        self.r.file("README.md", b + "\n")
        code, out = self.r.run("--brand-boundary", "--baseline", base)
        self.assertEqual(code, 1, out)


GOOD_EVAL = """skill: good-skill
cases:
  c1:
    prompt: "Please do the thing for our shop."
    pass:
      - "Does the thing."
    fail:
      - "Invents facts."
    with_vs_without_skill: "With the skill the output follows the steps."
"""


class Evals(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.r.add("good-skill", skill("good-skill"))

    def test_good_eval_passes(self):
        self.r.file("evals/good-skill/cases.yaml", GOOD_EVAL)
        code, out = self.r.run("--evals")
        self.assertEqual(code, 0, out)

    def test_off_by_default(self):
        self.r.file("evals/good-skill/cases.yaml", "skill: [unclosed\n")
        code, out = self.r.run()
        self.assertNotIn("E-EVAL", out)

    def test_unparsable_eval_fails(self):
        self.r.file("evals/good-skill/cases.yaml", "skill: good-skill\ncases:\n  c1:\n    prompt: unquoted: colon\n")
        code, out = self.r.run("--evals")
        self.assertEqual(code, 1, out)
        self.assertIn("does not parse", out)

    def test_missing_fields_fail(self):
        self.r.file("evals/good-skill/cases.yaml", "skill: good-skill\ncases:\n  c1:\n    prompt: x\n")
        code, out = self.r.run("--evals")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.count("E-EVAL"), 3, out)

    def test_unknown_skill_and_missing_file_fail(self):
        self.r.file("evals/ghost/notes.txt", "x\n")
        code, out = self.r.run("--evals")
        self.assertEqual(code, 1, out)
        self.assertIn("does not name an existing skill", out)
        self.assertIn("no cases.yaml", out)


if __name__ == "__main__":
    unittest.main()
