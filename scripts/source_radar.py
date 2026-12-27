#!/usr/bin/env python3
"""Source radar: collect fresh AI-threat leads from RSS/Atom feeds and public APIs, and spot sources not yet registered.

The radar widens the living-intelligence intake (scripts/intel_intake.py, which watches GitHub, CISA KEV and ATLAS)
with vendor and lab blogs, news, arXiv, OpenAlex, NVD, Hacker News and new GitHub repositories. Every item is a lead:
nothing here is promoted into incidents, campaigns, actors or vulnerabilities without human review.

What a run does:
  1. fetches each enabled feed in data/radar-feeds.json (stdlib only, bounded size and timeout);
  2. keeps only items about AI, LLMs or agents (feeds marked relevance_mode=all skip this gate);
  3. deduplicates by canonical URL, and merges the same story told by several outlets (corroboration);
  4. tags each item with the radar taxonomy and scores it (source grade, matched terms, identifiers, corroboration);
  5. lists hosts and repositories that items point to but data/sources.json and the registries do not know yet;
  6. writes data/radar.json (rolling window) and a Markdown report; --publish adds radar.json and radar.xml to the site.

    python scripts/source_radar.py                                  # live run, updates data/radar.json
    python scripts/source_radar.py --fixture tests/fixtures/radar/responses.json --state /tmp/radar.json
    python scripts/source_radar.py --publish _site --no-collect      # site build: radar.json + radar.xml only
    python scripts/source_radar.py --only RADAR-WIZ,RADAR-NVD --dry-run
"""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import functools
import gzip
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "data" / "radar-feeds.json"
DEFAULT_STATE = ROOT / "data" / "radar.json"
DEFAULT_REPORT = ROOT / "reports" / "intake" / "radar-latest.md"
SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
USER_AGENT = "LLMInjection-Source-Radar/1.0 (+https://github.com/Ridd1kulusC0d3r/LLmInjection)"
MAX_BYTES = 6 * 1024 * 1024
GRADE_POINTS = {"A": 30, "B": 22, "C": 14, "D": 8}
GRADE_ORDER = "ABCD"
PRIORITY_TAGS = {"prompt-injection", "agents-mcp", "ai-vulnerability", "threat-actor-misuse", "ai-supply-chain", "agentic-offensive"}
TOOLS_FILE = ROOT / "data" / "tools.json"
OFFENSIVE_TOOL_KINDS = {"agentic-offensive-framework", "offensive-mcp-harness", "ai-c2-platform", "code-audit-agent"}
# a tool name counts only next to one of these words, so names that are also common words (Shannon, Nebula, Strix) do not pull in unrelated news
OFFENSIVE_CONTEXT_RE = re.compile(r"\b(?:agents?|agentic|pentest\w*|penetration|llms?|red[- ]team\w*|offensive|autonomous|exploit\w*)\b", re.IGNORECASE)
AI_WORD_RE = re.compile(r"\bAI\b")
_WATCH: dict[str, list[dict]] = {}


def offensive_watch(cfg: dict) -> list[dict]:
    """Names from data/tool-dossiers (scripts/offensive_watch.py) when relevance.offensive_watch is set; else nothing."""
    if not cfg.get("relevance", {}).get("offensive_watch"):
        return []
    if "w" not in _WATCH:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import offensive_watch as ow  # noqa: PLC0415

        _WATCH["w"] = ow.load_watch(ROOT)
    return _WATCH["w"]


def watch_hits(cfg: dict, text: str) -> list[str]:
    w = offensive_watch(cfg)
    if not w:
        return []
    import offensive_watch as ow  # noqa: PLC0415

    return ow.hits(text, w)


IDENTIFIER_RE = re.compile(
    r"\b(?:CVE-\d{4}-\d{4,8}|GHSA-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{4}|MAL-\d{4}-\d+|AML\.T\d{4}(?:\.\d{3})?|LLM\d{2}:\d{4}|ASI\d{2}:\d{4})\b",
    re.IGNORECASE,
)
TAG_RE = re.compile(r"<[^>]+>")
HREF_RE = re.compile(r"""(?:href=["']|\b)(https?://[^\s"'<>)\]]+)""", re.IGNORECASE)
TRACKING_PARAMS = re.compile(r"^(utm_|fbclid$|gclid$|mc_cid$|mc_eid$|ref$|ref_src$|source$|campaign$)", re.IGNORECASE)
ATOM = "{http://www.w3.org/2005/Atom}"
RDF_ITEM = "{http://purl.org/rss/1.0/}item"
DC_DATE = "{http://purl.org/dc/elements/1.1/}date"


# ----------------------------------------------------------------------------- helpers

def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.UTC).replace(microsecond=0)


def iso(t: dt.datetime) -> str:
    return t.astimezone(dt.UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def clean_text(value: Any, limit: int = 500) -> str:
    """Plain text from feed HTML: tags dropped, entities decoded, whitespace collapsed."""
    if value is None:
        return ""
    text = html.unescape(TAG_RE.sub(" ", str(value)))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def parse_date(value: Any) -> str | None:
    """ISO-8601 UTC string from RFC 822, ISO 8601 or a bare date; None when unreadable."""
    if not value:
        return None
    s = str(value).strip()
    try:
        t = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError, IndexError):
        t = None
    if t is None:
        try:
            t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
            d = re.search(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{4})\b", s)
            if m:
                t = dt.datetime.fromisoformat(m.group(1))
            elif d:  # RFC 822 day without a time, as some government feeds publish ("Thu, 17 Dec 2026")
                t = dt.datetime.strptime(f"{d.group(1)} {d.group(2)} {d.group(3)}", "%d %b %Y")
            else:
                return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=dt.UTC)
    return iso(t)


