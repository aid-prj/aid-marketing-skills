"""Bind the local cut or an ordered generation handoff to one inspected concept.

No networking, billing or publishing. Use only trusted local inputs.
"""
import argparse
import re
from hashlib import sha256
import json
from pathlib import Path

if __package__:
    from .ad_access import plan
    from .check_creative import check
    from .check_preflight import check_preflight, filled, require
    from .concept_gate import status
    from .render_motion_ad import render
else:
    from ad_access import plan
    from check_creative import check
    from check_preflight import check_preflight, filled, require
    from concept_gate import status
    from render_motion_ad import render


def bind(record, checked, spec):
    c = record["creative"]
    evidence = checked["evidence"]
    require(evidence["status"] in {"supported", "unproven"} and evidence["decisions"],
            "Verify each creative decision first")
    require(not evidence.get("rebuild"), "Every option failed readers: redevelop before production")
    require(evidence["choice"] in {"client", "recommended"}, "Resolve the finished options first")
    selected = c["selection"]["id"]
    rows = record["preflight"]["rounds"][-1] if "preflight" in record else c["options"]
    row, = [r for r in rows if r["id"] == selected]
    require(spec["options_key"] == evidence["options_key"] and spec["option"] == selected,
            "The selected concept changed")
    if "preflight" in record:
        report = check_preflight(record)
        require(report["scores"][selected]["passed"] or
                (report["selected"] is None and selected == report["preferred"] and
                 not report["writing_issues"][selected]),
                "Rebuild the selected writing and rescore before production")
    if "text" in row:
        # Preserve the exact words across shots while allowing line breaks.
        compact = lambda v: re.sub(r"\s+", "", v)
        actual = "".join(s["title"] + s.get("subtitle", "") for s in spec["scenes"])
        require(compact(actual) == compact(row["text"]),
                "Verify the exact on-screen copy as the selected text option")
    refs = {card["id"]: card["url"] for card in c["board"]["examples"]}
    chosen = {trace["ref"] for trace in row["trace"].values()}
    require(chosen and {key: value["url"] for key, value in spec["references"].items()} ==
            {r: refs[r] for r in chosen}, "Recheck the chosen sources for this cut")
    require(spec["scenes"] and all(s["references"] and set(s["references"]) <= chosen for s in spec["scenes"])
            and {r for s in spec["scenes"] for r in s["references"]} == chosen,
            "Every shot must trace to its sources")
    for field in ("storyboard", "cast", "voice", "locations"):
        filled(spec[field], field)
    for shot in spec["scenes"]:
        filled(shot["prompt"], "resolved shot prompt")
    filled(spec["edit"], "edit instructions")
    comprehension = status(record.get("concept"), selected)
    return dict(option=selected, evidence=evidence["status"], choice=evidence["choice"],
                approved=False, publication=False, spend=False, comprehension=comprehension)


def produce(record, folder, spec_path, output):
    checked = check(record, folder, "finish")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    result = bind(record, checked, spec)
    access = spec.get("access", dict(photo=True, overlay=True, video=True))
    require(access["video"] is True, "Check motion generation access")
    status = plan(access)
    result.update(ad_file_created=False, ask_to_connect=status["ask_to_connect"],
                  connect=status["connect"], privacy_blocked=status["privacy_blocked"],
                  provider_generation_required=True)
    if output is None or spec.get("private_preview") is not True:
        prompts = [spec[k] for k in ("storyboard", "cast", "voice", "locations")]
        prompts += [s["prompt"] for s in spec["scenes"]] + [spec["edit"]]
        return dict(result, file_created=False, prompts=prompts)
    protected = {card["recheck"]["digest"] for card in record["creative"]["board"]["examples"]}
    for scene in spec["scenes"]:
        if "artwork" in scene:
            art = (spec_path.parent / scene["artwork"]).resolve()
            require(spec_path.parent.resolve() in art.parents and art.is_file()
                    and sha256(art.read_bytes()).hexdigest() not in protected,
                    "Do not copy original reference assets into the film")
    render(spec_path, output)
    return dict(result, file_created=True, private_preview=True, cut=str(output), review_required=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for field in ("record", "images", "spec"):
        p.add_argument(field, type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    try:
        print(json.dumps(produce(json.loads(a.record.read_text(encoding="utf-8")),
                                 a.images, a.spec, a.output), ensure_ascii=False))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        p.error(str(exc))
