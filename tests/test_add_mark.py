
from unittest.mock import Mock

import pytest

import gradebook
from errors import NotFoundError, ValidationError


def test_valid_mark_is_stored_with_timestamp(loaded):
    mark = {"student": "S1", "assessment": "A1", "score": 15}
    clock = lambda: "2026-10-12 09:00:00"
    save = Mock()

    gradebook.add_mark(loaded, mark, clock, save)

    assert loaded["marks"] == [
        {
            "student": "S1",
            "assessment": "A1",
            "score": "15",
            "at": "2026-10-12 09:00:00",
        }
    ]


def test_valid_mark_calls_save_exactly_once(loaded):
    mark = {"student": "S1", "assessment": "A1", "score": 15}
    clock = lambda: "2026-10-12 09:00:00"
    save = Mock()

    gradebook.add_mark(loaded, mark, clock, save)

    save.assert_called_once_with()


@pytest.mark.parametrize(
    ("mark", "exception"),
    [
        pytest.param(
            {"student": "S99", "assessment": "A1", "score": 15},
            NotFoundError,
            id="unknown-student",
        ),
        pytest.param(
            {"student": "S1", "assessment": "A99", "score": 15},
            NotFoundError,
            id="unknown-assessment",
        ),
        pytest.param(
            {"student": "S1", "assessment": "A1", "score": 21},
            ValidationError,
            id="score-above-total",
        ),
    ],
)
def test_invalid_mark_is_rejected_without_saving(
    loaded, mark, exception
):
    clock = lambda: "2026-10-12 09:00:00"
    save = Mock()

    with pytest.raises(exception):
        gradebook.add_mark(loaded, mark, clock, save)

    assert loaded["marks"] == []
    save.assert_not_called()

def test_adding_same_mark_replaces_old_mark(loaded):
    state = loaded

    gradebook.add_mark(
        state,
        {"student": "S1", "assessment": "A1", "score": 5},
        lambda: "2026-10-20 10:00:00",
        lambda: None,
    )

    gradebook.add_mark(
        state,
        {"student": "S1", "assessment": "A1", "score": 18},
        lambda: "2026-10-20 10:01:00",
        lambda: None,
    )

    marks = [
        mark
        for mark in state["marks"]
        if mark["student"] == "S1"
        and mark["assessment"] == "A1"
    ]

    assert len(marks) == 1
    assert float(marks[0]["score"]) == 18