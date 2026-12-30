import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR / "scripts"))
sys.path.insert(0, str(SKILL_DIR / "tests"))
import aid_dispatch_gate as gate  # noqa: E402
from test_visual_identity_gate import _opts  # noqa: E402

FIXTURES = SKILL_DIR / "tests" / "fixtures"
SKEPTICS = {
    2: "blames the AI tool",
    3: "suspects cherry-picked numbers",
    5: "one run proves nothing",
    7: "reads a scene as a procedure",
    8: "doubts second-hand words",
}
CONDITION = "moves when the box shows the condition that answers this objection"



ENGLISH = {
    1: "The reader responds to the first transition.",
    2: "The reader responds to the second transition.",
    3: "The third transition is shown as an observable event.",
    4: "The fourth transition is shown as an observable event.",
    5: "The fifth transition is shown as an observable event.",
    6: "The sixth transition is shown as an observable event.",
    7: "The seventh transition is shown as an observable event.",
}


def _upgrade_evidence(record, sheet=None, blind=None, candidates=None):
    """Give transitions stable evidence ids, items literal spans, and winners positive judgements."""
    blinds = []
    if isinstance(record, dict) and isinstance(record.get("blind_reaction_pretest"), dict):
        blinds.append(record["blind_reaction_pretest"])
    if isinstance(blind, dict) and all(blind is not b for b in blinds):
        blinds.append(blind)
    for b in blinds:
        tr = b.get("transitions")
        if isinstance(tr, list):
            for t in tr:
                if isinstance(t, dict) and t.get("id") in range(1, 8):
                    old = t.get("required_evidence")
                    if isinstance(old, str) or old is None:
                        t["required_evidence"] = [{"id": f"box-{t['id']}-e1", "description": ENGLISH[t["id"]]}]
    spines = {}
    if isinstance(record, dict):
        for x in record.get("stimuli") or []:
            if isinstance(x, dict) and x.get("id") in range(1, 8):
                n = x["id"]
                text = x.get("stimulus") or ""
                ev = x.get("observed_event")
                span = ev if isinstance(ev, str) and ev and ev in text else text
                x["evidence_id"] = f"box-{n}-e1"
                x["evidence_span"] = span
                spines[n] = (text, span)
    if isinstance(sheet, dict):
        for i, x in enumerate(sheet.get("stimuli") or [], 1):
            if isinstance(x, dict) and i in spines and x.get("stimulus") == spines[i][0]:
                x["evidence_id"] = f"box-{i}-e1"
                x["evidence_span"] = spines[i][1]
    for b in blinds:
        sel = b.get("candidate_selection")
        if isinstance(sel, dict):
            for w in sel.get("winners") or []:
                if not isinstance(w, dict) or w.get("id") not in range(1, 8):
                    continue
                n = w["id"]
                text = w.get("text") or w.get("stimulus") or ""
                span = text
                if n in spines and spines[n][1] and spines[n][1] in text:
                    span = spines[n][1]
                spines.setdefault(n, (text, span))
                w["evidence_id"] = f"box-{n}-e1"
                w["evidence_span"] = span
                w["evidence_judgement"] = {
                    "evidence_id": f"box-{n}-e1",
                    "verdict": "PASS",
                    "verifier_role": "blind non-maker verifier",
                }
    pools = []
    if candidates is not None:
        pools.append(candidates)
    if isinstance(record, dict) and record.get("candidates") is not None:
        pools.append(record["candidates"])
    for pool in pools:
        boxes = pool.get("boxes") if isinstance(pool, dict) else pool
        for box in boxes or []:
            n = box.get("id")
            if n not in range(1, 8):
                continue
            for c in box.get("candidates") or []:
                text = c.get("text") or c.get("stimulus") or ""
                span = text
                if n in spines and spines[n][1] and text.strip() == spines[n][0].strip():
                    span = spines[n][1]
                c["evidence_id"] = f"box-{n}-e1"
                c["evidence_span"] = span
    return record

