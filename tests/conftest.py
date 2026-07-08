import pytest

from pipeline.models import Analysis, Candidate, EvidenceBundle, EvidenceItem, Risk, RubricScore


@pytest.fixture
def scores():
    return [
        RubricScore(dimension="wedge", score=22, rationale="One workflow, one vertical [E1]"),
        RubricScore(dimension="team", score=18, rationale="Technical founders [E2]"),
        RubricScore(dimension="why_now", score=15, rationale="Labor cost pressure [E3]"),
        RubricScore(dimension="traction", score=10, rationale="Recent launch [E4]"),
        RubricScore(dimension="defensibility", score=8, rationale="Thin moat [E1]"),
    ]


@pytest.fixture
def analysis(scores):
    return Analysis(
        slug="test-co",
        name="TestCo",
        team="Two technical founders, ex-Stripe [E2].",
        product="Automates dental claims [E1].",
        market="RCM is a large market [E3].",
        risks=[Risk(risk="PMS vendors add this natively [E3]", severity="fatal")],
        open_questions=["Is the revenue claim real?"],
        scores=scores,
        verdict_rationale="Strong wedge, but fatal platform risk.",
        mind_changers=["Named customers", "Moat evidence"],
        confidence="medium",
        data_gaps=["No revenue evidence"],
    )


@pytest.fixture
def bundle():
    return EvidenceBundle(
        slug="test-co",
        items=[
            EvidenceItem(
                id=f"E{i}", kind=kind, url=f"https://example.com/{i}",
                fetched_at="2026-07-08T00:00:00+00:00", title=title, content="...",
            )
            for i, (kind, title) in enumerate(
                [("yc_profile", "YC record"), ("yc_page", "YC page"),
                 ("website", "Homepage"), ("hn_post", "Show HN post")], 1)
        ],
    )


@pytest.fixture
def candidate():
    return Candidate(
        slug="test-co", name="TestCo", website="https://testco.com",
        one_liner="Claims automation for dentists", batch="Winter 2025", team_size=2,
    )
