"""Identify generated compatibility paths without hiding unlisted skill folders."""
import json
from pathlib import Path
import re


def compatibility_names(root):
    """Map old folder names to direct targets. Repositories without an index have no mirrors."""
    index = Path(root) / "skills-index.json"
    if not index.is_file():
        return {}
    data = json.loads(index.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("skills"), list):
        raise ValueError("Invalid skills-index.json format")
    aliases = {}
    names = set()
    for row in data["skills"]:
        if not isinstance(row, dict):
            raise ValueError("Invalid skills-index.json entry")
        name = row.get("name")
        old = row.get("previous_name") or name
        for slug in (name, old):
            if not isinstance(slug, str) or len(slug) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                raise ValueError(f"Invalid skill name in skills-index.json: {slug!r}")
        if name in names or old in aliases:
            raise ValueError(f"Duplicate skill mapping: {old} -> {name}")
        names.add(name)
        if old != name:
            aliases[old] = name
    if names.intersection(aliases):
        raise ValueError("A compatibility path cannot also be an indexed skill")
    return aliases


def compatibility(root) -> set[str]:
    """Only old names from renamed rows. A pre-existing redirect is still indexed."""
    return set(compatibility_names(root))


def historical_file(relative_path):
    return (relative_path == "docs/Marketer_Problem_Spectrum_Chain_Router_v5.md"
            or relative_path.startswith("docs/not_read_by_runs/")
            or Path(relative_path).name in {"HISTORY.md", "CHANGELOG.md"})


def historical_section(relative_path, line, previous):
    if relative_path == "docs/Marketer_Problem_Spectrum_Chain_Router_v6.md" and line.startswith("## "):
        return bool(re.match(r"## 0(?:V[456]|A)?\. What changed from v\d", line))
    return previous


def searchable_lines(lines):
    """Only top-level identifier fields in the opening YAML may carry old codes."""
    if not lines or lines[0].lstrip("\ufeff").strip() != "---":
        return set()
    result = set()
    in_aliases = False
    for n, line in enumerate(lines[1:], 2):
        if line.strip() in {"---", "..."}:
            return result
        field = re.fullmatch(r"(legacy_id|aliases):\s*(.*)", line)
        item = re.fullmatch(r"\s*-\s+(.*)", line) if in_aliases else None
        if field:
            value = field[2]
            in_aliases = field[1] == "aliases" and not value
        elif item:
            value = item[1]
        else:
            in_aliases = False
            continue
        # Keep warnings on prose instructions, including a fake identifier block.
        values = value.strip("[]").split(",")
        if all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", v.strip().strip(chr(34) + chr(39))) for v in values):
            result.add(n)
    return set()
