#!/usr/bin/env python3
"""Data-quality metrics for the intelligence datasets: data/quality.json.

Measures, for actors, campaigns, incidents, tools and vulnerabilities:

* **single source**: records backed by one source only, and records whose sources all come from one publisher;
* **publisher concentration**: share of all record-to-source citations held by the top five publishers;
* **verification age**: days since ``last_verified`` for sources and actors, on the repository date;
* **orphans**: records that appear in no relationship (neither as source nor target);
* **missing evidence fields**: records without the evidence fields their dataset requires (docs/TRADECRAFT.md);
* **IOC validity**: indicators past ``valid_until`` (scripts/ioc_lifecycle.py), and any still marked active.

The numbers are not pass/fail. ``--check`` fails only when data/quality.json is stale, a record cites an unknown
source id, or an indicator past ``valid_until`` is still marked active.

    python scripts/data_quality.py          # write data/quality.json
    python scripts/data_quality.py --check  # fail if stale or on a hard error
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

OUT = ROOT / "data" / "quality.json"
DATASETS = ("actors", "campaigns", "incidents", "tools", "vulnerabilities")
REQUIRED_EVIDENCE = {
    "actors": ("evidence_status", "confidence", "attribution_basis", "last_verified"),
    "campaigns": ("evidence_status", "confidence", "ai_role_evidence"),
    "incidents": ("evidence_status", "confidence", "ai_role_evidence"),
    "tools": ("malicious_use_evidence",),
    "vulnerabilities": ("confidence",),
}
AGE_BUCKETS = ((90, "0-90"), (180, "91-180"), (365, "181-365"))
TOP_N = 5
LIST_LIMIT = 25


def _load(root: Path, name: str) -> list[dict]:
    path = root / "data" / f"{name}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get(name, []) if isinstance(data, dict) else data


def _url(u: Any) -> str:
    return str(u or "").strip().lower().rstrip("/").replace("://www.", "://")


def record_sources(rec: dict, by_url: dict[str, str]) -> list[str]:
    """Source keys of a record: ``source_ids``, or the inline ``sources`` of actors mapped to ids by URL."""
    if "source_ids" in rec:
        return list(dict.fromkeys(rec.get("source_ids") or []))
    keys = []
    for s in rec.get("sources") or []:
        u = _url(s.get("url") if isinstance(s, dict) else s)
        keys.append(by_url.get(u, "url:" + u))
    return list(dict.fromkeys(keys))


def _publisher(key: str, rec: dict, src: dict[str, dict]) -> str:
    if key in src:
        return src[key].get("publisher") or key
    for s in rec.get("sources") or []:
        if isinstance(s, dict) and "url:" + _url(s.get("url")) == key:
            return s.get("publisher") or key
    return key


def _missing(value: Any) -> bool:
    return value is None or (isinstance(value, (str, list, dict)) and not value)


def _age_bucket(days: int | None) -> str:
    if days is None:
        return "missing"
    for limit, label in AGE_BUCKETS:
        if days <= limit:
            return label
    return ">365"


def _ages(rows: list[dict], today: dt.date) -> dict:
    ages: list[int | None] = []
    for r in rows:
        try:
            ages.append((today - dt.date.fromisoformat(str(r.get("last_verified"))[:10])).days)
        except ValueError:
            ages.append(None)
    known = [a for a in ages if a is not None]
    buckets = Counter(_age_bucket(a) for a in ages)
    return {"records": len(rows), "median_days": int(statistics.median(known)) if known else None,
            "max_days": max(known) if known else None,
            "buckets": {label: buckets.get(label, 0) for label in ["0-90", "91-180", "181-365", ">365", "missing"]}}


def measure(root: Path = ROOT, as_of: str | None = None, iocs: list[dict] | None = None) -> tuple[dict, list[str]]:
    import ioc_lifecycle

    as_of = as_of or ioc_lifecycle.repo_as_of().isoformat()
    today = dt.date.fromisoformat(as_of)
    sources = _load(root, "sources")
    src = {s["id"]: s for s in sources}
    by_url = {_url(s.get("url")): s["id"] for s in sources if s.get("url")}
    rels = _load(root, "relationships")
    linked = {r.get("source") for r in rels} | {r.get("target") for r in rels}
    errors: list[str] = []

    per: dict[str, dict] = {}
    citations: Counter = Counter()
    tot = Counter()
    for name in DATASETS:
        rows = _load(root, name)
        single, one_pub, orphans, missing = [], [], [], []
        for r in rows:
            keys = record_sources(r, by_url)
            for k in keys:
                if not k.startswith("url:") and k not in src:
                    errors.append(f"{r['id']}: unknown source {k}")
            pubs = {_publisher(k, r, src) for k in keys}
            citations.update(_publisher(k, r, src) for k in keys)
            if len(keys) <= 1:
                single.append(r["id"])
            if len(pubs) <= 1:
                one_pub.append(r["id"])
            if r["id"] not in linked:
                orphans.append(r["id"])
            gaps = [f for f in REQUIRED_EVIDENCE[name] if _missing(r.get(f))]
            if gaps:
                missing.append({"id": r["id"], "missing": gaps})
        n = len(rows)
        per[name] = {
            "records": n,
            "single_source": len(single), "single_source_share": round(len(single) / n, 3) if n else 0,
            "single_publisher": len(one_pub), "single_publisher_share": round(len(one_pub) / n, 3) if n else 0,
            "orphans": len(orphans), "orphan_share": round(len(orphans) / n, 3) if n else 0,
            "missing_evidence": len(missing), "required_evidence_fields": list(REQUIRED_EVIDENCE[name]),
            "single_source_ids": single[:LIST_LIMIT], "orphan_ids": orphans[:LIST_LIMIT],
            "missing_evidence_records": missing[:LIST_LIMIT],
        }
        for k in ("records", "single_source", "single_publisher", "orphans", "missing_evidence"):
            tot[k] += per[name][k]

    total_cites = sum(citations.values())
    top = citations.most_common()
    top.sort(key=lambda kv: (-kv[1], kv[0]))
    hhi = round(sum((c / total_cites) ** 2 for c in citations.values()), 4) if total_cites else 0

    if iocs is None:
        iocs = ioc_lifecycle.load_all(as_of=today)
    past, still_active = [], []
    for row in iocs:
        vu = row.get("valid_until")
        if vu and str(vu) < as_of:
            past.append(row)
            if row.get("status") == "active":
                still_active.append(row.get("indicator") or "?")
    for ind in still_active:
        errors.append(f"IOC past valid_until still marked active: {ind}")
    by_status = Counter(r.get("status") for r in iocs)

    n = tot["records"]
    out = {
        "meta": {"as_of": as_of, "generated_by": "scripts/data_quality.py", "datasets": list(DATASETS),
                 "docs": "docs/DATA-QUALITY.md",
                 "note": f"Measurements, not pass/fail. Lists of ids are cut at {LIST_LIMIT} per dataset."},
        "summary": {
            "records": n,
            "single_source_share": round(tot["single_source"] / n, 3) if n else 0,
            "single_publisher_share": round(tot["single_publisher"] / n, 3) if n else 0,
            "top5_publisher_share": round(sum(c for _, c in top[:TOP_N]) / total_cites, 3) if total_cites else 0,
            "orphan_share": round(tot["orphans"] / n, 3) if n else 0,
            "missing_evidence": tot["missing_evidence"],
            "sources_median_verification_age_days": None,
            "iocs_past_valid_until": len(past),
        },
        "datasets": per,
        "publisher_concentration": {
            "citations": total_cites, "publishers": len(citations), "hhi": hhi,
            "top": [{"publisher": p, "citations": c, "share": round(c / total_cites, 3)} for p, c in top[:TOP_N]],
        },
        "verification_age": {"sources": _ages(sources, today), "actors": _ages(_load(root, "actors"), today)},
        "iocs": {"total": len(iocs), "by_status": {k: by_status[k] for k in sorted(by_status, key=str)},
                 "past_valid_until": len(past), "past_valid_until_still_active": len(still_active)},
    }
    out["summary"]["sources_median_verification_age_days"] = out["verification_age"]["sources"]["median_days"]
    return out, errors


def render(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if data/quality.json is stale or on a hard error")
    a = ap.parse_args(argv)
    data, errors = measure()
    if errors:
        print("data quality: " + "\n  ".join(["hard errors"] + errors), file=sys.stderr)
        return 1
    out = render(data)
    if a.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != out:
            print("data/quality.json is stale; run python scripts/data_quality.py", file=sys.stderr)
            return 1
        print("data quality OK; data/quality.json in sync")
        return 0
    OUT.write_text(out, encoding="utf-8")
    s = data["summary"]
    print(f"wrote {OUT.relative_to(ROOT)}: records={s['records']} single-source={s['single_source_share']} "
          f"top5={s['top5_publisher_share']} orphans={s['orphan_share']} iocs-past={s['iocs_past_valid_until']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