def safe_url(url: Any) -> str | None:
    if not url:
        return None
    u = str(url).strip()
    if not re.match(r"^https?://[^\s/]+", u, re.IGNORECASE):
        return None
    try:
        host = urllib.parse.urlsplit(u).hostname
    except ValueError:  # defanged indicator such as https://evil[.]com/a, which urlsplit reads as a broken IPv6 host
        return None
    return u if host else None


def canonical_url(url: str) -> str:
    """Comparable form of a URL: lowercase host, no tracking parameters, fragment, www. or trailing slash; arXiv versions folded."""
    p = urllib.parse.urlsplit(url.strip())
    host = (p.hostname or "").lower().removeprefix("www.")
    path = re.sub(r"/+$", "", p.path) or "/"
    if host in {"arxiv.org", "export.arxiv.org"}:
        host = "arxiv.org"
        path = re.sub(r"^/(abs|pdf|html)/", "/abs/", path)
        path = re.sub(r"v\d+$", "", path.removesuffix(".pdf"))
    query = urllib.parse.urlencode(sorted((k, v) for k, v in urllib.parse.parse_qsl(p.query) if not TRACKING_PARAMS.match(k)))
    return f"https://{host}{path}" + (f"?{query}" if query else "")


def title_key(title: str) -> str:
    words = re.findall(r"[a-z0-9]+", title.lower())
    return " ".join(words) if len(words) >= 5 else ""


def item_id(curl: str) -> str:
    return "RDR-" + hashlib.sha256(curl.encode("utf-8")).hexdigest()[:14].upper()


def term_hits(text: str, terms: list[str]) -> list[str]:
    low = text.lower()
    hits = []
    for term in terms:
        t = term.lower().strip()
        if not t:
            continue
        if re.fullmatch(r"[a-z0-9]{1,4}", t):
            if re.search(rf"\b{re.escape(t)}\b", low):
                hits.append(term)
        elif t in low:
            hits.append(term)
    return sorted(set(hits), key=str.lower)


def extract_links(raw_html: Any, own_url: str, limit: int = 8) -> list[str]:
    """Outbound links cited in a feed item's HTML or text (the primary sources news items point to)."""
    own = (urllib.parse.urlsplit(own_url).hostname or "").lower().removeprefix("www.")
    out: list[str] = []
    for m in HREF_RE.finditer(html.unescape(str(raw_html or ""))):
        u = safe_url(m.group(1).rstrip(".,;:"))
        host = (urllib.parse.urlsplit(u).hostname or "").lower().removeprefix("www.") if u else ""
        if u and host and host != own and u not in out:
            out.append(u)
        if len(out) >= limit:
            break
    return out


def identifiers(text: str) -> list[str]:
    return sorted({m.group(0).upper() for m in IDENTIFIER_RE.finditer(text)})


# ----------------------------------------------------------------------------- network

def fetch(url: str, *, accept: str = "*/*", headers: dict | None = None, timeout: int = 30) -> bytes:
    h = {"User-Agent": USER_AGENT, "Accept": accept, "Accept-Encoding": "gzip"}
    token = os.getenv("GITHUB_TOKEN")
    if token and urllib.parse.urlsplit(url).hostname == "api.github.com":
        h["Authorization"] = f"Bearer {token}"
        h["X-GitHub-Api-Version"] = "2022-11-28"
    h.update(headers or {})
    last: Exception | None = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (allow-listed http(s) URLs only)
                body = resp.read(MAX_BYTES + 1)
                if len(body) > MAX_BYTES:
                    raise ValueError(f"response larger than {MAX_BYTES} bytes")
                if resp.headers.get("Content-Encoding") == "gzip" or body[:2] == b"\x1f\x8b":
                    body = gzip.decompress(body)
                return body
        except Exception as exc:  # retried once, then reported in feed health
            last = exc
            if attempt == 0:
                time.sleep(2)
    raise last  # type: ignore[misc]


def fetch_json(url: str, headers: dict | None = None) -> Any:
    return json.loads(fetch(url, accept="application/json", headers=headers).decode("utf-8", errors="replace"))


# ----------------------------------------------------------------------------- adapters (payload -> raw entries)

def parse_feed_xml(payload: bytes | str) -> list[dict]:
    """RSS 2.0, RSS 1.0 (RDF) and Atom entries as {title, url, published, summary}. Refuses DTD entities."""
    data = payload.encode("utf-8") if isinstance(payload, str) else payload
    if b"<!ENTITY" in data[:4096].upper():
        raise ValueError("feed declares XML entities; refused")
    root = ET.fromstring(data)
    out: list[dict] = []
    if root.tag == f"{ATOM}feed":
        for e in root.findall(f"{ATOM}entry"):
            link = None
            for ln in e.findall(f"{ATOM}link"):
                if ln.get("rel", "alternate") == "alternate" and ln.get("href"):
                    link = ln.get("href")
                    break
            out.append({"title": e.findtext(f"{ATOM}title") or "", "url": link,
                        "published": e.findtext(f"{ATOM}published") or e.findtext(f"{ATOM}updated"),
                        "summary": e.findtext(f"{ATOM}summary") or e.findtext(f"{ATOM}content") or "",
                        "authors": [a.findtext(f"{ATOM}name") or "" for a in e.findall(f"{ATOM}author")]})
        return out
    items = root.findall("./channel/item") or root.findall(RDF_ITEM) or root.findall(".//item")
    for it in items:
        def txt(tag: str, node=it) -> str:
            return node.findtext(tag) or node.findtext("{http://purl.org/rss/1.0/}" + tag) or ""
        link = txt("link").strip() or (it.findtext("guid") or "").strip()
        out.append({"title": txt("title"), "url": link, "published": it.findtext("pubDate") or it.findtext(DC_DATE),
                    "summary": txt("description") or it.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or "",
                    "categories": [c.text or "" for c in it.findall("category")]})
    return out


