import pytest

from attendance_tracker import AttendanceRecord, calculate_percentage


def test_calculate_percentage():
    record = AttendanceRecord(
        student_name="Ali",
        total_classes=10,
        attended_classes=8,
    )

    assert calculate_percentage(record) == 80.0


def test_zero_attendance_percentage():
    record = AttendanceRecord(
        student_name="Ali",
        total_classes=10,
        attended_classes=0,
    )

    assert calculate_percentage(record) == 0.0


def test_full_attendance_percentage():
    record = AttendanceRecord(
        student_name="Ali",
        total_classes=10,
        attended_classes=10,
    )

    assert calculate_percentage(record) == 100.0