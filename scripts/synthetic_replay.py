#!/usr/bin/env python3
"""Synthetic replay harness: rule-derived positive and negative events for every tested Sigma rule.

For each rule that has fixtures in tests/sigma/, this script reads the rule's detection block (its documented log
source and the fields it matches) and builds benign synthetic events from the rule's own literals:

* **positives**: one event per satisfiable combination of selections (up to ``MAX_POSITIVES``);
* **boundary negatives**: events one selection away from a positive (a required selection made false, or a
  filter made true), so every ``and`` and every ``not filter`` is exercised;
* **benign background**: the ordinary-activity part of ``replay_eval.synthetic_corpus()`` plus every documented
  false positive in tests/sigma/ (fixture negatives of every rule).

Every event goes through the repository's own evaluator (``sigma_eval.evaluate``) and the result is written to
``lab-results/replay/synthetic-rules.json``. Each detection in data/detections.json gets ``replay_validated``
(true when every positive fires, no negative fires, every selection is reachable and no background event of the
same log source fires, with at least one such event; informational building blocks may fire on background)
and ``replay_evidence`` (counts and the evidence path).

This does **not** raise any detection to N3. The maturity scale (scripts/detection_maturity.py,
docs/DETECTION-ENGINEERING.md) reserves N3 for a replay of real telemetry recorded in ``validation``. Events built
from a rule's own strings show the logic is reachable, that filters bite, and that ordinary activity stays quiet;
they cannot show the rule sees what an attacker actually does in your logs.

Events are benign by construction: field values are the rule's literal strings, a sampled match of its regexes,
or fixed filler tokens. No command is executed and no payload is generated.

    python3 scripts/synthetic_replay.py           # write the evidence file and the detection fields
    python3 scripts/synthetic_replay.py --check   # exit 1 if either is stale or a rule's logic fails its replay

Background false positives are findings, not CI failures: they set replay_validated to false and are listed with
their source so the allowlist can be written.
"""

from __future__ import annotations

import argparse
import ipaddress
import itertools
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

try:  # Python 3.11+
    import re._parser as sre_p  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover - older interpreters
    import sre_parse as sre_p  # type: ignore[no-redef]

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sigma_eval  # noqa: E402
from common import DATA, ROOT, load_data, write_json  # noqa: E402

OUT = ROOT / "lab-results/replay/synthetic-rules.json"
SEED = 20261221
BACKGROUND = 3000
MAX_POSITIVES = 8
MAX_NEGATIVES = 16
ATTEMPTS = 40
NEUTRAL = "synthetic-replay-benign"
NEUTRAL_IP = "192.0.2.10"  # TEST-NET-1, never routed
FILLER = "x"
SELECTION_FIELD = "__selection__"
MATURITY_NOTE = ("Synthetic replay built from each rule's own strings. It does not raise any detection to N3: the "
                 "maturity scale reserves N3 for a replay of real telemetry recorded in the detection's validation field.")


# --------------------------------------------------------------------------- value generation

def _unsigma(value: str, r: random.Random) -> str:
    """A concrete string matched by a Sigma value: unescape \\* \\? \\\\, wildcards become filler."""
    out, i = [], 0
    while i < len(value):
        ch = value[i]
        if ch == "\\" and i + 1 < len(value) and value[i + 1] in "\\*?":
            out.append(value[i + 1])
            i += 2
            continue
        out.append("" if ch == "*" else FILLER if ch == "?" else ch)
        i += 1
    return "".join(out)


_CATEGORY = {"CATEGORY_DIGIT": "1", "CATEGORY_SPACE": " ", "CATEGORY_WORD": "a",
             "CATEGORY_NOT_DIGIT": "a", "CATEGORY_NOT_SPACE": "a", "CATEGORY_NOT_WORD": " "}
_CANDIDATES = "a1 -_/.:=Az"


def _in_set(items, ch: str) -> bool:
    for op, av in items:
        name = str(op)
        if name == "LITERAL" and chr(av) == ch:
            return True
        if name == "RANGE" and av[0] <= ord(ch) <= av[1]:
            return True
        if name == "CATEGORY" and re.fullmatch({"CATEGORY_DIGIT": r"\d", "CATEGORY_SPACE": r"\s", "CATEGORY_WORD": r"\w",
                                                "CATEGORY_NOT_DIGIT": r"\D", "CATEGORY_NOT_SPACE": r"\S",
                                                "CATEGORY_NOT_WORD": r"\W"}[str(av)], ch):
            return True
    return False


