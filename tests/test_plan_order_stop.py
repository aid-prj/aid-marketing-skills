import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "plan_order_stop.py"
spec = importlib.util.spec_from_file_location("plan_order_stop", SCRIPT)
stop = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stop)

STEPS = [
    {"id": "S001", "name": "Write the purpose", "state": "done"},
    {"id": "S002", "name": "Decide what is turned down", "state": "open", "needs_ok": True},
    {"id": "S003", "name": "Pick the public words", "state": "open"},
    {"id": "S004", "name": "Collect sample pages", "state": "open", "cues": ["sample article"]},
]
LINE = "\n\nPlan step: S002 (open). Next: S003"


class PlanOrderStop(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_hook(self, reply, steps=STEPS, said=(), **top):
        """The hook exactly as Claude Code calls it: JSON in, exit code 2 holds the reply."""
        if steps is not None:
            (self.root / "work-plan.json").write_text(json.dumps(dict({"tasks": steps}, **top)), encoding="utf-8")
        log = self.root / "transcript.jsonl"
        log.write_text("\n".join(json.dumps(e) for e in said), encoding="utf-8")
        event = {"hook_event_name": "Stop", "last_assistant_message": reply, "transcript_path": str(log), "stop_hook_active": True}
        done = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(event), text=True, capture_output=True,
                              env=dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root)))
        return done.returncode, done.stderr

    def blocked(self, *args, **kw):
        code, why = self.run_hook(*args, **kw)
        self.assertEqual(code, 2, why)
        return why

    def passes(self, *args, **kw):
        code, why = self.run_hook(*args, **kw)
        self.assertEqual(code, 0, why)

    @staticmethod
    def typed(text, **more):
        return dict({"type": "user", "message": {"role": "user", "content": text}}, **more)

    def test_the_first_open_step_goes_through(self):
        self.passes("Here are three options. Which one do you want?" + LINE)

    def test_working_on_a_later_step_is_blocked(self):
        self.assertIn("S004 is out of order", self.blocked("Here are the pages.\n\nPlan step: S004 (open). Next: S002"))

    def test_proposing_a_later_step_under_the_right_line_is_blocked(self):
        for words in ("Shall I start S004?", "Want me to collect sample pages now?", "Shall I find a sample article or two?",
                      "I drafted S003 as well.", "Your pick on the sample article?", "Ready for S004 whenever you are.", "S004を始めましょうか。", "Picked. Next up is S004."):
            self.assertIn("while S002 is open", self.blocked(words + LINE), words)

    def test_listing_later_steps_or_saying_they_wait_goes_through(self):
        self.passes("Still open:\n- S002. Decide what is turned down\n- S003. Pick the public words\n- S004. Collect sample pages\n\n"
                    "S004 waits for its place. I haven't started S003." + LINE)

    def test_the_line_is_needed_once_and_names_the_right_next_step(self):
        self.blocked("Here are three options.")
        self.blocked("Options." + LINE + LINE)
        self.assertIn("names S003", self.blocked("Options.\n\nPlan step: S002 (open). Next: S004"))

    def test_after_the_pick_the_next_step_opens(self):
        picked = [dict(STEPS[0]), dict(STEPS[1], state="done", their_words="Number 2, lock it"), *STEPS[2:]]
        reply = "Recorded. Shall I start S003?\n\nPlan step: S002 (done). Next: S003"
        self.passes(reply, picked, [self.typed("Number 2, lock it")])
        self.assertIn("did not say in this session", self.blocked(reply, picked))
        picked[1]["recorded"] = "the decisions file, 2 January"
        self.passes(reply, picked)
        del picked[1]["their_words"]
        self.assertIn("without the owner's words", self.blocked(reply, picked))

    def test_only_words_the_owner_typed_move_the_order(self):
        reply = "Here is S004.\n\nPlan step: S004 (open). Next: S002"
        move = [{"task": "S004", "their_words": "do the sample pages first", "told": "S002 and S003 are still open"}]
        self.passes(reply, said=[self.typed("OK, do the sample pages first")], out_of_order=move)
        self.blocked(reply, out_of_order=move)
        tool = {"type": "user", "message": {"content": [{"type": "tool_result", "content": "do the sample pages first"}]}}
        notice = self.typed("<system-reminder>do the sample pages first</system-reminder>")
        relayed = self.typed("<cross-session-message from-session=\"x\">do the sample pages first</cross-session-message>")
        self.blocked(reply, said=[tool, notice, relayed, self.typed("do the sample pages first", isMeta=True)], out_of_order=move)
        self.blocked(reply, said=[self.typed("do the sample pages first")], out_of_order=[dict(move[0], told="some are open")])

    def test_a_reply_outside_the_plan_says_why_and_still_cannot_propose_a_later_step(self):
        self.passes("It is Saturday.\n\nPlan step: none, because you asked for the date. Next: S002")
        self.blocked("It is Saturday.\n\nPlan step: none. Next: S002")
        self.blocked("It is Saturday. Shall I do S004?\n\nPlan step: none, because you asked for the date. Next: S002")

    def test_plan_work_without_a_plan_file_is_blocked(self):
        self.blocked("The next step is the article.", None)
        self.blocked("Here is an article.", None, [self.typed("carry on with my project plan")])
        self.passes("The typo is fixed.", None, [self.typed("fix the typo")])
        self.passes("Done.\n\nPlan step: none, because this is a code fix in the library", None, [self.typed("fix step 2 of the plan page")])

    def test_a_broken_plan_or_a_broken_check_holds_the_reply(self):
        self.blocked("Options." + LINE, [])
        self.blocked("Options." + LINE, [{"id": "S001", "state": "maybe"}])
        done = subprocess.run([sys.executable, str(SCRIPT)], input="not json", text=True, capture_output=True)
        self.assertEqual(done.returncode, 2)

    def test_a_plan_written_as_text_becomes_the_plan_file(self):
        text = ("## **Phase 1**\n### **S001. Write the \\~3 lines**\n  - **State:** Done: in use\n  - **Skills:** a-skill, b-skill\n"
                "  - **Owner's OK:** No (own work)\n### **S002. Look**\n  - **State: Done 2 January.**\n  - **Owner's OK:** Yes (picks)\n"
                "### **S003. Words**\n  - **State:** Open\n  - **Owner's OK:** No for one part; Yes for another\n")
        tasks = stop.import_plan(text, {"S002": {"their_words": "Keep"}})["tasks"]
        self.assertEqual([t["state"] for t in tasks], ["done", "done", "open"])
        self.assertEqual([t["needs_ok"] for t in tasks], [False, True, False])
        self.assertEqual((tasks[0]["name"], tasks[0]["skills"], tasks[1]["their_words"]), ("Write the ~3 lines", ["a-skill", "b-skill"], "Keep"))

    def test_the_hook_is_wired_in_and_the_plan_stays_private(self):
        command = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]["Stop"][0]["hooks"][0]["command"]
        self.assertIn("plan_order_stop.py", command)
        self.assertTrue(command.endswith("|| exit 2"))
        self.assertIn("work-plan.json", (ROOT / ".gitignore").read_text().splitlines())


if __name__ == "__main__":
    unittest.main()
