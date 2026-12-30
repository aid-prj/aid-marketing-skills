"""Use synthetic local streams and synthetic observations only."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts import check_ad_cut as cut


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Requires local FFmpeg tools")
class AdCut(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.tmp.name)
        cls.addClassCleanup(cls.tmp.cleanup)
        for filename, color, sound in [("one", "white", None), ("two", "black", None),
                                       ("tone", "white", "sine=frequency=500:duration=1"),
                                       ("zero", "white", "anullsrc=duration=1")]:
            command = ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=%s:s=48x64:r=8:d=1" % color]
            if sound:
                command += ["-f", "lavfi", "-i", sound]
            subprocess.run(command + ["-c:v", "mpeg4", "-c:a", "aac", str(cls.root / (filename + ".mp4"))],
                           check=True, timeout=10)
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(cls.root / "one.mp4"), "-c", "copy",
                        "-metadata", "title=2", str(cls.root / "retag.mp4")], check=True, timeout=10)

    def setUp(self):
        self.first = self.root / "one.mp4"
        self.final = self.root / "two.mp4"
        self.doc = dict(target=dict(width=48, height=64, duration_s=1, sound="silent"),
                        repair=dict(weakest="text", change="revise"),
                        before=self.review(self.first), after=self.review(self.final))
        self.doc["before"]["observations"]["text"]["passed"] = False

    @staticmethod
    def review(path):
        return dict(sha256=cut.digest(path), observations={
            k: dict(at_s=0.5, note=k + path.stem, passed=True) for k in cut.AREAS})

    def check(self):
        return cut.check(self.doc, self.first, self.final)

    def test_cli_pass_never_approves(self):
        path = self.root / "review.json"
        path.write_text(json.dumps(self.doc))
        data = json.loads(subprocess.check_output(
            [sys.executable, cut.__file__, path, self.first, self.final], timeout=15))
        self.assertIs(data["authorized"], False)
        self.assertEqual(data["approval"], "required")
        self.assertEqual(data["sha256"], self.doc["after"]["sha256"])

    def test_real_sound_repair_and_silent_track(self):
        self.doc["target"]["sound"] = "required"
        self.doc["repair"]["weakest"] = "sound"
        for key in ("text", "sound"):
            self.doc["before"]["observations"][key]["passed"] = key == "text"
        self.final = self.root / "tone.mp4"
        self.doc["after"] = self.review(self.final)
        self.assertFalse(self.check()["authorized"])
        self.final = self.root / "zero.mp4"
        self.doc["after"] = self.review(self.final)
        with self.assertRaisesRegex(ValueError, "sound"):
            self.check()

    def test_metadata_changes_are_not_repairs(self):
        self.final = self.root / "retag.mp4"
        self.doc["after"] = self.review(self.final)
        with self.assertRaisesRegex(ValueError, "stream did not change"):
            self.check()

    def test_missing_tampered_and_corrupt_files(self):
        self.final = self.root / "missing.mp4"
        with self.assertRaises(ValueError):
            self.check()
        self.final.write_bytes(b"garbage")
        with self.assertRaisesRegex(ValueError, "digest"):
            self.check()
        self.doc["after"] = self.review(self.final)
        with self.assertRaisesRegex(ValueError, "decode"):
            self.check()

    def test_reject_wrong_brief_or_incomplete_review(self):
        for field, value in [("width", 64), ("duration_s", 2), ("sound", "required")]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.doc["target"][field] = value
                self.check()
            self.setUp()
        after = self.doc["after"]["observations"]
        for field, value in [("at_s", 1), ("passed", False), ("passed", 1), ("note", "textone")]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                after["text"][field] = value
                self.check()
            after["text"] = self.review(self.final)["observations"]["text"]
        del after["claims"]
        with self.assertRaisesRegex(ValueError, "five areas"):
            self.check()
