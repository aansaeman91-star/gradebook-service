import pytest

from errors import ValidationError
from models import parse_assessment, parse_mark


def test_numeric_string_accepted() -> None:
    result = parse_assessment(
        {
            "id": "a1",
            "title": "Quiz",
            "weight": "20",
            "total": "100",
        }
    )

    assert result.weight == 20.0
    assert result.total == 100.0


def test_text_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment(
            {
                "id": "a1",
                "title": "Quiz",
                "weight": "abc",
                "total": 100,
            }
        )


def test_bool_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment(
            {
                "id": "a1",
                "title": "Quiz",
                "weight": True,
                "total": 100,
            }
        )


def test_nan_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment(
            {
                "id": "a1",
                "title": "Quiz",
                "weight": "nan",
                "total": 100,
            }
        )


def test_zero_total_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment(
            {
                "id": "a1",
                "title": "Quiz",
                "weight": 20,
                "total": 0,
            }
        )


def test_negative_score_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_mark(
            {
                "student": "s1",
                "assessment": "a1",
                "score": -1,
            }
        )


def test_missing_field_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment(
            {
                "id": "a1",
                "title": "Quiz",
                "weight": 20,
            }
        )


def test_non_dict_payload_rejected() -> None:
    with pytest.raises(ValidationError):
        parse_assessment("not a dict")


def test_valid_assessment_parsed_correctly() -> None:
    result = parse_assessment(
        {
            "id": "a1",
            "title": "Final Exam",
            "weight": "40",
            "total": "100",
        }
    )

    assert result.id == "a1"
    assert result.title == "Final Exam"
    assert result.weight == 40.0
    assert result.total == 100.0
