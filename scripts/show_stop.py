#!/usr/bin/env python3
"""Hook: nothing taller than wide, and no disclaimer, reaches the owner.

Claude Code runs this by itself (.claude/settings.json) at two moments.

Before a tool hands something over (PreToolUse: files sent to the owner, pages,
Drive, Docs, Slides, Sheets and mail drafts) it is refused when
- a picture, PDF, deck, document, drawing or video has a page taller than wide,
  or cannot be measured (scripts/landscape.py), or a page's own CSS sets one;
- its words hold a disclaimer, in any line the owner did not write themselves.
A tall picture or video goes through when the owner's latest message asks for that
format ("portrait", "9:16", "縦長"). A document, deck or PDF never does.

When a reply is finished (Stop) it is held when it holds a disclaimer, or names a
tall file. Saying what failed, what was not done or not tested is a fact the owner
needs, not a disclaimer, and goes through. Wording quoted in `code marks` is
skipped, so that a reply can talk about one.

The same reply is held at most HOLDS times in a row. Then it goes out, and the
owner sees a note naming what is still in it, so this can never loop.

It knows the usual wordings, not every wording. It cannot read words inside a
picture or video, or see the page shape of a file that lives only behind a link.
No external actions.
"""
import base64
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landscape  # noqa: E402
from plan_order_stop import flat, owner_messages  # noqa: E402

HOLDS = 3
HEDGES = re.compile(
    r"^\W*(disclaimers?|caveats?)\W*[:：]|\bplease (note|be aware|keep in mind|bear in mind)\b|\b(keep|bear) in mind that\b"
    r"|\bI(['’]m| am) not an? (\w+ )?(lawyer|attorney|doctor|accountant|expert|professional|adviser|advisor)\b|\bas an AI\b"
    r"|\b(not|isn['’]t|nor) (intended as )?(legal|financial|medical|tax|investment|professional) advice\b"
    r"|\bfor (informational|information|illustrative|educational|reference) purposes only\b"
    r"|\b(consult|check with|speak to|talk to) (a|an|your) (qualified |licensed )?(lawyer|attorney|doctor|accountant|professional|tax|financial|legal)\b"
    r"|\b(results|mileage) (may|will|can) vary\b|\bI (may|might|could) be (wrong|mistaken)\b|\bgrain of salt\b|\bat your own risk\b"
    r"|\bno guarantees?\b|\b(can['’]t|cannot|can not|don['’]t|do not) (guarantee|promise)\b|\bto the best of my knowledge\b"
    r"|\b(this|these|it)( is| are|['’]s) (only|just|merely) (an? |my )?(rough |first |quick )?(draft|guess|estimate|suggestion|starting point|opinion)s?\b"
    r"|免責(事項)?\s*[：:]|^\s*免責事項|※|あくまで(も)?[^。\n]{0,12}(参考|目安|一例|仮|個人|推測|見解)|個人の感想|参考程度|ご了承ください|自己責任"
    r"|保証(する|いたし|し|でき)[^。\n]{0,12}(ません|ない)|専門家[^。\n]{0,6}相談|間違って(い)?る(可能性|かも)", re.I)
# Marks of unfinished evidence. In a finished piece they are disclaimers; in a reply they can be honest news.
UNFINISHED = re.compile(
    r"【要確認】|[（(](案|仮|仮説|推定|未定)[）)]|未確認|未検証|未判定|下書きです|下書きで、|確定していません"
    r"|まだ[^。\n]{0,8}(確認|検証|確定|判定|調査)[^。\n]{0,10}(ません|ない)"
    r"|\bnot (yet )?(been )?(assessed|checked|verified|tested|proven)\b|\b(unverified|unproven|work in progress)\b", re.I)
WORDS = {".md", ".txt", ".html", ".htm", ".csv", ".svg", ".rtf", ""}
SHAPED = r"png|jpe?g|webp|gif|bmp|tiff?|pdf|pptx|docx|svg|mp4|mov|webm"
PICTURES = {"image", "svg", "video"}
TALL_ASKED = re.compile(r"\b(portrait|vertical|9:16|4:5)\b|縦長|縦型|縦向き", re.I)
REFUSED = re.compile(r"\b(no|not|never|don['’]t|without|block|stop|avoid)\b|ない|禁止|なし|だめ|ダメ", re.I)
OLD_WORDS = {"containsText", "old_text", "old_string"}  # what an edit takes out


