"""Local artifact and observation checks. These fixtures are not real sources."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import tempfile
import unittest

from test_creative_dispatch import CombinedGate as _Fixture
from scripts.check_creative import check, prepare, recheck_source

setup = _Fixture.make_board
del _Fixture


class Inspection(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        path = self.folder / "q.txt"
        path.write_text("AB QX7 ZZ", encoding="utf-8")
        url = "https://example.org/q"
        signal = "A 12.5％"
        self.card = dict(url=url, picture=path.name, accessed="2026-01-01", location="L",
                         result="observed", excerpt="QX7", evidence=signal, id="A",
                         recheck=dict(first="T1", second="T2", accessed="2026-01-02", url=url,
                                      location="L", digest=sha256(path.read_bytes()).hexdigest(),
                                      passage="AB QX7", outcome=dict(work=url, url=url, location="R",
                                      evidence=signal, observation="12.5 %")))

    def test_second_read_is_for_this_text_and_file(self):
        self.assertIsNone(recheck_source(self.card, self.folder))
        for change in (dict(first=""), dict(second="T1"), dict(location="K"), dict(url="Z"),
                       dict(accessed="2025-12-01"), dict(passage="QX8"), dict(digest="changed")):
            altered = deepcopy(self.card)
            altered["recheck"].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                recheck_source(altered, self.folder)

    def test_downgrade_unsubstantiated_performance_without_losing_the_work(self):
        read = self.card["recheck"]
        original = read.pop("outcome")
        with self.assertRaises(ValueError):
            recheck_source(self.card, self.folder)
        self.card.update(result="unknown", evidence="unknown")
        self.assertIsNone(recheck_source(self.card, self.folder))
        read["outcome"] = original
        with self.assertRaises(ValueError):
            recheck_source(self.card, self.folder)

    def test_result_and_work_cannot_be_swapped_or_inflated(self):
        for change in (dict(work="Z"), dict(evidence="B"), dict(observation="12.5"),
                       dict(observation="2.5%"), dict(location=""), dict(url="file:///Z", label="Z")):
            altered = deepcopy(self.card)
            altered["recheck"]["outcome"].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                recheck_source(altered, self.folder)
        self.card["recheck"]["outcome"].update(url="https://example.org/r", label="R")
        self.assertEqual(recheck_source(self.card, self.folder), "[A · R](https://example.org/r)")


class Board(unittest.TestCase):
    def setUp(self):
        setup(self)

    def test_unread_source_invalidates_old_choice_and_no_board_can_skip_recheck(self):
        card = self.c["board"]["examples"][0]
        read = card.pop("recheck")
        with self.assertRaisesRegex(ValueError, "Reopen"):
            prepare(self.data, self.folder)
        card["recheck"] = read
        read["second"] += "-changed"
        with self.assertRaisesRegex(ValueError, "stale"):
            check(self.data, self.folder)

    def test_checked_result_also_controls_review_and_named_link(self):
        card = self.c["board"]["examples"][0]
        card["recheck"]["outcome"].update(url="https://example.org/out", label="W")
        result = prepare(self.data, self.folder)
        self.assertIn("[A · W](https://example.org/out)", result["message"])
        self.c["choice"]["receipt"] = result["receipt"]
        self.data["preflight"]["samples"][0]["signal"] = "X"
        with self.assertRaisesRegex(ValueError, "observation"):
            check(self.data, self.folder)
