"""A named step cannot be left out, run late or explained away."""
import copy
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_step_record import check, required, table_rows  # noqa: E402

SKILL = ROOT / "skills" / "tagline"


def full_record():
    rows = list(table_rows((SKILL / "SKILL.md").read_text(encoding="utf-8")))
    before, after = [], []
    for when, cell in rows:
        for group in required(cell):
            event = {"skill": group[0], "status": "run", "found": "what this step found, in words"}
            (before if when.lower().startswith("before drafting") else after).append(event)
    events = [{"step": "picks", "picks": ["2", "6"]}] + before + [{"step": "first_draft"}] + after
    events.append({"step": "post_qa_check", "status": "run", "found": "no refresh is due after this run"})
    return {"events": events}


class StepRecord(unittest.TestCase):
    def setUp(self):
        self.record = full_record()

    def row(self, skill):
        return next(e for e in self.record["events"] if e.get("skill") == skill)

    def assert_says(self, words):
        problems = check(SKILL, self.record)
        self.assertTrue(any(words in p for p in problems), problems)

    def test_complete_record_passes(self):
        self.assertEqual(check(SKILL, self.record), [])

    def test_a_left_out_step_fails(self):
        self.record["events"].remove(self.row("stac-objective-setting"))
        self.assert_says("stac-objective-setting: not on record")

    def test_a_reason_of_convenience_fails(self):
        self.row("sway-audit").update(status="not_run", found="the line is very short")
        self.assert_says("sway-audit: status must be")

    def test_a_before_step_done_afterwards_fails(self):
        event = self.row("stac-objective-setting")
        self.record["events"].remove(event)
        self.record["events"].append(event)
        self.assert_says("recorded after the first draft")

    def test_blocked_names_what_is_missing_and_what_was_tried(self):
        row = self.row("unique-selling-proposition")
        row.update(status="blocked", missing="no")
        self.assert_says("blocked needs 'missing'")
        self.assert_says("blocked needs 'tried'")

    def test_only_a_conditional_row_may_not_apply(self):
        self.row("ja-en-anti-slop").update(status="not_applicable", because="nothing to finish here")
        self.assert_says("cannot be not_applicable")

    def test_picks_come_before_the_first_line(self):
        self.record["events"].pop(0)
        self.assert_says("picks:")

    def test_post_qa_check_is_required(self):
        self.record["events"].pop()
        self.assert_says("post_qa_check")

    def test_record_is_not_changed_by_the_check(self):
        kept = copy.deepcopy(self.record)
        check(SKILL, self.record)
        self.assertEqual(kept, self.record)


if __name__ == "__main__":
    unittest.main()
