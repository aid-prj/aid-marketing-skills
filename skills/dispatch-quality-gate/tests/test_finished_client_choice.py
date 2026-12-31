"""Synthetic question metadata. No publishing, delivery or network access."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import aid_dispatch_gate as gate
import owner_questions as questions


def choice(**changes):
    item = dict(category="finished_creative", question="Which finished concept do you prefer?",
                stage="stage1", options=["A", "B", "C"], options_key="digest",
                recommendation="C", reason="R", status="supported")
    item.update(changes)
    return item


class FinishedChoice(unittest.TestCase):
    def evaluate(self, *items):
        return questions.evaluate(dict(owner_questions=list(items)), ".", gate.parse_yaml)

    def test_complete_choices_include_requested_taglines_and_names(self):
        for text in ("Which finished tagline do you prefer?", "完成した案からどれを選びますか？",
                     "Which finished post do you prefer?"):
            for count in [3, 16]:
                ids = list("ABCDEFGHIJKLMNOP")[:count]
                errors, rows = self.evaluate(choice(question=text, options=ids))
                self.assertFalse(errors)
                self.assertEqual(rows[0]["category"], "finished_creative")
                self.assertEqual(rows[0]["options"], ids)
        self.assertFalse(self.evaluate(choice(status="unproven"))[0])

    def test_tactics_bundled_actions_and_invalid_sets_are_refused(self):
        for text in ("Choose a reference for the campaign?", "Which layout?", "Which font?",
                     "どの実例の配色にしますか？", "Which option? Approve it?",
                     "Which concept should we publish?", "どの作品を送信しますか？"):
            with self.subTest(text=text):
                self.assertTrue(self.evaluate(choice(question=text))[0])
        for change in (dict(options=[]), dict(options=["A", "A", "C"]), dict(stage=None),
                       dict(options=["C"]), dict(options=[{}]), dict(recommendation="D"),
                       dict(reason=" "), dict(status="legacy"), dict(approved=True)):
            self.assertTrue(self.evaluate(choice(**change))[0], change)
        for text in ("戦略に使う書体はどれですか？", "Which references suit our strategy?"):
            self.assertTrue(self.evaluate(dict(category="strategy", question=text))[0])

    def test_strategy_needs_a_reason_and_recommendation_at_the_stage(self):
        item = dict(category="strategy", stage="S", question="Which market is the priority?")
        self.assertTrue(self.evaluate(item)[0])
        self.assertFalse(self.evaluate(dict(item, recommendation="A", reason="R"))[0])

    def test_bound_choice_checks_current_stage_batch_digest_and_status(self):
        rows = [dict(id=i) for i in "ABC"]
        c = dict(stage="stage1", options=rows, preferred="C")
        pre = dict(rounds=[[dict(id="D")], rows], selected=None, preferred="C")
        evidence = dict(status="unproven", choice="pending", options_key="digest")
        for obj in (dict(creative=c), dict(creative=c, preflight=pre)):
            rep = gate.Report("manifest")
            rep.finish_check = (obj, evidence)
            packet = dict(owner_questions=[choice(status="unproven")])
            self.assertEqual(gate.check_owner_questions(rep, packet, ".")[0]["recommendation"], "C")
            self.assertFalse(rep.missing)
            for update in (dict(stage="other"), dict(options=["A", "B", "D"]),
                           dict(recommendation="A"), dict(status="supported"), dict(options_key="old")):
                bad = gate.Report("manifest")
                bad.finish_check = (obj, evidence)
                bad_packet = dict(owner_questions=[dict(packet["owner_questions"][0], **update)])
                gate.check_owner_questions(bad, bad_packet, ".")
                self.assertTrue(bad.missing, update)
            for state in ("recommended", "client"):
                rep = gate.Report("manifest")
                rep.finish_check = (obj, dict(evidence, choice=state))
                gate.check_owner_questions(rep, packet, ".")
                self.assertTrue(rep.missing)
            rep = gate.Report("manifest")
            gate.check_owner_questions(rep, packet, ".")
            self.assertTrue(rep.missing)

    def test_spend_and_send_are_separate_requests_never_implicit(self):
        spend = dict(category="final_approval", question="Approve this spend?",
                     action="pay", scope="S", destination="D", currency="JPY", estimate=3, cap=4)
        self.assertFalse(self.evaluate(spend)[0])
        for change in (dict(estimate=True), dict(estimate=float("inf")), dict(estimate=0),
                       dict(currency=None), dict(estimate=5), dict(consent=True)):
            self.assertTrue(self.evaluate(dict(spend, **change))[0])
        self.assertTrue(self.evaluate(spend, spend)[0])
        self.assertTrue(self.evaluate(choice(), spend)[0])
        self.assertTrue(self.evaluate(choice(), "Post 2: APPROVE / EDIT / HOLD")[0])
        self.assertTrue(self.evaluate(dict(spend, question="Can we pay and publish?"))[0])
        send = dict(category="final_approval", question="送信を承認しますか？",
                    action="send", scope="S", destination="D")
        self.assertFalse(self.evaluate(send)[0])
        self.assertTrue(self.evaluate(dict(send, question="送信と公開を承認しますか？"))[0])
        self.assertTrue(self.evaluate(dict(send, destination=""))[0])
        self.assertTrue(self.evaluate(dict(send, action="publish"))[0])

    def test_standalone_packet_groups_across_attachments(self):
        with tempfile.TemporaryDirectory() as root:
            first, second = [Path(root, name) for name in ("one.json", "two.json")]
            for path in (first, second):
                path.write_text(json.dumps(dict(owner_questions=[choice()])), encoding="utf-8")
            cmd = [sys.executable, str(SCRIPTS / "aid_dispatch_gate.py"), "--owner-packet", "--json", str(first)]
            for flags, code in [([], 0), (["--packet", str(second)], 1),
                                (["--creative-record", str(first), "--creative-images", root], 1)]:
                result = subprocess.run(cmd + flags, capture_output=True, text=True)
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)
                self.assertEqual(json.loads(result.stdout)["owner_questions"][0]["category"], "finished_creative")


if __name__ == "__main__":
    unittest.main()
