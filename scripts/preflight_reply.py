"""Assemble the five public parts from a private comparison. Never sends."""
import re

if __package__:
    from .check_preflight import check_preflight, filled, require
else:
    from check_preflight import check_preflight, filled, require


def clean(value):
    """Accept named links. Reject common process leakage and table markup."""
    value = filled(value, "public judgment or note")
    visible = re.sub(r"\[([^\]\n]+)\]\(https?://[^\s)]+\)", r"\1", value)
    require(not re.search(
        r"https?://|www\.|sandbox:|!\[|[|｜]|\x60|(?:^|\s)#{1,6}\s|"
        r"\b(?:preflight|C19|Chain\s*\d+|RouteRecord|SKILL\.md|record\.json|"
        r"v\d+\.\d+|run[ -]?log)\b|(?:チェーン|連鎖|工程)\s*\d+|"
        r"実行(?:ログ|記録)|作業(?:ログ|記録)|版番号|\d+\s*[/／]\s*30(?!\d)",
        visible, re.I), "Keep process details, raw links, tables and manual scores out of the reply")
    require(not re.search(r"(?:検査|テスト)(?:状況|記録)|(?:自動|専用|印刷用).{0,20}検査.{0,12}未完|"
                          r"check(?:s|ing)? (?:pending|incomplete)|run[ -]?history|stage [0-9]+",
                          visible, re.I), "Remove internal progress reports")
    return value


def assemble(record, lines, draft=None, reply=None):
    """Bind each score to its own immutable text, then check the actual response."""
    result = check_preflight(record, draft)
    p, public = record["preflight"], record["delivery"]
    if __package__:
        from .check_creative import check
    else:
        from check_creative import check
    from pathlib import Path
    require(lines and "](sandbox:" in lines[0], "Missing actual sheet paths")
    folder = Path(lines[0].rsplit("](sandbox:", 1)[1][:-1]).parent
    bundle = check(record, folder)
    require(bundle["sheets"] == lines, "Verify all sheet paths against the board")
    original = p["original"]
    rows = p["rounds"][-1] if p["rounds"] else []
    if rows:
        require(draft is not None and draft.strip() == "\n\n".join(r["text"].strip() for r in rows),
                "Use the exact final texts in comparison order")
    else:
        require(not draft, "No new copy was scored")
    require(set(public["labels"]) == {r["id"] for r in rows}, "Need each judgment exactly once")
    require(set(public["notes"]) == set(record["frameworks"]), "Need one note per sheet")
    require(len(lines) == len(record["frameworks"]), "Missing sheet")
    best = result["selected"] or result["preferred"]
    scores = result["scores"]

    def scored(label, row):
        label = clean(label)
        require("\n" not in label, "Use a single visible judgment")
        return f'{label}  {scores[row["id"]]["reader"]}/30'

    parts = [clean(public["verdict"]), scored(public["original_label"], original), clean(public["why"])]
    notes = bundle["notes"]
    parts.extend(notes[:-1] if record["creative"]["mode"] == "interactive" else notes)
    if result["hold"]:
        parts.append(clean(result["hold"]))
    for row in sorted(rows, key=lambda r: r["id"] != best):
        label = clean(public["labels"][row["id"]])
        if row["id"] == best:
            label = clean(public["pick_label"]) + "  " + label
        parts.extend([scored(label, row), clean(row["text"])])
        parts.append(bundle["sources"][row["id"]])
    for name, line in zip(record["frameworks"], lines):
        clean(name)
        parts.extend([line, clean(public["notes"][name])])
    parts.append(clean(public["next"]))
    output = "\n\n".join(parts)
    check_preflight(record, draft, output)
    if reply is not None:
        require(output == reply.strip(), "Reply changed after assembly. Recheck copy, scores and pictures")
    return output


def show_review(record, folder, draft=None, reply=None):
    """Emit inspected images in order and return the exact checked Markdown.

    Use in a visible notebook. Keep the return value private until the person
    can see the attached files. No publication, uploads or external requests.
    """
    from pathlib import Path
    if __package__:
        from .chat_reply import available_lines, check_claims, check_reply
        from .render_chat_sheet import display_sheet
    else:
        from chat_reply import available_lines, check_claims, check_reply
        from render_chat_sheet import display_sheet

    check_claims(record["offer"], record["events"])
    folder = Path(folder)
    lines, errors = available_lines(record["frameworks"], record.get("pictures", {}), folder)
    # Work only with paths validated by available_lines. A broken preview
    # must not suppress a later page. Never mark a partial output complete.
    for line in lines:
        path = Path(line.rsplit("](sandbox:", 1)[1][:-1])
        try:
            display_sheet(path)
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")
    if errors:
        raise ValueError("\n".join(errors))
    output = assemble(record, lines, draft, reply)
    check_reply(lines, output)
    return output
