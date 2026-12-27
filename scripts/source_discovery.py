#!/usr/bin/env python3
"""Daily source discovery for agentic offensive tooling: who is writing about the frameworks we track, and do they have a feed?

Runs daily for 12:00 in Brasília (.github/workflows/source-discovery.yml), after the radar. It only proposes:
nothing here edits data/radar-feeds.json, and a proposed feed is turned on by an analyst in a separate change.

    candidates come from three places
      1. data/radar-pipeline.json → watch.source_candidates: hosts that wrote about a framework with a dossier
         (scripts/offensive_watch.py) and that the radar does not read;
      2. data/radar.json → discovered_sources whose examples name a watched framework;
      3. Hacker News (Algolia) stories naming the frameworks with reported or confirmed malicious use, and new GitHub
         repositories for agentic pentest topics (new tools are candidates for a dossier, not sources).
    for each candidate host, at most --max-hosts per run
      robots.txt is honoured (urllib.robotparser); the home page's <link rel="alternate"> is read first, then a few
      usual feed paths; a feed counts only when it parses (RSS 2.0, RSS 1.0, Atom) and has dated entries.

    python scripts/source_discovery.py                 # network; writes data/source-candidates.json and the report
    python scripts/source_discovery.py --offline       # no network: only steps 1 and 2, no feed probing
    python scripts/source_discovery.py --check         # validate data/source-candidates.json and its report

Stdlib only. A host an analyst marks "rejected" or "added" in data/source-candidates.json is never proposed again.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html.parser
import json
import sys
import time
import urllib.parse
import urllib.robotparser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import offensive_watch  # noqa: E402
import source_radar as sr  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "data" / "source-candidates.json"
REPORT = ROOT / "reports" / "radar" / "source-candidates.md"
FEED_PATHS = ("/feed/", "/rss.xml", "/feed.xml", "/atom.xml", "/index.xml", "/blog/feed/", "/blog/rss.xml", "/rss/")
STATUSES = {"proposed", "no-feed", "robots-disallowed", "unreachable", "pending", "rejected", "added"}
FINAL = {"rejected", "added"}
GITHUB_QUERIES = ("topic:ai-pentesting", "topic:autonomous-pentesting", "topic:pentest-agent", "\"pentest agent\" in:description",
                  "\"autonomous penetration testing\" in:description", "\"ai red team\" agent in:description")


def host_of(url: str) -> str:
    try:
        h = urllib.parse.urlsplit(url or "").netloc.lower().split("@")[-1].split(":")[0]
    except ValueError:
        return ""
    return h[4:] if h.startswith("www.") else h


class _AltLinks(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.feeds: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag != "link":
            return
        a = {k.lower(): (v or "") for k, v in attrs}
        if "alternate" in a.get("rel", "").lower() and a.get("type", "").lower() in {"application/rss+xml", "application/atom+xml", "application/rdf+xml"}:
            self.feeds.append(a.get("href", ""))


def feed_links(html_text: str, base: str) -> list[str]:
    p = _AltLinks()
    try:
        p.feed(html_text)
    except Exception:  # noqa: BLE001 - broken HTML yields no links, never a crash
        return []
    out = []
    for href in p.feeds:
        u = urllib.parse.urljoin(base, href)
        if u.startswith("https://") and host_of(u) and u not in out:
            out.append(u)
    return out


def check_feed(payload: bytes) -> dict | None:
    """Entries count and newest date when payload is a feed with dated entries; None otherwise."""
    try:
        entries = sr.parse_feed_xml(payload)
    except Exception:  # noqa: BLE001 - not XML or refused
        return None
    dates = sorted(d for d in (sr.parse_date(e.get("published")) for e in entries) if d)
    if not entries or not dates:
        return None
    return {"entries": len(entries), "newest": dates[-1][:10]}


def probe(host: str, fetch=sr.fetch, robots_fetch=None) -> dict:
    """Find a feed for host. fetch(url) -> bytes and robots_fetch(url) -> str are injectable for tests."""
    base = f"https://{host}/"
    rp = urllib.robotparser.RobotFileParser()
    try:
        text = robots_fetch(base + "robots.txt") if robots_fetch else fetch(base + "robots.txt", timeout=15).decode("utf-8", "replace")
        rp.parse(text.splitlines())
    except Exception:  # noqa: BLE001 - no robots.txt means no rule
        rp.parse([])
    if not rp.can_fetch(sr.USER_AGENT, base):
        return {"status": "robots-disallowed"}
    tried = []
    try:
        home = fetch(base, accept="text/html", timeout=20).decode("utf-8", "replace")
        urls = feed_links(home, base)
    except Exception:  # noqa: BLE001
        home, urls = None, []
    urls += [urllib.parse.urljoin(base, p) for p in FEED_PATHS if urllib.parse.urljoin(base, p) not in urls]
    for u in urls[:8]:
        if host_of(u) != host or not rp.can_fetch(sr.USER_AGENT, u):
            continue
        tried.append(u)
        try:
            ok = check_feed(fetch(u, accept="application/rss+xml, application/atom+xml, application/xml", timeout=20))
        except Exception:  # noqa: BLE001
            ok = None
        if ok:
            return {"status": "proposed", "feed_url": u, **ok}
    return {"status": "no-feed" if home is not None else "unreachable", "tried": tried[:4]}


def radar_read_hosts(cfg: dict, radar: dict) -> set[str]:
    hosts = {host_of(f.get("url", "")) for f in cfg["feeds"] if f.get("enabled") and f.get("kind") == "rss"}
    by_feed = {f["id"]: f for f in cfg["feeds"]}
    for it in radar.get("items", []):
        if any(by_feed.get(s.get("feed_id"), {}).get("kind") == "rss" for s in it.get("sources", [])):
            hosts.add(host_of(it.get("url", "")))
    return hosts - {""}


def gather(radar: dict, pipeline: dict, watch: list[dict], hn_hits: list[dict]) -> dict[str, dict]:
    """host -> candidate, from the pipeline watch, the radar's discovered sources and Hacker News stories."""
    out: dict[str, dict] = {}

    def add(h: str, via: str, frameworks: list[str], example: dict) -> None:
        if not h:
            return
        c = out.setdefault(h, {"host": h, "via": [], "frameworks": [], "mentions": 0, "example": example})
        c["mentions"] += 1
        c["via"] = sorted(set(c["via"]) | {via})
        c["frameworks"] = sorted(set(c["frameworks"]) | set(frameworks))
        if example.get("published", "") > c["example"].get("published", ""):
            c["example"] = example

    for c in (pipeline.get("watch") or {}).get("source_candidates", []):
        for _ in range(int(c.get("mentions", 1))):
            add(c["host"], "radar-watch", c.get("frameworks", []), c.get("example", {}))
    for d in radar.get("discovered_sources", []):
        text = " ".join(e.get("title", "") for e in d.get("examples", []))
        fw = offensive_watch.hits(text, watch)
        if fw and d.get("kind") == "site":
            ex = (d.get("examples") or [{}])[0]
            add(host_of(d.get("url", "")), "radar-discovered", fw, {"title": ex.get("title", ""), "url": ex.get("url", ""), "published": str(ex.get("published", ""))[:10]})
    for s in hn_hits:
        add(host_of(s.get("url", "")), "hacker-news", s.get("frameworks", []), {"title": s.get("title", ""), "url": s.get("url", ""), "published": s.get("published", "")})
    return out


