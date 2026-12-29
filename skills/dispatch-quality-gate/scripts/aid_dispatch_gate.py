#!/usr/bin/env python3
"""aid_dispatch_gate.py: mechanical check that a piece of work carries its run manifest
and that every required step in it is present, real, and in the right order.

Part of the dispatch-quality-gate skill, version 1.0.0 (2026-12-29).
Standard library only. Python 3.9+.

Usage:
  python3 aid_dispatch_gate.py MANIFEST [MANIFEST ...] --stage dispatch|show [options]

Stages:
  dispatch  Before work starts (delegation brief). Requires: deliverable type and
            public-facing flag, foundation-order-gate result with the four lock files,
            locked STAC objective and scoring criteria, research plan or record,
            skills loaded with versions, reuse-freshness result.
  show      Before the result is shown to the owner or published. Requires everything
            in dispatch, plus: research actually done, drafts listed, a non-maker
            reviewer with a passing verdict, live-surface evidence for visuals and
            profile items, and a score ledger row.

Options:
  --root DIR              Base for relative paths (default: the manifest's folder).
  --versions-file FILE    JSON {"repo-name": {"skill": "1.2.3"}} used instead of the network
                          or a clone (for tests and offline runs).
  --private-clone DIR     Local clone of the private skill repository (default name project-overlay-skills).
  --public-repo NAME      Public skill repository name (default aid-marketing-skills).
  --private-repo NAME     Private skill repository name (default project-overlay-skills).
  --public-raw URL        Raw base URL of the public repository main branch.
  --offline               Do not use the network; public versions are then checked against
                          --versions-file only, otherwise skipped with a warning.
  --json                  Print a JSON result instead of text.

Exit codes: 0 PASS (warnings allowed), 1 FAIL (something required is missing or wrong),
2 usage or manifest unreadable.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

VERSION = "1.0.0"
JST = dt.timezone(dt.timedelta(hours=9))

# ---------------------------------------------------------------- YAML subset

class YamlError(Exception):
    pass


def _strip_comment(s):
    out, q = [], None
    for i, ch in enumerate(s):
        if q:
            out.append(ch)
            if ch == q:
                q = None
        elif ch in ("'", '"'):
            q = ch
            out.append(ch)
        elif ch == "#" and (i == 0 or s[i - 1] in " \t"):
            break
        else:
            out.append(ch)
    return "".join(out).rstrip()


def _split_flow(s):
    parts, depth, q, cur = [], 0, None, []
    for ch in s:
        if q:
            cur.append(ch)
            if ch == q:
                q = None
            continue
        if ch in ("'", '"'):
            q = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if cur or parts:
        parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


def _scalar(v):
    v = v.strip()
    if v == "":
        return None
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ("'", '"'):
        inner = v[1:-1]
        return inner.replace("''", "'") if v[0] == "'" else inner.replace('\\"', '"')
    if v.startswith("[") and v.endswith("]"):
        return [_scalar(p) for p in _split_flow(v[1:-1])]
    if v.startswith("{") and v.endswith("}"):
        d = {}
        for p in _split_flow(v[1:-1]):
            if ":" not in p:
                raise YamlError("bad inline mapping item: " + p)
            k, val = p.split(":", 1)
            d[_scalar(k)] = _scalar(val)
        return d
    low = v.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    if low in ("null", "~"):
        return None
    return v


def _key_split(s):
    q = None
    for i, ch in enumerate(s):
        if q:
            if ch == q:
                q = None
        elif ch in ("'", '"') and i == 0:
            q = ch
        elif ch == ":" and (i + 1 == len(s) or s[i + 1] in " \t"):
            return s[:i].strip().strip("'\"'"), s[i + 1:].strip()
    return None


def parse_yaml(text):
    lines = []
    for n, raw in enumerate(text.splitlines(), 1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise YamlError("tab in indentation on line %d" % n)
        s = _strip_comment(raw)
        if not s.strip() or s.strip() == "---":
            continue
        lines.append((n, len(s) - len(s.lstrip(" ")), s.strip()))
    if not lines:
        return {}
    value, idx = _parse_block(lines, 0, lines[0][1])
    if idx != len(lines):
        raise YamlError("unexpected content on line %d" % lines[idx][0])
    return value


def _parse_block(lines, i, indent):
    if lines[i][2].startswith("- ") or lines[i][2] == "-":
        return _parse_list(lines, i, indent)
    return _parse_map(lines, i, indent)


def _parse_list(lines, i, indent):
    out = []
    while i < len(lines) and lines[i][1] == indent and (lines[i][2].startswith("- ") or lines[i][2] == "-"):
        n, _, s = lines[i]
        item = s[1:].strip()
        i += 1
        if item == "":
            if i < len(lines) and lines[i][1] > indent:
                v, i = _parse_block(lines, i, lines[i][1])
                out.append(v)
            else:
                out.append(None)
            continue
        kv = None if item.startswith(("{", "[")) else _key_split(item)
        if kv is None:
            out.append(_scalar(item))
            continue
        # list item that starts a mapping: collect this key and following deeper lines
        sub = [(n, indent + 2, item)]
        while i < len(lines) and lines[i][1] > indent:
            sub.append(lines[i])
            i += 1
        v, j = _parse_map(sub, 0, indent + 2)
        if j != len(sub):
            raise YamlError("unexpected content on line %d" % sub[j][0])
        out.append(v)
    return out, i


def _parse_map(lines, i, indent):
    out = {}
    while i < len(lines) and lines[i][1] == indent:
        n, _, s = lines[i]
        if s.startswith("- "):
            break
        kv = _key_split(s)
        if kv is None:
            raise YamlError("expected 'key: value' on line %d" % n)
        k, v = kv
        if k in out:
            raise YamlError("duplicate key '%s' on line %d" % (k, n))
        i += 1
        if v in ("|", ">", "|-", ">-"):
            block = []
            while i < len(lines) and lines[i][1] > indent:
                block.append(lines[i][2])
                i += 1
            out[k] = ("\n" if v.startswith("|") else " ").join(block)
        elif v == "":
            if i < len(lines) and (lines[i][1] > indent or (lines[i][1] == indent and lines[i][2].startswith("- "))):
                out[k], i = _parse_block(lines, i, lines[i][1])
            else:
                out[k] = None
        else:
            out[k] = _scalar(v)
    return out, i

# ---------------------------------------------------------------- time helpers

TS_RE = re.compile(
    r"(20\d\d)-(\d\d)-(\d\d)(?:[T ]\s*(\d\d):(\d\d)(?::(\d\d))?)?\s*(Z|[+-]\d\d:?\d\d)?"
)


def parse_ts(value):
    """Return (datetime, has_time) or None."""
    if value is None:
        return None
    if isinstance(value, dt.datetime):
        return (value, True)
    m = TS_RE.search(str(value))
    if not m:
        return None
    y, mo, d, hh, mm, ss, tz = m.groups()
    try:
        if hh is None:
            return (dt.datetime(int(y), int(mo), int(d), tzinfo=JST), False)
        zone = JST
        if tz == "Z":
            zone = dt.timezone.utc
        elif tz:
            tz = tz.replace(":", "")
            sign = 1 if tz[0] == "+" else -1
            zone = dt.timezone(sign * dt.timedelta(hours=int(tz[1:3]), minutes=int(tz[3:5])))
        return (dt.datetime(int(y), int(mo), int(d), int(hh), int(mm), int(ss or 0), tzinfo=zone), True)
    except ValueError:
        return None


def mtime_of(path):
    return dt.datetime.fromtimestamp(os.path.getmtime(path), JST)


def strictly_before(a, b):
    """a and b are (datetime, has_time). True only if a is provably earlier than b."""
    (ta, ha), (tb, hb) = a, b
    if ha and hb:
        return ta < tb
    da, db = ta.astimezone(JST).date(), tb.astimezone(JST).date()
    return da < db

# ---------------------------------------------------------------- rules

TYPES = {
    "profile_visual": {"visual_or_profile": True},
    "visual": {"visual_or_profile": True},
    "profile_text": {"visual_or_profile": True},
    "social_post": {"visual_or_profile": False},
    "article": {"visual_or_profile": False},
    "brief": {"visual_or_profile": False},
    "internal_research": {"visual_or_profile": False},
    "skill_change": {"visual_or_profile": False},
}

# Allowed N/A reasons per field. A reason is allowed for a type only if the type is listed,
# or the list contains "*".
NA_ALLOWED = {
    "foundation": {
        "not_reader_facing": {"internal_research", "skill_change"},
    },
    "stac_objective": {
        "not_a_creative_output": {"internal_research", "skill_change"},
    },
    "scoring_criteria": {
        "not_a_creative_output": {"internal_research", "skill_change"},
        "criteria_inside_stac_record": set(TYPES),
    },
    "research": {
        "research_is_the_deliverable": {"internal_research"},
    },
    "reuse_freshness": {
        "nothing_from_the_past_reused": set(TYPES),
    },
    "reviewer": {
        "not_shown_to_owner_or_public": set(TYPES),
    },
    "live_surface": {
        "not_a_visual_or_profile_item": {t for t, v in TYPES.items() if not v["visual_or_profile"]},
        "internal_only_not_for_a_platform": {"visual"},
            },
    "score_ledger": {
        "brief_not_scored": {"brief"},
        "internal_research_not_scored": {"internal_research"},
        "skill_change_not_scored": {"skill_change"},
    },
}

FIELD_LABEL = {
    "deliverable": "deliverable type and public-facing flag",
    "foundation": "foundation-order-gate result",
    "stac_objective": "locked STAC objective",
    "scoring_criteria": "scoring criteria",
    "research": "research step",
    "skills_loaded": "skills loaded with versions",
    "reuse_freshness": "reuse-freshness check",
    "reviewer": "non-maker reviewer",
    "live_surface": "live-surface verification",
    "score_ledger": "score ledger row",
    "drafts": "draft files",
}

LAYERS = [
    ("strategy", "Strategy"),
    ("canonical_quadrant", "Canonical Quadrant"),
    ("brand_holotype", "Brand Holotype Model"),
    ("perception_flow", "Perception Flow Model"),
]

VERSION_RE = re.compile(r"^v?(\d+\.\d+\.\d+)$")


def norm_version(v):
    if v is None:
        return None
    m = VERSION_RE.match(str(v).strip().strip('"'))
    return m.group(1) if m else None


def skill_version_from_text(text):
    m = re.search(r"^version:\s*[\"']?v?(\d+\.\d+\.\d+)", text, re.M)
    if m:
        return m.group(1)
    m = re.search(r"Skill version:\s*\**v?(\d+\.\d+\.\d+)", text)
    if m:
        return m.group(1)
    head = "\n".join(text.splitlines()[:20])
    m = re.search(r"^\s*[-*]?\s*\**Version:?\**\s*[:：]?\s*\**v?(\d+\.\d+\.\d+)", head, re.M)
    if m:
        return m.group(1)
    m = re.search(r"^#\s.*\bv(\d+\.\d+\.\d+)", head, re.M)
    return m.group(1) if m else None


def lock_status_from_text(text):
    """Read the lock status stated in a foundation record. Returns locked / partial / unlocked / unknown."""
    head = "\n".join(text.splitlines()[:40])
    m = re.search(r"^\s*[-*]?\s*\**Status\**:?\**\s*[:：]?\s*(.+)$", head, re.M | re.I)
    line = m.group(1) if m else ""
    up = line.upper()
    if not line:
        if re.search(r"\bLOCKED\b", head):
            return "locked", "(no Status line; LOCKED found near the top)"
        return "unknown", "(no Status line found)"
    if "PARTIAL" in up or "NOT FILLED" in up or "NOT LOCKED" in up or "UNLOCKED" in up or "HOLD" in up or "DRAFT" in up:
        return "partial" if "PARTIAL" in up else "unlocked", line.strip()
    if "LOCKED" in up:
        if re.search(r"NOT FILLED|未確認", head) and "PERCEPTION" in head.upper():
            return "partial", line.strip()
        return "locked", line.strip()
    return "unknown", line.strip()

# ---------------------------------------------------------------- gate

class Report:
    def __init__(self, manifest):
        self.manifest = manifest
        self.missing = []   # (field, message)
        self.warnings = []

    def fail(self, field, msg):
        self.missing.append((field, msg))

    def warn(self, msg):
        self.warnings.append(msg)


def is_na(value):
    if isinstance(value, str) and value.strip().upper() in ("N/A", "NA"):
        return True
    if isinstance(value, dict) and (value.get("na") is True or str(value.get("status", "")).strip().upper() in ("N/A", "NA")):
        return True
    return False


def na_reason(value, parent, field):
    if isinstance(value, dict) and value.get("na_reason"):
        return str(value.get("na_reason")).strip()
    if isinstance(parent, dict) and parent.get(field + "_na_reason"):
        return str(parent.get(field + "_na_reason")).strip()
    return None


class Gate:
    def __init__(self, opts):
        self.o = opts
        self.version_cache = {}

    # ---- paths
    def resolve(self, p, root):
        if p is None:
            return None
        p = str(p).strip()
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(root, p))

    def exists(self, p, root):
        r = self.resolve(p, root)
        return r is not None and os.path.exists(r)

    # ---- versions
    def main_version(self, repo, skill):
        key = (repo, skill)
        if key in self.version_cache:
            return self.version_cache[key]
        res = self._main_version(repo, skill)
        self.version_cache[key] = res
        return res

    def _main_version(self, repo, skill):
        vf = self.o.versions_file
        if vf:
            with open(vf, encoding="utf-8") as f:
                data = json.load(f)
            data = {(k.split("/", 1)[1] if "/" in k else k): v for k, v in data.items()}
            table = data.get(repo)
            if table is None:
                return ("skip", "repository %s not in versions file" % repo)
            if skill not in table:
                return ("missing", None)
            return ("ok", norm_version(table[skill]) or table[skill])
        if repo == self.o.private_repo:
            if self.o.private_clone:
                p = os.path.join(self.o.private_clone, "skills", skill, "SKILL.md")
                if not os.path.isfile(p):
                    return ("missing", None)
                with open(p, encoding="utf-8") as f:
                    return ("ok", skill_version_from_text(f.read()))
            return ("skip", "no local clone of the private repository %s was given" % repo)
        if self.o.offline:
            return ("skip", "offline mode and no versions file")
        url = self.o.public_raw.rstrip("/") + "/skills/%s/SKILL.md" % skill
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return ("ok", skill_version_from_text(r.read().decode("utf-8")))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ("missing", None)
            return ("skip", "could not read %s (HTTP %s)" % (url, e.code))
        except Exception as e:  # network down
            return ("skip", "could not reach %s (%s)" % (url, e.__class__.__name__))

    # ---- N/A handling
    def check_na(self, rep, field, value, manifest, dtype):
        if not is_na(value):
            return False
        reason = na_reason(value, manifest, field)
        allowed = NA_ALLOWED.get(field, {})
        if not reason:
            rep.fail(field, "%s is marked N/A without a reason. N/A needs a reason code from the allowed list for this deliverable type." % FIELD_LABEL[field])
            return True
        if reason not in allowed:
            rep.fail(field, "%s is marked N/A with reason '%s', which is not an allowed reason. Allowed here: %s." % (
                FIELD_LABEL[field], reason, ", ".join(sorted(allowed)) or "none"))
            return True
        if dtype not in allowed[reason]:
            rep.fail(field, "%s is marked N/A with reason '%s', which is not allowed for deliverable type '%s'." % (FIELD_LABEL[field], reason, dtype))
            return True
        if field == "reviewer" and (manifest.get("deliverable", {}) or {}).get("public_facing") is True:
            rep.fail(field, "non-maker reviewer is marked N/A, but the deliverable is public-facing.")
        if field == "reviewer" and (manifest.get("deliverable", {}) or {}).get("shown_to_owner") is True:
            rep.fail(field, "non-maker reviewer is marked N/A, but the deliverable is shown to the owner.")
        return True

    # ---- main
    def run(self, manifest_path, stage):
        rep = Report(manifest_path)
        try:
            with open(manifest_path, encoding="utf-8") as f:
                m = parse_yaml(f.read())
        except (OSError, YamlError) as e:
            rep.fail("manifest", "The manifest cannot be read: %s" % e)
            return rep, None
        if not isinstance(m, dict):
            rep.fail("manifest", "The manifest is not a mapping of fields.")
            return rep, None
        root = self.o.root or os.path.dirname(os.path.abspath(manifest_path))

        # deliverable
        d = m.get("deliverable")
        dtype = None
        if not isinstance(d, dict):
            rep.fail("deliverable", "The deliverable block is missing (type, public_facing, maker).")
            d = {}
        dtype = d.get("type")
        if dtype not in TYPES:
            rep.fail("deliverable", "Deliverable type is missing or unknown (%r). Use one of: %s." % (dtype, ", ".join(TYPES)))
            dtype = None
        if not isinstance(d.get("public_facing"), bool):
            rep.fail("deliverable", "The public_facing flag (true or false) is missing.")
        maker = d.get("maker")
        if stage == "show" and not maker:
            rep.fail("deliverable", "The maker is not named, so the gate cannot tell whether the reviewer is someone other than the maker.")

        # foundation
        fnd = m.get("foundation")
        if fnd is None:
            rep.fail("foundation", "No foundation-order-gate result is recorded.")
        elif not self.check_na(rep, "foundation", fnd, m, dtype):
            if not isinstance(fnd, dict):
                rep.fail("foundation", "The foundation block is not a mapping.")
            else:
                res = str(fnd.get("result", "")).strip().upper().replace(" ", "_")
                if not res:
                    rep.fail("foundation", "The foundation-order-gate result is missing.")
                elif res.startswith("HOLD") or not res.startswith("GO"):
                    rep.fail("foundation", "The foundation-order-gate result is '%s', not GO. Work cannot start or be shown on a held foundation." % fnd.get("result"))
                layers = fnd.get("layers") if isinstance(fnd.get("layers"), dict) else fnd
                for key, label in LAYERS:
                    L = layers.get(key) if isinstance(layers, dict) else None
                    if not isinstance(L, dict) or not L.get("path"):
                        rep.fail("foundation", "The %s lock file path is missing." % label)
                        continue
                    p = self.resolve(L["path"], root)
                    if not os.path.isfile(p):
                        rep.fail("foundation", "The %s lock file does not exist: %s" % (label, L["path"]))
                        continue
                    with open(p, encoding="utf-8", errors="replace") as fh:
                        actual, line = lock_status_from_text(fh.read())
                    claimed = str(L.get("lock_status", "")).strip().lower()
                    if not claimed:
                        rep.fail("foundation", "The %s lock status is not recorded." % label)
                    if actual != "locked":
                        rep.fail("foundation", "The %s is not locked. Its record says: %s" % (label, line[:160]))
                    elif claimed and claimed != "locked":
                        rep.fail("foundation", "The manifest records the %s as '%s', not locked." % (label, claimed))

        # drafts
        drafts = m.get("drafts") or []
        if isinstance(drafts, dict):
            drafts = [drafts]
        draft_times = []
        for item in drafts if isinstance(drafts, list) else []:
            if isinstance(item, str):
                item = {"path": item}
            p = self.resolve(item.get("path"), root)
            if not p or not os.path.isfile(p):
                rep.fail("drafts", "A listed draft file does not exist: %s" % item.get("path"))
                continue
            t = parse_ts(item.get("created_at"))
            if t is None:
                t = (mtime_of(p), True)
                rep.warn("Draft %s has no created_at; its file time %s was used." % (item.get("path"), t[0].strftime("%Y-%m-%d %H:%M")))
            draft_times.append((t, item.get("path")))
        if stage == "show" and not drafts and dtype not in ("brief",):
            rep.fail("drafts", "No draft or output files are listed, so the gate cannot check that the objective was locked before drafting.")

        # STAC objective
        stac = m.get("stac_objective")
        stac_locked = None
        if stac is None:
            rep.fail("stac_objective", "No STAC objective record is named.")
        elif not self.check_na(rep, "stac_objective", stac, m, dtype):
            if isinstance(stac, str):
                stac = {"path": stac}
            p = self.resolve(stac.get("path"), root)
            if not stac.get("path") or not os.path.isfile(p):
                rep.fail("stac_objective", "The STAC objective file is missing or does not exist: %s" % stac.get("path"))
            else:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    stext = fh.read()
                if not re.search(r"\bSTAC\b", stext):
                    rep.fail("stac_objective", "The file named as the STAC objective does not mention STAC: %s" % stac.get("path"))
                if re.search(r"\bHOLD\b", "\n".join(stext.splitlines()[:15])) and not re.search(r"locked", "\n".join(stext.splitlines()[:15]), re.I):
                    rep.fail("stac_objective", "The STAC objective record is on HOLD, not locked.")
            lt = parse_ts(stac.get("locked_at"))
            if lt is None:
                rep.fail("stac_objective", "The STAC objective has no locked_at timestamp with a date (and a time when drafts exist).")
            else:
                stac_locked = lt
                if stac.get("path") and os.path.isfile(p):
                    fmt = mtime_of(p)
                    if fmt < lt[0] - dt.timedelta(minutes=1) and lt[1]:
                        rep.warn("The STAC locked_at %s is later than the file's own time %s." % (stac.get("locked_at"), fmt.strftime("%Y-%m-%d %H:%M")))
                for t, dp in draft_times:
                    if not strictly_before(lt, t):
                        rep.fail("stac_objective", "The STAC objective lock (%s) is not provably earlier than draft %s (%s). Record both times with hours and minutes." % (
                            stac.get("locked_at"), dp, t[0].strftime("%Y-%m-%d %H:%M")))

        # scoring criteria
        sc = m.get("scoring_criteria")
        if sc is None:
            rep.fail("scoring_criteria", "No scoring criteria file is named.")
        elif not self.check_na(rep, "scoring_criteria", sc, m, dtype):
            if isinstance(sc, str):
                sc = {"path": sc}
            p = self.resolve(sc.get("path"), root)
            if not sc.get("path") or not os.path.isfile(p):
                rep.fail("scoring_criteria", "The scoring criteria file is missing or does not exist: %s" % sc.get("path"))
            lt = parse_ts(sc.get("locked_at")) or stac_locked
            if lt is None and draft_times:
                rep.fail("scoring_criteria", "The scoring criteria have no lock time, so the gate cannot check they were locked before drafting.")
            elif lt is not None:
                for t, dp in draft_times:
                    if not strictly_before(lt, t):
                        rep.fail("scoring_criteria", "The scoring criteria lock is not provably earlier than draft %s." % dp)

        # research
        rs = m.get("research")
        if rs is None:
            rep.fail("research", "No research step is recorded (research-skills-before-iterating-output: sources consulted, date).")
        elif not self.check_na(rep, "research", rs, m, dtype):
            if not isinstance(rs, dict):
                rep.fail("research", "The research block is not a mapping.")
            else:
                status = str(rs.get("status", "")).strip().lower()
                sources = rs.get("sources") or rs.get("planned_sources") or []
                if isinstance(sources, str):
                    sources = [sources]
                if stage == "dispatch":
                    if status not in ("planned", "done"):
                        rep.fail("research", "The research step has no status (planned or done).")
                    if not sources:
                        rep.fail("research", "The research plan lists no sources to consult.")
                    if status == "done" and not rs.get("date"):
                        rep.fail("research", "The research record has no date.")
                else:
                    if status != "done":
                        rep.fail("research", "The research step is not recorded as done (status: %s)." % (status or "missing"))
                    if not sources:
                        rep.fail("research", "The research record lists no sources consulted.")
                    if not rs.get("date"):
                        rep.fail("research", "The research record has no date.")
                    rt = parse_ts(rs.get("date"))
                    for t, dp in draft_times:
                        if rt and not strictly_before(rt, t) and rt[0].astimezone(JST).date() > t[0].astimezone(JST).date():
                            rep.fail("research", "The research date %s is after draft %s." % (rs.get("date"), dp))

        # skills loaded
        sk = m.get("skills_loaded")
        if not sk:
            rep.fail("skills_loaded", "No loaded skills are listed.")
        else:
            if isinstance(sk, dict):
                sk = [sk]
            names = set()
            for s in sk:
                if isinstance(s, str):
                    s = {"name": s}
                name = s.get("name")
                repo = s.get("repository") or s.get("repo")
                if isinstance(repo, str) and "/" in repo:
                    repo = repo.split("/", 1)[1]
                ver = norm_version(s.get("version"))
                names.add(name)
                if not name:
                    rep.fail("skills_loaded", "A skills_loaded entry has no name.")
                    continue
                if not ver:
                    rep.fail("skills_loaded", "Skill %s has no version in MAJOR.MINOR.PATCH form." % name)
                if repo not in (self.o.public_repo, self.o.private_repo):
                    rep.fail("skills_loaded", "Skill %s does not name its repository (%s or %s); its version cannot be checked against main." % (name, self.o.public_repo, self.o.private_repo))
                    continue
                state, mainv = self.main_version(repo, name)
                if state == "missing":
                    rep.fail("skills_loaded", "Skill %s is not on main of %s." % (name, repo))
                elif state == "skip":
                    rep.warn("Version of %s (%s) not checked against main: %s." % (name, repo, mainv))
                elif ver and mainv and ver != mainv:
                    rep.fail("skills_loaded", "Skill %s is recorded as v%s, but main of %s has v%s. Load the latest version." % (name, ver, repo, mainv))
                elif mainv is None:
                    rep.warn("Skill %s on main of %s states no version; cannot compare." % (name, repo))
            for req in ("foundation-order-gate", "stac-objective-setting"):
                if req not in names and not is_na(m.get("foundation" if req == "foundation-order-gate" else "stac_objective")):
                    rep.fail("skills_loaded", "The required skill %s is not in the list of loaded skills." % req)

        # reuse freshness
        rf = m.get("reuse_freshness")
        if rf is None:
            rep.fail("reuse_freshness", "No reuse-freshness check result is recorded.")
        elif not self.check_na(rep, "reuse_freshness", rf, m, dtype):
            res = rf.get("result") if isinstance(rf, dict) else rf
            r = str(res or "").strip().lower()
            if not r:
                rep.fail("reuse_freshness", "The reuse-freshness result is empty.")
            elif not r.startswith("fresh") and r not in ("revalidated", "current"):
                rep.fail("reuse_freshness", "The reuse-freshness result is '%s', not Fresh. Stale or held items must be revalidated first." % res)

        if stage == "show":
            # reviewer
            rv = m.get("reviewer")
            if rv is None:
                rep.fail("reviewer", "No non-maker reviewer is recorded.")
            elif not self.check_na(rep, "reviewer", rv, m, dtype):
                if isinstance(rv, str):
                    rv = {"name": rv}
                name = str(rv.get("name") or "").strip()
                verdict = str(rv.get("verdict") or "").strip()
                if not name:
                    rep.fail("reviewer", "The reviewer has no name.")
                if maker and name and name.lower() == str(maker).strip().lower():
                    rep.fail("reviewer", "The reviewer '%s' is the maker. The final check must be done by someone else." % name)
                if rv.get("is_maker") is True:
                    rep.fail("reviewer", "The reviewer is marked as the maker.")
                if not verdict:
                    rep.fail("reviewer", "The reviewer verdict is missing.")
                elif not verdict.upper().startswith("PASS"):
                    rep.fail("reviewer", "The reviewer verdict is '%s', not PASS." % verdict)

            # live surface
            ls = m.get("live_surface")
            needs_live = dtype is not None and TYPES[dtype]["visual_or_profile"]
            if ls is None:
                if needs_live:
                    rep.fail("live_surface", "No live-surface verification is recorded for this visual or profile item.")
            elif self.check_na(rep, "live_surface", ls, m, dtype):
                pass
            else:
                items = ls.get("items") if isinstance(ls, dict) else ls
                if isinstance(items, dict):
                    items = [items]
                if not items:
                    if needs_live:
                        rep.fail("live_surface", "The live-surface block lists no platform checks.")
                for it in items or []:
                    plat = it.get("platform", "?")
                    src = str(it.get("evidence_source", "")).strip().lower()
                    if src != "live_platform_page":
                        rep.fail("live_surface", "%s: evidence_source is '%s', not live_platform_page. Mocks and crops made from the upload file do not show what the platform displays." % (plat, src or "missing"))
                    for k, label in (("desktop_screenshot", "desktop"), ("mobile_screenshot", "mobile")):
                        sp = it.get(k)
                        if not sp or not self.exists(sp, root):
                            rep.fail("live_surface", "%s: the %s screenshot of the real platform page is missing (%s)." % (plat, label, sp or "no path"))
                        elif re.search(r"mock|crop|preview|simulat", os.path.basename(str(sp)), re.I):
                            rep.fail("live_surface", "%s: the %s image '%s' looks like a mock, crop or preview, not a screenshot of the live page." % (plat, label, sp))
                    area = it.get("measured_visible_area")
                    if not isinstance(area, dict) or not area.get("desktop") or not area.get("mobile"):
                        rep.fail("live_surface", "%s: the measured visible area (desktop and mobile) is missing." % plat)
                    else:
                        for k in ("desktop", "mobile"):
                            if not re.search(r"\d+\s*[x×]\s*\d+", str(area.get(k))):
                                rep.fail("live_surface", "%s: the measured %s visible area '%s' has no width x height in pixels." % (plat, k, area.get(k)))
                    if it.get("content_inside_visible_area") is not True:
                        rep.fail("live_surface", "%s: it is not confirmed that all important content sits inside the measured visible area." % plat)

            # ledger
            lg = m.get("score_ledger")
            if lg is None:
                rep.fail("score_ledger", "No score ledger row is referenced.")
            elif not self.check_na(rep, "score_ledger", lg, m, dtype):
                if isinstance(lg, str):
                    lg = {"path": lg}
                p = self.resolve(lg.get("path"), root)
                if not lg.get("path") or not os.path.isfile(p):
                    rep.fail("score_ledger", "The score ledger file does not exist: %s" % lg.get("path"))
                else:
                    row = lg.get("row_ref")
                    if not row:
                        rep.fail("score_ledger", "The ledger row reference (row_ref) is missing.")
                    else:
                        with open(p, encoding="utf-8", errors="replace") as fh:
                            if str(row) not in fh.read():
                                rep.fail("score_ledger", "The ledger has no row matching '%s'." % row)
        return rep, m


def format_text(path, stage, rep):
    ok = not rep.missing
    out = ["%s: %s (stage: %s)" % ("PASS" if ok else "FAIL", path, stage)]
    if not ok:
        out.append("Missing or wrong (%d):" % len(rep.missing))
        for i, (field, msg) in enumerate(rep.missing, 1):
            out.append("  %d. [%s] %s" % (i, FIELD_LABEL.get(field, field), msg))
    for w in rep.warnings:
        out.append("  warning: " + w)
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check an AID run manifest before dispatch or before showing.")
    ap.add_argument("manifests", nargs="+")
    ap.add_argument("--stage", choices=["dispatch", "show"], required=True)
    ap.add_argument("--root")
    ap.add_argument("--versions-file")
    ap.add_argument("--private-clone")
    ap.add_argument("--public-repo", default="aid-marketing-skills")
    ap.add_argument("--private-repo", default="project-overlay-skills")
    ap.add_argument("--public-raw", default="https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--version", action="version", version=VERSION)
    a = ap.parse_args(argv)
    gate = Gate(a)
    results, worst = [], 0
    for mp in a.manifests:
        if not os.path.isfile(mp):
            print("ERROR: manifest not found: %s" % mp, file=sys.stderr)
            worst = 2
            continue
        rep, _ = gate.run(mp, a.stage)
        code = 1 if rep.missing else 0
        worst = max(worst, code)
        results.append({"manifest": mp, "stage": a.stage, "result": "FAIL" if code else "PASS",
                        "missing": [{"field": f, "message": msg} for f, msg in rep.missing],
                        "warnings": rep.warnings})
        if not a.json:
            print(format_text(mp, a.stage, rep))
    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return worst


if __name__ == "__main__":
    sys.exit(main())
