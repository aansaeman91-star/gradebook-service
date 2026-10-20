
from unittest.mock import patch

import pytest
from hypothesis import given, strategies as st

import gradebook
@pytest.mark.xfail(strict=True, reason="duplicate marks are all counted")
@given(
    scores=st.lists(
        st.integers(min_value=0, max_value=20),
        min_size=1,
        max_size=5,
    )
)
def test_pct_does_not_exceed_assessment_weight(scores):
    state = {
        "students": {
            "S1": {},
        },
        "assessments": {
            "A1": {
                "weight": 10,
                "total": 20,
            },
        },
        "marks": [],
    }

    for score in scores:
        gradebook.add_mark(
            state,
            {
                "student": "S1",
                "assessment": "A1",
                "score": score,
            },
            lambda: "2026-10-12 09:00:00",
            lambda: None,
        )

    with patch.object(gradebook, "STATE", state):
        assert float(gradebook.pct("S1")) <= 10
