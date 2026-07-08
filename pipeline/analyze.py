"""Stage 2: cached evidence -> analysis/<slug>.json (evidence-cited, rubric-scored)."""

import re
import sys
from typing import Literal

from pydantic import BaseModel

from pipeline import config, llm, source, store
from pipeline.config import REPO_ROOT, RUBRIC_MAX
from pipeline.models import Analysis, Candidate, EvidenceBundle, Risk, RubricScore

SYSTEM = (
    "You are a precise, skeptical investment analyst. You follow the hard rules "
    "in the prompt exactly, especially evidence-only claims with inline [En] citations."
)


class ScoreOut(BaseModel):
    """LLM-facing score: no Field constraints (strict structured-output mode rejects
    unsupported schema keywords); range checks happen in validate_scores."""

    dimension: Literal["wedge", "team", "why_now", "traction", "defensibility"]
    score: int
    rationale: str


class AnalysisOutput(BaseModel):
    """What the LLM produces; slug/name/thesis_version are stamped on by code."""

    team: str
    product: str
    market: str
    risks: list[Risk]
    open_questions: list[str]
    scores: list[ScoreOut]
    verdict_rationale: str
    mind_changers: list[str]
    confidence: Literal["low", "medium", "high"]
    data_gaps: list[str]


def run(run_id: str, only_slug: str | None = None) -> None:
    candidates = source.load_candidates(run_id)
    if only_slug:
        candidates = [c for c in candidates if c.slug == only_slug]
        if not candidates:
            raise SystemExit(f"[analyze] no candidate with slug {only_slug!r} in run {run_id}")

    for i, candidate in enumerate(candidates, 1):
        path = store.analysis_path(run_id, candidate.slug)
        if path.exists() and not only_slug:
            print(f"[analyze] ({i}/{len(candidates)}) {candidate.slug}: cached, skipping", file=sys.stderr)
            continue
        print(f"[analyze] ({i}/{len(candidates)}) {candidate.slug}", file=sys.stderr)
        bundle = EvidenceBundle(**store.read_json(store.evidence_path(run_id, candidate.slug)))
        try:
            analysis = analyze_one(candidate, bundle)
        except Exception as e:
            # One bad startup must not kill the run; the memo stage skips missing analyses.
            print(f"[analyze] FAILED {candidate.slug}: {type(e).__name__}: {e}", file=sys.stderr)
            continue
        store.write_json(path, analysis)
    print(f"[analyze] done -> {store.run_dir(run_id) / 'analysis'}", file=sys.stderr)


def analyze_one(candidate: Candidate, bundle: EvidenceBundle) -> Analysis:
    output = llm.generate(
        model=config.ANALYSIS_MODEL,
        system=SYSTEM,
        prompt=build_prompt(candidate, bundle),
        output_type=AnalysisOutput,
        effort=config.ANALYSIS_EFFORT,
    )
    scores = [RubricScore(**s.model_dump()) for s in output.scores]  # re-applies ge=0
    validate_scores(scores)
    if not output.mind_changers:
        raise ValueError("analysis produced no mind_changers")
    citation_warnings = validate_citations(output, bundle)
    return Analysis(
        slug=candidate.slug,
        name=candidate.name,
        thesis_version=config.THESIS_VERSION,
        team=output.team,
        product=output.product,
        market=output.market,
        risks=output.risks,
        open_questions=output.open_questions,
        scores=scores,
        verdict_rationale=output.verdict_rationale,
        mind_changers=output.mind_changers[:3],
        confidence=output.confidence,
        data_gaps=list(dict.fromkeys(bundle.gaps + output.data_gaps + citation_warnings)),
    )


def build_prompt(candidate: Candidate, bundle: EvidenceBundle) -> str:
    template = (config.PROMPTS_DIR / "analyze.md").read_text()
    evidence = "\n\n".join(
        f"[{item.id}] ({item.kind}) {item.title}\nURL: {item.url}\n{item.content}"
        for item in bundle.items
    )
    return template.format(
        thesis_version=config.THESIS_VERSION,
        thesis=(REPO_ROOT / "thesis.md").read_text(),
        name=candidate.name,
        batch=candidate.batch,
        status=candidate.status,
        website=candidate.website or "(none)",
        one_liner=candidate.one_liner,
        triage_reason=candidate.triage_reason,
        evidence=evidence,
        gaps="\n".join(f"- {g}" for g in bundle.gaps) or "(none)",
    )


def validate_scores(scores: list[RubricScore]) -> None:
    """The scoring contract is non-negotiable: one score per dimension, within range."""
    seen = [s.dimension for s in scores]
    if sorted(seen) != sorted(RUBRIC_MAX):
        raise ValueError(f"scores must cover {sorted(RUBRIC_MAX)} exactly once, got {seen}")
    for s in scores:
        if s.score > RUBRIC_MAX[s.dimension]:
            raise ValueError(f"{s.dimension} score {s.score} exceeds max {RUBRIC_MAX[s.dimension]}")


def cited_ids(text: str) -> set[str]:
    return set(re.findall(r"\[(E\d+)\]", text))


def validate_citations(output: AnalysisOutput, bundle: EvidenceBundle) -> list[str]:
    """Citations must resolve to real evidence; a dangling one becomes a recorded warning."""
    known = {item.id for item in bundle.items}
    all_text = " ".join(
        [output.team, output.product, output.market, output.verdict_rationale]
        + [r.risk for r in output.risks]
        + [s.rationale for s in output.scores]
    )
    dangling = cited_ids(all_text) - known
    return [f"analysis cited unknown evidence id {e}" for e in sorted(dangling)]
