"""Regression coverage for canonical names, discovery and old raw URLs."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from skill_catalog import compatibility_names
from sync_skill_paths import check, read_index


class PublishedPaths(unittest.TestCase):
    def test_sources_and_copies_match(self):
        count, renamed, files = check(ROOT)
        rows, aliases, _ = read_index(ROOT)
        self.assertEqual(count, len(rows))
        self.assertEqual(renamed, len(aliases))
        self.assertGreaterEqual(files, renamed)
        for row in rows:
            with self.subTest(name=row["name"]):
                entry = ROOT / row["path"]
                old = ROOT / "skills" / row["previous_name"] / "SKILL.md"
                self.assertEqual(entry.read_bytes(), old.read_bytes())

    def test_codes_are_search_keys_not_paths(self):
        rows, _, names = read_index(ROOT)
        for row in rows:
            expected = row.get("redirect_to", row["name"])
            for key in [row["name"], row["previous_name"], *row["legacy_ids"]]:
                self.assertEqual(names[key], expected)
        for code, expected in (("FW-JO-001", "perception-flow-model"),
                               ("FW-EXP-008", "brand-lift-study-design"),
                               ("google-brand-lift", "brand-lift-study-design"),
                               ("FW-DM-026", "internal-approval-proposal"),
                               ("SK-DM-026", "internal-approval-proposal"),
                               ("FW-JO-027", "marketing-problem-triage"),
                               ("SK-W15-JE", "note-and-x-seo-writing-ja")):
            self.assertEqual(names[code], expected)
        data = json.loads((ROOT / "skills-index.json").read_text(encoding="utf-8"))
        self.assertEqual([entry["name"] for entry in data["entry_points"]],
                         ["aid-marketer", "aid-marketer-en"])
        self.assertEqual(len(set(r["name"] for r in rows + data["entry_points"] + data["supporting_files"])),
                         len(rows) + len(data["entry_points"]) + len(data["supporting_files"]))

    def test_chained_or_ambiguous_paths_cannot_hide_a_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            for names in [[("first", "next"), ("next", "first")],
                          [("a", "c"), ("b", "c")], [("a", "b"), ("a", "c")],
                          [("../name", "changed")]]:
                data = {"version": 1, "skills": [{"previous_name": a, "name": b} for a, b in names]}
                (Path(temp) / "skills-index.json").write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    compatibility_names(temp)