def _sample(parsed, r: random.Random, groups: dict) -> str:
    out = []
    for op, av in parsed:
        name = str(op)
        if name == "LITERAL":
            out.append(chr(av))
        elif name == "NOT_LITERAL":
            out.append("a" if chr(av) != "a" else "b")
        elif name == "ANY":
            out.append(FILLER)
        elif name == "IN":
            if av and str(av[0][0]) == "NEGATE":
                out.append(next(c for c in _CANDIDATES if not _in_set(av[1:], c)))
            else:
                op0, a0 = r.choice(av)
                n0 = str(op0)
                out.append(chr(a0) if n0 == "LITERAL" else chr(a0[0]) if n0 == "RANGE" else _CATEGORY[str(a0)])
        elif name in ("MAX_REPEAT", "MIN_REPEAT", "POSSESSIVE_REPEAT"):
            lo, _hi, sub = av
            out.append("".join(_sample(sub, r, groups) for _ in range(max(lo, 0))))
        elif name == "BRANCH":
            out.append(_sample(r.choice(av[1]), r, groups))
        elif name == "SUBPATTERN":
            gid, sub = av[0], av[-1]
            s = _sample(sub, r, groups)
            if gid:
                groups[gid] = s
            out.append(s)
        elif name == "CATEGORY":
            out.append(_CATEGORY[str(av)])
        elif name == "GROUPREF":
            out.append(groups.get(av, ""))
        elif name in ("AT", "ASSERT", "ASSERT_NOT"):
            continue
        else:  # pragma: no cover - construct not used by the repository's rules
            raise sigma_eval.SigmaError(f"cannot sample regex construct {name}")
    return "".join(out)


def sample_regex(pattern: str, r: random.Random) -> str:
    return _sample(sre_p.parse(pattern), r, {})


def _piece(mods: list[str], value, r: random.Random) -> tuple[str, str]:
    """(kind, text) for one constraint value: kind is whole, prefix, suffix or middle."""
    if value is None:
        return "whole", ""
    v = str(value)
    if "cidr" in mods:
        net = ipaddress.ip_network(v, strict=False)
        return "whole", str(net.network_address + 1 if net.num_addresses > 1 else net.network_address)
    if "re" in mods:
        s = sample_regex(v, r)
        start, end = v.startswith("^"), v.rstrip().endswith("$") and not v.endswith("\\$")
        return ("whole" if start and end else "prefix" if start else "suffix" if end else "middle"), s
    s = _unsigma(v, r)
    if "contains" in mods:
        return "middle", s
    if "startswith" in mods:
        return "prefix", s
    if "endswith" in mods:
        return "suffix", s
    return "whole", s


def build_value(constraints: list[tuple[list[str], object]], r: random.Random) -> str:
    """One field value meant to satisfy every (modifiers, expected) constraint; the evaluator checks the result."""
    wholes, prefix, suffix, middles = [], [], [], []
    for mods, expected in constraints:
        values = expected if isinstance(expected, list) else [expected]
        chosen = values if "all" in mods else [r.choice(values)]
        for v in chosen:
            kind, text = _piece(mods, v, r)
            {"whole": wholes, "prefix": prefix, "suffix": suffix, "middle": middles}[kind].append(text)
    if wholes:
        return wholes[0]
    return " ".join(p for p in [*prefix, *middles, *suffix] if p) or NEUTRAL


# --------------------------------------------------------------------------- rule structure

def selections(rule: dict) -> dict:
    return {k: v for k, v in rule["detection"].items() if k not in ("condition", "timeframe")}


def condition_value(rule: dict, assignment: dict[str, bool]) -> bool:
    """The rule's condition evaluated on selection truth values, using the repository's own evaluator."""
    stub = {"detection": {**{n: {SELECTION_FIELD + n: "1"} for n in selections(rule)},
                          "condition": rule["detection"]["condition"]}}
    return sigma_eval.evaluate(stub, {SELECTION_FIELD + n: "1" for n, on in assignment.items() if on})


def _alternatives(sel) -> list[dict]:
    if isinstance(sel, list) and all(isinstance(x, dict) for x in sel):
        return sel
    if isinstance(sel, dict):
        return [sel]
    raise sigma_eval.SigmaError("keyword-list selections are not generated")


def _fields(sel) -> set[str]:
    return {k.split("|")[0] for alt in _alternatives(sel) for k in alt}


def realize(rule: dict, assignment: dict[str, bool], r: random.Random) -> dict | None:
    """An event whose per-selection results equal `assignment`, or None if none was found in ATTEMPTS tries."""
    sels = selections(rule)
    for _ in range(ATTEMPTS):
        constraints: dict[str, list] = {}
        for name, on in assignment.items():
            if on:
                for key, expected in r.choice(_alternatives(sels[name])).items():
                    field, *mods = key.split("|")
                    constraints.setdefault(field, []).append((mods, expected))
        event = {f: build_value(c, r) for f, c in constraints.items()}
        for name, on in assignment.items():
            if not on:
                for f in sorted(_fields(sels[name]) - set(event)):
                    cidr = any("|cidr" in k and k.startswith(f + "|") for alt in _alternatives(sels[name]) for k in alt)
                    event[f] = NEUTRAL_IP if cidr else NEUTRAL
        got = {n: sigma_eval._match_selection(event, s) for n, s in sels.items()}
        if got == assignment:
            return dict(sorted(event.items()))
    return None


