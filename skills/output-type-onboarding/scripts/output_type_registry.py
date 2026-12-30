#!/usr/bin/env python3
"""Output-type onboarding registry, v1.0.0. Standard library only.

Registers a new output type, records its first approved exemplar, and promotes a
later piece that scores higher on the same locked STAC criteria.
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path

VERSION = "1.0.0"
JST = dt.timezone(dt.timedelta(hours=9))
CURRENT = "approved_exemplar"
TS = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2})(?::(\d{2}))?)?(?:\s*(Z|UTC|JST|[+-]\d{2}:?\d{2}))?$")


def when(value):
    if not isinstance(value, str):
        return None
    m = TS.match(value.strip())
    if not m:
        return None
    day, hm, sec, zone = m.groups()
    tz = JST
    if zone in ("Z", "UTC"):
        tz = dt.timezone.utc
    elif zone and zone != "JST":
        sign = -1 if zone[0] == "-" else 1
        z = zone[1:].replace(":", "")
        tz = dt.timezone(sign * dt.timedelta(hours=int(z[:2]), minutes=int(z[2:])))
    try:
        return dt.datetime.fromisoformat(day + "T" + (hm or "00:00") + ":" + (sec or "00")).replace(tzinfo=tz)
    except ValueError:
        return None


def filled(v):
    return isinstance(v, str) and bool(v.strip()) and not (v.strip().startswith("<") and v.strip().endswith(">"))


def resolve(base, p):
    p = Path(str(p))
    return p if p.is_absolute() else Path(base) / p


def file_ok(base, p):
    if not filled(p):
        return False
    f = resolve(base, p)
    return f.is_file() and f.stat().st_size > 0


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("templates"), list):
        raise ValueError("registry must be a JSON object with a templates list")
    return data


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".registry-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, str(path))
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def preparation_errors(entry, base):
    """Everything that must exist before the first piece of a type is drafted."""
    errs = []
    if not isinstance(entry, dict):
        return ["registry entry is not an object"]
    name = entry.get("template_id") or "(unnamed template)"
    def err(msg):
        errs.append("%s: %s" % (name, msg))

    if not filled(entry.get("template_id")):
        err("template_id is missing")
    if entry.get("status") != "active":
        err("template status is %r, not active" % entry.get("status"))
    if not filled(entry.get("output_type")):
        err("output_type is missing")
    gt = entry.get("gate_types")
    if not isinstance(gt, list) or not gt or not all(filled(x) for x in gt):
        err("gate_types must list the deliverable types this template serves")
    if not file_ok(base, entry.get("template_path")):
        err("registered template file is missing or empty")

    stac = entry.get("stac") if isinstance(entry.get("stac"), dict) else {}
    lock = when(stac.get("locked_at"))
    dims = stac.get("dimensions")
    if stac.get("status") != "locked" or lock is None:
        err("STAC objective and scoring criteria are not locked with a locked_at time")
    if not filled(stac.get("id")):
        err("locked STAC criteria id is missing")
    if not isinstance(dims, list) or not dims or not all(filled(x) for x in dims) or len(set(dims)) != len(dims):
        err("locked STAC criteria must name unique scoring dimensions")
    if not file_ok(base, stac.get("path")):
        err("locked STAC criteria file is missing or empty")
    else:
        text = resolve(base, stac["path"]).read_text(encoding="utf-8", errors="replace")
        if "STAC" not in text:
            err("locked criteria file does not contain a STAC record")
        if stac.get("sha256") != digest(resolve(base, stac["path"])):
            err("locked STAC criteria changed or their sha256 was not recorded")

    research = entry.get("research") if isinstance(entry.get("research"), dict) else {}
    rd = when(research.get("date"))
    sources = research.get("sources")
    if rd is None:
        err("best-practice research has no valid date")
    if not isinstance(sources, list) or not sources or not all(filled(x) for x in sources):
        err("best-practice research lists no sources")
    if rd and lock and rd.date() > lock.astimezone(rd.tzinfo).date():
        err("best-practice research is dated after the STAC lock")

    zones = entry.get("safe_zones") if isinstance(entry.get("safe_zones"), dict) else {}
    for surface in ("desktop", "mobile"):
        z = zones.get(surface) if isinstance(zones.get(surface), dict) else {}
        if z.get("measurement_status") != "measured":
            err("%s safe zone is not measured on the live platform" % surface)
            continue
        if z.get("evidence_source") != "live_platform_page":
            err("%s safe zone was not measured on a live platform page" % surface)
        if not filled(z.get("live_url")) or not re.match(r"^https?://", z.get("live_url", "")):
            err("%s safe zone has no live platform URL" % surface)
        area = str(z.get("visible_area_px") or "")
        am = re.search(r"(\d+(?:\.\d+)?)\s*[xX×]\s*(\d+(?:\.\d+)?)", area)
        if not am or float(am.group(1)) <= 0 or float(am.group(2)) <= 0:
            err("%s safe zone has no measured visible area" % surface)
        measured = when(z.get("measured_at"))
        if measured is None:
            err("%s safe zone has no measurement date" % surface)
        elif lock and measured > lock:
            err("%s safe zone was measured after the STAC lock" % surface)
    if entry.get("open_conflicts"):
        err("open conflicts remain; resolve creative conflicts with a reader test and a non-maker check")
    return errs


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def exemplar_errors(entry, ex, base):
    errs = []
    if not isinstance(ex, dict):
        return ["exemplar is not an object"]
    label = "exemplar %s" % (ex.get("id") or "(unnamed)")
    def err(msg):
        errs.append("%s: %s" % (label, msg))
    stac = entry.get("stac") if isinstance(entry.get("stac"), dict) else {}
    if not filled(ex.get("id")):
        err("id is missing")
    if not file_ok(base, ex.get("path")):
        err("exemplar file is missing or empty")
    elif ex.get("sha256") != digest(resolve(base, ex["path"])):
        err("exemplar file changed after review or its sha256 was not recorded")
    created = when(ex.get("created_at"))
    lock = when(stac.get("locked_at"))
    if created is None or lock is None or not lock < created:
        err("STAC criteria were not locked before this piece was created")
    maker = str(ex.get("maker") or "").strip().casefold()
    if not maker:
        err("maker is missing")

    reader = ex.get("reader_test") if isinstance(ex.get("reader_test"), dict) else {}
    if reader.get("verdict") != "PASS" or not file_ok(base, reader.get("path")):
        err("passing target-reader test record is missing")
    if reader.get("criteria_id") != stac.get("id") or not filled(reader.get("criteria_id")):
        err("reader test did not use the locked STAC criteria")

    review = ex.get("non_maker_review") if isinstance(ex.get("non_maker_review"), dict) else {}
    reviewer = str(review.get("reviewer") or "").strip().casefold()
    if review.get("verdict") != "PASS" or not file_ok(base, review.get("path")):
        err("passing non-maker review is missing")
    if not reviewer or reviewer == maker:
        err("reviewer is missing or is the maker")
    if review.get("criteria_id") != stac.get("id") or not filled(review.get("criteria_id")):
        err("non-maker review did not use the locked STAC criteria")

    dims = stac.get("dimensions") if isinstance(stac.get("dimensions"), list) else []
    scores = ex.get("scores") if isinstance(ex.get("scores"), dict) else {}
    evidence = ex.get("evidence") if isinstance(ex.get("evidence"), dict) else {}
    if not dims or set(scores) != set(dims) or not all(number(scores.get(d)) for d in dims):
        err("scores must cover exactly the locked STAC dimensions")
    if not dims or not all(filled(evidence.get(d)) for d in dims):
        err("every dimension score needs cited reader evidence")
    return errs


def current_exemplars(entry):
    xs = entry.get("exemplars")
    if not isinstance(xs, list):
        return []
    return [x for x in xs if isinstance(x, dict) and x.get("status") == CURRENT]


def check_registry(registry_path, dtype=None, name=None, template_id=None, allow_first_piece=False):
    """Return (errors, entry). allow_first_piece is only for dispatching the first piece."""
    try:
        data = load(registry_path)
    except (OSError, ValueError) as e:
        return ["output-type registry cannot be read (%s): %s" % (registry_path, e)], None
    base = Path(registry_path).resolve().parent
    entries = [e for e in data["templates"] if isinstance(e, dict)]
    if template_id:
        matches = [e for e in entries if e.get("template_id") == template_id]
    else:
        key = name or dtype
        matches = [e for e in entries if e.get("output_type") == key]
        if not name and not matches:
            matches = [e for e in entries if isinstance(e.get("gate_types"), list) and dtype in e["gate_types"]]
    target = template_id or name or dtype
    if not matches:
        return ["No registered template for output type %r. Complete creative-template-and-example-development before shipping this type." % target], None
    if len(matches) > 1 and template_id:
        return ["Duplicate template_id %r in the output-type registry." % template_id], None
    if len(matches) > 1:
        # A broad deliverable type may contain several specific output types.
        return ["Several templates match %r; name the exact output_type and template_id." % target], None

    entry = matches[0]
    errs = []
    if name and entry.get("output_type") != name:
        errs.append("Template %r serves output type %r, not %r." % (entry.get("template_id"), entry.get("output_type"), name))
    gt = entry.get("gate_types")
    if dtype and isinstance(gt, list) and dtype not in gt:
        errs.append("Template %r does not serve deliverable type %r." % (entry.get("template_id"), dtype))
    errs.extend(preparation_errors(entry, base))
    current = current_exemplars(entry)
    if allow_first_piece and not current:
        return errs, entry
    if not current:
        errs.append("No approved exemplar for output type %r. Complete creative-template-and-example-development: the first piece must pass a target-reader test and a non-maker review." % (name or entry.get("output_type") or dtype))
    elif len(current) > 1:
        errs.append("More than one current approved exemplar for %r." % (name or dtype))
    else:
        errs.extend(exemplar_errors(entry, current[0], base))
    return errs, entry


def register(registry_path, entry):
    path = Path(registry_path)
    data = load(path) if path.exists() else {"registry_version": "1.1.0", "templates": []}
    base = path.resolve().parent
    if not isinstance(entry, dict):
        raise ValueError("entry must be an object")
    for e in data["templates"]:
        if isinstance(e, dict) and (e.get("template_id") == entry.get("template_id") or (entry.get("output_type") and e.get("output_type") == entry.get("output_type"))):
            raise ValueError("template or output type is already registered")
    entry = dict(entry)
    stac = dict(entry.get("stac") or {})
    if file_ok(base, stac.get("path")) and "sha256" not in stac:
        stac["sha256"] = digest(resolve(base, stac["path"]))
    entry["stac"] = stac
    if current_exemplars(entry):
        raise ValueError("register the template first, then add the reviewed first piece with the exemplar command")
    errs = preparation_errors(entry, base)
    if errs:
        raise ValueError("; ".join(errs))
    entry.setdefault("exemplars", [])
    data["templates"].append(entry)
    save(path, data)
    return "registered"


def onboard_existing(registry_path, entry):
    """Replace an incomplete legacy entry with its completed onboarding record."""
    path = Path(registry_path)
    data = load(path)
    idx = [i for i, e in enumerate(data["templates"]) if isinstance(e, dict) and e.get("template_id") == entry.get("template_id")]
    if len(idx) != 1:
        raise ValueError("expected exactly one existing template to complete")
    old = data["templates"][idx[0]]
    if not check_entry_complete(old, path.resolve().parent):
        raise ValueError("existing entry is already fully onboarded; use the exemplar command for later pieces")
    for i, e in enumerate(data["templates"]):
        if i != idx[0] and isinstance(e, dict) and e.get("output_type") and e.get("output_type") == entry.get("output_type"):
            raise ValueError("output type is already registered under another template")
    entry = dict(entry)
    base = path.resolve().parent
    stac = dict(entry.get("stac") or {})
    if file_ok(base, stac.get("path")) and "sha256" not in stac:
        stac["sha256"] = digest(resolve(base, stac["path"]))
    entry["stac"] = stac
    if current_exemplars(entry):
        raise ValueError("add the reviewed first piece with the exemplar command")
    errs = preparation_errors(entry, base)
    if errs:
        raise ValueError("; ".join(errs))
    entry.setdefault("exemplars", old.get("exemplars", []))
    data["templates"][idx[0]] = entry
    save(path, data)
    return "completed"


def check_entry_complete(entry, base):
    return preparation_errors(entry, base)


def consider(registry_path, template_id, candidate):
    path = Path(registry_path)
    data = load(path)
    base = path.resolve().parent
    matches = [e for e in data["templates"] if isinstance(e, dict) and e.get("template_id") == template_id]
    if len(matches) != 1:
        raise ValueError("expected exactly one registered template %r" % template_id)
    entry = matches[0]
    errs = preparation_errors(entry, base)
    if errs:
        raise ValueError("; ".join(errs))
    if not isinstance(candidate, dict):
        raise ValueError("candidate must be an object")
    cand = dict(candidate)
    if file_ok(base, cand.get("path")) and "sha256" not in cand:
        cand["sha256"] = digest(resolve(base, cand["path"]))
    errs = exemplar_errors(entry, cand, base)
    if errs:
        raise ValueError("; ".join(errs))
    xs = entry.setdefault("exemplars", [])
    if not isinstance(xs, list):
        raise ValueError("exemplars must be a list")
    if any(isinstance(x, dict) and x.get("id") == cand.get("id") for x in xs):
        raise ValueError("exemplar id already exists")
    current = current_exemplars(entry)
    if len(current) > 1:
        raise ValueError("more than one current approved exemplar")
    if current:
        prev = current[0]
        prev_errs = exemplar_errors(entry, prev, base)
        if prev_errs:
            raise ValueError("current exemplar is invalid: " + "; ".join(prev_errs))
        if not when(prev["created_at"]) < when(cand["created_at"]):
            raise ValueError("a promoted piece must be later than the current exemplar")
        dims = entry["stac"]["dimensions"]
        # Promote only a strict improvement: higher total, with no locked dimension worse.
        regressions = [d for d in dims if cand["scores"][d] < prev["scores"][d]]
        better = sum(cand["scores"][d] for d in dims) > sum(prev["scores"][d] for d in dims)
        if not better or regressions:
            return "retained"
        prev["status"] = "superseded"
        prev["superseded_by"] = cand["id"]
        result = "promoted"
    else:
        result = "approved"
    cand["status"] = CURRENT
    xs.append(cand)
    save(path, data)
    return result


def read_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Register output types and approve or promote exemplars.")
    ap.add_argument("command", choices=["register", "complete-existing", "exemplar", "check"])
    ap.add_argument("--registry", required=True)
    ap.add_argument("--input", help="JSON entry or candidate; paths inside are relative to the registry")
    ap.add_argument("--template-id")
    a = ap.parse_args(argv)
    try:
        if a.command == "check":
            if not a.template_id:
                ap.error("check needs --template-id")
            errs, _ = check_registry(a.registry, template_id=a.template_id)
            for e in errs:
                print("FAIL: " + e)
            if not errs:
                print("PASS")
            return 1 if errs else 0
        if not a.input:
            ap.error(a.command + " needs --input")
        obj = read_json(a.input)
        if a.command == "register":
            result = register(a.registry, obj)
        elif a.command == "complete-existing":
            result = onboard_existing(a.registry, obj)
        else:
            if not a.template_id:
                ap.error("exemplar needs --template-id")
            result = consider(a.registry, a.template_id, obj)
        print(result)
        return 0
    except (OSError, ValueError, TypeError, KeyError) as e:
        print("FAIL: %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
