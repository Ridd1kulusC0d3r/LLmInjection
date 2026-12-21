#!/usr/bin/env python3
"""Keep identifiers collision-free when several runs work in parallel (stdlib only).

Daily runs that cannot see each other's unmerged work used to claim the same next number (three runs took
DET-AI-061; LLMI-T029 and T030 got four meanings each). The rule now:

* a run that adds a detection, relationship or technique candidate writes a **provisional** id stamped with its
  date: ``DET-AI-PROV-20261212-01``, ``REL-PROV-20261212-01``, ``CAND-PROV-20261212-01`` (lower case in file
  names and Sigma tags: ``det-ai-prov-20261212-01``);
* technique ideas go to ``data/technique-candidates.json`` as ``CAND-NNN``; an ``LLMI-Tnnn`` number exists only
  once a candidate is promoted into ``data/techniques.json``;
* just before merge, ``--apply`` swaps every provisional id for the next free number across the repository and
  renames files that carry it; numbers reserved by another branch in ``data/id-reservations.json``
  (``scripts/reserve_ids.py``) are skipped.

    python scripts/assign_ids.py --check            # collisions, stray numbers, provisional ids (CI)
    python scripts/assign_ids.py --check --strict   # also fail while provisional ids remain
    python scripts/assign_ids.py --next DET-AI      # print the next free id
    python scripts/assign_ids.py --apply [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

# kind -> (data file, collection key, number width)
KINDS = {
    "DET-AI": ("detections.json", "detections", 3),
    "REL": ("relationships.json", "relationships", 3),
    "CAND": ("technique-candidates.json", "items", 3),
    "LLMI-T": ("techniques.json", "techniques", 3),
    # analytic registers (scripts/cti_products.py): hand-numbered, checked here for collisions like the others
    "IW": ("indicators-warnings.json", "indicators", 3),
    "KA": ("key-assumptions.json", "assumptions", 3),
    "CG": ("collection-gaps.json", "gaps", 3),
}
SEP = {"DET-AI": "-", "REL": "-", "CAND": "-", "LLMI-T": "", "IW": "-", "KA": "-", "CG": "-"}  # LLMI-T001 has no dash before the number
PROV = re.compile(r"\b(DET-AI|REL|CAND)-PROV-(\d{8})-(\d{2})\b")
PROV_LOWER = re.compile(r"\b(det-ai)-prov-(\d{8})-(\d{2})\b")
TECH_REF = re.compile(r"\bLLMI-T(\d{3})\b")
SIGMA_TAG = re.compile(r"llminjection\.(det-ai-\d{3})\b")
# Generated or vendored trees are rebuilt from data/, so they are never rewritten by hand here.
SKIP_DIRS = {".git", "dist", "_site", "node_modules", "__pycache__", "exports", "site"}
# This tool and its tests talk about provisional ids without being provisional work.
SKIP_FILES = {"scripts/assign_ids.py", "tests/test_assign_ids.py"}
TEXT_SUFFIXES = {".json", ".md", ".yml", ".yaml", ".py", ".csv", ".txt", ".html", ".svg", ".toml"}


def collection(kind: str) -> list[dict]:
    name, key, _ = KINDS[kind]
    path = DATA / name
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get(key, [])


def numbers(kind: str) -> list[int]:
    pat = re.compile(rf"^{re.escape(kind + SEP[kind])}(\d+)$")
    ids = [str(item.get("id", "")) for item in collection(kind)]
    # A folded candidate keeps its number as an alias, so the number stays taken and old proposals stay unambiguous.
    ids += [str(a.get("provisional_id", "")) for item in collection(kind) for a in item.get("aliases", []) or []]
    return sorted({int(m.group(1)) for i in ids if (m := pat.match(i))})


def next_id(kind: str, taken: set[int] | None = None) -> str:
    """One above every number in use, taken in this run, or reserved in data/id-reservations.json (reserve_ids.py)."""
    from reserve_ids import RESERVATIONS, load_reservations, reserved_numbers

    reserved = reserved_numbers(kind + SEP[kind], load_reservations(DATA / RESERVATIONS.name))
    used = set(numbers(kind)) | (taken or set()) | reserved
    n = max(used, default=0) + 1
    return f"{kind}{SEP[kind]}{n:0{KINDS[kind][2]}d}"


def text_files() -> list[Path]:
    out = []
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if path.is_file() and path.suffix in TEXT_SUFFIXES and not (set(rel.parts) & SKIP_DIRS) and rel.as_posix() not in SKIP_FILES:
            out.append(path)
    return sorted(out)


def find_provisional() -> dict[str, list[str]]:
    """Provisional token (upper case) -> files that mention it, in either case."""
    hits: dict[str, list[str]] = {}
    for path in text_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        tokens = {m.group(0) for m in PROV.finditer(text)}
        tokens |= {m.group(0).upper() for m in PROV_LOWER.finditer(text)}
        for tok in tokens:
            hits.setdefault(tok, []).append(str(path.relative_to(ROOT)))
    for path in ROOT.rglob("*prov-*"):
        if path.is_file() and not (set(path.relative_to(ROOT).parts) & SKIP_DIRS):
            for m in PROV_LOWER.finditer(path.name):
                hits.setdefault(m.group(0).upper(), []).append(str(path.relative_to(ROOT)))
    return hits


def plan() -> dict[str, str]:
    """Deterministic mapping: provisional ids sorted by date then sequence, numbered after the current maximum."""
    mapping: dict[str, str] = {}
    taken: dict[str, set[int]] = {k: set() for k in KINDS}
    for tok in sorted(find_provisional(), key=lambda t: (PROV.match(t).group(2), PROV.match(t).group(3), t)):
        kind = PROV.match(tok).group(1)
        new = next_id(kind, taken[kind])
        taken[kind].add(int(re.search(r"(\d+)$", new).group(1)))
        mapping[tok] = new
    return mapping


def apply(mapping: dict[str, str], dry_run: bool) -> list[str]:
    changed = []
    lower = {k.lower(): v.lower() for k, v in mapping.items()}
    for path in text_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        new = text
        for old, rep in mapping.items():
            new = new.replace(old, rep)
        for old, rep in lower.items():
            new = new.replace(old, rep)
        if new != text:
            changed.append(str(path.relative_to(ROOT)))
            if not dry_run:
                path.write_text(new, encoding="utf-8")
    for path in sorted(ROOT.rglob("*prov-*")):
        if not path.is_file() or set(path.relative_to(ROOT).parts) & SKIP_DIRS:
            continue
        name = path.name
        for old, rep in lower.items():
            name = name.replace(old, rep)
        if name != path.name:
            changed.append(f"{path.relative_to(ROOT)} -> {name}")
            if not dry_run:
                path.rename(path.with_name(name))
    return changed


def check(strict: bool) -> list[str]:
    errors: list[str] = []
    for kind in KINDS:
        seen: set[str] = set()
        for item in collection(kind):
            iid = item.get("id")
            if iid in seen:
                errors.append(f"{KINDS[kind][0]}: duplicate id {iid}")
            seen.add(iid)

    techniques = {t["id"] for t in collection("LLMI-T")}
    top = max(numbers("LLMI-T"), default=0)
    candidates = collection("CAND")
    aliases = {a["provisional_id"] + "@" + a["proposal"] for c in candidates for a in c.get("aliases", [])}
    for c in candidates:
        if c.get("status") == "promoted" and c.get("promoted_to") not in techniques:
            errors.append(f"technique-candidates: {c['id']} is promoted to {c.get('promoted_to')}, which is not in techniques.json")
        if c.get("status") != "promoted" and c.get("promoted_to"):
            errors.append(f"technique-candidates: {c['id']} has promoted_to but status {c.get('status')}")

    # A proposal heading that defines an LLMI-T number above the catalogue must be registered as a candidate alias.
    # Prose cross-references ("T029 is already proposed in ...") are not definitions and are not checked.
    for path in sorted((ROOT / "intake" / "proposals").glob("*.md")):
        rel = str(path.relative_to(ROOT))
        headings = "\n".join(line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("#"))
        for m in TECH_REF.finditer(headings):
            tid = m.group(0)
            if int(m.group(1)) > top and f"{tid}@{rel}" not in aliases:
                errors.append(f"{rel}: {tid} is above the catalogue (LLMI-T{top:03d}) and not registered in technique-candidates.json; use a CAND id")

    detections = {d["id"].lower() for d in collection("DET-AI")}
    for path in sorted((ROOT / "detections" / "sigma").glob("*.yml")):
        tags = set(SIGMA_TAG.findall(path.read_text(encoding="utf-8")))
        stem = re.match(r"(det-ai-\d{3})", path.name)
        for tag in tags:
            if tag not in detections:
                errors.append(f"{path.relative_to(ROOT)}: tag {tag} has no detection in detections.json")
        if stem and tags and stem.group(1) not in tags:
            errors.append(f"{path.relative_to(ROOT)}: file name {stem.group(1)} does not match its tag {sorted(tags)}")

    prov = find_provisional()
    if prov and strict:
        for tok, files in sorted(prov.items()):
            errors.append(f"provisional id {tok} still present in {', '.join(sorted(set(files))[:4])}; run --apply")
    elif prov:
        print(f"assign_ids: {len(prov)} provisional id(s) awaiting --apply: {', '.join(sorted(prov))}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--next", choices=sorted(KINDS))
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.next:
        print(next_id(a.next))
        return 0
    if a.apply:
        mapping = plan()
        for old, new in mapping.items():
            print(f"{old} -> {new}")
        for line in apply(mapping, a.dry_run):
            print(f"  {line}")
        if not mapping:
            print("assign_ids: no provisional ids")
        return 0
    errors = check(a.strict)
    for e in errors:
        print(f"ERROR {e}")
    if not errors:
        print(f"assign_ids: OK (next free: {', '.join(next_id(k) for k in KINDS)})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
