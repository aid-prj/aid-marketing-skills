"""Structure of the eleven story checks and the places that call them."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAMES = """sway-audit narrative-transportation story-war-and-virality story-grammar-checker
villain-audit myth-mirror heider-simmel-self-test storyverse-and-polarization
infocalypse-evidence-check sniff-your-own-story bespoke-persuasion-threat-model""".split()
SECTIONS = ["When it runs", "When it does not run", "Inputs", "What Gottschall argues",
            "Procedure (this library's derivation)", "Output", "Checks", "Failure modes",
            "Handoffs and return"]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def host_map():
    text = read("docs/story-checks.md").split("## Which skills host which checks")[1]
    rows = re.findall(r"^\| `([^`]+)` \| (.+) \|$", text, re.M)
    return {host: re.findall(r"`([^`]+)`", checks) for host, checks in rows}


class StoryCheckStructure(unittest.TestCase):
    def test_each_skill_has_the_required_parts(self):
        for name in NAMES:
            text = read(f"skills/{name}/SKILL.md")
            for section in SECTIONS:
                self.assertIn(f"\n## {section}\n", text, f"{name}: {section}")
            description = re.search(r'^description: "(.*)"$', text, re.M).group(1)
            self.assertRegex(description, r"[ぁ-んァ-ン]", f"{name}: no Japanese trigger")
            self.assertIn("A request to check only gets findings", text, name)

    def test_every_entry_point_lists_all_eleven(self):
        router = read("docs/Marketer_Problem_Spectrum_Chain_Router_v6.md")
        section = router.split("\n### 2.7 ")[1].split("\n## 3. ")[0]
        table = read("docs/story-checks.md").split("## Calls")[1].split("\n## ")[0]
        for name in NAMES:
            self.assertIn(f"`{name}`", section, name)
            self.assertEqual(table.count(f"../skills/{name}/SKILL.md"), 1, name)
        self.assertIn("story-checks.md", read("docs/creative-decisions.md"))
        self.assertIn("story-checks.md", read("docs/preflight-rebuild.md"))

    def test_host_map_and_host_pointers_agree(self):
        hosts = host_map()
        self.assertGreater(len(hosts), 20)
        for host, checks in hosts.items():
            text = read(f"skills/{host}/SKILL.md")
            self.assertTrue(set(checks) <= set(NAMES), host)
            if "\n## Story checks\n" in text:
                block = text.split("\n## Story checks\n")[1]
                self.assertEqual(re.findall(r"^- \[([^\]]+)\]", block, re.M), checks, host)
        for path in (ROOT / "skills").glob("*/SKILL.md"):
            if "\n## Story checks\n" in path.read_text(encoding="utf-8"):
                self.assertIn(path.parent.name, hosts)


if __name__ == "__main__":
    unittest.main()
