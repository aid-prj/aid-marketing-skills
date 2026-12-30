"""Frozen builds: verify the saved commit, then check live main for new versions."""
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


class FrozenMainTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.run = root / "run"
        shutil.copytree(TESTS / "fixtures" / "pass_show_article", self.run)
        self.manifest = self.run / "aid-run-manifest.yaml"
        self.base = self.manifest.read_text(encoding="utf-8")
        self.repo = root / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "commit.gpgsign", "false")
        skills = gate.parse_yaml(self.base)["skills_loaded"]
        self.versions = {s["name"]: s["version"] for s in skills}
        self.base_original = self.base
        for name, version in self.versions.items():
            self.write_skill(name, version, "Original text.")
        self.frozen = self.commit()
        lines = []
        # Replace each fixture hash with the hash of its own synthetic skill.
        for line in self.base.splitlines():
            for name in self.versions:
                if "name: " + name + "," in line:
                    old = next(s["sha256"] for s in skills if s["name"] == name)
                    line = line.replace(old, self.digest(name))
            lines.append(line)
        self.base = "\n".join(lines) + "\n"

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()

    def write_skill(self, name, version, text):
        p = self.repo / "skills" / name / "SKILL.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('---\nname: %s\nversion: "%s"\n---\n%s\n' % (name, version, text), encoding="utf-8")

    def digest(self, name):
        return hashlib.sha256((self.repo / "skills" / name / "SKILL.md").read_bytes()).hexdigest()

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "Save synthetic skills")
        return self.git("rev-parse", "HEAD")

    def freeze(self, field="frozen_main_sha"):
        return '%s: "%s"\n' % (field, self.frozen)

    def check(self, prefix="", stage="show", extra=None, body=None):
        self.manifest.write_text(prefix + (self.base if body is None else body), encoding="utf-8")
        args = [sys.executable, str(SCRIPTS / "aid_dispatch_gate.py"), str(self.manifest),
                "--stage", stage, "--json"]
        if extra is None:
            args += ["--public-clone", str(self.repo), "--offline"]
        else:
            args += extra
        env = dict(os.environ)
        env.pop("DISPATCH_GATE_FROZEN_VERSIONS_FILE", None)
        env.pop("DISPATCH_GATE_FAILURE_LOG", None)
        r = subprocess.run(args, capture_output=True, text=True, env=env)
        self.assertTrue(r.stdout, r.stderr)
        return r.returncode, json.loads(r.stdout)[0]

    def errors(self, result):
        return "\n".join(x["message"] for x in result["missing"])

    def test_matching_frozen_hash_passes(self):
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                code, result = self.check(self.freeze(), stage)
                self.assertEqual(code, 0, result)
                self.assertEqual(result["warnings"], [])

    def test_frozen_hash_mismatch_fails(self):
        m = gate.parse_yaml(self.base)
        old = m["skills_loaded"][0]["sha256"]
        code, result = self.check(self.freeze(), body=self.base.replace(old, "0" * 64))
        self.assertEqual(code, 1)
        self.assertIn("does not match aid-marketing-skills at frozen commit", self.errors(result))
        # Matching live main must not excuse a mismatch at the frozen commit.
        name = "creative-brief-prerequisite-check"
        self.write_skill(name, self.versions[name], "Later text.")
        self.commit()
        code, result = self.check(self.freeze(), body=self.base.replace(old, self.digest(name)))
        self.assertEqual(code, 1)
        self.assertIn("frozen commit", self.errors(result))

    def test_same_version_drift_warns_and_passes(self):
        name = "creative-brief-prerequisite-check"
        old = self.digest(name)
        self.write_skill(name, self.versions[name], "Small edit without a new version.")
        self.commit()
        code, result = self.check(
            'frozen_main_sha:\n  aid-prj/aid-marketing-skills: "%s"\n  locked_at: "2026-12-29 10:30 JST"\n' % self.frozen)
        self.assertEqual(code, 0, result)
        warning = "\n".join(result["warnings"])
        for text in ("WARNING", name, old, self.digest(name), self.frozen):
            self.assertIn(text, warning)

        alias = ('frozen_main_shas:\n  aid_marketing_skills: "%s"\n'
                 '  frozen_at: "2026-12-29 10:30 JST"\n' % self.frozen)
        code, result = self.check(alias)
        self.assertEqual(code, 0, result)
        self.assertTrue(result["warnings"])

        brief = Path(self.tmp.name) / "brief.md"
        r = subprocess.run([sys.executable, str(SCRIPTS / "aid_brief_build.py"), str(self.manifest),
                            "--public-clone", str(self.repo), "--offline", "-o", str(brief)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Original text.", brief.read_text(encoding="utf-8"))
        self.assertNotIn("Small edit without a new version.", brief.read_text(encoding="utf-8"))

    def test_newer_live_version_fails(self):
        name = "creative-brief-prerequisite-check"
        self.write_skill(name, "1.10.0", "New version.")
        self.commit()
        code, result = self.check(self.freeze())
        self.assertEqual(code, 1)
        self.assertIn("skill upgraded since freeze, re-run under the new version", self.errors(result))

    def test_no_frozen_sha_keeps_live_behavior(self):
        code, result = self.check()
        self.assertEqual(code, 0, result)
        name = "creative-brief-prerequisite-check"
        self.write_skill(name, self.versions[name], "Changed on main.")
        self.commit()
        code, result = self.check()
        self.assertEqual(code, 1)
        self.assertIn("does not match main of aid-marketing-skills", self.errors(result))

    def test_unknown_invalid_or_missing_frozen_data_fails(self):
        for prefix in ('frozen_main_sha: "main"\n', 'frozen_main_sha: "0000000"\n',
                       "frozen_main_sha:\n", 'frozen_main_sha:\n  unknown-repo: "1234567"\n'):
            with self.subTest(prefix=prefix):
                code, result = self.check(prefix)
                self.assertEqual(code, 1, result)
        code, result = self.check(self.freeze() + 'frozen_main_shas: "1234567"\n')
        self.assertEqual(code, 1)
        self.assertIn("different commits", self.errors(result))

    def test_private_snapshot_and_private_upgrade(self):
        name = "example-voice-overlay"
        private = Path(self.tmp.name) / "private"
        shutil.copytree(self.repo, private)
        raw = b'---\nname: example-voice-overlay\nversion: "1.0.0"\n---\nPrivate example.\n'
        p = private / "skills" / name / "SKILL.md"
        p.parent.mkdir(parents=True)
        p.write_bytes(raw)
        digest = hashlib.sha256(raw).hexdigest()
        private_sha = "abcdef1234567890"
        snapshot = Path(self.tmp.name) / "frozen.json"
        snapshot.write_text(json.dumps({private_sha: {"project-overlay-skills": {
            name: {"version": "1.0.0", "sha256": digest}}}}), encoding="utf-8")
        body = self.base.replace(
            "skills_loaded:\n",
            'skills_loaded:\n  - {name: %s, repository: project-overlay-skills, version: "1.0.0", sha256: "%s"}\n'
            % (name, digest), 1)
        prefix = ('frozen_main_sha:\n  aid-marketing-skills: "%s"\n'
                  '  aid-prj/aid-skills: "%s"\n' % (self.frozen, private_sha))
        extra = ["--public-clone", str(self.repo), "--private-clone", str(private),
                 "--frozen-versions-file", str(snapshot), "--offline"]
        code, result = self.check(prefix, extra=extra, body=body)
        self.assertEqual(code, 0, result)

        p.write_bytes(raw + b"Changed.\n")
        code, result = self.check(prefix, extra=extra, body=body)
        self.assertEqual(code, 0, result)
        self.assertIn(name, "\n".join(result["warnings"]))

        p.write_bytes(raw.replace(b'1.0.0', b'1.0.1'))
        code, result = self.check(prefix, extra=extra, body=body)
        self.assertEqual(code, 1, result)
        self.assertIn("skill upgraded since freeze", self.errors(result))

        code, result = self.check(prefix, extra=extra, body=body.replace(digest, "1" * 64))
        self.assertEqual(code, 1, result)
        self.assertIn("frozen commit", self.errors(result))

    def test_live_downgrade_or_removal_still_fails(self):
        name = "creative-brief-prerequisite-check"
        self.write_skill(name, "0.1.0", "Older version.")
        code, result = self.check(self.freeze())
        self.assertEqual(code, 1)
        self.assertIn("Load the latest version", self.errors(result))
        (self.repo / "skills" / name / "SKILL.md").unlink()
        code, result = self.check(self.freeze())
        self.assertEqual(code, 1)
        self.assertIn("is not on main", self.errors(result))


if __name__ == "__main__":
    unittest.main()
