#!/usr/bin/env python3
"""Validate a skills library against the Agent Skills specification and basic repository integrity.

Version 1.0.0 (2026-12-29). Standard library only; runs on Python 3.9+.

Usage:
  python3 scripts/validate_skills.py [ROOT] [options]

ROOT defaults to the repository that contains this script's parent folder.

Checks (ERROR fails the run, WARN is reported only):
  E-SKILLMD      every folder under skills/ has a SKILL.md
  E-FM-MISSING   SKILL.md starts with YAML frontmatter closed by ---
  E-FM-PARSE     frontmatter parses as a mapping (subset parser, see below)
  E-NAME         name present, 1-64 chars, lowercase letters, digits, single hyphens
  E-NAME-DIR     name equals the folder name
  E-DESC         description present and non-empty
  E-DESC-LEN     description at most 1024 characters
  E-XML          name and description contain no XML tags
  E-COMPAT       compatibility, if present, is 1-500 characters
  E-META         metadata, if present, maps strings to strings
  E-LINK         relative Markdown links resolve to existing files
  E-XREF         paths skills/<name>/SKILL.md and skills/<name>.md name an existing skill
  E-SECRET       no secret-like tokens (keys, tokens, private key blocks)
  E-BRAND        (only with --brand-boundary) a file contains the bare project name;
                 the copyright line of the root LICENSE is allowed
  E-EVAL         (only with --evals) evals/<skill>/cases.yaml is missing, does not parse,
                 names a skill that does not exist, or a case lacks prompt, pass, fail,
                 or with_vs_without_skill (see evals/README.md)
  W-DESC-WHEN    description says when to use the skill (heuristic)
  W-DESC-LONG    description over 500 characters
  W-SIZE-LINES   SKILL.md over 500 lines
  W-SIZE-BYTES   SKILL.md at least 20000 bytes
  W-VERSION      version missing, or not MAJOR.MINOR.PATCH
  W-VERSION-BODY first body "Skill version:" or "Version:" line disagrees with the frontmatter version
  W-LOCALPATH    local machine paths (workspace paths, /home/<user>/, /Users/)
  W-HIDDEN       HTML comments in Markdown
  W-INVISIBLE    invisible Unicode control characters
  W-LEGACY-ID    legacy code IDs used as pointers inside skills

Frontmatter parser: supports the subset used by skill files: top-level "key: value"
pairs, nested maps one or more levels deep, block lists, quoted and plain scalars,
literal and folded block scalars (| and >), and comments. It rejects duplicate keys,
tabs in indentation, and plain scalars containing ": ", which YAML reads as a nested
mapping. Anything outside this subset is reported as E-FM-PARSE rather than guessed.

Baseline:
  --write-baseline FILE   write current findings to FILE and exit 0
  --baseline FILE         findings listed in FILE do not fail the run; new ERROR findings do
  A baseline entry is a hash of (code, path, detail). Line numbers are ignored so that
  unrelated edits above a finding do not make it look new.

Exit codes: 0 no failing errors, 1 failing errors found, 2 usage error.
"""
import argparse
import filecmp
import hashlib
import json
import os
import re
import sys
from urllib.parse import unquote

from skill_catalog import compatibility_names, historical_file, historical_section, searchable_lines

