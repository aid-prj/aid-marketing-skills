"""Fixture tests for perception-flow v0.2.29 (Rules 1-7), using generic invented data."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow/scripts/check_stimulus_read_aloud.py"))

SKEPTICS = {
    2: "blames the AI tool",
    3: "suspects cherry-picked numbers",
    5: "one run proves nothing",
    7: "reads a scene as a procedure",
    8: "doubts second-hand words",
}


def make_fixture(tmp: Path, reaction_count: int = 6):
    """Build a complete, generic invented v0.2.29 packet on disk (workplace AI draft rework)."""
    shift_panel = {
        "schema_version": 2,
        "panel_id": "shift-panel-generic-1",
        "locked_at": "2026-12-29 08:00 JST",
        "personas": [
            {
                "id": f"R{j:02d}",
                "industry": f"sector {j}",
                "role": "coordinator",
                "ai_stance": "uses AI weekly and redoes drafts",
                "skeptic_type": SKEPTICS.get(j, "none"),
                **({"moves_when": "moves when concrete evidence is shown"} if j in SKEPTICS else {}),
            }
            for j in range(10)
        ],
    }
    rpanel = {
        "panel_id": "reaction-panel-generic-1",
        "locked_at": "2026-12-29 08:10 JST",
        "reaction_floor": 6,
        "personas": [
            {
                "id": f"S{k:02d}",
                "industry": f"sector {k}",
                "role": "staff",
                "screened_has_problem": True,
                "problem_evidence": "redoes AI drafts at work every week",
            }
            for k in range(1, 11)
        ],
    }
    rpanel_path = tmp / "reaction_panel.json"
    rpanel_bytes = json.dumps(rpanel, ensure_ascii=False, indent=2).encode("utf-8")
    rpanel_path.write_bytes(rpanel_bytes)
    rpanel_sha = hashlib.sha256(rpanel_bytes).hexdigest()

    lock_data = {
        "reaction_panel_file": "reaction_panel.json",
        "reaction_panel_sha256": rpanel_sha,
        "reaction_floor": 6,
    }
    lock_path = tmp / "lock.json"
    lock_path.write_text(json.dumps(lock_data, indent=2), encoding="utf-8")

    # 30 generic sourced VOC statements (Japanese + English terms used in boxes)
    voc_lines = ["id,url,date,quote,closeness,pfm_state"]
    for i in range(1, 31):
        voc_lines.append(
            f'V{i:02d},https://example.org/post/{i},2026-12-{(i % 28) + 1:02d},"AI出力の修正と書き直し、一般論の企画案と条件、社名を伏せる入力と相談、質問が返る壁打ちと不足条件、差し戻し確認の観点、手順の再利用で準備時間、同僚共有と標準まで現場の悩みが多い。",target,state_a'
        )
    voc_path = tmp / "voc.csv"
    voc_path.write_text("\n".join(voc_lines) + "\n", encoding="utf-8")

    items, busy, distinct, standalone = [], [], [], []
    for n in range(1, 8):
        text = [
            "AI出力の修正と書き直しを自分でやり直す。",
            "一般論の企画案は条件を先に書くと減る。",
            "社名を伏せる入力なら現場の相談が進む。",
            "質問が返る壁打ちは不足条件を早く示す。",
            "差し戻し確認の観点を先に揃えて直す。",
            "手順の再利用で次の準備時間を短くする。",
            "同僚共有できる手順が現場の標準になる。",
        ][n - 1]
        responses = []
        for j in range(10):
            resp = {
                "persona": f"R{j:02d} reader {j}",
                "answer": "I should change how I ask before drafting.",
                "judgment": "reached",
                "pass": True,
                "evidence": "the rework step",
                "understood": True,
                "restatement": "Rewriting AI output every time wastes time.",
            }
            if j in SKEPTICS:
                resp["moves_when_met"] = True
                resp["moves_when_cited"] = "moves when concrete evidence is shown"
                resp["moves_when_evidence"] = "how I ask"
            if n == 7:
                resp["reached_basis"] = "box_result"
            responses.append(resp)
        it = {
            "id": n,
            "from": "AI saves time automatically.",
            "to": "Order of asking prevents rework.",
            "stimulus": text,
            "voc_refs": [f"V{n:02d}"],
            "statement_form": "checkable_statement",
            "reader_check": f"Whether statement {n} is true of the reader's own work.",
            "responses": responses,
        }
        if n == 7:
            it["action_result"] = text
        items.append(it)

        readers = []
        for k in range(1, 11):
            did_react = k <= reaction_count
            readers.append({
                "persona": f"S{k:02d} screened reader",
                "paraphrase": "Rewriting AI drafts wastes time.",
                "understood": True,
                "reaction_words": "That is my exact Monday morning rework." if did_react else "Clear enough.",
                "reacted": did_react,
                "reaction_level": 3 if did_react else 0,
            })
        busy.append({"id": n, "readers": readers})
        if n > 1:
            distinct.append({
                "id": n,
                "readers": [
                    {"persona": f"S{k:02d} screened reader", "answer": "This adds a new shift.", "new_shift": True}
                    for k in range(1, 11)
                ],
            })
        standalone.append({
            "id": n,
            "shown_alone": True,
            "readers": [
                {
                    "persona": f"S{k:02d} screened reader",
                    "understood": True,
                    "reacted": k <= reaction_count,
                    "reaction_level": 3 if k <= reaction_count else 0,
                    "quote": "Recognised on its own without earlier boxes.",
                }
                for k in range(1, 11)
            ],
        })

    record = {
        "method": "generic invented test fixture",
        "panel_id": "shift-panel-generic-1",
        "role": "non-maker",
        "reaction_floor": 6,
        "reaction_panel_lock": lock_data,
        "stimuli": items,
        "busy_one_read": busy,
        "adjacent_distinctness": distinct,
        "standalone_read": standalone,
        "candidates": [
            {
                "id": n,
                "candidates": [
                    {"id": f"c{n}_1", "mechanism": "contrast", "text": items[n - 1]["stimulus"]},
                    {"id": f"c{n}_2", "mechanism": "constraint", "text": f"別案A{n}"},
                    {"id": f"c{n}_3", "mechanism": "consequence", "text": f"別案B{n}"},
                    {"id": f"c{n}_4", "mechanism": "trigger", "text": f"別案C{n}"},
                    {"id": f"c{n}_5", "mechanism": "evidence", "text": f"別案D{n}"},
                ],
            }
            for n in range(1, 8)
        ],
        "blind_reaction_pretest": {
            "pretester_role": "blind non-maker reaction pretester",
            "reaction_floor": 6,
            "reaction_panel": copy.deepcopy(rpanel),
            "transitions": [{"id": n, "from": f"Before {n}", "to": f"After {n}"} for n in range(1, 8)],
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
            "quotes": ["That rework scene is literally my week."],
        },
    }
    sheet = {"stimuli": [{"stimulus": x["stimulus"], "voc_refs": x["voc_refs"], "statement_form": x["statement_form"], "reader_check": x["reader_check"]} for x in items]}
    panel_path = tmp / "shift_panel.json"
    panel_path.write_text(json.dumps(shift_panel, indent=2), encoding="utf-8")
    rec_path = tmp / "record.json"
    rec_path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    sheet_path = tmp / "sheet.json"
    sheet_path.write_text(json.dumps(sheet, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "record": record, "sheet": sheet, "rpanel": rpanel, "lock": lock_data,
        "rec_path": rec_path, "sheet_path": sheet_path, "panel_path": panel_path,
        "voc_path": voc_path, "rpanel_path": rpanel_path, "lock_path": lock_path,
    }


def run_cli(fx, extra=()):
    cmd = [
        sys.executable, str(CHECKER),
        str(fx["rec_path"]), str(fx["sheet_path"]),
        "--panel", str(fx["panel_path"]),
        "--voc", str(fx["voc_path"]),
        "--reaction-panel", str(fx["rpanel_path"]),
        "--lock", str(fx["lock_path"]),
        *extra,
    ]
    return subprocess.run(cmd, capture_output=True, text=True)


class TestPerceptionFlowV029Rules(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v029_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_rule1_voc_and_voc_refs_enforced(self):
        # Complete 6/10 packet with 30 VOC rows and voc_refs passes on 0.2.29 (fails on 0.2.28)
        fx = make_fixture(self.tmp, reaction_count=6)
        r_ok = run_cli(fx)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)

        # Removing voc_refs on stimulus 1 fails with VOC_REFS_MISSING
        fx["record"]["stimuli"][0].pop("voc_refs")
        fx["sheet"]["stimuli"][0].pop("voc_refs")
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        r_bad = run_cli(fx)
        self.assertEqual(r_bad.returncode, 1)
        self.assertIn("VOC_REFS_MISSING", r_bad.stdout)

    def test_rule2_lexicon_backstop_flags_invented_term(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        # Inject an invented Japanese term not in any VOC row
        invented = "赤ペンだらけでAI出力の修正と書き直しをやり直す。"
        fx["record"]["stimuli"][0]["stimulus"] = invented
        fx["sheet"]["stimuli"][0]["stimulus"] = invented
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        r = run_cli(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("LEXICON_BACKSTOP", r.stdout)
        self.assertIn("ペン", r.stdout)

    def test_rule3_screened_panel_sha256_and_id_mismatch_refused(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        # Tamper SHA-256 in lock
        fx["lock"]["reaction_panel_sha256"] = "0" * 64
        fx["lock_path"].write_text(json.dumps(fx["lock"]), encoding="utf-8")
        r_sha = run_cli(fx)
        self.assertEqual(r_sha.returncode, 1)
        self.assertIn("REACTION_PANEL_SHA256_MISMATCH", r_sha.stdout)

        # Mismatched blind reader IDs (R01..R10 vs S01..S10)
        sub2 = self.tmp / "sub2"; sub2.mkdir(exist_ok=True); fx2 = make_fixture(sub2, reaction_count=6)
        for item in fx2["record"]["blind_reaction_pretest"]["busy_one_read"]:
            for k, rdr in enumerate(item["readers"], 1):
                rdr["persona"] = f"X{k:02d} other reader"
        fx2["rec_path"].write_text(json.dumps(fx2["record"], ensure_ascii=False), encoding="utf-8")
        r_id = run_cli(fx2)
        self.assertEqual(r_id.returncode, 1)
        self.assertIn("READER_ID_MISMATCH", r_id.stdout)

    def test_rule4_zero_reactor_across_two_builds_routes_to_panel_review(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        # S07..S10 reacted to 0 boxes in current build; pass same as prior build -> exit 4 PANEL_REVIEW_REQUIRED
        prior_path = self.tmp / "prior.json"
        prior_path.write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r = run_cli(fx, extra=["--prior-record", str(prior_path)])
        self.assertEqual(r.returncode, 4, r.stdout + r.stderr)
        self.assertIn("PANEL_REVIEW_REQUIRED", r.stdout)

    def test_rule5_floor_6_of_10_passes_and_drift_fails(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        r6 = run_cli(fx)
        self.assertEqual(r6.returncode, 0, r6.stdout + r6.stderr)

        # Floor drift (record claims 5 while lock is 6) fails REACTION_FLOOR_DRIFT
        fx["record"]["reaction_floor"] = 5
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r_drift = run_cli(fx)
        self.assertEqual(r_drift.returncode, 1)
        self.assertIn("REACTION_FLOOR_DRIFT", r_drift.stdout)

    def test_rule6_standalone_read_required(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        fx["record"].pop("standalone_read")
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r = run_cli(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("STANDALONE_READ_MISSING", r.stdout)

    def test_rule7_show_check_retained(self):
        fx = make_fixture(self.tmp, reaction_count=6)
        r_show_ok = run_cli(fx, extra=["--show"])
        # Note: --show must come before positional args
        cmd = [
            sys.executable, str(CHECKER), "--show",
            str(fx["rec_path"]), str(fx["sheet_path"]),
            "--panel", str(fx["panel_path"]),
            "--voc", str(fx["voc_path"]),
            "--reaction-panel", str(fx["rpanel_path"]),
            "--lock", str(fx["lock_path"]),
        ]
        r_ok = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)
        fx["record"].pop("real_reader_reaction")
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r_bad = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 1)
        self.assertIn("real-reader reaction read is missing", r_bad.stdout)


if __name__ == "__main__":
    unittest.main()
