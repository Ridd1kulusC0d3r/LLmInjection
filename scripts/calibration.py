#!/usr/bin/env python3
"""Prediction registry validator and calibration scorer.

Reads ``data/predictions.json`` (forward-looking judgments already published in the repository) and writes
``data/calibration.json``:

* counts by status, and the open predictions that are due or overdue on the repository date;
* the Brier score over resolved predictions (``resolved-true`` = 1, ``resolved-false`` = 0), using the midpoint of
  the ICD 203 band as the forecast;
* reliability buckets, one per ICD 203 term: how many resolved, how many came true, and whether the observed rate
  falls inside the band.

Validation is plain Python (CI has no jsonschema); ``schemas/prediction.schema.json`` documents the same contract.
The check also confirms that each prediction's ``origin.text`` is still present in the file it cites, so a
prediction cannot drift away from where it was made.

    python scripts/calibration.py          # validate and write data/calibration.json
    python scripts/calibration.py --check  # validate and fail if data/calibration.json is stale
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PREDICTIONS = ROOT / "data" / "predictions.json"
OUT = ROOT / "data" / "calibration.json"

ICD_BANDS = {"quase sem chance": (0.01, 0.05), "muito improvável": (0.05, 0.20), "improvável": (0.20, 0.45),
             "chance equilibrada": (0.45, 0.55), "provável": (0.55, 0.80), "muito provável": (0.80, 0.95),
             "quase certo": (0.95, 0.99)}
CONFIDENCE = ("baixa", "moderada", "alta")
STATUSES = ("open", "resolved-true", "resolved-false", "void")
RESOLVED = {"resolved-true": 1, "resolved-false": 0}
ID_RE = re.compile(r"^PRED-\d{4}-\d{3}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _date(value: Any) -> dt.date | None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


def midpoint(term: str) -> float:
    lo, hi = ICD_BANDS[term]
    return round((lo + hi) / 2, 3)


def band(term: str) -> str:
    lo, hi = ICD_BANDS[term]
    return f"{round(lo * 100):02d}-{round(hi * 100):02d}%"


def _strings(node: Any):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from _strings(v)
    elif isinstance(node, list):
        for v in node:
            yield from _strings(v)


def origin_present(origin: dict, root: Path = ROOT) -> bool:
    path = root / str(origin.get("file", ""))
    text = str(origin.get("text") or "").strip()
    if not text or not path.is_file():
        return False
    raw = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return any(text in s for s in _strings(json.loads(raw)))
    return text in raw


def known_ids(root: Path = ROOT) -> tuple[set[str], set[str]]:
    """Source ids, and ids a prediction may name as its subject (tools, actors, campaigns, incidents)."""
    def ids(name: str, key: str) -> set[str]:
        path = root / "data" / name
        if not path.is_file():
            return set()
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data.get(key, []) if isinstance(data, dict) else data
        return {r["id"] for r in rows if isinstance(r, dict) and "id" in r}
    subjects = ids("tools.json", "tools") | ids("actors.json", "actors") | ids("campaigns.json", "campaigns") \
        | ids("incidents.json", "incidents")
    return ids("sources.json", "sources"), subjects


def validate(doc: dict, sources: set[str] | None = None, subjects: set[str] | None = None,
             root: Path = ROOT, check_origin: bool = True) -> list[str]:
    err: list[str] = []
    preds = doc.get("predictions")
    if not isinstance(preds, list):
        return ["predictions.json: root must contain a predictions array"]
    seen: set[str] = set()
    for i, p in enumerate(preds):
        w = f"predictions[{i}]"
        pid = p.get("id")
        if not isinstance(pid, str) or not ID_RE.match(pid):
            err.append(f"{w}: id must match PRED-YYYY-NNN")
        elif pid in seen:
            err.append(f"{w}: duplicate id {pid}")
        else:
            seen.add(pid)
            w = pid
        for key in ("statement", "statement_en", "horizon", "resolution_criteria"):
            if not str(p.get(key) or "").strip():
                err.append(f"{w}: {key} is required")
        made, due = _date(p.get("made_on")), _date(p.get("resolve_by"))
        if not made:
            err.append(f"{w}: made_on must be YYYY-MM-DD")
        if not due:
            err.append(f"{w}: resolve_by must be YYYY-MM-DD")
        if made and due and due <= made:
            err.append(f"{w}: resolve_by must be after made_on")
        pr = p.get("probability") or {}
        term = pr.get("term")
        if term not in ICD_BANDS:
            err.append(f"{w}: probability.term '{term}' is not an ICD 203 term")
        else:
            lo, hi = ICD_BANDS[term]
            if pr.get("band") != band(term) or pr.get("low") != lo or pr.get("high") != hi:
                err.append(f"{w}: probability band must be {band(term)} ({lo}-{hi}) for '{term}'")
        if p.get("confidence") is not None and p["confidence"] not in CONFIDENCE:
            err.append(f"{w}: confidence must be one of {CONFIDENCE} or null")
        status = p.get("status")
        if status not in STATUSES:
            err.append(f"{w}: status must be one of {STATUSES}")
        res = p.get("resolution")
        if status == "open":
            if res is not None:
                err.append(f"{w}: an open prediction has resolution null")
        elif status in STATUSES:
            if not isinstance(res, dict):
                err.append(f"{w}: {status} needs a resolution object")
            else:
                rdate = _date(res.get("date"))
                if not rdate or (made and rdate < made):
                    err.append(f"{w}: resolution.date must be a date on or after made_on")
                if not str(res.get("note") or "").strip():
                    err.append(f"{w}: resolution.note is required")
                rs = res.get("sources")
                if status != "void" and (not isinstance(rs, list) or not rs):
                    err.append(f"{w}: resolution.sources must name at least one source")
                for s in rs or []:
                    if sources is not None and s not in sources:
                        err.append(f"{w}: unknown resolution source {s}")
        for s in p.get("sources") or []:
            if sources is not None and s not in sources:
                err.append(f"{w}: unknown source {s}")
        subj = p.get("subject")
        if subj is not None and subjects is not None and subj not in subjects:
            err.append(f"{w}: unknown subject {subj}")
        origins = [p.get("origin")] + list(p.get("also_in") or [])
        for k, o in enumerate(origins):
            label = "origin" if k == 0 else f"also_in[{k - 1}]"
            if not isinstance(o, dict) or not o.get("file") or not o.get("text"):
                err.append(f"{w}: {label} needs file and text")
            elif check_origin and not origin_present(o, root):
                err.append(f"{w}: {label}.text no longer appears in {o['file']}")
    return err


def score(doc: dict, as_of: str) -> dict:
    preds = doc.get("predictions", [])
    today = dt.date.fromisoformat(as_of)
    counts = {s: 0 for s in STATUSES}
    for p in preds:
        counts[p["status"]] += 1
    resolved = [p for p in preds if p["status"] in RESOLVED]
    brier = None
    if resolved:
        brier = round(sum((midpoint(p["probability"]["term"]) - RESOLVED[p["status"]]) ** 2 for p in resolved)
                      / len(resolved), 4)
    buckets = []
    for term, (lo, hi) in ICD_BANDS.items():
        made = [p for p in preds if p["probability"]["term"] == term]
        rs = [p for p in made if p["status"] in RESOLVED]
        hits = sum(RESOLVED[p["status"]] for p in rs)
        rate = round(hits / len(rs), 3) if rs else None
        buckets.append({"term": term, "band": band(term), "forecast": midpoint(term), "made": len(made),
                        "resolved": len(rs), "came_true": hits, "observed_rate": rate,
                        "within_band": None if rate is None else lo <= rate <= hi})
    by_conf = []
    for conf in (*CONFIDENCE, None):
        rs = [p for p in resolved if p.get("confidence") == conf]
        made = sum(1 for p in preds if p.get("confidence") == conf)
        b = round(sum((midpoint(p["probability"]["term"]) - RESOLVED[p["status"]]) ** 2 for p in rs) / len(rs), 4) \
            if rs else None
        by_conf.append({"confidence": conf, "made": made, "resolved": len(rs), "brier": b})
    open_ = sorted((p for p in preds if p["status"] == "open"), key=lambda p: (p["resolve_by"], p["id"]))
    overdue = [p["id"] for p in open_ if dt.date.fromisoformat(p["resolve_by"]) < today]
    schedule: dict[str, int] = {}
    for p in open_:
        schedule[p["resolve_by"]] = schedule.get(p["resolve_by"], 0) + 1
    return {
        "meta": {"as_of": as_of, "generated_by": "scripts/calibration.py", "source": "data/predictions.json",
                 "method": "Brier score = mean of (forecast - outcome)^2 over resolved-true (1) and resolved-false (0) "
                           "predictions; forecast = midpoint of the ICD 203 band. 0 is perfect; always answering 0.5 "
                           "scores 0.25. Void predictions are not scored.",
                 "docs": "docs/PREDICTIONS.md"},
        "counts": {"total": len(preds), **counts, "overdue": len(overdue)},
        "brier": brier,
        "brier_resolved": len(resolved),
        "buckets": buckets,
        "by_confidence": by_conf,
        "due": [{"resolve_by": d, "open": n} for d, n in sorted(schedule.items())],
        "overdue": overdue,
    }


def repo_as_of(root: Path = ROOT) -> str:
    stats = root / "data" / "stats.json"
    if stats.is_file():
        value = json.loads(stats.read_text(encoding="utf-8")).get("as_of")
        if value:
            return str(value)[:10]
    return dt.date.today().isoformat()


def render(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if data/calibration.json is stale")
    a = ap.parse_args(argv)
    doc = json.loads(PREDICTIONS.read_text(encoding="utf-8"))
    sources, subjects = known_ids()
    err = validate(doc, sources, subjects)
    if err:
        print("predictions: " + "\n  ".join(["invalid"] + err), file=sys.stderr)
        return 1
    out = render(score(doc, repo_as_of()))
    if a.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != out:
            print("data/calibration.json is stale; run python scripts/calibration.py", file=sys.stderr)
            return 1
        print(f"predictions OK ({len(doc['predictions'])}); calibration in sync")
        return 0
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(doc['predictions'])} predictions)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