VERSION = "1.2.0"
BT = chr(96)
FENCE = BT * 3

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
XML_TAG_RE = re.compile(r"</?[A-Za-z][^>]*>")
LINK_RE = re.compile(r"!?\[([^\]\n]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
SKILL_PATH_RE = re.compile(r"(?<![A-Za-z0-9_\-])skills/([A-Za-z0-9_\-]+)(?:/SKILL\.md|\.md)(?![A-Za-z0-9_])")
SECRET_RE = re.compile(
    r"(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9]{32,}|AKIA[0-9A-Z]{16}"
    r"|xox[baprs]-[A-Za-z0-9\-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_\-]{35})"
)
LOCALPATH_RE = re.compile(r"(?<![A-Za-z0-9_])(/" + r"workspace/|/home/[a-z_][a-z0-9_\-]*/|/Users/[A-Za-z0-9_.\-]+/)")
INVISIBLE_RE = re.compile("[\u200b\u200c\u200d\u2060\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")
LEGACY_RE = re.compile(r"(?<![A-Za-z0-9\-])((?:FW|MT|SK|WF)(?:-[A-Z0-9]+)*-\d{3}|SK-(?:GROWTH|RESEARCH)-[A-Z\-]+)(?![A-Za-z0-9\-])")
WHEN_RE = re.compile(r"\b(use[sd]?|using|when|whenever|before|after|if)\b|使う|とき|時に|場合", re.I)
BODY_VERSION_RE = re.compile(r"(?:Skill version|^\s*Version)\s*[:：]\s*\**v?(\d+\.\d+\.\d+)", re.M)
TEXT_EXT = (".md", ".txt", ".json", ".yml", ".yaml", ".py", ".sh", ".html", ".csv")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
# Brand boundary (public library): a whole-word, case-sensitive project name that must not
# appear in a brand-agnostic library. Lowercase repository names (aid-prj/...) do not match.
BRAND_RE = re.compile(r"\b" + "A" + "ID" + r"\b")  # built in parts so this file does not match itself
BRAND_NAMES = {"LICENSE", "NOTICE"}
# Files whose purpose is to record former paths; their old paths are history, not references.
XREF_EXEMPT_FILES = {"LEGACY_ID_MAP.csv", "scripts/validate_skills_baseline.json"}


class Finding:
    __slots__ = ("level", "code", "path", "line", "detail")

    def __init__(self, level, code, path, detail, line=0):
        self.level, self.code, self.path, self.detail, self.line = level, code, path, detail, line

    def key(self):
        # Stored as a hash so the baseline file records findings without copying
        # the text of the repository (legacy codes, paths) into a new file.
        raw = "\x1f".join((self.code, self.path, self.detail)).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()[:16]

    def as_dict(self):
        return {"level": self.level, "code": self.code, "path": self.path, "line": self.line, "detail": self.detail}

    def __str__(self):
        loc = f"{self.path}:{self.line}" if self.line else self.path
        return f"{self.level:5} {self.code:14} {loc}: {self.detail}"


class FrontmatterError(Exception):
    pass


def _strip_comment(s):
    out, q, i = [], None, 0
    while i < len(s):
        c = s[i]
        if q:
            out.append(c)
            if q == '"' and c == "\\" and i + 1 < len(s):
                out.append(s[i + 1]); i += 2; continue
            if c == q:
                if q == "'" and i + 1 < len(s) and s[i + 1] == "'":
                    out.append(s[i + 1]); i += 2; continue
                q = None
        else:
            if c in "'\"" and (not out or out[-1] in " :[,-"):
                q = c; out.append(c)
            elif c == "#" and (not out or out[-1] in " \t"):
                break
            else:
                out.append(c)
        i += 1
    return "".join(out).rstrip()


def _scalar(v, lineno):
    v = v.strip()
    if v == "":
        return None
    if v[0] == '"':
        m = re.match(r'^"((?:[^"\\]|\\.)*)"\s*$', v)
        if not m:
            raise FrontmatterError(f"line {lineno}: unterminated or trailing text after double-quoted scalar")
        try:
            return json.loads('"' + m.group(1) + '"')
        except ValueError:
            raise FrontmatterError(f"line {lineno}: bad escape in double-quoted scalar")
    if v[0] == "'":
        m = re.match(r"^'((?:[^']|'')*)'\s*$", v)
        if not m:
            raise FrontmatterError(f"line {lineno}: unterminated or trailing text after single-quoted scalar")
        return m.group(1).replace("''", "'")
    if v[0] in "[{":
        try:
            return json.loads(v)
        except ValueError:
            return v  # flow style beyond JSON: keep as text
    if v in ("null", "~"):
        return None
    if ": " in v or v.endswith(":"):
        raise FrontmatterError(f"line {lineno}: plain scalar contains ': '; quote the value")
    if v[0] in "&*!%@":
        raise FrontmatterError(f"line {lineno}: unsupported YAML indicator {v[0]!r}")
    return v


KEY_RE = re.compile(r"^(\s*)(?:(\"(?:[^\"\\]|\\.)*\")|('(?:[^']|'')*')|([^:\"'#][^:]*?))\s*:(?:\s+(.*))?$")


def parse_frontmatter(text):
    """Return (mapping, body_start_line_index). Raises FrontmatterError."""
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        raise FrontmatterError("file does not start with ---")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() in ("---", "..."):
            end = i
            break
    if end is None:
        raise FrontmatterError("frontmatter is not closed by ---")
    fm = lines[1:end]
    root = {}
    stack = [(-1, root)]
    i = 0
    while i < len(fm):
        raw = fm[i]
        lineno = i + 2
        if raw.strip() == "" or raw.lstrip().startswith("#"):
            i += 1
            continue
        indent_part = raw[: len(raw) - len(raw.lstrip(" \t"))]
        if "\t" in indent_part:
            raise FrontmatterError(f"line {lineno}: tab in indentation")
        indent = len(indent_part)
        line = _strip_comment(raw)
        stripped = line.strip()
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if stripped.startswith("- "):
            if not isinstance(parent, list):
                raise FrontmatterError(f"line {lineno}: list item outside a list")
            parent.append(_scalar(stripped[2:], lineno))
            i += 1
            continue
        m = KEY_RE.match(line)
        if not m:
            raise FrontmatterError(f"line {lineno}: expected 'key: value'")
        key = m.group(4)
        if key is None:
            key = m.group(2)[1:-1] if m.group(2) else m.group(3)[1:-1].replace("''", "'")
        key = key.strip()
        if not isinstance(parent, dict):
            raise FrontmatterError(f"line {lineno}: mapping entry inside a list")
        if key in parent:
            raise FrontmatterError(f"line {lineno}: duplicate key {key!r}")
        val = m.group(5)
        if val is None or val.strip() == "":
            j = i + 1
            while j < len(fm) and (fm[j].strip() == "" or fm[j].lstrip().startswith("#")):
                j += 1
            child = None
            if j < len(fm):
                nxt = fm[j]
                nind = len(nxt) - len(nxt.lstrip(" "))
                if nind > indent or (nind == indent and nxt.strip().startswith("- ")):
                    child = [] if nxt.strip().startswith("- ") else {}
            parent[key] = child
            if child is not None:
                stack.append((indent, child))
            i += 1
            continue
        vs = val.strip()
        if vs in ("|", ">", "|-", ">-", "|+", ">+"):
            block = []
            j = i + 1
            while j < len(fm) and (fm[j].strip() == "" or len(fm[j]) - len(fm[j].lstrip(" ")) > indent):
                block.append(fm[j].strip())
                j += 1
            parent[key] = ("\n" if vs[0] == "|" else " ").join(block).strip()
            i = j
            continue
        parent[key] = _scalar(vs, lineno)
        i += 1
    return root, end + 1


def read_text(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8")


def iter_files(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            yield os.path.join(dp, f)


def rel(root, p):
    return os.path.relpath(p, root).replace(os.sep, "/")


def check_skill(root, skill_dir, findings, opts):
    name_dir = os.path.basename(skill_dir)
    p = os.path.join(skill_dir, "SKILL.md")
    rp = rel(root, p)
    if not os.path.isfile(p):
        findings.append(Finding("ERROR", "E-SKILLMD", rel(root, skill_dir), "folder has no SKILL.md"))
        return
    raw = open(p, "rb").read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        findings.append(Finding("ERROR", "E-FM-PARSE", rp, "file is not valid UTF-8"))
        return
    nlines = len(text.splitlines())
    if nlines > opts.max_lines:
        findings.append(Finding("WARN", "W-SIZE-LINES", rp, f"{nlines} lines (limit {opts.max_lines})"))
    if len(raw) >= opts.max_bytes:
        findings.append(Finding("WARN", "W-SIZE-BYTES", rp, f"{len(raw)} bytes (threshold {opts.max_bytes})"))
    try:
        fm, body_start = parse_frontmatter(text)
    except FrontmatterError as e:
        code = "E-FM-MISSING" if "start with" in str(e) or "not closed" in str(e) else "E-FM-PARSE"
        findings.append(Finding("ERROR", code, rp, str(e)))
        return
    name = fm.get("name")
    if name is None or (isinstance(name, str) and not name.strip()):
        findings.append(Finding("ERROR", "E-NAME", rp, "missing required field 'name'", 1))
    elif not isinstance(name, str):
        findings.append(Finding("ERROR", "E-NAME", rp, f"'name' is not a string: {name!r}", 1))
    else:
        if len(name) > 64 or not NAME_RE.match(name):
            findings.append(Finding("ERROR", "E-NAME", rp, f"invalid name {name!r}", 1))
        if name != name_dir:
            findings.append(Finding("ERROR", "E-NAME-DIR", rp, f"name {name!r} differs from folder {name_dir!r}", 1))
        if XML_TAG_RE.search(name):
            findings.append(Finding("ERROR", "E-XML", rp, "XML tag in name", 1))
    desc = fm.get("description")
    if desc is None or (isinstance(desc, str) and not desc.strip()):
        findings.append(Finding("ERROR", "E-DESC", rp, "missing required field 'description'", 1))
    elif not isinstance(desc, str):
        findings.append(Finding("ERROR", "E-DESC", rp, "description is not a string", 1))
    else:
        if len(desc) > 1024:
            findings.append(Finding("ERROR", "E-DESC-LEN", rp, f"description is {len(desc)} characters (max 1024)", 1))
        elif len(desc) > opts.desc_warn:
            findings.append(Finding("WARN", "W-DESC-LONG", rp, f"description is {len(desc)} characters (review over {opts.desc_warn})", 1))
        if XML_TAG_RE.search(desc):
            findings.append(Finding("ERROR", "E-XML", rp, "XML tag in description", 1))
        if not WHEN_RE.search(desc):
            findings.append(Finding("WARN", "W-DESC-WHEN", rp, "description may not say when to use the skill", 1))
    comp = fm.get("compatibility")
    if "compatibility" in fm and (not isinstance(comp, str) or not (1 <= len(comp) <= 500)):
        findings.append(Finding("ERROR", "E-COMPAT", rp, "compatibility must be a string of 1-500 characters", 1))
    if "metadata" in fm:
        md = fm.get("metadata")
        if not isinstance(md, dict) or any(not isinstance(v, str) for v in md.values()):
            findings.append(Finding("ERROR", "E-META", rp, "metadata must map strings to strings", 1))
    version = fm.get("version")
    if version is None and isinstance(fm.get("metadata"), dict):
        version = fm["metadata"].get("version")
    if version is None:
        findings.append(Finding("WARN", "W-VERSION", rp, "no version field", 1))
    elif not SEMVER_RE.match(str(version)):
        findings.append(Finding("WARN", "W-VERSION", rp, f"version {version!r} is not MAJOR.MINOR.PATCH", 1))
    else:
        body = "\n".join(text.split("\n")[body_start:])
        m = BODY_VERSION_RE.search(body)
        if m and m.group(1) != str(version):
            findings.append(Finding("WARN", "W-VERSION-BODY", rp, f"frontmatter version {version} but body states {m.group(1)}"))


def check_repo_files(root, skills, findings, legacy_ids, brand_boundary=False, aliases=None):
    aliases = aliases or {}
    brand_seen = set()
    for p in iter_files(root):
        rp = rel(root, p)
        if os.path.islink(p):
            findings.append(Finding("WARN", "W-HIDDEN", rp, "symbolic link"))
            continue
        if not p.endswith(TEXT_EXT) and not (brand_boundary and os.path.basename(p) in BRAND_NAMES):
            continue
        if rp in XREF_EXEMPT_FILES:
            continue
        parts = rp.split("/", 2)
        if len(parts) == 3 and parts[0] in ("skills", "evals") and parts[1] in aliases:
            source = os.path.join(root, parts[0], aliases[parts[1]], parts[2])
            if os.path.isfile(source) and filecmp.cmp(p, source, shallow=False):
                continue  # The canonical file gets the full checks.
            findings.append(Finding("ERROR", "E-COMPAT", rp, "compatibility copy differs from its source"))
        try:
            text = read_text(p)
        except UnicodeDecodeError:
            continue
        lines = text.split("\n")
        in_fence = False
        searchable = searchable_lines(lines) if legacy_ids and os.path.basename(p) == "SKILL.md" else set()
        historical = historical_file(rp) or rp == "skills-index.json"
        for n, line in enumerate(lines, 1):
            historical = historical_section(rp, line, historical)
            if p.endswith(".md") and line.lstrip().startswith((FENCE, "~~~")):
                in_fence = not in_fence
                continue
            if p.endswith(".md") and not in_fence:
                for m in LINK_RE.finditer(line):
                    u = m.group(2)
                    if re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*:", u) or u.startswith(("#", "//", "{")):
                        continue
                    tgt = unquote(u.split("#")[0])
                    if not tgt:
                        continue
                    if tgt.startswith("/"):
                        full = os.path.normpath(os.path.join(root, tgt.lstrip("/")))
                    else:
                        full = os.path.normpath(os.path.join(os.path.dirname(p), tgt))
                    if not os.path.exists(full):
                        findings.append(Finding("ERROR", "E-LINK", rp, f"broken relative link {u}", n))
                    elif aliases and not historical:
                        target = rel(root, full).split("/", 2)
                        if len(target) > 1 and target[0] == "skills" and target[1] in aliases:
                            findings.append(Finding("ERROR", "E-XREF", rp, f"use current skill skills/{aliases[target[1]]}", n))
            for m in SKILL_PATH_RE.finditer(line):
                if rp.startswith("tests/"):
                    break  # test sources deliberately name missing skills
                s = m.group(1)
                # A pinned upstream source cites the path in that repository.
                citation = re.search(r"github\.com/([\w.-]+/[\w.-]+), $", line[:m.start()])
                pinned = re.search(r"\bpinned commit [0-9a-f]{40}\b", line[m.end():])
                upstream = citation and citation[1] != "aid-prj/aid-marketing-skills" and pinned
                if (historical or upstream) and s in aliases:
                    s = aliases[s]
                if s not in skills:
                    findings.append(Finding("ERROR", "E-XREF", rp, f"reference to missing skill skills/{s}", n))
            if SECRET_RE.search(line):
                findings.append(Finding("ERROR", "E-SECRET", rp, "secret-like token", n))
            if LOCALPATH_RE.search(line):
                findings.append(Finding("WARN", "W-LOCALPATH", rp, "local machine path", n))
            if p.endswith(".md") and "<!--" in line and not in_fence:
                findings.append(Finding("WARN", "W-HIDDEN", rp, "HTML comment", n))
            probe = line.replace("\ufeff", "") if n == 1 else line
            if INVISIBLE_RE.search(probe):
                findings.append(Finding("WARN", "W-INVISIBLE", rp, "invisible Unicode character", n))
            # The copyright holder named in the root LICENSE stays as written; a copyright
            # holder name is normal in an open-source license.
            license_copyright = rp == "LICENSE" and line.startswith("Copyright ")
            if brand_boundary and not license_copyright and BRAND_RE.search(line):
                # One finding per file (detail has no count), so cleaning some but not
                # all mentions in a known file does not create a new finding, while a
                # file that had none and gains one does.
                if rp not in brand_seen:
                    brand_seen.add(rp)
                    findings.append(Finding("ERROR", "E-BRAND", rp, "bare project name in a brand-agnostic library", n))
            if legacy_ids and rp.startswith("skills/") and n not in searchable:
                for m in LEGACY_RE.finditer(line):
                    findings.append(Finding("WARN", "W-LEGACY-ID", rp, f"legacy id {m.group(1)}", n))


EVAL_CASE_FIELDS = ("prompt", "pass", "fail", "with_vs_without_skill")


def check_evals(root, skills, findings, aliases=None):
    """Check every evals/<skill>/cases.yaml (format in evals/README.md)."""
    eroot = os.path.join(root, "evals")
    if not os.path.isdir(eroot):
        return
    for d in sorted(os.listdir(eroot)):
        if aliases and d in aliases:
            continue
        sd = os.path.join(eroot, d)
        if not os.path.isdir(sd):
            continue
        rp = f"evals/{d}/cases.yaml"
        p = os.path.join(sd, "cases.yaml")
        if d not in skills:
            findings.append(Finding("ERROR", "E-EVAL", f"evals/{d}", "eval folder does not name an existing skill"))
        if not os.path.isfile(p):
            findings.append(Finding("ERROR", "E-EVAL", rp, "eval folder has no cases.yaml"))
            continue
        try:
            text = read_text(p)
        except UnicodeDecodeError:
            findings.append(Finding("ERROR", "E-EVAL", rp, "file is not valid UTF-8"))
            continue
        try:
            data, _ = parse_frontmatter("---\n" + text.replace("\r\n", "\n").rstrip("\n") + "\n---\n")
        except FrontmatterError as e:
            findings.append(Finding("ERROR", "E-EVAL", rp, f"does not parse: {e}"))
            continue
        if data.get("skill") != d:
            findings.append(Finding("ERROR", "E-EVAL", rp, f"'skill' is {data.get('skill')!r}, expected {d!r}", 1))
        cases = data.get("cases")
        if not isinstance(cases, dict) or not cases:
            findings.append(Finding("ERROR", "E-EVAL", rp, "'cases' must be a non-empty mapping of case id to case"))
            continue
        for cid, case in cases.items():
            if not isinstance(case, dict):
                findings.append(Finding("ERROR", "E-EVAL", rp, f"case {cid!r} is not a mapping"))
                continue
            for field in EVAL_CASE_FIELDS:
                v = case.get(field)
                if field in ("pass", "fail"):
                    ok = isinstance(v, list) and len(v) > 0 and all(isinstance(x, str) and x.strip() for x in v)
                else:
                    ok = isinstance(v, str) and bool(v.strip())
                if not ok:
                    findings.append(Finding("ERROR", "E-EVAL", rp, f"case {cid!r} is missing or has an empty {field!r}"))


def run(root, opts):
    findings = []
    sroot = os.path.join(root, "skills")
    skills = set()
    aliases = compatibility_names(root)
    if os.path.isdir(sroot):
        for old, name in aliases.items():
            for folder in (old, name):
                entry = os.path.join(sroot, folder, "SKILL.md")
                if not os.path.isfile(entry) or os.path.islink(entry) or os.path.islink(os.path.dirname(entry)):
                    findings.append(Finding("ERROR", "E-COMPAT", rel(root, entry), "missing or linked skill entry"))
        for d in sorted(os.listdir(sroot)):
            if d in aliases:
                continue
            sd = os.path.join(sroot, d)
            if os.path.isdir(sd):
                skills.add(d)
                check_skill(root, sd, findings, opts)
    elif os.path.isfile(os.path.join(root, "SKILL.md")):
        skills.add(os.path.basename(os.path.abspath(root)))
        check_skill(os.path.dirname(os.path.abspath(root)), os.path.abspath(root), findings, opts)
    else:
        raise LookupError(root)
    check_repo_files(root, skills, findings, opts.legacy_ids, getattr(opts, "brand_boundary", False), aliases)
    if getattr(opts, "evals", False):
        check_evals(root, skills, findings, aliases)
    findings.sort(key=lambda f: (f.level != "ERROR", f.code, f.path, f.line))
    return skills, findings


def load_baseline(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    out = set()
    for e in data.get("findings", []):
        if isinstance(e, str):
            out.add(e)
        else:  # legacy baseline format with plain fields
            raw = "\x1f".join((e["code"], e["path"], e["detail"])).encode("utf-8")
            out.add(hashlib.sha256(raw).hexdigest()[:16])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate a skills library (Agent Skills spec + integrity).")
    ap.add_argument("root", nargs="?", default=None)
    ap.add_argument("--baseline")
    ap.add_argument("--write-baseline")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--warnings-as-errors", action="store_true")
    ap.add_argument("--brand-boundary", action="store_true", help="error on a bare project name (whole word, the project initials) anywhere in the library")
    ap.add_argument("--evals", action="store_true", help="check evals/<skill>/cases.yaml files")
    ap.add_argument("--legacy-ids", action="store_true", help="warn on legacy code IDs used inside skills")
    ap.add_argument("--max-lines", type=int, default=500)
    ap.add_argument("--max-bytes", type=int, default=20000)
    ap.add_argument("--desc-warn", type=int, default=500)
    ap.add_argument("--quiet", action="store_true", help="print only the summary and failing findings")
    ap.add_argument("--version", action="version", version=VERSION)
    opts = ap.parse_args(argv)
    root = opts.root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not os.path.isdir(root):
        print(f"usage error: {root} is not a directory", file=sys.stderr)
        return 2
    try:
        skills, findings = run(root, opts)
    except (OSError, ValueError) as exc:
        print(f"validation error: {exc}", file=sys.stderr)
        return 2
    except LookupError:
        print(f"usage error: {root} has no skills/ folder and is not a skill folder", file=sys.stderr)
        return 2
    if opts.write_baseline:
        data = {
            "validator_version": VERSION,
            "about": "Known findings, one hashed key per finding (code + path + detail). Regenerate with --write-baseline after fixing findings.",
            "findings": sorted({f.key() for f in findings}),
        }
        with open(opts.write_baseline, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write("\n")
        print(f"baseline written: {opts.write_baseline} ({len(findings)} findings)")
        return 0
    base = load_baseline(opts.baseline) if opts.baseline else set()
    new = [f for f in findings if f.key() not in base]
    known = [f for f in findings if f.key() in base]
    failing = [f for f in new if f.level == "ERROR" or opts.warnings_as_errors]
    if opts.json:
        print(json.dumps({"skills": len(skills), "findings": [f.as_dict() for f in findings],
                          "new": [f.as_dict() for f in new], "known": len(known),
                          "failing": len(failing)}, ensure_ascii=False, indent=1))
    else:
        for f in findings:
            if opts.quiet and f not in failing:
                continue
            tag = " [known]" if f.key() in base else ""
            print(str(f) + tag)
        errs = sum(1 for f in findings if f.level == "ERROR")
        warns = len(findings) - errs
        print(f"skills={len(skills)} errors={errs} warnings={warns} known={len(known)} new={len(new)} failing={len(failing)}")
        print("RESULT: " + ("FAIL" if failing else "PASS"))
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
