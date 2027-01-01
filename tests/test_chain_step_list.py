"""A run of several steps keeps its list, rereads it and starts nothing early."""
import copy
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from check_step_record import check_chain  # noqa: E402


def recap(now, done, nxt):
    return {"step": "recap", "done": done, "now": now, "skill": "some-skill", "next": nxt}


GOOD = {
    "plan": [
        {"name": "one", "skill": "some-skill", "answer": "pick"},
        {"name": "two", "skill": "some-skill"},
    ],
    "events": [
        recap("one", [], "two"), {"step": "begin", "name": "one"},
        {"step": "output", "name": "one", "output": "a board of works"},
        {"step": "answer", "name": "one", "quote": "2 6"},
        recap("two", ["one"], "none"), {"step": "begin", "name": "two"},
        {"step": "output", "name": "two", "output": "three directions"},
    ],
}


class ChainStepList(unittest.TestCase):
    def broken(self, drop):
        record = copy.deepcopy(GOOD)
        del record["events"][drop]
        return " / ".join(check_chain(record))

    def test_a_full_record_passes(self):
        self.assertEqual(check_chain(GOOD), [])

    def test_no_list_fails(self):
        self.assertTrue(check_chain({"events": GOOD["events"]}))

    def test_no_reread_before_a_step_fails(self):
        self.assertIn("without rereading", self.broken(4))

    def test_no_output_before_the_next_step_fails(self):
        self.assertIn("had its output", self.broken(2))

    def test_no_pick_before_the_next_step_fails(self):
        self.assertIn("person's answer", self.broken(3))

    def test_a_step_left_out_needs_the_persons_words(self):
        record = copy.deepcopy(GOOD)
        record["events"][:4] = [{"step": "leave_out", "name": "one", "status": "owner_skipped",
                                 "quote": "skip the first one"}]
        self.assertEqual(check_chain(record), [])
        record["events"][0]["quote"] = ""
        self.assertTrue(check_chain(record))


if __name__ == "__main__":
    unittest.main()
