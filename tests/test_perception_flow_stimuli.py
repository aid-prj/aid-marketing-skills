import copy
import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills" / "perception-flow" / "scripts" / "check_stimulus_read_aloud.py"
spec = importlib.util.spec_from_file_location("check_stimulus_read_aloud", PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def record(passes=8):
    items = []
    for n in range(1, 8):
        items.append({
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": f"Bicycle scene {n}",
            "responses": [
                {"persona": f"reader {j}", "answer": "I would check the brakes.", "pass": j < passes, "evidence": "the longer stopping distance"}
                for j in range(10)
            ],
        })
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    return {"method": "test fixture", "stimuli": items}, sheet


class StimulusReadAloudTest(unittest.TestCase):
    def test_eight_of_ten_passes(self):
        r, s = record(8)
        self.assertEqual(mod.check(r, s)[0], [])

    def test_seven_of_ten_fails(self):
        r, s = record(8)
        r["stimuli"][3]["responses"][0]["pass"] = False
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
        r["stimuli"][0]["responses"][0] = {"persona": "reader 0", "choice": "target", "pass": True, "evidence": "x"}
        self.assertTrue(any("choice" in e for e in mod.check(r, s)[0]))


if __name__ == "__main__":
    unittest.main()