def generate(rule: dict, r: random.Random) -> dict:
    """Positive and boundary-negative events for one rule document."""
    names = list(selections(rule))
    assignments = [dict(zip(names, bits, strict=True)) for bits in itertools.product([False, True], repeat=len(names))]
    truth = {tuple(a.values()): condition_value(rule, a) for a in assignments}
    # fewest selections first: the simplest event that should fire, then richer ones
    positive_sets = sorted((a for a in assignments if truth[tuple(a.values())]), key=lambda a: (sum(a.values()), list(a.values())))
    positives, realised_pos, unrealisable = [], [], 0
    for a in positive_sets:
        if len(positives) >= MAX_POSITIVES:
            break
        ev = realize(rule, a, r)
        if ev is None:
            unrealisable += 1
            continue
        positives.append({"selections": sorted(n for n, on in a.items() if on), "event": ev})
        realised_pos.append(a)
    negatives, seen = [], set()
    for a in realised_pos:
        for n in names:
            b = {**a, n: not a[n]}
            key = tuple(b.values())
            if truth[key] or key in seen or len(negatives) >= MAX_NEGATIVES:
                continue
            seen.add(key)
            ev = realize(rule, b, r)
            if ev is not None:
                negatives.append({"selections": sorted(m for m, on in b.items() if on), "flipped": n, "event": ev})
    reachable = {n for p in positives for n in p["selections"]}
    # a filter (or any selection) that only ever appears negated is reachable when flipping it suppresses a positive
    reachable |= {neg["flipped"] for neg in negatives}
    return {"positives": positives, "negatives": negatives, "unrealisable_positive_sets": unrealisable,
            "unreachable_selections": sorted(set(names) - reachable)}


# --------------------------------------------------------------------------- replay

def tested_rules() -> list[tuple[str, str, int]]:
    """(detection id, rule file, document) for every rule with fixtures."""
    out = []
    for p in sorted(sigma_eval.FIXTURES.glob("*.json")):
        fx = json.loads(p.read_text(encoding="utf-8"))
        m = re.match(r"det-ai-(\d{3}|prov-\d{8}-\d{2})", fx["rule"])
        if m:
            out.append((f"DET-AI-{m.group(1).upper()}", fx["rule"], fx.get("document", 0)))
    return out


def source_key(logsource: dict) -> str:
    """The log source a rule reads, as category (or product/service when the rule names no category)."""
    return logsource.get("category") or "/".join(str(logsource.get(k, "")) for k in ("product", "service"))


def background_events(seed: int, count: int) -> list[tuple[str, str, dict]]:
    """(source, log source, event) triples of ordinary activity: replay_eval's benign mix plus every documented
    false positive in tests/sigma/. A rule only replays the background of its own log source."""
    import replay_eval

    out = [(f"replay_eval:{e['_scenario']}", "file_event" if "TargetFilename" in e else "process_creation",
            {k: v for k, v in e.items() if not k.startswith("_")})
           for e in replay_eval.synthetic_corpus(seed, count) if e.get("_label") != "malicious"]
    for p in sorted(sigma_eval.FIXTURES.glob("*.json")):
        fx = json.loads(p.read_text(encoding="utf-8"))
        key = source_key(sigma_eval.load_rule(sigma_eval.RULES / fx["rule"], fx.get("document", 0)).get("logsource", {}))
        for i, ev in enumerate(fx.get("negative", [])):
            out.append((f"fixture-negative:{p.stem}[{i}]", key, ev))
    return out


