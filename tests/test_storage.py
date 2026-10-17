
import json

import gradebook


def test_saved_gradebook_loads_back_unchanged(tmp_path, monkeypatch):
    # Arrange
    file_path = tmp_path / "gradebook.json"
    monkeypatch.setattr(gradebook, "DATA", str(file_path))

    state = {
        "students": {"S1": {"name": "Ali"}},
        "assessments": {"A1": {"weight": 10, "total": 20}},
        "marks": [{"student": "S1", "assessment": "A1", "score": 15}],
    }

    with open(file_path, "w") as file:
        json.dump(state, file)

    # Act
    gradebook.load()

    # Assert
    assert gradebook.STATE == state


def test_load_without_file_creates_empty_gradebook(tmp_path, monkeypatch):
    # Arrange
    file_path = tmp_path / "missing.json"
    monkeypatch.setattr(gradebook, "DATA", str(file_path))

    # Act
    gradebook.load()

    # Assert
    assert gradebook.STATE == {
        "students": {},
        "assessments": {},
        "marks": [],
    }


def test_load_invalid_json_raises_decode_error(tmp_path, monkeypatch):
    # Arrange
    file_path = tmp_path / "invalid.json"
    monkeypatch.setattr(gradebook, "DATA", str(file_path))

    with open(file_path, "w") as file:
        file.write("{bad")

    # Act and Assert
    try:
        gradebook.load()
    except json.JSONDecodeError:
        pass
    else:
        raise AssertionError("Expected JSONDecodeError")
