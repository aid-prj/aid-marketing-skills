"""Fixture tests for perception-flow-model v0.2.30 (Rules 1-6), using generic invented data."""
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
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"))

SKEPTICS = {
    2: "blames the AI tool",
    3: "suspects cherry-picked numbers",
    5: "one run proves nothing",
    7: "reads a scene as a procedure",
    8: "doubts second-hand words",
}

DISTINCT_BOXES = [
    "AI出力の修正と書き直しを自分でやり直す。",
    "一般論の企画案は条件を先に書くと減る。",
    "公開できる条件だけを入力して相談したら、企画の壁打ちまで進んだ。",
    "企画の壁打ちを頼んだら、答えより先に不足条件を確かめる質問が返ってきた。",
    "差し戻し確認の観点で下書きを見直したら、直す所は資料と合わない二行だけだった。",
    "次の企画でも同じ手順で頼んで出力を確認したら、準備時間は前回より短くなった。",
    "頼む手順と確認の観点を一枚にまとめて渡したら、受け取った側も次の企画で同じ手順を使った。",
]


def build_v030_fixture(tmp: Path, reaction_count: int = 6):
    shift_panel = {
        "schema_version": 2,
        "panel_id": "shift-panel-030",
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
        "panel_id": "reaction-panel-030",
        "locked_at": "2026-12-29 08:10 JST",
        "reaction_floor": 6,
        "screening_criteria": {
            "company_size_range": [20, 300],
            "allowed_roles": ["marketing", "planning", "brand"],
            "allowed_ai_use": ["weekly", "daily"],
            "require_redo_evidence": True,
        },
        "personas": [
            {
                "id": f"S{k:02d}",
                "industry": f"operating firm {k}, {50 + k * 20} employees",
                "company_size": 50 + k * 20,
                "role": "in-house marketing lead",
                "ai_use": "weekly",
                "ai_stance": "uses AI weekly for drafts",
                "screened_has_problem": True,
                "redo_evidence": "redoes AI drafts at work every week",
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

    voc_lines = ["id,url,date,quote,closeness,pfm_state"]
    for i in range(1, 31):
        voc_lines.append(
            f'V{i:02d},https://example.org/voc/{i},2026-12-{(i % 28) + 1:02d},"AI出力の修正と書き直し、一般論の企画案と条件、社名を伏せる入力と相談、質問が返る壁打ちと不足条件、差し戻し確認の観点、手順の再利用で準備時間、同僚共有と標準まで現場の悩みが多い。公開できる条件だけを入力して相談したら企画の壁打ちまで進んだ。企画の壁打ちを頼んだら答えより先に不足条件を確かめる質問が返ってきた。差し戻し確認の観点で下書きを見直したら直す所は資料と合わない二行だけだった。次の企画でも同じ手順で頼んで出力を確認したら準備時間は前回より短くなった。頼む手順と確認の観点を一枚にまとめて渡したら受け取った側も次の企画で同じ手順を使った。",target,state_a'
        )
    voc_path = tmp / "voc.csv"
    voc_path.write_text("\n".join(voc_lines) + "\n", encoding="utf-8")

    items, busy, distinct, standalone, candidates_pool, transitions, winners = [], [], [], [], [], [], []
    for n in range(1, 8):
        text = DISTINCT_BOXES[n - 1]
        responses = []
        for j in range(10):
            resp = {
                "persona": f"R{j:02d} reader {j}",
                "answer": "I should change how I ask before drafting.",
                "judgment": "reached",
                "pass": True,
                "evidence": "the rework step",
                "understood": True,
                "restatement": "Rewriting AI output wastes time.",
            }
            if j in SKEPTICS:
                resp["moves_when_met"] = True
                resp["moves_when_cited"] = "moves when concrete evidence is shown"
                resp["moves_when_evidence"] = "how I ask"
            if n == 7:
                resp["reached_basis"] = "box_result"
            responses.append(resp)
        it = {
            "id": n, "from": f"Start {n}", "to": f"Next {n}",
            "stimulus": text, "voc_refs": [f"V{n:02d}"], "statement_form": "checkable_statement", "reader_check": f"Whether statement {n} is true of the reader's own work.", "responses": responses,
        }
        if n == 7:
            it["action_result"] = text
        items.append(it)
        transitions.append({"id": n, "from": f"Start {n}", "to": f"Next {n}"})
        candidates_pool.append({
            "id": n,
            "candidates": [
                {"id": f"c{n}_1", "mechanism": "contrast", "text": text},
                {"id": f"c{n}_2", "mechanism": "constraint", "text": f"別案A{n}"},
                {"id": f"c{n}_3", "mechanism": "consequence", "text": f"別案B{n}"},
                {"id": f"c{n}_4", "mechanism": "trigger", "text": f"別案C{n}"},
                {"id": f"c{n}_5", "mechanism": "evidence", "text": f"別案D{n}"},
            ],
        })
        winners.append({"id": n, "text": text})
        readers = []
        for k in range(1, 11):
            did_react = k <= reaction_count
            readers.append({
                "persona": f"S{k:02d} screened reader",
                "paraphrase": "Rewriting AI drafts wastes time.",
                "understood": True,
                "reaction_words": "That is my exact Monday rework." if did_react else "Clear enough.",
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

    blind_obj = {
        "pretester_role": "blind non-maker reaction pretester",
        "reaction_floor": 6,
        "reaction_panel": copy.deepcopy(rpanel),
        "transitions": transitions,
        "candidate_selection": {
            "selector_role": "blind non-maker reaction pretester",
            "winners": winners,
        },
        "blindness_attestation": {
            "inputs_given": "final boxes only",
            "maker_intent_seen": False,
            "draft_history_seen": False,
        },
        "busy_one_read": copy.deepcopy(busy),
        "standalone_read": copy.deepcopy(standalone),
    }
    record = {
        "method": "generic invented v0.2.30 fixture",
        "panel_id": "shift-panel-030",
        "role": "non-maker",
        "reaction_floor": 6,
        "reaction_panel_lock": lock_data,
        "stimuli": items,
        "busy_one_read": busy,
        "adjacent_distinctness": distinct,
        "blind_reaction_pretest": blind_obj,
        "real_reader_reaction": {
            "reader_kind": "real",
            "read_by_role": "non-maker",
            "quotes": ["That rework scene is literally my week."],
        },
    }
    sheet = {"stimuli": [{"stimulus": x["stimulus"], "voc_refs": x["voc_refs"], "statement_form": x["statement_form"], "reader_check": x["reader_check"]} for x in items]}
    cand_path = tmp / "candidates.json"
    cand_path.write_text(json.dumps({"boxes": candidates_pool}, ensure_ascii=False, indent=2), encoding="utf-8")
    panel_path = tmp / "shift_panel.json"
    panel_path.write_text(json.dumps(shift_panel, indent=2), encoding="utf-8")
    rec_path = tmp / "record.json"
    upgrade_v031(record, sheet, blind_obj)
    sys.path.insert(0, str(ROOT / "tests"))
    from pf_evidence_fixture import upgrade_evidence
    upgrade_evidence(record, sheet, blind_obj, candidates_pool)
    cand_path.write_text(json.dumps({"boxes": candidates_pool}, ensure_ascii=False, indent=2), encoding="utf-8")
    rec_path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    sheet_path = tmp / "sheet.json"
    sheet_path.write_text(json.dumps(sheet, ensure_ascii=False, indent=2), encoding="utf-8")
    blind_only_path = tmp / "blind_only.json"
    blind_only_path.write_text(json.dumps({"blind_reaction_pretest": blind_obj}, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "record": record, "sheet": sheet, "rpanel": rpanel, "lock": lock_data, "candidates_pool": candidates_pool,
        "rec_path": rec_path, "sheet_path": sheet_path, "panel_path": panel_path,
        "voc_path": voc_path, "rpanel_path": rpanel_path, "lock_path": lock_path,
        "cand_path": cand_path, "blind_only_path": blind_only_path,
    }


def run_full(fx, extra=()):
    cmd = [
        sys.executable, str(CHECKER),
        str(fx["rec_path"]), str(fx["sheet_path"]),
        "--panel", str(fx["panel_path"]),
        "--voc", str(fx["voc_path"]),
        "--reaction-panel", str(fx["rpanel_path"]),
        "--lock", str(fx["lock_path"]),
        "--candidates", str(fx["cand_path"]),
        *extra,
    ]
    return subprocess.run(cmd, capture_output=True, text=True)


class TestPerceptionFlowV030Rules(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v030_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_rule1_candidate_tournament_enforced(self):
        fx = build_v030_fixture(self.tmp)
        r_ok = run_full(fx)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)

        # Keep the actual winner. Evidence, not a quota, determines pool size.
        pool = fx["candidates_pool"][0]["candidates"]
        del pool[1:]
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}), encoding="utf-8")
        result = run_full(fx)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        pool.clear()
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r_few = run_full(fx)
        self.assertEqual(r_few.returncode, 1)
        self.assertIn("CANDIDATE_POOL_MISSING", r_few.stdout)

        # Maker score on a candidate -> MAKER_SELECTED
        sub = self.tmp / "sub_maker"; sub.mkdir()
        fx2 = build_v030_fixture(sub)
        fx2["candidates_pool"][0]["candidates"][0]["maker_score"] = 9
        fx2["cand_path"].write_text(json.dumps({"boxes": fx2["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r_ms = run_full(fx2)
        self.assertEqual(r_ms.returncode, 1)
        self.assertIn("MAKER_SELECTED", r_ms.stdout)

    def test_rule2_statement_form_narration_backstop(self):
        fx = build_v030_fixture(self.tmp)
        # Past-tense anecdote ("when I asked AI, I ended up fixing it") + hook question
        bad1 = "AIに企画案を頼んだら、結局自分で書き直した。"
        bad2 = "毎回AI出力の修正をやり直していませんか。"
        fx["record"]["stimuli"][0]["stimulus"] = bad1
        fx["sheet"]["stimuli"][0]["stimulus"] = bad1
        fx["record"]["stimuli"][1]["stimulus"] = bad2
        fx["sheet"]["stimuli"][1]["stimulus"] = bad2
        fx["candidates_pool"][0]["candidates"][0]["text"] = bad1
        fx["candidates_pool"][1]["candidates"][0]["text"] = bad2
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][0]["text"] = bad1
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][1]["text"] = bad2
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r = run_full(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("STIMULUS_NARRATION", r.stdout)

    def test_rule3_mechanical_panel_screening_backstop(self):
        fx = build_v030_fixture(self.tmp)
        # Reader at 520 employees fails declared [20, 300] range
        fx["rpanel"]["personas"][0]["company_size"] = 520
        rb = json.dumps(fx["rpanel"], ensure_ascii=False, indent=2).encode("utf-8")
        fx["rpanel_path"].write_bytes(rb)
        fx["lock"]["reaction_panel_sha256"] = hashlib.sha256(rb).hexdigest()
        fx["lock_path"].write_text(json.dumps(fx["lock"]), encoding="utf-8")
        fx["record"]["blind_reaction_pretest"]["reaction_panel"] = copy.deepcopy(fx["rpanel"])
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r = run_full(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("PANEL_SCREEN_FAIL", r.stdout)

    def test_rule4_blind_transitions_required(self):
        fx = build_v030_fixture(self.tmp)
        fx["record"]["blind_reaction_pretest"].pop("transitions")
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        r = run_full(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("BLIND_TRANSITIONS_MISSING", r.stdout)

    def test_rule5_blind_only_mode_and_nested_standalone_read(self):
        fx = build_v030_fixture(self.tmp)
        r_ok = subprocess.run(
            [sys.executable, str(CHECKER), "--blind-only", str(fx["blind_only_path"]), "--lock", str(fx["lock_path"])],
            capture_output=True, text=True,
        )
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)

    def test_rule6_adjacent_phrase_reuse_backstop(self):
        fx = build_v030_fixture(self.tmp)
        # Box 2 reuses >= 8 JP char key phrase from Box 1 ("AI出力の修正と書き直し")
        dup = "AI出力の修正と書き直しが次の企画でも続く。"
        fx["record"]["stimuli"][1]["stimulus"] = dup
        fx["sheet"]["stimuli"][1]["stimulus"] = dup
        fx["candidates_pool"][1]["candidates"][0]["text"] = dup
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][1]["text"] = dup
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r = run_full(fx)
        self.assertEqual(r.returncode, 1)
        self.assertIn("ADJACENT_PHRASE_REUSE", r.stdout)


if __name__ == "__main__":
    unittest.main()


def upgrade_v031(record, sheet=None, blind=None):
    """Make a generic fixture satisfy the v0.2.31 witnessed-event, evidence and reaction_type rules."""
    events = {
        3: "企画の壁打ちまで進んだ",
        4: "不足条件を確かめる質問が返ってきた",
        5: "直す所は資料と合わない二行だけだった",
        6: "準備時間は前回より短くなった",
        7: "次の企画で同じ手順を使った",
    }
    evidence = {
        1: "書き直し",
        2: "条件を先に書く",
        3: "企画の壁打ちまで進んだ",
        4: "不足条件を確かめる質問が返ってきた",
        5: "直す所は資料と合わない二行だけだった",
        6: "準備時間は前回より短くなった",
        7: "次の企画で同じ手順を使った",
    }
    items = record.get("stimuli") if isinstance(record, dict) else None
    if isinstance(items, list):
        for x in items:
            if not isinstance(x, dict):
                continue
            n = x.get("id")
            if n in range(3, 8):
                x["statement_form"] = "witnessed_event"
                x["observed_event"] = events[n]
            if n == 7:
                x["solo_viable"] = True
                x["solo_rationale"] = "One person can hand the procedure onward without a team or reviewer."
    if isinstance(sheet, dict) and isinstance(sheet.get("stimuli"), list) and isinstance(items, list):
        for entry, x in zip(sheet["stimuli"], items):
            if isinstance(entry, dict) and isinstance(x, dict):
                for k in ("statement_form", "observed_event", "solo_viable", "solo_rationale", "reader_check"):
                    if k in x:
                        entry[k] = x[k]
    blind_obj = record.get("blind_reaction_pretest") if isinstance(record, dict) else None
    targets = [b for b in (blind_obj, blind) if isinstance(b, dict)]
    for b in targets:
        tr = b.get("transitions")
        if isinstance(tr, list):
            for t in tr:
                if isinstance(t, dict) and t.get("id") in evidence:
                    t["required_evidence"] = evidence[t["id"]]
                    if t["id"] == 6:
                        t["evidence_parts"] = ["request", "verify"]
                    if t["id"] == 7:
                        t["evidence_parts"] = ["request", "verify"]
                        t["solo_viable"] = True
                        t["solo_rationale"] = "One person can hand the procedure onward without a team or reviewer."
        else:
            b["transitions"] = [
                dict({"id": n, "from": f"Start {n}", "to": f"Next {n}", "required_evidence": evidence[n]},
                     **({"evidence_parts": ["request", "verify"]} if n in (6, 7) else {}),
                     **({"solo_viable": True, "solo_rationale": "One person can hand the procedure onward without a team or reviewer."} if n == 7 else {}))
                for n in range(1, 8)
            ]
    def mark(items_):
        if not isinstance(items_, list):
            return
        for it in items_:
            readers = None
            if isinstance(it, dict):
                readers = it.get("readers") if isinstance(it.get("readers"), list) else it.get("responses")
            if not isinstance(readers, list):
                continue
            for r in readers:
                if isinstance(r, dict) and "reaction_type" not in r:
                    r["reaction_type"] = "intended_shift" if r.get("reacted") is True else "none"
    if isinstance(record, dict):
        mark(record.get("busy_one_read"))
        mark(record.get("standalone_read"))
    for b in targets:
        mark(b.get("busy_one_read"))
        mark(b.get("standalone_read"))
    return record