def run(seed: int = SEED, background: int = BACKGROUND) -> dict:
    r = random.Random(seed)
    bg = background_events(seed, background)
    rules = tested_rules()
    generated = {}
    for det, name, doc in rules:
        rule = sigma_eval.load_rule(sigma_eval.RULES / name, doc)
        generated[det] = (name, doc, rule, generate(rule, r))
    results = {}
    for det, (name, doc, rule, gen) in generated.items():
        pos_ok = [sigma_eval.evaluate(rule, p["event"]) for p in gen["positives"]]
        neg_hit = [sigma_eval.evaluate(rule, n["event"]) for n in gen["negatives"]]
        key = source_key(rule.get("logsource", {}))
        mine = [(src, ev) for src, k, ev in bg if k == key and not src.startswith(f"fixture-negative:{Path(name).stem}[")]
        bg_hits = Counter(src.split("[")[0] for src, ev in mine if sigma_eval.evaluate(rule, ev))
        overlap = sorted(other for other, (_, _, orule, g) in generated.items() if other != det
                         and source_key(orule.get("logsource", {})) == key
                         and any(sigma_eval.evaluate(rule, p["event"]) for p in g["positives"]))
        building_block = str(rule.get("level", "")).lower() == "informational"
        logic = []
        if not gen["positives"]:
            logic.append("no satisfiable positive event")
        if not gen["negatives"]:
            logic.append("no boundary negative event")
        if not all(pos_ok):
            logic.append("a generated positive did not fire")
        if any(neg_hit):
            logic.append("a generated negative fired")
        if gen["unreachable_selections"]:
            logic.append("selection(s) never reachable: " + ", ".join(gen["unreachable_selections"]))
        reasons = list(logic)
        if not mine:
            reasons.append(f"no benign background for log source {key!r}")
        if bg_hits and not building_block:
            reasons.append("fires on benign background: " + ", ".join(sorted(bg_hits)))
        results[det] = {
            "rule": name, "document": doc,
            "logsource": rule.get("logsource", {}),
            "fields": sorted({f for s in selections(rule).values() for f in _fields(s)}),
            "positives": len(gen["positives"]), "positives_fired": sum(pos_ok),
            "negatives": len(gen["negatives"]), "negatives_fired": sum(neg_hit),
            "unrealisable_positive_sets": gen["unrealisable_positive_sets"],
            "unreachable_selections": gen["unreachable_selections"],
            "building_block": building_block,
            "background_events": len(mine),
            "background_false_positives": sum(bg_hits.values()),
            "background_fp_sources": dict(sorted(bg_hits.items())),
            "fires_on_positives_of": overlap,
            "logic_ok": not logic,
            "result": "pass" if not reasons else "fail",
            "reasons": reasons,
            "events": {"positive": gen["positives"], "negative": gen["negatives"]},
        }
    return {
        "kind": "synthetic",
        "generator": "scripts/synthetic_replay.py",
        "seed": seed,
        "maturity_note": MATURITY_NOTE,
        "background": {"events": len(bg), "replay_eval_benign": sum(1 for s, _, _ in bg if s.startswith("replay_eval:")),
                       "fixture_negatives": sum(1 for s, _, _ in bg if s.startswith("fixture-negative:"))},
        "summary": {"rules": len(results), "pass": sum(v["result"] == "pass" for v in results.values()),
                    "fail": sorted(d for d, v in results.items() if v["result"] != "pass"),
                    "logic_failures": sorted(d for d, v in results.items() if not v["logic_ok"])},
        "detections": results,
    }


def evidence_fields(result: dict) -> dict[str, dict]:
    """Detection id -> the replay fields stored on the record (the level is never touched here)."""
    out = {}
    rel = str(OUT.relative_to(ROOT))
    for det, v in result["detections"].items():
        out[det] = {"replay_validated": v["result"] == "pass",
                    "replay_evidence": {"kind": "synthetic", "path": rel, "seed": result["seed"],
                                        "positives": v["positives"], "negatives": v["negatives"],
                                        "background_events": v["background_events"],
                                        "background_false_positives": v["background_false_positives"],
                                        "result": v["result"]}}
    return out


def with_evidence(dets: list[dict], fields: dict[str, dict]) -> list[dict]:
    out = []
    for d in dets:
        rec = {k: v for k, v in d.items() if k not in ("replay_validated", "replay_evidence")}
        rec.update(fields.get(d["id"], {}))
        out.append(rec)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    result = run()
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    dets = load_data("detections")
    derived = with_evidence(dets, evidence_fields(result))
    s = result["summary"]
    if a.check:
        errs = []
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            errs.append(f"{OUT.relative_to(ROOT)} is stale")
        if json.dumps(derived) != json.dumps(dets):
            errs.append("replay_validated/replay_evidence in data/detections.json are stale")
        if s["logic_failures"]:
            errs.append(f"rule logic fails its synthetic replay for {', '.join(s['logic_failures'])}")
        for e in errs:
            print(f"synthetic_replay: {e}: run python3 scripts/synthetic_replay.py")
        return 1 if errs else 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    if json.dumps(derived) != json.dumps(dets):
        write_json(DATA / "detections.json", derived)
    print(f"synthetic_replay: {s['pass']}/{s['rules']} rules pass; failing: {', '.join(s['fail']) or 'none'}")
    for det in s["fail"]:
        v = result["detections"][det]
        print(f"  {det}: {'; '.join(v['reasons'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