def hn_search(watch: list[dict], since: dt.datetime, fetch_json=sr.fetch_json, limit: int = 20) -> list[dict]:
    """Stories naming the frameworks with reported or confirmed malicious use (most likely to draw new writers)."""
    hot = [w for w in watch if w.get("malicious_use_evidence") in {"confirmada", "relatada por fonte única"}][:limit]
    out = []
    for w in hot:
        q = urllib.parse.urlencode({"query": w["terms"][0], "tags": "story", "numericFilters": f"created_at_i>{int(since.timestamp())}", "hitsPerPage": 20})
        try:
            data = fetch_json(f"https://hn.algolia.com/api/v1/search_by_date?{q}")
        except Exception:  # noqa: BLE001 - one failed query is reported, not fatal
            continue
        for h in data.get("hits", []):
            url = h.get("url") or ""
            text = " ".join([h.get("title") or "", url])
            fw = offensive_watch.hits(text + " pentest", watch)  # the query term already gives the context
            if url.startswith("https://") and w["slug"] in fw:
                out.append({"title": h.get("title", ""), "url": url, "published": str(h.get("created_at", ""))[:10], "frameworks": [w["slug"]]})
        time.sleep(1)
    return out


def github_new_repos(since: dt.datetime, watch: list[dict], fetch_json=sr.fetch_json) -> list[dict]:
    known = {t.lower() for w in watch for t in w["terms"]}
    out, seen = [], set()
    for q in GITHUB_QUERIES:
        qs = urllib.parse.urlencode({"q": f"{q} created:>{since.date().isoformat()}", "sort": "stars", "order": "desc", "per_page": 20})
        try:
            data = fetch_json(f"https://api.github.com/search/repositories?{qs}")
        except Exception:  # noqa: BLE001
            continue
        for r in data.get("items", []):
            name = r.get("full_name", "")
            if not name or name in seen or r.get("name", "").lower() in known or int(r.get("stargazers_count", 0)) < 3:
                continue
            seen.add(name)
            out.append({"repo": name, "url": r.get("html_url", ""), "stars": int(r.get("stargazers_count", 0)), "created": str(r.get("created_at", ""))[:10],
                        "description": sr.clean_text(r.get("description") or "", 200), "query": q})
        time.sleep(2)
    return sorted(out, key=lambda r: -r["stars"])[:30]


