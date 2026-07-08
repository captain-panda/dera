"""Schemas for the three stage boundaries: Candidate → Evidence → Analysis.

Each stage reads the previous stage's JSON from disk and writes its own, so these
models *are* the pipeline's interface contract.
"""

from typing import Literal

from pydantic import BaseModel, Field

from pipeline.config import RUBRIC_MAX, THESIS_VERSION


class Candidate(BaseModel):
    """One startup surviving sourcing triage."""

    slug: str
    name: str
    website: str = ""
    one_liner: str = ""
    long_description: str = ""
    batch: str = ""
    team_size: int | None = None
    industry: str = ""
    status: str = ""  # YC status: Active / Acquired / Inactive
    launched_at: int | None = None  # unix ts, from YC
    yc_url: str = ""  # public YC company page
    location: str = ""
    triage_reason: str = ""  # why the triage pass kept this one


class EvidenceItem(BaseModel):
    """One fetched source. Everything the analysis says must trace back to one of these."""

    id: str  # "E1", "E2", ... — cited inline by the analysis
    kind: Literal["yc_profile", "yc_page", "website", "hn_post"]
    url: str
    fetched_at: str  # ISO timestamp
    title: str = ""
    content: str = ""  # extracted text, truncated
    meta: dict = Field(default_factory=dict)  # e.g. HN points / num_comments / created_at


class EvidenceBundle(BaseModel):
    slug: str
    items: list[EvidenceItem] = Field(default_factory=list)
    gaps: list[str] = Field(default_factory=list)  # what we tried to fetch and couldn't


class RubricScore(BaseModel):
    dimension: Literal["wedge", "team", "why_now", "traction", "defensibility"]
    score: int = Field(ge=0)
    rationale: str  # must cite evidence ids inline, e.g. "... ships weekly [E4]"

    @property
    def max(self) -> int:
        return RUBRIC_MAX[self.dimension]


class Risk(BaseModel):
    risk: str
    severity: Literal["normal", "fatal"]  # fatal = kills the company if true


class Analysis(BaseModel):
    """LLM output for one startup, validated against this schema before it's accepted."""

    slug: str
    name: str
    thesis_version: str = THESIS_VERSION
    team: str  # prose with inline [En] citations
    product: str
    market: str
    risks: list[Risk]
    open_questions: list[str]
    scores: list[RubricScore]
    verdict_rationale: str  # 2-3 sentences behind the call; the call itself is computed in code
    mind_changers: list[str]  # the 2-3 things that would change the call
    confidence: Literal["low", "medium", "high"]
    data_gaps: list[str] = Field(default_factory=list)

    @property
    def total_score(self) -> int:
        return sum(s.score for s in self.scores)

    @property
    def has_fatal_risk(self) -> bool:
        return any(r.severity == "fatal" for r in self.risks)
