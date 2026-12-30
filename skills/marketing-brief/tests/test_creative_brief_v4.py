"""Synthetic structure only. The script does not judge the meaning of the answers."""
from pathlib import Path
from runpy import run_path
import unittest


ROOT = Path(__file__).resolve().parents[1]
check = run_path(str(ROOT / "scripts/check_creative_brief_v4.py"))["check"]
BRIEF = """Project name: test
Project ID: 0
Brief author: role-0
Status: accepted
## 1. Purpose and role
Stimulus number: 1
Perception Flow Model transition: a→b
Flow version: v1
decision-1
## 2. Before perception
decision-2
## 3. After perception
decision-3
## 4. Insight
decision-4
## 5. Appeal content
decision-5
## 6. Tone and manner
decision-6
## 7. Considerations
decision-7
## 8. Action standard and KPI
KPI: metric-1
decision-8
## 9. Schedule
Launch date: 2000-03-01
Final approval date: 2000-02-29
## Approval
Agency lead signature: role-1
Agency signed at: 2000-01-01
Client lead signature: role-2
Client signed at: 2000-01-02
## No unbriefed rework
Unbriefed requests are not owed.
"""


class TestCreativeBrief(unittest.TestCase):
    def test_all_transitions(self):
        for i, pair in enumerate(zip("abcdefg", "bcdefgh")):
            for number in (str(i + 1), "①②③④⑤⑥⑦"[i]):
                brief = BRIEF.replace("number: 1", "number: " + number).replace("a→b", " → ".join(pair))
                self.assertEqual(check(brief, True), ("APPROVAL RECORDED", []))

    def test_missing_lines_and_empty_template(self):
        for line in BRIEF.splitlines():
            with self.subTest(line=line):
                self.assertTrue(check(BRIEF.replace(line + "\n", ""))[1])
        template = (ROOT / "assets/creative-brief-template.md").read_text(encoding="utf-8")
        self.assertEqual(sum(e.startswith("Missing decision:") for e in check(template)[1]), 8)

    def test_bad_substitutions(self):
        for old, new in (("a→b", "b→c"), ("a→b", "a→b→c"), ("number: 1", "number: 1,2"),
                         ("number: 1", "number: 1\nStimulus number: 1"),
                          ("decision-5", "<field: placeholder>"), ("decision-6", "Tone and manner"),
                          ("decision-7", "decision-7\nStimulus number: 1"), ("role-0", "Brief author"),
                         ("decision-3", "Decision-2"), ("decision-1", "<purpose>"),
                         ("decision-6", "Objective of this field: instruction\nTone and manner:"),
                         ("decision-8", "Action standard: TBD"), ("metric-1", "<measure>"),
                         ("role-1", "pending"), ("role-2", "未承認"), ("role-2", "<role>"),
                         ("2000-01-01", "pending"), ("2000-01-02", "9999-01-02"),
                         ("2000-01-02", "2000-13-02"), ("2000-02-29", "2000-02-30"),
                         ("2000-03-01", "2000-02-28"), ("not owed", "required")):
            with self.subTest(old=old, new=new):
                self.assertTrue(check(BRIEF.replace(old, new))[1])

    def test_pending_has_no_approval(self):
        for status in ("draft", "issued"):
            brief = BRIEF.replace("accepted", status).replace("role-1", "未承認").replace(
                "2000-01-01", "pending").replace("2000-03-01", "planned: pending")
            self.assertEqual(check(brief), (status.upper() + " (approval pending)", []))
            self.assertTrue(check(brief, True)[1])
            self.assertTrue(check(brief.replace(status, "accepted"))[1])
