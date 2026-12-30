"""Synthetic test-only shapes and identifiers. No campaign material."""
from pathlib import Path
from hashlib import sha256
import sys
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.check_creative import check
from scripts.render_reference_board import render


def attach_comparison(data, folder, mode="interactive"):
    p = data.get("preflight", dict(reader="R", channel="P", objective="G"))
    cards = []
    for n in ("A", "B"):
        pic = Image.new("RGB", (130, 75), "white")
        pic.paste("black", (0, 0, 13 if n == "A" else 35, 40))
        pic.save(folder / ("ref" + n + ".png"))
        cards.append(dict(id=n, label=n, url="https://example.org/" + n, rights="R",
                          opened=True, inspected=True, location="L", accessed="2026-01-01",
                          picture="ref" + n + ".png", kind="original", exclude="X", limits="Y",
                          structure="S", mechanism="M", balance="B", fit="F", decisions=["D"],
                          result="observed" if n == "A" else "unknown", evidence="E"))
    for card in cards:
        card["recheck"] = dict(first="1-" + card["id"], second="2-" + card["id"],
                               url=card["url"], location=card["location"], accessed=card["accessed"],
                               digest=sha256((folder / card["picture"]).read_bytes()).hexdigest())
        if card["result"] == "observed":
            card["recheck"]["outcome"] = dict(work=card["url"], url=card["url"], location="L",
                                              observation="E", evidence=card["evidence"])
    board = dict(title="Z", goal=p["objective"], brand="B", decisions=["D"],
                 examples=cards, recommended=["A"], reason="R", language="en")
    c = data["creative"] = dict(board=board, stage="S", reader=p["reader"], placement=p["channel"],
                                 strategy=data["frameworks"][0], brand=data["frameworks"][1],
                                 exclude="X", mode=mode, image="board.png")
    if mode == "interactive":
        c["question"] = "Q?"
    else:
        c.update(delegation="J", automatic_note="A")
    render(board, folder / c["image"])
    rounds = p.pop("rounds", [])
    result = check(data, folder, "board")
    c["choice"] = dict(receipt=result["receipt"], selected=["A"], shown=True,
                       source="user" if mode == "interactive" else mode, response="A")
    check(data, folder, "choose")
    if "preflight" in data:
        p["rounds"] = rounds
        p["samples"] = [dict(source=r["url"], opened=True, signal="E", fit="F", date=r["accessed"])
                        for r in cards]
        for batch in rounds:
            for row in batch:
                row["trace"] = {"D": dict(ref="A", change="Z" + row["id"], original=True)}
    return c
