"""The scoring contract: score->call mapping and validation of LLM-produced scores."""

import pytest

from pipeline.analyze import cited_ids, validate_scores
from pipeline.memo import call_for
from pipeline.models import RubricScore


class TestCallMapping:
    def test_meet_at_threshold(self):
        assert call_for(70, has_fatal_risk=False) == "TAKE A MEETING"

    def test_fatal_risk_caps_meet_to_watch(self):
        assert call_for(85, has_fatal_risk=True) == "WATCH"

    def test_watch_band(self):
        assert call_for(50, has_fatal_risk=False) == "WATCH"
        assert call_for(69, has_fatal_risk=False) == "WATCH"

    def test_pass_below_watch(self):
        assert call_for(49, has_fatal_risk=False) == "PASS"
        assert call_for(0, has_fatal_risk=True) == "PASS"


class TestScoreValidation:
    def test_valid_scores_pass(self, scores):
        validate_scores(scores)

    def test_missing_dimension_rejected(self, scores):
        with pytest.raises(ValueError, match="exactly once"):
            validate_scores(scores[:4])

    def test_duplicate_dimension_rejected(self, scores):
        with pytest.raises(ValueError, match="exactly once"):
            validate_scores(scores[:4] + [scores[0]])

    def test_score_above_dimension_max_rejected(self, scores):
        scores[3] = RubricScore(dimension="traction", score=16, rationale="x")  # max is 15
        with pytest.raises(ValueError, match="exceeds max"):
            validate_scores(scores)

    def test_negative_score_rejected_by_schema(self):
        with pytest.raises(Exception):
            RubricScore(dimension="team", score=-1, rationale="x")


def test_cited_ids_extraction():
    assert cited_ids("Founders are ex-Stripe [E2], launched recently [E4] [E2].") == {"E2", "E4"}
    assert cited_ids("no citations here") == set()
