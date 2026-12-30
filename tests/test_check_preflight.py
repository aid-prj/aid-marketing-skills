"""Regression coverage for the private comparison, independent of delivery UI."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.check_preflight import check_preflight

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_preflight.py"


def row(ident):
    return dict(id=ident, text=ident + " detail", angle="approach " + ident,
                line=[5, 4, 5, 4, 5, 4], reader=[5, 5, 5, 4, 4, 4],
                votes="yyym", blocks=[],
                proof=[dict(quote="detail", feature="F", replaces=["claim"])])


def record():
    return dict(
        offer="A",
        events=[dict(kind="supplied", source="brief", offer="A", feature="F",
                     observation="detail", verified=True)],
        preflight=dict(reader="audience", objective="goal", channel="email",
                       hub=False, action=None, skip_action="awareness",
                       samples=[dict(opened=True, source="private archive 1", date="2026-12-01",
                                     signal="observed response", fit="audience")],
                       insight="finding", cuts=["claim"],
                       original=dict(id="O", text="claim", line=[2] * 6,
                                     reader=[1, 2, 1, 2, 1, 2],
                                     votes="nmnn", blocks=["unsupported"]),
                       rounds=[[row(i) for i in "ABC"]], selected="B"))


class Preflight(unittest.TestCase):
    def setUp(self):
        self.data = record()
        self.p = self.data["preflight"]
        self.rows = self.p["rounds"][0]
        self.selected = self.rows[1]
        self.draft = "\n\n".join(r["text"] for r in self.rows)
        self.reply = "9/30\n" + "\n".join("27/30\n" + r["text"] for r in self.rows)

    def invalid(self, *args):
        with self.assertRaises(ValueError):
            check_preflight(self.data, *args)

    def test_boundary_and_exact_outgoing_copy(self):
        report = check_preflight(self.data, self.draft, self.reply)
        self.assertEqual(report["selected"], "B")
        self.assertEqual(report["scores"]["O"]["reader"], 9)
        self.assertEqual(report["scores"]["B"], dict(line=27, reader=27, passed=True))
        self.invalid(self.draft.replace("A detail", "A"), self.reply)
        self.invalid(self.draft, self.reply.replace("B detail", "B"))
        self.invalid(self.draft, self.reply.replace("27/30", "30/30", 1))
        self.invalid(self.draft, self.reply.replace("9/30", ""))
        self.rows[2]["total"] = 28
        self.invalid()

    def test_invalid_axes_floors_caps_and_votes(self):
        good = self.selected.copy()
        for override in (
            dict(reader=[4] * 6), dict(line=[5] * 5 + [3]), dict(reader=[5] * 5 + [3]),
            dict(line=[5] * 5), dict(reader=[6] * 6), dict(votes="yyyn"),
            dict(votes="ymym"), dict(votes="yyy"), dict(blocks=["fatal"]),
            dict(blocks=["major"]), dict(blocks=["depth cap"]),
        ):
            with self.subTest(override=override):
                self.selected.update(good)
                self.selected.update(override)
                self.invalid()
        # Even a losing candidate needs a complete valid score row.
        self.selected.update(good)
        self.rows[0]["reader"] = [True] * 6
        self.invalid()
        del self.rows[0]["reader"]
        self.invalid()

    def test_social_gates_apply_to_all_drafts(self):
        for placement in ("X single", "X (旧Twitter)", "Ｘ（旧 Twitter）", "Threads thread",
                          "Threads単発", "X (formerly Twitter)", "Twitter post"):
            self.p["channel"] = placement
            self.invalid()
        for r in [self.p["original"], *self.rows]:
            r.update(hook=[5] * 6, feed=[5] * 6, feed_votes="myyy")
        self.assertEqual(check_preflight(self.data)["scores"]["B"]["feed"], 30)
        self.p["channel"] = "Threads"
        self.selected["hook"][-1] = 3
        self.invalid()
        self.selected["hook"][-1] = 4
        self.selected["feed_votes"] = "yyyn"
        self.invalid()
        self.selected["feed_votes"] = "yyym"
        self.selected["blocks"] = ["unresolved feed issue"]
        self.invalid()
        self.selected["blocks"] = []
        del self.p["original"]["hook"]
        self.invalid()

    def test_conditional_gate_floors(self):
        self.p["hub"] = True
        self.invalid()
        for r in [self.p["original"], *self.rows]:
            r["hub"] = [5] * 6
        self.selected["hub"][-1] = 3
        self.invalid()
        self.selected["hub"][-1] = 4
        self.p["action"] = "intent"
        del self.p["skip_action"]
        self.invalid()
        for r in self.rows:
            r["cta"] = "y" * 9 + "n"
        self.invalid()
        self.selected["proof"][0]["surface"] = "cta"
        self.invalid()
        self.data["events"][0].update(available=True, destination="approved")
        self.assertEqual(check_preflight(self.data)["scores"]["B"]["cta"], 9)
        for votes in ("y" * 9, "y" * 8 + "nn", "y" * 9 + "m"):
            self.selected["cta"] = votes
            self.invalid()

    def test_discovery_cap_applies_even_on_a_losing_row(self):
        self.rows[0]["discovery"] = False
        self.invalid()
        self.rows[0]["reader"][0] = 4
        self.assertFalse(check_preflight(self.data)["scores"]["A"]["passed"])
        self.rows[0]["discovery"] = "false"
        self.invalid()

    def test_original_action_must_be_available_and_match_text(self):
        self.p.update(rounds=[], cuts=[], selected="O", action="intent")
        del self.p["skip_action"]
        self.p["original"].update(line=[5] * 6, reader=[5] * 6, votes="yyyy",
                                  cta="y" * 10, blocks=[])
        self.data["events"][0].update(available=True, destination="approved")
        self.invalid()
        self.data["events"].append(dict(kind="use", surface="cta", feature="F", text="different"))
        self.invalid()
        self.data["events"][-1]["text"] = "claim"
        check_preflight(self.data)
        self.data["events"].append(dict(kind="withdraw", feature="F"))
        self.invalid()

    def test_inaccessible_action_can_be_diagnosed_without_simulating_a_route(self):
        self.p.update(action="intent", selected=None, fixable=False, preferred="A",
                      gap="missing destination", hold="missing destination")
        del self.p["skip_action"]
        self.assertFalse(check_preflight(self.data)["scores"]["A"]["passed"])

    def test_grounding_cannot_be_replaced_by_research(self):
        self.data["events"][0]["offer"] = "B"
        self.invalid()
        self.data["events"][0]["offer"] = "A"
        self.data["events"].append(dict(kind="withdraw", feature="F"))
        self.invalid()
        self.data["events"].pop()
        p = self.rows[0]["proof"][0]
        p["surface"] = "cta"
        self.invalid()
        self.data["events"][0].update(available=True, destination="approved")
        check_preflight(self.data)
        p["replaces"] = []
        self.invalid()
        p["replaces"] = ["claim"]
        p["quote"] = "not in the draft"
        self.invalid()

    def test_changed_scope_cannot_validate_itself(self):
        r = self.rows[2]
        r["text"] += " x"
        r["proof"][0]["quote"] += " x"
        self.invalid()
        self.data["events"].append(dict(kind="use", surface="copy", feature="F", text="detail x"))
        check_preflight(self.data)
        r["text"] += " y"
        r["proof"][0]["quote"] += " y"
        self.invalid()

    def test_cut_only_and_unsupported_copy_are_rejected(self):
        self.p["original"]["text"] = "B claim detail"
        self.invalid()
        self.p["original"]["text"] = "claim"
        self.selected["text"] += " claim"
        self.invalid()
        self.selected["text"] = "B detail"
        self.selected["proof"] = []
        self.invalid()

    def test_changed_objective_or_placement_requires_a_new_comparison(self):
        for field in ("objective", "channel", "action"):
            self.rows[0][field] = "changed"
            self.invalid()
            del self.rows[0][field]

    def test_duplicate_angles_text_and_count(self):
        self.selected["text"] = "Ａ detail!"
        self.invalid()
        self.selected["text"] = "B detail"
        self.selected["angle"] = self.rows[0]["angle"]
        self.invalid()
        self.selected["angle"] = "other"
        self.rows.pop()
        self.invalid()
        self.p["count_reason"] = "requested scope"
        check_preflight(self.data)

    def test_channel_hold_cannot_mask_a_correctable_first_round(self):
        self.p.update(channel="unknown", selected=None, preferred="A",
                      gap="placement", hold="missing placement", fixable=True)
        self.invalid()
        self.p["fixable"] = False
        check_preflight(self.data)

    def test_unverified_number_in_any_subject_or_body_is_withdrawn(self):
        self.data["events"][0]["observation"] += " 7名"
        r = self.rows[-1]
        r["text"] = "7名\n" + r["text"]
        self.invalid()
        r["proof"].append(dict(quote="7名", feature="F"))
        check_preflight(self.data)
        for other in ("7件", "8名", "７％"):
            r["text"] = other + " " + r["text"]
            r["proof"].append(dict(quote=other, feature="F"))
            self.invalid()

    def test_hold_is_explicit_and_cannot_select_a_stale_text(self):
        self.p.update(samples=[], selected=None, fixable=False)
        self.invalid()
        self.p.update(hold="missing comparative evidence", preferred="A", gap="comparative evidence")
        self.invalid(self.draft, self.reply)
        check_preflight(self.data, self.draft, self.reply + "\n" + self.p["hold"])
        self.p.update(selected="A", hold=None, gap=None)
        self.invalid()
        self.p["samples"] = record()["preflight"]["samples"]
        self.p["samples"][0]["opened"] = False
        self.invalid()
        self.p["samples"][0]["opened"] = True
        self.p["channel"] = "unknown"
        self.invalid()
        self.p["channel"] = "newsletter"
        self.p["rounds"].append([row(i) for i in "DEF"])
        self.invalid()
        self.p.update(selected="D", preferred="D")
        check_preflight(self.data)
        self.p["rounds"].append([row(i) for i in "GHI"])
        self.invalid()

    def test_no_implicit_access_or_unexplained_early_exit(self):
        sample = self.p["samples"][0]
        del sample["opened"]
        self.invalid()
        sample["opened"] = True
        self.p.update(selected=None, fixable=False, preferred="A", hold="insufficient proof")
        for r in self.rows:
            r["votes"] = "nnnn"
        self.invalid()
        self.p["gap"] = "comparison scope"
        self.invalid()
        self.p["hold"] = "missing comparison scope"
        check_preflight(self.data)
        self.p.update(rounds=[], preferred=None, gap=None)
        self.invalid()
        self.p["channel"] = "unknown"
        check_preflight(self.data)
        self.p["channel"] = "email"
        self.data["events"].append(dict(kind="withdraw", feature="F"))
        check_preflight(self.data)

    def test_exhausted_rounds_require_an_explanation_but_no_made_up_gap(self):
        self.p.update(selected=None, fixable=False, preferred="E")
        self.p["rounds"].append([row(i) for i in "DEF"])
        for batch in self.p["rounds"]:
            for r in batch:
                r["votes"] = "nnnn"
        self.invalid()
        self.p["hold"] = "reader objection persists"
        check_preflight(self.data)

    def test_no_safe_copy_or_no_rebuild_needed(self):
        self.p.update(rounds=[], selected=None, fixable=False, hold="missing evidence", samples=[])
        self.data["events"] = []
        check_preflight(self.data)
        self.p.update(samples=record()["preflight"]["samples"], selected="O", hold=None)
        self.invalid()
        self.p.update(cuts=[], selected="A", original=copy.deepcopy(self.rows[0]))
        check_preflight(self.data)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp, "record.json")
            path.write_text(json.dumps(self.data), encoding="utf-8")
            proc = subprocess.run([sys.executable, str(SCRIPT), str(path)],
                                  cwd=temp, text=True, capture_output=True, timeout=10)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(json.loads(proc.stdout)["selected"], "B")
