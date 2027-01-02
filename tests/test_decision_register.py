"""A change to an early decision reaches everything made from it, and stops it being shown."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_before_show  # noqa: E402
import check_step_record  # noqa: E402
import decision_register as register  # noqa: E402

# An invented business: a bread box sent to offices.
OLD_TARGET = "Office managers at firms of 20 to 50 people"
NEW_TARGET = "Parents who order lunch for a school club"


class Chain(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        # A real plan may lie in the top folder; these records belong to none.
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(tmp.name)
        self.dir = Path(tmp.name)
        self.path = self.dir / "decision-register.json"
        self.runs = 0

    # ----- helpers -----
    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = register.main(["--register", str(self.path), *args])
        return code, out.getvalue()

    def ok(self, *args):
        code, out = self.run_cli(*args)
        self.assertEqual(code, 0, out)
        return out

    def refused(self, *args):
        code, out = self.run_cli(*args)
        self.assertEqual(code, 1, out)
        return out

    def file(self, name, text):
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return str(path)

    def record(self, skill):
        self.runs += 1
        events = [{"skill": skill, "status": "run", "found": f"ran the {skill} steps, run {self.runs}"}]
        return self.file(f"run{self.runs}.json", json.dumps({"events": events}))

    def stale(self):
        return register.stale(register.load(self.path), self.dir)

    def make(self, name, text, skill="my-own-skill"):
        return self.ok("made", name, self.file(f"{name}.md", text), "--skill", skill, "--record", self.record(skill))

    def build(self):
        self.ok("set", "target", OLD_TARGET, "--quote", "yes, them")
        self.ok("set", "benefit", "Lunch arrives without anyone having to order it", "--touches", "none")
        self.make("journey", f"Who: {OLD_TARGET}. Step 1: they notice the empty table.")
        self.make("message", "Hello. Your team can have bread on the table every Tuesday.")
        self.assertEqual(self.stale(), {})

    # ----- a change early on -----
    def test_change_reaches_every_later_step_in_order(self):
        self.build()
        out = self.ok("set", "target", NEW_TARGET, "--quote", "change it to parents")
        self.assertEqual(list(self.stale()), ["benefit", "journey", "message"])
        self.assertIn("OUT OF DATE: 3", out)
        self.assertIn("NEXT: redo 'benefit'", out)
        self.assertEqual(self.run_cli("status")[0], 1)
        self.assertEqual(self.run_cli("check", "message")[0], 1)

    def test_nothing_can_be_built_on_something_out_of_date(self):
        self.build()
        self.ok("set", "target", NEW_TARGET)
        out = self.refused("made", "message", self.file("message.md", "A new message."),
                           "--skill", "my-own-skill", "--record", self.record("my-own-skill"))
        self.assertIn("Redo 'benefit' first", out)

    def test_redo_top_down_clears_it(self):
        self.build()
        self.ok("set", "target", NEW_TARGET)
        self.ok("holds", "benefit", "--because", "parents also do not want to place an order")
        self.make("journey", f"Who: {NEW_TARGET}. Step 1: the club starts hungry.")
        self.make("message", "Hello. The club can have bread on the table every Tuesday.")
        self.assertEqual(self.stale(), {})
        self.ok("check", "journey", "message")

    def test_words_only_the_old_value_used_stop_a_keep_and_a_redo(self):
        self.build()
        self.make("journey", "Step 2: the office manager signs up.")
        self.make("message", "Hello. Your team can have bread on the table.")
        self.ok("set", "target", NEW_TARGET)
        self.ok("holds", "benefit", "--because", "parents also do not want to place an order")
        out = self.refused("holds", "journey", "--because", "the steps are the same for any buyer at all")
        self.assertIn("'office'", out)
        patched = self.file("journey.md", f"Who: {NEW_TARGET}. The office manager signs up.")
        self.assertIn("'office'", self.refused("made", "journey", patched, "--skill", "my-own-skill",
                                               "--record", self.record("my-own-skill")))
        self.ok("made", "journey", patched, "--skill", "my-own-skill", "--record", self.record("my-own-skill"),
                "--keeps", "office", "--keeps", "manager")

    def test_one_reason_cannot_keep_everything(self):
        self.ok("set", "goal", "Sell forty boxes a week")
        self.ok("set", "price", "One price per box", "--touches", "none")
        self.ok("set", "route", "Leaflets at the school gate", "--touches", "none")
        self.ok("set", "goal", "Sell sixty boxes a week")
        reason = "I looked at it and it is still right"
        self.ok("holds", "price", "--because", reason)
        self.assertIn("already given", self.refused("holds", "route", "--because", reason))

    def test_redone_approved_piece_stays_listed_until_a_new_yes(self):
        self.build()
        self.ok("approve", "journey", "--quote", "yes")
        self.ok("set", "target", NEW_TARGET, "--quote", "parents now")
        self.ok("holds", "benefit", "--because", "parents also do not want to place an order")
        self.make("journey", f"Who: {NEW_TARGET}.")
        self.assertIn("WAITING FOR A YES", self.run_cli("status")[1])
        self.assertIn("DRAFT: journey", self.ok("check", "journey"))
        self.ok("approve", "journey", "--quote", "yes again")
        self.assertNotIn("WAITING", self.run_cli("status")[1])

    def test_old_wording_left_in_a_redo_is_caught(self):
        self.build()
        self.ok("set", "target", NEW_TARGET)
        self.ok("holds", "benefit", "--because", "parents also do not want to place an order")
        out = self.refused("made", "journey", self.file("journey.md", f"Who: {OLD_TARGET}. Step 1: hunger."),
                           "--skill", "my-own-skill", "--record", self.record("my-own-skill"))
        self.assertIn("replaced wording", out)

    def test_a_copy_nobody_declared_is_still_caught(self):
        self.ok("set", "target", OLD_TARGET)
        self.ok("set", "price", "One price per box, no contract", "--touches", "none")
        self.ok("made", "flyer", self.file("flyer.md", f"For {OLD_TARGET}."), "--uses", "price",
                "--by-hand", "typed for the owner's own use")
        self.ok("set", "target", NEW_TARGET)
        self.assertIn("flyer", self.stale())

    def test_redo_is_a_new_run_not_an_edit(self):
        self.build()
        self.ok("set", "target", NEW_TARGET)
        self.ok("holds", "benefit", "--because", "parents also do not want to place an order")
        page = self.file("journey.md", f"Who: {NEW_TARGET}.")
        self.assertIn("not by hand", self.refused("made", "journey", page, "--by-hand", "just changed the who line"))
        self.assertIn("record of the earlier run",
                      self.refused("made", "journey", page, "--skill", "my-own-skill",
                                   "--record", str(self.dir / "run1.json")))

    def test_edit_after_recording_is_caught(self):
        self.build()
        self.file("journey.md", "Patched by hand.")
        self.assertIn("edited after", self.stale()["journey"][0])
        self.assertIn("'journey' is out of date", self.stale()["message"])

    # ----- a decision made late -----
    def test_new_decision_must_say_what_it_changes(self):
        self.build()
        out = self.refused("set", "channel", "Handwritten cards left at reception")
        self.assertIn("journey", out)
        self.ok("set", "channel", "Handwritten cards left at reception", "--touches", "journey")
        self.assertEqual(list(self.stale()), ["journey", "message"])
        self.assertIn("before 'channel' was decided", self.stale()["journey"][0])

    def test_look_reaches_every_made_file(self):
        self.build()
        self.ok("set", "look", "Approved landscape slide template one", "--touches", "none", "--all-files")
        self.assertEqual(list(self.stale()), ["journey", "message"])

    def test_picture_needs_its_words_and_slides_are_read(self):
        self.ok("set", "tagline", "Bread without the ordering")
        picture = self.dir / "cover.png"
        picture.write_bytes(b"\x89PNG not a real picture")
        self.assertIn("--words", self.refused("made", "cover", str(picture), "--by-hand", "drawn for the cover"))
        self.ok("made", "cover", str(picture), "--by-hand", "drawn for the cover", "--words", "Bread without the ordering")
        slides = self.dir / "slides.pptx"
        with zipfile.ZipFile(slides, "w") as z:
            z.writestr("ppt/slides/slide1.xml", "<a:p><a:r><a:t>Bread without </a:t></a:r><a:r><a:t>the ordering</a:t></a:r></a:p>")
        self.ok("made", "slides", str(slides), "--by-hand", "filled the approved template", "--uses", "cover")
        self.ok("set", "tagline", "Tuesday is bread day")
        found = self.stale()
        self.assertTrue(any("replaced wording" in r for r in found["slides"]), found)
        self.assertTrue(any("replaced wording" in r for r in found["cover"]), found)

    def test_short_replaced_wording_can_be_named(self):
        self.ok("set", "goal", "10 trials by March")
        self.ok("set", "goal", "25 trials by March", "--old", "10 trials")
        self.assertIn("replaced wording", self.refused(
            "made", "plan", self.file("plan.md", "Aim: 10 trials."), "--by-hand", "typed for the owner"))

    # ----- the check before showing -----
    def shown(self, text, entries, none=""):
        page = self.file("shown.txt", text)
        record = check_before_show.template([page])
        record["finish"] = {"read": ["ja-en-anti-slop/SKILL.md"],
                            "checks": {c: "read every line, nothing to mend" for c in check_before_show.CHECKS}}
        record["voice"] = {"source": "no voice is locked for this work", "found": "plain words throughout"}
        record["words"] = {"reader": "a fixture reader", "source": "no writing of theirs was found",
                           "found": "everyday words throughout"}
        record["disclaimers"] = {"reader": "a reader who did not write it", "found": "none in any line", "kept": []}
        record["pages"] = {"none": "only the words of one chat message are shown"}
        record["board"] = {"none": "no board of real examples is shown here"}
        record["step"] = {"none": "a fixture line that belongs to no plan"}
        record["range"] = {"none": "a fixture page, with no type or style to choose"}
        record["new_wording"] = {"none": "a fixture line, written for no audience"}
        record["register"] = {"file": str(self.path) if entries is not None else "", "entries": entries or [], "none": none}
        return check_before_show.check(record, [page], self.dir)

    def test_nothing_out_of_date_can_be_shown(self):
        self.build()
        self.assertEqual(self.shown("The journey, for your yes.", ["journey"]), [])
        self.ok("set", "target", NEW_TARGET)
        problems = self.shown("The journey, for your yes.", ["journey"])
        self.assertTrue(any("'journey' is out of date" in p for p in problems), problems)

    def test_shown_text_with_replaced_wording_fails(self):
        self.build()
        self.ok("set", "target", NEW_TARGET)
        problems = self.shown(f"Written for {OLD_TARGET}.", [], "this message shows no recorded piece")
        self.assertTrue(any("replaced wording" in p for p in problems), problems)

    def test_none_is_refused_beside_a_register(self):
        self.build()
        problems = self.shown("A page.", None, "nothing here was decided earlier")
        self.assertTrue(any("'none' cannot be used" in p for p in problems), problems)


class ChainRecord(unittest.TestCase):
    """The run record of a chain: 'done' does not survive a change upstream."""

    def record(self, *extra):
        plan = [{"name": n, "skill": n, "answer": n != "message"} for n in ("strategy", "journey", "message")]
        events = []
        for name in ("strategy", "journey", "message"):
            events += self.step(name)
        return {"plan": plan, "events": events + list(extra)}

    def step(self, name, answer=True):
        events = [{"step": "recap", "now": name, "done": "-", "skill": name, "next": "-"},
                  {"step": "begin", "name": name},
                  {"step": "output", "name": name, "output": f"the {name} sheet, written out"}]
        if answer and name != "message":
            events.append({"step": "answer", "name": name, "quote": "yes"})
        return events

    def test_new_result_upstream_reopens_the_later_steps(self):
        problems = check_step_record.check_chain(self.record(*self.step("strategy")))
        self.assertEqual([p.split(":")[0] for p in problems], ["journey", "message"])

    def test_redone_in_order_passes(self):
        redo = self.step("strategy") + self.step("journey") + self.step("message")
        self.assertEqual(check_step_record.check_chain(self.record(*redo)), [])

    def test_change_said_in_chat_reopens_the_step_itself(self):
        change = {"step": "change", "name": "strategy", "quote": "aim at parents instead"}
        problems = check_step_record.check_chain(self.record(change))
        self.assertEqual([p.split(":")[0] for p in problems], ["strategy", "journey", "message"])

    def test_skipping_ahead_of_an_out_of_date_step_fails(self):
        redo = self.step("strategy") + self.step("message")
        problems = check_step_record.check_chain(self.record(*redo))
        self.assertTrue(any("is out of date" in p and p.startswith("message") for p in problems), problems)

    def test_holds_needs_a_reason_and_clean_steps_above(self):
        change = self.step("strategy")
        keep = {"step": "holds", "name": "journey", "because": "the journey never named the old target"}
        rest = {"step": "holds", "name": "message", "because": "the message speaks to anyone at all"}
        self.assertEqual(check_step_record.check_chain(self.record(*change, keep, rest)), [])
        self.assertTrue(check_step_record.check_chain(self.record(*change, rest, keep)))


if __name__ == "__main__":
    unittest.main()
