"""Evidence gathering for one candidate: YC profile, YC page, website, HN stories.

Every fetched item becomes an EvidenceItem with a URL and timestamp; every fetch
failure becomes a recorded gap. The analysis stage is only allowed to cite what's
in the bundle, so this file defines the universe of facts per startup.
"""

import html as html_lib
import re
import sys
from datetime import datetime, timezone

import httpx

from pipeline import config
from pipeline.models import Candidate, EvidenceBundle, EvidenceItem
from pipeline.sources import hn

USER_AGENT = "Mozilla/5.0 (compatible; dera-pipeline/0.1; research use)"


def html_to_text(raw: str) -> str:
    """Crude but dependency-free: drop script/style, strip tags, collapse whitespace."""
    text = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return html_lib.unescape(re.sub(r"\s+", " ", text)).strip()


def fetch_page_text(url: str) -> str:
    response = httpx.get(
        url,
        headers={"User-Agent": USER_AGENT},
        timeout=config.HTTP_TIMEOUT,
        follow_redirects=True,
    )
    response.raise_for_status()
    return html_to_text(response.text)[: config.WEBSITE_TEXT_LIMIT]


def build_bundle(candidate: Candidate) -> EvidenceBundle:
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    items: list[EvidenceItem] = []
    gaps: list[str] = []

    def add(kind, url, title, content, meta=None):
        items.append(
            EvidenceItem(
                id=f"E{len(items) + 1}",
                kind=kind,
                url=url,
                fetched_at=now,
                title=title,
                content=content,
                meta=meta or {},
            )
        )

    # E1: the structured YC API record (always present — it's how we found them)
    add(
        "yc_profile",
        "https://yc-oss.github.io/api/batches",
        f"YC API record: {candidate.name}",
        f"{candidate.one_liner}\n\n{candidate.long_description}\n\n"
        f"Batch: {candidate.batch} | Team size: {candidate.team_size} | "
        f"Industry: {candidate.industry} | Status: {candidate.status} | "
        f"Location: {candidate.location}",
    )

    # E2: public YC company page — founder names/backgrounds + launch post live here
    try:
        add("yc_page", candidate.yc_url, f"YC company page: {candidate.name}",
            fetch_page_text(candidate.yc_url))
    except Exception as e:
        gaps.append(f"YC page fetch failed ({candidate.yc_url}): {type(e).__name__}")

    # E3: company website homepage
    if candidate.website:
        try:
            add("website", candidate.website, f"Website homepage: {candidate.name}",
                fetch_page_text(candidate.website))
        except Exception as e:
            gaps.append(f"Website fetch failed ({candidate.website}): {type(e).__name__}")
    else:
        gaps.append("No website listed in YC record")

    # E4+: HN stories (traction/freshness signal)
    try:
        stories = hn.search(candidate.name, candidate.website)
        for story in stories:
            add(
                "hn_post",
                story["hn_url"],
                story["title"],
                f"HN story: {story['points']} points, {story['num_comments']} comments, "
                f"posted {story['created_at']}. Links to: {story['url'] or '(text post)'}",
                meta=story,
            )
        if not stories:
            gaps.append("No matching HN stories found (freshness falls back to YC launch date)")
    except Exception as e:
        gaps.append(f"HN search failed: {type(e).__name__}")

    if gaps:
        print(f"    gaps for {candidate.slug}: {'; '.join(gaps)}", file=sys.stderr)
    return EvidenceBundle(slug=candidate.slug, items=items, gaps=gaps)
