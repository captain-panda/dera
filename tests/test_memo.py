"""Memo rendering from a fixture analysis — no LLM, no network."""

from pipeline.memo import render_memo


def test_memo_shows_capped_call_with_explanation(analysis, bundle, candidate):
    text = render_memo(analysis, bundle, candidate)
    assert "# TestCo — WATCH" in text  # 73/100 but fatal risk -> capped
    assert "capped from TAKE A MEETING" in text
    assert "**FATAL:**" in text


def test_memo_sources_are_exactly_the_cited_evidence(analysis, bundle, candidate):
    text = render_memo(analysis, bundle, candidate)
    sources = text[text.index("## Sources"):]
    for eid in ["E1", "E2", "E3", "E4"]:
        assert f"[{eid}]" in sources
    assert "https://example.com/2" in sources  # every source carries its URL


def test_memo_includes_partner_essentials(analysis, bundle, candidate):
    text = render_memo(analysis, bundle, candidate)
    assert "Score: 73/100" in text
    assert "## What would change my mind" in text
    assert "1. Named customers" in text
    assert "## Data gaps" in text
    assert "No revenue evidence" in text


def test_clean_high_score_is_a_meeting(analysis, bundle, candidate):
    analysis.risks[0].severity = "normal"
    text = render_memo(analysis, bundle, candidate)
    assert "# TestCo — TAKE A MEETING" in text
    assert "capped" not in text
