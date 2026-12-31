"""Eligibility of creative concepts before ranking and production.

Checks record consistency only. It cannot tell whether an idea is good or a
reader response is honest. See docs/idea-development.md.
"""
import argparse
import json
from pathlib import Path
import re

if __package__:
    from .check_preflight import filled, require
else:
    from check_preflight import filled, require

FLOOR = dict(passes=8, readers=10)
JUDGMENTS = ("takeaway", "product_role", "misreading")


def _norm(text):
    return re.sub(r"[\W_]+", "", filled(text, "concept text")).casefold()


def _criterion(value):
    value = FLOOR if value is None else value
    n, of = value["passes"], value["readers"]
    require(type(n) is int and type(of) is int and of >= 3 and 0 < n <= of
            and n / of >= 0.7, "Fix a meaningful pass line before testing")
    return n, of


def _reader(response, seen):
    identity = filled(response.get("id"), "distinct reader ID")
    require(identity not in seen and response.get("mode") in ("human", "simulated"),
            "Identify distinct readers and simulations")
    seen.add(identity)
    for field in ("happened", "offered", "why", "moment"):
        filled(response.get(field), "unaided reader answer: " + field)
    require(all(type(response.get(k)) is bool for k in JUDGMENTS),
            "Judge takeaway, product role and misreading separately")
    return response["takeaway"] and response["product_role"] and not response["misreading"]


def _beats(beats):
    require(isinstance(beats, list) and beats, "Record the beats")
    for beat in beats:
        for field in ("start", "event", "end", "inference", "claim_source"):
            filled(beat.get(field), "beat " + field)


def evaluate(record):
    """Return per-candidate state and, when none pass, where to restart."""
    for field in ("audience", "now", "after", "takeaway", "proof", "misreading"):
        filled(record.get(field), "decide the change first: " + field)
    need, of = _criterion(record.get("criterion"))
    rows = record["candidates"]
    require(isinstance(rows, list) and rows, "Supply candidates")
    ids, moments, results, failures = set(), set(), {}, []
    for row in rows:
        identity = str(row["id"])
        require(identity not in ids, "Use distinct candidate IDs")
        ids.add(identity)
        moment = _norm(row["notice"]) + "|" + _norm(row["event"]) + "|" + _norm(row["product_role"])
        require(moment not in moments, "Cosmetic variants are one candidate; change the moment")
        moments.add(moment)
        _beats(row["beats"])
        readers = row.get("readers") or []
        seen = set()
        passed = sum(_reader(r, seen) for r in readers)
        simulated = any(r["mode"] == "simulated" for r in readers)
        if len(readers) < of:
            state = "untested"
        else:
            state = "eligible" if passed * of >= need * len(readers) else "failed"
        if state == "failed":
            half = len(readers) / 2
            if sum(not r["takeaway"] for r in readers) >= half:
                failures.append("premise")
            elif sum(not r["product_role"] for r in readers) >= half:
                failures.append("mechanism")
            else:
                failures.append("execution")
        results[identity] = dict(state=state, passed=passed, readers=len(readers),
                                 simulated=simulated)
    eligible = [i for i, r in results.items() if r["state"] == "eligible"]
    recommended = record.get("recommended")
    if recommended is not None:
        require(str(recommended) in eligible,
                "Recommend only a candidate that passed the understanding test")
    action, restart = "rank", None
    if not eligible:
        if len(failures) == len(results):
            action = "redevelop"
            restart = next(k for k in ("premise", "mechanism", "execution") if k in failures)
        else:
            action = "test"
    return dict(candidates=results, eligible=eligible, action=action, restart=restart,
                criterion=dict(passes=need, readers=of))


def status(record, option):
    """State of one selected option. Older records without concepts are unknown."""
    if not record:
        return "unknown"
    result = evaluate(record)
    require(str(option) in result["candidates"], "Test the selected concept")
    require(result["action"] != "redevelop",
            "Every candidate failed: change the " + str(result["restart"]) + " and retest")
    state = result["candidates"][str(option)]["state"]
    require(state != "failed", "The selected concept failed the understanding test")
    return state


def final_view(record, option, shots, final_sha256):
    """Require the concept to pass and to survive in the exported file."""
    require(status(record, option) == "eligible",
            "Comprehension is untested: do not call this file finished")
    row, = [r for r in record["candidates"] if str(r["id"]) == str(option)]
    require(all(beat.get("shot") in shots for beat in row["beats"]),
            "A recorded beat has no shot in the export")
    view = record.get("cold_view") or {}
    require(view.get("sha256") == final_sha256, "Cold-view the exact exported file")
    seen = set()
    responses = view.get("readers") or []
    require(responses, "Show the export to a reader who has not seen the brief")
    passed = sum(_reader(r, seen) for r in responses)
    need, of = _criterion(record.get("criterion"))
    require(passed * of >= need * len(responses),
            "The export lost the idea: return to the first point of failure")
    return dict(comprehension="passed", simulated=any(r["mode"] == "simulated" for r in responses),
                cold_readers=len(responses))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(evaluate(json.loads(args.record.read_text(encoding="utf-8"))),
                         ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
