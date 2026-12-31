from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless

from PIL import Image

from scripts.ad_access import plan
from scripts.check_ad_delivery import assets


ffmpeg = skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Requires local FFmpeg tools")


class Models(TestCase):
    def setUp(self):
        self.mj = dict(authenticated=True, private_output=True, photo_generation=True, photo_model="V9",
                       video_generation=True, video_model="V", verified_current=True)
        self.edit = dict(authenticated=True, private_output=True, image_editing=True, text_supported=True,
                         selection_basis="S", model="I")
        self.all = dict(photo=True, overlay=True, video=True,
                        connections=dict(midjourney=self.mj, overlay=self.edit))

    def test_group_missing_access_and_never_spend(self):
        result = plan(dict(self.all, connections={}))
        self.assertTrue(result["ask_to_connect"])
        self.assertEqual(len(result["connect"]), 2)
        self.assertFalse(result["spend"] or result["authorized"] or result["publish"])
        self.assertFalse(plan(dict(photo=False, overlay=False, video=False))["ask_to_connect"])

    def test_each_eligible_video_tool_suffices(self):
        for provider in ("midjourney", "muse"):
            spec = dict(photo=False, overlay=False, video=True, connections={provider: self.mj})
            self.assertFalse(plan(spec)["connect"])
            self.assertEqual(plan(spec)["eligible"]["video"], {provider: "V"})
        spec["connections"]["midjourney"] = dict(self.mj, private_output=False)
        self.assertEqual(plan(spec)["eligible"]["video"], {"muse": "V"})
        self.assertFalse(plan(spec)["privacy_blocked"])
        self.assertTrue(plan(dict(self.all, connections=dict(other=self.mj)))["connect"])

    def test_model_and_right_capability(self):
        self.assertFalse(plan(self.all)["ask_to_connect"])
        for k, val in [("photo_model", "V8"), ("authenticated", False),
                       ("verified_current", False), ("video_model", "V9"),
                       ("video_generation", False), ("photo_generation", False)]:
            con = dict(self.all["connections"], midjourney=dict(self.mj, **{k: val}))
            self.assertTrue(plan(dict(self.all, connections=con))["ask_to_connect"])
        self.edit["text_supported"] = False
        self.assertTrue(plan(self.all)["ask_to_connect"])

    def test_public_or_unknown_visibility(self):
        self.assertFalse(plan(self.all)["privacy_blocked"])
        for provider in self.all["connections"].values():
            for permission in (None, False):
                if permission is None:
                    provider.pop("private_output")
                else:
                    provider["private_output"] = permission
                info = plan(self.all)
                self.assertTrue(info["privacy_blocked"])
                self.assertFalse(info["ask_to_connect"])
                with self.assertRaisesRegex(ValueError, "private output"):
                    assets(self.all, Path("."))
            provider["private_output"] = True

    @staticmethod
    def movie(path, frames):
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        "testsrc2=s=48x64:r=8:d=1", "-frames:v", str(frames), "-c:v", "mpeg4",
                        str(path)], check=True, timeout=15)

    def test_still_inputs_distinct_and_not_research_pictures(self):
        with TemporaryDirectory() as work:
            root = Path(work)
            a, b = root / "a.png", root / "b.png"
            Image.new("RGB", (36, 48), "gray").save(a)
            first = dict(provider="midjourney", model="V9", file=a.name, job="1", reviewed=True,
                         sha256=sha256(a.read_bytes()).hexdigest())
            spec = dict(self.all, video=False, overlay=False, assets={"photo": [first]})
            self.assertEqual(assets(spec, root), {"1": "photo"})
            with self.assertRaisesRegex(ValueError, "research"):
                assets(spec, root, {first["sha256"]})
            Image.new("RGB", (36, 48), "gray").save(b, compress_level=0)
            other = dict(first, file=b.name, job="2", sha256=sha256(b.read_bytes()).hexdigest())
            spec["assets"]["photo"].append(other)
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                assets(spec, root)
            b.write_bytes(b"garbage")
            other["sha256"] = sha256(b.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "decode"):
                assets(spec, root)

    @ffmpeg
    def test_reject_one_frame_or_invalid_movie(self):
        with TemporaryDirectory() as work:
            base = Path(work)
            file = base / "one.mp4"
            self.movie(file, 1)
            row = dict(file=file.name, model="V", provider="midjourney", job="video",
                       reviewed=True, sha256=sha256(file.read_bytes()).hexdigest())
            spec = dict(self.all, photo=False, overlay=False, assets={"video": [row]})
            with self.assertRaisesRegex(ValueError, "multiple frames"):
                assets(spec, base)
            file.write_bytes(b"garbage")
            row["sha256"] = sha256(file.read_bytes()).hexdigest()
            with self.assertRaisesRegex(ValueError, "decode"):
                assets(spec, base)

    @ffmpeg
    def test_provider_receipts_require_the_actual_asset(self):
        with TemporaryDirectory() as work:
            base = Path(work)
            self.all["assets"] = {}
            for role, providers in plan(self.all)["eligible"].items():
                provider, model = next(iter(providers.items()))
                file = base / (role + (".mp4" if role == "video" else ".png"))
                if role == "video":
                    self.movie(file, 8)
                else:
                    Image.new("RGB", (48, 64), "white" if role == "photo" else "black").save(file)
                self.all["assets"][role] = [dict(file=file.name, model=model, provider=provider, job=role,
                    reviewed=True, sha256=sha256(file.read_bytes()).hexdigest(), text_verified=True)]
            self.assertEqual(len(assets(self.all, base)), 3)
            for row, k in [("video", "model"), ("overlay", "text_verified"), ("photo", "sha256")]:
                obj = self.all["assets"][row][0]
                original, obj[k] = obj[k], "bad"
                with self.assertRaises(ValueError):
                    assets(self.all, base)
                obj[k] = original
            (base / "video.mp4").unlink()
            with self.assertRaises(ValueError):
                assets(self.all, base)
