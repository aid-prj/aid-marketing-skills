"""Tests for check_marketing_brief.py (marketing-brief v1.2.1)."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "check_marketing_brief.py"
FIX = HERE / "fixtures"
GOOD = (FIX / "good_brief.md").read_text(encoding="utf-8")
DRAFT = "2026-12-29 10:00"


def run(text=None, path=None, extra=()):
    if path is None:
        tmp = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8")
        tmp.write(text)
        tmp.close()
        path = tmp.name
    r = subprocess.run([sys.executable, str(SCRIPT), str(path), *extra], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def replace_section(text, heading_start, new_body):
    """Replace the body of the section whose heading starts with heading_start."""
    lines = text.splitlines()
    out, skipping = [], False
    for ln in lines:
        if ln.startswith("## "):
            if skipping:
                skipping = False
            if ln[3:].startswith(heading_start):
                out.append(ln)
                out.extend(new_body.splitlines())
                skipping = True
                continue
        if not skipping:
            out.append(ln)
    return "\n".join(out) + "\n"


def drop_section(text, heading_start):
    lines = text.splitlines()
    out, skipping = [], False
    for ln in lines:
        if ln.startswith("## "):
            skipping = ln[3:].startswith(heading_start)
        if not skipping:
            out.append(ln)
    return "\n".join(out) + "\n"


class BriefCheckerTests(unittest.TestCase):
    def test_good_brief_passes(self):
        code, out = run(path=FIX / "good_brief.md", extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 0, out)
        self.assertTrue(out.startswith("PASS"))

    def test_known_bad_brief_fails_with_each_reason(self):
        code, out = run(path=FIX / "known_bad_brief.md", extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 3, out)
        for needle in (
            "MISSING_SECTION: section 'Upstream strategy this brief serves'",
            "MISSING_SECTION: section 'Sign-off and acceptance'",
            "OBJECTIVE_LEVEL_MISSING: the behaviour objective",
            "COMMUNICATION_OBJECTIVE_NO_SHIFT",
            "AUDIENCE_EVERYONE",
            "MESSAGE_NOT_SINGLE: 3 key messages",
            "RESPONSE_NO_ACTION",
            "CRITERIA_LOCKED_AFTER_DRAFT",
            "NOT_ACCEPTED",
        ):
            self.assertIn(needle, out)

    def test_each_missing_section_fails(self):
        for heading in ("1. Why", "2. Upstream", "3. Objectives", "4. Audience", "5. Audience problem",
                        "6. Single-minded", "7. Desired", "8. Success", "9. Boundaries", "10. Brand", "11. Sign-off"):
            with self.subTest(heading=heading):
                code, out = run(drop_section(GOOD, heading), extra=["--first-draft-at", DRAFT])
                self.assertEqual(code, 1, out)
                self.assertIn("MISSING_SECTION", out)

    def test_placeholder_section_fails(self):
        code, out = run(replace_section(GOOD, "5. Audience problem", "TBD"), extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("EMPTY_SECTION", out)

    def test_demographic_only_audience_fails(self):
        code, out = run(replace_section(GOOD, "4. Audience", "Who: 20-30 year olds\nAudience evidence: 2026-12-20 survey (n=15)."), extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("AUDIENCE_DEMOGRAPHIC_ONLY", out)

    def test_two_messages_fail(self):
        body = "Message: one thing.\nMessage: another thing.\nProof: a fact."
        code, out = run(replace_section(GOOD, "6. Single-minded", body), extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("MESSAGE_NOT_SINGLE: 2", out)

    def test_criteria_without_lock_time_fails(self):
        code, out = run(replace_section(GOOD, "8. Success", "Criteria: readers restate the point."), extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("CRITERIA_NOT_LOCKED", out)

    def test_acceptance_after_draft_fails(self):
        text = GOOD.replace("Accepted at: 2026-12-29 09:30 JST", "Accepted at: 2026-12-29 10:30 JST")
        code, out = run(text, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("ACCEPTED_AFTER_DRAFT", out)

    def test_missing_approver_fails(self):
        text = GOOD.replace("Approved by: strategy owner\n", "")
        code, out = run(text, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("'Approved by' is missing", out)

    def test_accepted_header_cannot_supply_the_approver(self):
        # The first example is the draft instruction in SKILL.md.
        for field, reason in (
            ("Approved by: deferred to the finished result", "SIGNOFF_DEFERRED"),
            ("- **Approver:** Strategy owner (approval pending)", "SIGNOFF_DEFERRED"),
            ("承認者：最終成果物まで保留", "SIGNOFF_DEFERRED"),
            ("Approved by: strategy owner\n承認者：未承認", "SIGNOFF_DEFERRED"),
            ("Approved by: 2026-12-29", "SIGNOFF_ACTOR_MISSING"),
            ("Approved by: accepted", "SIGNOFF_ACTOR_MISSING"),
            ("Approved by: strategy owner", None),
            ("承認者：山本（事業責任者）", None),
        ):
            with self.subTest(field=field):
                text = GOOD.replace("Approved by: strategy owner", field)
                code, out = run(text, extra=["--json", "--first-draft-at", DRAFT])
                payload = json.loads(out)
                self.assertEqual(code, 1 if reason else 0, out)
                self.assertEqual(payload["result"], "FAIL" if reason else "PASS", out)
                if reason:
                    self.assertTrue(any(p.startswith(reason + ":") for p in payload["problems"]), out)

    def test_dated_transition_still_needs_both_signers(self):
        text = (FIX / "transition_brief.md").read_text(encoding="utf-8")
        for actor in ("client marketing lead", "agency account lead"):
            with self.subTest(actor=actor):
                code, out = run(text.replace(actor, "deferred to the finished result"))
                self.assertEqual(code, 1, out)
                self.assertIn("SIGNOFF_DEFERRED", out)

    def test_undated_strategy_fails(self):
        code, out = run(replace_section(GOOD, "2. Upstream", "Strategy record: the strategy. Serves: growth."), extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1)
        self.assertIn("STRATEGY_UNDATED", out)

    def test_japanese_headings_pass(self):
        ja = """# マーケティングブリーフ