def openalex_abstract(inv: dict | None, words: int = 70) -> str:
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos[:words])


def entries_openalex(payload: dict) -> list[dict]:
    out = []
    for w in (payload or {}).get("results", []):
        url = w.get("doi") or (w.get("primary_location") or {}).get("landing_page_url") or w.get("id")
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        out.append({"title": w.get("display_name") or w.get("title") or "", "url": url, "published": w.get("publication_date"),
                    "summary": openalex_abstract(w.get("abstract_inverted_index")), "extra": venue})
    return out


def entries_nvd(payload: dict) -> list[dict]:
    out = []
    for v in (payload or {}).get("vulnerabilities", []):
        c = v.get("cve") or {}
        desc = next((d.get("value", "") for d in c.get("descriptions", []) if d.get("lang") == "en"), "")
        cid = c.get("id") or ""
        out.append({"title": f"{cid}: {desc[:140]}", "url": f"https://nvd.nist.gov/vuln/detail/{cid}", "published": c.get("published"),
                    "summary": desc, "extra": cid})
    return out


def entries_hn(payload: dict) -> list[dict]:
    out = []
    for h in (payload or {}).get("hits", []):
        hn = f"https://news.ycombinator.com/item?id={h.get('objectID')}"
        out.append({"title": h.get("title") or "", "url": h.get("url") or hn, "published": h.get("created_at"),
                    "summary": clean_text(h.get("story_text") or "") or f"{h.get('points', 0)} pontos e {h.get('num_comments', 0)} comentários no Hacker News.",
                    "discussion": hn})
    return out


def entries_github_repos(payload: dict, min_stars: int = 0) -> list[dict]:
    out = []
    for r in (payload or {}).get("items", []):
        if int(r.get("stargazers_count") or 0) < min_stars or r.get("fork") or r.get("archived"):
            continue
        out.append({"title": f"{r.get('full_name')}: {r.get('description') or 'sem descrição'}", "url": r.get("html_url"),
                    "published": r.get("created_at"),
                    "summary": f"Repositório novo com {r.get('stargazers_count', 0)} estrelas; tópicos: {', '.join(r.get('topics') or []) or 'nenhum'}.",
                    "extra": " ".join(r.get("topics") or []), "stars": r.get("stargazers_count", 0)})
    return out


def entries_research_queue(feed: dict, payload: dict, now: dt.datetime) -> list[dict]:
    """Candidates that scripts/intel_intake.py already collected (CISA KEV, GitHub advisories), read from the committed
    data/research-queue.json, so the radar does not fetch those sources a second time. Rejected and duplicate
    candidates are skipped; KEV rows point to the CVE's NVD page so they merge with the NVD feed's item."""
    wanted = set(feed.get("queue_feeds") or [])
    since = (now - dt.timedelta(days=int(feed.get("lookback_days", 30)))).date().isoformat()
    out = []
    for it in (payload or {}).get("items", []):
        if wanted and it.get("source_feed_id") not in wanted:
            continue
        if it.get("status") in {"rejected", "duplicate"}:
            continue
        published = str(it.get("published") or it.get("observed_at") or "")
        if published[:10] < since:
            continue
        ids = it.get("identifiers") or identifiers(" ".join([it.get("title", ""), it.get("summary", "")]))
        url = it.get("url")
        cve = next((i for i in ids if i.upper().startswith("CVE-")), None)
        if it.get("kind") == "known-exploited-vulnerability" and cve:
            url = f"https://nvd.nist.gov/vuln/detail/{cve.upper()}"
            title = f"CISA KEV: {cve.upper()}: {it.get('title', '')}"
        else:
            title = it.get("title", "")
        out.append({"title": title, "url": url, "published": published, "summary": it.get("summary", ""),
                    "extra": " ".join(ids + list(it.get("matched_terms") or []))})
    return out


def entries_camara(feed: dict, payload: dict, now: dt.datetime) -> list[dict]:
    """Steps (tramitações) of one bill in the Câmara dos Deputados open-data API, newest first, within lookback_days."""
    since = (now - dt.timedelta(days=int(feed.get("lookback_days", 60)))).isoformat()[:16]
    label = feed.get("bill_label", "Projeto de lei")
    page = feed.get("bill_page") or feed["url"]
    out = []
    for t in (payload or {}).get("dados", []):
        when = str(t.get("dataHora") or "")
        if when[:16] < since:
            continue
        seq = t.get("sequencia")
        what = t.get("descricaoTramitacao") or t.get("descricaoSituacao") or "Tramitação"
        out.append({"title": f"{label}: {what} ({t.get('siglaOrgao') or 'Câmara'})", "url": f"{page}?tramitacao={seq}",
                    "published": when, "summary": clean_text(t.get("despacho") or "", 500)})
    return sorted(out, key=lambda r: r["published"], reverse=True)


