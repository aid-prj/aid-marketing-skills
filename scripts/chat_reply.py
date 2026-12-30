#!/usr/bin/env python3
"""Prepare inline PNGs and check the order of product evidence. No sends or uploads."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re


def required(value):
    if not isinstance(value, str) or value.strip().casefold() in {
        "", "unknown", "tbd", "todo", "unverified", "not supplied", "未確認", "未入力", "不明", "?"
    }:
        raise ValueError("Missing observation, source, offer, use or label")
    return value.strip()


def check_claims(offer, events):
    """Only earlier observations of this exact offer support a use."""
    offer = required(offer)
    if not isinstance(events, list):
        raise ValueError("Supply ordered observations and uses, even if empty")
    actions = set()
    checked_lines = set()
    supported = set()
    negatives = {}
    for i, event in enumerate(events, 1):
        feature = required(event["feature"])
        kind = event["kind"]
        absence = event.get("absence", False)
        if type(absence) is not bool:
            raise ValueError(f"Event {i} needs a boolean absence flag")
        scope = required(event.get("scope")) if absence else None
        if kind == "use":
            if "offer" in event and required(event["offer"]) != offer:
                raise ValueError(f"Event {i} belongs to a different offer")
            required(event["surface"])
            if event["surface"].strip().casefold() in {"cta", "button", "invitation", "ボタン", "誘導文"}:
                if feature not in actions:
                    raise ValueError(f"Event {i} needs a verified action and destination")
            if feature not in supported:
                raise ValueError(f"Event {i} has no earlier evidence for this offer")
            if negatives.get(feature) != scope:
                raise ValueError(f"Event {i} changes the observed absence or its scope")
            if event["surface"].strip().casefold() == "layout":
                if (feature, required(event["text"])) not in checked_lines:
                    raise ValueError(f"Event {i} changes copy without an earlier check")
            elif "text" in event:
                checked_lines.add((feature, required(event["text"])))
        elif kind == "withdraw":
            checked_lines = {line for line in checked_lines if line[0] != feature}
            actions.discard(feature)
            supported.discard(feature)
            negatives.pop(feature, None)
        elif kind in ("supplied", "opened"):
            required(event["source"])
            required(event["observation"])
            if required(event["offer"]) == offer and event.get("verified") is True:
                if feature in supported and negatives.get(feature) != scope:
                    raise ValueError(f"Event {i} needs withdrawal of the earlier observation")
                if absence:
                    negatives[feature] = scope
                if event.get("available") is True:
                    required(event["destination"])
                    actions.add(feature)
                elif event.get("available") is False:
                    # A later observation can invalidate an earlier invitation.
                    actions.discard(feature)
                    checked_lines = {line for line in checked_lines if line[0] != feature}
                supported.add(feature)
        else:
            raise ValueError(f"Event {i} is not a product observation or use")


def picture_lines(frameworks, pictures, folder):
    """Use inspected files from the current chat's output directory."""
    from PIL import Image
    if not isinstance(frameworks, list) or not frameworks or not isinstance(pictures, dict):
        raise ValueError("Need the used framework labels and inspected pictures")
    labels = [required(label) for label in frameworks]
    if len(labels) != len(set(labels)) or set(labels) != set(pictures):
        raise ValueError("Match the actual run's framework list exactly")
    lines, seen = [], set()
    return _append_lines(labels, pictures, folder, Image, lines, seen)


def _append_lines(labels, pictures, folder, Image, lines, seen):
    """Apply identical file, content and Markdown checks in both modes."""
    for label in labels:
        name = required(pictures[label])
        if not re.fullmatch(r"[\w.-]+\.png", name, flags=re.I):
            raise ValueError("Use a local PNG filename without spaces or markup")
        path = folder.resolve() / name
        if path.is_symlink() or not path.is_file() or re.search(r"[\s()<>\\?#]", str(path)):
            raise ValueError("Expected an existing local PNG at a Markdown-safe path")
        with Image.open(path, formats=["PNG"]) as im:
            im.verify()
        with Image.open(path, formats=["PNG"]) as im:
            im.load()
            white = Image.new("RGBA", im.size, "white")
            rgb = Image.alpha_composite(white, im.convert("RGBA")).convert("RGB")
            if rgb.getcolors(1) is not None:
                raise ValueError("Blank picture")
            digest = (rgb.size, sha256(rgb.tobytes()).digest())
        if digest in seen:
            raise ValueError("Repeated picture for different frameworks")
        seen.add(digest)
        alt = re.sub(r"[\[\]\\`<>\r\n]", " ", label).strip()
        if not alt:
            raise ValueError("Missing display name")
        lines.append(f"![{alt}](sandbox:{path.as_posix()})")
    return lines


