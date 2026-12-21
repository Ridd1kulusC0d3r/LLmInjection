#!/usr/bin/env python3
"""IOC lifecycle: first_seen, last_seen, valid_until and status for every row of detections/iocs/*.csv (stdlib only).

The four columns are computed, never typed by hand. Rules (docs/IOC-LIFECYCLE.md):

  first_seen   earliest date in `activity_window` (a month alone means its first day). With no date in the window,
               the citing source's `published` date.
  last_seen    latest date in `activity_window` (a month alone means its last day). When the window is open-ended
               ("since 2026-10", "active as of ..."), or has no date at all, the citing source's `published` date is
               used if it is later: the source vouches for the indicator up to the day it published.
               A month alone at the end of the window is capped at the citing source's `published` date (or, without
               one, its `last_verified` date) and at as_of: the source cannot vouch for days after it was written, and
               "2026-12" must not push last_seen into the future. An explicit day in the window is kept as written.
  valid_until  last_seen + 90 days for IPv4, IPv6 and URLs, + 180 days for domains; empty for file hashes, which
               never expire. Proxy IPs are shorter (QA C-10, 2026-12-21): when the row's context names a residential,
               ISP or rotating (per-request) proxy, first_seen + 30 days; when it names a proxy of unstated kind,
               first_seen + 90 days; whichever is earlier than the default.
  status       `active` while as_of <= valid_until (hashes are always active), else `expired`.
  dates_basis  `activity-window`, `open-window+source-date` or `source-date`: where the dates came from.

`as_of` is the repository date in data/stats.json (the newest dated fact), so the result is reproducible and moves
only when the data moves. Expired rows stay in the file: they remain useful for retro-hunting, never for blocking.

    python3 scripts/ioc_lifecycle.py           # rewrite the computed columns
    python3 scripts/ioc_lifecycle.py --check   # exit 1 if a row disagrees with the rules
"""

from __future__ import annotations

import argparse
import calendar
import csv
import io
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_data  # noqa: E402

IOC_DIR = ROOT / "detections" / "iocs"
TTL_DAYS = {"ipv4": 90, "ipv6": 90, "url": 90, "domain": 180, "sha256": None, "sha1": None, "md5": None}
BASE_COLUMNS = ["indicator", "type", "context", "activity_window", "reported_by", "source_id", "use"]
COMPUTED = ["first_seen", "last_seen", "valid_until", "status", "dates_basis"]
STATUSES = ("active", "expired")
_DATE = re.compile(r"\b(20\d\d)-(\d\d)(?:-(\d\d))?\b")
_OPEN = re.compile(r"^\s*(since|active as of|still)\b|\bstill (active|resolved|seen)\b", re.I)
# Proxy exits rotate: a residential, ISP or per-request proxy IP is someone else's address within days or hours.
ROTATING_PROXY = re.compile(r"\bresidential\b|\brotat\w*|\bper[- ]request\b|\bISP prox", re.I)
PROXY = re.compile(r"\bprox(?:y|ies)\b", re.I)
PROXY_TTL_DAYS = {"rotating": 30, "proxy": 90}


def _bounds(y: int, m: int, d: int | None) -> tuple[date, date]:
    if d:
        v = date(y, m, d)
        return v, v
    return date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])


def window_dates(window: str) -> tuple[date | None, date | None]:
    lo, hi, _ = window_bounds(window)
    return lo, hi


def window_bounds(window: str) -> tuple[date | None, date | None, bool]:
    """Earliest and latest date in the window, and whether the latest came from a month alone (no day)."""
    lo = hi = None
    month_end = False
    for y, m, d in _DATE.findall(window or ""):
        if not 1 <= int(m) <= 12:
            continue
        a, b = _bounds(int(y), int(m), int(d) if d else None)
        lo = a if lo is None or a < lo else lo
        if hi is None or b > hi:
            hi, month_end = b, not d
        elif b == hi and d:
            month_end = False
    return lo, hi, month_end


