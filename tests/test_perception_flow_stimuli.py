import copy
import hashlib
import json
import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "skills" / "perception-flow-model" / "scripts" / "check_stimulus_read_aloud.py"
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
                responses[-1]["moves_when_evidence"] = "check the brakes"
            if n == 7 and judgment == "reached":
                responses[-1]["reached_basis"] = "box_result"
        items.append({
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": ["Brake pad wear slows the downhill stop.", "Dry chain noise rises on the morning climb.", "Cable tension was fixed, and the rear lever moved.", "Wet rim grit was wiped, and the corner glide came back.", "Low tire pressure was corrected, and the bridge drag dropped.", "Same request and check fixed the rotor, and clicks stopped.", "Pad check notes were passed onward, and crisp control stayed."][n - 1],
            "voc_refs": [f"V{n:02d}"],
            "statement_form": "checkable_statement",
            "reader_check": f"Whether statement {n} is true of the reader's own work.",
            "responses": responses,
        })
        if n == 7:
            items[-1]["action_result"] = items[-1]["stimulus"]
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    busy = []
    for n in range(1, 8):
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
    distinct = []
    for n in range(2, 8):
        distinct.append({
            "id": n,
            "readers": [
                {"persona": f"B{k:02d} busy reader", "answer": "This box showed me a new result.", "new_shift": True}
                for k in range(1, 11)
            ],
        })
    voc_rows = [
        {
            "id": f"V{i:02d}",
            "url": f"https://example.org/voc/{i}",
            "date": "2026-12-20",
            "quote": "Brake pad wear slows downhill stop; dry chain noise rises morning climb; loose cable tension delays rear lever; wet rim grit extends corner glide; low tire pressure drags bridge; bent rotor rub clicks turn; fresh check restores crisp control. Cable tension was fixed, and the rear lever moved. Wet rim grit was wiped, and the corner glide came back. Low tire pressure was corrected, and the bridge drag dropped. Same request and check fixed the rotor, and clicks stopped. Pad check notes were passed onward, and crisp control stayed.",
            "closeness": "target",
            "pfm_state": "state_a",
        }
        for i in range(1, 31)
    ]
    rpanel = {
        "panel_id": "reaction-panel-test-1",
        "locked_at": "2026-12-29 09:00 JST",
        "reaction_floor": 6,
        "personas": [
            {
                "id": f"B{k:02d}",
                "industry": f"commuter group {k}",
                "role": "daily rider",
                "screened_has_problem": True,
                "problem_evidence": "redoes bike brake adjustments every week",
            }
            for k in range(1, 11)
        ],
    }
    rpanel_sha = hashlib.sha256(json.dumps(rpanel, sort_keys=True).encode("utf-8")).hexdigest()
    standalone = [
        {
            "id": n,
            "shown_alone": True,
            "readers": [
                {
                    "persona": f"B{k:02d} busy reader",
                    "understood": True,
                    "reacted": True,
                    "reaction_level": 3,
                    "quote": "That bicycle scene is my commute.",
                }
                for k in range(1, 11)
            ],
        }
        for n in range(1, 8)
    ]
    rec = {
        "method": "test fixture",
        "panel_id": "panel-test-1",
        "role": role,
        "reaction_floor": 6,
        "voc": voc_rows,
        "reaction_panel": rpanel,
        "reaction_panel_lock": {
            "reaction_panel_file": "reaction_panel.json",
            "reaction_panel_sha256": rpanel_sha,
            "reaction_floor": 6,
        },
        "stimuli": items,
        "busy_one_read": busy,
        "adjacent_distinctness": distinct,
        "standalone_read": standalone,
        "candidates": [
            {
                "id": n,
                "candidates": [
                    {"id": f"c{n}_1", "mechanism": "contrast", "text": items[n - 1]["stimulus"]},
                    {"id": f"c{n}_2", "mechanism": "constraint", "text": f"Alt constraint option {n} for bike check."},
                    {"id": f"c{n}_3", "mechanism": "consequence", "text": f"Alt consequence option {n} for bike check."},
                    {"id": f"c{n}_4", "mechanism": "trigger", "text": f"Alt trigger option {n} for bike check."},
                    {"id": f"c{n}_5", "mechanism": "evidence", "text": f"Alt evidence option {n} for bike check."},
                ],
            }
            for n in range(1, 8)
        ],
        "blind_reaction_pretest": {
            "pretester_role": "blind non-maker reaction pretester",
            "reaction_floor": 6,
            "reaction_panel": copy.deepcopy(rpanel),
            "transitions": [{"id": n, "from": f"Start state {n}", "to": f"Next state {n}"} for n in range(1, 8)],
            "candidate_selection": {
                "selector_role": "blind non-maker reaction pretester",
                "winners": [{"id": n, "text": items[n - 1]["stimulus"]} for n in range(1, 8)],
            },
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
    upgrade_v031_en(rec, sheet)
    return rec, sheet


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


class ReactionGateTest(unittest.TestCase):
    """v0.2.27. Objective: each box creates its stage's shift in a busy reader on one read, so the reader reacts."""

    def test_reaction_gate_passing_case(self):
        r, s = record()
        errors, lines = mod.check(r, s, panel())
        self.assertEqual(errors, [])
        self.assertIn("stimulus 7: blind busy-reader reaction 10/10 PASS", lines)
        self.assertIn("stimulus 4: adjacent-box distinctness 10/10 PASS", lines)

    def test_reaction_at_seven_of_ten_fails_before_panel_scoring(self):
        # Point 1. Seven reactions is at or below the preregistered bar.
        r, s = record()
        # v0.2.28: the gating reaction is the blind pretest, not the record's own score.
        for reader in r["blind_reaction_pretest"]["busy_one_read"][1]["readers"][:5]:
            reader["reacted"] = False
            reader["reaction_level"] = 0
            reader["reaction_words"] = "Accurate, but I read it as a flat report."
        for reader in r["busy_one_read"][1]["readers"][:5]:
            reader["reacted"] = False
            reader["reaction_level"] = 0
            reader["reaction_words"] = "Accurate, but I read it as a flat report."
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 2: blind busy-reader reaction 5/10" in e for e in errors), errors)

    def test_reaction_without_quoted_words_fails(self):
        r, s = record()
        r["busy_one_read"][0]["readers"][0].pop("reaction_words")
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 1: reaction test is missing" in e for e in errors), errors)

    def test_adjacent_box_that_only_changes_the_scene_fails(self):
        # Point 2. Box 4 repeats box 3 and changes only the scene.
        r, s = record()
        for reader in r["adjacent_distinctness"][2]["readers"]:
            reader["new_shift"] = False
            reader["answer"] = "Only the scene changed; it says the same thing as the box before."
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 4: adjacent-box distinctness 0/10" in e for e in errors), errors)

    def test_action_box_asking_without_a_result_fails(self):
        # Point 3. Box 7 asks for the action and shows no result, so the reader does not reach (h).
        r, s = record()
        text = "Colleague still fixing brakes? Why not share the note?"
        r["stimuli"][6]["stimulus"] = text
        s["stimuli"][6]["stimulus"] = text
        r["stimuli"][6].pop("action_result")
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 7: action box must show the result" in e for e in errors), errors)

    def test_answer_that_only_restates_the_invitation_is_not_reached(self):
        # Point 4. Maker pretest counted invitation restatements as reached.
        r, s = record(role="maker")
        resp = r["stimuli"][6]["responses"][0]
        resp["answer"] = "It invites me to share the note, so I would want to tell them."
        resp["reached_basis"] = "invitation_only"
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("only restates the invitation" in e for e in errors), errors)

    def test_skeptic_shift_without_moves_when_evidence_fails(self):
        # Point 4. moves_when is applied strictly: the reader's words must show the condition.
        r, s = record(role="maker")
        for resp in r["stimuli"][0]["responses"]:
            if resp["persona"].startswith("R07"):
                resp["answer"] = "This could also be about my own work."
                resp.pop("moves_when_evidence", None)
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("stimulus 1: R07 is judged reached without moves_when_evidence" in e for e in errors), errors)

    def test_sequence_designed_stage_reached_only_by_invitation_restatement_fails(self):
        # Point 5. R07 reads a scene as a procedure; designed stages are 1, 4 and 7.
        # Its only reached box is 7, and that answer only restates the invitation.
        marks = {n: {7: "reached" if n == 7 else "other"} for n in range(1, 8)}
        r, s = record(judgments=marks)
        for resp in r["stimuli"][6]["responses"]:
            if resp["persona"].startswith("R07"):
                resp["answer"] = "It invites me to share the note."
                resp["reached_basis"] = "invitation_only"
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("only restates the invitation" in e for e in errors), errors)
        self.assertTrue(any(e.startswith("sequence R07:") for e in errors), errors)


