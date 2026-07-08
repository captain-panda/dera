"""HN traction source: search Algolia for stories about a startup (name or domain)."""

import re
from urllib.parse import urlparse

import httpx

from pipeline import config

SEARCH_URL = "https://hn.algolia.com/api/v1/search"
ITEM_URL = "https://news.ycombinator.com/item?id={id}"
MAX_HITS_PER_COMPANY = 5


def website_domain(website: str) -> str:
    """'https://www.tryegress.com/x' -> 'tryegress.com'."""
    host = urlparse(website).netloc.lower()
    return host.removeprefix("www.")


def is_match(hit: dict, name: str, domain: str) -> bool:
    """Keep a hit only if we're confident it's about this company.

    A link to the company's own domain always counts. A title mention counts
    for multi-word names, but a single-word name ("Mesh") matches every story
    about the concept, so it only counts when the title also signals it's about
    the startup: a YC mention, or the Show HN/Launch HN naming convention
    ("Launch HN: Mesh (YC W25) – ..."). Precision over recall: false evidence
    is worse than missing evidence.
    """
    if domain:
        hit_host = urlparse(hit.get("url") or "").netloc.lower().removeprefix("www.")
        if hit_host == domain or hit_host.endswith("." + domain):
            return True
    title = hit.get("title") or ""
    if not re.search(rf"(?<![\w]){re.escape(name)}(?![\w])", title, flags=re.IGNORECASE):
        return False
    if len(name.split()) >= 2:
        return True
    return bool(
        re.search(r"\bYC\b|Y Combinator", title, flags=re.IGNORECASE)
        or re.match(rf"(Show|Launch) HN:\s*{re.escape(name)}(?![\w])", title, flags=re.IGNORECASE)
    )


def search(name: str, website: str) -> list[dict]:
    """Return up to MAX_HITS_PER_COMPANY matching HN stories, highest points first.

    Raises httpx errors to the caller — the enrichment layer records them as
    evidence gaps rather than failing the run.
    """
    domain = website_domain(website)
    hits: dict[str, dict] = {}
    queries = [f'"{name}"'] + ([domain] if domain else [])
    for query in queries:
        response = httpx.get(
            SEARCH_URL,
            params={"query": query, "tags": "story", "hitsPerPage": 20},
            timeout=config.HTTP_TIMEOUT,
        )
        response.raise_for_status()
        for hit in response.json().get("hits", []):
            if is_match(hit, name, domain):
                hits[hit["objectID"]] = hit

    ranked = sorted(hits.values(), key=lambda h: h.get("points") or 0, reverse=True)
    return [
        {
            "hn_url": ITEM_URL.format(id=h["objectID"]),
            "title": h.get("title") or "",
            "url": h.get("url") or "",
            "points": h.get("points") or 0,
            "num_comments": h.get("num_comments") or 0,
            "created_at": h.get("created_at") or "",
        }
        for h in ranked[:MAX_HITS_PER_COMPANY]
    ]
