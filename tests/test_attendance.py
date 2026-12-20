from attendance import can_sit_exam


def test_75_percent_can_sit_exam() -> None:
    assert can_sit_exam(75) is True


def test_74_9_percent_cannot_sit_exam() -> None:
    assert can_sit_exam(74.9) is False