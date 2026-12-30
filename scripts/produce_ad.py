"""Bind the local cut or an ordered generation handoff to one inspected concept.

No networking, billing or publishing. Use only trusted local inputs.
"""
import argparse
import json
from pathlib import Path

if __package__:
    from .check_creative import check
    from .check_preflight import filled, require
    from .render_motion_ad import render
else:
    from check_creative import check
    from check_preflight import filled, require
    from render_motion_ad import render


def bind(record, checked, spec):
    c = record["creative"]
    evidence = checked["evidence"]
    require(evidence["status"] in {"supported", "unproven"} and evidence["decisions"],
            "Verify each creative decision first")
    require(evidence["choice"] in {"client", "recommended"}, "Resolve the finished options first")
    selected = c["selection"]["id"]
    rows = record["preflight"]["rounds"][-1] if "preflight" in record else c["options"]
    row, = [r for r in rows if r["id"] == selected]
    require(spec["options_key"] == evidence["options_key"] and spec["option"] == selected,
            "The selected concept changed")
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
    return dict(option=selected, evidence=evidence["status"], choice=evidence["choice"],
                approved=False, publication=False, spend=False)


def produce(record, folder, spec_path, output):
    checked = check(record, folder, "finish")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    result = bind(record, checked, spec)
    if output is None:
        prompts = [spec[k] for k in ("storyboard", "cast", "voice", "locations")]
        prompts += [s["prompt"] for s in spec["scenes"]] + [spec["edit"]]
        return dict(result, file_created=False, prompts=prompts)
    render(spec_path, output)
    return dict(result, file_created=True, cut=str(output), review_required=True)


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
