#!/usr/bin/env python3
"""Stop hook: no reply works on, or proposes, a plan step while an earlier one is open.

Claude Code runs this when a reply is finished (.claude/settings.json), so nobody
has to remember to run it. It reads the same work-plan.json as
check_before_show.py, from the top folder of the project. That file is the
owner's own and is never committed (.gitignore).

The reply carries one line with the step it belongs to and the one after it:

    Plan step: S005 (open). Next: S006

A step that needs the owner's pick stays open until they pick, so it stays the
plan step until then. After their pick, mark it done in work-plan.json first. A
reply that belongs to no step writes "Plan step: none, because <why>" and still
names the first open step as "Next".

Blocked:
- no such line, or the line names the wrong step or the wrong next one;
- a sentence that offers, asks about, starts or reports work on a later step, by its id, its
  name or one of its "cues" (a list of words in the plan). Naming a later step in
  a list, or saying that it waits, is fine;
- a plan that cannot be read, or a step closed without the owner's words. Words
  the owner did not say in this session need "recorded": "<where they are kept>";
- plan work with no plan file.

Only the owner moves the order. In the plan file:
    "out_of_order": [{"task": "<id>", "their_words": "<them asking for it>",
                      "told": "<what you told them is open, naming the first open step>"}]
Their words must stand in a message they typed in this session.

Make the plan file from a plan written as text ("### S001. Name" headings with
State, Skills and Owner's OK lines):
    python3 scripts/plan_order_stop.py --import plan.md [--words words.json] > work-plan.json
words.json holds {"<id>": {"their_words": "...", "recorded": "..."}} for closed
steps that needed their yes, and may hold "cues" and "state" for any step. Keep it beside the plan, not in this repository.

It reads words, not intentions: work that a reply does not mention gets through.
No external actions.
"""
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_before_show import PLAN, read_plan, written  # noqa: E402

LINE = re.compile(r"^[\s>*_`-]*Plan step:[\s*_`]*(.+)$", re.I | re.M)
OFFERS = re.compile(
    r"\b(shall|should|can|could|may) (I|we)\b|\b(want|would you like|like) me to\b|\b(I|we)(['’](ll|ve|m|re)| will| can| have| am| are| did| would)\b"
    r"|\bI (made|wrote|drafted|built|found|started|picked|prepared|did|finished|suggest|recommend|propose)\b|\blet['’]?s\b"
    r"|\b(next up|up next|ready (to|for|when)|moving on|here (is|are|'s)|(go|going) (ahead|on) (with|to)|do you want|which (one )?(do|would) you|(please )?pick one)\b"
    r"|ましょう|(します|始めます|進めます|作ります|書きます|探します)か?|(作り|書き|探し|始め|進め|選び|まとめ)ました|次は|どれにしますか|いかがですか", re.I)
WAITS = re.compile(
    r"\b(waits?|waiting|stays? (open|closed|put|paused)|paused|on hold|held|not (now|yet|before|started|touched|until)"
    r"|(haven['’]t|have not|won['’]t|will not|did not|didn['’]t) (start|touch|do|open|work|begin|propose)\w*)\b"
    r"|待ち|待つ|待って|まだ|保留|後回し|着手していません|始めません|進めません", re.I)
PLANNED = re.compile(r"\bS\d{3}\b|\b(project plan|plan step|next step|step \d+)\b|計画|手順\s*\d|次の(手順|ステップ)", re.I)


def owner_messages(path):
    """What the person typed in this session. Tool results and notices are not their words."""
    said = []
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, TypeError, ValueError):
        return said
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict) or entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
            continue
        content = (entry.get("message") or {}).get("content")
        parts = [content] if isinstance(content, str) else [
            p.get("text", "") for p in content or [] if isinstance(p, dict) and p.get("type") == "text"]
        for part in parts:
            part = re.sub(r"<(system-reminder|task-notification|agent-message|cross-session-message)\b.*?</\1>", " ", part, flags=re.S)
            if "[SYSTEM NOTIFICATION" not in part:
                said.append(flat(part))
    return said


def flat(text):
    return re.sub(r"\s+", " ", str(text or "")).strip()


