import math
from dataclasses import dataclass

from errors import ValidationError


def parse_number(raw: object, field: str) -> float:
    if isinstance(raw, bool):
        raise ValidationError(f"{field}: must be a number")

    if isinstance(raw, (int, float)):
        value = float(raw)
    elif isinstance(raw, str):
        try:
            value = float(raw.strip())
        except ValueError:
            raise ValidationError(f"{field}: must be a number")
    else:
        raise ValidationError(f"{field}: must be a number")

    if not math.isfinite(value):
        raise ValidationError(f"{field}: must be finite")

    return value


def parse_text(raw: object, field: str) -> str:
    if not isinstance(raw, str) or not raw.strip():
        raise ValidationError(f"{field}: must be a non-blank string")
    return raw.strip()


@dataclass(frozen=True)
class Student:
    id: str
    name: str

    def __post_init__(self) -> None:
        if not self.id:
            raise ValidationError("id: cannot be empty")
        if not self.name:
            raise ValidationError("name: cannot be empty")


@dataclass(frozen=True)
class Assessment:
    id: str
    title: str
    weight: float
    total: float

    def __post_init__(self) -> None:
        if not self.id:
            raise ValidationError("id: cannot be empty")
        if not self.title:
            raise ValidationError("title: cannot be empty")
        if not 0 <= self.weight <= 100:
            raise ValidationError("weight: must be between 0 and 100")
        if self.total <= 0:
            raise ValidationError("total: must be above 0")


@dataclass(frozen=True)
class Mark:
    student: str
    assessment: str
    score: float

    def __post_init__(self) -> None:
        if self.score < 0:
            raise ValidationError("score: cannot be negative")


def _require_dict(payload: object) -> dict[object, object]:
    if not isinstance(payload, dict):
        raise ValidationError("payload: must be a dict")
    return payload


def _require_field(
    payload: dict[object, object], field: str
) -> object:
    if field not in payload:
        raise ValidationError(f"{field}: field is required")
    return payload[field]


def parse_student(payload: object) -> Student:
    data = _require_dict(payload)
    return Student(
        id=parse_text(_require_field(data, "id"), "id"),
        name=parse_text(_require_field(data, "name"), "name"),
    )


def parse_assessment(payload: object) -> Assessment:
    data = _require_dict(payload)
    return Assessment(
        id=parse_text(_require_field(data, "id"), "id"),
        title=parse_text(_require_field(data, "title"), "title"),
        weight=parse_number(_require_field(data, "weight"), "weight"),
        total=parse_number(_require_field(data, "total"), "total"),
    )


def parse_mark(payload: object) -> Mark:
    data = _require_dict(payload)
    return Mark(
        student=parse_text(_require_field(data, "student"), "student"),
        assessment=parse_text(
            _require_field(data, "assessment"), "assessment"
        ),
        score=parse_number(_require_field(data, "score"), "score"),
    )