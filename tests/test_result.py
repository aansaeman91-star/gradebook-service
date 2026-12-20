from result import letter, passed, add_bonus


def test_grade_boundaries() -> None:
    assert letter(80) == "A"
    assert letter(65) == "B"
    assert letter(50) == "C"

def test_passed() -> None:
    assert passed(50) is True
    assert passed(80) is True
    assert passed(49) is False

def test_add_bonus() -> None:
    assert add_bonus(70, 10) == 80
    assert add_bonus(95, 10) == 100
    assert add_bonus(40, 5) == 45