def sentences(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    for line in text.splitlines():
        # An id such as "S006." is a label, not the end of a sentence.
        for piece in re.split(r"(?<=[。！？!?])|(?<=[a-z\)\"'”])\.\s+", line):
            if piece.strip():
                yield piece.strip()


def names(sentence, task, key):
    """True when the sentence is about this step; the rest is the sentence without the step's own name."""
    rest, hit = sentence, False
    if re.search(rf"(?<![A-Za-z0-9]){re.escape(key)}(?![A-Za-z0-9])", sentence):
        hit = True
    for label in [str(task.get("name") or "")] + [str(c) for c in task.get("cues") or []]:
        if len(label) >= 4 and label.lower() in sentence.lower():
            hit = True
            if label == task.get("name"):
                rest = re.sub(re.escape(label), " ", rest, flags=re.I)
    return hit, rest


def check_reply(reply, plan_path, said=()):
    tasks, keys, problems = read_plan(Path(plan_path))
    if problems:
        return problems
    for task, key in zip(tasks, keys):
        words = flat(task.get("their_words"))
        if task["state"] != "open" and (task["state"] == "skipped" or task.get("needs_ok")):
            if not str(task.get("recorded", "")).strip() and not any(words in message for message in said):
                problems.append(f"{key} is closed with words the owner did not say in this session. "
                                "Open it again, or write under 'recorded' where their words are kept")
    if problems:
        return problems
    open_steps = [i for i, t in enumerate(tasks) if t["state"] == "open"]
    if not open_steps:
        return []
    first = open_steps[0]
    allowed = {first}
    for item in json.loads(Path(plan_path).read_text(encoding="utf-8")).get("out_of_order") or []:
        if not isinstance(item, dict) or item.get("task") not in keys:
            continue
        words = flat(item.get("their_words"))
        if written(words) and keys[first] in str(item.get("told", "")) and any(words in message for message in said):
            allowed.add(keys.index(item["task"]))
        else:
            problems.append(f"out_of_order for {item['task']} does not count: it needs the owner's exact words from a message "
                            f"they typed in this session, and what you told them, naming {keys[first]}")

    lines = LINE.findall(reply)
    if len(lines) != 1:
        problems.append(f"write exactly one line 'Plan step: <id> (<open or done>). Next: <id>'; found {len(lines)}")
    else:
        here_text, _, next_text = lines[0].partition("Next:")
        here = [i for i, k in enumerate(keys) if names(here_text, {}, k)[0]]
        following = [i for i, k in enumerate(keys) if names(next_text, {}, k)[0]]
        none = re.match(r"none\b[\s,:]*(because)?(.*)", here_text, re.I)
        if none and not here:
            if not written(none.group(2).strip(" .,*_")):
                problems.append("'Plan step: none' needs 'because <why this reply belongs to no step>'")
            want = first
        elif len(here) != 1:
            problems.append("the line 'Plan step:' names one step of the plan")
            want = None
        else:
            if here[0] > first and here[0] not in allowed:
                problems.append(f"{keys[here[0]]} is out of order: {keys[first]} is still open")
            want = next((i for i in open_steps if i != here[0]), None)
        if want is not None and following != [want]:
            problems.append(f"'Next:' names {keys[want]}, the plan's next open step")

    body = LINE.sub("", reply)
    for sentence in sentences(body):
        for i in open_steps:
            if i in allowed:
                continue
            hit, rest = names(sentence, tasks[i], keys[i])
            if hit and (OFFERS.search(rest) or re.search(r"[?？]", rest)) and not WAITS.search(rest):
                problems.append(f"this works on or proposes {keys[i]} while {keys[first]} is open: “{sentence[:160]}”")
                break
    if problems:
        after = next((keys[i] for i in open_steps if i != first), "none")
        problems.append(f"the plan is {plan_path}. Its first open step is {keys[first]}: {tasks[first].get('name') or ''}. "
                        f"Answer about that step only, drop any offer of a later one, and end with this line: "
                        f"Plan step: {keys[first]} (open). Next: {after}")
    return problems


def import_plan(text, extra):
    """A plan written as text becomes the plan file."""
    tasks = []
    for block in re.split(r"(?m)^#+\s*\**(?=S\d+\.\s)", text)[1:]:
        head, _, body = block.partition("\n")
        key, name = re.match(r"(S\d+)\.\s*(.+?)\**\s*$", head).groups()

        def field(label):
            found = re.search(rf"(?m)^\s*-?\s*\**{label}:?\**:?\s*(.+?)\**\s*$", body)
            return found.group(1).replace("\\", "").strip() if found else ""
        task = {"id": key, "name": name.replace("\\", ""), "state": "done" if re.match(r"Done\b", field("State")) else "open",
                "needs_ok": bool(re.match(r"Yes\b", field("Owner's OK"))),
                "skills": [s.strip() for s in field("Skills").split(",") if s.strip()]}
        task.update(extra.get(key, {}))
        tasks.append(task)
    return {"tasks": tasks}


def main(argv):
    if argv[:1] == ["--import"]:
        extra = json.loads(Path(argv[3]).read_text(encoding="utf-8")) if argv[2:3] == ["--words"] else {}
        print(json.dumps(import_plan(Path(argv[1]).read_text(encoding="utf-8"), extra), ensure_ascii=False, indent=1))
        return 0
    try:
        event = json.load(sys.stdin)
        reply = str(event.get("last_assistant_message") or "")
        root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ".")
        plan = root / PLAN
        said = owner_messages(event.get("transcript_path"))
        if plan.is_file():
            problems = check_reply(reply, plan, said)
        elif PLANNED.search(reply + " " + " ".join(said[-1:])) and not re.search(r"Plan step:[\s*_`]*none\b.{12,}", reply, re.I):
            problems = [f"this reply is about a plan and there is no {PLAN}. Open the owner's plan, make the file "
                        "(--import in scripts/plan_order_stop.py, with the words file kept beside the plan), then answer. If no plan is involved, write "
                        "'Plan step: none, because <why>'"]
        else:
            problems = []
    except Exception as error:  # a check that breaks must not let the reply through
        problems = [f"the plan check could not run: {error!r}"]
    if problems:
        print("The reply is held back by the plan check. Fix it, do not argue with it:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