def query_urls(feed: dict, now: dt.datetime) -> list[str]:
    """One request URL per query for API feeds; the feed URL itself for RSS/Atom."""
    kind = feed["kind"]
    days = int(feed.get("lookback_days", 14))
    since = now - dt.timedelta(days=days)
    q = feed.get("queries") or []
    base = feed["url"]
    if kind in {"rss", "research-queue", "camara-tramitacoes"}:
        return [base]
    if kind == "nvd":
        fmt = "%Y-%m-%dT%H:%M:%S.000Z"
        return [base + "?" + urllib.parse.urlencode({"keywordSearch": s, "pubStartDate": since.strftime(fmt), "pubEndDate": now.strftime(fmt),
                                                     "resultsPerPage": 100}) for s in q]
    if kind == "openalex":
        params = {"filter": f"from_publication_date:{since.date().isoformat()}", "sort": "publication_date:desc", "per-page": feed.get("max_items", 25)}
        if os.getenv("OPENALEX_MAILTO"):
            params["mailto"] = os.environ["OPENALEX_MAILTO"]
        return [base + "?" + urllib.parse.urlencode({"search": s, **params}) for s in q]
    if kind == "hn":
        return [base + "?" + urllib.parse.urlencode({"query": s, "tags": "story", "hitsPerPage": feed.get("max_items", 30),
                                                     "numericFilters": f"created_at_i>{int(since.timestamp())}"}) for s in q]
    if kind == "github-search-repos":
        return [base + "?" + urllib.parse.urlencode({"q": f"{s} created:>{since.date().isoformat()}", "sort": "stars", "order": "desc",
                                                     "per_page": feed.get("max_items", 15)}) for s in q]
    raise ValueError(f"unsupported radar feed kind: {kind}")


def entries_from_payload(feed: dict, payload: Any, now: dt.datetime | None = None) -> list[dict]:
    kind = feed["kind"]
    now = now or utc_now()
    if kind == "research-queue":
        return entries_research_queue(feed, payload, now)
    if kind == "camara-tramitacoes":
        return entries_camara(feed, payload, now)
    if kind == "rss":
        return parse_feed_xml(payload if isinstance(payload, (bytes, str)) else json.dumps(payload))
    if kind == "openalex":
        return entries_openalex(payload)
    if kind == "nvd":
        return entries_nvd(payload)
    if kind == "hn":
        return entries_hn(payload)
    if kind == "github-search-repos":
        return entries_github_repos(payload, int(feed.get("min_stars", 0)))
    raise ValueError(f"unsupported radar feed kind: {kind}")


# ----------------------------------------------------------------------------- relevance, tags, score

@functools.lru_cache(maxsize=4)
def offensive_tool_names(path: str = str(TOOLS_FILE)) -> tuple[str, ...]:
    """Names of the offensive AI tools tracked in data/tools.json, without parenthetical qualifiers."""
    try:
        tools = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ()
    names = set()
    for t in tools:
        if t.get("kind") in OFFENSIVE_TOOL_KINDS:
            name = re.sub(r"\s*\(.*?\)\s*", " ", t.get("name", "")).strip()
            if len(name) >= 4:
                names.add(name)
    return tuple(sorted(names, key=str.lower))


def offensive_hits(cfg: dict, text: str) -> list[str]:
    """Offensive-agent vocabulary plus tracked tool names; tool names need an agent, pentest or AI word nearby."""
    rel = cfg.get("relevance", {})
    hits = term_hits(text, rel.get("offensive_agent_terms", []))
    if OFFENSIVE_CONTEXT_RE.search(text) or AI_WORD_RE.search(text):
        names = cfg["offensive_tool_names"] if "offensive_tool_names" in cfg else offensive_tool_names()
        ignore = {n.lower() for n in rel.get("offensive_tool_name_ignore", [])}
        names = [n for n in names if n.lower() not in ignore]
        low = text.lower()
        hits += [n for n in names if re.search(rf"(?<![\w-]){re.escape(n.lower())}(?![\w-])", low)]
    return sorted(set(hits), key=str.lower)


def relevant(feed: dict, cfg: dict, title: str, text: str) -> tuple[bool, list[str]]:
    rel = cfg.get("relevance", {})
    strong = term_hits(text, feed.get("keywords") or rel.get("strong_terms", []))
    strong = sorted(set(strong + offensive_hits(cfg, text)), key=str.lower)
    strong += [f"watch:{s}" for s in watch_hits(cfg, text)]  # a tracked offensive framework named next to an attack word
    if feed.get("relevance_mode") == "all":
        return True, strong
    weak = [w for w in rel.get("weak_terms", []) if re.search(rf"\b{re.escape(w)}\b", title)]  # case-sensitive, title only
    return bool(strong or weak), sorted(set(strong + weak), key=str.lower)


def tags_for(cfg: dict, text: str, ids: list[str]) -> list[str]:
    tags = [tag for tag, terms in cfg.get("taxonomy", {}).items() if term_hits(text, terms)]
    if (offensive_hits(cfg, text) or watch_hits(cfg, text)) and "agentic-offensive" not in tags:
        tags.append("agentic-offensive")
    if ids and "ai-vulnerability" not in tags and any(i.startswith(("CVE", "GHSA")) for i in ids):
        tags.append("ai-vulnerability")
    return sorted(tags)


