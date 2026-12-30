"""Check ad generation access. Never connect, spend or publish."""
import argparse
import json
from pathlib import Path


def ready(entry, *flags):
    return all(entry.get(k) is True for k in ("authenticated", *flags))


def named(entry, key):
    return isinstance(entry.get(key), str) and entry[key].strip().casefold() not in {
        "", "unknown", "unconfirmed", "tbd", "不明", "未確認", "?"}


def plan(spec):
    if not all(type(spec.get(r)) is bool for r in ("photo", "overlay", "video")):
        raise ValueError("Identify the required photo, overlay and video tasks")
    con = spec.get("connections", {})
    mj, overlay = con.get("midjourney", {}), con.get("overlay", {})
    eligible, missing = {}, []
    if spec["photo"]:
        if ready(mj, "photo_generation") and mj.get("photo_model") == "V9":
            eligible["photo"] = {"midjourney": "V9"}
        else:
            missing.append("Midjourney V9")
    if spec["overlay"]:
        if (ready(overlay, "image_editing", "text_supported")
                and named(overlay, "model") and named(overlay, "selection_basis")):
            eligible["overlay"] = {"overlay": overlay["model"]}
        else:
            missing.append("text-capable image editing")
    if spec["video"]:
        choices = {}
        for provider in ("midjourney", "muse"):
            use = con.get(provider, {})
            if (ready(use, "video_generation", "verified_current") and named(use, "video_model")
                    and use["video_model"].strip().casefold() not in ("v9", "midjourney v9")):
                choices[provider] = use["video_model"]
        if choices:
            eligible["video"] = choices
        elif "Midjourney V9" in missing:
            missing[0] = "Midjourney V9 for photos plus Midjourney video or Meta Muse Video for motion"
        else:
            missing.append("current Midjourney video or Meta Muse Video")
    # A working account can still expose a job or its inputs. Do not
    # misdiagnose that as missing authentication or ask for a second login.
    blocked = []
    for role, choices in list(eligible.items()):
        private = {key: model for key, model in choices.items()
                   if con[key].get("private_output") is True}
        if private:
            eligible[role] = private
        else:
            blocked.append(role)
            del eligible[role]
    return dict(eligible=eligible, connect=missing, ask_to_connect=bool(missing),
                privacy_blocked=blocked,
                spend=False, publish=False, authorized=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("access", type=Path)
    a = p.parse_args()
    try:
        print(json.dumps(plan(json.loads(a.access.read_text(encoding="utf-8")))))
    except (OSError, ValueError, TypeError, AttributeError) as error:
        p.error(str(error))