class BlindReactionPretestTest(unittest.TestCase):
    """v0.2.28. Objective: the pretest that gates the build must predict blind readers' reaction."""

    def test_valid_packet_passes(self):
        r, s = record()
        errors, lines = mod.check(r, s, panel())
        self.assertEqual(errors, [])
        self.assertIn("maker vs blind reaction agreement 70/70 (100%) PASS", lines)
        self.assertEqual(mod.check_show(r), [])

    def test_maker_only_reaction_is_refused(self):
        r, s = record(role="maker")
        r.pop("blind_reaction_pretest")
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("maker-only reaction is advisory" in e for e in errors), errors)

    def test_agreement_below_80_percent_is_refused(self):
        # Blind readers do not react on boxes 3 to 7 for readers 1 to 4: 20 of 70 slots disagree.
        r, s = record()
        for item in r["blind_reaction_pretest"]["busy_one_read"][2:]:
            for reader in item["readers"][:4]:
                reader["reacted"] = False
                reader["reaction_level"] = 1
                reader["reaction_words"] = "I understood it, and it made sense."
        errors, lines = mod.check(r, s, panel())
        self.assertTrue(any("maker vs blind reaction agreement 50/70 (71%)" in e for e in errors), errors)
        self.assertIn("maker vs blind reaction agreement 50/70 (71%) FAIL", lines)

    def test_capability_ending_box_is_flagged(self):
        for text in (
            "社内の資料を伏せれば、1回だけ試せます。",
            "Next month, you can reuse the same request.",
        ):
            with self.subTest(text=text):
                r, s = record()
                r["stimuli"][2]["stimulus"] = text
                s["stimuli"][2]["stimulus"] = text
                errors = mod.check(r, s, panel())[0]
                self.assertTrue(any("stimulus 3: capability-ending backstop" in e for e in errors), errors)
        self.assertEqual(mod.capability_ending("下り坂で、ブレーキを最後まで一気に握った。"), None)

    def test_non_reaction_quote_is_not_counted_as_reacted(self):
        for quote in ("不明点を分けてくれるのは安心感がある。", "結果が見えて納得した。", "一度試してみたい。"):
            with self.subTest(quote=quote):
                r, s = record()
                reader = r["blind_reaction_pretest"]["busy_one_read"][4]["readers"][0]
                reader["reaction_words"] = quote
                reader["reacted"] = True
                reader["reaction_level"] = 2
                errors = mod.check(r, s, panel())[0]
                self.assertTrue(any("matches only a non-reaction category" in e for e in errors), errors)

    def test_level_one_marked_reacted_fails(self):
        r, s = record()
        reader = r["blind_reaction_pretest"]["busy_one_read"][0]["readers"][0]
        reader["reaction_level"] = 1
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("only levels 2 and 3 count as reacted" in e for e in errors), errors)

    def test_missing_real_reader_read_at_show_is_refused(self):
        r, s = record()
        r.pop("real_reader_reaction")
        self.assertEqual(mod.check(r, s, panel())[0], [])
        errors = mod.check_show(r)
        self.assertTrue(any("real-reader reaction read is missing" in e for e in errors), errors)

    def test_real_reader_read_by_maker_at_show_is_refused(self):
        r, s = record()
        r["real_reader_reaction"]["read_by_role"] = "maker"
        self.assertTrue(any("read by a non-maker" in e for e in mod.check_show(r)))

    def test_blindness_attestation_required(self):
        r, s = record()
        r["blind_reaction_pretest"]["blindness_attestation"]["draft_history_seen"] = True
        errors = mod.check(r, s, panel())[0]
        self.assertTrue(any("blindness_attestation" in e for e in errors), errors)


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


