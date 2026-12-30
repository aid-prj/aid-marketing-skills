"""Rebuild checks use synthetic identifiers, with no channel-specific fixtures."""
import unittest

from test_check_preflight import record, row
from scripts.check_preflight import check_preflight


class RevisionEvidence(unittest.TestCase):
    def setUp(self):
        self.data = record()
        self.p = self.data["preflight"]
        self.p.pop("skip_action")
        self.p.update(action="intent", selected=None, preferred="B",
                      hold="missing route", gap="route", fixable=False)

    def deliver(self):
        return check_preflight(self.data, "\n\n".join(
            r["text"] for r in self.p["rounds"][-1]))

    def fail_batch(self):
        for r in self.p["rounds"][-1]:
            r["reader"] = [5, 5, 4, 4, 4, 4]

    def test_writing_pass_and_release_hold_are_independent(self):
        result = self.deliver()
        self.assertFalse(result["scores"]["B"]["passed"])
        self.assertEqual(result["writing_issues"]["B"], [])
        self.p["rounds"][0][1]["votes"] = "yyyn"
        with self.assertRaisesRegex(ValueError, "Prefer"):
            self.deliver()

    def test_missing_route_does_not_excuse_weak_writing(self):
        self.fail_batch()
        with self.assertRaisesRegex(ValueError, "Rebuild"):
            self.deliver()
        self.p["rounds"].append([row(i) for i in "DEF"])
        self.p["preferred"] = "D"
        self.fail_batch()
        with self.assertRaisesRegex(ValueError, "Rebuild"):
            self.deliver()
        self.data["creative"] = {}
        with self.assertRaisesRegex(ValueError, "Rebuild"):
            check_preflight(self.data)

    def test_evidence_must_match_the_failed_test_and_source(self):
        self.fail_batch()
        self.p.update(gap="scope", hold="missing scope",
                      barrier=dict(kind="offer", checked="brief", row="B",
                                   test="reader", impact="constraint"))
        self.assertEqual(self.deliver()["writing_issues"]["B"], ["reader"])
        for field, value in (("kind", "destination"), ("checked", "absent"),
                             ("row", "A"), ("test", "line"), ("impact", "scope")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                before = self.p["barrier"].copy()
                self.p["barrier"][field] = value
                try:
                    self.deliver()
                finally:
                    self.p["barrier"] = before

    def test_next_decision_rescores_every_text_and_rejects_recycled_approaches(self):
        self.fail_batch()
        self.p["rounds"].append([row(i) for i in "DEF"])
        self.fail_batch()
        self.p["rounds"].append([row(i) for i in "GHI"])
        self.p["preferred"] = "G"
        with self.assertRaises(ValueError):
            self.deliver()
        self.p["restarts"] = [dict(after=2, row="D", test="reader", change="J")]
        result = self.deliver()
        self.assertEqual(len(result["scores"]), 10)
        self.assertEqual(result["writing_issues"]["D"], ["reader"])
        self.assertEqual(result["writing_issues"]["G"], [])
        self.assertIsNone(result["selected"])
        self.p["restarts"][0]["row"] = "B"
        with self.assertRaises(ValueError):
            self.deliver()
        self.p["restarts"][0]["row"] = "D"
        self.p["rounds"][2][0]["angle"] = row("A")["angle"]
        with self.assertRaisesRegex(ValueError, "angle"):
            self.deliver()
        self.p["rounds"][2][0]["angle"] = row("G")["angle"]
        self.p["rounds"][2][0]["text"] = row("A")["text"] + "!"
        with self.assertRaisesRegex(ValueError, "Repeated"):
            self.deliver()

    def test_false_restart_does_not_validate(self):
        self.p["restarts"] = [dict(after=2, row="D", test="reader", change="J")]
        with self.assertRaises(ValueError):
            self.deliver()

    def test_withdrawn_source_is_not_a_barrier_receipt(self):
        self.fail_batch()
        self.data["events"].extend([
            dict(kind="opened", feature="R", offer="A", verified=True,
                 observation="X", source="S"),
            dict(kind="withdraw", feature="R"),
        ])
        self.p.update(gap="scope", hold="missing scope",
                      barrier=dict(kind="rights", checked="S", row="B",
                                   test="reader", impact="constraint"))
        with self.assertRaisesRegex(ValueError, "recorded source"):
            self.deliver()
