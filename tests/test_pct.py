import gradebook


def test_pct_with_matching_mark(monkeypatch):
    state = {
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 8}
        ],
        "assessments": {
            "A1": {"weight": 10, "total": 10}
        },
    }
    monkeypatch.setattr(gradebook, "STATE", state)

    assert gradebook.pct("S1") == "8.0"


def test_pct_without_marks(monkeypatch):
    state = {
        "marks": [],
        "assessments": {},
    }
    monkeypatch.setattr(gradebook, "STATE", state)

    assert gradebook.pct("S1") == "0"


def test_pct_ignores_missing_assessment(monkeypatch):
    state = {
        "marks": [
            {"student": "S1", "assessment": "A1", "score": 8}
        ],
        "assessments": {},
    }
    monkeypatch.setattr(gradebook, "STATE", state)

    assert gradebook.pct("S1") == "0"


def test_pct_ignores_other_student(monkeypatch):
    state = {
        "marks": [
            {"student": "S2", "assessment": "A1", "score": 8}
        ],
        "assessments": {
            "A1": {"weight": 10, "total": 10}
        },
    }
    monkeypatch.setattr(gradebook, "STATE", state)

    assert gradebook.pct("S1") == "0"