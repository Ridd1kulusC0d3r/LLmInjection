#!/usr/bin/env python3
"""Minimal Sigma evaluator for detection-as-code tests.

Evaluates the subset of Sigma the repository uses against JSON log events:
field modifiers contains, startswith, endswith, re, cidr and all; plain values
with * and ? wildcards (case-insensitive, like Sigma); selections as maps (AND)
or lists of maps (OR); conditions with and, or, not, parentheses, "1 of x*",
"all of x*" and "them".

Fixtures live in tests/sigma/<rule-file-stem>.json:
    {"rule": "det-ai-053-ai-service-spawns-shell.yml", "document": 0,
     "positive": [{...event...}], "negative": [{...event...}]}

    python3 scripts/sigma_eval.py            # run every fixture, exit 1 on a miss
    python3 scripts/sigma_eval.py --list     # rules with and without fixtures

This is not a Sigma backend: it proves the rule logic matches the behaviour the
rule describes and does not match the documented false positives. Converting to
a SIEM query is still pySigma's job.
"""

from __future__ import annotations

import argparse
import fnmatch
import ipaddress
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "detections/sigma"
FIXTURES = ROOT / "tests/sigma"

SUPPORTED = {"contains", "startswith", "endswith", "re", "cidr", "all"}


class SigmaError(ValueError):
    pass


def load_rule(path: Path, document: int = 0) -> dict:
    """Load one document of a rule file; multi-document files hold building blocks plus a correlation."""
    docs = [d for d in yaml.safe_load_all(path.read_text(encoding="utf-8")) if d]
    rule = docs[document] if document < len(docs) else None
    if not isinstance(rule, dict) or "detection" not in rule:
        raise SigmaError(f"{path.name}[{document}]: no detection block")
    return rule


def _sigma_pattern(value: str) -> tuple[str, bool]:
    """Sigma string escaping: \\ is one backslash, \\* and \\? are literal; other backslashes are literal.

    Returns a regex body and whether the value had unescaped wildcards."""
    out, wild, i = [], False, 0
    while i < len(value):
        ch = value[i]
        if ch == "\\" and i + 1 < len(value) and value[i + 1] in "\\*?":
            out.append(re.escape(value[i + 1]))
            i += 2
            continue
        if ch == "*":
            out.append(".*")
            wild = True
        elif ch == "?":
            out.append(".")
            wild = True
        else:
            out.append(re.escape(ch))
        i += 1
    return "".join(out), wild


def _match_value(actual, expected, mods: list[str]) -> bool:
    if expected is None:
        return actual is None or actual == ""
    if actual is None:
        return False
    a, e = str(actual), str(expected)
    if "cidr" in mods:
        try:
            return ipaddress.ip_address(a) in ipaddress.ip_network(e, strict=False)
        except ValueError:
            return False
    if "re" in mods:
        return re.search(e, a) is not None
    body, _ = _sigma_pattern(e)
    if "contains" in mods:
        body = f".*{body}.*"
    elif "startswith" in mods:
        body = f"{body}.*"
    elif "endswith" in mods:
        body = f".*{body}"
    return re.fullmatch(body, a, re.I | re.S) is not None


def _match_field(event: dict, key: str, expected) -> bool:
    field, *mods = key.split("|")
    bad = set(mods) - SUPPORTED
    if bad:
        raise SigmaError(f"unsupported modifier(s) {sorted(bad)} on {field}")
    actual = event.get(field)
    values = expected if isinstance(expected, list) else [expected]
    hits = (_match_value(actual, v, mods) for v in values)
    return all(hits) if "all" in mods else any(hits)


def _match_selection(event: dict, sel) -> bool:
    if isinstance(sel, list):
        if all(isinstance(x, dict) for x in sel):
            return any(_match_selection(event, x) for x in sel)
        # keyword list: any value anywhere in the event
        blob = " ".join(str(v) for v in event.values()).lower()
        return any(str(x).lower() in blob for x in sel)
    if isinstance(sel, dict):
        return all(_match_field(event, k, v) for k, v in sel.items())
    raise SigmaError(f"unsupported selection type {type(sel).__name__}")


