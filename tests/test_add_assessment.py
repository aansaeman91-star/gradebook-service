import pytest

import gradebook


def test_failed_save_leaves_no_trace(state):
    def failed_save():
        raise OSError("disk full")

    with pytest.raises(OSError):
        gradebook.add_assessment(
            state,
            {
                "id": "A3",
                "title": "Final",
                "weight": 10.0,
                "total": 50.0,
            },
            failed_save,
        )

    assert "A3" not in state["assessments"]
