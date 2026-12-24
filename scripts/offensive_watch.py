#!/usr/bin/env python3
"""Offensive-agent watchlist: the names of agentic pentest and offensive frameworks the repository already tracks.

The list is read from data/tool-dossiers/*.json (meta.name and identity.aliases), so it grows whenever an analyst
adds a dossier; nothing is typed twice. A name only counts as a hit when the same text also carries an
offensive-security context word (pentest, red team, exploit, hacking, C2, offensive...), because many framework
names are ordinary words (Strix, Viper, Shannon, Guardian, Nebula).

Used by:
  * scripts/source_radar.py: an item that names a watched framework is relevant and gets the tag agentic-offensive;
  * scripts/radar_pipeline.py: dossier alerts (a lead newer than the dossier's as_of) and source candidates;
  * scripts/source_discovery.py: the daily search for new sources about offensive agents.

Stdlib only.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOSSIERS = ROOT / "data" / "tool-dossiers"

CONTEXT_TERMS = (
    "pentest", "pen test", "penetration test", "penetration-test", "red team", "red-team", "redteam", "offensive",
    "exploit", "hacking", "hacker", "attack framework", "attack agent", "c2", "command and control", "intrusion",
    "post-exploitation", "malware", "threat actor", "honeypot", "kev", "campaign", "compromise",
)
_CONTEXT_RE = re.compile(r"\b(" + "|".join(re.escape(t) for t in CONTEXT_TERMS) + r")", re.IGNORECASE)
_ASCII_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._+-]{2,40}$")
# names too generic to match even with context (they would tag every pentest article)
STOP_NAMES = {"agent", "agents", "pentest", "pentest harness", "bug bounty platform", "ctf agent", "pentest-ai", "ptai", "pf", "dsh",
              "cli", "ai", "a0", "kritt", "hermes", "sage", "apex", "ares", "pensar", "guardian", "viper", "nebula", "redai",
              "cyber-scan", "cyber-audit", "heimdall", "artemis", "shannon", "z3r0"}


def _clean(name: str) -> str:
    return re.sub(r"\s*\(.*?\)\s*", " ", name).strip()


def load_watch(root: Path = ROOT) -> list[dict]:
    """One entry per dossier: slug, display name, match terms, as_of and the dossier's malicious-use verdict."""
    out = []
    for p in sorted((root / "data" / "tool-dossiers").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        m = d.get("meta", {})
        names = [m.get("name", "")] + list((d.get("identity") or {}).get("aliases") or [])
        terms = []
        for n in names:
            for cand in {_clean(n), n.strip()}:
                c = cand.strip()
                if c and _ASCII_NAME.match(c) and c.lower() not in STOP_NAMES and len(c) >= 4 and c.lower() not in {t.lower() for t in terms}:
                    terms.append(c)
        if terms:
            out.append({"slug": m.get("slug", p.stem), "name": m.get("name", p.stem), "terms": terms, "as_of": m.get("as_of", ""),
                        "malicious_use_evidence": m.get("malicious_use_evidence", ""), "file": f"data/tool-dossiers/{p.name}"})
    primary = {_clean(w["name"]).lower(): w["slug"] for w in out}
    for w in out:  # an alias that is another dossier's own name belongs to that dossier (ARTEX-CC lists "ARTEX")
        w["terms"] = [t for t in w["terms"] if primary.get(t.lower(), w["slug"]) == w["slug"]]
    return [w for w in out if w["terms"]]


def _pattern(term: str) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", re.IGNORECASE)


_CACHE: dict[int, list[tuple[dict, list[re.Pattern]]]] = {}


def hits(text: str, watch: list[dict]) -> list[str]:
    """Slugs of watched frameworks named in text, only when the text also has an offensive-security context word."""
    if not text or not watch or not _CONTEXT_RE.search(text):
        return []
    key = id(watch)
    if key not in _CACHE:
        _CACHE[key] = [(w, [_pattern(t) for t in w["terms"]]) for w in watch]
    return [w["slug"] for w, pats in _CACHE[key] if any(p.search(text) for p in pats)]


def names(watch: list[dict], slugs: list[str]) -> list[str]:
    by = {w["slug"]: w["name"] for w in watch}
    return [by.get(s, s) for s in slugs]
