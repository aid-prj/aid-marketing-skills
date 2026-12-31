"""Synthetic metadata only. Exercise the same checker as real return paths."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image

from creative_fixture import attach_comparison, check
from scripts.creative_evidence import assess, check_only, options_key, registry
from scripts.render_reference_board import render
from test_check_preflight import record


def day(ago=0):
    return (datetime.now(timezone.utc).date() - timedelta(days=ago)).isoformat()


def identifier(method):
    return next(k for k, m in registry().items() if m == method)


def configure(c, method):
    measurements = {}
    for index, card in enumerate(c["board"]["examples"]):
        ident = card["id"]
        card.update(brand_id=str(index % 2), published=True, result="observed",
                    evidence="30", accessed=day())
        card["recheck"].update(accessed=day(), outcome=dict(
            work=card["url"], url=card["url"], location="L", evidence="30",
            observation="30 29 31 10 11 0 16% 1 -2"))
        m = measurements[ident] = dict(source=card["url"], location="L")
        if method == "A":
            m.update(change=16, unit="%", metric="signups", start=day(90), end=day(1))
        elif method == "B":
            fields = dict(author=ident, medium="post", metric="M", window="W")
            m.update(**fields, latest=True, history_location="L", count=30, previous=[
                dict(**fields, url=card["url"] + "/" + str(i), opened=True, published=day(i),
                     count=9 if i < 10 else 11) for i in range(20)])
        elif method == "C":
            m.update(ad_id=ident, current_id=ident, first_seen=day(30), active=True)
            card["recheck"]["outcome"]["observation"] += " ad %s running since %s" % (ident, day(30))
        elif method == "D":
            m.update(term="T", market="Q", rank=10, searched=day())
        elif method == "E":
            m.update(metric="reviews", count=30)
        elif method == "N":
            card.update(result="unknown", evidence="U")
            del card["recheck"]["outcome"]
            m.update(basis="B")
    spec = dict(id=identifier(method), method=method, term="T", market="Q",
                measurements=measurements)
    c["evidence"] = dict(date=day(), decisions={"D": spec})
    return spec


def stage(method):
    cards = [dict(id=i, url="https://example.org/" + i, opened=True, inspected=True,
                  decisions=["D"], recheck={}) for i in "ABC"]
    c = dict(board=dict(decisions=["D"], examples=cards))
    spec = configure(c, method)
    return c, spec["measurements"]["A"]


class Numbers(unittest.TestCase):
    def quality(self, c):
        return assess(c)["decisions"]["D"]["enough"]

    def test_scope_and_denominators(self):
        for method in "ABCDEN":
            with self.subTest(method=method):
                c, _ = stage(method)
                self.assertTrue(self.quality(c))
                cards = c["board"]["examples"]
                cards[1]["brand_id"] = "０"
                self.assertFalse(self.quality(c))
                cards[1]["brand_id"] = "1"
                cards[0]["published"] = False
                with self.assertRaises(ValueError):
                    assess(c)
                cards.pop(0)
                with self.assertRaises(ValueError):
                    assess(c)
                del c["evidence"]["decisions"]["D"]["measurements"]["A"]
                self.assertFalse(self.quality(c))

    def test_published_change_and_location(self):
        c, m = stage("A")
        m.update(change=-2)
        self.assertFalse(self.quality(c))
        m.update(change=16, source="https://example.org/B")
        with self.assertRaises(ValueError):
            assess(c)
        m.update(source="https://example.org/A", end=day(100))
        with self.assertRaises(ValueError):
            assess(c)
        m.update(end=day(), change=111)
        with self.assertRaises(ValueError):
            assess(c)

    def test_one_work_or_ad_never_supplies_two_examples(self):
        c, m = stage("C")
        cards = c["board"]["examples"]
        cards[1]["url"] = cards[0]["url"] + "?utm_source=R"
        with self.assertRaisesRegex(ValueError, "copies"):
            assess(c)
        cards[1]["url"] = "https://example.org/B"
        m.update(ad_id="B", current_id="B")
        with self.assertRaisesRegex(ValueError, "one active ad"):
            assess(c)

    def test_same_author_last_twenty(self):
        c, m = stage("B")
        m.update(count=29)
        self.assertFalse(self.quality(c))
        m.update(count=30)
        for modification in (dict(opened=False), dict(author="wrong"), dict(medium="video"),
                             dict(metric="x"), dict(window="x"), dict(url=m["previous"][0]["url"])):
            copy = deepcopy(c)
            copy["evidence"]["decisions"]["D"]["measurements"]["A"]["previous"][1].update(modification)
            with self.assertRaises(ValueError):
                assess(copy)
        for row in m["previous"]:
            row["count"] = 0
        self.assertFalse(self.quality(c))
        m["previous"].pop()
        with self.assertRaises(ValueError):
            assess(c)
        m.clear()
        m.update(missing="M")
        self.assertFalse(self.quality(c))

    def test_same_running_ad_and_fresh_search(self):
        c, m = stage("C")
        m.update(first_seen=day(29))
        self.assertFalse(self.quality(c))
        m.update(first_seen=day(30), active=False)
        self.assertFalse(self.quality(c))
        m.update(current_id="X")
        with self.assertRaises(ValueError):
            assess(c)
        c, m = stage("D")
        m.update(rank=11)
        self.assertFalse(self.quality(c))
        m.update(rank=1, searched=day(1))
        self.assertFalse(self.quality(c))
        m.update(term="U")
        with self.assertRaises(ValueError):
            assess(c)

    def test_count_and_registration(self):
        c, m = stage("E")
        m.update(count=0)
        self.assertFalse(self.quality(c))
        m.update(count=True)
        with self.assertRaises(ValueError):
            assess(c)
        m.update(count=30)
        spec = c["evidence"]["decisions"]["D"]
        spec.update(id=identifier("K"))
        with self.assertRaises(ValueError):
            assess(c)
        spec.update(method="K")
        with self.assertRaises(ValueError):
            assess(c)
        spec.update(id=None, method="E")
        with self.assertRaises(ValueError):
            assess(c)
        spec.update(classification="X", reason="R")
        self.assertTrue(self.quality(c))
        item = dict(id=identifier("K"), method="K", passed=False, finding="F", location="L")
        self.assertFalse(check_only([item]))
        item["passed"] = True
        self.assertTrue(check_only([item]))
        item["method"] = "A"
        with self.assertRaises(ValueError):
            check_only([item])


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.data = record()
        self.data.update(frameworks=["F", "G"], pictures={"F": "a.png", "G": "b.png"})
        for i, name in enumerate(self.data["pictures"].values()):
            img = Image.new("RGB", (40, 40), "white")
            img.putpixel((1, 1 + i), (4, 5, 6))
            img.save(self.folder / name)
        self.c = attach_comparison(self.data, self.folder)
        self.rows = self.data["preflight"]["rounds"].pop()

    def prepare(self, method):
        c = self.c
        for field in ("choice", "question", "mode"):
            c.pop(field)
        cards = c["board"]["examples"]
        third = deepcopy(cards[0])
        img = Image.new("RGB", (130, 75), "white")
        img.putpixel((20, 3), (5, 5, 5))
        path = self.folder / "third.png"
        img.save(path)
        third.update(id="C", label="C", url="https://example.org/C", picture=path.name)
        third["recheck"].update(url=third["url"], digest=sha256(path.read_bytes()).hexdigest())
        cards.append(third)
        spec = configure(c, method)
        c["image"] = "checked.png"
        render(c["board"], self.folder / c["image"])
        prepared = check(self.data, self.folder, "board")
        self.assertEqual(c["mode"], "agency")
        self.assertNotIn("?", prepared["message"])
        c["choice"] = dict(receipt=prepared["receipt"], source="agency", selected=["A"], shown=True)
        check(self.data, self.folder, "choose")
        self.data["preflight"].update(rounds=[self.rows], samples=[
            dict(source=r["url"], opened=True, signal=r["evidence"], fit=r["fit"], date=r["accessed"])
            for r in cards])
        return spec

    def test_hold_legacy_and_absent_research(self):
        self.data["preflight"]["rounds"] = [self.rows]
        result = check(self.data, self.folder)
        self.assertEqual(result["evidence"]["status"], "legacy")
        self.assertIn("Unproven", " ".join(result["notes"]))
        self.c["mode"] = "agency"
        with self.assertRaises(ValueError):
            check(self.data, self.folder)

    def test_compare_first_and_bind_measurements(self):
        spec = self.prepare("C")
        checked = check(self.data, self.folder)
        self.assertIn("30d (duration proxy)", checked["sources"]["A"])
        self.assertEqual(checked["evidence"]["status"], "supported")
        self.assertEqual(checked["evidence"]["choice"], "pending")
        self.c["selection"] = dict(source="recommended", id="B", basis="R")
        self.assertIn("unapproved", " ".join(check(self.data, self.folder)["notes"]))
        self.c["selection"] = dict(source="client", id="A", basis="Q",
                                   options_key=checked["evidence"]["options_key"])
        self.assertEqual(check(self.data, self.folder)["evidence"]["choice"], "client")
        self.rows[0]["text"] += "x"
        with self.assertRaisesRegex(ValueError, "changed"):
            check(self.data, self.folder)
        spec["measurements"]["A"]["active"] = False
        with self.assertRaisesRegex(ValueError, "stale"):
            check(self.data, self.folder)

    def test_reference_panel_simulation_and_new_text(self):
        self.prepare("N")
        self.assertEqual(check(self.data, self.folder)["evidence"]["status"], "unproven")
        readers = [dict(id=str(i), mode="simulated", fit="X", judgments=dict(A="A", B="B", C="C"))
                   for i in range(10)]
        self.c["panels"] = {"D": dict(options_key=options_key(self.rows), readers=readers)}
        checked = check(self.data, self.folder)
        self.assertEqual(checked["evidence"]["status"], "supported")
        self.assertIn("including simulation", " ".join(checked["notes"]))
        readers.pop()
        self.assertEqual(check(self.data, self.folder)["evidence"]["status"], "unproven")
        self.rows[1]["text"] += "x"
        with self.assertRaisesRegex(ValueError, "Retest"):
            check(self.data, self.folder)

    def test_missing_threshold_does_not_erase_the_options(self):
        spec = self.prepare("E")
        spec["measurements"]["A"] = {"missing": "M"}
        del self.c["choice"]
        self.data["preflight"]["rounds"] = []
        receipt = check(self.data, self.folder, "board")["receipt"]
        self.c["choice"] = dict(receipt=receipt, source="agency", selected=["A"], shown=True)
        self.data["preflight"]["rounds"] = [self.rows]
        result = check(self.data, self.folder)
        self.assertEqual(result["evidence"]["status"], "unproven")
        self.assertEqual(set(result["sources"]), set("ABC"))
        self.assertIn("unproven", result["sources"]["A"])
        del self.c["evidence"]
        with self.assertRaises(ValueError):
            check(self.data, self.folder)


class RelativeWindow(unittest.TestCase):
    def test_no_guessed_dates_or_index_as_increase(self):
        c, m = stage("A")
        del m["start"], m["end"]
        m.update(period="P", change=101, unit="%", index_base=100, comparison="Q")
        outcome = c["board"]["examples"][0]["recheck"]["outcome"]
        outcome["observation"] = "P Q101% Q99%"
        self.assertTrue(assess(c)["decisions"]["D"]["enough"])
        m.update(change=99)
        self.assertFalse(assess(c)["decisions"]["D"]["enough"])
        m.update(period="Z")
        with self.assertRaises(ValueError):
            assess(c)
