"""Check evidence order and the outgoing message separately from live visibility."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "chat_reply.py"


class ChatReply(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.record = self.root / "record.json"
        self.fact = dict(kind="supplied", offer="A", feature="annotation",
                         observation="Can leave comments", source="brief", verified=True)
        self.use = dict(kind="use", feature="annotation", surface="headline")

    def run_check(self, events, pictures=None, reply=None):
        data = dict(offer="A", events=events)
        cmd = [sys.executable, str(SCRIPT), str(self.record)]
        if pictures is not None:
            data.update(frameworks=["戦略", "定義"], pictures=pictures)
            cmd += ["--images", str(self.root)]
        if reply is not None:
            dest = self.root / "reply.md"
            dest.write_text(reply, encoding="utf-8")
            cmd += ["--reply", str(dest)]
        self.record.write_text(json.dumps(data), encoding="utf-8")
        return subprocess.run(cmd, text=True, capture_output=True, timeout=30)

    def test_unknown_does_not_support_zero_or_a_change_of_scope_on_a_sheet(self):
        negative = dict(self.fact, absence=True, scope="period A", observation="Zero in period A")
        use = dict(self.use, surface="sheet", absence=True, scope="period A")
        for events in ([use], [self.fact, use], [dict(negative, verified=False), use],
                       [negative, dict(use, scope="period B")], [negative, self.use],
                       [negative, dict(use, scope="")], [negative, self.fact, self.use]):
            self.assertNotEqual(self.run_check(events).returncode, 0)
        self.assertEqual(self.run_check([negative, use]).returncode, 0)
        withdraw = dict(kind="withdraw", feature=negative["feature"])
        self.assertEqual(self.run_check([negative, withdraw, self.fact, self.use]).returncode, 0)

    def test_no_features_and_then_only_the_scoped_observation(self):
        for events in ([], [self.fact, self.use], [dict(self.fact, kind="opened"), self.use]):
            result = self.run_check(events)
            self.assertEqual(result.returncode, 0, result.stderr)

    def run_mode(self, data, *args):
        self.record.write_text(json.dumps(data), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(self.record), *args],
                              text=True, capture_output=True, timeout=30)

    def test_claims_preflight_keeps_planned_sheets_and_validates_facts(self):
        data = dict(offer="A", events=[self.fact, self.use], frameworks=["戦略", "定義"])
        self.assertNotEqual(self.run_mode(data).returncode, 0)
        result = self.run_mode(data, "--claims-only")
        self.assertEqual((result.returncode, result.stdout), (0, ""), result.stderr)
        self.assertEqual(json.loads(self.record.read_text(encoding="utf-8")), data)
        data["events"].reverse()
        self.assertNotEqual(self.run_mode(data, "--claims-only").returncode, 0)

    def test_modes_cannot_bypass_the_reply_or_claims_check(self):
        data = dict(offer="A", events=[], frameworks=["戦略", "定義"], pictures=self.pictures())
        images = ("--images", str(self.root))
        result = self.run_mode(data, *images, "--available")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, self.run_mode(data, *images).stdout)
        path = self.root / "reply.md"
        path.write_text(result.stdout, encoding="utf-8")
        reply = ("--reply", str(path))
        for args in (("--claims-only", *images), ("--claims-only", *reply),
                     ("--claims-only", "--available"), ("--available",),
                     ("--available", *images, *reply)):
            with self.subTest(args=args):
                invalid = self.run_mode(data, *args)
                self.assertNotEqual(invalid.returncode, 0)
                self.assertEqual(invalid.stdout, "")
        data["events"] = [self.use]
        invalid = self.run_mode(data, "--available", *images)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertEqual(invalid.stdout, "")

    def test_available_preserves_order_skips_unsafe_and_fails_incomplete(self):
        pictures = self.pictures()
        (self.root / "copy.png").write_bytes((self.root / "a.png").read_bytes())
        (self.root / "link.png").symlink_to(self.root / "b.png")
        (self.root / "broken.png").write_bytes(b"PNG")
        Image.new("RGB", (25, 25), "white").save(self.root / "blank.png")
        bad = dict(duplicate="copy.png", traversal="../b.png", symlink="link.png",
                   blank="blank.png", damaged="broken.png", gone="missing.png")
        data = dict(offer="A", events=[], frameworks=["戦略", *bad, "absent", "定義"],
                    pictures={"定義": "b.png", **bad, "戦略": "a.png", "extra": "e.png"})
        result = self.run_mode(data, "--images", str(self.root), "--available")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, self.run_check([], pictures).stdout)
        for name in (*bad, "absent", "extra"):
            self.assertIn(name, result.stderr)
        strict = self.run_mode(data, "--images", str(self.root))
        self.assertNotEqual(strict.returncode, 0)
        self.assertEqual(strict.stdout, "")
        del data["pictures"]
        empty = self.run_mode(data, "--images", str(self.root), "--available")
        self.assertNotEqual(empty.returncode, 0)
        self.assertEqual(empty.stdout, "")
        for label in data["frameworks"]:
            self.assertIn(label, empty.stderr)

    def test_rejects_late_unverified_or_other_offer_support(self):
        for events in ([self.use, self.fact], [self.fact, dict(self.use, feature="sharing")],
                       [self.fact, dict(kind="withdraw", feature="annotation"), self.use],
                       *([dict(self.fact, **change), self.use] for change in (
                           dict(offer="B"), dict(kind="assumed"), dict(verified=False),
                           dict(source=""), dict(observation="未確認"), dict(verified="true")))):
            with self.subTest(events=events):
                self.assertNotEqual(self.run_check(events).returncode, 0)

    def test_goal_or_product_fact_does_not_make_an_action_available(self):
        use = dict(self.use, surface="cta")
        ready = dict(self.fact, available=True, destination="verified channel")
        for fact in (self.fact, dict(ready, destination="未確認"), dict(ready, available=False),
                     dict(ready, verified=False), dict(ready, offer="B")):
            self.assertNotEqual(self.run_check([fact, use]).returncode, 0)
        self.assertEqual(self.run_check([ready, use]).returncode, 0)
        withdrawn = dict(kind="withdraw", feature=use["feature"])
        self.assertNotEqual(self.run_check([ready, withdrawn, self.fact, use]).returncode, 0)

    def test_layout_cannot_widen_copy_or_revive_a_withdrawn_line(self):
        copy = dict(self.use, text="Leave a comment.")
        layout = dict(copy, surface="layout")
        checked = [self.fact, copy]
        self.assertEqual(self.run_check(checked + [layout]).returncode, 0)
        withdrawn = dict(kind="withdraw", feature=copy["feature"])
        for events in ([self.fact, layout], checked + [dict(layout, text="Manage all feedback.")],
                       checked + [withdrawn, self.fact, layout],
                       checked + [dict(layout, text="")]):
            with self.subTest(events=events):
                self.assertNotEqual(self.run_check(events).returncode, 0)

    def test_other_offer_and_later_unavailable_action(self):
        self.assertNotEqual(self.run_check([self.fact, dict(self.use, offer="B")]).returncode, 0)
        ready = dict(self.fact, available=True, destination="verified channel")
        action = dict(self.use, surface="cta", text="Act")
        closed = dict(self.fact, kind="opened", available=False, observation="Closed")
        layout = dict(action, surface="layout")
        for use in (action, layout):
            self.assertNotEqual(self.run_check([ready, action, closed, use]).returncode, 0)

    def pictures(self):
        for i, name in enumerate(("a.png", "b.png")):
            im = Image.new("RGB", (80, 80), "white")
            im.putpixel((i, 10), (0, 0, 0))
            im.save(self.root / name)
        return {"戦略": "a.png", "定義": "b.png"}

    def test_inline_lines_in_actual_proposed_response(self):
        pictures = self.pictures()
        result = self.run_check([], pictures)
        expected = "\n\n".join(f"![{k}](sandbox:{self.root.resolve() / v})" for k, v in pictures.items())
        self.assertEqual(result.stdout.strip(), expected, result.stderr)
        self.assertEqual(self.run_check([], pictures, "案\n\n" + expected).returncode, 0)
        for wrong in (expected.replace("\n\n", "\n"), "text\n" + expected,
                      expected + "\ntext", expected.replace("!", ""), "```md\n" + expected + "\n```",
                      expected.splitlines()[0], expected.replace("a.png", "b.png"),
                      expected + "\n" + expected, "\n".join(expected.splitlines()[::-1])):
            self.assertNotEqual(self.run_check([], pictures, wrong).returncode, 0)

    def test_draft_survives_partial_render_and_cannot_be_replaced_by_a_status(self):
        data = dict(offer="A", events=[self.fact, self.use],
                    frameworks=["戦略", "定義"], pictures=self.pictures())
        draft = self.root / "draft.md"
        # Existing noncreative handoff: the supplied wording is frozen.
        data["verbatim"] = "Checked text"
        self.fact["observation"] = data["verbatim"]
        draft.write_text("Checked text", encoding="utf-8")
        args = ("--images", str(self.root), "--draft", str(draft))
        full = self.run_mode(data, *args)
        self.assertEqual(full.returncode, 0, full.stderr)
        self.assertTrue(full.stdout.endswith("\n\nChecked text\n"))
        reply = self.root / "reply.md"
        reply.write_text(full.stdout, encoding="utf-8")
        self.assertEqual(self.run_mode(data, *args, "--reply", str(reply)).returncode, 0)
        reply.write_text(full.stdout.replace("Checked text", "Work pending"), encoding="utf-8")
        self.assertNotEqual(self.run_mode(data, *args, "--reply", str(reply)).returncode, 0)
        data["pictures"].clear()
        partial = self.run_mode(data, *args, "--available")
        self.assertNotEqual(partial.returncode, 0)
        self.assertEqual(partial.stdout, "Checked text\n")
        data["events"].reverse()
        self.assertEqual(self.run_mode(data, *args, "--available").stdout, "")

    def test_incomplete_blank_broken_or_reused_file(self):
        pictures = self.pictures()
        self.assertNotEqual(self.run_check([], {"戦略": "a.png"}).returncode, 0)
        self.assertNotEqual(self.run_check([], {**pictures, "戦略": "../a.png"}).returncode, 0)
        dest = self.root / "b.png"
        Image.new("RGB", (80, 80), "white").save(dest)
        self.assertNotEqual(self.run_check([], pictures).returncode, 0)
        for data in (b"PNG", (self.root / "a.png").read_bytes()):
            dest.write_bytes(data)
            self.assertNotEqual(self.run_check([], pictures).returncode, 0)
        dest.unlink()
        self.assertNotEqual(self.run_check([], pictures).returncode, 0)
