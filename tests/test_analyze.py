"""Analysis-stage plumbing with the LLM mocked — prompt building and citation checks."""

from unittest.mock import patch

from pipeline.analyze import AnalysisOutput, ScoreOut, analyze_one, build_prompt, validate_citations
from pipeline.models import Risk, RubricScore


def output_fixture(scores, **overrides):
    scores = [ScoreOut(**s.model_dump()) for s in scores]  # LLM-facing, constraint-free
    fields = dict(
        team="Founders are ex-Stripe [E2].",
        product="Dental claims automation [E1].",
        market="Large RCM market [E3].",
        risks=[Risk(risk="Squash risk [E3]", severity="normal")],
        open_questions=["Revenue?"],
        scores=scores,
        verdict_rationale="Good wedge [E1].",
        mind_changers=["Named customers", "Verified revenue"],
        confidence="medium",
        data_gaps=["No pricing info"],
    )
    fields.update(overrides)
    return AnalysisOutput(**fields)


def test_prompt_contains_thesis_and_all_evidence(candidate, bundle):
    prompt = build_prompt(candidate, bundle)
    assert "Wedge specificity" in prompt  # thesis.md rubric injected
    assert "TestCo" in prompt
    for item in bundle.items:
        assert f"[{item.id}]" in prompt
        assert item.url in prompt


def test_dangling_citation_becomes_recorded_warning(scores, bundle):
    out = output_fixture(scores, market="Huge market [E9].")
    warnings = validate_citations(out, bundle)
    assert warnings == ["analysis cited unknown evidence id E9"]


def test_analyze_one_merges_gaps_and_stamps_identity(candidate, bundle, scores):
    bundle.gaps = ["Website fetch failed"]
    with patch("pipeline.analyze.llm.generate", return_value=output_fixture(scores)):
        analysis = analyze_one(candidate, bundle)
    assert analysis.slug == "test-co"
    assert analysis.thesis_version == "v1"
    assert analysis.total_score == 73
    assert "Website fetch failed" in analysis.data_gaps  # collection gaps
    assert "No pricing info" in analysis.data_gaps  # LLM-reported gaps


def test_analyze_one_rejects_bad_scorecard(candidate, bundle, scores):
    import pytest
    with patch("pipeline.analyze.llm.generate", return_value=output_fixture(scores[:4])):
        with pytest.raises(ValueError, match="exactly once"):
            analyze_one(candidate, bundle)
