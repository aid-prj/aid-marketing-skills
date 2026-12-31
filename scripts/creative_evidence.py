"""Cross-channel evidence rules. Never fetches work or grants permission.

The caller checks local originals, board pixels, re-inspection and trace links.
A record can establish consistency, not whether an observation is true.
"""
import csv
from datetime import date, datetime
from hashlib import sha256
import json
import math
from pathlib import Path
import re
from statistics import median
import unicodedata
from urllib.parse import parse_qsl, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

if __package__:
    from .check_preflight import filled, require
else:
    from check_preflight import filled, require


REGISTRY = Path(__file__).resolve().parents[1] / "docs/creative-decisions.csv"


def registry():
    with REGISTRY.open(encoding="utf-8-sig", newline="") as stream:
        return {r["id"]: r["method"] for r in csv.DictReader(stream)}


def method_for(row, catalog):
    method = row["method"]
    if row["id"] is None:
        filled(row.get("classification"), "audience decision outside the catalog")
        filled(row.get("reason"), "why this measurement fits the new decision")
    else:
        require(row["id"] in catalog and method == catalog[row["id"]],
                "Use the registered measurement for this decision")
    require(method in ("A", "B", "C", "D", "E", "N", "K"), "Choose a measurement rule")
    return method


def check_only(checks):
    """Independent pass/fail checks, never a route to originating creative."""
    catalog = registry()
    require(isinstance(checks, list) and checks, "Supply actual checks")
    for item in checks:
        require(method_for(item, catalog) == "K" and type(item["passed"]) is bool,
                "Check-only work needs a Boolean result")
        filled(item.get("location"), "checked material")
        filled(item.get("finding"), "observed reason")
    return all(item["passed"] for item in checks)


def _day(value):
    return date.fromisoformat(filled(value, "ISO date"))


def _count(value):
    require(type(value) is int and value >= 0, "Use a non-negative count")
    return value


def _url(value):
    url = urlsplit(filled(value, "source URL"))
    require(url.scheme in {"http", "https"} and url.hostname and not url.username,
            "Use public source URLs")
    query = sorted((k, v) for k, v in parse_qsl(url.query)
                   if not k.casefold().startswith("utm_") and k.casefold() not in {"fbclid", "gclid"})
    return (url.hostname.lower(), url.path.rstrip("/"), tuple(query))


def _number(value, observation):
    require(type(value) in (int, float) and math.isfinite(value),
            "Supply an observed finite number")
    text = unicodedata.normalize("NFKC", observation)
    text = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text)
    numbers = re.findall(r"[+-]?\d+(?:\.\d+)?", text)
    require(any(float(n) == value for n in numbers), "Number absent from the inspected outcome")


def _response(m, source):
    previous = m["previous"]
    require(m["medium"] in ("post", "video") and m["latest"] is True,
            "Use the same author's latest comparable items")
    for name in ("author", "metric", "window", "history_location"):
        filled(m[name], name)
    require(isinstance(previous, list) and len(previous) == 20,
            "Record exactly twenty previous items or mark the observation missing")
    urls = {_url(source["url"])}
    cutoff = _day(source["recheck"]["accessed"])
    for entry in previous:
        address = _url(entry["url"])
        require(address not in urls and entry["opened"] is True,
                "Open distinct previous works, excluding the candidate")
        urls.add(address)
        require(all(m[k] == entry[k] for k in ("author", "medium", "metric", "window")),
                "Do not mix authors, media, metrics or measurement windows")
        published = _day(entry["published"])
        require(published <= cutoff, "Order the recent baseline newest first")
        cutoff = published
        _count(entry["count"])
    baseline = median(x["count"] for x in previous)
    count = _count(m["count"])
    _number(count, source["recheck"]["outcome"]["observation"])
    if not baseline:
        return False, None
    # Never round a near miss up to the threshold. Keep the exact baseline.
    passed = count >= 3 * baseline
    return passed, f"{count} ÷ {baseline:g} {'≥' if passed else '<'} 3×"


_ENDED = re.compile(r"stopped|\bended\b|inactive|no longer (running|active)|not running"
                    r"|day 1 only|停止|終了|掲載なし|非アクティブ", re.IGNORECASE)


def _disputed(m, observation, start):
    """A claimed running ad must not contradict, or lack, its own dated observation.

    This only excludes. It cannot confirm a status, and free wording can evade it.
    """
    text = unicodedata.normalize("NFKC", observation)
    dates = {start.isoformat(), start.strftime("%Y/%m/%d"), f"{start.year}/{start.month}/{start.day}",
             f"{start.year}年{start.month}月{start.day}日", f"{start:%b} {start.day}, {start.year}",
             f"{start.day} {start:%b} {start.year}", f"{start:%B} {start.day}, {start.year}"}
    return bool(m.get("ended")) or bool(_ENDED.search(text)) or not any(d in text for d in dates)


