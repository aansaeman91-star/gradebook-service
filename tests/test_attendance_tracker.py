import json

import pytest

from attendance_tracker import (
    AttendanceRecord,
    calculate_percentage,
    save_attendance,
)


def test_calculate_percentage():
    record = AttendanceRecord("Ali", 10, 8)
    assert calculate_percentage(record) == 80.0


def test_zero_attendance_percentage():
    record = AttendanceRecord("Ali", 10, 0)
    assert calculate_percentage(record) == 0.0


def test_full_attendance_percentage():
    record = AttendanceRecord("Ali", 10, 10)
    assert calculate_percentage(record) == 100.0


@pytest.mark.parametrize(
    "attended, expected",
    [
        (0, 0.0),
        (1, 10.0),
        (5, 50.0),
        (10, 100.0),
    ],
)
def test_percentage_boundaries(attended, expected):
    record = AttendanceRecord("Ali", 10, attended)
    assert calculate_percentage(record) == expected


def test_empty_student_name():
    with pytest.raises(ValueError, match="Student name cannot be empty"):
        AttendanceRecord("", 10, 5)


def test_zero_total_classes():
    with pytest.raises(ValueError, match="positive integer"):
        AttendanceRecord("Ali", 0, 0)


def test_negative_attended_classes():
    with pytest.raises(ValueError, match="between 0 and total"):
        AttendanceRecord("Ali", 10, -1)


def test_attended_more_than_total():
    with pytest.raises(ValueError, match="between 0 and total"):
        AttendanceRecord("Ali", 10, 11)

def test_student_eligible_at_75_percent():
    record = AttendanceRecord("Ali", 4, 3)
    from attendance_tracker import is_exam_eligible

    assert is_exam_eligible(record) is True


def test_student_not_eligible_below_75_percent():
    record = AttendanceRecord("Ali", 4, 2)
    from attendance_tracker import is_exam_eligible

    assert is_exam_eligible(record) is False


def test_student_eligible_at_100_percent():
    record = AttendanceRecord("Ali", 10, 10)
    from attendance_tracker import is_exam_eligible

    assert is_exam_eligible(record) is True

@pytest.mark.parametrize("threshold", [-1, 101])
def test_invalid_minimum_percentage(threshold):
    from attendance_tracker import is_exam_eligible

    record = AttendanceRecord("Ali", 10, 8)

    with pytest.raises(
        ValueError,
        match="Minimum percentage must be between 0 and 100",
    ):
        is_exam_eligible(record, threshold)

def test_save_attendance_uses_writer():
    record = AttendanceRecord("Ali", 10, 8)
    saved_data = []

    def fake_writer(content: str) -> None:
        saved_data.append(content)

    save_attendance(record, fake_writer)

    result = json.loads(saved_data[0])

    assert result["student_name"] == "Ali"
    assert result["total_classes"] == 10
    assert result["attended_classes"] == 8
    assert result["percentage"] == 80.0
    assert result["exam_eligible"] is True