#!/usr/bin/env python3
"""News items for the repository and the Explorer (stdlib only).

data/news.json holds short, dated news items about AI, LLM and agent threats that this repository recorded. Each
item cites registered sources (data/sources.json), links the records it touched (incidents, techniques,
candidates, detections, hunts...) and keeps a dated list of updates, so a story grows as correlated sources appear.

    python scripts/build_news.py                 # validate and write docs/NEWS.md
    python scripts/build_news.py --check         # validate and fail if docs/NEWS.md is stale (make check)
    python scripts/build_news.py --json out.json # the Explorer feed: sources resolved, newest activity first
    python scripts/build_news.py --suggest       # registered sources that share records with an item but are not cited
    python scripts/build_news.py --add-update NEWS-YYYYMMDD-NN --date 2026-12-22 --source SRC-... \\
        --note-en "..." --note-pt "..." [--related ID ...]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT, load_data, write_json  # noqa: E402

OUT = ROOT / "docs" / "NEWS.md"
NEWS_ID = re.compile(r"^NEWS-(\d{8})-\d{2}$")
DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
LANGS = ("en", "pt")
HUBS = ("LLMI-T", "TOOL-", "ACTOR-", "FW-", "CTRL-")
MAX_BACKING = 10
NO_REGION = "Impacto regional não demonstrado nas fontes consultadas."


def known_ids() -> set[str]:
    """Every id in data/*.json, at the top level or under the usual list keys."""
    ids: set[str] = set()

    def walk(o):
        if isinstance(o, list):
            for x in o:
                walk(x)
        elif isinstance(o, dict):
            if isinstance(o.get("id"), str):
                ids.add(o["id"])
            for k in ("items", "hunts", "diamonds", "pirs", "hypotheses"):
                if k in o:
                    walk(o[k])

    for path in sorted(DATA.glob("*.json")):
        if path.name != "news.json":
            walk(json.loads(path.read_text(encoding="utf-8")))
    return ids


def last_activity(item: dict) -> str:
    return max([item["date"], *[u["date"] for u in item.get("updates", [])]])


def validate(news: dict, sources: dict[str, dict], ids: set[str]) -> list[str]:
    errors: list[str] = []
    statuses = set(news.get("meta", {}).get("statuses", []))
    seen: set[str] = set()
    for item in news.get("items", []):
        nid = str(item.get("id", ""))
        where = nid or "<no id>"
        m = NEWS_ID.match(nid)
        if not m:
            errors.append(f"{where}: id must look like NEWS-YYYYMMDD-NN")
        elif m.group(1) != str(item.get("date", "")).replace("-", ""):
            errors.append(f"{where}: id date does not match date {item.get('date')}")
        if nid in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(nid)
        for key in ("date", "event_date"):
            if not DATE.match(str(item.get(key, ""))):
                errors.append(f"{where}: {key} must be YYYY-MM or YYYY-MM-DD")
        if item.get("status") not in statuses:
            errors.append(f"{where}: status {item.get('status')!r} not in meta.statuses")
        for key in ("title", "summary"):
            for lang in LANGS:
                if not str((item.get(key) or {}).get(lang, "")).strip():
                    errors.append(f"{where}: {key}.{lang} is empty")
        if not item.get("sources"):
            errors.append(f"{where}: cite at least one registered source")
        if not str(item.get("regional_note", "")).strip():
            errors.append(f"{where}: regional_note is required (use {NO_REGION!r} when there is no regional evidence)")
        cited = [*item.get("sources", []), *[s for u in item.get("updates", []) for s in u.get("sources", [])]]
        for sid in cited:
            if sid not in sources:
                errors.append(f"{where}: source {sid} is not in data/sources.json")
        linked = [*item.get("related", []), *[r for u in item.get("updates", []) for r in u.get("related", [])]]
        for rid in linked:
            if rid not in ids:
                errors.append(f"{where}: related id {rid} does not exist in data/")
        prev = ""  # updates may predate the item when it backfills earlier work, but stay in date order
        for u in item.get("updates", []):
            if not DATE.match(str(u.get("date", ""))):
                errors.append(f"{where}: update date {u.get('date')!r} is not a date")
            elif u["date"] < prev:
                errors.append(f"{where}: updates must be in date order")
            else:
                prev = u["date"]
            if not u.get("sources"):
                errors.append(f"{where}: update {u.get('date')} cites no source")
            for lang in LANGS:
                if not str((u.get("note") or {}).get(lang, "")).strip():
                    errors.append(f"{where}: update {u.get('date')} note.{lang} is empty")
    return errors


def ordered(news: dict) -> list[dict]:
    return sorted(news.get("items", []), key=lambda i: (last_activity(i), i["id"]), reverse=True)


def render_md(news: dict, sources: dict[str, dict]) -> str:
    def src(sid: str) -> str:
        s = sources[sid]
        return f"[{s['name']}]({s['url']}) ({s.get('publisher', '')}, grau {s.get('grade', '?')})"

    lines = [
        "# Notícias / News",
        "",
        "<!-- Generated by scripts/build_news.py from data/news.json. Do not edit by hand. -->",
        "",
        "Notícias curtas sobre ameaças a IA, LLMs e agentes que este repositório registrou. Cada item cita fontes "
        "registradas em `data/sources.json`, aponta os registros que mudou e guarda uma lista datada de atualizações "
        "conforme aparecem fontes correlacionadas. A versão navegável está na aba **Notícias** do Explorer.",
        "",
        "Short news on AI, LLM and agent threats recorded in this repository, newest activity first. English text "
        "follows the Portuguese in each item.",
        "",
    ]
    for item in ordered(news):
        lines += [
            f"## {item['date']} — {item['title']['pt']}",
            "",
            f"`{item['id']}` · status `{item['status']}` · evento {item['event_date']} · "
            f"última atualização {last_activity(item)}" + (f" · {', '.join(item['tags'])}" if item.get("tags") else ""),
            "",
            item["summary"]["pt"],
            "",
            f"*{item['title']['en']}.* {item['summary']['en']}",
            "",
            f"**Região:** {item['regional_note']}",
            "",
        ]
        if item.get("related"):
            lines += ["**Registros:** " + ", ".join(f"`{r}`" for r in item["related"]), ""]
        lines += ["**Fontes:**", ""] + [f"- {src(s)}" for s in item["sources"]] + [""]
        if item.get("updates"):
            lines += ["**Atualizações:**", ""]
            for u in item["updates"]:
                extra = f" Registros: {', '.join(f'`{r}`' for r in u['related'])}." if u.get("related") else ""
                lines.append(f"- **{u['date']}**: {u['note']['pt']}{extra} Fontes: " + "; ".join(src(s) for s in u["sources"]) + ".")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def feed(news: dict, sources: dict[str, dict]) -> dict:
    def src(sid: str) -> dict:
        s = sources[sid]
        return {"id": sid, "name": s["name"], "publisher": s.get("publisher", ""), "grade": s.get("grade", ""),
                "url": s["url"]}

    items = []
    for item in ordered(news):
        row = {k: v for k, v in item.items() if k not in ("sources", "updates")}
        row["last_activity"] = last_activity(item)
        row["sources"] = [src(s) for s in item["sources"]]
        row["updates"] = [{**u, "sources": [src(s) for s in u["sources"]]} for u in reversed(item.get("updates", []))]
        items.append(row)
    return {"meta": news.get("meta", {}), "items": items}


def suggest(news: dict, sources: dict[str, dict]) -> list[tuple[str, str, str]]:
    """Sources that already back a record an item links to, but that the item does not cite yet."""
    by_record: dict[str, set[str]] = {}
    for inc in load_data("incidents"):
        by_record.setdefault(inc["id"], set()).update(inc.get("source_ids", []))
    for rel in load_data("relationships"):
        for end in (rel["source"], rel["target"]):
            by_record.setdefault(end, set()).update(rel.get("evidence_sources", []))
    for cand in load_data("technique-candidates")["items"]:
        by_record.setdefault(cand["id"], set()).update(cand.get("evidence_sources", []))
    out = []
    for item in news.get("items", []):
        cited = {*item["sources"], *[s for u in item.get("updates", []) for s in u["sources"]]}
        linked = {*item.get("related", []), *[r for u in item.get("updates", []) for r in u.get("related", [])]}
        # techniques, tools and actors are hubs linked to almost everything; only specific records (incidents,
        # candidates, detections, vulnerabilities) backed by a handful of sources suggest a correlated one
        for rid in sorted(r for r in linked if not r.startswith(HUBS)):
            backing = by_record.get(rid, set())
            if len(backing) > MAX_BACKING:
                continue
            for sid in sorted(backing - cited):
                if sid in sources:
                    out.append((item["id"], rid, sid))
                    cited.add(sid)
    return out


def add_update(news: dict, nid: str, date: str, srcs: list[str], en: str, pt: str, related: list[str]) -> None:
    item = next((i for i in news["items"] if i["id"] == nid), None)
    if item is None:
        raise SystemExit(f"build_news: no item {nid}")
    item.setdefault("updates", []).append({"date": date, "note": {"en": en, "pt": pt}, "sources": srcs,
                                           "related": related})
    item["updates"].sort(key=lambda u: u["date"])


LAG_DAYS = 3


def lag_warning(news: dict) -> str:
    """A warning when recorded cases are newer than the newest news item by more than LAG_DAYS (never fails)."""
    from datetime import date

    def day(v: str) -> date | None:
        return date.fromisoformat(v) if isinstance(v, str) and len(v) == 10 else None

    newest = max((day(last_activity(i)) for i in news.get("items", [])), default=None, key=lambda d: d or date.min)
    recs = [day(r.get("reported", "")) for f in ("incidents", "campaigns") for r in load_data(f)]
    latest = max((d for d in recs if d), default=None)
    if newest and latest and (latest - newest).days > LAG_DAYS:
        return (f"build_news: WARNING newest news item is {newest}, but cases were reported up to {latest}; "
                "add news items for what changed (see docs/NEWS.md)")
    return ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--suggest", action="store_true")
    ap.add_argument("--add-update", metavar="NEWS_ID")
    ap.add_argument("--date")
    ap.add_argument("--source", action="append", default=[])
    ap.add_argument("--related", action="append", default=[])
    ap.add_argument("--note-en", default="")
    ap.add_argument("--note-pt", default="")
    args = ap.parse_args()

    news = load_data("news")
    sources = {s["id"]: s for s in load_data("sources")}
    if args.add_update:
        add_update(news, args.add_update, args.date or "", args.source, args.note_en, args.note_pt, args.related)
    errors = validate(news, sources, known_ids())
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1
    if args.add_update:
        write_json(DATA / "news.json", news)
    if args.suggest:
        rows = suggest(news, sources)
        for nid, rid, sid in rows:
            print(f"{nid}: {sid} backs {rid} but is not cited ({sources[sid]['name']})")
        print(f"build_news: {len(rows)} suggestion(s)")
        return 0
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(feed(news, sources), ensure_ascii=False), encoding="utf-8")
        return 0
    text = render_md(news, sources)
    if args.check:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != text:
            print("build_news: docs/NEWS.md is stale; run python3 scripts/build_news.py")
            return 1
        warn = lag_warning(news)
        if warn:
            print(warn)
        print(f"build_news: OK ({len(news['items'])} items)")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"build_news: wrote {OUT.relative_to(ROOT)} ({len(news['items'])} items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
