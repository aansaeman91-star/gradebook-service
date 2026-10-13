import pytest


@pytest.fixture
def sample_state():
    return {
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 8}
        ],
        "assessments": {
            "A1": {"weight": 10, "total": 10}
        },
    }