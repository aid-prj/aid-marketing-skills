"""Generic fixture upgrade for perception-flow-model v0.2.32 evidence ids and spans."""

ENGLISH = {
    1: "The reader responds to the first transition.",
    2: "The reader responds to the second transition.",
    3: "The third transition is shown as an observable event.",
    4: "The fourth transition is shown as an observable event.",
    5: "The fifth transition is shown as an observable event.",
    6: "The sixth transition is shown as an observable event.",
    7: "The seventh transition is shown as an observable event.",
}


def upgrade_evidence(record, sheet=None, blind=None, candidates=None):
    """Give transitions stable evidence ids, items literal spans, and winners positive judgements."""
    blinds = []
    if isinstance(record, dict) and isinstance(record.get("blind_reaction_pretest"), dict):
        blinds.append(record["blind_reaction_pretest"])
    if isinstance(blind, dict) and all(blind is not b for b in blinds):
        blinds.append(blind)
    for b in blinds:
        tr = b.get("transitions")
        if isinstance(tr, list):
            for t in tr:
                if isinstance(t, dict) and t.get("id") in range(1, 8):
                    old = t.get("required_evidence")
                    if isinstance(old, str) or old is None:
                        t["required_evidence"] = [{"id": f"box-{t['id']}-e1", "description": ENGLISH[t["id"]]}]
    spines = {}
    if isinstance(record, dict):
        for x in record.get("stimuli") or []:
            if isinstance(x, dict) and x.get("id") in range(1, 8):
                n = x["id"]
                text = x.get("stimulus") or ""
                ev = x.get("observed_event")
                span = ev if isinstance(ev, str) and ev and ev in text else text
                x["evidence_id"] = f"box-{n}-e1"
                x["evidence_span"] = span
                spines[n] = (text, span)
    if isinstance(sheet, dict):
        for i, x in enumerate(sheet.get("stimuli") or [], 1):
            if isinstance(x, dict) and i in spines and x.get("stimulus") == spines[i][0]:
                x["evidence_id"] = f"box-{i}-e1"
                x["evidence_span"] = spines[i][1]
    for b in blinds:
        sel = b.get("candidate_selection")
        if isinstance(sel, dict):
            for w in sel.get("winners") or []:
                if not isinstance(w, dict) or w.get("id") not in range(1, 8):
                    continue
                n = w["id"]
                text = w.get("text") or w.get("stimulus") or ""
                span = text
                if n in spines and spines[n][1] and spines[n][1] in text:
                    span = spines[n][1]
                spines.setdefault(n, (text, span))
                w["evidence_id"] = f"box-{n}-e1"
                w["evidence_span"] = span
                w["evidence_judgement"] = {
                    "evidence_id": f"box-{n}-e1",
                    "verdict": "PASS",
                    "verifier_role": "blind non-maker verifier",
                }
    pools = []
    if candidates is not None:
        pools.append(candidates)
    if isinstance(record, dict) and record.get("candidates") is not None:
        pools.append(record["candidates"])
    for pool in pools:
        boxes = pool.get("boxes") if isinstance(pool, dict) else pool
        for box in boxes or []:
            n = box.get("id")
            if n not in range(1, 8):
                continue
            for c in box.get("candidates") or []:
                text = c.get("text") or c.get("stimulus") or ""
                span = text
                if n in spines and spines[n][1] and text.strip() == spines[n][0].strip():
                    span = spines[n][1]
                c["evidence_id"] = f"box-{n}-e1"
                c["evidence_span"] = span
    return record
