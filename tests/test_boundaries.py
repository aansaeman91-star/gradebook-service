
from unittest.mock import Mock

import pytest

import gradebook
from errors import ValidationError
from models import parse_assessment


@pytest.mark.parametrize("weight", [0, 100])
def test_weight_boundaries_accepted(weight):
    result = parse_assessment({
        "id": "A3",
        "title": "Quiz",
        "weight": weight,
        "total": 20,
    })

    assert result.weight == weight


@pytest.mark.parametrize("weight", [-0.01, 100.01])
def test_weight_boundaries_rejected(weight):
    with pytest.raises(ValidationError):
        parse_assessment({
            "id": "A3",
            "title": "Quiz",
            "weight": weight,
            "total": 20,
        })


def test_total_minimum_positive_value_accepted():
    result = parse_assessment({
        "id": "A3",
        "title": "Quiz",
        "weight": 10,
        "total": 0.01,
    })

    assert result.total == 0.01


def test_total_zero_rejected():
    with pytest.raises(ValidationError):
        parse_assessment({
            "id": "A3",
            "title": "Quiz",
            "weight": 10,
            "total": 0,
        })


@pytest.mark.parametrize("score", [0, 20])
def test_add_mark_score_boundaries_accepted(loaded, score):
    save = Mock()

    gradebook.add_mark(
        loaded,
        {"student": "S1", "assessment": "A1", "score": score},
        lambda: "2026-10-12 09:00:00",
        save,
    )

    assert len(loaded["marks"]) == 1
    assert loaded["marks"][0]["score"] == str(score)
    save.assert_called_once_with()


@pytest.mark.parametrize(
    "score",
    [
        pytest.param(-0.01, id="negative-score"),
        pytest.param(20.01, id="score-above-total"),
    ],
)
def test_add_mark_invalid_scores_rejected_without_storing(
    loaded, score
):
    save = Mock()

    with pytest.raises(ValidationError):
        gradebook.add_mark(
            loaded,
            {"student": "S1", "assessment": "A1", "score": score},
            lambda: "2026-10-12 09:00:00",
            save,
        )

    assert loaded["marks"] == []
    save.assert_not_called()
