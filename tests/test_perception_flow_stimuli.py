import copy
import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills" / "perception-flow" / "scripts" / "check_stimulus_read_aloud.py"
spec = importlib.util.spec_from_file_location("check_stimulus_read_aloud", PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

SKEPTICS = {
    2: "blames the AI tool",
    3: "suspects cherry-picked numbers",
    5: "one run proves nothing",
    7: "reads a scene as a procedure",
    8: "doubts second-hand words",
}


def panel(moves=True, version=2):
    personas = []
    for j in range(10):
        item = {
            "id": f"R{j:02d}",
            "industry": f"industry {j}",
            "role": "marketing",
            "ai_stance": "uses AI weekly",
            "skeptic_type": SKEPTICS.get(j, "none"),
        }
        if j in SKEPTICS and moves:
            item["moves_when"] = "moves when the box shows the condition that answers this objection"
        personas.append(item)
    return {"schema_version": version, "panel_id": "panel-test-1", "locked_at": "2026-12-29", "personas": personas}


def record(role="maker", judgments=None):
    items = []
    for n in range(1, 8):
        responses = []
        for j in range(10):
            judgment = "reached"
            if judgments and j in judgments.get(n, {}):
                judgment = judgments[n][j]
            responses.append({
                "persona": f"R{j:02d} reader {j}",
                "answer": "I would check the brakes.",
                "judgment": judgment,
                "pass": judgment == "reached",
                "evidence": "the longer stopping distance",
                "understood": True,
                "restatement": "The rider braked hard and the bike took longer to stop.",
            })
            if j in SKEPTICS and judgment in ("reached", "softened"):
                responses[-1]["moves_when_met"] = True
                responses[-1]["moves_when_cited"] = "moves when the box shows the condition that answers this objection"
        items.append({
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": f"Bicycle scene {n}",
            "responses": responses,
        })
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    busy = []
    for n in range(1, 8):
        busy.append({
            "id": n,
            "readers": [
                {"persona": f"B{k:02d} busy reader", "paraphrase": "The brakes need checking.", "understood": True}
                for k in range(1, 11)
            ],
        })
    return {"method": "test fixture", "panel_id": "panel-test-1", "role": role, "stimuli": items, "busy_one_read": busy}, sheet


class StimulusReadAloudTest(unittest.TestCase):
    def test_calibrated_floors_pass(self):
        r, s = record()
        self.assertEqual(mod.check(r, s, panel())[0], [])

    def test_missing_panel_fails(self):
        r, s = record()
        self.assertTrue(any("panel file is required" in e for e in mod.check(r, s)[0]))

    def test_non_skeptic_floor_fails(self):
        marks = {n: {0: "other", 1: "other"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        self.assertTrue(any("non-skeptics reached" in e for e in mod.check(r, s, panel())[0]))

    def test_panel_reached_floor_fails(self):
        # five skeptics other, five non-skeptics reached: panel reached 5/10
        marks = {n: {2: "other", 3: "other", 5: "other", 7: "other", 8: "other"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("panel reached" in e for e in errors))

    def test_softened_counts_toward_shift_not_reach(self):
        marks = {n: {2: "softened", 3: "softened", 5: "reached", 7: "reached", 8: "reached"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        self.assertEqual(mod.check(r, s, panel())[0], [])

    def test_skeptic_shift_floor_fails(self):
        marks = {n: {2: "other", 3: "other", 5: "other", 7: "other", 8: "softened"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        self.assertTrue(any("named skeptics" in e for e in mod.check(r, s, panel())[0]))

    def test_sequence_fails_when_a_skeptic_never_shifts(self):
        marks = {n: {2: "other"} for n in range(1, 8)}
        # keep per-box floors: other skeptics reached
        for n in range(1, 8):
            marks[n].update({3: "reached", 5: "reached", 7: "reached", 8: "reached"})
        r, s = record(judgments=marks)
        self.assertTrue(any("sequence R02" in e for e in mod.check(r, s, panel())[0]))

    def test_sequence_softened_needs_designed_stage(self):
        # R05 is one run proves nothing, designed stages 6 and 7.
        marks = {}
        for n in range(1, 8):
            marks[n] = {5: "softened" if n in (1, 2, 3) else "other"}
        r, s = record(judgments=marks)
        self.assertTrue(any("sequence R05" in e for e in mod.check(r, s, panel())[0]))

    def test_sequence_softened_with_designed_stage_passes(self):
        marks = {}
        for n in range(1, 8):
            marks[n] = {5: "softened" if n in (1, 2, 6) else "other"}
        r, s = record(judgments=marks)
        errors = mod.check(r, s, panel())[0]
        self.assertFalse(any("sequence R05" in e for e in errors))

    def test_sequence_reached_only_on_non_designed_box_fails(self):
        # R05 is one run proves nothing, designed stages 6 and 7.
        marks = {n: {5: "reached" if n == 5 else "other"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        errors, lines = mod.check(r, s, panel())
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].startswith("sequence R05:"), errors)
        self.assertIn("sequence: FAIL", lines)

        maker, _ = record(role="maker")
        nonmaker, _ = record(role="non-maker", judgments=marks)
        pair_errors = mod.check_pair(maker, nonmaker, s, panel())[0]
        self.assertTrue(any(e.startswith("non-maker: sequence R05:") for e in pair_errors), pair_errors)

    def test_sequence_reached_on_designed_box_passes(self):
        marks = {n: {5: "reached" if n == 6 else "other"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        self.assertEqual(mod.check(r, s, panel())[0], [])

    def test_sequence_non_designed_reach_and_designed_softening_needs_three_boxes(self):
        marks = {n: {5: {5: "reached", 6: "softened"}.get(n, "other")} for n in range(1, 8)}
        r, s = record(judgments=marks)
        errors = mod.check(r, s, panel())[0]
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].startswith("sequence R05:"), errors)

        marks[1][5] = "softened"
        r, s = record(judgments=marks)
        self.assertEqual(mod.check(r, s, panel())[0], [])

    def test_missing_moves_when_fails(self):
        r, s = record()
        self.assertTrue(any("moves_when" in e for e in mod.check(r, s, panel(moves=False))[0]))

    def test_schema_v1_panel_fails(self):
        r, s = record()
        self.assertTrue(any("schema_version" in e for e in mod.check(r, s, panel(version=1))[0]))

    def test_softened_on_non_skeptic_fails(self):
        r, s = record(judgments={1: {0: "softened"}})
        self.assertTrue(any("not a named skeptic" in e for e in mod.check(r, s, panel())[0]))

    def test_changed_sheet_text_fails(self):
        r, s = record()
        s["stimuli"][0]["stimulus"] = "Different scene"
        self.assertTrue(mod.check(r, s, panel())[0])

    def test_missing_stimulus_fails(self):
        r, s = record()
        r["stimuli"].pop()
        self.assertTrue(mod.check(r, s, panel())[0])

    def test_repeated_persona_fails(self):
        r, s = record()
        r["stimuli"][0]["responses"][1] = copy.deepcopy(r["stimuli"][0]["responses"][0])
        self.assertTrue(mod.check(r, s, panel())[0])

    def test_record_without_free_text_responses_names_the_format(self):
        r, s = record()
        for x in r["stimuli"]:
            x["exact_text_multiple_choice_tests"] = []
            del x["responses"]
        r["status"] = "INCOMPLETE"
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("documented free-text format" in e for e in errors))
        self.assertTrue(any("status" in e for e in errors))

    def test_missing_panel_id_fails(self):
        r, s = record()
        del r["panel_id"]
        self.assertTrue(any("panel_id is missing" in e for e in mod.check(r, s, panel())[0]))

    def test_pass_disagreeing_with_judgment_fails(self):
        r, s = record()
        r["stimuli"][0]["responses"][0]["judgment"] = "softened"
        self.assertTrue(any("disagrees" in e for e in mod.check(r, s, panel())[0]))

    def test_personas_outside_panel_fail(self):
        r, s = record()
        r["stimuli"][2]["responses"][4]["persona"] = "X04 someone else"
        self.assertTrue(any("not the locked panel" in e for e in mod.check(r, s, panel())[0]))

    def test_maker_pretest_mostly_restated_is_invalid(self):
        r, s = record(role="maker")
        for x in r["stimuli"]:
            for resp in x["responses"][:6]:
                resp["judgment"] = "restated"
                resp["pass"] = False
        self.assertTrue(any("more than half" in e for e in mod.check(r, s, panel())[0]))

    def test_pair_with_same_panel_passes(self):
        m, s = record(role="maker")
        n, _ = record(role="non-maker")
        self.assertEqual(mod.check_pair(m, n, s, panel())[0], [])

    def test_pair_with_different_panels_fails(self):
        m, s = record(role="maker")
        n, _ = record(role="non-maker")
        n["panel_id"] = "panel-other"
        self.assertTrue(any("same locked panel" in e for e in mod.check_pair(m, n, s, panel())[0]))

    def test_pair_applies_sequence_gate(self):
        marks = {n: {2: "other"} for n in range(1, 8)}
        m, s = record(role="maker")
        n, _ = record(role="non-maker", judgments=marks)
        self.assertTrue(any("sequence R02" in e for e in mod.check_pair(m, n, s, panel())[0]))


if __name__ == "__main__":
    unittest.main()


V17_REJECTED = [
    "会議前に企画案だけを頼んだあと、返ってきた案が課題とずれていたので、頼み始めの順番ではなかったかと疑っている。",
    "同じ担当者と相談で、先に答えを求めた案は的がずれ、先に課題を確かめた案は会議で使えた。",
    "社名も業界名も外した相談でも、返ってきたのは案ではなく、何を解決したいのかを確かめる問いである。",
    "売上の相談で、案より先に何を解決したいかと聞かれ、答える中で問題は新規ではなく既存客の離れだと分かった。",
    "返ってきたメモは根拠と不明点に分かれており、いつもなら何度も直す所を、ほとんど直さずに会議へ出せている。",
    "翌月の売上報告でも、その次の販促計画でも、同じ依頼文のまま使えたので、毎回作り直さなくてよい。",
    "同僚がまた案を直しているのを見て、自分が使った依頼文を渡すと、同僚も課題を先に確かめてから案を受け取っている。",
]

MESSAGE_FORM = [
    "企画案だけを頼むと、課題とずれた案が返りませんか。",
    "同じ相談でも、先に課題を確かめると、会議で使える案になります。",
]


class StimulusFormTest(unittest.TestCase):
    def test_rejected_v17_set_fails_form(self):
        failed = [i for i, text in enumerate(V17_REJECTED, 1) if mod.stimulus_form_errors(text)]
        self.assertGreaterEqual(len(failed), 5)
        for i in (1, 4, 5, 6, 7):
            self.assertTrue(mod.stimulus_form_errors(V17_REJECTED[i - 1]), V17_REJECTED[i - 1])

    def test_rejected_v17_boxes_are_known_bad_for_the_outcome_test(self):
        # Boxes 2 and 3 are third-person scene reports. The secondary form screen
        # does not have to catch them. They remain known-bad because they narrate
        # a scene instead of stating something that causes the shift.
        self.assertEqual(len(V17_REJECTED), 7)

    def test_message_form_passes(self):
        for text in MESSAGE_FORM:
            with self.subTest(text=text):
                self.assertEqual(mod.stimulus_form_errors(text), [])

    def test_first_person_fails(self):
        self.assertTrue(any("first-person" in e for e in mod.stimulus_form_errors("私は企画案を頼みましたか。")))

    def test_inner_state_fails(self):
        self.assertTrue(any("inner-state" in e for e in mod.stimulus_form_errors("課題のずれに気づいたはずです。")))

    def test_long_sentence_fails(self):
        text = "あ" * 53 + "。"
        self.assertTrue(any("over 52" in e for e in mod.stimulus_form_errors(text)))

    def test_record_fails_when_stimulus_is_narration(self):
        r, s = record()
        r["stimuli"][0]["stimulus"] = V17_REJECTED[0]
        s["stimuli"][0]["stimulus"] = V17_REJECTED[0]
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("form:" in e for e in errors))

    def test_missing_first_read_fails(self):
        r, s = record()
        for item in r["stimuli"]:
            for resp in item["responses"]:
                resp.pop("understood", None)
                resp.pop("restatement", None)
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("first-read comprehension" in e for e in errors))

    def test_low_first_read_fails(self):
        r, s = record()
        for resp in r["stimuli"][2]["responses"][:3]:
            resp["understood"] = False
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 3: first-read comprehension 7/10" in e for e in errors))


V18_BOX4 = "売上の相談では案より先に問いが返るので、課題は新規ではなく既存客の離れだと見えてきます。"


class PrePanelGateTest(unittest.TestCase):
    def test_v18_box4_unsupported_cause_fails_without_support(self):
        r, s = record()
        r["stimuli"][3]["stimulus"] = V18_BOX4
        s["stimuli"][3]["stimulus"] = V18_BOX4
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 4: causation" in e for e in errors), errors)

    def test_v18_box4_passes_causation_when_marked_example(self):
        text = "たとえば、" + V18_BOX4
        r, s = record()
        r["stimuli"][3]["stimulus"] = text
        s["stimuli"][3]["stimulus"] = text
        errors = mod.check(r, s, panel())[0]
        self.assertFalse(any("stimulus 4: causation" in e for e in errors), errors)

    def test_missing_busy_one_read_fails(self):
        r, s = record()
        r.pop("busy_one_read")
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("busy-reader one-read test is missing" in e for e in errors))

    def test_busy_one_read_below_floor_fails(self):
        r, s = record()
        for reader in r["busy_one_read"][3]["readers"][:3]:
            reader["understood"] = False
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 4: busy-reader one-read comprehension 7/10" in e for e in errors))

    def test_skeptic_shift_without_moves_when_citation_fails(self):
        r, s = record()
        for resp in r["stimuli"][0]["responses"]:
            if resp["persona"].startswith("R08"):
                resp.pop("moves_when_cited", None)
                resp.pop("moves_when_met", None)
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("R08 is judged reached without applying" in e for e in errors), errors)
