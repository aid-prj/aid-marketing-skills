"""Exercise real subprocess handoffs with local, synthetic evidence only."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from test_creative_dispatch import CombinedGate as _Fixture, FIX
from scripts.creative_dispatch import manifest_scope
from scripts.check_creative import check, prepare
from scripts.render_reference_board import render

ROOT = Path(__file__).resolve().parents[1]
BRIEF = FIX.parents[1] / "scripts/aid_brief_build.py"
setup = _Fixture.make_board
del _Fixture


class Handoff(unittest.TestCase):
    def setUp(self):
        setup(self)
        self.c.update(options=self.data.pop("preflight")["rounds"][0], preferred="B")
        self.path = self.folder / "record.json"
        self.flags = ["--creative-record", self.path, "--creative-images", self.folder]
        self.offline = ["--offline", "--versions-file", FIX / "versions.json"]

    def bind(self, manifest):
        self.c.update(manifest=manifest.name, manifest_scope=manifest_scope(manifest))
        self.c["choice"]["receipt"] = prepare(self.data, self.folder)["receipt"]
        self.path.write_text(json.dumps(self.data), encoding="utf-8")

    def run_local(self, args, ok=True):
        out = subprocess.run([sys.executable, *args], capture_output=True, text=True, timeout=30)
        self.assertEqual(out.returncode == 0, ok, out.stderr + out.stdout[:200])
        return out.stdout

    def test_brief_is_an_inspection_until_the_board_checks(self):
        manifest = FIX / "pass_dispatch_brief/aid-run-manifest.yaml"
        for name in ("foundation-order-gate", "stac-objective-setting", "pre-flight-skill-discovery",
                     "delegation-contract-enforcer"):
            path = self.folder / "skills" / name / "SKILL.md"
            path.parent.mkdir(parents=True)
            path.write_bytes(b"fixture-skill-content-v2\n")
        cmd = [BRIEF, manifest, "--public-clone", self.folder, *self.offline]
        held = self.run_local(cmd)
        self.assertIn("HOLD", held)
        self.assertNotIn("`DISPATCH_GATE_RECEIPT: PASS`", held)
        self.bind(manifest)
        out = self.run_local(cmd + self.flags)
        for field in ("CREATIVE_CHOICE: CHECKED", "--creative-record", "--creative-images",
                      "`DISPATCH_GATE_RECEIPT: PASS`"):
            self.assertIn(field, out)
        self.path.write_text("{}", encoding="utf-8")
        self.run_local(cmd + self.flags, ok=False)

    def test_combined_show_rechecks_the_actual_record(self):
        manifest = FIX / "pass_show_article/aid-run-manifest.yaml"
        self.bind(manifest)
        cmd = [ROOT / "scripts/creative_dispatch.py", self.path, manifest, "--images", self.folder,
               "--stage", "show", "--", *self.offline]
        self.assertIn("Creative choice checked", self.run_local(cmd))
        (self.folder / "refA.png").unlink()
        self.run_local(cmd, ok=False)
        self.run_local([BRIEF.with_name("aid_dispatch_gate.py"), manifest, "--stage", "show",
                        *self.flags, *self.offline], ok=False)

    def test_verified_text_preview_cannot_be_reused_in_copy(self):
        b = self.c["board"]
        b["decisions"] = ["copy"]
        for card in b["examples"]:
            card["decisions"] = ["copy"]
        for row in self.c["options"]:
            row["trace"] = {"copy": row["trace"]["D"]}
        card = b["examples"][0]
        card.update(picture="excerpt.txt", text_only=True, quote_permitted=True, verbatim=True,
                    excerpt="QX7")
        (self.folder / "excerpt.txt").write_text("XX QX7 ZZ", encoding="utf-8")
        from hashlib import sha256
        card["recheck"].update(passage="QX7", digest=sha256((self.folder / "excerpt.txt").read_bytes()).hexdigest())
        self.c["image"] = "text.png"
        render(b, self.folder / "text.png")
        self.c["choice"]["receipt"] = prepare(self.data, self.folder)["receipt"]
        check(self.data, self.folder)
        self.c["options"][0]["text"] += " QX7"
        with self.assertRaisesRegex(ValueError, "copy a reference"):
            check(self.data, self.folder)
