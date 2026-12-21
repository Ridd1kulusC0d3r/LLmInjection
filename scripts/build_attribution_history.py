#!/usr/bin/env python3
"""Attribution history per actor: data/attribution-history.json (stdlib only, needs git history).

    python3 scripts/build_attribution_history.py          # write data/attribution-history.json and its doc block
    python3 scripts/build_attribution_history.py --check  # validate; on a full clone also fail if it is stale

Two origins:

* ``git``: every commit that touched data/actors.json, oldest first (topological order). Each version is compared with
  the previous one for the tracked fields (attribution_confidence, nexus_country, nexus, nexus_type, aliases). An actor
  that appears is recorded with ``from: null``; a field the schema gained is recorded the same way. The working tree is
  compared last, so the history always ends at what data/actors.json holds now (an uncommitted change has
  ``commit: null``).
* ``changelog``: paragraphs of docs/INTELLIGENCE-CHANGELOG.md that name an ``ACTOR-`` id together with an attribution
  term; field ``changelog``, ``from``/``to`` null, the paragraph as the reason and the commit that added the line.

On a shallow clone (CI uses fetch-depth 0, so this is a local case) --check only validates the file.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402

OUT = P.DATA / "attribution-history.json"
ACTORS = "data/actors.json"
CHANGELOG = "docs/INTELLIGENCE-CHANGELOG.md"
TRACKED = ("attribution_confidence", "nexus_country", "nexus", "nexus_type", "aliases")
ATTR_TERMS = re.compile(r"attribut|atribui|nexus|alias|labels are not merged|state-aligned|state-sponsored|country|país", re.I)
ACTOR_ID = re.compile(r"\bACTOR-[A-Z0-9][A-Z0-9-]*[A-Z0-9]\b")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=P.ROOT, check=True, capture_output=True, text=True).stdout


def shallow() -> bool:
    try:
        return git("rev-parse", "--is-shallow-repository").strip() == "true"
    except (subprocess.CalledProcessError, FileNotFoundError):
        return True


def _actors(text: str) -> dict[str, dict]:
    d = json.loads(text)
    rows = d if isinstance(d, list) else d.get("actors", [])
    return {a["id"]: a for a in rows if isinstance(a, dict) and a.get("id")}


def _norm(v):
    return sorted(v) if isinstance(v, list) else v


def from_git() -> list[dict]:
    log = git("log", "--reverse", "--topo-order", "--format=%H%x09%ad%x09%s", "--date=short", "--", ACTORS).splitlines()
    versions = [(sha, day, subj, _actors(git("show", f"{sha}:{ACTORS}"))) for sha, day, subj in (line.split("\t", 2) for line in log if line)]
    cur = _actors((P.ROOT / ACTORS).read_text(encoding="utf-8"))
    if not versions or versions[-1][3] != cur:
        today = P.load("predictions")["meta"]["as_of"] if P.load("predictions") else (versions[-1][1] if versions else "")
        versions.append((None, today, "alteração ainda sem commit", cur))
    out, prev = [], {}
    for sha, day, subj, acts in versions:
        for aid, a in acts.items():
            old = prev.get(aid)
            for f in TRACKED:
                if f not in a:
                    continue
                new_v = a.get(f)
                old_v = old.get(f) if old else None
                if old is not None and f in old and _norm(old_v) == _norm(new_v):
                    continue
                if old is None or f not in old:
                    if new_v in (None, "", []):
                        continue
                    why = ("registro criado" if old is None else "campo introduzido no esquema") + f": {subj}"
                    old_v = None
                else:
                    why = subj
                out.append({"actor": aid, "date": day, "field": f, "from": old_v, "to": new_v, "reason": why,
                            "basis": a.get("attribution_basis") if f != "aliases" else None, "source": ACTORS,
                            "commit": sha[:12] if sha else None, "origin": "git"})
        prev = acts
    return out


def _blame(lines: range) -> dict[int, str | None]:
    """Line number -> commit that added it (None when uncommitted)."""
    out: dict[int, str | None] = {}
    try:
        text = git("blame", "--line-porcelain", "-L", f"{lines.start},{lines.stop - 1}", "--", CHANGELOG)
    except subprocess.CalledProcessError:
        return {n: None for n in lines}
    n = lines.start
    for line in text.splitlines():
        m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", line)
        if m:
            sha = m.group(1)
            out[int(m.group(2))] = None if set(sha) == {"0"} else sha[:12]
            n += 1
    return out


def from_changelog(actor_ids: set[str]) -> list[dict]:
    lines = (P.ROOT / CHANGELOG).read_text(encoding="utf-8").splitlines()
    out, day, title, parent = [], None, "", []
    for i, line in enumerate(lines, 1):
        m = re.match(r"^## (\d{4}-\d{2}-\d{2})\s+[—-]+\s+(.*)$", line)
        if m:
            day, title, parent = m.group(1), m.group(2).strip(), []
            continue
        own = [a for a in dict.fromkeys(ACTOR_ID.findall(line)) if a in actor_ids]
        if re.match(r"^\S", line):
            parent = own  # a top-level bullet or paragraph; its sub-bullets inherit the actors it names
        if not day or not ATTR_TERMS.search(line):
            continue
        ids = own or (parent if re.match(r"^\s+[-*] ", line) else [])
        if not ids:
            continue
        sha = _blame(range(i, i + 1)).get(i)
        text = re.sub(r"\s+", " ", line.lstrip("-* ").strip())
        for aid in ids:
            out.append({"actor": aid, "date": day, "field": "changelog", "from": None, "to": None,
                        "reason": text if len(text) <= 600 else text[:597] + "…", "basis": None,
                        "source": f"{CHANGELOG}#{day}", "section": title, "commit": sha, "origin": "changelog"})
    return out


def build() -> dict:
    actors = _actors((P.ROOT / ACTORS).read_text(encoding="utf-8"))
    changes = from_git() + from_changelog(set(actors))
    changes.sort(key=lambda c: (c["actor"], c["date"], c["origin"] != "git"))
    n_actors = len({c["actor"] for c in changes})
    real = [c for c in changes if c["origin"] == "git" and c["from"] is not None]
    return {"meta": {"schema_version": "1.0", "as_of": max(c["date"] for c in changes) if changes else "", "tlp": "CLEAR",
                     "generated_by": "scripts/build_attribution_history.py",
                     "tracked_fields": list(TRACKED),
                     "method_pt": "Mudanças de atribuição por ator, lidas do histórico git de data/actors.json (cada commit comparado com o anterior "
                                  "nos campos de atribuição; from nulo quando o registro ou o campo nasce) e dos parágrafos de "
                                  "docs/INTELLIGENCE-CHANGELOG.md que citam o ator com um termo de atribuição. Nada é inferido.",
                     "method_en": "Attribution changes per actor from the git history of data/actors.json (each commit compared with the previous "
                                  "one on the attribution fields; from is null when the record or the field is born) and from changelog paragraphs that "
                                  "name the actor with an attribution term. Nothing is inferred.",
                     "counts": {"changes": len(changes), "actors": n_actors, "value_changes": len(real),
                                "changelog_entries": sum(c["origin"] == "changelog" for c in changes)}},
            "changes": changes}


def render(doc: dict) -> str:
    c = doc["meta"]["counts"]
    real = [x for x in doc["changes"] if x["origin"] == "git" and x["from"] is not None]
    log = [x for x in doc["changes"] if x["origin"] == "changelog"]
    L = [f"{c['changes']} entradas para {c['actors']} atores: {c['value_changes']} mudanças de valor, {c['changelog_entries']} notas do changelog; "
         "o resto é o primeiro valor de cada campo (registro criado ou campo introduzido).", "",
         "**Mudanças de valor.**", "", "| Ator | Data | Campo | De | Para | Motivo | Commit |", "| --- | --- | --- | --- | --- | --- | --- |"]
    fmt = lambda v: "—" if v in (None, "", []) else (", ".join(v) if isinstance(v, list) else str(v))  # noqa: E731
    L += [f"| `{x['actor']}` | {x['date']} | {x['field']} | {P.cell(fmt(x['from']))} | {P.cell(fmt(x['to']))} | {P.cell(x['reason'])} | {x['commit'] or '—'} |" for x in real] or ["| — | — | — | — | — | — | — |"]
    L += ["", "**Notas do changelog.**", "", "| Ator | Data | Nota | Commit |", "| --- | --- | --- | --- |"]
    L += [f"| `{x['actor']}` | {x['date']} | {P.cell(x['reason'][:240])}{'…' if len(x['reason']) > 240 else ''} | {x['commit'] or '—'} |" for x in log] or ["| — | — | — | — |"]
    return "\n".join(L) + "\n"


def _key(c: dict, with_commit: bool) -> str:
    k = {x: c.get(x) for x in ("actor", "field", "from", "to", "origin")}
    if with_commit:
        k["commit"] = c.get("commit")
    if c.get("origin") == "changelog":
        k["reason"] = c.get("reason")
    return json.dumps(k, sort_keys=True, ensure_ascii=False)


def stale(stored: dict, rebuilt: dict) -> list[str]:
    """Rebuilt entries missing from the file, and file entries git no longer produces. An entry written before its change
    was committed (commit null) still matches the same change once it has a commit."""
    have = {_key(c, True) for c in stored["changes"]}
    pending = {_key(c, False) for c in stored["changes"] if c.get("commit") is None}
    want = {_key(c, True) for c in rebuilt["changes"]}
    want_loose = {_key(c, False) for c in rebuilt["changes"]}
    out = [f"missing {json.loads(k)['actor']} {json.loads(k)['field']}" for k in want - have
           if json.loads(k).get("commit") is None or _key({**json.loads(k)}, False) not in pending]
    out += [f"no longer produced: {json.loads(k)['actor']} {json.loads(k)['field']}" for k in have - want
            if not (json.loads(k).get("commit") is None and _key(json.loads(k), False) in want_loose)]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    actors = _actors((P.ROOT / ACTORS).read_text(encoding="utf-8"))
    if a.check:
        doc = P.load("attribution-history")
        errs = P.validate_attribution(doc, actors) if doc else ["attribution-history.json missing"]
        if doc and not errs and not shallow():
            errs += [f"data/attribution-history.json is stale ({e}); run scripts/build_attribution_history.py" for e in stale(doc, build())[:10]]
        if doc and not P.write_or_check_block("attribution", render(doc), True):
            errs.append("docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md block cti:attribution is stale; run scripts/build_attribution_history.py")
        for e in errs:
            print("ERROR", e)
        if errs:
            return 1
        print(f"attribution-history: {doc['meta']['counts']} OK" + (" (shallow clone: not rebuilt)" if shallow() else ""))
        return 0
    doc = build()
    errs = P.validate_attribution(doc, actors)
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    OUT.write_text(P.dump(doc), encoding="utf-8")
    P.write_or_check_block("attribution", render(doc), False)
    print(f"attribution-history: {doc['meta']['counts']} OK; data and block written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