def source_date(src: dict | None) -> date | None:
    p = (src or {}).get("published") or ""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", p)
    if not m:
        return None
    return _bounds(int(m.group(1)), int(m.group(2)), int(m.group(3)) if m.group(3) else None)[1]


def vouched_until(src: dict | None, as_of: date) -> date:
    """The latest day the citing source vouches for: its published date (else last_verified), never after as_of."""
    day = source_date(src) or _day((src or {}).get("last_verified"))
    return min(as_of, day) if day else as_of


def _day(value) -> date | None:
    try:
        return date.fromisoformat(str(value or ""))
    except ValueError:
        return None


def proxy_kind(row: dict) -> str | None:
    if row.get("type") not in ("ipv4", "ipv6"):
        return None
    ctx = row.get("context", "")
    return "rotating" if ROTATING_PROXY.search(ctx) else "proxy" if PROXY.search(ctx) else None


def compute(row: dict, src: dict | None, as_of: date) -> dict:
    lo, hi, month_end = window_bounds(row.get("activity_window", ""))
    pub = source_date(src)
    if lo is None:
        first = last = pub
        basis = "source-date"
    elif _OPEN.search(row.get("activity_window", "")) and pub and pub > hi:
        first, last, basis = lo, pub, "open-window+source-date"
    else:
        first, last, basis = lo, hi, "activity-window"
    if last and basis == "activity-window" and month_end:
        last = max(min(last, vouched_until(src, as_of)), first)
    ttl = TTL_DAYS.get(row["type"], 90)
    valid = last + timedelta(days=ttl) if (ttl is not None and last) else None
    kind = proxy_kind(row)
    if kind and valid and first:
        valid = min(valid, first + timedelta(days=PROXY_TTL_DAYS[kind]))
    if ttl is None:
        status = "active"
    elif valid is None:
        status = "expired"  # an expiring type with no date at all cannot be trusted as current
    else:
        status = "active" if as_of <= valid else "expired"
    return {"first_seen": first.isoformat() if first else "", "last_seen": last.isoformat() if last else "",
            "valid_until": valid.isoformat() if valid else "", "status": status, "dates_basis": basis}


def repo_as_of() -> date:
    return date.fromisoformat(load_data("stats")["as_of"])


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def render(rows: list[dict], sources: dict, as_of: date) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=BASE_COLUMNS + COMPUTED, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({**{k: r.get(k, "") for k in BASE_COLUMNS}, **compute(r, sources.get(r["source_id"]), as_of)})
    return buf.getvalue()


def load_all(as_of: date | None = None) -> list[dict]:
    """Every IOC row with its computed lifecycle (used by exporters and the quality report)."""
    as_of = as_of or repo_as_of()
    sources = {s["id"]: s for s in load_data("sources")}
    out = []
    for p in sorted(IOC_DIR.glob("*.csv")):
        for r in read(p):
            out.append({**{k: r.get(k, "") for k in BASE_COLUMNS}, **compute(r, sources.get(r["source_id"]), as_of), "file": p.name})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    as_of = repo_as_of()
    sources = {s["id"]: s for s in load_data("sources")}
    stale, counts = [], {s: 0 for s in STATUSES}
    for p in sorted(IOC_DIR.glob("*.csv")):
        rows = read(p)
        text = render(rows, sources, as_of)
        for r in csv.DictReader(io.StringIO(text)):
            counts[r["status"]] += 1
        if p.read_text(encoding="utf-8") != text:
            stale.append(p)
            if not a.check:
                p.write_text(text, encoding="utf-8")
    if a.check and stale:
        for p in stale:
            print(f"stale: {p.relative_to(ROOT)} (run python3 scripts/ioc_lifecycle.py)")
        return 1
    verb = "checked" if a.check else "wrote"
    print(f"ioc lifecycle {verb} as of {as_of}: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
