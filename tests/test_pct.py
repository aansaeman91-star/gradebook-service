import gradebook


def test_pct_with_matching_mark(loaded):
    loaded["assessments"]["A1"] = {"weight": 10, "total": 20}
    loaded["marks"].append(
        {"student": "S1", "assessment": "A1", "score": 15}
    )

    assert gradebook.pct("S1") == "7.5"


def test_pct_without_marks(loaded):
    assert gradebook.pct("S1") == "0"


def test_pct_ignores_missing_assessment(loaded):
    loaded["marks"].append(
        {"student": "S1", "assessment": "A3", "score": 15}
    )

    assert gradebook.pct("S1") == "0"


def test_pct_ignores_other_student(loaded):
    loaded["marks"].append(
        {"student": "S2", "assessment": "A1", "score": 15}
    )

    assert gradebook.pct("S1") == "0"