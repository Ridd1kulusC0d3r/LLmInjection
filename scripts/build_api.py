#!/usr/bin/env python3
"""Build a versioned, static read-only API from validated LLMInjection datasets."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DIST = ROOT / "dist"
API = DIST / "api" / "v1"

KEYS = ("items", "hunts", "families", "countries", "pirs", "analyses", "diamonds")

FILES = [
    "actors.json",
    "campaigns.json",
    "incidents.json",
    "techniques.json",
    "models.json",
    "frameworks.json",
    "test-cases.json",
    "controls.json",
    "detections.json",
    "sources.json",
    "relationships.json",
    "ecosystem.json",
    "vulnerabilities.json",
    "threat-landscape-2026.json",
    "ot-source-registry.json",
    "ot-scenarios.json",
    "ot-datasets.json",
    "tools.json",
    "hunts.json",
    "pirs.json",
    "ach.json",
    "diamond-model.json",
    "intel-hub.json",
    "news.json",
    "technique-candidates.json",
    "research-queue.json",
    "dataset-manifest.json",
    "contributors.json",
    "stats.json",
    "actors-by-country.json",
    "release-notes.json",
    "predictions.json",
    "calibration.json",
    "quality.json",
]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    API.mkdir(parents=True, exist_ok=True)
    endpoints = []

    for filename in FILES:
        src = DATA / filename
        dst = API / filename
        shutil.copyfile(src, dst)
        obj = load(src)

        if isinstance(obj, list):
            count = len(obj)
        elif filename == "threat-landscape-2026.json":
            count = len(obj.get("key_metrics", []))
        elif isinstance(obj, dict) and any(isinstance(obj.get(k), list) for k in KEYS):
            count = len(next(obj[k] for k in KEYS if isinstance(obj.get(k), list)))
        else:
            count = 1

        endpoints.append(
            {
                "name": filename.removesuffix(".json"),
                "path": filename,
                "records": count,
            }
        )

    for filename in ("graph.json", "llminjection-stix.json"):
        src = DIST / filename
        if not src.exists():
            raise SystemExit(f"missing {src}; run scripts/build_graph.py first")
        shutil.copyfile(src, API / filename)

    manifest = load(DATA / "dataset-manifest.json")
    # The manifest's snapshot date is written by hand and goes stale; report the newest monthly snapshot and the
    # newest date in the records instead, so API clients can tell how fresh the data is.
    snapshots = sorted((DATA / "snapshots").glob("*.json"))
    if snapshots:
        manifest["snapshot"] = snapshots[-1].stem
    dates = [s.get("last_verified", "") for s in load(DATA / "sources.json")]
    dates += [i.get("reported", "") for i in load(DATA / "incidents.json")]
    manifest["data_updated"] = max(d for d in dates if len(d or "") == 10 and d[4] == "-")
    manifest["datasets"] = sorted(set(manifest.get("datasets", [])) | {f for f in FILES if f not in ("dataset-manifest.json", "contributors.json")})
    index = {
        "api_version": "v1",
        "dataset": manifest,
        "endpoints": endpoints,
        "generated_exports": ["graph.json", "llminjection-stix.json"],
        "note": "Static read-only API generated from CI-validated repository data.",
    }
    (API / "index.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Built static API with {len(endpoints)} dataset endpoints at {API}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