def available_lines(frameworks, pictures, folder):
    """Keep valid pictures in run order and report each omission."""
    from PIL import Image
    if not isinstance(frameworks, list) or not frameworks or not isinstance(pictures, dict):
        raise ValueError("Need the used framework labels and inspected pictures")
    labels = [required(label) for label in frameworks]
    if len(labels) != len(set(labels)):
        raise ValueError("Duplicate framework labels in the run")
    errors = [f"Unexpected picture for {label!r}" for label in pictures if label not in labels]
    lines, seen = [], set()
    for label in labels:
        if label not in pictures:
            errors.append(f"{label!r} has no recorded picture")
            continue
        # An invalid label must not reserve a picture that was never emitted.
        trial = seen.copy()
        try:
            _append_lines([label], pictures, folder, Image, lines, trial)
        except (OSError, ValueError, TypeError, SyntaxError, Image.DecompressionBombError) as error:
            errors.append(f"{label!r} failed ({error})")
        else:
            seen = trial
    return lines, errors


def check_reply(lines, reply, draft=None):
    """Require the generated image lines outside Markdown code fences."""
    visible, fence = [], ""
    body = reply.splitlines()
    for index, line in enumerate(body):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if line.strip().startswith(fence) and set(line.strip()) == {fence[0]}:
                fence = ""
        elif marker:
            fence = marker.group(1)
        elif line in lines:
            if ((index and body[index - 1].strip()) or
                    (index + 1 < len(body) and body[index + 1].strip())):
                raise ValueError("Each picture needs its own paragraph")
            visible.append(line)
    if draft is not None:
        # The commissioned wording must reach the answer, not just a filename,
        # a plan to write it later, or the alternative text of a picture.
        text = "\n".join(line for line in body if line not in lines)
        if required(draft) not in text:
            raise ValueError("The requested draft is missing from the reply")
    if visible != lines:
        raise ValueError("Insert each image line once in framework order outside code")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--images", type=Path, help="Current chat's attachment directory")
    parser.add_argument("--reply", type=Path, help="Check the proposed Markdown response")
    parser.add_argument("--draft", type=Path,
                        help="Include the checked draft text with the pictures or check it in --reply")
    parser.add_argument("--claims-only", action="store_true",
                        help="Check evidence before rendering, without checking any pictures")
    parser.add_argument("--available", action="store_true",
                        help="Emit available pictures and fail if the set is incomplete")
    parser.add_argument("--preflight", action="store_true",
                        help="Require the private pre-release comparison and assemble its public reply")
    args = parser.parse_args()
    if args.draft and not args.images:
        parser.error("--draft requires --images")
    if args.claims_only and (args.images or args.reply or args.available):
        parser.error("--claims-only cannot check images or a reply")
    if args.available and (not args.images or args.reply):
        parser.error("--available requires --images and cannot check a reply")
    try:
        data = json.loads(args.record.read_text(encoding="utf-8"))
        check_claims(data["offer"], data["events"])
        if args.claims_only:
            return
        draft = required(args.draft.read_text(encoding="utf-8")) if args.draft else None
        if "creative" in data and "preflight" not in data and not draft:
            raise ValueError("Use the board check before choice. Finished text requires --draft")
        if draft and not (args.preflight or "preflight" in data):
            if "creative" in data:
                if __package__:
                    from .check_creative import check_draft
                else:
                    from check_creative import check_draft
                print(check_draft(data, args.images, draft,
                                  args.reply.read_text(encoding="utf-8") if args.reply else None))
                return
            if not (data.get("verbatim") == draft and any(
                    e.get("kind") == "supplied" and e.get("verified") is True
                    and e.get("observation") == draft for e in data["events"])):
                raise ValueError("Require a stage board for newly authored drafts")
        if args.available and (args.preflight or "preflight" in data):
            # Recovery may show valid pictures but cannot deliver an unchecked rewrite.
            good, bad = available_lines(data["frameworks"], data.get("pictures", {}), args.images)
            print("\n\n".join(good), flush=True)
            parser.error("Partial preview only. Complete the checked review. " + " ".join(bad))
        if args.available:
            lines, errors = available_lines(data["frameworks"], data.get("pictures", {}), args.images)
            if lines or draft:
                print("\n\n".join(lines + ([draft] if draft else [])), flush=True)
            if errors:
                parser.error("Incomplete picture set\n" + "\n".join(errors))
            return
        if args.preflight or "preflight" in data:
            if not args.images:
                raise ValueError("Supply --images for preflight delivery")
            if __package__:
                from .preflight_reply import assemble
            else:
                from preflight_reply import assemble
            lines = picture_lines(data["frameworks"], data["pictures"], args.images)
            reply = args.reply.read_text(encoding="utf-8") if args.reply else None
            output = assemble(data, lines, draft, reply)
            check_reply(lines, output)
            print(output)
            return
        if args.images:
            lines = picture_lines(data["frameworks"], data["pictures"], args.images)
            if args.reply:
                check_reply(lines, args.reply.read_text(encoding="utf-8"), draft)
            print("\n\n".join(lines + ([draft] if draft else [])))
        elif args.reply or data.get("frameworks") or data.get("pictures"):
            raise ValueError("Supply --images for the worksheet handoff")
    except (OSError, KeyError, ValueError, TypeError, SyntaxError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