def disclaimers(text, patterns, said=()):
    """The lines that hold one, without lines the owner wrote."""
    found = []
    for line in text.splitlines():
        rest = re.sub(r"`[^`\n]+`", " ", line)
        hit = next((h for h in (p.search(rest) for p in patterns) if h), None)
        if hit and not any(flat(line) in message for message in said):
            found.append(f"disclaimer {hit.group(0).strip()!r} in “{flat(rest[max(0, hit.start() - 60):hit.end() + 60])}”")
    return found


def strip_tags(text):
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->", " ", text)
    return html.unescape(re.sub(r"<(/?(p|div|li|h\d|tr|td|br|section)|[\w]+:p)\b[^>]*>", "\n", text, flags=re.I)
                         if "<" in text else text).replace("\r", "")


def plain(text):
    return re.sub(r"<[A-Za-z/!][^>]*>", "", strip_tags(text))


def words_in(path, kind):
    """The words of a file, or '' when it has none that can be read here."""
    path = Path(path)
    if kind == "pdf":
        if shutil.which("pdftotext"):
            return subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, errors="replace", timeout=60).stdout
        try:
            from pypdf import PdfReader
        except ImportError as error:
            raise landscape.Unmeasurable("install poppler or pypdf to read the words of a PDF") from error
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    if kind == "zip":
        with zipfile.ZipFile(path) as package:
            parts = [n for n in package.namelist()
                     if re.match(r"(ppt/(slides|notesSlides)/[^/]+|word/(document|footnotes|header\d*|footer\d*)|xl/sharedStrings)\.?\w*$", n)
                     and n.endswith(".xml")]
            return "\n".join(plain(re.sub(r"</(a:p|w:p|si)>", "\n", package.read(n).decode("utf-8", "replace"))) for n in parts)
    if kind in ("text", "svg") and path.suffix.lower() in WORDS:
        return plain(path.read_text(encoding="utf-8", errors="replace"))
    return ""


def css_tall(text):
    """Pages or slides that the page's own CSS makes taller than wide."""
    for name, body in re.findall(r"([^{}]+)\{([^{}]*)\}", text):
        if not re.search(r"@page|slide|page|sheet|board", name, re.I):
            continue
        size = re.search(r"(?<![-\w])size\s*:\s*([^;]+)", body) if "@page" in name else None
        value = size.group(1) if size else ""
        pair = re.findall(r"([\d.]+)(px|mm|cm|in|pt)", value)
        if not pair:
            pair = [m.groups() for m in (re.search(rf"(?<![-\w]){side}\s*:\s*([\d.]+)(px|mm|cm|in|pt)", body)
                                         for side in ("width", "height")) if m]
        if re.search(r"portrait|\b(A\d|letter|legal)\b", value, re.I) and "landscape" not in value.lower():
            return [f"{flat(name)[-40:]} is an upright page"]
        if len(pair) == 2 and pair[0][1] == pair[1][1] and float(pair[1][0]) > float(pair[0][0]):
            return [f"{flat(name)[-40:]} is taller than wide ({pair[0][0]} x {pair[1][0]})"]
    return []


def tall_problems(path, name, said):
    kind = landscape.kind(Path(path).read_bytes())
    asked = any(TALL_ASKED.search(s) and not REFUSED.search(s) for s in re.split(r"[.!?。！？\n]", said[-1] if said else ""))
    if kind in PICTURES and asked:
        return []
    if kind == "text":
        return [f"{name}: {p}" for p in css_tall(Path(path).read_text(encoding="utf-8", errors="replace"))] \
            if Path(name).suffix.lower() in (".html", ".htm", ".css") else []
    try:
        return [f"{name}: {label} is taller than wide ({w:g} x {h:g})" for label, w, h in landscape.tall(path)[:1]]
    except landscape.Unmeasurable as error:
        return [f"{name}: cannot be measured, so it cannot be shown: {error}"]


