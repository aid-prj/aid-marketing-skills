"""Exercise the real local encoder with synthetic test glyphs."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import wave

from PIL import Image, ImageFont

from scripts.render_motion_ad import render


class MotionAd(unittest.TestCase):
    def setUp(self):
        try:
            face = ImageFont.truetype("DejaVuSans.ttf", 22)
        except OSError:
            self.skipTest("Test typeface unavailable")
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.source = self.base / "in.json"
        self.output = self.base / "cut.mp4"
        self.spec = dict(
            width=320, height=400, fps=24, font=face.path, font_rights="fixture",
            tall_asked="fixture: the person asked for a tall cut",
            rights_checked=True, claims_checked=True,
            palette=dict(background="#ffffff", ink="#222222", accent="#002288"),
            references={"r": dict(url="https://example.invalid/1", opened=True,
                                  borrowed="fixture", fit="fixture")},
            evidence={"s": "A", "t": "B"},
            scenes=[dict(seconds=1, title="A", subtitle="B", checked=True, references=["r"], sources=["s", "t"]),
                    dict(seconds=1.25, title="B", checked=True, references=["r"], sources=["t"])],
            sound="sfx")

    def test_a_tall_cut_needs_the_persons_own_request(self):
        del self.spec["tall_asked"]
        with self.assertRaisesRegex(ValueError, "tall"):
            self.run_cut()
        self.assertFalse(self.output.exists())

    def run_cut(self):
        self.source.write_text(json.dumps(self.spec), encoding="utf-8")
        return render(self.source, self.output)

    def test_missing_rights_and_fabricated_claims(self):
        first = self.spec["scenes"][0]
        for target, key, value in [(self.spec, "rights_checked", False),
                                   (self.spec, "font_rights", "unknown"),
                                   (self.spec, "claims_checked", False),
                                   (first, "checked", False),
                                   (first, "sources", []),
                                   (first, "sources", ["missing"]),
                                   (first, "title", "１２%"),
                                   (first, "artwork", "img.png"),
                                   (self.spec, "sound", {"file": "sound.wav"}),
                                   (self.spec["palette"], "ink", "#eeeeee")]:
            with self.subTest(field=key):
                previous = target.get(key)
                target[key] = value
                with self.assertRaises(ValueError):
                    self.run_cut()
                self.assertFalse(self.output.exists())
                if previous is None:
                    del target[key]
                else:
                    target[key] = previous

    def test_cannot_skip_reference_review(self):
        for obj, field, value in [(self.spec, "references", {}),
                                  (self.spec["references"]["r"], "opened", False),
                                  (self.spec["references"]["r"], "borrowed", ""),
                                  (self.spec["references"]["r"], "fit", ""),
                                  (self.spec["references"]["r"], "url", "file:///dev/null"),
                                  (self.spec["scenes"][0], "references", []),
                                  (self.spec["scenes"][1], "references", ["absent"])]:
            with self.subTest(field=field):
                previous = obj[field]
                obj[field] = value
                with self.assertRaises(ValueError):
                    self.run_cut()
                obj[field] = previous
                self.assertFalse(self.output.exists())

    def encoder(self):
        if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
            self.skipTest("Local encoder unavailable")
        if b"libx264" not in subprocess.check_output(["ffmpeg", "-v", "error", "-encoders"]):
            self.skipTest("H.264 encoder unavailable")

    def test_real_decode_and_no_clobber(self):
        self.encoder()
        info = self.run_cut()
        self.assertEqual(info["frames"], 54)
        self.assertTrue(info["audio"])
        self.assertFalse(info["publication_authorized"])
        data = self.output.read_bytes()
        with self.assertRaises(ValueError):
            self.run_cut()
        self.assertEqual(data, self.output.read_bytes())
        frames = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(self.output),
                                          "-vf", "scale=64:80", "-pix_fmt", "gray", "-f", "rawvideo", "-"])
        self.assertEqual(len(frames), 54*64*80)
        self.assertNotEqual(frames[:5120], frames[17*5120:18*5120])
        self.assertNotEqual(frames[17*5120:18*5120], frames[-5120:])
        pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(self.output),
                                       "-vn", "-f", "s16le", "-"])
        self.assertTrue(any(pcm))

    def test_artwork_and_silent_cut(self):
        self.encoder()
        self.spec.update(style="left", sound="silent")
        Image.new("RGB", (180, 150), "#003355").save(self.base/"image.png")
        self.spec["scenes"][0].update(artwork="image.png", artwork_rights="fixture")
        self.assertFalse(self.run_cut()["audio"])

    def test_local_audio(self):
        self.encoder()
        with wave.open(str(self.base/"a.wav"), "wb") as dst:
            dst.setparams((1, 2, 48000, 0, "NONE", ""))
            dst.writeframes(bytes(216000))
        self.spec["sound"] = dict(file="a.wav", rights="fixture")
        self.assertTrue(self.run_cut()["audio"])

    def test_clipping_leaves_no_partial_asset(self):
        self.encoder()
        self.spec["scenes"][-1]["title"] = "M" * 90
        with self.assertRaisesRegex(ValueError, "overflow"):
            self.run_cut()
        self.assertFalse(self.output.exists())

    def test_latin_runs_after_initial_cluster(self):
        from scripts.render_motion_ad import fit
        self.assertEqual(fit("ABC DEF", self.spec["font"], 300, 300, 32, 15, 0)[1], ["ABC DEF"])
