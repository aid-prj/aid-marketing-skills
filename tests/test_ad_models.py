from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from scripts.ad_access import plan
from scripts.check_ad_delivery import assets


class Models(TestCase):
    def setUp(self):
        self.mj = dict(authenticated=True, photo_generation=True, photo_model="V9",
                       video_generation=True, video_model="V", verified_current=True)
        self.edit = dict(authenticated=True, image_editing=True, text_supported=True,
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

    def test_provider_receipts_require_the_actual_asset(self):
        with TemporaryDirectory() as work:
            base = Path(work)
            self.all["assets"] = {}
            for role, providers in plan(self.all)["eligible"].items():
                provider, model = next(iter(providers.items()))
                file = base / role
                file.write_bytes(role.encode())
                self.all["assets"][role] = [dict(file=role, model=model, provider=provider, job=role,
                    reviewed=True, sha256=sha256(file.read_bytes()).hexdigest(), text_verified=True)]
            self.assertEqual(len(assets(self.all, base)), 3)
            for row, k in [("video", "model"), ("overlay", "text_verified"), ("photo", "sha256")]:
                obj = self.all["assets"][row][0]
                original, obj[k] = obj[k], "bad"
                with self.assertRaises(ValueError):
                    assets(self.all, base)
                obj[k] = original
            (base / "video").unlink()
            with self.assertRaises(ValueError):
                assets(self.all, base)