def score(item: dict) -> int:
    grade = item.get("source_grade", "D")
    pts = GRADE_POINTS.get(grade, 8)
    pts += min(30, 6 * len(item.get("matched_terms", [])))
    pts += 10 if item.get("identifiers") else 0
    pts += min(15, 5 * len(set(item.get("tags", [])) & PRIORITY_TAGS))
    pts += min(24, 8 * (len(item.get("sources", [])) - 1))
    # score_weight < 1 marks index-only feeds (e.g. AI-assisted notes): the best weight among an item's sources applies,
    # so a lead corroborated by a primary source gets its full score back
    weight = max((float(s.get("weight", 1.0)) for s in item.get("sources", [])), default=1.0)
    return max(0, min(100, round(pts * weight)))


def make_item(feed: dict, cfg: dict, raw: dict, now: dt.datetime) -> dict | None:
    url = safe_url(raw.get("url"))
    title = clean_text(raw.get("title"), 300)
    if not url or not title:
        return None
    summary = clean_text(raw.get("summary"), 500)
    text = " ".join([title, summary, str(raw.get("extra") or ""), " ".join(raw.get("categories") or [])])
    ok, hits = relevant(feed, cfg, title, text)
    if not ok:
        return None
    ids = identifiers(text)
    tags = tags_for(cfg, text, ids)
    if feed.get("relevance_mode") != "all" and not any(h.lower() != "ai" for h in hits) and not tags:
        return None  # only the bare acronym "AI" in the title and nothing about attacks, abuse or defense
    curl = canonical_url(url)
    seen = iso(now)
    item = {
        "id": item_id(curl), "title": title, "url": url, "canonical_url": curl,
        "published": parse_date(raw.get("published")) or seen, "first_seen": seen, "last_seen": seen,
        "source_grade": feed.get("source_grade", "D"), "feed_category": feed.get("category", ""),
        "sources": [{"feed_id": feed["id"], "name": feed.get("name", feed["id"]), "grade": feed.get("source_grade", "D"), "url": url,
                     **({"weight": float(feed["score_weight"])} if "score_weight" in feed else {})}],
        "summary": summary, "matched_terms": hits, "identifiers": ids, "tags": tags, "status": "lead",
    }
    links = extract_links(raw.get("summary"), url)
    if links:
        item["links"] = links
    if raw.get("discussion"):
        item["discussion"] = raw["discussion"]
    if raw.get("stars") is not None:
        item["stars"] = raw["stars"]
    item["score"] = score(item)
    return item


def merge(into: dict, new: dict) -> dict:
    known = {s["feed_id"] for s in into["sources"]}
    for s in new["sources"]:
        if s["feed_id"] not in known:
            into["sources"].append(s)
    into["last_seen"] = max(into.get("last_seen", ""), new.get("last_seen", ""))
    into["matched_terms"] = sorted(set(into.get("matched_terms", [])) | set(new.get("matched_terms", [])), key=str.lower)
    into["identifiers"] = sorted(set(into.get("identifiers", [])) | set(new.get("identifiers", [])))
    into["tags"] = sorted(set(into.get("tags", [])) | set(new.get("tags", [])))
    best = min((s["grade"] for s in into["sources"]), key=lambda g: GRADE_ORDER.find(g) if g in GRADE_ORDER else 9)
    into["source_grade"] = best
    if len(new.get("summary", "")) > len(into.get("summary", "")):
        into["summary"] = new["summary"]
    if new.get("links"):
        into["links"] = list(dict.fromkeys(into.get("links", []) + new["links"]))[:12]
    for k in ("discussion", "stars"):
        if k in new:
            into[k] = new[k]
    into["score"] = score(into)
    return into


# ----------------------------------------------------------------------------- source discovery

def source_key(url: str, path_hosts: set[str]) -> str | None:
    p = urllib.parse.urlsplit(url)
    host = (p.hostname or "").lower().removeprefix("www.")
    if not host:
        return None
    if host in path_hosts or host.endswith(".substack.com"):
        parts = [x for x in p.path.split("/") if x]
        if host.endswith(".substack.com"):
            return host
        depth = 1 if host in {"medium.com", "dev.to"} else 2
        if len(parts) < depth:
            return None
        return host + "/" + "/".join(parts[:depth]).lower()
    return host


def known_source_keys(path_hosts: set[str], config: dict) -> set[str]:
    urls: list[str] = []
    for rel in ("data/sources.json", "data/ai-source-registry.json", "data/source-feeds.json", "data/ot-source-registry.json"):
        p = ROOT / rel
        if not p.exists():
            continue
        urls += re.findall(r'"(https?://[^"\s]+)"', p.read_text(encoding="utf-8"))
    urls += [f["url"] for f in config.get("feeds", [])]
    keys = set()
    for u in urls:
        k = source_key(u, path_hosts)
        if k:
            keys.add(k)
    return keys