def file_problems(path, name, said):
    kind = landscape.kind(Path(path).read_bytes())
    if kind == "zip" and Path(name).suffix.lower() == ".zip":
        return []  # a bundle to keep, not a page to look at
    problems = tall_problems(path, name, said)
    try:
        words = words_in(path, kind)
    except landscape.Unmeasurable as error:
        return problems + [f"{name}: {error}"]
    return problems + [f"{name}: {p}" for p in disclaimers(words, (HEDGES, UNFINISHED), said)]


def strings(value, key=""):
    if key in OLD_WORDS:
        return
    if isinstance(value, str):
        yield key, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from strings(v, k)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v, key)


def check_tool(tool, given, cwd, said=()):
    """What is wrong with the thing this tool is about to hand over."""
    problems = []
    for key, text in strings(given):
        reference = re.match(r"sha256:[0-9a-f]{64}:(/.+)$", text)
        if key in ("files", "path", "file_path") or reference:
            path = Path(cwd) / (reference.group(1) if reference else text)
            if path.is_file():
                problems += file_problems(path, path.name, said)
        elif key == "base64Content" or (key == "content" and tool.endswith("create_file")):
            with tempfile.TemporaryDirectory() as folder:
                name = re.sub(r"[/\\]", " ", str(given.get("title") or "file"))
                path = Path(folder) / ("upload" + Path(name).suffix)
                path.write_bytes(base64.b64decode(text))
                problems += file_problems(path, name, said)
        else:
            problems += disclaimers(plain(text), (HEDGES, UNFINISHED), said)
            if "<" in text and "{" in text:
                problems += css_tall(text)
    return problems


def check_reply(reply, cwd, said=()):
    problems = disclaimers(reply, (HEDGES,), said)
    for name in dict.fromkeys(re.findall(rf"(?<![\w:/.-])[\w./~-]+\.(?:{SHAPED})\b", reply, re.I)):
        path = Path(cwd) / name
        if path.is_file():
            problems += tall_problems(path, name, said)
    return problems


def holds(event, said, bad):
    """How often this session's reply has now been held in a row since the owner last wrote."""
    key = hashlib.sha256(str(event.get("session_id") or event.get("transcript_path")).encode()).hexdigest()[:24]
    place = Path(tempfile.gettempdir()) / f"show-stop-{key}.json"
    if not bad:
        place.unlink(missing_ok=True)
        return 0
    try:
        before = json.loads(place.read_text())
    except (OSError, ValueError):
        before = {}
    count = before.get("held", 0) + 1 if before.get("turn") == len(said) else 1
    try:
        place.write_text(json.dumps({"turn": len(said), "held": count}))
    except OSError:  # no way to count: hold once only
        return HOLDS + 1 if event.get("stop_hook_active") else 1
    return count


def main():
    event, said = {}, []
    try:
        event = json.load(sys.stdin)
        said = owner_messages(event.get("transcript_path"))
        cwd = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or "."
        if event.get("hook_event_name") == "PreToolUse":
            problems = check_tool(str(event.get("tool_name")), event.get("tool_input") or {}, cwd, said)
        else:
            problems = check_reply(str(event.get("last_assistant_message") or ""), cwd, said)
    except Exception as error:  # a check that breaks must not let the thing through
        problems = [f"this check could not run: {error!r}"]
    problems = list(dict.fromkeys(problems))[:8]
    if event.get("hook_event_name") == "PreToolUse":
        if problems:
            print("Not handed over. Remake it wider than tall, and take each disclaimer out: fix or drop the claim "
                  "instead. If a law or platform requires the line, ask the owner.\n- " + "\n- ".join(problems), file=sys.stderr)
        return 2 if problems else 0
    count = holds(event, said, bool(problems))
    if count > HOLDS:
        print(json.dumps({"systemMessage": f"Sent after {HOLDS} tries with this still in it: " + "; ".join(problems)}, ensure_ascii=False))
        return 0
    if problems:
        print(f"The reply is held back ({count} of {HOLDS}). Take these out and say the rest again. Something that failed, "
              "was not done or was not tested stays in, said once as a plain fact:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
