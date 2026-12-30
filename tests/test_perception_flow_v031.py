"""Regression tests for perception-flow-model v0.2.31, using generic invented data only.

Objective: every box causes its intended perception shift in at least 6 of 10
blind readers. Later boxes do that by showing an observable event or result,
and the score counts readers who moved to the next state, not readers who only
recognised their current situation.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"))
sys.path.insert(0, str(ROOT / "tests"))
from test_perception_flow_v030 import build_v030_fixture, run_full  # noqa: E402


def form_sheet(items):
    return {"stimuli": items}


def run_form(path):
    return subprocess.run([sys.executable, str(CHECKER), "--form", str(path)], capture_output=True, text=True)


def box_block(output, n):
    lines = output.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith(f"stimulus {n}: form "):
            start = i
            break
    if start is None:
        return ""
    block = [lines[start]]
    for line in lines[start + 1:]:
        if line.startswith("stimulus ") or line.startswith("FORM RESULT"):
            break
        block.append(line)
    return "\n".join(block)


EVENT_BOX_4 = {
    "id": 4,
    "stimulus": "企画の相談を頼んだら、答えより先に不足している条件を確かめる質問が返ってきた。",
    "statement_form": "witnessed_event",
    "observed_event": "不足している条件を確かめる質問が返ってきた",
}

# Same shape as later-box winners that readers understood and read as explanations:
# a comparison of cases, a capability statement, a comparison, a conditional
# capability, a reusable capability, and a capability that remains.
CLAIM_SHAPES = {
    2: {
        "stimulus": "同じ道具でも、条件を先に決めた場合と答えだけ急いだ場合では、修正の量が変わる。",
        "statement_form": "witnessed_event",
        "observed_event": "修正の量が変わる",
    },
    3: {
        "stimulus": "下書きの確認や案出しなら、社外秘がなくても相談できる仕事になる。",
        "statement_form": "checkable_statement",
        "reader_check": "Whether this is true of the reader's own work.",
    },
    4: {
        "stimulus": "すぐ答えを出す道具より、先に条件を問い返す道具のほうが、前提を外しにくい。",
        "statement_form": "checkable_statement",
        "reader_check": "Whether this is true of the reader's own work.",
    },
    5: {
        "stimulus": "下書きをそのまま使わず、資料と合わない所だけを直せば、提出できる形に近づく。",
        "statement_form": "checkable_statement",
        "reader_check": "Whether this is true of the reader's own work.",
    },
    6: {
        "stimulus": "毎回作り直さなくても、同じ頼み方なら、次の企画でも次の調査でも使える。",
        "statement_form": "checkable_statement",
        "reader_check": "Whether this is true of the reader's own work.",
    },
    7: {
        "stimulus": "通った企画で使った頼み方は、受け取った側が次の企画でも使える形で残る。",
        "statement_form": "checkable_statement",
        "reader_check": "Whether this is true of the reader's own work.",
    },
}

FILLERS = {
    1: {"stimulus": "指示を決めずに企画を頼むと、一般論が返り、結局自分で書き直すことになる。", "statement_form": "checkable_statement", "reader_check": "Whether this happens in the reader's own work."},
    2: {"stimulus": "条件を先に書くと、一般論の企画案は減る。", "statement_form": "checkable_statement", "reader_check": "Whether this is true of the reader's own work."},
    3: {"stimulus": "公開できる条件だけを入力して相談したら、企画の壁打ちまで進んだ。", "statement_form": "witnessed_event", "observed_event": "企画の壁打ちまで進んだ"},
    4: EVENT_BOX_4,
    5: {"stimulus": "差し戻し確認の観点で下書きを見直したら、直す所は資料と合わない二行だけだった。", "statement_form": "witnessed_event", "observed_event": "直す所は資料と合わない二行だけだった"},
    6: {"stimulus": "次の企画でも同じ手順で頼んで出力を確認したら、準備時間は前回より短くなった。", "statement_form": "witnessed_event", "observed_event": "準備時間は前回より短くなった"},
    7: {"stimulus": "頼む手順と確認の観点を一枚にまとめて渡したら、受け取った側も次の企画で同じ手順を使った。", "statement_form": "witnessed_event", "observed_event": "次の企画で同じ手順を使った"},
}


class TestWitnessedEventForm(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v031_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def write(self, name, data):
        path = self.tmp / name
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    def test_observable_event_shaped_like_passing_later_box_passes_form(self):
        items = []
        for n in range(1, 8):
            item = dict(FILLERS[n])
            item["id"] = n
            items.append(item)
        result = run_form(self.write("event.json", form_sheet(items)))
        block = box_block(result.stdout, 4)
        self.assertIn("stimulus 4: form PASS", block, result.stdout + result.stderr)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_later_box_claim_shapes_are_flagged(self):
        items = []
        for n in range(1, 8):
            item = dict(CLAIM_SHAPES.get(n, FILLERS[n]))
            item["id"] = n
            items.append(item)
        result = run_form(self.write("claims.json", form_sheet(items)))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for n in range(2, 8):
            block = box_block(result.stdout, n)
            self.assertIn("GENERAL_CLAIM_IN_EVENT_BOX", block, f"box {n}\n{result.stdout}")

    def test_recognition_only_readers_cannot_pass(self):
        fx = build_v030_fixture(self.tmp)
        blind = fx["record"]["blind_reaction_pretest"]
        for collection in (
            fx["record"].get("busy_one_read"),
            blind.get("busy_one_read"),
            blind.get("standalone_read"),
        ):
            for item in collection or []:
                if item.get("id") not in range(2, 8):
                    continue
                for reader in item.get("readers") or []:
                    if reader.get("reacted") is True:
                        reader["reaction_type"] = "recognition_only"
                        reader["reaction_words"] = "This is my own situation."
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False, indent=2), encoding="utf-8")
        result = run_full(fx)
        out = result.stdout + result.stderr
        self.assertEqual(result.returncode, 1, out)
        self.assertIn("recognition_only", out)
        self.assertIn("RECOGNITION_ONLY_NOT_SHIFT", out)


if __name__ == "__main__":
    unittest.main()