def discover(items: list[dict], config: dict, previous: list[dict]) -> list[dict]:
    disc = config.get("discovery", {})
    skip = {h.lower().removeprefix("www.") for h in disc.get("skip_hosts", [])}
    path_hosts = {h.lower() for h in disc.get("path_hosts", [])}
    known = known_source_keys(path_hosts, config)
    feed_hosts = {(urllib.parse.urlsplit(f["url"]).hostname or "").lower().removeprefix("www.") for f in config.get("feeds", [])}
    prev = {d["key"]: d for d in previous}
    found: dict[str, dict] = {}
    for it in items:
        keys = []
        for u in [it["url"], *it.get("links", [])]:
            k = source_key(u, path_hosts)
            if k and k not in keys and k.split("/")[0] not in skip and k not in known and k not in feed_hosts:
                keys.append(k)
        for key in keys:
            add_mention(found, prev, key, it)
    minimum = int(disc.get("min_mentions", 1))
    rows = [d for d in found.values() if d["mentions"] >= minimum]
    return sorted(rows, key=lambda d: (-d["mentions"], -d["best_score"], d["key"]))


def add_mention(found: dict, prev: dict, key: str, it: dict) -> None:
    d = found.setdefault(key, {"key": key, "url": "https://" + key, "kind": "repository" if key.startswith("github.com/") else "site",
                               "first_seen": prev.get(key, {}).get("first_seen", it["first_seen"]), "mentions": 0,
                               "best_score": 0, "seen_via": [], "examples": [], "tags": [], "status": prev.get(key, {}).get("status", "candidate")})
    d["mentions"] += 1
    d["best_score"] = max(d["best_score"], it["score"])
    d["seen_via"] = sorted(set(d["seen_via"]) | {s["feed_id"] for s in it["sources"]})
    d["tags"] = sorted(set(d["tags"]) | set(it.get("tags", [])))
    if len(d["examples"]) < 3:
        d["examples"].append({"title": it["title"], "url": it["url"], "published": it["published"]})
    if "stars" in it and key.startswith("github.com/") and it["url"].lower().startswith("https://" + key):
        d["stars"] = it["stars"]


# ----------------------------------------------------------------------------- run