def run(*, now: dt.datetime, offline: bool, max_hosts: int = 25, fetch=sr.fetch, fetch_json=sr.fetch_json, robots_fetch=None) -> dict:
    cfg = sr.load_json(ROOT / "data" / "radar-feeds.json")
    radar = sr.load_json(ROOT / "data" / "radar.json")
    pipeline = sr.load_json(ROOT / "data" / "radar-pipeline.json") if (ROOT / "data" / "radar-pipeline.json").exists() else {}
    prev = sr.load_json(STATE) if STATE.exists() else {"candidates": []}
    watch = offensive_watch.load_watch(ROOT)
    since = now - dt.timedelta(days=14)
    hn = [] if offline else hn_search(watch, since, fetch_json=fetch_json)
    repos = [] if offline else github_new_repos(since, watch, fetch_json=fetch_json)
    found = gather(radar, pipeline, watch, hn)
    read = radar_read_hosts(cfg, radar)
    skip = read | {"github.com", "news.ycombinator.com", "x.com", "twitter.com", "reddit.com", "youtube.com", "linkedin.com", "medium.com", "arxiv.org"}
    old = {c["host"]: c for c in prev.get("candidates", [])}
    cutoff = (now - dt.timedelta(days=30)).date().isoformat()
    reopened = set()
    for h, o in old.items():  # rows still open from earlier runs (or the manual sweep) are probed again for 30 days
        if o.get("status") not in FINAL and h not in found and o.get("last_seen", "") >= cutoff:
            reopened.add(h)
            found[h] = {"host": h, "via": o.get("via", []), "frameworks": o.get("frameworks", []), "mentions": int(o.get("mentions", 1)),
                        "example": o.get("example", {})}
    today = now.date().isoformat()
    rows = []
    probed = 0
    for h, c in sorted(found.items(), key=lambda kv: (-kv[1]["mentions"], kv[0])):
        if h in skip or h.replace(".", "").isdigit():
            continue
        o = old.get(h, {})
        if o.get("status") in FINAL:
            rows.append(o)
            continue
        row = {"host": h, "first_seen": o.get("first_seen", today), "last_seen": o.get("last_seen", today) if h in reopened else today,
               "mentions": c["mentions"], "via": c["via"], "frameworks": c["frameworks"], "example": c["example"], "status": o.get("status", "pending"),
               **{k: o[k] for k in ("feed_url", "entries", "newest", "note", "checked", "tried") if k in o}}
        if not offline and probed < max_hosts:
            probed += 1
            res = probe(h, fetch=fetch, robots_fetch=robots_fetch)
            row = {k: v for k, v in row.items() if k not in ("feed_url", "entries", "newest", "tried")}
            row.update(res)
            row["checked"] = today
        rows.append(row)
    for h, o in old.items():  # keep analyst decisions and recent rows that did not come up today
        if h not in {r["host"] for r in rows} and o.get("status") in FINAL:
            rows.append(o)
    rows.sort(key=lambda r: ({"proposed": 0, "pending": 1, "no-feed": 2, "unreachable": 3, "robots-disallowed": 4, "added": 5, "rejected": 6}[r["status"]],
                             -int(r.get("mentions", 0)), r["host"]))
    return {"meta": {"generated_at": sr.iso(now), "offline": offline, "watched_frameworks": len(watch), "probed": probed,
                     "policy": ("Descoberta automática de fontes sobre agentes ofensivos. Uma fonte proposta não entra no radar sozinha: "
                                "um analista lê, dá o grau (docs/SOURCE-GRADING.md) e liga o feed em data/radar-feeds.json numa mudança separada. "
                                "Marque status rejected ou added para a fonte não voltar.")},
            "candidates": rows, "new_repositories": (prev.get("new_repositories", []) if offline else repos)}


