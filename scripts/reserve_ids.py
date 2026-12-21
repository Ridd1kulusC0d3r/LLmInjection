#!/usr/bin/env python3
"""Reserve identifier blocks for parallel branches, and check ids and promotions across data/ (stdlib only).

Branches that cannot see each other's unmerged work used to pick the same "next" number. ``assign_ids.py`` solves
that with provisional ids swapped at merge time; this script adds the other half: a branch that needs final ids up
front (a digest, a batch of relationships, research-queue items) **reserves** a block in
``data/id-reservations.json`` and commits it first. Two branches that reserve at the same time edit the same lines
of that file, so git reports a conflict instead of a silent collision, and ``--check`` catches overlapping blocks
that a careless merge kept. ``assign_ids.py --apply`` skips reserved numbers.

Prefixes:

* sequential: ``REL``, ``DET-AI``, ``CAND``, ``LLMI-T``, ``HUNT``, ``PIR``, ``ACH`` (``REL-1103``, ``LLMI-T029``);
* dated, with ``--date YYYYMMDD`` (default today): ``RQ-<FAMILY>`` such as ``RQ-DIG`` or ``RQ-ARSENAL``
  (``RQ-DIG-20261222-01``), ``NEWS`` (``NEWS-20261222-01``) and ``RN`` (``RN-2026-12-22-01``).

The next free number is one above every id held in data/ and every reserved block, so numbers are never reused.

``--check`` (part of ``make check``) fails on:

* the same id on two records in data/ (one file or across files);
* overlapping reserved blocks, or a malformed reservation;
* a research-queue item promoted into data/ (``status: accepted``) since the seal was introduced
  (``ORIGINAL_READ_SINCE``) without ``original_read: true``, unless a dated waiver in the reservation file covers it;
  an expired waiver fails too;

and warns about active reservations older than ``--stale-days`` (default 14) that still hold unused ids
(``--strict`` turns the warning into an error).

    python3 scripts/reserve_ids.py --next REL
    python3 scripts/reserve_ids.py --reserve REL --count 20 --branch claude/x --purpose "digest relationships"
    python3 scripts/reserve_ids.py --reserve RQ-DIG --count 5 --date 20261222 --branch claude/x --purpose "digest"
    python3 scripts/reserve_ids.py --close REL-1103      # branch merged: the block stops counting as stale
    python3 scripts/reserve_ids.py --check [--strict]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESERVATIONS = DATA / "id-reservations.json"
QUEUE = "research-queue.json"
ORIGINAL_READ_SINCE = "2026-12-12"  # scripts/import_digest.py started recording original_read (commit bb87d84)
STALE_DAYS = 14

SEQUENTIAL = {"REL": ("REL-", 3), "DET-AI": ("DET-AI-", 3), "CAND": ("CAND-", 3), "LLMI-T": ("LLMI-T", 3),
              "HUNT": ("HUNT-", 3), "PIR": ("PIR-", 2), "ACH": ("ACH-", 2)}
RQ_FAMILY = re.compile(r"^RQ-[A-Z][A-Z0-9]*(-[A-Z][A-Z0-9]*)*$")
TAIL = re.compile(r"^(?P<stem>.*?)(?P<num>\d+)$")
DATE8 = re.compile(r"^\d{8}$")
STATUSES = {"active", "closed"}
# derived views that index records already defined elsewhere in data/ under the same id (not new records)
DERIVED = {"victimology.json"}
RECORD_ID = re.compile(r"\b(?:VULN|INCIDENT|CAMPAIGN|ACTOR|TOOL|SRC|DET-AI|REL|CAND|LLMI-T|HUNT)-?[A-Z0-9][A-Z0-9.-]*[A-Z0-9]\b")


# --------------------------------------------------------------------------- loading

def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def records(data_dir: Path) -> list[tuple[str, str]]:
    """(id, file) of every record in data/*.json: items of a top-level list, or of the lists in a top-level object."""
    out = []
    for path in sorted(data_dir.glob("*.json")):
        if path.name == RESERVATIONS.name or path.name in DERIVED:
            continue
        obj = load(path)
        lists = [obj] if isinstance(obj, list) else [v for v in obj.values() if isinstance(v, list)] if isinstance(obj, dict) else []
        for items in lists:
            for item in items:
                if isinstance(item, dict) and isinstance(item.get("id"), str):
                    out.append((item["id"], path.name))
    return out


def held_ids(data_dir: Path) -> set[str]:
    """Record ids plus numbers kept as aliases (a folded technique candidate keeps its provisional LLMI-T number)."""
    ids = {i for i, _ in records(data_dir)}
    cand = data_dir / "technique-candidates.json"
    if cand.exists():
        ids |= {a.get("provisional_id", "") for c in load(cand).get("items", []) for a in c.get("aliases", []) or []}
    return ids


def load_reservations(path: Path = RESERVATIONS) -> dict:
    if not path.exists():
        return {"meta": {}, "reservations": [], "waivers": []}
    return load(path)


def save_reservations(doc: dict, path: Path = RESERVATIONS) -> None:
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- numbering

def stem_for(prefix: str, day: str | None) -> tuple[str, int]:
    """(stem, width) of the ids a prefix produces; dated prefixes need a YYYYMMDD day."""
    if prefix in SEQUENTIAL:
        return SEQUENTIAL[prefix]
    if not day or not DATE8.match(day):
        raise ValueError(f"{prefix} ids are dated: pass --date YYYYMMDD")
    if prefix == "NEWS":
        return f"NEWS-{day}-", 2
    if prefix == "RN":
        return f"RN-{day[:4]}-{day[4:6]}-{day[6:]}-", 2
    if RQ_FAMILY.match(prefix):
        return f"{prefix}-{day}-", 2
    raise ValueError(f"unknown prefix {prefix}; use one of {', '.join(sorted(SEQUENTIAL))}, NEWS, RN or RQ-<FAMILY>")


def block(res: dict) -> tuple[str, int, int]:
    """(stem, first number, last number) of a reservation; ValueError if malformed."""
    a, b = TAIL.match(str(res.get("first", ""))), TAIL.match(str(res.get("last", "")))
    if not a or not b or a["stem"] != b["stem"] or int(a["num"]) > int(b["num"]):
        raise ValueError(f"malformed block {res.get('first')}..{res.get('last')}")
    return a["stem"], int(a["num"]), int(b["num"])


def numbers(ids: set[str], stem: str) -> set[int]:
    pat = re.compile(rf"^{re.escape(stem)}(\d+)$")
    return {int(m.group(1)) for i in ids if (m := pat.match(i))}


def reserved_numbers(stem: str, doc: dict | None = None) -> set[int]:
    """Every number reserved under a stem, in any status (numbers are never handed out twice)."""
    out: set[int] = set()
    for res in (doc or load_reservations()).get("reservations", []):
        try:
            s, lo, hi = block(res)
        except ValueError:
            continue
        if s == stem:
            out |= set(range(lo, hi + 1))
    return out


def fmt(stem: str, n: int, width: int) -> str:
    return f"{stem}{n:0{width}d}"


def next_free(stem: str, width: int, ids: set[str], doc: dict) -> int:
    return max(numbers(ids, stem) | reserved_numbers(stem, doc), default=0) + 1


def current_branch() -> str:
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True,
                              text=True, check=True).stdout.strip() or "unknown"
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def reserve(prefix: str, count: int, branch: str, purpose: str, today: date, day: str | None = None,
            data_dir: Path = DATA, path: Path = RESERVATIONS) -> dict:
    if count < 1:
        raise ValueError("--count must be at least 1")
    if not purpose.strip():
        raise ValueError("--purpose is required: say what the ids are for")
    stem, width = stem_for(prefix, day)
    doc = load_reservations(path)
    first = next_free(stem, width, held_ids(data_dir), doc)
    entry = {"prefix": prefix, "first": fmt(stem, first, width), "last": fmt(stem, first + count - 1, width), "count": count,
             "branch": branch, "reserved_on": today.isoformat(), "purpose": purpose.strip(), "status": "active"}
    doc.setdefault("reservations", []).append(entry)
    save_reservations(doc, path)
    return entry


def close(first: str, today: date, path: Path = RESERVATIONS) -> dict:
    doc = load_reservations(path)
    for res in doc.get("reservations", []):
        if res.get("first") == first:
            res["status"] = "closed"
            res["closed_on"] = today.isoformat()
            save_reservations(doc, path)
            return res
    raise ValueError(f"no reservation starts at {first}")


# --------------------------------------------------------------------------- checks

def check(today: date, stale_days: int = STALE_DAYS, strict: bool = False, data_dir: Path = DATA,
          path: Path = RESERVATIONS) -> tuple[list[str], list[str]]:
    """(errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    where: dict[str, list[str]] = defaultdict(list)
    for rid, f in records(data_dir):
        where[rid].append(f)
    for rid, files in sorted(where.items()):
        if len(files) > 1:
            errors.append(f"duplicate id {rid} in {', '.join(files)}")
    ids = set(where)

    doc = load_reservations(path)
    blocks: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    for res in doc.get("reservations", []):
        label = f"reservation {res.get('first')}..{res.get('last')}"
        try:
            stem, lo, hi = block(res)
        except ValueError as e:
            errors.append(f"{label}: {e}")
            continue
        missing = [k for k in ("prefix", "branch", "reserved_on", "purpose", "status") if not res.get(k)]
        if missing:
            errors.append(f"{label}: missing {', '.join(missing)}")
        if res.get("status") not in STATUSES:
            errors.append(f"{label}: status must be one of {sorted(STATUSES)}")
        if res.get("count") != hi - lo + 1:
            errors.append(f"{label}: count {res.get('count')} does not match the block ({hi - lo + 1})")
        for olo, ohi, other in blocks[stem]:
            if lo <= ohi and olo <= hi:
                errors.append(f"{label} overlaps {other}")
        blocks[stem].append((lo, hi, label))
        if res.get("status") == "active" and res.get("reserved_on"):
            age = (today - date.fromisoformat(res["reserved_on"])).days
            unused = sorted(set(range(lo, hi + 1)) - numbers(ids, stem))
            if age > stale_days and unused:
                msg = (f"{label} ({res.get('branch')}) is {age} days old with {len(unused)} unused id(s); "
                       "close it with --close once the branch is merged or abandoned")
                (errors if strict else warnings).append(msg)

    errors += promotion_errors(today, data_dir, doc)
    return errors, warnings


def promotion_errors(today: date, data_dir: Path, doc: dict) -> list[str]:
    """Accepted research-queue items (promoted into data/) since ORIGINAL_READ_SINCE need original_read true."""
    qpath = data_dir / QUEUE
    if not qpath.exists():
        return []
    waivers = {w.get("queue_id"): w for w in doc.get("waivers", [])}
    errors = []
    for wid, w in sorted(waivers.items()):
        if not w.get("reason") or not w.get("until"):
            errors.append(f"waiver {wid}: needs reason and until")
        elif date.fromisoformat(w["until"]) < today:
            errors.append(f"waiver {wid} expired on {w['until']}: fix original_read in {QUEUE} or renew the waiver")
    for item in load(qpath).get("items", []):
        if item.get("status") != "accepted" or str(item.get("observed_at", ""))[:10] < ORIGINAL_READ_SINCE:
            continue
        if item.get("original_read") is True:
            if item.get("id") in waivers:
                errors.append(f"waiver {item['id']} is no longer needed (original_read is true): remove it")
            continue
        if item.get("id") in waivers:
            continue
        got = item.get("original_read")
        errors.append(f"{QUEUE}: {item.get('id')} is accepted (promoted into data/) but original_read is "
                      f"{'absent' if got is None else json.dumps(got)}; read the original first, or add a dated waiver")
    return errors


def promotion_summary(data_dir: Path = DATA) -> dict:
    """Counts for the report line: accepted items by original_read, and how many name a record that exists."""
    qpath = data_dir / QUEUE
    if not qpath.exists():
        return {}
    ids = {i for i, _ in records(data_dir)}
    items = [i for i in load(qpath).get("items", []) if i.get("status") == "accepted"]
    since = [i for i in items if str(i.get("observed_at", ""))[:10] >= ORIGINAL_READ_SINCE]
    linked = sum(1 for i in items if set(RECORD_ID.findall(str((i.get("review") or {}).get("decision") or ""))) & ids)
    return {"accepted": len(items), "since_seal": len(since), "legacy_before_seal": len(items) - len(since),
            "since_seal_original_read": sum(1 for i in since if i.get("original_read") is True),
            "naming_a_record_in_data": linked}


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--next", metavar="PREFIX")
    g.add_argument("--reserve", metavar="PREFIX")
    g.add_argument("--close", metavar="FIRST_ID")
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--date", help="YYYYMMDD for dated prefixes (default today)")
    ap.add_argument("--branch", default=None, help="default: the current git branch")
    ap.add_argument("--purpose", default="")
    ap.add_argument("--today", type=date.fromisoformat, default=None, help=argparse.SUPPRESS)
    ap.add_argument("--stale-days", type=int, default=STALE_DAYS)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args(argv)
    today = a.today or date.today()
    day = a.date or today.strftime("%Y%m%d")
    try:
        if a.next:
            stem, width = stem_for(a.next, day)
            print(fmt(stem, next_free(stem, width, held_ids(DATA), load_reservations()), width))
            return 0
        if a.reserve:
            e = reserve(a.reserve, a.count, a.branch or current_branch(), a.purpose, today, day)
            print(f"reserved {e['first']}..{e['last']} for {e['branch']}: commit {RESERVATIONS.relative_to(ROOT)} before using them")
            return 0
        if a.close:
            e = close(a.close, today)
            print(f"closed {e['first']}..{e['last']}")
            return 0
    except ValueError as e:
        print(f"reserve_ids: {e}")
        return 2
    errors, warnings = check(today, a.stale_days, a.strict)
    for w in warnings:
        print(f"WARN {w}")
    for e in errors:
        print(f"ERROR {e}")
    if not errors:
        s = promotion_summary()
        print(f"reserve_ids: OK ({len(load_reservations().get('reservations', []))} reservation(s); accepted queue items: "
              f"{s.get('since_seal_original_read', 0)}/{s.get('since_seal', 0)} since {ORIGINAL_READ_SINCE} read in the original, "
              f"{s.get('legacy_before_seal', 0)} legacy; {len(load_reservations().get('waivers', []))} waiver(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
