"""Regression tests for the gate code reported when a control item is selected."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_perception_flow_show_gate as show_gate  # noqa: E402


class ControlSelectedGateTests(unittest.TestCase):
    setUp = show_gate.PerceptionFlowShowGateTests.setUp
    attach = show_gate.PerceptionFlowShowGateTests.attach
    append = show_gate.PerceptionFlowShowGateTests.append
    show = show_gate.PerceptionFlowShowGateTests.show

    def messages(self):
        self.attach()
        return [msg for _, msg in self.show().missing]

    def test_selected_control_uses_dedicated_gate_code(self):
        src = self.record["candidates"][2]["candidates"][0]
        ctl = copy.deepcopy(src)
        ctl.update({"id": "ctl_3", "control": True})
        self.record["candidates"][2]["candidates"].append(ctl)
        winner = self.record["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner["candidate_id"] = "ctl_3"
        messages = self.messages()
        control = [m for m in messages if "CONTROL_ITEM_SELECTED" in m]
        self.assertTrue(control, messages)
        for m in control:
            self.assertTrue(m.startswith("[PF_CONTROL_SELECTED] "), messages)

    def test_renamed_punctuation_copy_uses_dedicated_gate_code(self):
        src = self.record["stimuli"][2]
        text = src["stimulus"]
        pool = self.record["candidates"][2]["candidates"]
        ctl = copy.deepcopy(pool[0])
        ctl.update({"id": "ctl_3", "control": True, "text": text})
        ren = copy.deepcopy(pool[0])
        ren.update({"id": "c3_9", "text": text.rstrip("。.")})
        pool.extend([ctl, ren])
        winner = self.record["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner.update({"candidate_id": "c3_9", "text": ren["text"]})
        self.record["stimuli"][2]["stimulus"] = ren["text"]
        self.sheet["stimuli"][2]["stimulus"] = ren["text"]
        messages = self.messages()
        control = [m for m in messages if "CONTROL_ITEM_SELECTED" in m]
        self.assertTrue(control, messages)
        for m in control:
            self.assertTrue(m.startswith("[PF_CONTROL_SELECTED] "), messages)

    def test_unresolved_selection_is_a_check_failure(self):
        winner = self.record["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner["candidate_id"] = "missing_candidate"
        messages = self.messages()
        unresolved = [m for m in messages if "CANDIDATE_ID_UNRESOLVED" in m]
        self.assertTrue(unresolved, messages)
        for m in unresolved:
            self.assertTrue(m.startswith("[PF_CHECK_FAILED] "), messages)


if __name__ == "__main__":
    unittest.main()
