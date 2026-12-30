"""First pieces of a new output type, and verification of private skill pins."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SCRIPTS = TESTS.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import aid_dispatch_gate as gate

PENDING = "exemplar pending: this piece will be registered on approval"


class FirstPieceAndPrivatePinsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.run = self.root / "run"
        shutil.copytree(TESTS / "fixtures" / "pass_show_article", self.run)
        self.manifest = self.run / "aid-run-manifest.yaml"
        self.base = self.manifest.read_text(encoding="utf-8")
        self.registry = self.run / "output_type_registry.json"
        self.reg = json.loads(self.registry.read_text(encoding="utf-8"))
        self.entry = next(e for e in self.reg["templates"] if e["template_id"] == "article-v1")
        self.approved = copy.deepcopy(self.entry["exemplars"])
        self.criteria = self.entry["stac"]["id"]
        self.entry["exemplars"] = []
        self.save_registry()
        self.text = self.base
        self.versions = json.loads((TESTS / "fixtures" / "versions.json").read_text(encoding="utf-8"))
        self.versions.pop("project-overlay-skills", None)
        self.vfile = self.root / "versions.json"
        onboarding = self.versions["aid-marketing-skills"]["creative-template-and-example-development"]
        self.add_skill("creative-template-and-example-development", "aid-marketing-skills", onboarding["version"], onboarding["sha256"])
        (self.run / "records" / "reader_test.json").write_text(json.dumps({
            "verdict": "PASS", "readers": "Target readers understood the message and named the next step."
        }), encoding="utf-8")

        # Isolate discovery from any private library beside the real checkout.
        self.install = self.root / "installed" / "skills" / "delegation-and-release-quality-check"
        shutil.copytree(SCRIPTS, self.install / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
        helper = TESTS.parent.parent / "creative-template-and-example-development" / "scripts" / "output_type_registry.py"
        if not helper.is_file():
            helper = SCRIPTS / "output_type_registry.py"
        shutil.copy2(helper, self.install / "scripts" / "output_type_registry.py")

        self.private = self.root / "private-library"
        self.private.mkdir()
        self.skill = self.private / "skills" / "private-voice" / "SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text('---\nname: private-voice\nversion: "1.0.0"\n---\nOriginal private instructions.\n', encoding="utf-8")
        self.private_raw = self.skill.read_bytes()
        self.digest = hashlib.sha256(self.private_raw).hexdigest()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "commit.gpgsign", "false")
        self.git("add", ".")
        self.git("commit", "-qm", "Save private skill")
        self.sha = self.git("rev-parse", "HEAD")
        self.prefix = ""
        self.env = {}

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.private), *args], check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()

    def save_registry(self):
        self.registry.write_text(json.dumps(self.reg), encoding="utf-8")

    def add_skill(self, name, repo, version, digest):
        line = 'skills_loaded:\n  - {name: %s, repository: %s, version: "%s", sha256: "%s"}\n' % (name, repo, version, digest)
        self.text = self.text.replace("skills_loaded:\n", line, 1)

    def first(self, flag="true", reader=True):
        extra = "  template_id: article-v1\n"
        if flag is not None:
            extra += "  first_piece: %s\n" % flag
        if reader:
            extra += "  reader_test:\n    verdict: PASS\n    path: records/reader_test.json\n    criteria_id: %s\n" % self.criteria
        self.text = self.text.replace("  template_id: article-v1\n", extra, 1)

    def use_private(self, pin="current", frozen=True):
        self.approved_template()
        self.add_skill("private-voice", "project-overlay-skills", "1.0.0", self.digest)
        if frozen:
            self.public_sha = "a" * 40
            frozen_data = {self.public_sha: {"aid-marketing-skills": {
                s["name"]: {"version": s["version"], "sha256": s["sha256"]}
                for s in gate.parse_yaml(self.text)["skills_loaded"]
                if s["repository"] == "aid-marketing-skills"}}}
            p = self.root / "frozen.json"
            p.write_text(json.dumps(frozen_data), encoding="utf-8")
            self.env["DISPATCH_GATE_FROZEN_VERSIONS_FILE"] = str(p)
            self.prefix = 'frozen_main_sha:\n  aid-marketing-skills: "%s"\n' % self.public_sha
            if pin == "current":
                self.prefix += '  aid-prj/aid-skills: "%s"\n' % self.sha
            elif pin is not None:
                self.prefix += "  aid-prj/aid-skills: %s\n" % pin

    def approved_template(self):
        self.entry["exemplars"] = copy.deepcopy(self.approved)
        self.save_registry()

    def check(self, stage="show", extra=(), script="aid_dispatch_gate.py"):
        self.manifest.write_text(self.prefix + self.text, encoding="utf-8")
        self.vfile.write_text(json.dumps(self.versions), encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if not k.startswith("DISPATCH_GATE_")}
        env.update(HOME=str(self.home))
        env.update(self.env)
        args = [sys.executable, str(self.install / "scripts" / script), str(self.manifest),
                "--versions-file", str(self.vfile), "--offline"]
        if script == "aid_dispatch_gate.py":
            args += ["--stage", stage, "--json"]
        else:
            args += list(extra)
            extra = ()
        r = subprocess.run(args + list(map(str, extra)), capture_output=True, text=True, env=env)
        if script != "aid_dispatch_gate.py":
            return r
        self.assertTrue(r.stdout, r.stderr)
        return r.returncode, json.loads(r.stdout)[0]

    def errors(self, result):
        return "\n".join(x["message"] for x in result["missing"])

    def assert_pass(self, stage="show", extra=()):
        code, result = self.check(stage, extra)
        self.assertEqual(code, 0, result)
        return result

    def assert_fail(self, message, stage="show", extra=()):
        code, result = self.check(stage, extra)
        self.assertEqual(code, 1, result)
        self.assertIn(message, self.errors(result))
        self.assertNotIn(PENDING, "\n".join(result["warnings"]))
        return result

    def test_reviewed_first_piece_can_be_shown_without_registering_itself(self):
        self.first()
        before = self.registry.read_bytes()
        self.assert_pass("dispatch")
        result = self.assert_pass("show")
        self.assertIn(PENDING, "\n".join(result["warnings"]))
        self.assertEqual(before, self.registry.read_bytes())

    def test_piece_without_first_piece_still_needs_exemplar(self):
        self.first(flag=None)
        self.assert_fail("No approved exemplar")
        self.text = self.text.replace("  template_id: article-v1\n", "  template_id: article-v1\n  first_piece: false\n")
        self.assert_fail("No approved exemplar")
        self.text = self.text.replace("first_piece: false", 'first_piece: "true"')
        self.assert_fail("must be true or false")

    def test_first_piece_requires_passing_reader_test(self):
        self.first()
        original = self.text
        changes = [
            ("    verdict: PASS", "    verdict: FAIL"),
            ("    path: records/reader_test.json", "    path: records/missing.json"),
            ("    criteria_id: " + self.criteria, "    criteria_id: old-criteria"),
        ]
        for old, new in changes:
            with self.subTest(new=new):
                self.text = original.replace(old, new)
                self.assert_fail("First piece")
        self.text = original
        p = self.run / "records" / "reader_test.json"
        p.write_text(json.dumps({"verdict": "FAIL"}), encoding="utf-8")
        self.assert_fail("reader-test record says FAIL")
        p.write_text("", encoding="utf-8")
        self.assert_fail("target-reader test")
        start = original.index("  reader_test:")
        end = original.index("owner_questions:")
        self.text = original[:start] + original[end:]
        self.assert_fail("output_type.reader_test")
        self.assert_pass("dispatch")

    def test_first_piece_requires_independent_passing_review(self):
        self.first()
        original = self.text
        changes = [
            ("  name: independent-reviewer", "  name: writer-seat"),
            ("  verdict: PASS", "  verdict: FAIL"),
            ("  review_file: records/review_independent.md", "  review_file: records/missing.md"),
            ("  review_file: records/review_independent.md", "  review_file: records/review_independent.md\n  is_maker: true"),
        ]
        for old, new in changes:
            with self.subTest(new=new):
                self.assertIn(old, original)
                self.text = original.replace(old, new)
                self.assert_fail("First piece cannot be shown: a passing review")

    def test_first_piece_refused_when_approved_exemplar_exists(self):
        self.first()
        self.approved_template()
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                self.assert_fail("already has an approved exemplar", stage)
        self.text = self.text.replace("  first_piece: true\n", "  first_piece: false\n")
        self.assert_pass()

    def test_first_piece_cannot_use_another_template_or_registry_of_same_type(self):
        self.first()
        other = copy.deepcopy(self.entry)
        other["template_id"] = "article-v2"
        other["exemplars"] = copy.deepcopy(self.approved)
        self.reg["templates"].append(other)
        self.save_registry()
        self.assert_fail("already has an approved exemplar")
        shared = self.root / "shared_registry.json"
        shared.write_text(json.dumps(self.reg), encoding="utf-8")
        self.reg["templates"].pop()
        self.save_registry()
        self.env["DISPATCH_GATE_OUTPUT_REGISTRY"] = str(shared)
        self.assert_fail("already has an approved exemplar")

    def test_historical_reference_does_not_block_first_piece(self):
        self.first()
        old = copy.deepcopy(self.approved[0])
        old["status"] = "locked_exemplar"
        self.entry["exemplars"] = [old]
        self.save_registry()
        self.assert_pass()

    def test_environment_locates_private_clone(self):
        self.use_private()
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.private)
        self.assert_pass()
        # Generate a brief for unfrozen work; the brief and gate use the same private library.
        self.prefix = ""
        public = self.root / "public"
        for item in gate.parse_yaml(self.text)["skills_loaded"]:
            if item["repository"] != "aid-marketing-skills":
                continue
            f = public / "skills" / item["name"] / "SKILL.md"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text('---\nname: %s\nversion: "%s"\n---\nPublic instructions.\n' % (item["name"], item["version"]), encoding="utf-8")
            digest = hashlib.sha256(f.read_bytes()).hexdigest()
            self.versions["aid-marketing-skills"][item["name"]] = {"version": item["version"], "sha256": digest}
            marker = "- {name: %s," % item["name"]
            self.text = "".join(
                line.replace(item["sha256"], digest) if marker in line else line
                for line in self.text.splitlines(keepends=True))
        brief = self.root / "brief.md"
        r = self.check(script="aid_brief_build.py", extra=["-o", brief, "--public-clone", public])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Original private instructions.", brief.read_text(encoding="utf-8"))

    def test_local_config_and_known_paths_locate_private_clone(self):
        self.use_private()
        config = self.install / "local-config.json"
        config.write_text(json.dumps({"private_clone": str(self.private)}), encoding="utf-8")
        self.assert_pass()
        config.unlink()

        candidates = [
            self.install / "private-skills",
            self.root / "aid-skills",
            self.home / "aid-skills",
            self.home / "repos" / "aid-skills",
        ]
        for c in candidates:
            with self.subTest(path=str(c)):
                c.parent.mkdir(parents=True, exist_ok=True)
                c.symlink_to(self.private, target_is_directory=True)
                try:
                    self.assert_pass()
                finally:
                    c.unlink()

    def test_explicit_private_clone_takes_priority(self):
        self.use_private()
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.root / "missing")
        self.assert_pass(extra=["--private-clone", self.private])
        self.assert_fail("could not be verified")

    def test_unverified_private_pins_fail_at_show(self):
        self.use_private()
        self.assert_fail("could not be verified", "show")
        code, result = self.check("dispatch")
        self.assertEqual(code, 1, result)  # frozen content is also unavailable
        self.assertTrue(any("could not be verified" in w for w in result["warnings"]), result)

    def test_unverified_unfrozen_private_pin_warns_only_before_show(self):
        self.use_private(frozen=False)
        self.assert_fail("could not be verified", "show")
        result = self.assert_pass("dispatch")
        self.assertTrue(any("private-voice" in w and "not checked" in w for w in result["warnings"]), result)

    def test_private_current_state_is_required_even_with_frozen_record(self):
        self.use_private()
        p = Path(self.env["DISPATCH_GATE_FROZEN_VERSIONS_FILE"])
        data = json.loads(p.read_text())
        data[self.sha] = {"aid-skills": {"private-voice": {"version": "1.0.0", "sha256": self.digest}}}
        p.write_text(json.dumps(data))
        self.assert_fail("could not be verified")
        self.versions["aid-skills"] = {"private-voice": {"version": "1.0.0", "sha256": self.digest}}
        self.assert_pass()

    def test_private_frozen_pin_must_be_commit_sha(self):
        self.use_private()
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.private)
        original = self.prefix
        for value in ('"versions_main_snapshot.json"', '"main"', "1234567", '""', "null"):
            with self.subTest(value=value):
                self.prefix = original.replace('"%s"\n' % self.sha, value + "\n")
                self.assert_fail("Private frozen pin for")
                _, result = self.check()
                self.assertIn("Write the full 40-character commit ID", self.errors(result))

    def test_frozen_manifest_cannot_omit_private_commit(self):
        self.use_private(pin=None)
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.private)
        self.assert_fail("Frozen manifest has no private commit")

    def test_private_hash_and_unknown_commit_fail(self):
        self.use_private()
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.private)
        original = self.text
        self.text = self.text.replace(self.digest, "0" * 64)
        self.assert_fail("does not match")
        self.text = original
        self.prefix = self.prefix.replace(self.sha, "b" * 40)
        self.assert_fail("Cannot read private skill")

    def test_exported_private_copy_preserves_frozen_commits(self):
        self.use_private()
        exported = self.install / "private-skills"
        current = exported / "skills" / "private-voice" / "SKILL.md"
        current.parent.mkdir(parents=True)
        current.write_bytes(self.private_raw)
        (exported / ".aid_main_sha").write_text(self.sha + "\n", encoding="utf-8")
        self.assert_pass()

        saved = exported / "frozen-snapshots" / self.sha / "skills" / "private-voice" / "SKILL.md"
        saved.parent.mkdir(parents=True)
        saved.write_bytes(self.private_raw)
        current.write_bytes(self.private_raw + b"Same version, later edit.\n")
        (exported / ".aid_main_sha").write_text("c" * 40 + "\n", encoding="utf-8")
        result = self.assert_pass()
        self.assertIn("private-voice", "\n".join(result["warnings"]))
        saved.unlink()
        self.assert_fail("not in project-overlay-skills at frozen commit")


    def test_private_library_overrides_stale_versions_file(self):
        self.use_private()
        self.env["DISPATCH_GATE_PRIVATE_CLONE"] = str(self.private)
        self.versions["aid-skills"] = {"private-voice": {"version": "0.9.0", "sha256": "0" * 64}}
        self.assert_pass()
        self.versions["aid-skills"] = {"private-voice": {"version": "1.0.0", "sha256": self.digest}}
        self.skill.write_bytes(self.private_raw.replace(b'1.0.0', b'1.1.0'))
        self.assert_fail("skill upgraded since freeze")


if __name__ == "__main__":
    unittest.main()
