"""Combined board and manifest regression tests. No external work."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image
from creative_fixture import attach_comparison, check
from test_check_preflight import record
from scripts.check_creative import prepare
from scripts.creative_dispatch import check_forwarded, main, manifest_scope


FIX = Path(__file__).resolve().parents[1] / "skills/dispatch-quality-gate/tests/fixtures"


class CombinedGate(unittest.TestCase):
    def test_only_full_gate_options_forwarded(self):
        check_forwarded(["--offline", "--versions-file", "x", "--packet=y", "--json"])
        for arg in ("--owner-packet", "--own", "--ver", "--help", "-h", "--rece=x",
                    "--su=x", "--sta=dispatch", "--off", "another.yaml", "--",
                    "--creative-record=x", "--creative-images=y"):
            with self.subTest(arg=arg), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    check_forwarded([arg])
                self.assertNotEqual(error.exception.code, 0)

    def make_board(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.data = record()
        self.data.update(frameworks=["F", "G"], pictures={"F": "a.png", "G": "b.png"})
        for i, name in enumerate(self.data["pictures"].values()):
            img = Image.new("RGB", (40, 40), "white")
            img.putpixel((1, 1 + i), (4, 5, 6))
            img.save(self.folder / name)
        self.c = attach_comparison(self.data, self.folder)
        self.p = self.data["preflight"]
        self.c["choice"]["selected"] = ["A", "B"]

    def test_selected_trace_requires_its_own_observed_result(self):
        self.make_board()
        self.p["rounds"][0][0]["trace"]["D"]["ref"] = "B"
        check(self.data, self.folder)
        self.p["rounds"][0][1]["trace"]["D"]["ref"] = "B"
        with self.assertRaises(ValueError):
            check(self.data, self.folder)
        self.c["provisional"] = "G"
        with self.assertRaises(ValueError):
            check(self.data, self.folder)
        self.p.update(selected=None, preferred="B", hold="G")
        check(self.data, self.folder)

    def run_entry(self, manifest, error=None):
        path = self.folder / "record.json"
        path.write_text(json.dumps(self.data), encoding="utf-8")
        args = ["gate", str(path), str(manifest), "--images", str(self.folder),
                "--stage", "show", "--", "--offline"]
        with patch.object(sys, "argv", args), patch("scripts.creative_dispatch.subprocess") as proc:
            run = proc.run
            if error:
                with contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                    main()
                self.assertIn(error, err.getvalue())
                run.assert_not_called()
            else:
                run.return_value.returncode = 0
                self.assertEqual(main(), 0)
                self.assertEqual(run.call_args.args[0][-4:], ["--creative-record", str(path),
                                                              "--creative-images", str(self.folder)])

    def test_scope_is_bound_and_checked_before_forwarding(self):
        self.make_board()
        manifest = FIX / "pass_show_article/aid-run-manifest.yaml"
        self.c.update(manifest=manifest.name, options=self.data.pop("preflight")["rounds"][0],
                      preferred="B")
        with self.assertRaises(ValueError):
            prepare(self.data, self.folder)
        scope = self.c["manifest_scope"] = manifest_scope(manifest)
        self.c["choice"]["receipt"] = prepare(self.data, self.folder)["receipt"]
        self.run_entry(manifest)
        for field in scope:
            old = scope[field]
            scope[field] = old + "2"
            with self.assertRaisesRegex(ValueError, "stale"):
                check(self.data, self.folder, "choose")
            scope[field] = old
        self.run_entry(FIX / "pass_dispatch_brief" / manifest.name, "different run")
        self.c["options"][1]["trace"]["D"]["ref"] = "B"
        with self.assertRaises(ValueError):
            check(self.data, self.folder)
        self.c["provisional"] = "G"
        check(self.data, self.folder)
        self.run_entry(manifest, "unconfirmed")
