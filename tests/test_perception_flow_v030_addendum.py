"""Addendum tests for v0.2.30: checkable statements and final-box brand terms. Invented data only."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_perception_flow_v030 import CHECKER, build_v030_fixture, run_full

TERM = "Zenvora"


def documented(**changes):
    entry = {
        "term": TERM,
        "objective": "The offer's name, which the reader needs to identify what to act on.",
        "source": "locked offer definition",
    }
    entry.update(changes)
    return {k: v for k, v in entry.items() if v is not None}


class TestCheckableStatementsAndBrandTerms(unittest.TestCase):
    def setUp(self):
        self.maxDiff = 1200
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v030_addendum_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fx = build_v030_fixture(self.tmp)

    def set_text(self, n, text, fx=None):
        fx = fx or self.fx
        fx["record"]["stimuli"][n - 1]["stimulus"] = text
        fx["sheet"]["stimuli"][n - 1]["stimulus"] = text
        fx["candidates_pool"][n - 1]["candidates"][0]["text"] = text
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][n - 1]["text"] = text
        if n == 7:
            fx["record"]["stimuli"][6]["action_result"] = text

    def add_term(self, n, term=TERM, fx=None):
        fx = fx or self.fx
        old = fx["record"]["stimuli"][n - 1]["stimulus"].rstrip("。")
        self.set_text(n, f"{term}で{old}", fx=fx)

    def run_check(self, brands=None, cli=False, fx=None):
        fx = fx or self.fx
        source = Path(CHECKER).read_text(encoding="utf-8")
        extra = []
        if brands is not None:
            if cli and '"--brand-terms"' in source:
                p = Path(fx["rec_path"]).parent / "brand_terms.json"
                p.write_text(json.dumps(brands, ensure_ascii=False), encoding="utf-8")
                extra = ["--brand-terms", str(p)]
            else:
                # Older checkers receive the same data as a record field, so the
                # comparison fails on behavior rather than on an unknown option.
                fx["record"]["brand_terms"] = brands
        legacy = '"--candidates"' not in source
        if legacy:
            fx["record"]["candidates"] = {"boxes": fx["candidates_pool"]}
            fx["record"]["standalone_read"] = fx["record"]["blind_reaction_pretest"]["standalone_read"]
        for obj, path in (("record", "rec_path"), ("sheet", "sheet_path")):
            Path(fx[path]).write_text(json.dumps(fx[obj], ensure_ascii=False), encoding="utf-8")
        Path(fx["cand_path"]).write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        if legacy:
            cmd = [
                sys.executable, str(CHECKER), str(fx["rec_path"]), str(fx["sheet_path"]),
                "--panel", str(fx["panel_path"]), "--voc", str(fx["voc_path"]),
                "--reaction-panel", str(fx["rpanel_path"]), "--lock", str(fx["lock_path"]),
                *extra,
            ]
            return subprocess.run(cmd, capture_output=True, text=True)
        return run_full(fx, extra)

    def fresh(self):
        sub = Path(tempfile.mkdtemp(dir=self.tmp))
        return build_v030_fixture(sub)

    def test_old_lived_moment_form_refused(self):
        # Present-tense text, so only the declared form can cause the failure.
        item = self.fx["record"]["stimuli"][0]
        item["statement_form"] = "lived_moment"
        r = self.run_check()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("stimulus 1: STIMULUS_NARRATION", r.stdout)
        self.assertIn("lived_moment", r.stdout)

    def test_checkable_statement_passes(self):
        # AI出力の修正と書き直しを自分でやり直す。
        # = "You redo the edits and rewriting of AI output yourself."
        text = "AI出力の修正と書き直しを自分でやり直す。"
        self.set_text(1, text)
        item = self.fx["record"]["stimuli"][0]
        item["statement_form"] = "checkable_statement"
        item["reader_check"] = "Whether the reader redoes edits and rewriting of AI output themselves."
        r = self.run_check()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        form_path = self.tmp / "form.json"
        form_path.write_text(json.dumps({"stimuli": [item]}, ensure_ascii=False), encoding="utf-8")
        f = subprocess.run([sys.executable, str(CHECKER), "--form", str(form_path)], capture_output=True, text=True)
        self.assertEqual(f.returncode, 0, f.stdout + f.stderr)
        # The same text is not accepted unless the record identifies how the reader checks it.
        del item["reader_check"]
        self.fx["sheet"]["stimuli"][0].pop("reader_check", None)
        missing = self.run_check()
        self.assertEqual(missing.returncode, 1, missing.stdout + missing.stderr)
        self.assertIn("reader_check", missing.stdout)

    def test_documented_brand_term_in_final_cta_passes(self):
        self.add_term(7)
        r = self.run_check([documented()], cli=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("LEXICON_BACKSTOP", r.stdout)

    def test_same_brand_term_in_box_3_fails(self):
        self.add_term(7)
        ok = self.run_check([documented()])
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        other = self.fresh()
        self.add_term(3, fx=other)
        r = self.run_check([documented()], fx=other)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("stimulus 3: LEXICON_BACKSTOP", r.stdout)
        self.assertIn(TERM.lower(), r.stdout.lower())

    def test_exemption_missing_objective_fails(self):
        self.add_term(7)
        r = self.run_check([documented(objective=None)])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("BRAND_TERM_EXEMPTION_INVALID", r.stdout)
        self.assertIn("objective", r.stdout)
        self.assertIn("stimulus 7: LEXICON_BACKSTOP", r.stdout)

    def test_exemption_requires_source_or_date(self):
        self.add_term(7)
        bad = self.run_check([documented(source=None)])
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)
        self.assertIn("BRAND_TERM_EXEMPTION_INVALID", bad.stdout)
        invalid_date = self.run_check([documented(source=None, date="not a date")])
        self.assertEqual(invalid_date.returncode, 1, invalid_date.stdout + invalid_date.stderr)
        dated = self.run_check([documented(source=None, date="2026-12-20")])
        self.assertEqual(dated.returncode, 0, dated.stdout + dated.stderr)

    def test_legacy_fields_and_narrative_text_refused(self):
        item = self.fx["record"]["stimuli"][1]
        item["writing_method"] = "past_anecdote"
        r = self.run_check()
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("stimulus 2: STIMULUS_NARRATION", r.stdout)
        del item["writing_method"]
        item["writing_method"] = "checkable_statement"
        item.pop("statement_form")
        self.assertEqual(self.run_check().returncode, 0)
        for text in (
            # ブレーキを強く握った。 = "Pulled the brake hard."
            "ブレーキを強く握った。",
            # 今回は資料の確認だけで済む。 = "This time it ends with just checking the document."
            "今回は資料の確認だけで済む。",
        ):
            other = self.fresh()
            self.set_text(2, text, fx=other)
            r = self.run_check(fx=other)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("stimulus 2: STIMULUS_NARRATION", r.stdout)
            p = Path(other["rec_path"]).parent / "form.json"
            p.write_text(json.dumps({"stimuli": [other["record"]["stimuli"][1]]}, ensure_ascii=False), encoding="utf-8")
            f = subprocess.run([sys.executable, str(CHECKER), "--form", str(p)], capture_output=True, text=True)
            self.assertEqual(f.returncode, 1, f.stdout + f.stderr)

    def test_final_box_exempts_only_documented_terms(self):
        # ルミナ = invented Japanese-script offer name.
        self.add_term(7, term="ルミナ")
        jp = documented(term="ルミナ")
        r = self.run_check([jp])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.add_term(7, term="Quorlith")
        r = self.run_check([jp])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("stimulus 7: LEXICON_BACKSTOP", r.stdout)
        other = self.fresh()
        self.add_term(3, term="ルミナ", fx=other)
        other["record"]["stimuli"][2]["deliberate_paraphrase"] = ["ルミナ"]
        r = self.run_check([jp], fx=other)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("stimulus 3: LEXICON_BACKSTOP", r.stdout)


if __name__ == "__main__":
    unittest.main()
