#!/usr/bin/env python3
"""Keep one register of what was decided and what was made from it.

A change to an earlier decision then reaches everything built on it: the program
lists what is out of date, in the order to redo it, refuses to build on anything
out of date, and fails the check before showing. Nobody has to remember or work
out what depends on what.

Commands (the register is ./decision-register.json unless --register says so):

  set NAME "VALUE" [--quote "their words"] [--uses a,b] [--all-files]
                   [--touches a,b|none] [--old "short replaced wording"]
      Record a decision, or change one. A NEW decision, when others already
      exist, needs --touches: which of them it changes (or none). --all-files
      is for a decision every made file follows, such as the look or a template.

  made NAME FILE... --skill SKILL --record RUN.json [--uses a,b] [--words "..."]
  made NAME FILE... --by-hand "why no skill made it" [--uses a,b] [--words "..."]
      Record a finished sheet, draft or picture. Without --uses it uses
      everything recorded before it, decisions and pieces. Making something again is a new run of its
      skill, with a new record, never an edit of the old file. A picture or PDF
      needs --words with the text it shows, or --words none. A word that only a
      replaced value used stops made and holds until it is gone, or named with
      --keeps as still right.

  holds NAME --because "why it is still right" [--keeps WORD]
  approve NAME --quote "their words"
  status                      what is out of date, in the order to redo it
  check NAME... [--text FILE...]   fail unless these are current and no text
                              shown still carries replaced wording

Exit code 0 means current, 1 means something is out of date or refused.
No external actions. It cannot tell whether a redo was done well, or whether a
picture's words were typed in truthfully.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_step_record  # noqa: E402

REGISTER = "decision-register.json"
SKILLS = Path(__file__).resolve().parents[1] / "skills"
TEXT = {".md", ".txt", ".html", ".htm", ".csv", ".yaml", ".yml", ".svg", ".tsv"}
OFFICE = {".pptx", ".docx", ".xlsx"}
UNREADABLE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".pdf", ".mp4", ".mov"}


class Refused(Exception):
    pass


# ---------- reading ----------

def load(path):
    path = Path(path)
    if not path.is_file():
        return {"register": 1, "entries": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Refused(f"cannot read the register {path}: {error}")
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise Refused(f"{path} is not a decision register")
    return data


def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def by_name(data):
    return {e["name"]: e for e in data["entries"]}


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def words_of(path):
    """The words in a file, or None when they cannot be read."""
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in UNREADABLE:
        return None
    try:
        if suffix in OFFICE:
            parts = []
            with zipfile.ZipFile(path) as z:
                for name in sorted(z.namelist()):
                    if name.endswith(".xml") and re.match(r"(ppt/(slides|notesSlides)/|word/|xl/sharedStrings)", name):
                        xml = z.read(name).decode("utf-8", "replace")
                        parts.append(re.sub(r"<[^>]+>", "", re.sub(r"</(a:p|w:p|si)>", "\n", xml)))
            return "\n".join(parts)
        if suffix == ".json":
            return json.dumps(json.loads(path.read_text(encoding="utf-8")), ensure_ascii=False, indent=0)
        return path.read_text(encoding="utf-8")
    except (OSError, ValueError, zipfile.BadZipFile):
        return None


def skill_version(skill):
    page = SKILLS / str(skill) / "SKILL.md"
    if not page.is_file():
        return None
    m = re.search(r'^version:\s*["\']?([0-9][0-9.]*)', page.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def stamp(entry):
    body = [entry.get("value"), entry.get("words"), [f["sha256"] for f in entry.get("files", [])]]
    return hashlib.sha256(json.dumps(body, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


# ---------- replaced wording ----------

def squash(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    return "".join(c for c in text if unicodedata.category(c)[0] in "LN")


def pieces(value):
    return [p.strip() for p in re.split(r"[\n／|]+|(?<=。)", str(value or "")) if p.strip()]


def replaced(data):
    """(decision name, replaced wording, given by hand) that must not appear any more."""
    current = {squash(p) for e in data["entries"] for p in pieces(e.get("value"))}
    out = []
    for e in data["entries"]:
        for old in e.get("old", []):
            lines = [(p, False) for p in pieces(old.get("value"))] + [(m, True) for m in old.get("marks", [])]
            for part, short in lines:
                s = squash(part)
                # a very short line would match by chance; a line that still stands is not replaced
                if len(s) < (2 if short else 6) or (not short and s in current):
                    continue
                if (e["name"], part, short) not in out:
                    out.append((e["name"], part, short))
    return out


def old_in(data, text):
    """Replaced wordings that still appear in a text."""
    hay, entries, found = squash(text), by_name(data), []
    for name, part, _ in replaced(data):
        rest = hay
        # the wording that now stands may contain the old one; set it aside first
        for now in sorted((squash(p) for p in pieces(entries[name].get("value"))), key=len, reverse=True):
            if len(now) >= 6 and squash(part) in now:
                rest = rest.replace(now, "|")
        if squash(part) in rest:
            found.append((name, part))
    return found


PLAIN = {"with", "that", "this", "from", "have", "your", "they", "their", "them", "when", "what", "only", "more",
         "than", "people", "will", "into", "each", "every", "after", "before", "about", "without", "anyone",
         "someone", "other", "which", "while", "where", "there", "these", "those", "does", "been", "being"}


def words_in(value):
    """Words that carry meaning: English words of four letters up, and runs of kanji or katakana."""
    text = unicodedata.normalize("NFKC", str(value or "")).lower()
    found = {w for w in re.findall(r"[a-z]{4,}", text) if w not in PLAIN}
    found |= set(re.findall(r"[\u4e00-\u9fff]{2,}|[\u30a1-\u30fa\u30fc]{2,}", text))
    return {w[:-1] if w.isascii() and w.endswith("s") and len(w) > 4 else w for w in found}


def old_words_left(data, text):
    """Words only a replaced value used that a text still has, as {word: decision name}."""
    standing = set()
    for e in data["entries"]:
        standing |= words_in(e.get("value"))
    hay, left = unicodedata.normalize("NFKC", str(text)).lower(), {}
    for e in data["entries"]:
        for old in e.get("old", []):
            for word in words_in(old.get("value")) - standing:
                if word in hay:
                    left.setdefault(word, e["name"])
    return left


def unexplained(data, text, keeps):
    kept = {unicodedata.normalize("NFKC", k).lower() for k in keeps}
    return {w: n for w, n in old_words_left(data, text).items() if not any(w in k or k in w for k in kept)}


def refuse_old_words(data, text, keeps, what):
    left = unexplained(data, text, keeps)
    if left:
        listed = ", ".join(f"'{w}' (from the old {n})" for w, n in sorted(left.items()))
        raise Refused(f"{what} still uses words that only the replaced wording used: {listed}. "
                      "Make it again without them, or, where a word is still right, add --keeps WORD for each")


# ---------- what is out of date ----------

def own_problems(data, entry, root):
    entries = by_name(data)
    problems = []
    for name in entry.get("uses", []):
        used = entries.get(name)
        if used is None:
            problems.append(f"it uses '{name}', which is not on the register")
        elif name not in entry.get("seen", {}):
            problems.append(f"it was made before '{name}' was decided")
        elif entry["seen"][name] != stamp(used):
            problems.append(f"'{name}' changed after it was made")
    texts = [entry.get("value") or "", entry.get("words") or ""]
    for f in entry.get("files", []):
        path = root / f["path"]
        if not path.is_file():
            problems.append(f"its file is gone: {f['path']}")
            continue
        if file_hash(path) != f["sha256"]:
            problems.append(f"its file was edited after it was recorded: {f['path']} (make it again, then record it)")
        texts.append(words_of(path) or "")
    for name, part in old_in(data, "\n".join(texts)):
        problems.append(f"it still says the replaced wording of '{name}': {part[:60]}")
    if entry.get("files"):
        for word, name in sorted(unexplained(data, "\n".join(texts), entry.get("keeps", [])).items()):
            problems.append(f"it still uses '{word}', which only the replaced '{name}' used")
    if entry.get("skill"):
        now = skill_version(entry["skill"])
        if now and entry.get("skill_version") and now != entry["skill_version"]:
            problems.append(f"the skill {entry['skill']} changed after it was made ({entry['skill_version']} to {now})")
    return problems


def redo_order(data):
    """Names with everything an entry uses ahead of it; otherwise list order."""
    entries = by_name(data)
    done, order = set(), []

    def visit(name, path):
        if name in done or name not in entries or name in path:
            return
        for used in entries[name].get("uses", []):
            visit(used, path | {name})
        done.add(name)
        order.append(name)

    for e in data["entries"]:
        visit(e["name"], set())
    return order


def stale(data, root):
    """{name: [reasons]} for everything out of date, in the order to redo it."""
    entries = by_name(data)
    own = {e["name"]: own_problems(data, e, root) for e in data["entries"]}
    bad = {n for n, p in own.items() if p}
    while True:
        more = {e["name"] for e in data["entries"]
                if e["name"] not in bad and any(u in bad for u in e.get("uses", []))}
        if not more:
            break
        bad |= more
    out = {}
    for name in redo_order(data):
        if name in bad:
            waiting = [f"'{u}' is out of date" for u in entries[name].get("uses", []) if u in bad]
            out[name] = own[name] + waiting
    return out


def waiting_for_yes(data):
    return [e["name"] for e in data["entries"] if e.get("approved_once") and not e.get("approved")]


def report(data, root, out=print):
    found = stale(data, root)
    asked = [n for n in waiting_for_yes(data) if n not in found]
    if asked:
        out(f"WAITING FOR A YES: {', '.join(asked)}. Approved before and since redone; they are drafts "
            "until the person says yes (approve NAME --quote).")
    if not found:
        out("CURRENT: nothing on the register is out of date.")
        return found
    entries = by_name(data)
    out(f"OUT OF DATE: {len(found)} to redo or re-check, in this order. Show none of them yet.")
    for number, (name, reasons) in enumerate(found.items(), 1):
        e = entries[name]
        how = f"run {e['skill']} again" if e.get("skill") else ("decide it again" if "files" not in e else "make it again")
        yes = "; it was approved, so ask for their yes on the new one" if e.get("approved_once") else ""
        out(f"{number}. {name}: {'; '.join(reasons)}. Next: {how}{yes}.")
    first = next(iter(found))
    out(f"NEXT: redo '{first}', then record it with set or made; or, if it is truly still right, holds {first} --because \"...\".")
    return found


# ---------- changing the register ----------

def split(value):
    return [v.strip() for v in str(value or "").split(",") if v.strip() and v.strip().lower() != "none"]


def depends(data, name, target, seen=None):
    """True when name uses target, directly or through others."""
    entries, seen = by_name(data), seen or set()
    for used in entries.get(name, {}).get("uses", []):
        if used == target:
            return True
        if used not in seen:
            seen.add(used)
            if depends(data, used, target, seen):
                return True
    return False


def known(data, names):
    entries = by_name(data)
    missing = [n for n in names if n not in entries]
    if missing:
        raise Refused(f"not on the register: {', '.join(missing)}. It has: {', '.join(entries) or 'nothing yet'}")


def every_file(data):
    return [e["name"] for e in data["entries"] if e.get("all_files")]


def snapshot(data, uses):
    entries = by_name(data)
    return {u: stamp(entries[u]) for u in uses if u in entries}


def set_decision(data, name, value, quote=None, uses=None, all_files=False, touches=None, marks=()):
    entries = by_name(data)
    entry = entries.get(name)
    if not str(value).strip():
        raise Refused("a decision needs its value written out")
    touched = split(touches)
    known(data, [t for t in touched if t != name])
    if uses is not None:
        known(data, split(uses))
    if entry is None:
        others = [e["name"] for e in data["entries"]]
        if others and touches is None and not all_files:
            lines = [f"  {e['name']}: {str(e.get('value') or ', '.join(f['path'] for f in e.get('files', [])))[:80]}"
                     for e in data["entries"]]
            raise Refused("this is a new decision. Which of these does it change? Read them, then add "
                          "--touches a,b or --touches none\n" + "\n".join(lines))
        changed = True
        entry = {"name": name, "value": value, "old": []}
        data["entries"].append(entry)
        default = [o for o in others
                   if o not in touched and not any(depends(data, o, t) for t in touched)]
        entry["uses"] = split(uses) if uses is not None else default
    else:
        if "files" in entry:
            raise Refused(f"'{name}' is a made piece; record it again with made")
        changed = entry.get("value") != value
        if not changed and not (quote or touched or marks or all_files or uses is not None):
            return "unchanged"
        if changed:
            entry.setdefault("old", []).append({"value": entry.get("value"), "marks": list(marks)})
            entry["value"] = value
            entry.pop("approved", None)
        elif marks:
            entry.setdefault("old", []).append({"value": "", "marks": list(marks)})
        if uses is not None:
            entry["uses"] = split(uses)
    if quote:
        entry["approved"] = quote
        entry["approved_once"] = True
    if all_files or entry.get("all_files"):
        entry["all_files"] = True
        made_pieces = [o for o in data["entries"] if "files" in o]
        # every file follows this decision, so it is not made from any of them
        entry["uses"] = [u for u in entry["uses"]
                         if not any(u == o["name"] or depends(data, u, o["name"]) for o in made_pieces)]
        for other in made_pieces:
            if name not in other["uses"]:
                other["uses"].append(name)
    for t in touched:
        target = by_name(data)[t]
        if name not in target.setdefault("uses", []):
            target["uses"].append(name)
        target.get("seen", {}).pop(name, None)
        # what changes something cannot also have been made from it
        entry["uses"] = [u for u in entry["uses"] if u != t and not depends(data, u, t)]
    for used in entry["uses"]:
        if used == name or depends(data, used, name):
            raise Refused(f"'{name}' cannot use '{used}': '{used}' is itself made from '{name}'")
    if changed:  # the same words again are no re-check; that is holds
        entry["seen"] = snapshot(data, entry["uses"])
    return "set"


def check_run(skill, record_path):
    path = Path(record_path)
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Refused(f"cannot read the run record {record_path}: {error}")
    page = SKILLS / skill / "SKILL.md"  # a skill kept elsewhere has no table here
    if page.is_file() and list(check_step_record.table_rows(page.read_text(encoding="utf-8"))):
        problems = check_step_record.check(page.parent, record)
    else:
        events = record.get("events") if isinstance(record, dict) else None
        ran = [e for e in events or [] if isinstance(e, dict) and e.get("skill") == skill
               and e.get("status") == "run" and check_step_record.said(e, "found")]
        problems = [] if ran else [f"no event for {skill} with status run and a 'found' of at least 12 characters"]
    if problems:
        shape = f'{{"events": [{{"skill": "{skill}", "status": "run", "found": "what this run found, in a sentence"}}]}}'
        raise Refused("the run record does not pass:\n  " + "\n  ".join(problems) + f"\nThe smallest record is {shape}")
    return file_hash(path)


def made(data, root, name, files, skill=None, record=None, by_hand=None, uses=None, words=None, keeps=()):
    entries = by_name(data)
    before = entries.get(name)
    if before is not None and "files" not in before:
        raise Refused(f"'{name}' is a decision; use set")
    if uses is not None:
        known(data, split(uses))
    so_far = [e["name"] for e in data["entries"] if e["name"] != name]
    chosen = split(uses) if uses is not None else ([] if before else so_far)
    # making something again never drops what it was made from
    for extra in (before or {}).get("uses", []) + every_file(data):
        if extra not in chosen:
            chosen.append(extra)
    chosen = [u for u in chosen if u != name and not depends(data, u, name)]
    out = stale(data, root)
    waiting = [u for u in chosen if u in out]
    if waiting:
        raise Refused(f"'{name}' cannot be recorded on top of something out of date. Redo '{waiting[0]}' first")
    if not files:
        raise Refused("name the file or files that were made")
    listed, unread = [], []
    for f in files:
        path = Path(f).resolve()
        if not path.is_file():
            raise Refused(f"no such file: {f}")
        try:
            rel = path.relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = str(path)
        listed.append({"path": rel, "sha256": file_hash(path)})
        if words_of(path) is None:
            unread.append(f)
    if unread and words is None:
        raise Refused(f"the words in {unread[0]} cannot be read; give them with --words \"...\", or --words none")
    text = "\n".join([words or ""] + [words_of(Path(f)) or "" for f in files])
    old = old_in(data, text)
    if old:
        raise Refused("the new piece still carries replaced wording:\n  " +
                      "\n  ".join(f"'{n}': {p[:60]}" for n, p in old))
    refuse_old_words(data, text, keeps, f"'{name}'")
    entry = {"name": name, "files": listed, "uses": chosen,
             "words": None if words in (None, "none") else words}
    if skill:
        if not record:
            raise Refused("--skill needs --record, the record of that run")
        entry["record"] = check_run(skill, record)
        entry["skill"], entry["skill_version"] = skill, skill_version(skill)
        if before and before.get("record") == entry["record"]:
            raise Refused("this is the record of the earlier run. Making it again means running "
                          f"{skill} again, with its steps, and recording that run")
    elif before and before.get("skill"):
        raise Refused(f"'{name}' was made by {before['skill']}; make it again with that skill "
                      "(--skill and a new --record), not by hand")
    elif not by_hand or len(by_hand.strip()) < 12:
        raise Refused("give --skill and --record, or --by-hand with why no skill made it")
    else:
        entry["by_hand"] = by_hand
    if before:
        entry["approved_once"] = before.get("approved_once", False)
        data["entries"][data["entries"].index(before)] = entry
    else:
        data["entries"].append(entry)
    if keeps:
        entry["keeps"] = list(keeps)
    entry["seen"] = snapshot(data, chosen)
    return "made"


def holds(data, root, name, because, keeps=()):
    known(data, [name])
    entry = by_name(data)[name]
    if len((because or "").strip()) < 20:
        raise Refused("write why it is still right (a sentence, not a word)")
    if any(squash(because) == squash(k) for e in data["entries"] for k in e.get("kept", [])):
        raise Refused("this reason was already given once; say why this one, in particular, is still right")
    out = stale(data, root)
    waiting = [u for u in entry.get("uses", []) if u in out]
    if waiting:
        raise Refused(f"redo or re-check '{waiting[0]}' first; '{name}' uses it")
    hard = [p for p in own_problems(data, entry, root)
            if p.startswith(("it still says", "its file", "it uses"))]
    if hard:
        raise Refused(f"'{name}' cannot be kept as it is: {'; '.join(hard)}")
    keeps = list(entry.get("keeps", [])) + list(keeps)
    text = "\n".join([entry.get("value") or "", entry.get("words") or ""] +
                     [words_of(root / f["path"]) or "" for f in entry.get("files", [])])
    refuse_old_words(data, text, keeps, f"'{name}'")
    if keeps:
        entry["keeps"] = keeps
    entry["seen"] = snapshot(data, entry.get("uses", []))
    if entry.get("skill"):
        entry["skill_version"] = skill_version(entry["skill"])
    entry.setdefault("kept", []).append(because)
    return "holds"


def approve(data, root, name, quote):
    known(data, [name])
    if name in stale(data, root):
        raise Refused(f"'{name}' is out of date; redo it before asking for a yes")
    entry = by_name(data)[name]
    entry["approved"], entry["approved_once"] = quote, True
    return "approved"


# ---------- the check before showing ----------

def show_problems(register, names, texts=()):
    """Problems that stop these entries and texts from being shown."""
    register = Path(register)
    if not register.is_file():
        return [f"register: no file at {register}"]
    try:
        data = load(register)
        known(data, list(names))
    except Refused as error:
        return [f"register: {error}"]
    out = stale(data, register.parent)
    problems = [f"register: '{n}' is out of date: {'; '.join(out[n])}" for n in names if n in out]
    for text in texts:
        words = words_of(text)
        for name, part in old_in(data, words or ""):
            problems.append(f"register: {text} still says the replaced wording of '{name}': {part[:60]}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--register", default=REGISTER)
    sub = parser.add_subparsers(dest="command", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--register", default=argparse.SUPPRESS)
    p = sub.add_parser("set", parents=[common])
    p.add_argument("name")
    p.add_argument("value")
    p.add_argument("--quote")
    p.add_argument("--uses")
    p.add_argument("--all-files", action="store_true")
    p.add_argument("--touches")
    p.add_argument("--old", action="append", default=[])
    p = sub.add_parser("made", parents=[common])
    p.add_argument("name")
    p.add_argument("files", nargs="*")
    p.add_argument("--skill")
    p.add_argument("--record")
    p.add_argument("--by-hand")
    p.add_argument("--uses")
    p.add_argument("--words")
    p.add_argument("--keeps", action="append", default=[])
    p = sub.add_parser("holds", parents=[common])
    p.add_argument("name")
    p.add_argument("--because", required=True)
    p.add_argument("--keeps", action="append", default=[])
    p = sub.add_parser("approve", parents=[common])
    p.add_argument("name")
    p.add_argument("--quote", required=True)
    sub.add_parser("status", parents=[common])
    p = sub.add_parser("check", parents=[common])
    p.add_argument("names", nargs="*")
    p.add_argument("--text", nargs="*", default=[])
    args = parser.parse_args(argv)
    path = Path(args.register)
    root = path.resolve().parent
    try:
        if args.command == "check":
            problems = show_problems(path, args.names, args.text)
            for problem in problems:
                print("FAIL:", problem)
            if not problems:
                print("OK: what is named is current and carries no replaced wording.")
                asked = [n for n in args.names if n in waiting_for_yes(load(path))]
                if asked:
                    print(f"DRAFT: {', '.join(asked)} had a yes before being redone; show it as asking for a new yes.")
            return 1 if problems else 0
        data = load(path)
        if args.command == "status":
            return 1 if report(data, root) else 0
        if args.command == "set":
            done = set_decision(data, args.name, args.value, args.quote, args.uses,
                                args.all_files, args.touches, args.old)
        elif args.command == "made":
            done = made(data, root, args.name, args.files, args.skill, args.record,
                        args.by_hand, args.uses, args.words, args.keeps)
        elif args.command == "holds":
            done = holds(data, root, args.name, args.because, args.keeps)
        else:
            done = approve(data, root, args.name, args.quote)
        save(path, data)
        print(f"OK: {args.name} {done}.")
        report(data, root)
        return 0
    except Refused as error:
        print("REFUSED:", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