def collect(config: dict, state: dict, *, now: dt.datetime, fixture: dict | None = None, only: set[str] | None = None,
            pause: float = 0.0) -> tuple[dict, list[dict], list[dict]]:
    """Fetch, filter and merge. Returns (new state, new items this run, feed health rows)."""
    items: dict[str, dict] = {it["id"]: it for it in state.get("items", [])}
    by_title = {title_key(it["title"]): it["id"] for it in items.values() if title_key(it["title"])}
    new_items: list[dict] = []
    health: list[dict] = []
    prev_health = {h["feed_id"]: h for h in state.get("feeds", [])}
    for feed in config.get("feeds", []):
        if not feed.get("enabled") or (only and feed["id"] not in only):
            continue
        row = {"feed_id": feed["id"], "name": feed.get("name"), "kind": feed["kind"], "checked_at": iso(now), "status": "ok",
               "entries": 0, "kept": 0, "new": 0, "error": None, "last_ok": prev_health.get(feed["id"], {}).get("last_ok")}
        try:
            urls = query_urls(feed, now)
            raws: list[dict] = []
            for n, url in enumerate(urls):
                if fixture is not None:
                    payload = fixture.get(feed["id"], [] if feed["kind"] != "rss" else "<rss><channel/></rss>")
                    if isinstance(payload, list) and feed["kind"] != "rss":
                        payload = payload[n] if n < len(payload) else {}
                else:
                    if n and feed["kind"] == "nvd":
                        time.sleep(7 if not os.getenv("NVD_API_KEY") else 1)
                    elif n:
                        time.sleep(1)
                    hdrs = {"apiKey": os.environ["NVD_API_KEY"]} if feed["kind"] == "nvd" and os.getenv("NVD_API_KEY") else None
                    if feed["kind"] == "research-queue":
                        payload = load_json(ROOT / feed["local_path"])
                    else:
                        payload = fetch(url) if feed["kind"] == "rss" else fetch_json(url, hdrs)
                raws += entries_from_payload(feed, payload, now)
            raws = raws[: int(feed.get("max_items", 100)) * max(1, len(urls))]
            row["entries"] = len(raws)
            for raw in raws:
                it = make_item(feed, config, raw, now)
                if not it:
                    continue
                row["kept"] += 1
                tk = title_key(it["title"])
                target = items.get(it["id"]) or (items.get(by_title[tk]) if tk and tk in by_title else None)
                if target:
                    merge(target, it)
                else:
                    items[it["id"]] = it
                    if tk:
                        by_title[tk] = it["id"]
                    new_items.append(it)
                    row["new"] += 1
            row["last_ok"] = iso(now)
        except Exception as exc:
            row["status"] = "failed"
            row["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        health.append(row)
        if pause and fixture is None:
            time.sleep(pause)

    window = now - dt.timedelta(days=int(config.get("window_days", 45)))
    kept = [it for it in items.values() if (parse_date(it.get("last_seen")) or iso(now)) >= iso(window)]
    kept.sort(key=lambda it: (it.get("first_seen", ""), it.get("score", 0)), reverse=True)
    kept = kept[: int(config.get("max_items", 900))]
    discovered = discover(kept, config, state.get("discovered_sources", []))
    meta = {
        "title": "LLMInjection · Radar de fontes",
        "description": "Pistas coletadas automaticamente de blogs, notícias, artigos, CVEs e repositórios sobre ameaças a IA, LLMs e agentes. Não são registros validados.",
        "policy": config.get("policy", ""), "generated_at": iso(now), "window_days": config.get("window_days", 45),
        "feeds_enabled": sum(1 for f in config.get("feeds", []) if f.get("enabled")),
        "feeds_ok": sum(1 for h in health if h["status"] == "ok"), "feeds_failed": sum(1 for h in health if h["status"] != "ok"),
        "item_count": len(kept), "new_this_run": len(new_items), "discovered_count": len(discovered),
    }
    merged_health = {**prev_health, **{h["feed_id"]: h for h in health}}
    new_state = {"meta": meta, "feeds": sorted(merged_health.values(), key=lambda h: h["feed_id"]), "items": kept, "discovered_sources": discovered}
    return new_state, new_items, health


def render_report(state: dict, new_items: list[dict], health: list[dict], top: int = 25) -> str:
    m = state["meta"]
    lines = [f"# Radar de fontes · {m['generated_at'][:10]}", "",
             f"Rodada em {m['generated_at']}. {m['feeds_ok']} feeds responderam, {m['feeds_failed']} falharam. "
             f"{m['new_this_run']} pistas novas; {m['item_count']} na janela de {m['window_days']} dias; {m['discovered_count']} fontes ainda não registradas.",
             "", "> Pistas, não evidência. Promover a incidente, campanha, ator ou vulnerabilidade exige revisão (docs/METHODOLOGY.md).", ""]
    lines += ["## Pistas novas com maior pontuação", "", "| Pontos | Fontes | Título | Tags |", "|---:|---:|---|---|"]
    for it in sorted(new_items, key=lambda i: -i["score"])[:top]:
        t = it["title"].replace("|", "\\|")
        lines.append(f"| {it['score']} | {len(it['sources'])} | [{t}]({it['url']}) | {', '.join(it['tags']) or '–'} |")
    if not new_items:
        lines.append("| – | – | Nenhuma pista nova nesta rodada | – |")
    sites = [d for d in state["discovered_sources"] if d["kind"] == "site"]
    repos = [d for d in state["discovered_sources"] if d["kind"] == "repository"]
    for heading, note, rows in (
        ("Sites e blogs novos para avaliar", "Hosts citados pelas pistas que ainda não estão em data/sources.json nem nos registros de fontes.", sites),
        ("Repositórios novos para avaliar", "Ferramentas, datasets e PoCs. Estrelas não validam nada; repositórios de \"jailbreak\" podem ser isca de malware.", repos),
    ):
        lines += ["", f"## {heading}", "", note, "", "| Fonte | Menções | Melhor pontuação | Visto via | Exemplo |", "|---|---:|---:|---|---|"]
        for d in rows[:30]:
            ex = d["examples"][0]
            lines.append(f"| [{d['key']}]({d['url']}) | {d['mentions']} | {d['best_score']} | {', '.join(d['seen_via'])} | "
                         f"[{ex['title'][:80].replace('|', '/')}]({ex['url']}) |")
        if not rows:
            lines.append("| – | – | – | – | – |")
    lines += ["", "## Saúde dos feeds", "", "| Feed | Situação | Entradas | Mantidas | Novas | Erro |", "|---|---|---:|---:|---:|---|"]
    for h in health:
        lines.append(f"| {h['feed_id']} | {h['status']} | {h['entries']} | {h['kept']} | {h['new']} | {h['error'] or ''} |")
    return "\n".join(lines) + "\n"


# ----------------------------------------------------------------------------- site outputs

def atom_feed(state: dict, min_score: int = 45, limit: int = 100) -> str:
    from xml.sax.saxutils import escape  # noqa: PLC0415

    m = state["meta"]
    rows = [it for it in state["items"] if it.get("score", 0) >= min_score][:limit]
    out = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="pt-BR">',
           f"<title>{escape(m['title'])}</title>", f"<subtitle>{escape(m['description'])}</subtitle>",
           f'<link rel="alternate" href="{SITE}static/radar.html"/>', f'<link rel="self" href="{SITE}radar.xml"/>',
           f"<id>{SITE}radar.xml</id>", f"<updated>{m['generated_at']}</updated>", "<author><name>LLMInjection radar</name></author>"]
    for it in rows:
        via = ", ".join(s["name"] for s in it["sources"])
        body = f"{it['summary']} — Fonte(s): {via}. Grau {it['source_grade']}, {it['score']} pontos. Pista não validada."
        out += ["<entry>", f"<title>{escape(it['title'])}</title>", f'<link href="{escape(it["url"], {chr(34): "&quot;"})}"/>',
                f"<id>urn:llminjection:radar:{it['id']}</id>", f"<updated>{it['first_seen']}</updated>", f"<published>{it['published']}</published>",
                *[f'<category term="{escape(t)}"/>' for t in it["tags"]], f"<summary>{escape(body)}</summary>", "</entry>"]
    out.append("</feed>")
    return "\n".join(out) + "\n"


def public_json(state: dict) -> dict:
    """What the site serves: the state without per-run noise, items sorted by score within the newest first-seen day."""
    return {"meta": state["meta"], "items": state["items"], "discovered_sources": state["discovered_sources"],
            "feeds": [{k: h.get(k) for k in ("feed_id", "name", "status", "last_ok")} for h in state.get("feeds", [])]}