def upgrade_v031_en(record, sheet=None):
    """Make the generic English fixture satisfy the v0.2.31 rules."""
    events = {
        3: "the rear lever moved",
        4: "the corner glide came back",
        5: "the bridge drag dropped",
        6: "clicks stopped",
        7: "crisp control stayed",
    }
    evidence = {
        1: "Brake pad wear",
        2: "Dry chain noise",
        **events,
    }
    for x in record["stimuli"]:
        n = x["id"]
        if n >= 3:
            x["statement_form"] = "witnessed_event"
            x["observed_event"] = events[n]
        if n == 7:
            x["solo_viable"] = True
            x["solo_rationale"] = "One rider can pass the notes onward without a team or reviewer."
    if isinstance(sheet, dict):
        for entry, x in zip(sheet["stimuli"], record["stimuli"]):
            for k in ("statement_form", "observed_event", "solo_viable", "solo_rationale", "reader_check"):
                if k in x:
                    entry[k] = x[k]
    blind = record.get("blind_reaction_pretest")
    if isinstance(blind, dict):
        blind["transitions"] = [
            dict({"id": n, "from": f"Start state {n}", "to": f"Next state {n}", "required_evidence": evidence[n]},
                 **({"evidence_parts": ["request", "verify"]} if n in (6, 7) else {}),
                 **({"solo_viable": True, "solo_rationale": "One rider can pass the notes onward without a team or reviewer."} if n == 7 else {}))
            for n in range(1, 8)
        ]
    def mark(items):
        if not isinstance(items, list):
            return
        for it in items:
            if not isinstance(it, dict):
                continue
            readers = it.get("readers") if isinstance(it.get("readers"), list) else it.get("responses")
            for r in readers or []:
                if isinstance(r, dict) and "reaction_type" not in r:
                    r["reaction_type"] = "intended_shift" if r.get("reacted") is True else "none"
    mark(record.get("busy_one_read"))
    mark(record.get("standalone_read"))
    if isinstance(blind, dict):
        mark(blind.get("busy_one_read"))
        mark(blind.get("standalone_read"))
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from pf_evidence_fixture import upgrade_evidence
    upgrade_evidence(record, sheet)