_TOKEN = re.compile(r"\(|\)|\band\b|\bor\b|\bnot\b|\b(?:1|all) of [\w*]+|[\w*]+")


def _tokens(cond: str) -> list[str]:
    toks = _TOKEN.findall(cond)
    if "".join(toks).replace(" ", "") != re.sub(r"\s+", "", cond):
        raise SigmaError(f"cannot parse condition: {cond}")
    return toks


def evaluate(rule: dict, event: dict) -> bool:
    det = {k: v for k, v in rule["detection"].items() if k not in ("condition", "timeframe")}
    cond = rule["detection"]["condition"]
    if isinstance(cond, list):
        return any(evaluate({"detection": {**det, "condition": c}}, event) for c in cond)
    results = {name: _match_selection(event, sel) for name, sel in det.items()}
    toks = _tokens(cond)
    pos = 0

    def group(pattern: str) -> list[bool]:
        names = list(results) if pattern == "them" else [n for n in results if fnmatch.fnmatchcase(n, pattern)]
        if not names:
            raise SigmaError(f"no selection matches {pattern}")
        return [results[n] for n in names]

    def atom() -> bool:
        nonlocal pos
        t = toks[pos]
        pos += 1
        if t == "(":
            v = expr()
            if toks[pos] != ")":
                raise SigmaError("missing )")
            pos += 1
            return v
        if t == "not":
            return not atom()
        if t.startswith("1 of "):
            return any(group(t[5:]))
        if t.startswith("all of "):
            return all(group(t[7:]))
        if t not in results:
            raise SigmaError(f"condition names unknown selection {t}")
        return results[t]

    def conj() -> bool:
        nonlocal pos
        v = atom()
        while pos < len(toks) and toks[pos] == "and":
            pos += 1
            rhs = atom()
            v = v and rhs
        return v

    def expr() -> bool:
        nonlocal pos
        v = conj()
        while pos < len(toks) and toks[pos] == "or":
            pos += 1
            rhs = conj()
            v = v or rhs
        return v

    out = expr()
    if pos != len(toks):
        raise SigmaError(f"trailing tokens in condition: {toks[pos:]}")
    return out


def run_fixture(path: Path) -> list[str]:
    fx = json.loads(path.read_text(encoding="utf-8"))
    rule = load_rule(RULES / fx["rule"], fx.get("document", 0))
    errs = []
    if not fx.get("positive") or not fx.get("negative"):
        errs.append(f"{path.name}: needs at least one positive and one negative event")
    for i, ev in enumerate(fx.get("positive", [])):
        if not evaluate(rule, ev):
            errs.append(f"{path.name}: positive[{i}] did not match")
    for i, ev in enumerate(fx.get("negative", [])):
        if evaluate(rule, ev):
            errs.append(f"{path.name}: negative[{i}] matched")
    return errs


def coverage() -> tuple[list[str], list[str]]:
    rules = sorted(p.name for p in RULES.glob("*.yml"))
    tested = {json.loads(p.read_text(encoding="utf-8"))["rule"] for p in FIXTURES.glob("*.json")}
    return [r for r in rules if r in tested], [r for r in rules if r not in tested]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    tested, untested = coverage()
    if args.list:
        for r in tested:
            print(f"tested    {r}")
        for r in untested:
            print(f"untested  {r}")
        return 0
    errs: list[str] = []
    for p in sorted(FIXTURES.glob("*.json")):
        errs += run_fixture(p)
    for e in errs:
        print(f"FAIL {e}")
    print(f"sigma_eval: {len(tested)}/{len(tested) + len(untested)} rules with fixtures, {len(errs)} failure(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