def html_body(state: dict, esc, limit: int = 150) -> str:
    """Body of the no-JS page static/radar.html (build_static_pages.py wraps it in the shared layout)."""
    m = state.get("meta", {})
    if not state.get("items"):
        return "<h1>Radar de fontes</h1><p class=\"mut\">O radar ainda não rodou neste build.</p>"
    rows = []
    for it in state["items"][:limit]:
        via = ", ".join(f'<a href="{esc(s["url"])}">{esc(s["name"])}</a>' for s in it["sources"])
        rows.append(f"<tr><td>{esc(it['first_seen'][:10])}</td><td>{it['score']}</td><td><a href=\"{esc(it['url'])}\">{esc(it['title'])}</a>"
                    f"<br><span class=\"mut\">{esc(it['summary'][:220])}</span></td><td>{via}</td><td>{esc(', '.join(it['tags']))}</td></tr>")
    def disc_table(kind: str) -> str:
        return "".join([f"<tr><td><a href=\"{esc(d['url'])}\">{esc(d['key'])}</a></td><td>{d['mentions']}</td><td>{d['best_score']}</td>"
                       f"<td><a href=\"{esc(d['examples'][0]['url'])}\">{esc(d['examples'][0]['title'][:90])}</a></td></tr>"
                       for d in state.get("discovered_sources", []) if d.get("kind") == kind][:40]) or "<tr><td colspan=\"4\">Nenhuma nesta janela.</td></tr>"

    head = "<div class=\"wrap\"><table><tr><th>Fonte</th><th>Menções</th><th>Melhor pontuação</th><th>Exemplo</th></tr>"
    return (f"<h1>Radar de fontes</h1><p>{esc(m.get('description', ''))}</p>"
            f"<p class=\"note\">Atualizado em {esc(m.get('generated_at', '')[:16].replace('T', ' '))} UTC · {m.get('feeds_ok', 0)} feeds ok, "
            f"{m.get('feeds_failed', 0)} com falha · {m.get('item_count', 0)} pistas em {m.get('window_days', 45)} dias. "
            f"Assine em <a href=\"../radar.xml\">radar.xml</a> (Atom) ou leia <a href=\"../radar.json\">radar.json</a>. "
            "As pistas que o avaliador de CTI aprova ganham explicação e grafo no <a href=\"radar-explained.html\">Radar explicado</a>.</p>"
            "<h2>Pistas mais recentes</h2><div class=\"wrap\"><table><tr><th>Visto</th><th>Pontos</th><th>Pista</th><th>Fonte(s)</th><th>Tags</th></tr>"
            + "".join(rows) + "</table></div><h2>Sites e blogs que ainda não estão no registro</h2>"
            "<p class=\"mut\">Candidatos a entrar em data/sources.json depois de avaliados (grau A a D, ver docs/SOURCE-GRADING.md).</p>"
            + head + disc_table("site") + "</table></div><h2>Repositórios novos</h2>"
            "<p class=\"mut\">Ferramentas, datasets e PoCs recém-criados. Estrelas não validam nada; repositórios de jailbreak podem ser isca de malware.</p>"
            + head + disc_table("repository") + "</table></div>")


def publish(out: Path, state: dict) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    (out / "radar.json").write_text(json.dumps(public_json(state), ensure_ascii=False), encoding="utf-8")
    (out / "radar.xml").write_text(atom_feed(state), encoding="utf-8")
    return [out / "radar.json", out / "radar.xml"]


def empty_state() -> dict:
    return {"meta": {"title": "LLMInjection · Radar de fontes", "description": "", "generated_at": "", "window_days": 45, "item_count": 0},
            "feeds": [], "items": [], "discovered_sources": []}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE)
    ap.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    ap.add_argument("--summary-json", type=Path)
    ap.add_argument("--fixture", type=Path, help="JSON keyed by feed ID (RSS as an XML string, APIs as a list of responses); no network")
    ap.add_argument("--only", help="comma-separated feed IDs to run")
    ap.add_argument("--publish", type=Path, help="write radar.json and radar.xml for the site into this directory")
    ap.add_argument("--no-collect", action="store_true", help="skip collection; with --publish, publish the committed state")
    ap.add_argument("--dry-run", action="store_true", help="do not overwrite the state file")
    ap.add_argument("--now", help="fixed clock for tests (ISO 8601)")
    a = ap.parse_args()

    config = load_json(a.config)
    state = load_json(a.state) if a.state.exists() else empty_state()
    now = parse_date(a.now) if a.now else None
    clock = dt.datetime.fromisoformat(now.replace("Z", "+00:00")) if now else utc_now()

    failed = 0
    if not a.no_collect:
        fixture = load_json(a.fixture) if a.fixture else None
        only = set(a.only.split(",")) if a.only else None
        state, new_items, health = collect(config, state, now=clock, fixture=fixture, only=only)
        failed = sum(1 for h in health if h["status"] != "ok")
        a.report.parent.mkdir(parents=True, exist_ok=True)
        a.report.write_text(render_report(state, new_items, health), encoding="utf-8")
        if not a.dry_run:
            write_json(a.state, state)
        if a.summary_json:
            write_json(a.summary_json, {"run_time": state["meta"]["generated_at"], "new_count": len(new_items), "item_count": len(state["items"]),
                                        "discovered_count": len(state["discovered_sources"]), "failure_count": failed,
                                        "failed_feeds": [h["feed_id"] for h in health if h["status"] != "ok"]})
        print(f"source radar: feeds={len(health)} ok={len(health) - failed} failed={failed} new={len(new_items)} "
              f"window={len(state['items'])} discovered={len(state['discovered_sources'])}")
    if a.publish:
        for p in publish(a.publish, state):
            print(f"wrote {p}")
    return 2 if failed and not a.fixture and failed == len([f for f in config["feeds"] if f.get("enabled")]) else 0


if __name__ == "__main__":
    sys.exit(main())
