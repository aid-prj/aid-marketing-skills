import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_before_show as gate  # noqa: E402


class BeforeShow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        # A real plan may lie in the top folder; these records belong to none.
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.file = str(Path(self.tmp.name) / "page.txt")
        self.write("これは見せる文です。\n")

    def write(self, text):
        Path(self.file).write_text(text, encoding="utf-8")

    def record(self):
        r = gate.template([self.file])
        r["finish"]["read"] = ["skills/ja-en-anti-slop/SKILL.md", "references/japanese-review.md", "references/rules.md"]
        r["finish"]["checks"] = {c: "read every line, nothing to mend here" for c in gate.CHECKS}
        r["voice"] = {"source": "the locked voice page and tone rules", "found": "each line keeps the rules of the voice"}
        r["words"] = {"reader": "the people this message goes to", "source": "their own posts about the subject",
                      "found": "each word is one they use themselves"}
        r["disclaimers"] = {"reader": "a second reader who did not write it", "found": "no disclaimer in any line", "kept": []}
        r["pages"] = {"none": "only the words of one chat message are shown"}
        r["new_wording"] = {"none": "a fixture line, written for no audience"}
        r["register"] = {"none": "a one-off line, made from no earlier decision"}
        r["range"] = {"none": "a status line, with no type or style to choose"}
        r["board"] = {"none": "no board of real examples is shown here"}
        r["step"] = {"none": "a fixture line that belongs to no plan"}
        return r

    def picture(self, width, height, name="sheet.png"):
        path = str(Path(self.tmp.name) / name)
        Image.new("RGB", (width, height), "white").save(path)
        return path

    def with_page(self, path):
        r = self.record()
        r["shown"] += gate.template([path])["shown"]
        r["pages"] = {Path(path).name: "the approved one-page template, page one"}
        return r

    def ranged(self, kept=("how-to", "comparison", "offer"), dropped=(), style=None):
        r = self.record()
        r["range"] = {"types": {"kept": list(kept), "dropped": list(dropped)},
                      "style": style if style is not None else
                      {"kept": ["plain, direct"], "tone": "the locked voice page, its first rule"}}
        return r

    def board(self, fits=True, seen="the headline asks it"):
        r = self.record()
        r["board"] = {"rules": [{"id": "polite", "rule": "is it written politely to the reader?",
                                 "from": "the locked voice page"}],
                      "pieces": [{"name": "one", "link": "https://example.com/a",
                                  "checks": {"polite": {"fits": fits, "seen": seen}}}]}
        return r

    def deck(self, *urls):
        path = str(Path(self.tmp.name) / "board.pptx")
        rels = "".join(f'<Relationship Id="r{i}" Type="hyperlink" Target="{u}" TargetMode="External"/>'
                       for i, u in enumerate(urls))
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("ppt/presentation.xml", '<p:presentation><p:sldSz cx="12192000" cy="6858000"/></p:presentation>')
            z.writestr("ppt/slides/_rels/slide1.xml.rels", f"<Relationships>{rels}</Relationships>")
        return path

    def with_deck(self, r, path):
        r["shown"] += gate.template([path])["shown"]
        r["pages"] = {Path(path).name: "the approved one-page template, page one"}
        return gate.check(r, [self.file, path])

    def test_a_screened_board_passes(self):
        self.assertEqual(gate.check(self.board(), [self.file]), [])
        self.assertEqual(self.with_deck(self.board(), self.deck("https://example.com/a")), [])

    def test_board_is_needed(self):
        r = self.record()
        del r["board"]
        self.assertTrue(any(p.startswith("board:") for p in gate.check(r, [self.file])))
        r["board"] = {"none": ""}
        self.assertTrue(any(p.startswith("board:") for p in gate.check(r, [self.file])))

    def test_a_piece_that_does_not_fit_is_not_hung(self):
        for r in (self.board(fits=False), self.board(fits="yes")):
            self.assertTrue(any("it is not hung" in p for p in gate.check(r, [self.file])))
        r = self.board()
        r["board"]["pieces"][0]["checks"] = {}
        self.assertTrue(any("was not answered" in p for p in gate.check(r, [self.file])))
        self.assertTrue(any("opened piece" in p for p in gate.check(self.board(seen=""), [self.file])))

    def test_pieces_need_a_screen_and_a_link(self):
        r = self.board()
        r["board"]["rules"] = []
        self.assertTrue(any("write the screen" in p for p in gate.check(r, [self.file])))
        r = self.board()
        del r["board"]["pieces"][0]["link"]
        self.assertTrue(any("link that was opened" in p for p in gate.check(r, [self.file])))

    def test_a_deck_link_nobody_screened_fails(self):
        path = self.deck("https://example.com/a", "https://example.com/unscreened")
        self.assertTrue(any("unscreened is neither" in p for p in self.with_deck(self.board(), path)))
        self.assertTrue(any("is neither" in p for p in self.with_deck(self.record(), path)))
        r = self.board()
        r["board"]["other_links"] = {"https://example.com/unscreened": "our own rules page, not a piece"}
        self.assertEqual(self.with_deck(r, path), [])

    def test_wide_types_and_one_style_pass(self):
        self.assertEqual(gate.check(self.ranged(), [self.file]), [])

    def test_range_is_needed(self):
        r = self.record()
        del r["range"]
        self.assertTrue(any(p.startswith("range:") for p in gate.check(r, [self.file])))

    def test_one_type_needs_the_others_looked_at(self):
        self.assertTrue(gate.check(self.ranged(kept=["how-to"]), [self.file]))
        left = [{"type": "customer story", "because": "no customer has used it yet, so there is none to tell"}]
        self.assertEqual(gate.check(self.ranged(kept=["how-to"], dropped=left), [self.file]), [])

    def test_a_type_is_not_dropped_for_work_or_number(self):
        for because in ("there are too many of them already", "it is more work than the others"):
            r = self.ranged(dropped=[{"type": "video", "because": because}])
            self.assertTrue(any("does not make a type not apply" in p for p in gate.check(r, [self.file])))

    def test_one_reason_does_not_drop_several(self):
        why = "this does not apply to this business"
        r = self.ranged(dropped=[{"type": "video", "because": why}, {"type": "poll", "because": why}])
        self.assertTrue(any("own reason" in p for p in gate.check(r, [self.file])))

    def test_styles_are_one_or_two_with_their_tone(self):
        three = {"kept": ["a", "b", "c"], "tone": "the locked voice page, its first rule"}
        self.assertTrue(gate.check(self.ranged(style=three), [self.file]))
        self.assertTrue(gate.check(self.ranged(style={"kept": ["a"]}), [self.file]))
        asking = {"asking": "which of these three looks, before any tone is locked"}
        self.assertEqual(gate.check(self.ranged(style=asking), [self.file]), [])

    def test_new_wording_cannot_skip_the_range(self):
        r = self.record()
        r["new_wording"] = {Path(self.file).name: {"board": "a board of eight real ones", "picked": "2 and 5"}}
        self.assertTrue(any("newly written line has a type" in p for p in gate.check(r, [self.file])))

    def test_landscape_page_passes(self):
        path = self.picture(1600, 900)
        self.assertEqual(gate.check(self.with_page(path), [self.file, path]), [])

    def test_tall_page_fails_in_every_format(self):
        deck = Path(self.tmp.name) / "deck.pptx"
        with zipfile.ZipFile(deck, "w") as package:
            package.writestr("ppt/presentation.xml", '<p:presentation><p:sldSz cx="6858000" cy="12192000"/></p:presentation>')
        paper = Path(self.tmp.name) / "paper.docx"
        with zipfile.ZipFile(paper, "w") as package:
            package.writestr("word/document.xml", "<w:document><w:body/></w:document>")
        drawing = Path(self.tmp.name) / "drawing.svg"
        drawing.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 900"/>', encoding="utf-8")
        for path in [self.picture(1170, 3000), self.picture(1080, 1920, "story.jpg"),
                     self.picture(595, 842, "a4.pdf"), str(deck), str(paper), str(drawing)]:
            with self.subTest(path=Path(path).name):
                found = gate.check(self.with_page(path), [self.file, path])
                self.assertTrue(any("taller than wide" in p for p in found), found)

    def test_picture_saved_under_a_text_name_is_still_measured(self):
        path = self.picture(900, 1600, "sheet.png")
        renamed = Path(path).with_name("sheet.txt")
        Path(path).rename(renamed)
        found = gate.check(self.with_page(str(renamed)), [self.file, str(renamed)])
        self.assertTrue(any("taller than wide" in p for p in found), found)

    def test_unmeasurable_file_fails(self):
        path = Path(self.tmp.name) / "sheet.bin"
        path.write_bytes(b"\x00\xfe\xff\x81 not a known picture")
        found = gate.check(self.with_page(str(path)), [self.file, str(path)])
        self.assertTrue(any("cannot be measured" in p for p in found), found)

    def test_tall_picture_needs_their_words_and_a_document_is_never_tall(self):
        picture = self.picture(1080, 1920, "story.png")
        r = self.with_page(picture)
        r["tall_asked"] = {"story.png": "their words: make me one vertical story video still"}
        self.assertEqual(gate.check(r, [self.file, picture]), [])
        paper = self.picture(595, 842, "a4.pdf")
        r = self.with_page(paper)
        r["tall_asked"] = {"a4.pdf": "their words: make me one vertical story video still"}
        self.assertTrue(any("taller than wide" in p for p in gate.check(r, [self.file, paper])))

    def test_pages_must_be_named_and_given(self):
        r = self.record()
        del r["pages"]
        self.assertTrue(any(p.startswith("pages:") for p in gate.check(r, [self.file])))
        r = self.record()
        r["pages"] = {"sheet.png": "the approved one-page template, page one"}
        self.assertTrue(any("not given to the check" in p for p in gate.check(r, [self.file])))

    def test_new_wording_needs_a_board_and_their_pick(self):
        r = self.record()
        del r["new_wording"]
        self.assertTrue(any(p.startswith("new_wording:") for p in gate.check(r, [self.file])))
        r = self.record()
        r["new_wording"] = {"page.txt": {"picked": "2 and 4"}}
        self.assertTrue(any("board" in p for p in gate.check(r, [self.file])))
        r["new_wording"] = {"page.txt": {"board": "the board of eight real messages"}}
        self.assertTrue(any("picked" in p for p in gate.check(r, [self.file])))
        r["new_wording"] = {"page.txt": {"board": "the board of eight real messages", "picked": "2 and 4"}}
        r["range"] = self.ranged()["range"]
        self.assertEqual(gate.check(r, [self.file]), [])

    def test_a_drafted_message_cannot_be_called_no_new_wording(self):
        for opening in ["はじめまして、記事を読みました。", "突然のご連絡失礼します。", "Hi, I read your post.", "件名：ご相談"]:
            self.write(opening + "\n")
            found = gate.check(self.record(), [self.file])
            self.assertTrue(any("newly written message" in p for p in found), opening)

    def test_complete_record_passes(self):
        self.assertEqual(gate.check(self.record(), [self.file]), [])

    def test_edit_after_the_pass_fails(self):
        r = self.record()
        self.write("直した文です。\n")
        self.assertTrue(any("not the text on record" in p for p in gate.check(r, [self.file])))

    def test_heading_search_is_not_a_read(self):
        r = self.record()
        r["finish"]["read"] = []
        self.assertTrue(any("was not read" in p for p in gate.check(r, [self.file])))

    def test_missing_or_empty_check_fails(self):
        r = self.record()
        r["finish"]["checks"]["conduct"] = "ok"
        self.assertTrue(any("conduct" in p for p in gate.check(r, [self.file])))

    def test_lines_not_read_against_the_voice_fail(self):
        r = self.record()
        r["voice"] = {"source": "", "found": ""}
        self.assertTrue(any("voice." in p for p in gate.check(r, [self.file])))

    def test_words_not_taken_from_the_reader_fail(self):
        r = self.record()
        r["words"] = {"reader": "the people this message goes to", "source": "", "found": ""}
        problems = gate.check(r, [self.file])
        self.assertTrue(any("words.source" in p for p in problems))
        self.assertTrue(any("words.found" in p for p in problems))
        del r["words"]
        self.assertTrue(any("words.reader" in p for p in gate.check(r, [self.file])))

    def test_disclaimer_marks_fail(self):
        for line in ["まだ、その姿にはなっていません。", "効果は未確認です。", "AIDは便利です（仮説）", "This is not yet tested."]:
            self.write(line + "\n")
            self.assertTrue(any("disclaimer mark" in p for p in gate.check(self.record(), [self.file])), line)

    def test_kept_words_need_a_reason(self):
        self.write("承認済みの行：未確認は書かない。\n")
        r = self.record()
        r["disclaimers"]["kept"] = [{"text": "未確認は書かない", "because": ""}]
        self.assertTrue(gate.check(r, [self.file]))
        r["disclaimers"]["kept"][0]["because"] = "approved wording quoted as it stands"
        self.assertEqual(gate.check(r, [self.file]), [])

    def test_every_skill_and_source_of_the_task_is_on_record(self):
        plan = {"tasks": [{"name": "draft", "skills": ["brand-holotype", "ja-en-anti-slop"], "sources": ["the owner's corrections"]}]}
        r = self.record()
        problems = gate.check_task(r, plan, "draft")
        self.assertEqual(len(problems), 3)
        r["task"] = {"skills": {"brand-holotype": {"status": "blocked", "missing": "the locked sheet is not readable", "tried": "opened the Drive link twice"},
                                "ja-en-anti-slop": {"status": "run", "found": "two lines mended on this text"}},
                     "sources": {"the owner's corrections": "no line repeats what they turned down"}}
        self.assertEqual(gate.check_task(r, plan, "draft"), [])

    def test_plan_without_the_task_fails(self):
        self.assertTrue(gate.check_task(self.record(), {"tasks": []}, "draft"))

    def planned(self, tasks, **step):
        path = Path(self.tmp.name) / gate.PLAN
        path.write_text(json.dumps({"tasks": tasks}), encoding="utf-8")
        self.write("Next is S002, the pinned settings.\n")
        r = self.record()
        r["step"] = dict({"plan": gate.PLAN, "next": "S002", "said": "Next is S002"}, **step)
        return [p for p in gate.check(r, [self.file], self.tmp.name) if p.startswith(("step", "plan"))]

    PLAN_STEPS = [{"id": "S001", "state": "done"}, {"id": "S002", "state": "open"},
                  {"id": "S003", "state": "open"}, {"id": "S004", "state": "open"}]

    def test_the_first_open_step_may_be_shown(self):
        self.assertEqual(self.planned(self.PLAN_STEPS, task="S001"), [])
        self.assertEqual(self.planned(self.PLAN_STEPS, task="S002", next="S003", said="Next is S002"), [])

    def test_a_later_step_is_blocked_while_an_earlier_one_is_open(self):
        problems = self.planned(self.PLAN_STEPS, task="S004")
        self.assertTrue(any("S004 is out of order, S002 is still open" in p for p in problems), problems)

    def test_only_the_owners_words_move_the_order_and_they_are_told_what_stays_open(self):
        asked = {"their_words": "do S004 now, before the rest", "told": ""}
        self.assertTrue(self.planned(self.PLAN_STEPS, task="S004", out_of_order=asked))
        asked["told"] = "S002 and S003 are still open before it"
        self.assertEqual(self.planned(self.PLAN_STEPS, task="S004", out_of_order=asked), [])

    def test_the_hand_over_names_the_plans_next_step(self):
        self.assertTrue(self.planned(self.PLAN_STEPS, task="S001", next="S003"))
        self.assertTrue(self.planned(self.PLAN_STEPS, task="S001", said="Shall I find some articles?"))

    def test_a_step_is_not_closed_without_the_owners_yes(self):
        steps = [{"id": "S001", "state": "done", "needs_ok": True}, {"id": "S002", "state": "open"}]
        self.assertTrue(self.planned(steps, task="S002", next="", said=""))
        steps[0]["their_words"] = "Lock it"
        self.assertEqual(self.planned(steps, task="S002", next="", said=""), [])

    def test_a_plan_beside_the_work_cannot_be_waved_away(self):
        (Path(self.tmp.name) / gate.PLAN).write_text(json.dumps({"tasks": self.PLAN_STEPS}), encoding="utf-8")
        self.assertTrue(any("'none' is not accepted" in p for p in gate.check(self.record(), [self.file], self.tmp.name)))
        r = self.record()
        del r["step"]
        self.assertTrue(any(p.startswith("step:") for p in gate.check(r, [self.file], self.tmp.name)))

    def test_no_record_fails(self):
        self.assertEqual(gate.main([str(Path(self.tmp.name) / "none.json"), self.file]), 1)


if __name__ == "__main__":
    unittest.main()