def _qualify(method, m, source, spec, today):
    """Return admissibility and a short observed number, never a business claim."""
    if method == "N":
        filled(m.get("basis"), "why the existing work is an appropriate reference")
        return True, None
    if "missing" in m:
        filled(m["missing"], "research gap")
        return False, None
    require(source["result"] == "observed", "Do not qualify an unknown outcome")
    outcome = source["recheck"]["outcome"]
    require(m["source"] == outcome["url"] and m["location"] == outcome["location"],
            "Measure the reopened outcome at its actual source")
    signal = outcome["observation"]
    accessed = _day(source["recheck"]["accessed"])
    if method == "A":
        if "period" in m:
            period = filled(m["period"], "quoted reporting period")
            require(period in signal and "start" not in m and "end" not in m
                    and not re.search(r"[\r\n|<>]", period),
                    "Use the publisher's actual period without inventing calendar dates")
        else:
            start, end = _day(m["start"]), _day(m["end"])
            require(start < end <= accessed, "Invalid reporting dates")
            period = f"{start} – {end}"
        require(m["metric"] in ("sales", "share", "signups"),
                "Record the published business metric and period")
        _number(m["change"], signal)
        unit = filled(m["unit"], "unit")
        require(unit in signal and re.fullmatch(r"[\w%％‰.\- /$€¥£]+", unit),
                "Keep the observed unit")
        if "index_base" in m:
            require(m["index_base"] == 100 and unit in ("%", "％"), "Check the index base")
            basis = filled(m["comparison"], "published comparison period")
            require(basis + str(m["change"]) + unit in signal, "Keep the published index and comparison")
            return m["change"] > 100, f'{basis}{m["change"]}{unit} ({period})'
        return m["change"] > 0, f'{m["change"]}{unit} ({period})'
    if method == "B":
        return _response(m, source)
    if method == "C":
        require(filled(m["ad_id"], "ad identity") == m["current_id"] and
                type(m["active"]) is bool, "Recheck the same ad's active status")
        start = _day(m["first_seen"])
        days = (accessed - start).days
        require(days >= 0, "Invalid ad observation interval")
        if _disputed(m, signal, start):
            return False, None
        return accessed == today and m["active"] and days >= 30, f"{days}d"
    if method == "D":
        rank = _count(m["rank"])
        _number(rank, signal)
        require(filled(m["term"], "query") == spec["term"] and
                filled(m["market"], "search market") == spec["market"],
                "Check the same target term and market")
        return _day(m["searched"]) == accessed == today and 1 <= rank <= 10, f"#{rank}"
    require(m["metric"] in ("units", "backers", "reviews"), "Report the published count type")
    value = _count(m["count"])
    _number(value, signal)
    return value > 0, str(value)


def assess(creative):
    """Check observations before choosing works. Missing results allow drafts."""
    if "evidence" not in creative:
        require(creative.get("mode") in ("interactive", "delegated", "unattended"),
                "Research each decision before taking the agency route")
        return {"status": "legacy", "choice": "pending", "decisions": {}}
    e, board = creative["evidence"], creative["board"]
    require(creative.get("mode", "agency") == "agency", "The agency chooses references")
    try:
        today = datetime.now(ZoneInfo(e.get("timezone", "UTC"))).date()
    except ZoneInfoNotFoundError as exc:
        raise ValueError("Invalid observation time zone") from exc
    require(_day(e["date"]) <= today, "No future evidence")
    specs = e["decisions"]
    require(isinstance(specs, dict) and set(specs) == set(board["decisions"]),
            "Classify every decision on this board")
    catalog = registry()
    results = {}
    for name, spec in specs.items():
        method = method_for(spec, catalog)
        require(method != "K", "Check-only work cannot substitute for creative research")
        cards = {c["id"]: c for c in board["examples"] if name in c["decisions"]}
        measurements = spec["measurements"]
        require(cards and set(cards) == set(measurements), "Account for each inspected work")
        brands, eligible, numbers, works, ads = set(), [], {}, set(), set()
        for ref, card in cards.items():
            require(card["published"] is True and card["opened"] is True and card["inspected"] is True,
                    "Use published originals, not illustrative samples")
            require(_day(card["recheck"]["accessed"]) <= _day(e["date"]),
                    "Put original research before the decision")
            brand = unicodedata.normalize("NFKC", filled(card["brand_id"], "brand identity")).casefold()
            address = _url(card["url"])
            require(address not in works, "Do not count copies of one work")
            works.add(address)
            passed, numbers[ref] = _qualify(method, measurements[ref], card, spec, today)
            if passed:
                if method == "C":
                    ad = measurements[ref]["ad_id"]
                    require(ad not in ads, "Do not count one active ad twice")
                    ads.add(ad)
                eligible.append(ref)
                brands.add(brand)
        enough = len(eligible) >= 3 and len(brands) >= 2
        results[name] = dict(method=method, eligible=eligible, brands=len(brands),
                             numbers=numbers, enough=enough)
    return dict(decisions=results, status="researched" if all(
        r["enough"] for r in results.values()) else "unproven", choice="pending")


