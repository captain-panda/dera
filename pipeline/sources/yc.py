"""YC batch source: fetch a batch from the community YC OSS API, LLM-triage by topic."""

import httpx
from pydantic import BaseModel, Field

from pipeline import config, llm
from pipeline.models import Candidate

BATCH_URL = "https://yc-oss.github.io/api/batches/{batch}.json"
YC_COMPANY_URL = "https://www.ycombinator.com/companies/{slug}"

THESIS_SUMMARY = (
    "We back seed-stage companies using LLMs to automate one specific, economically "
    "painful workflow inside one vertical (claims, compliance, scheduling, billing, "
    "back-office ops). Not horizontal platforms, not thin chat wrappers."
)


class TriagePick(BaseModel):
    slug: str
    reason: str


class TriageResult(BaseModel):
    selected: list[TriagePick] = Field(description="the chosen companies, most relevant first")


def fetch_batch(batch: str) -> list[dict]:
    response = httpx.get(BATCH_URL.format(batch=batch), timeout=config.HTTP_TIMEOUT)
    response.raise_for_status()
    return response.json()


def triage(companies: list[dict], topic: str, limit: int) -> list[Candidate]:
    """One cheap LLM pass over the whole batch's one-liners; keeps the top `limit`."""
    # Only Active companies are investable pipeline; Acquired/Inactive are recorded as skipped.
    active = [c for c in companies if c.get("status") == "Active"]
    listing = "\n".join(
        f"{c['slug']} | {c['name']} | {c.get('one_liner', '')} | {c.get('industry', '')}"
        for c in active
    )
    prompt_template = (config.PROMPTS_DIR / "triage.md").read_text()
    prompt = prompt_template.format(
        batch=companies[0].get("batch", "") if companies else "",
        limit=limit,
        topic=topic,
        thesis_summary=THESIS_SUMMARY,
        companies=listing,
    )
    result = llm.generate(
        model=config.TRIAGE_MODEL,
        system="You are a precise startup-sourcing filter. Follow the rules exactly.",
        prompt=prompt,
        output_type=TriageResult,
        effort=config.TRIAGE_EFFORT,
    )

    by_slug = {c["slug"]: c for c in active}
    candidates = []
    for pick in result.selected:
        record = by_slug.get(pick.slug)
        if record is None:  # hallucinated slug — drop it rather than guess
            continue
        candidates.append(_to_candidate(record, pick.reason))
    return candidates[:limit]


def _to_candidate(record: dict, triage_reason: str) -> Candidate:
    return Candidate(
        slug=record["slug"],
        name=record["name"],
        website=record.get("website") or "",
        one_liner=record.get("one_liner") or "",
        long_description=record.get("long_description") or "",
        batch=record.get("batch") or "",
        team_size=record.get("team_size"),
        industry=record.get("industry") or "",
        status=record.get("status") or "",
        launched_at=record.get("launched_at"),
        yc_url=YC_COMPANY_URL.format(slug=record["slug"]),
        location=record.get("all_locations") or "",
        triage_reason=triage_reason,
    )
