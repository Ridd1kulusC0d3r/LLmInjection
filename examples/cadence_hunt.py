#!/usr/bin/env python3
"""Sort command sessions into human, autonomous agent and human-guided agent by timing alone (stdlib only).

Why timing: CrowdStrike's write-up of the Apereo CAS intrusions (SRC-CROWDSTRIKE-APEREO-CAS-LLM-2026-12) describes
commands issued "at machine speed in tight sub-second clusters separated by longer human-review gaps": pauses of 5
to 19 minutes in its first case, the longest pauses 8 to 21 minutes overall. A person typing cannot issue several
commands within a second; an agent left alone rarely waits a quarter of an hour; a person reviewing an agent's work
produces exactly that alternation. This tool measures it per session and says why it chose a label.

It is a hunting lead, not a verdict. Pasted scripts, `for` loops expanded by a shell, configuration management
and CI all produce sub-second bursts; the rules below need several bursts and, for the guided label, several
review-length pauses, and a single burst is reported as "indeterminate" rather than "agent".

Input: JSON Lines or CSV with a timestamp (epoch seconds or ISO 8601), a session key and the command line, e.g.
auditd/EDR process events already reduced to one interactive session (host + user + tty or parent shell).

    python examples/cadence_hunt.py events.jsonl
    python examples/cadence_hunt.py events.csv --session-field host --json
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path

BURST_GAP = 1.0           # seconds: faster than any typist between two distinct commands
BURST_MIN = 3             # commands in a run before it counts as a burst
REVIEW_MIN = 4 * 60       # seconds: lower edge of a human-review pause, below CrowdStrike's 5 minutes
REVIEW_MAX = 25 * 60      # seconds: upper edge, above CrowdStrike's 21 minutes
MIN_EVENTS = 8


@dataclass
class Verdict:
    session: str
    label: str
    events: int
    span_min: float
    bursts: int
    burst_share: float
    review_pauses: int
    median_gap_s: float
    reasons: list[str] = field(default_factory=list)


def parse_ts(value: str | float | int) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    try:
        return float(text)
    except ValueError:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()


def bursts_of(times: list[float]) -> list[tuple[int, int]]:
    """(start, end) index pairs of runs whose consecutive gaps are all within BURST_GAP and that hold BURST_MIN+ events."""
    runs, start = [], 0
    for i in range(1, len(times) + 1):
        if i == len(times) or times[i] - times[i - 1] > BURST_GAP:
            if i - start >= BURST_MIN:
                runs.append((start, i - 1))
            start = i
    return runs


def classify(session: str, times: list[float]) -> Verdict:
    times = sorted(times)
    gaps = [b - a for a, b in zip(times, times[1:], strict=False)]
    runs = bursts_of(times)
    in_burst = sum(e - s + 1 for s, e in runs)
    # Review pauses only count between two bursts: idle time before the first or after the last says nothing.
    between = [times[runs[k + 1][0]] - times[runs[k][1]] for k in range(len(runs) - 1)]
    review = [g for g in between if REVIEW_MIN <= g <= REVIEW_MAX]
    v = Verdict(session, "indeterminate", len(times), round((times[-1] - times[0]) / 60, 1) if times else 0.0,
                len(runs), round(in_burst / len(times), 2) if times else 0.0, len(review),
                round(statistics.median(gaps), 2) if gaps else 0.0)

    if len(times) < MIN_EVENTS:
        v.label = "insufficient"
        v.reasons.append(f"{len(times)} events; at least {MIN_EVENTS} are needed")
    elif v.burst_share < 0.3:
        v.label = "human"
        v.reasons.append(f"only {v.burst_share:.0%} of commands fall in sub-second bursts")
    elif len(runs) >= 3 and len(review) >= 2:
        v.label = "human-guided-agent"
        v.reasons.append(f"{len(runs)} sub-second bursts separated by {len(review)} pauses of "
                         f"{REVIEW_MIN // 60}-{REVIEW_MAX // 60} min ({', '.join(f'{g / 60:.0f}' for g in review)} min)")
    elif len(runs) >= 3 and not any(g > REVIEW_MIN for g in between):
        v.label = "autonomous-agent"
        v.reasons.append(f"{len(runs)} sub-second bursts and no pause between them longer than {REVIEW_MIN // 60} min")
    else:
        v.reasons.append(f"{len(runs)} burst(s), {len(review)} review-length pause(s): consistent with a pasted script "
                         "or a loop; read the commands")
    return v


def read_events(path: Path, ts_field: str, session_field: str) -> dict[str, list[float]]:
    sessions: dict[str, list[float]] = {}
    with path.open(encoding="utf-8", newline="") as fh:
        rows = csv.DictReader(fh) if path.suffix.lower() == ".csv" else (json.loads(line) for line in fh if line.strip())
        for row in rows:
            sessions.setdefault(str(row.get(session_field, "default")), []).append(parse_ts(row[ts_field]))
    return sessions


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("events", type=Path)
    ap.add_argument("--ts-field", default="ts")
    ap.add_argument("--session-field", default="session")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    verdicts = [classify(s, t) for s, t in sorted(read_events(a.events, a.ts_field, a.session_field).items())]
    if a.json:
        print(json.dumps([asdict(v) for v in verdicts], indent=2, ensure_ascii=False))
    else:
        for v in verdicts:
            print(f"{v.session}\t{v.label}\tevents={v.events} span={v.span_min}min bursts={v.bursts} "
                  f"burst_share={v.burst_share} review_pauses={v.review_pauses}\t{'; '.join(v.reasons)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