状態: 合意済み

## 1. 背景
読者がAIに計画を頼むと、課題を外した計画が返ってくる。

## 2. 戦略
戦略 v3（2026-12-28 確定）に沿う。

## 3. 目的
事業目標: 購読者を増やす。
行動目標: スタータープロンプトを試す。
コミュニケーション目標: 「AIは一般的な計画しか出さない」から「依頼に設計がないと計画は課題を外す」へ。

## 4. 対象読者
誰: 社内でマーケティングを担当し、AIの計画に失望したことがある人。
読者根拠: 2026-12-20 社内アンケート（回答18名）。

## 5. インサイト
最初の答えでAIを判断し、依頼の質を見ていない。

## 6. メッセージ
メッセージ: AIの答えの質は、依頼の設計で決まる。
根拠: 対象、目的、制約を書いた依頼では、課題を名指しした計画が返る。

## 7. 反応
思う: 依頼が答えを左右する。
行動: スタータープロンプトを一つの実務で試す。

## 8. 成功基準
ロック日時: 2026-12-29 09:00 JST
基準: 10人中8人が要点を自分の言葉で言い直す。

## 9. 制約
記事1本。

## 10. ブランド
現在のブランド定義。

## 11. 承認
作成者: リード
承認者: 戦略オーナー
受領者: 書き手
合意日時: 2026-12-29 09:30 JST
"""
        code, out = run(ja, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 0, out)

    def test_cascade_required_only_when_asked(self):
        no_cascade = GOOD[:GOOD.index("\n## Objective cascade")] + "\n"
        code, out = run(no_cascade, extra=["--require-cascade"])
        self.assertEqual(code, 1)
        self.assertIn("CASCADE_MISSING", out)
        text = GOOD + "\n## Objective cascade\nStrategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> brief -> output\n"
        code, out = run(text, extra=["--require-cascade"])
        self.assertEqual(code, 0, out)
        bad = GOOD + "\n## Objective cascade\nPerception Flow Model -> Strategy -> Canonical Quadrant -> Brand Holotype Model\n"
        code, out = run(bad, extra=["--require-cascade"])
        self.assertEqual(code, 1)
        self.assertIn("CASCADE_OUT_OF_ORDER", out)

    def test_json_output(self):
        code, out = run(path=FIX / "known_bad_brief.md", extra=["--json"])
        self.assertEqual(code, 3)
        data = json.loads(out)
        self.assertEqual(data["result"], "HOLD: Research Required")
        self.assertGreater(len(data["problems"]), 5)

    def test_unreadable_file_exits_2(self):
        code, out = run(path=FIX / "does_not_exist.md")
        self.assertEqual(code, 2)


    def test_missing_status_line_fails_status_missing(self):
        # P2-008: missing Status: header fails with STATUS_MISSING, not NOT_ACCEPTED
        text = GOOD.replace("Status: accepted\n", "")
        code, out = run(text, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 1, out)
        self.assertIn("STATUS_MISSING", out)

    def test_missing_audience_evidence_returns_hold_exit_3(self):
        # P1-005: missing or assumption-only audience evidence returns HOLD: Research Required (exit 3)
        no_ev = "\n".join(ln for ln in GOOD.splitlines() if not ln.startswith("Audience evidence:"))
        code, out = run(no_ev, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code, 3, out)
        self.assertIn("HOLD: Research Required", out)
        self.assertIn("HOLD_RESEARCH_REQUIRED", out)
        assumed = re.sub(r"(?m)^Audience evidence:.*$", "Audience evidence: assumed based on team intuition.", GOOD)
        code2, out2 = run(assumed, extra=["--first-draft-at", DRAFT])
        self.assertEqual(code2, 3, out2)
        self.assertIn("HOLD_RESEARCH_REQUIRED", out2)

    def test_upstream_lock_mismatch_fails(self):
        # P1-003: --strategy-lock and --pfm-lock reject mismatched versions or dates
        with tempfile.TemporaryDirectory() as td:
            strat_lock = Path(td) / "strategy-lock.md"
            strat_lock.write_text("# Strategy Lock v4\nLocked: 2026-12-29\n", encoding="utf-8")
            code, out = run(GOOD, extra=["--first-draft-at", DRAFT, "--strategy-lock", str(strat_lock)])
            self.assertEqual(code, 1, out)
            self.assertIn("UPSTREAM_LOCK_MISMATCH", out)

            pfm_lock = Path(td) / "pfm-lock.md"
            pfm_lock.write_text("# Perception Flow Model Lock v2\nLocked: 2026-12-29\n", encoding="utf-8")
            code2, out2 = run(GOOD, extra=["--first-draft-at", DRAFT, "--pfm-lock", str(pfm_lock)])
            self.assertEqual(code2, 1, out2)
            self.assertIn("UPSTREAM_LOCK_MISMATCH", out2)

if __name__ == "__main__":
    unittest.main()
