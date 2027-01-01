
import json
from collections.abc import Callable
from dataclasses import dataclass


@dataclass
class AttendanceRecord:
    student_name: str
    total_classes: int
    attended_classes: int

    def __post_init__(self) -> None:
        self._validate_student_name()
        self._validate_total_classes()
        self._validate_attended_classes()

    def _validate_student_name(self) -> None:
        if not isinstance(self.student_name, str) or not self.student_name.strip():
            raise ValueError("Student name cannot be empty.")

    def _validate_total_classes(self) -> None:
        if (
            not isinstance(self.total_classes, int)
            or isinstance(self.total_classes, bool)
            or self.total_classes <= 0
        ):
            raise ValueError("Total classes must be a positive integer.")

    def _validate_attended_classes(self) -> None:
        if (
            not isinstance(self.attended_classes, int)
            or isinstance(self.attended_classes, bool)
        ):
            raise TypeError("Attended classes must be an integer.")

        if not 0 <= self.attended_classes <= self.total_classes:
            raise ValueError(
                "Attended classes must be between 0 and total classes."
            )


def calculate_percentage(record: AttendanceRecord) -> float:
    return (record.attended_classes / record.total_classes) * 100


def is_exam_eligible(
    record: AttendanceRecord,
    minimum_percentage: float = 75.0,
) -> bool:
    if not 0 <= minimum_percentage <= 100:
        raise ValueError("Minimum percentage must be between 0 and 100.")

    return calculate_percentage(record) >= minimum_percentage


def save_attendance(
    record: AttendanceRecord,
    writer: Callable[[str], None],
) -> None:
    data = {
        "student_name": record.student_name,
        "total_classes": record.total_classes,
        "attended_classes": record.attended_classes,
        "percentage": calculate_percentage(record),
        "exam_eligible": is_exam_eligible(record),
    }

    writer(json.dumps(data))
