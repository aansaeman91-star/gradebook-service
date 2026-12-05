
import pytest

import gradebook


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        pytest.param({}, "0", id="no-marks"),
        pytest.param({"A1": 15}, "7.5", id="quiz-15-of-20"),
        pytest.param({"A1": 20}, "10.0", id="quiz-full-marks"),
        pytest.param({"A1": 0}, "0.0", id="quiz-zero-score"),
        pytest.param(
            {"A1": 15, "A2": 40},
            "31.5",
            id="two-assessments",
        ),
    ],
)
def test_percentage_for_scores(state, scores, expected):
    for assessment, score in scores.items():
        state["marks"].append(
            {
                "student": "S1",
                "assessment": assessment,
                "score": score,
            }
        )

    result = gradebook.pct(state, "S1")
    assert result == expected


def test_mark_for_unknown_assessment_is_ignored(state):
    state["marks"].append(
        {"student": "S1", "assessment": "GHOST", "score": 15}
    )
    result = gradebook.pct(state, "S1")
    assert result == "0"


def test_percentage_accepts_explicit_state(state):
    state["marks"].append(
        {
            "student": "S1",
            "assessment": "A1",
            "score": 15,
        }
    )

    result = gradebook.pct(state, "S1")

    assert result == "7.5"


def test_pct_uses_independent_states():
    first_state = {
        "students": {"S1": {}},
        "assessments": {
            "A1": {"weight": 10, "total": 20},
        },
        "marks": [
            {
                "student": "S1",
                "assessment": "A1",
                "score": 15,
            }
        ],
    }

    second_state = {
        "students": {"S1": {}},
        "assessments": {
            "A1": {"weight": 10, "total": 20},
        },
        "marks": [
            {
                "student": "S1",
                "assessment": "A1",
                "score": 20,
            }
        ],
    }

    first_result = gradebook.pct(first_state, "S1")
    second_result = gradebook.pct(second_state, "S1")

    assert first_result == "7.5"
    assert second_result == "10.0"
    assert gradebook.pct(first_state, "S1") == "7.5"
