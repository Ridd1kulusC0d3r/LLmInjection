#!/usr/bin/env python3
"""Assemble the static Explorer into a directory (stdlib only): the same files the Pages workflow publishes.

    python scripts/build_site.py                 # build into _site/
    python scripts/build_site.py --out /tmp/x    # build elsewhere, for a local preview

It runs the generators that feed the Explorer (graph, snapshot and diff, static API, Navigator layers, coverage
model) and then copies site/ and their outputs side by side, so a local preview matches what GitHub serves.
Preview with:  python -m http.server --directory _site
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(*args: str) -> None:
    subprocess.run([PY, *args], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)


REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/"
KIND_BY_DIR = {"dossiers": "dossier", "intel": "intel", "trends": "trends", "templates": "template", "intake": "intake",
               "flash": "flash", "weekly": "weekly", "quarterly": "quarterly"}


def report_index(platform: dict) -> list[dict]:
    """Every Markdown report under reports/, newest first, plus the report the platform generates on each build."""
    rows = [platform]
    for path in sorted((ROOT / "reports").rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if path.name == "README.md" and path.parent.name == "reports":
            continue
        text = path.read_text(encoding="utf-8")
        title = re.search(r'^title:\s*"?(.+?)"?\s*$', text, re.M) or re.search(r"^#\s+(.+)$", text, re.M)
        kind = KIND_BY_DIR.get(path.parent.name, "landscape" if re.fullmatch(r"\d{4}-\d{2}(-diff)?", path.stem) else "report")
        date = re.search(r"\b(20\d\d-\d\d(?:-\d\d)?)\b", path.stem + " " + text[:600])
        pdf = re.search(r"^pdf:\s*(\S+)\s*$", text[:600], re.M)
        if pdf and (ROOT / pdf.group(1)).exists():
            extra = {"pdf": pdf.group(1)}
        else:
            extra = {}
        rows.append({**extra, "path": rel, "title": title.group(1) if title else path.stem, "kind": kind,
                     "date": date.group(1) if date else "", "github": REPO + rel})
    authored = sorted(rows[1:], key=lambda r: r["date"], reverse=True)
    return [rows[0], *[r for r in authored if r["kind"] != "template"], *[r for r in authored if r["kind"] == "template"]]


def build(out: Path) -> None:
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    run("scripts/build_graph.py")
    snapshots = sorted((ROOT / "data" / "snapshots").glob("*.json"))
    run("scripts/build_snapshot.py", "--output", "dist/current-snapshot.json")
    run("scripts/diff_intelligence.py", "--baseline", str(snapshots[-1]), "--current", "dist/current-snapshot.json",
        "--output", "dist/intelligence-diff.json", "--markdown", "dist/intelligence-diff.md")
    run("scripts/build_api.py")
    run("scripts/build_navigator.py")
    run("scripts/coverage_model.py")
    period = json.loads((dist / "current-snapshot.json").read_text(encoding="utf-8")).get("generated_at", "")[:7] or "current"
    run("scripts/generate_landscape_report.py", "--snapshot", "dist/current-snapshot.json", "--diff", "dist/intelligence-diff.json",
        "--output", "dist/platform-report.md", "--period", period)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "site", out)
    for src, name in [
        ("dist/graph.json", "graph.json"), ("dist/graph.graphml", "graph.graphml"),
        ("dist/llminjection-stix.json", "llminjection-stix.json"), ("data/threat-landscape-2026.json", "landscape.json"),
        ("data/ecosystem.json", "ecosystem.json"), ("dist/coverage.json", "coverage.json"),
        ("dist/current-snapshot.json", "current-snapshot.json"), ("dist/intelligence-diff.json", "intelligence-diff.json"),
        ("dist/intelligence-diff.md", "intelligence-diff.md"), ("data/exposure/offensive-agency.json", "exposure.json"), ("data/related-projects.json", "related.json"),
    ]:
        shutil.copy(ROOT / src, out / name)
    # The masthead date shows when the datasets last changed, not only when the curated landscape was written.
    land = json.loads((out / "landscape.json").read_text(encoding="utf-8"))
    dates = [s.get("last_verified", "") for s in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))]
    dates += [i.get("reported", "") for i in json.loads((ROOT / "data" / "incidents.json").read_text(encoding="utf-8"))]
    land.setdefault("meta", {})["data_updated"] = max(d for d in dates if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d or ""))
    (out / "landscape.json").write_text(json.dumps(land, ensure_ascii=False), encoding="utf-8")
    run("scripts/build_intel_hub.py", "--json", str(out / "hub.json"))
    run("scripts/build_trends.py", "--json", str(out / "trends.json"))
    run("scripts/build_news.py", "--json", str(out / "news.json"))
    run("scripts/build_case_coverage.py", "--json", str(out / "case-coverage.json"))
    run("scripts/build_detection_matrix.py", "--json", str(out / "detection-matrix.json"))
    run("scripts/build_integrations.py", "--json", str(out / "integrations.json"))
    run("scripts/build_exposure_brief.py", "--json", str(out / "exposure-brief.json"))
    run("scripts/build_source_panel.py", "--json", str(out / "sources-panel.json"), "--unverified", str(out / "unverified-sources.json"))
    shutil.copytree(ROOT / "exports" / "misp-feed", out / "misp-feed")
    shutil.copytree(dist / "api", out / "api")
    shutil.copytree(ROOT / "reports", out / "reports")
    shutil.copytree(ROOT / "assets" / "reports", out / "assets" / "reports")
    shutil.copytree(ROOT / "assets" / "brand", out / "assets" / "brand")
    shutil.copytree(ROOT / "assets" / "tcem", out / "assets" / "tcem")
    shutil.copy(dist / "platform-report.md", out / "reports" / "platform-report.md")
    platform = {"path": "reports/platform-report.md", "title": "Platform report", "kind": "platform", "date": period,
                "github": REPO + "scripts/generate_landscape_report.py"}
    sys.path.insert(0, str(ROOT / "scripts"))
    from coverage_model import rule_files  # noqa: PLC0415
    rules = {p.relative_to(ROOT).as_posix(): None for p in (ROOT / "detections").glob("*/*") if p.is_file()}
    by_det: dict[str, list[str]] = {}
    for rel in rules:
        det = "-".join(Path(rel).name.split("-")[:3]).upper()
        if det.startswith("DET-"):
            by_det.setdefault(det, []).append(rel)
    assert set(by_det) >= set(rule_files())
    vault = json.loads((ROOT / "references" / "crosswalks" / "payload-vault.json").read_text(encoding="utf-8"))
    (out / "payload-vault.json").write_text(json.dumps({k: vault[k] for k in ("meta", "summary", "categories")}, ensure_ascii=False),
                                            encoding="utf-8")
    external = json.loads((ROOT / "references" / "crosswalks" / "artex-detections.json").read_text(encoding="utf-8"))["detection_links"]
    from build_report_pages import build as build_pages  # noqa: PLC0415
    pages = {r["path"]: r["page"] for r in build_pages(out / "relatorios")}
    index = [{**r, "page": pages[r["path"]]} if r["path"] in pages else r for r in report_index(platform)]
    index = report_views(out, index)
    (out / "reports.json").write_text(json.dumps({"repo": REPO, "reports": index, "rule_files": by_det,
                                                  "external_rules": {k: {"publisher": "ThreatDefence", "urls": v} for k, v in external.items()}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copytree(dist / "navigator", out / "navigator")
    from build_feed import build as build_feed  # noqa: PLC0415
    build_feed(out, index)
    from source_radar import empty_state  # noqa: PLC0415
    from source_radar import publish as publish_radar
    radar_state = ROOT / "data" / "radar.json"
    publish_radar(out, json.loads(radar_state.read_text(encoding="utf-8")) if radar_state.exists() else empty_state())
    import radar_pipeline  # noqa: PLC0415  collector -> CTI evaluator -> explainer (static/radar-explained.html reads the same state)
    pipeline_state = ROOT / "data" / "radar-pipeline.json"
    radar_pipeline.publish(out, json.loads(pipeline_state.read_text(encoding="utf-8")) if pipeline_state.exists() else radar_pipeline.empty_state())
    from build_static_pages import build as build_static  # noqa: PLC0415
    build_static(out)
    from build_tool_dossiers import build as build_dossiers  # noqa: PLC0415
    build_dossiers(out)
    from build_explorer_data import write as write_explorer  # noqa: PLC0415
    write_explorer(out, json.loads((dist / "intelligence-diff.json").read_text(encoding="utf-8")), index)
    # graph.json is the heaviest file the Explorer loads; the site copy drops the indentation (same data).
    g = out / "graph.json"
    graph = json.loads(g.read_text(encoding="utf-8"))
    g.write_text(json.dumps(graph, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    boot, detail = site_graph(graph)
    (out / "graph-site.json").write_text(json.dumps(boot, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "graph-detail.json").write_text(json.dumps(detail, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    # published by the data pipeline when available; the Explorer shows an empty state for {"available": false}
    for name in ("quality.json", "predictions.json", "calibration.json"):
        src = ROOT / "data" / name
        (out / name).write_text(src.read_text(encoding="utf-8") if src.exists() else '{"available": false}', encoding="utf-8")
    # analytic registers (I&W, key assumptions, collection gaps) for site/cti-*.js; victimology and attribution history as is
    import cti_products  # noqa: PLC0415
    (out / "cti-views.json").write_text(json.dumps(cti_products.site_payload(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for name in ("victimology.json", "attribution-history.json"):
        doc = json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
        (out / name).write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    from build_entity_pages import build as build_entities  # noqa: PLC0415
    build_entities(out, index)
    radar_masthead(out)
    version_assets(out)


def radar_masthead(out: Path) -> None:
    """The masthead offers the source radar only when this build publishes leads (radar.json with items); otherwise the
    link stays in the page, hidden, and the radar page itself says it was not published in this build."""
    radar = json.loads((out / "radar.json").read_text(encoding="utf-8"))
    if radar.get("items"):
        page = out / "index.html"
        page.write_text(page.read_text(encoding="utf-8").replace(" data-radar-link hidden", " data-radar-link"), encoding="utf-8")


ASSET_REF = re.compile(r'(<(?:script|link)\b[^>]*?\s(?:src|href)=")([^"#?:]+\.(?:js|css))(")')


def build_id(out: Path) -> str:
    """A content hash of everything the build publishes: the same data and code give the same id, any change a new one."""
    h = hashlib.sha256()
    for f in sorted(p for p in out.rglob("*") if p.is_file()):
        h.update(f.relative_to(out).as_posix().encode())
        h.update(b"\0")
        h.update(f.read_bytes())
    return h.hexdigest()[:12]


def version_assets(out: Path) -> str:
    """One build per page view (QA F-01). GitHub Pages caches every file for ten minutes, so without this a returning
    visitor can mix this build's JavaScript with the last build's JSON. The build id goes into build.json, into the
    LLMI_BUILD constant of i18n.js (which adds ?v=<id> to every same-origin fetch and checks build.json on load) and as
    ?v=<id> onto every local script and stylesheet in every HTML page of the build."""
    bid = build_id(out)
    i18n = out / "i18n.js"
    js = i18n.read_text(encoding="utf-8")
    assert 'const LLMI_BUILD="dev";' in js, "i18n.js lost its build-id placeholder"
    i18n.write_text(js.replace('const LLMI_BUILD="dev";', f'const LLMI_BUILD="{bid}";', 1), encoding="utf-8")
    # every page, not only the root ones: the report pages under relatorios/ load ../style.css too
    for page in sorted(out.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        new = ASSET_REF.sub(lambda m: f"{m.group(1)}{m.group(2)}?v={bid}{m.group(3)}", html)
        if new != html:
            page.write_text(new, encoding="utf-8")
    (out / "build.json").write_text(json.dumps({"build": bid}), encoding="utf-8")
    return bid


def report_views(out: Path, index: list[dict]) -> list[dict]:
    """One structured fragment per report (reports-view/<n>.json) for the Explorer's Reports page, and the landing
    metadata on each index row: product type, the main report, version, cut-off, TLP, downloads and the BLUF excerpt."""
    import build_report_pages as brp  # noqa: PLC0415
    import report_structure as rs  # noqa: PLC0415

    vulns = json.loads((ROOT / "data" / "vulnerabilities.json").read_text(encoding="utf-8"))
    vdir = out / "reports-view"
    vdir.mkdir(exist_ok=True)
    rows = []
    for n, r in enumerate(index):
        src = out / r["path"]
        if not src.is_file():
            rows.append(r)
            continue
        v = brp.view(src, vulns, rel=r["path"], mode="spa", kind=r["kind"])
        name = f"reports-view/{n:03d}-{Path(r['path']).stem}.json"
        (out / name).write_text(json.dumps(v, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        bluf = rs.text(v["bluf"])
        rows.append({**r, "product": v["product"] if r["kind"] != "platform" else "platform", "view": name,
                     **{k: v[k] for k in ("code", "version", "tlp", "asof", "docx", "minutes") if v.get(k)},
                     "bluf": bluf[:320] + ("…" if len(bluf) > 320 else ""), "kj": len(v["kj"]), "sections": len(v["sections"]),
                     "appendices": len(v["appendices"])})
    intel = [r for r in rows if r.get("product") == "intel"]
    if intel:
        max(intel, key=lambda r: (r.get("asof") or r.get("date") or ""))["main"] = True
    return rows


# Fields the Explorer does not need until a record, a search or a page other than Home or the graph is opened. They go
# to graph-detail.json, fetched on demand (LAZY.gdetail in site/app.js) and merged back into node.data. Actor summaries
# stay in the boot file: Home lists them.
DETAIL_FIELDS = {"summary", "ai_role_evidence", "identifiers", "affected", "patched", "package", "telemetry", "hypothesis",
                 "attribution_basis", "sources", "external_mappings", "description", "url", "role", "last_verified",
                 "origin", "goal", "stimulus", "expected", "mode", "risk", "mappings", "use", "scope", "security_focus",
                 "deployment", "confidence_basis", "aliases", "publisher", "nexus_type", "release_date"}
BOOT_KEEP = {("actor", "summary"), ("source", "role")}  # the graph ranks the best source by role (primary before catalog)


def _b36(i: int) -> str:
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = ""
    while True:
        i, r = divmod(i, 36)
        out = digits[r] + out
        if not i:
            return out


def _auto_source_edges(nodes: list[dict], edges: list[dict]) -> list[dict]:
    """The sourced-by edges build_graph.py derives from each record's source_ids (same order, ids and fields);
    site/app.js rebuilds them the same way, so they are not shipped."""
    existing = {(e["source"], e["target"], e["relationship"]) for e in edges}
    out, n_edges = [], len(edges)
    for n in nodes:
        for sid in (n.get("data") or {}).get("source_ids", []):
            key = (n["id"], sid, "sourced-by")
            if key in existing:
                continue
            n_edges += 1
            out.append({"id": f"AUTO-SRC-{n_edges:04d}", "source": n["id"], "target": sid, "relationship": "sourced-by",
                        "confidence": (n.get("data") or {}).get("confidence", "high"), "evidence_sources": [sid]})
            existing.add(key)
    return out


def site_graph(graph: dict) -> tuple[dict, dict]:
    """The copy the Explorer boots from, and the detail it fetches later. See unpackGraph and mergeDetail in site/app.js.

    Boot file (graph-site.json): node.data keys are short base-36 codes into dkeys (most frequent first); id, type and
    name are left out of data when they repeat the node's own id, type and label; heavy text fields (DETAIL_FIELDS) go to
    the detail file. Edges are rows [id, source, target, relationship index, confidence index, evidence_status index or
    null, evidence_sources]; the sourced-by edges build_graph.py derives from source_ids are rebuilt in the browser.
    Detail file (graph-detail.json): {node id: {short key: value}} for the fields left out. graph.json stays complete
    for downloads. Unpacking the boot file and merging the detail gives back graph.json's nodes and edges exactly
    (tests/test_site_graph.py)."""
    counts: dict[str, int] = {}
    for n in graph["nodes"]:
        for k in n.get("data") or {}:
            counts[k] = counts.get(k, 0) + 1
    for k in ("id", "type", "name"):
        counts.setdefault(k, 0)
    dkeys = sorted(counts, key=lambda k: (-counts[k], k))
    code = {k: _b36(i) for i, k in enumerate(dkeys)}
    types = sorted({n["type"] for n in graph["nodes"]})
    nodes, detail = [], {}
    for n in graph["nodes"]:
        d, det = {}, {}
        src = n.get("data") or {}
        for k in ("id", "type", "name"):
            if k not in src:
                d[code[k]] = None  # absent in the source record: stays absent after unpacking
        for k, v in src.items():
            if k in ("id", "type", "name") and v == {"id": n["id"], "type": n["type"], "name": n["label"]}[k]:
                continue
            (det if k in DETAIL_FIELDS and (n["type"], k) not in BOOT_KEEP else d)[code[k]] = v
        nodes.append([n["id"], types.index(n["type"]), n["label"], d])
        if det:
            detail[n["id"]] = det
    auto = {e["id"] for e in _auto_source_edges(graph["nodes"], [e for e in graph["edges"] if not e["id"].startswith("AUTO-SRC-")])}
    explicit = [e for e in graph["edges"] if e["id"] not in auto]
    assert _auto_source_edges(graph["nodes"], explicit) == [e for e in graph["edges"] if e["id"] in auto], "sourced-by edges are not derivable"
    rels = sorted({e["relationship"] for e in explicit})
    confs = sorted({e["confidence"] for e in explicit})
    evs = sorted({e["evidence_status"] for e in explicit if e.get("evidence_status")})
    allowed = {"id", "source", "target", "relationship", "confidence", "evidence_status", "evidence_sources"}
    assert all(set(e) <= allowed and "evidence_sources" in e for e in explicit), "edge field the packing does not carry"
    rows = [[e["id"], e["source"], e["target"], rels.index(e["relationship"]), confs.index(e["confidence"]),
             evs.index(e["evidence_status"]) if e.get("evidence_status") else None, e["evidence_sources"]] for e in explicit]
    boot = {"meta": graph["meta"], "packed": 2, "dkeys": dkeys, "types": types, "rels": rels, "confs": confs, "evs": evs,
            "nodes": nodes, "edges": rows}
    return boot, {"packed": 2, "detail": detail}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="_site")
    args = ap.parse_args()
    out = Path(args.out)
    build(out if out.is_absolute() else ROOT / out)
    print(f"built {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
