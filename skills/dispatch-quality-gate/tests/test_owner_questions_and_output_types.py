import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SCRIPTS = TESTS.parent / "scripts"
FIX = TESTS / "fixtures"
VERSIONS = FIX / "versions.json"
sys.path.insert(0, str(SCRIPTS))
import owner_questions as oq


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPTS / "aid_dispatch_gate.py"), *map(str, args)],
                          capture_output=True, text=True)


class OwnerQuestionTests(unittest.TestCase):
    def test_x_header_subline_regression_fails_for_that_question_only(self):
        m = FIX / "fail_creative_owner_question_x_header_subline" / "aid-run-manifest.yaml"
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                r = run(m, "--stage", stage, "--versions-file", VERSIONS, "--json")
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                d = json.loads(r.stdout)[0]
                self.assertEqual([x["field"] for x in d["missing"]], ["owner_questions"])
                self.assertEqual(d["owner_questions"][0]["category"], "creative")
                self.assertIn("target-reader test", d["missing"][0]["message"])
                self.assertIn("locked STAC criteria", d["missing"][0]["message"])
                self.assertIn("someone who did not make the work", d["missing"][0]["message"])

    def test_classification(self):
        cases = [
            ("Should we enter a new market of corporate marketing teams next quarter?", "strategy"),
            ("Can we spend 50,000 yen from the advertising budget?", "money"),
            ("Does our contract permit publishing this customer case?", "legal"),
            ("May we permanently delete the old campaign archive?", "irreversible"),
            ("Which tagline do you prefer?", "creative"),
            ("What should the banner contain?", "creative"),
            ("Which layout should we use?", "creative"),
            ("Xヘッダーにサブコピーを入れますか？", "creative"),
            ("What do you think of this?", "creative"),
        ]
        for question, expected in cases:
            with self.subTest(question=question):
                self.assertEqual(oq.classify(question), expected)

    def test_per_post_publication_approvals_are_irreversible(self):
        from aid_dispatch_gate import parse_yaml
        field = "\n".join(
            "Post %d: APPROVE / EDIT / HOLD" % i for i in range(1, 32)
        )
        errs, classified = oq.evaluate({"owner_questions": [field]}, ".", parse_yaml)
        self.assertEqual(errs, [])
        self.assertEqual([q["category"] for q in classified], ["irreversible"])
        lines = field.splitlines()
        self.assertEqual(len(lines), 31)
        errs, classified = oq.evaluate({"owner_questions": lines}, ".", parse_yaml)
        self.assertEqual(errs, [])
        self.assertEqual([q["category"] for q in classified], ["irreversible"] * 31)

    def test_headline_choice_for_publication_is_creative(self):
        from aid_dispatch_gate import parse_yaml
        for question in ("which headline should we publish?", "どの見出しで投稿しますか"):
            with self.subTest(question=question):
                errs, classified = oq.evaluate({"owner_questions": [question]}, ".", parse_yaml)
                self.assertTrue(errs)
                self.assertEqual(classified[0]["category"], "creative")

    def test_publication_approval_cli(self):
        creative = [
            "HOLD or publish variant 2?",
            "Post 3: APPROVE / EDIT / HOLD for option A or option B",
            "Which banner should we publish for the launch?",
            "投稿3はA案とB案どちらで公開を承認しますか",
            "この見出しで公開OK？それとも別案？",
            "どちらのバナーで公開しますか",
            "公開する画像はどれにしますか",
            "公開前に案を選んでください",
            "候補から公開する文面を選んでください",
        ]
        cases = [(q, 1, "creative") for q in creative] + [
            ("Post 1: APPROVE / EDIT / HOLD", 0, "irreversible"),
            ("投稿1：承認／修正／保留", 0, "irreversible"),
        ]
        with tempfile.TemporaryDirectory() as td:
            packet = Path(td) / "packet.json"
            for question, code, category in cases:
                with self.subTest(question=question):
                    packet.write_text(json.dumps({"owner_questions": [question]}, ensure_ascii=False), encoding="utf-8")
                    r = run(packet, "--owner-packet", "--json")
                    self.assertEqual(r.returncode, code, r.stdout + r.stderr)
                    self.assertEqual([q["category"] for q in json.loads(r.stdout)["owner_questions"]], [category])

    def test_packet_modes(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            good = td / "good.json"
            good.write_text(json.dumps({"owner_questions": [
                {"question": "Should we increase the monthly advertising budget?", "category": "money"},
                {"question": "Which target market should our strategy prioritize next year?"},
            ]}))
            r = run(good, "--owner-packet", "--json")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual([q["category"] for q in json.loads(r.stdout)["owner_questions"]], ["money", "strategy"])

            md = td / "packet.md"
            md.write_text("# Approval packet\n\n## Questions for the owner\n\n- Which layout should the carousel use?\n\n## Summary\nFinished.\n".replace("\\n", "\n"))
            r = run(md, "--owner-packet")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

            article = FIX / "pass_show_article" / "aid-run-manifest.yaml"
            r = run(article, "--stage", "show", "--versions-file", VERSIONS, "--packet", md, "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertEqual([x["field"] for x in json.loads(r.stdout)[0]["missing"]], ["owner_questions"])

            attached = td / "manifest.yaml"
            text = article.read_text().replace("owner_questions: []", "approval_packet: " + str(md))
            attached.write_text(text)
            r = run(attached, "--stage", "show", "--root", article.parent, "--versions-file", VERSIONS, "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("owner_questions", [x["field"] for x in json.loads(r.stdout)[0]["missing"]])

            r = run(td / "missing.yaml", "--owner-packet")
            self.assertEqual(r.returncode, 1)

    def test_malformed_and_unknown_categories_fail(self):
        from aid_dispatch_gate import parse_yaml
        for data in ({"owner_questions": [{"category": "money"}]},
                     {"owner_questions": [{"question": "Which budget?", "category": "other"}]},
                     {"packet": {"owner_questions": ["Which font should we use?"]}}):
            with self.subTest(data=data):
                errs, _ = oq.evaluate(data, ".", parse_yaml)
                self.assertTrue(errs)


class OutputTypeGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.fix = Path(self.tmp.name) / "fixtures"
        shutil.copytree(FIX, self.fix)
        self.m = self.fix / "pass_show_article" / "aid-run-manifest.yaml"
        self.registry = self.fix / "pass_show_article" / "output_type_registry.json"

    def tearDown(self):
        self.tmp.cleanup()

    def gate(self, stage="show", manifest=None):
        r = run(manifest or self.m, "--stage", stage, "--versions-file", VERSIONS, "--json")
        return r.returncode, json.loads(r.stdout)[0]

    def change(self, fn):
        d = json.loads(self.registry.read_text())
        e = next(x for x in d["templates"] if x["output_type"] == "article")
        fn(d, e)
        self.registry.write_text(json.dumps(d))

    def test_missing_template_and_exemplar_fail(self):
        self.change(lambda d, e: e.update(exemplars=[]))
        for stage in ("dispatch", "show"):
            code, d = self.gate(stage)
            self.assertEqual(code, 1)
            self.assertIn("No approved exemplar", " ".join(x["message"] for x in d["missing"]))
        self.change(lambda d, e: d["templates"].remove(e))
        code, d = self.gate()
        self.assertEqual(code, 1)
        self.assertIn("No registered template", " ".join(x["message"] for x in d["missing"]))

    def test_unregistered_fixture_fails(self):
        m = self.fix / "fail_unregistered_output_type" / "aid-run-manifest.yaml"
        code, d = self.gate(manifest=m)
        self.assertEqual(code, 1)
        self.assertEqual([x["field"] for x in d["missing"]], ["output_type"])

    def test_first_piece_can_be_dispatched_but_not_shown_before_exemplar(self):
        self.change(lambda d, e: e.update(exemplars=[]))
        text = self.m.read_text()
        text = text.replace("  template_id: article-v1\n", "  template_id: article-v1\n  first_piece: true\n")
        versions = json.loads(VERSIONS.read_text())
        entry = versions["aid-marketing-skills"]["creative-template-and-example-development"]
        text = text.replace("skills_loaded:\n", 'skills_loaded:\n  - {name: creative-template-and-example-development, repository: aid-marketing-skills, version: "%s", sha256: "%s"}\n' % (entry["version"], entry["sha256"]))
        self.m.write_text(text)
        code, d = self.gate("dispatch")
        self.assertEqual(code, 0, d)
        code, d = self.gate("show")
        self.assertEqual(code, 1, d)
        self.assertEqual([x["field"] for x in d["missing"]], ["output_type"])


if __name__ == "__main__":
    unittest.main()