def md(state: dict) -> str:
    m = state["meta"]
    c = state["candidates"]
    out = ["# Fontes candidatas: agentes ofensivos", "",
           f"Gerado por `scripts/source_discovery.py` em {m['generated_at'][:16].replace('T', ' ')} UTC"
           + (" (sem rede: só o que o radar já trouxe)." if m.get("offline") else f"; {m['probed']} sites conferidos."), "",
           "> " + m["policy"], "",
           "## Com feed proposto", "", "| Fonte | Feed | Itens | Mais novo | Frameworks | Por onde |", "|---|---|---|---|---|---|"]
    for r in c:
        if r["status"] == "proposed":
            out.append(f"| [{r['host']}]({r['example'].get('url', '')}) | {r['feed_url']} | {r['entries']} | {r['newest']} | {', '.join(r['frameworks'][:4])} | {', '.join(r['via'])} |")
    out += ["", "## Sem feed ou ainda não conferidas", "", "| Fonte | Status | Frameworks | Menções | Exemplo |", "|---|---|---|---|---|"]
    for r in c:
        if r["status"] in {"pending", "no-feed", "unreachable", "robots-disallowed"}:
            ex = r.get("example") or {}
            out.append(f"| {r['host']} | `{r['status']}` | {', '.join(r['frameworks'][:4])} | {r['mentions']} | [{ex.get('title', '')[:70].replace('|', '/')}]({ex.get('url', '')}) |")
    repos = state.get("new_repositories") or []
    out += ["", "## Repositórios novos de pentest agêntico (candidatos a dossiê)", "", "| Repositório | ★ | Criado | Descrição |", "|---|---|---|---|"]
    for r in repos:
        out.append(f"| [{r['repo']}]({r['url']}) | {r['stars']} | {r['created']} | {r['description'].replace('|', '/')} |")
    done = [r for r in c if r["status"] in FINAL]
    if done:
        out += ["", "## Já decididas", ""] + [f"- {r['host']}: `{r['status']}`" for r in done]
    return "\n".join(out) + "\n"


def validate(state: dict) -> list[str]:
    errs = []
    hosts = [r.get("host") for r in state.get("candidates", [])]
    if len(hosts) != len(set(hosts)):
        errs.append("duplicate candidate hosts")
    for r in state.get("candidates", []):
        if r.get("status") not in STATUSES:
            errs.append(f"{r.get('host')}: bad status {r.get('status')}")
        if r.get("status") == "proposed" and not str(r.get("feed_url", "")).startswith("https://"):
            errs.append(f"{r.get('host')}: proposed without an https feed_url")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--max-hosts", type=int, default=25)
    ap.add_argument("--now")
    a = ap.parse_args()
    if a.check:
        if not STATE.exists():
            print("source discovery: no data/source-candidates.json yet")
            return 0
        st = sr.load_json(STATE)
        errs = validate(st)
        if not REPORT.exists() or REPORT.read_text(encoding="utf-8") != md(st):
            errs.append(f"{REPORT.relative_to(ROOT)} is stale; run python scripts/source_discovery.py --offline")
        for e in errs:
            print("source_discovery:", e, file=sys.stderr)
        print(f"source discovery: {len(st.get('candidates', []))} candidates, {len(errs)} problems")
        return 1 if errs else 0
    now = dt.datetime.fromisoformat(a.now.replace("Z", "+00:00")) if a.now else dt.datetime.now(dt.UTC)
    st = run(now=now, offline=a.offline, max_hosts=a.max_hosts)
    errs = validate(st)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 1
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(md(st), encoding="utf-8")
    n = sum(1 for r in st["candidates"] if r["status"] == "proposed")
    print(f"source discovery: {len(st['candidates'])} candidates, {n} with a proposed feed, {len(st.get('new_repositories', []))} new repositories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
