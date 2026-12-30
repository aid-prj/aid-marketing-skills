"""Retry from the original inputs. No external actions or implied authorization.

Use in the active notebook before presenting a choice. Search and inspect the
sources separately. Never overwrite files or silently change an existing pick.
"""
from copy import deepcopy
from pathlib import Path
from uuid import uuid4

if __package__:
    from .render_chat_sheet import render, display_sheet
    from .render_reference_board import render as draw_board, verify
    from .check_creative import check
else:
    from render_chat_sheet import render, display_sheet
    from render_reference_board import render as draw_board, verify
    from check_creative import check


def fresh(folder):
    return Path(folder) / ("aid_" + uuid4().hex + ".png")


def redraw_sheets(record, folder, sources, display=display_sheet):
    """Reflow affected fields into variable-height working pages independently.

    sources maps each affected sheet to the original full ordered chat data.
    Keep unknowns and estimates explicit. A converted page grants no print pass.
    """
    result = deepcopy(record)
    errors = {}
    for label, data in sources.items():
        if label not in record["frameworks"]:
            raise ValueError("Do not add another framework during recovery")
        problems = []
        # Keep the original theme where it works. A neutral working proof is
        # preferable to losing a field to a clipped or unreadable layout.
        for neutral in (False, True):
            sheet = deepcopy(data)
            if neutral:
                sheet.pop("theme", None)
            path = fresh(folder)
            try:
                render(sheet, path)
                display(path)
            except (KeyError, TypeError, ValueError, OSError) as error:
                problems.append(str(error))
                continue
            result.setdefault("pictures", {})[label] = path.name
            break
        else:
            errors[label] = problems
            result.setdefault("pictures", {}).pop(label, None)
    return result, errors


def recover_board(record, folder, alternatives, display=display_sheet):
    """Try fresh presentations in order without changing any selected board.

    Supply full inspected boards in order of preference. A lazy iterable may
    search anew after each failure. No HTTP fetching or consent fabrication.
    """
    c = record["creative"]
    if c.get("choice") or c.get("options") or record.get("preflight", {}).get("rounds"):
        raise ValueError("Restore existing sources first. A new choice needs a fresh presentation.")
    problems = []
    for board in alternatives:
        item = deepcopy(record)
        path = fresh(folder)
        try:
            for key in ("title", "brand", "goal", "decisions", "language"):
                if board.get(key) != c["board"].get(key):
                    raise ValueError("Preserve the decision scope during recovery")
            item["creative"].update(board=deepcopy(board), image=path.name)
            draw_board(board, path)
            info = verify(board, folder, path)
            if info["diagrams"]:
                raise ValueError("Find a displayable original for each missing source")
            prepared = check(item, folder, "board")
            display(path)
        except (OSError, ValueError, KeyError, TypeError) as error:
            problems.append(str(error))
            continue
        return item, prepared
    raise ValueError("Find another opened original and retry. " + " / ".join(problems))
