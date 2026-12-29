import copy
import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills" / "perception-flow" / "scripts" / "check_stimulus_read_aloud.py"
spec = importlib.util.spec_from_file_location("check_stimulus_read_aloud", PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

SKEPTICS = ["blames the AI tool", "suspects cherry-picked numbers", "one run proves nothing"]


def panel():
    return {
        "panel_id": "panel-test-1",
        "locked_at": "2026-12-29",
        "personas": [
            {"id": f"R{j:02d}", "industry": f"industry {j}", "role": "marketing", "ai_stance": "uses AI weekly",
             "skeptic_type": SKEPTICS[j] if j < 3 else "none"}
            for j in range(10)
        ],
    }


def record(passes=8, role="maker"):
    items = []
    for n in range(1, 8):
        items.append({
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": f"Bicycle scene {n}",
            "responses": [
                {"persona": f"R{j:02d} reader {j}", "answer": "I would check the brakes.",
                 "judgment": "reached" if j < passes else "other", "pass": j < passes,
                 "evidence": "the longer stopping distance"}
                for j in range(10)
            ],
        })
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    return {"method": "test fixture", "panel_id": "panel-test-1", "role": role, "stimuli": items}, sheet


class StimulusReadAloudTest(unittest.TestCase):
    def test_eight_of_ten_passes(self):
        r, s = record(8)
        self.assertEqual(mod.check(r, s, panel())[0], [])

    def test_seven_of_ten_fails(self):
        r, s = record(8)
        r["stimuli"][3]["responses"][0]["pass"] = False
        r["stimuli"][3]["responses"][0]["judgment"] = "other"
        self.assertTrue(mod.check(r, s)[0])

    def test_changed_sheet_text_fails(self):
        r, s = record(10)
        s["stimuli"][0]["stimulus"] = "Different scene"
        self.assertTrue(mod.check(r, s)[0])

    def test_missing_stimulus_fails(self):
        r, s = record(10)
        r["stimuli"].pop()
        self.assertTrue(mod.check(r, s)[0])

    def test_repeated_persona_fails(self):
        r, s = record(10)
        r["stimuli"][0]["responses"][1] = copy.deepcopy(r["stimuli"][0]["responses"][0])
        self.assertTrue(mod.check(r, s)[0])

    def test_record_without_free_text_responses_names_the_format(self):
        r, s = record(10)
        for x in r["stimuli"]:
            x["exact_text_multiple_choice_tests"] = []
            del x["responses"]
        r["status"] = "INCOMPLETE"
        errors = mod.check(r, s)[0]
        self.assertTrue(any("documented free-text format" in e for e in errors))
        self.assertTrue(any("status" in e for e in errors))

    def test_choice_response_fails(self):
        r, s = record(10)
        r["stimuli"][0]["responses"][0] = {"persona": "R00 reader 0", "choice": "target", "pass": True, "evidence": "x"}
        self.assertTrue(any("choice" in e for e in mod.check(r, s)[0]))

    def test_missing_panel_id_fails(self):
        r, s = record(10)
        del r["panel_id"]
        self.assertTrue(any("panel_id is missing" in e for e in mod.check(r, s)[0]))

    def test_missing_judgment_fails(self):
        r, s = record(10)
        del r["stimuli"][0]["responses"][0]["judgment"]
        self.assertTrue(any("judgment" in e for e in mod.check(r, s)[0]))

    def test_pass_disagreeing_with_judgment_fails(self):
        r, s = record(10)
        r["stimuli"][0]["responses"][0]["judgment"] = "restated"
        self.assertTrue(any("disagrees" in e for e in mod.check(r, s)[0]))

    def test_personas_outside_panel_fail(self):
        r, s = record(10)
        r["stimuli"][2]["responses"][4]["persona"] = "X04 someone else"
        self.assertTrue(any("not the locked panel" in e for e in mod.check(r, s, panel())[0]))

    def test_panel_with_too_few_skeptic_types_fails(self):
        r, s = record(10)
        p = panel()
        for persona in p["personas"]:
            persona["skeptic_type"] = "none"
        self.assertTrue(any("skeptic" in e for e in mod.check(r, s, p)[0]))

    def test_maker_pretest_mostly_restated_is_invalid(self):
        r, s = record(10, role="maker")
        for x in r["stimuli"]:
            for resp in x["responses"][:6]:
                resp["judgment"] = "restated"
                resp["pass"] = False
            for resp in x["responses"][6:]:
                resp["judgment"] = "reached"
                resp["pass"] = True
        self.assertTrue(any("mostly" in e or "more than half" in e for e in mod.check(r, s)[0]))

    def test_pair_with_same_panel_passes(self):
        m, s = record(9, role="maker")
        n, _ = record(8, role="non-maker")
        self.assertEqual(mod.check_pair(m, n, s, panel())[0], [])

    def test_pair_with_different_panels_fails(self):
        m, s = record(9, role="maker")
        n, _ = record(8, role="non-maker")
        n["panel_id"] = "panel-other"
        self.assertTrue(any("same locked panel" in e for e in mod.check_pair(m, n, s)[0]))


if __name__ == "__main__":
    unittest.main()
