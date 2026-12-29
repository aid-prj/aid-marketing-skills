import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR / "scripts"))
sys.path.insert(0, str(SKILL_DIR / "tests"))
import aid_dispatch_gate as gate  # noqa: E402
from test_visual_identity_gate import _opts  # noqa: E402

FIXTURES = SKILL_DIR / "tests" / "fixtures"
SKEPTICS = {
    2: "blames the AI tool",
    3: "suspects cherry-picked numbers",
    5: "one run proves nothing",
    7: "reads a scene as a procedure",
    8: "doubts second-hand words",
}
CONDITION = "moves when the box shows the condition that answers this objection"


def invented_packet():
    """Generic invented bicycle data. Contains no real reader or project."""
    personas, items, busy, distinct = [], [], [], []
    for j in range(10):
        p = {
            "id": f"R{j:02d}",
            "industry": f"industry {j}",
            "role": "marketing",
            "ai_stance": "uses AI weekly",
            "skeptic_type": SKEPTICS.get(j, "none"),
        }
        if j in SKEPTICS:
            p["moves_when"] = CONDITION
        personas.append(p)
    for n in range(1, 8):
        responses = []
        for j in range(10):
            r = {
                "persona": f"R{j:02d} reader {j}",
                "answer": "I would check the brakes.",
                "judgment": "reached",
                "pass": True,
                "evidence": "the longer stopping distance",
                "understood": True,
                "restatement": "The bike took longer to stop.",
            }
            if j in SKEPTICS:
                r["moves_when_met"] = True
                r["moves_when_cited"] = CONDITION
                r["moves_when_evidence"] = "check the brakes"
            if n == 7:
                r["reached_basis"] = "box_result"
            responses.append(r)
        item = {
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": f"Bicycle scene {n}",
            "responses": responses,
        }
        if n == 7:
            item["action_result"] = "Bicycle scene 7"
        items.append(item)
        busy.append({
            "id": n,
            "readers": [
                {
                    "persona": f"B{k:02d} busy reader",
                    "paraphrase": "The brakes need checking.",
                    "understood": True,
                    "reaction_words": "That long stop on my own ride surprised me.",
                    "reacted": True,
                    "reaction_level": 3,
                }
                for k in range(1, 11)
            ],
        })
        if n > 1:
            distinct.append({
                "id": n,
                "readers": [
                    {"persona": f"B{k:02d} busy reader", "answer": "This showed a new result.", "new_shift": True}
                    for k in range(1, 11)
                ],
            })
    record = {
        "method": "invented test fixture",
        "panel_id": "panel-test-1",
        "role": "non-maker",
        "stimuli": items,
        "busy_one_read": busy,
        "adjacent_distinctness": distinct,
        "blind_reaction_pretest": {
            "pretester_role": "blind non-maker reaction pretester",
            "blindness_attestation": {
                "inputs_given": "final boxes only",
                "maker_intent_seen": False,
                "draft_history_seen": False,
            },
            "busy_one_read": copy.deepcopy(busy),
        },
        "real_reader_reaction": {
            "reader_kind": "real",
            "read_by_role": "non-maker",
            "quotes": ["That is my commute. The stop was longer than usual."],
        },
    }
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    panel = {"schema_version": 2, "panel_id": "panel-test-1", "locked_at": "2026-12-29", "personas": personas}
    return record, sheet, panel


class PerceptionFlowShowGateTests(unittest.TestCase):
    def setUp(self):
        tmp = Path(tempfile.mkdtemp(prefix="dqg-pf-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        shutil.copytree(FIXTURES / "pass_show_article", tmp / "run")
        self.run_dir = tmp / "run"
        self.manifest = self.run_dir / "aid-run-manifest.yaml"
        self.record, self.sheet, self.panel = invented_packet()

    def attach(self, declare=True):
        for name, data in (("pf_record.json", self.record), ("pf_sheet.json", self.sheet), ("pf_panel.json", self.panel)):
            (self.run_dir / "records" / name).write_text(json.dumps(data), encoding="utf-8")
        if declare:
            self.append(
                "perception_flow_packet:\n"
                "  record_path: records/pf_record.json\n"
                "  sheet_path: records/pf_sheet.json\n"
                "  panel_path: records/pf_panel.json\n"
            )

    def append(self, text):
        with self.manifest.open("a", encoding="utf-8") as fh:
            fh.write("\n" + text)

    def show(self, stage="show"):
        rep, _ = gate.Gate(_opts(self.run_dir)).run(str(self.manifest), stage)
        return rep

    def assert_refused(self, rep, code):
        messages = "\n".join(msg for _, msg in rep.missing)
        self.assertIn(code, messages, rep.missing)

    def test_missing_real_reader_read_at_show_refused(self):
        self.record.pop("real_reader_reaction")
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def test_real_reader_read_by_maker_refused(self):
        self.record["real_reader_reaction"]["read_by_role"] = "maker"
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def test_missing_blind_pretest_refused(self):
        self.record.pop("blind_reaction_pretest")
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_BLIND_PRETEST")

    def test_failed_blind_pretest_refused(self):
        for reader in self.record["blind_reaction_pretest"]["busy_one_read"][0]["readers"][:3]:
            reader["reacted"] = False
            reader["reaction_level"] = 0
            reader["reaction_words"] = "A flat report."
        self.attach()
        self.assert_refused(self.show(), "PF_FAILED_BLIND_PRETEST")

    def test_valid_perception_flow_packet_passes(self):
        self.attach()
        import importlib.util
        original = importlib.util.spec_from_file_location
        loaded = []

        def track(name, location, *args, **kwargs):
            loaded.append(Path(str(location)).name)
            return original(name, location, *args, **kwargs)

        with mock.patch("importlib.util.spec_from_file_location", side_effect=track):
            rep = self.show()
        self.assertEqual(rep.missing, [])
        self.assertIn("check_stimulus_read_aloud.py", loaded)

    def test_non_perception_flow_packet_unaffected(self):
        # Every manifest cites the upstream perception-flow foundation lock.
        # That alone must not turn a downstream article into a perception-flow packet.
        rep = self.show()
        self.assertEqual(rep.missing, [])
        # The same packet becomes subject to the gate when the lock itself is shown.
        self.append_lock_as_draft()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def append_lock_as_draft(self):
        text = self.manifest.read_text(encoding="utf-8")
        marker = "drafts:\n"
        self.assertIn(marker, text)
        text = text.replace(marker, marker + '  - {path: locks/perception-flow-lock.md, created_at: "2026-12-29 10:00 JST"}\n', 1)
        self.manifest.write_text(text, encoding="utf-8")

    def test_other_checker_failure_refused(self):
        self.sheet["stimuli"][0]["stimulus"] = "A different bicycle scene."
        self.attach()
        self.assert_refused(self.show(), "PF_CHECK_FAILED")

    def test_unavailable_checker_refused(self):
        self.attach()
        with mock.patch.object(gate, "PERCEPTION_FLOW_CHECKER_CANDIDATES", [self.run_dir / "absent.py"], create=True):
            self.assert_refused(self.show(), "PF_CHECKER_UNAVAILABLE")


if __name__ == "__main__":
    unittest.main()
