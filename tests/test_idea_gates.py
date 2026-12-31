"""Synthetic shapes only. No campaign material."""
from copy import deepcopy
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless

from test_creative_evidence import stage
from scripts.check_ad_delivery import timeline_check
from scripts.concept_gate import evaluate, final_view, status
from scripts.creative_evidence import assess, _suitability
from scripts.produce_ad import bind


def reader(n, takeaway=True, role=True, misreading=False):
    return dict(id="r%d" % n, mode="simulated", happened="H", offered="O", why="W", moment="M",
                takeaway=takeaway, product_role=role, misreading=misreading)


def candidate(identity, readers=()):
    return dict(id=identity, notice="N" + identity, event="E" + identity, product_role="P",
                beats=[dict(start="S", event="E", end="F", inference="I", claim_source="C", shot=0)],
                readers=list(readers))


def concept(*rows, **extra):
    return dict(audience="A", now="B", after="C", takeaway="T", proof="P", misreading="M",
                candidates=list(rows), **extra)


def panel(passes, **kw):
    return [reader(n) if n < passes else reader(n, **kw) for n in range(10)]


class Eligibility(TestCase):
    def test_all_rejected_restarts_at_the_earliest_failed_decision(self):
        record = concept(candidate("1", panel(0, takeaway=False)), candidate("2", panel(7, role=False)))
        result = evaluate(record)
        self.assertEqual((result["action"], result["restart"], result["eligible"]),
                         ("redevelop", "premise", []))
        with self.assertRaisesRegex(ValueError, "premise"):
            status(record, "1")
        with self.assertRaisesRegex(ValueError, "passed"):
            evaluate(dict(record, recommended="2"))

    def test_the_least_weak_is_never_recommended(self):
        record = concept(candidate("1", panel(8, takeaway=False)), candidate("2", panel(7, takeaway=False)))
        self.assertEqual(evaluate(record)["eligible"], ["1"])
        with self.assertRaises(ValueError):
            evaluate(dict(record, recommended="2"))

    def test_untested_is_not_passed_and_old_records_are_unknown(self):
        self.assertEqual(status(concept(candidate("1", [reader(0)])), "1"), "untested")
        self.assertEqual(status(None, "1"), "unknown")

    def test_cosmetic_variants_and_a_low_pass_line_are_refused(self):
        same = candidate("2")
        same.update(notice="n-1", event="e 1")
        with self.assertRaisesRegex(ValueError, "Cosmetic"):
            evaluate(concept(candidate("1"), same))
        with self.assertRaisesRegex(ValueError, "pass line"):
            evaluate(concept(candidate("1"), criterion=dict(passes=1, readers=10)))

    def test_final_file_needs_shots_and_a_cold_view_of_itself(self):
        record = concept(candidate("1", panel(10)), cold_view=dict(sha256="x", readers=[reader(1)]))
        self.assertEqual(final_view(record, "1", {0}, "x")["comprehension"], "passed")
        for shots, digest, change in [(set(), "x", {}), ({0}, "y", {}),
                                      ({0}, "x", dict(takeaway=False))]:
            bad = deepcopy(record)
            bad["cold_view"]["readers"][0].update(change)
            with self.assertRaises(ValueError):
                final_view(bad, "1", shots, digest)
        with self.assertRaisesRegex(ValueError, "untested"):
            final_view(concept(candidate("1")), "1", {0}, "x")

    def test_bind_refuses_a_failed_concept(self):
        row = dict(id=1, trace={"X": {"ref": "a"}})
        record = dict(creative=dict(options=[row], selection=dict(id=1),
                                    board=dict(examples=[dict(id="a", url="u")])),
                      concept=concept(candidate("1", panel(0, takeaway=False))))
        checked = dict(evidence=dict(status="unproven", choice="recommended", options_key="k",
                                     decisions={"X": {}}))
        spec = dict(option=1, options_key="k", storyboard="s", cast="c", voice="v", locations="l",
                    edit="e", scenes=[dict(prompt="p", references=["a"])], references={"a": dict(url="u")})
        with self.assertRaisesRegex(ValueError, "Every candidate failed"):
            bind(record, checked, spec)
        del record["concept"]
        self.assertEqual(bind(record, checked, spec)["comprehension"], "unknown")


class Research(TestCase):
    def test_contradicted_or_undated_running_ads_are_excluded(self):
        for change in ("Stopped on day 1.", "配信は停止しました。", None):
            with self.subTest(change=change):
                c, _ = stage("C")
                for card in c["board"]["examples"]:
                    outcome = card["recheck"]["outcome"]
                    outcome["observation"] = (outcome["observation"] + " " + change) if change \
                        else "no dates 30"
                result = assess(c)
                self.assertEqual(result["status"], "unproven")
                self.assertEqual(result["decisions"]["D"]["eligible"], [])

    def test_participation_is_not_suitability(self):
        rows = [dict(id="I")]
        readers = lambda good: dict(readers=[dict(verdicts={"I": n < good}) for n in range(10)])
        self.assertEqual(_suitability(readers(0), rows), ("rebuild", []))
        self.assertEqual(_suitability(readers(8), rows), ("suitable", ["I"]))
        self.assertEqual(_suitability(dict(readers=[{}]), rows), ("unknown", []))


@skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Requires local FFmpeg tools")
class Timeline(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        root = Path(cls.tmp.name)

        def make(name, *inputs, extra=()):
            path = root / name
            command = ["ffmpeg", "-v", "error"]
            for item in inputs:
                command += ["-f", "lavfi", "-i", item]
            subprocess.run(command + list(extra) + ["-c:v", "mpeg4", str(path)], check=True, timeout=30)
            return path

        src = {k: "color=c=%s:s=48x64:r=8:d=1" % k for k in ("white", "black", "gray")}
        cls.clips = {"w": make("w.mp4", src["white"]), "b": make("b.mp4", src["black"])}
        join = ("-filter_complex", "concat=n=2:v=1:a=0")
        cls.right = make("right.mp4", src["white"], src["black"], extra=join)
        cls.swapped = make("swapped.mp4", src["black"], src["white"], extra=join)
        cls.other = make("other.mp4", src["gray"], src["gray"], extra=join)

    @staticmethod
    def rows(*jobs):
        return [dict(job=j, shot=i, source_in=0, source_out=1, out_in=i, out_out=i + 1)
                for i, j in enumerate(jobs)]

    def check(self, timeline, final, shots=2):
        timeline_check(timeline, [{}] * shots, self.clips, final)

    def test_matching_export_passes(self):
        self.check(self.rows("w", "b"), self.right)

    def test_swapped_unrelated_reordered_and_duplicated_fail(self):
        reordered = self.rows("w", "b")[::-1]
        for timeline, final in [(self.rows("w", "b"), self.swapped), (self.rows("w", "b"), self.other),
                                (reordered, self.right), (self.rows("w", "w"), self.right),
                                (["w", "b"], self.right)]:
            with self.assertRaises(ValueError):
                self.check(timeline, final)