def options_key(rows):
    """Bind reader tests and subsequent choice to the exact finished variations."""
    return sha256(json.dumps(rows, allow_nan=False, sort_keys=True).encode()).hexdigest()


def _suitability(panel, rows):
    """Separate participation from whether any option is fit to use."""
    verdicts = [r.get("verdicts") for r in panel["readers"]]
    if not all(isinstance(v, dict) and set(v) == {r["id"] for r in rows}
               and all(type(x) is bool for x in v.values()) for v in verdicts):
        return "unknown", []
    passing = [r["id"] for r in rows
               if sum(v[r["id"]] for v in verdicts) * 10 >= 8 * len(verdicts)]
    return ("suitable" if passing else "rebuild"), passing


def _panel(panel, rows):
    require(panel["options_key"] == options_key(rows), "Retest changed variations")
    readers = panel["readers"]
    require(isinstance(readers, list) and readers, "Record target reader assessments")
    ids = {r["id"] for r in rows}
    seen = set()
    simulated = False
    for r in readers:
        identity = filled(r["id"], "distinct reader ID")
        require(identity not in seen and r["mode"] in ("human", "simulated"),
                "Identify distinct readers and simulations")
        seen.add(identity)
        simulated |= r["mode"] == "simulated"
        filled(r["fit"], "target reader fit")
        require(set(r["judgments"]) == ids, "Test every finished variation")
        for reason in r["judgments"].values():
            filled(reason, "reader finding")
    return len(readers), simulated


def finish(creative, preflight, evidence, sources):
    """Append numeric evidence to public source notes. Selection is never release."""
    jp = creative["board"].get("language", "ja") == "ja"
    decisions = evidence["decisions"]
    if evidence["status"] == "legacy":
        return "実例の成果は未検証です。仮案として比較します。" if jp else "Unproven references. Draft comparison only."
    final = (preflight["rounds"][-1] if preflight["rounds"] else []) if preflight else creative["options"]
    if not final:
        evidence["status"] = "unproven"
        return "新しい制作案はありません。" if jp else "No newly made option."
    preferred = (preflight["selected"] or preflight.get("preferred")) if preflight else creative["preferred"]
    choice = creative.get("selection", {"source": "pending"})
    action = choice["source"]
    require(action in ("client", "recommended", "pending"), "Check the finished option choice")
    digest = options_key(final)
    if action != "pending":
        require(choice["id"] in {row["id"] for row in final}, "Select from the current finished work")
        filled(choice["basis"], "actual client response or fallback reason")
        if action == "client":
            require(choice["options_key"] == digest, "Ask again for changed finished options")
        else:
            require(choice["id"] == preferred, "Use the recommendation in an unattended run")
    else:
        require("id" not in choice, "Pending selection cannot select an option")
    evidence.update(choice=action, options_key=digest, status="supported")
    summaries = []
    for name, result in decisions.items():
        method = result["method"]
        if method == "N":
            panel = creative.get("panels", {}).get(name)
            count, simulated = _panel(panel, final) if panel else (0, False)
            result.update(readers=count, simulated=simulated)
            result["enough"] &= count >= 10
            fit, passing = _suitability(panel, final) if panel else ("unknown", [])
            result.update(suitability=fit, suitable=passing)
            if fit == "rebuild":
                result["enough"] = False
                evidence["rebuild"] = True
                summaries.append(f"{name}　全案が読者評価で不合格。前提か仕掛けを変えて作り直し" if jp else
                                 f"{name} · Every option failed readers. Rebuild the premise or mechanism")
            elif fit == "suitable":
                require(action == "pending" or choice["id"] in passing,
                        "Do not select an option the readers rejected")
            label = ("模擬を含む" if jp else "including simulation") if simulated else (
                ("実読者" if jp else "human") if count else ("未実施" if jp else "untested"))
            summaries.append(f"{name}　参考事例。読者評価 {count}人（{label}）" if jp else
                             f"{name} · References only. Readers: {count} ({label})")
        for row in final:
            ref = row["trace"][name]["ref"]
            if ref not in result["eligible"]:
                result["enough"] = False
            number = result["numbers"][ref]
            if number is not None:
                note = f"{name}　{number}"
                if method == "C":
                    note += "（掲載期間は代理指標）" if jp else " (duration proxy)"
                if ref not in result["eligible"]:
                    note += "（未検証）" if jp else " (unproven)"
                sources[row["id"]] += "  " + note
            elif method != "N":
                sources[row["id"]] += "  " + name + ("　未検証" if jp else " · unproven")
        if not result["enough"]:
            evidence["status"] = "unproven"
            n = len(result["eligible"])
            b = result["brands"]
            summaries.append(f"{name}　未検証。該当 {n}件、{b}ブランド" if jp else
                             f"{name} · Unproven. {n} qualifying works from {b} brands")
    if action == "recommended":
        summaries.append("推奨案で制作した未承認の下書きです。" if jp else "Recommended draft, unapproved.")
    return "　".join(summaries)