def invented_packet():
    """Generic invented bicycle data. Contains no real reader or project."""
    personas, items, busy, distinct = [], [], [], []
    for j in range(10):
        p = {
            "id": f"R{j:02d}",
            "industry": f"industry {j}",
            "role": "marketing",
            "ai_stance": "uses AI weekly",
            "skeptic_type": SKEPTICS.get(j, "none"),
        }
        if j in SKEPTICS:
            p["moves_when"] = CONDITION
        personas.append(p)
    for n in range(1, 8):
        responses = []
        for j in range(10):
            r = {
                "persona": f"R{j:02d} reader {j}",
                "answer": "I would check the brakes.",
                "judgment": "reached",
                "pass": True,
                "evidence": "the longer stopping distance",
                "understood": True,
                "restatement": "The bike took longer to stop.",
            }
            if j in SKEPTICS:
                r["moves_when_met"] = True
                r["moves_when_cited"] = CONDITION
                r["moves_when_evidence"] = "check the brakes"
            if n == 7:
                r["reached_basis"] = "box_result"
            responses.append(r)
        item = {
            "id": n,
            "from": "The brake noise is normal.",
            "to": "The brakes need checking.",
            "stimulus": f"Bicycle scene {n}",
            "responses": responses,
        }
        if n == 7:
            item["action_result"] = "Bicycle scene 7"
        items.append(item)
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
        if n > 1:
            distinct.append({
                "id": n,
                "readers": [
                    {"persona": f"B{k:02d} busy reader", "answer": "This showed a new result.", "new_shift": True}
                    for k in range(1, 11)
                ],
            })
    record = {
        "method": "invented test fixture",
        "panel_id": "panel-test-1",
        "role": "non-maker",
        "stimuli": items,
        "busy_one_read": busy,
        "adjacent_distinctness": distinct,
        "blind_reaction_pretest": {
            "pretester_role": "blind non-maker reaction pretester",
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
    sheet = {"stimuli": [{"stimulus": x["stimulus"]} for x in items]}
    panel = {"schema_version": 2, "panel_id": "panel-test-1", "locked_at": "2026-12-29", "personas": personas}
    statements = [
        "Hard braking on a slope makes the wheel squeak.",
        "A wet rim needs a longer distance to stop.",
        "Worn pads were checked, and a thin groove showed.",
        "Cable tension was fixed, and the lever response returned.",
        "A monthly inspection was done, and uneven wear showed early.",
        "Same request and check were reused, and the card worked.",
        "The card was passed onward, and the next check found it.",
    ]
    checkers = [
        "Whether hard downhill braking makes your wheel squeak.",
        "Whether your wet bicycle takes longer to stop.",
        "Whether your worn pads show a thin groove.",
        "Whether a loose cable delays your brake lever.",
        "Whether monthly checks find wear on your bicycle.",
        "Whether another rider can use your inspection card.",
        "Whether sharing the card helps your colleagues.",
    ]
    mechanisms = ["contrast", "constraint", "consequence"]
    for item, text, reader_check in zip(items, statements, checkers):
        item.update({"stimulus": text, "voc_refs": [f"V{item['id']:02d}"],
                     "statement_form": "checkable_statement", "reader_check": reader_check})
    items[-1]["action_result"] = statements[-1]
    for entry, item in zip(sheet["stimuli"], items):
        entry["stimulus"] = item["stimulus"]
    record["voc"] = [
        {"id": f"V{i:02d}", "url": f"https://example.org/voc/{i}", "date": "2026-12-28",
         "quote": statements[(i - 1) % 7], "closeness": "target", "pfm_state": "current"}
        for i in range(1, 31)
    ]
    reaction_panel = {
        "panel_id": "reaction-panel-test-1",
        "locked_at": "2026-12-29",
        "reaction_floor": 6,
        "screening_criteria": {
            "company_size_range": [20, 300],
            "allowed_roles": ["marketing"],
            "allowed_ai_use": ["weekly"],
            "require_redo_evidence": True,
        },
        "personas": [
            {"id": f"B{k:02d}", "company_size": 50 + k, "role": "marketing",
             "ai_use": "weekly", "ai_stance": "uses AI weekly",
             "screened_has_problem": True, "problem_evidence": "commutes by bicycle",
             "redo_evidence": "checks the same bicycle brakes repeatedly"}
            for k in range(1, 11)
        ],
    }
    record["reaction_panel_lock"] = {
        "reaction_panel_file": "reaction_panel.json",
        "reaction_panel_sha256": hashlib.sha256(
            json.dumps(reaction_panel, sort_keys=True).encode("utf-8")
        ).hexdigest(),
        "reaction_floor": 6,
    }
    record["reaction_floor"] = 6
    record["candidates"] = [
        {"id": x["id"], "candidates": [
            {"id": f"c{x['id']}_{j}", "mechanism": mechanisms[j % 3],
             "text": x["stimulus"] if j == 0 else f"Alternative bicycle statement {x['id']}-{j}."}
            for j in range(5)
        ]}
        for x in items
    ]
    record["blind_reaction_pretest"].update({
        "reaction_floor": 6,
        "reaction_panel": copy.deepcopy(reaction_panel),
        "transitions": [{"id": x["id"], "from": x["from"], "to": x["to"]} for x in items],
        "candidate_selection": {
            "selector_role": "blind non-maker reaction pretester",
            "winners": [{"id": x["id"], "text": x["stimulus"]} for x in items],
        },
        "standalone_read": [
            {"id": x["id"], "shown_alone": True, "readers": [
                {"persona": f"B{k:02d} busy reader", "understood": True, "reacted": True,
                 "reaction_level": 3, "quote": "That matches my own commute."}
                for k in range(1, 11)
            ]}
            for x in items
        ],
    })
    events = {
        3: "a thin groove showed",
        4: "the lever response returned",
        5: "uneven wear showed early",
        6: "the card worked",
        7: "the next check found it",
    }
    evidence = {1: "wheel squeak", 2: "longer distance", **events}
    for item in items:
        n = item["id"]
        if n >= 3:
            item["statement_form"] = "witnessed_event"
            item["observed_event"] = events[n]
        if n == 7:
            item["solo_viable"] = True
            item["solo_rationale"] = "One rider can pass the card onward without a team or reviewer."
    for entry, item in zip(sheet["stimuli"], items):
        for key in ("statement_form", "observed_event", "solo_viable", "solo_rationale", "reader_check"):
            if key in item:
                entry[key] = item[key]
    record["voc"] = [
        {"id": f"V{i:02d}", "url": f"https://example.org/voc/{i}", "date": "2026-12-28",
         "quote": statements[(i - 1) % 7], "closeness": "target", "pfm_state": "current"}
        for i in range(1, 31)
    ]
    record["blind_reaction_pretest"]["transitions"] = [
        dict({"id": n, "from": "The brake noise is normal.", "to": "The brakes need checking.", "required_evidence": evidence[n]},
             **({"evidence_parts": ["request", "verify"]} if n in (6, 7) else {}))
        for n in range(1, 8)
    ]

    def mark(rows):
        for row in rows or []:
            readers = row.get("readers") if isinstance(row, dict) else None
            for reader in readers or []:
                if isinstance(reader, dict) and "reaction_type" not in reader:
                    reader["reaction_type"] = "intended_shift" if reader.get("reacted") is True else "none"

    mark(record.get("busy_one_read"))
    mark(record["blind_reaction_pretest"].get("busy_one_read"))
    mark(record["blind_reaction_pretest"].get("standalone_read"))
    mark(record.get("standalone_read"))
    _upgrade_evidence(record, sheet)
    return record, sheet, panel


class PerceptionFlowShowGateTests(unittest.TestCase):
    def setUp(self):
        tmp = Path(tempfile.mkdtemp(prefix="dqg-pf-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        shutil.copytree(FIXTURES / "pass_show_article", tmp / "run")
        self.run_dir = tmp / "run"
        self.manifest = self.run_dir / "aid-run-manifest.yaml"
        self.record, self.sheet, self.panel = invented_packet()

    def attach(self, declare=True):
        for name, data in (("pf_record.json", self.record), ("pf_sheet.json", self.sheet), ("pf_panel.json", self.panel)):
            (self.run_dir / "records" / name).write_text(json.dumps(data), encoding="utf-8")
        if declare:
            self.append(
                "perception_flow_packet:\n"
                "  record_path: records/pf_record.json\n"
                "  sheet_path: records/pf_sheet.json\n"
                "  panel_path: records/pf_panel.json\n"
            )

    def append(self, text):
        with self.manifest.open("a", encoding="utf-8") as fh:
            fh.write("\n" + text)

    def show(self, stage="show"):
        rep, _ = gate.Gate(_opts(self.run_dir)).run(str(self.manifest), stage)
        return rep

    def assert_refused(self, rep, code):
        messages = "\n".join(msg for _, msg in rep.missing)
        self.assertIn(code, messages, rep.missing)

    def test_missing_real_reader_read_at_show_refused(self):
        self.record.pop("real_reader_reaction")
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def test_real_reader_read_by_maker_refused(self):
        self.record["real_reader_reaction"]["read_by_role"] = "maker"
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def test_missing_blind_pretest_refused(self):
        self.record.pop("blind_reaction_pretest")
        self.attach()
        self.assert_refused(self.show(), "PF_MISSING_BLIND_PRETEST")

    def test_failed_blind_pretest_refused(self):
        # Five of ten reacting is below the locked floor of six.
        for reader in self.record["blind_reaction_pretest"]["busy_one_read"][0]["readers"][:5]:
            reader["reacted"] = False
            reader["reaction_level"] = 0
            reader["reaction_words"] = "A flat report."
        self.attach()
        self.assert_refused(self.show(), "PF_FAILED_BLIND_PRETEST")

    def test_valid_perception_flow_packet_passes(self):
        self.attach()
        import importlib.util
        original = importlib.util.spec_from_file_location
        loaded = []

        def track(name, location, *args, **kwargs):
            loaded.append(Path(str(location)).name)
            return original(name, location, *args, **kwargs)

        with mock.patch("importlib.util.spec_from_file_location", side_effect=track):
            rep = self.show()
        self.assertEqual(rep.missing, [])
        self.assertIn("check_stimulus_read_aloud.py", loaded)

    def test_non_perception_flow_packet_unaffected(self):
        # Every manifest cites the upstream perception-flow-model foundation lock.
        # That alone must not turn a downstream article into a perception-flow-model packet.
        rep = self.show()
        self.assertEqual(rep.missing, [])
        # The same packet becomes subject to the gate when the lock itself is shown.
        self.append_lock_as_draft()
        self.assert_refused(self.show(), "PF_MISSING_REAL_READER_READ")

    def append_lock_as_draft(self):
        text = self.manifest.read_text(encoding="utf-8")
        marker = "drafts:\n"
        self.assertIn(marker, text)
        text = text.replace(marker, marker + '  - {path: locks/perception-flow-lock.md, created_at: "2026-12-29 10:00 JST"}\n', 1)
        self.manifest.write_text(text, encoding="utf-8")

    def test_other_checker_failure_refused(self):
        self.sheet["stimuli"][0]["stimulus"] = "A different bicycle scene."
        self.attach()
        self.assert_refused(self.show(), "PF_CHECK_FAILED")

    def test_unavailable_checker_refused(self):
        self.attach()
        with mock.patch.object(gate, "PERCEPTION_FLOW_CHECKER_CANDIDATES", [self.run_dir / "absent.py"], create=True):
            self.assert_refused(self.show(), "PF_CHECKER_UNAVAILABLE")


if __name__ == "__main__":
    unittest.main()
