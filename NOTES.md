# Lab 06 - Debugging Notes

| Bug | Cause | Fix | Test |
|---|---|---|---|
| A - Trailing slash | To be investigated | To be fixed | Regression test pending |
| B - Duplicate assessment | To be investigated | To be fixed | Regression test pending |
| C - Wrong file upload | To be investigated | To be fixed | Regression test pending |

Bug	Cause	Fix	Test
B	Assessment was added to state before saving. If saving failed, it remained in state.	Roll back the assessment when saving fails.	test_failed_save_leaves_no_trace

Bug	Cause	Fix	Test
C	Invalid UTF-8 bytes caused json.loads() to raise UnicodeDecodeError, resulting in HTTP 500.	Catch UnicodeDecodeError and json.JSONDecodeError and raise ValidationError.	test_body_that_is_not_utf8_is_a_bad_request


# Code Smells in report.py

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | r, t, g, m, avg, ag, text | Rename Variable |
| Long function | build_report() function performs multiple tasks | Extract Function |
| Duplicate code | Two if/elif chains for student and class grades | Extract Function |
| Magic numbers | 85, 70, 50 used for grading | Named Constant |

## Task 3: Find the Dependency

### pct() Callers

I used `rg -n "pct\(" gradebook.py tests` to find all occurrences of pct().

The function pct() currently depends on the module-level global variable `gradebook.STATE` to access marks and assessments.

### Dependency Table

| Caller | Hidden dependency | Change needed |
|---|---|---|
| Student detail route (`Handler._get`) | `gradebook.STATE` through `pct()` | Pass `STATE` explicitly to `pct()` |
| Report route (`Handler._get`) | `gradebook.STATE` through `pct()` | Pass `STATE` explicitly to `pct()` |
| `tests/test_pct.py` | Global `gradebook.STATE`, patched by the loaded fixture | Pass the local state dictionary directly |
| `tests/test_properties.py` | Global `gradebook.STATE`, patched using `patch.object` | Pass the local state dictionary directly |

### Additional Note

The `pct()` function definition is not a caller. It is the function whose hidden dependency will be removed in Task 4.

The `report.py` file is outside the scope of Lab 08, so it will not be changed.

## Task 5: Prove Isolation

### Observed HTTP Response

The GET /report endpoint returns HTTP status 200 and preserves the student insertion order and percentage values.

### Callers Changed

- Student detail route: changed to `pct(STATE, sid)`.
- Report route: changed to `pct(STATE, sid)`.
- Percentage tests: changed to pass local state directly.
- Property tests: removed `patch.object` and passed local state directly.

### Independent State Test

Added a test using two independent state dictionaries containing the same student ID but different marks.

The first state returns "7.5" and the second state returns "10.0". Calling the second state does not affect the first state's result.

### Behaviour to Address Separately

A student with no marks currently receives the percentage string "0". This behaviour has been preserved for compatibility. Any future change to this response should be considered separately.

# Lab 10 notes


# Task 4 – Git Bisect

## First Bad Commit

Commit Hash:
dc53d7315739dc09a59870492e20ca9e765c77d8

Commit Message:
Add a module docstring

## Bug Found

The attendance condition used `>` instead of `>=`.

## Bug Fix

Changed:

    return percent > MINIMUM

To:

    return percent >= MINIMUM

## Tests

- 75% attendance: Student can sit the exam.
- 74.9% attendance: Student cannot sit the exam.

All tests passed after fixing the bug.


# Lab 10 – Git and Code Review

## Task 4 – Git Bisect
First bad commit:
dc53d7315739dc09a59870492e20ca9e765c77d8

Commit message:
Add a module docstring

The attendance bug was fixed by changing > to >=.

## Task 5 – Code Review
Reviewed ranking.py and identified:
1. Mutable default argument in honour_list().
2. Empty dictionary handling in class_average().
3. Negative percentage handling in top_student().

Ruff issues were checked and corrected.

## Task 6 – Reflection

### 1. Why should commits be small?
Small commits make changes easier to understand, review, and debug.

### 2. Why is code review important?
Code review helps identify bugs, improve code quality, and make software more reliable.

### 3. Why is Git bisect useful?
Git bisect helps identify the commit that introduced a bug by checking commits systematically.


# Lab 11 notes

Python version: [apna python version likho]

Pytest version: [apna pytest version likho]

A classmate who installs pytest next month could get a different version because a newer version may be released.

## Task 3 - Lock the Versions

Four development packages requested in pyproject.toml:

1. pytest
2. ruff
3. mypy
4. build

Two packages not directly requested:

1. pluggy
2. iniconfig

## Task 4 - Rebuild and Drift

After rebuilding the environment using requirements.txt,
the git diff showed no changes.

After installing pytest==8.0.0, the requirements.txt changed.

Changed lines:
- pytest version changed from [old version] to 8.0.0.

## Task 5 - Build a Wheel

Built the project using python -m build.

The wheel contains:
- export.py
- result.py
- attendance.py
- ranking.py
- Project metadata files

The wheel does not contain:
- tests/
- NOTES.md
- README.md
- AI-USAGE.md
- .venv/
- lock.py

The wheel was installed in a clean virtual environment.
The command `import result; print(result.letter(70))`
successfully printed B.

## Task 6 - Setup Steps and Finish

### (a) Range or Pin?

A version range is used in pyproject.toml to describe which package versions the project accepts, for example pytest>=8.

An exact pin is used in requirements.txt to specify the exact package version installed, for example pytest==9.0.0.

### (b) Why requirements.txt is committed but .venv is not?

requirements.txt is committed because it records the exact versions of dependencies and allows everyone to recreate the same environment.

.venv is not committed because it contains installed packages and can be recreated using the requirements.txt file.

### (c) Why test setup steps on a fresh copy?

Testing on a fresh copy proves that the README instructions are complete and that another person can install the project and run all tests without depending on my existing environment.

# Lab 12 notes

## Task 1: First workflow

- Workflow name: CI
- Branch: ci
- Result: Success
- Time taken: [Actual time from GitHub Actions]

## Task 5: Faster, and Visible

- Added pip cache to setup-python.
- Added CI badge to README.md.

### Installation time comparison

| Run | Python 3.11 installation time |
|---|---|
| First run | [Actual time] |
| Second run | [Actual time] |

- Result: CI workflow runs successfully with pip caching enabled.

## Task 6: Protect main

### (a) What is a quality gate?

A quality gate is a check that must pass before code can be merged. Tests, Ruff and MyPy are examples of quality gates.

### (b) What can a matrix find that one Python version cannot?

A matrix can find compatibility problems that occur only in particular Python versions. It tests the project on multiple Python versions.

### (c) Why protect main?

Protecting main prevents code with failing checks from being merged. It requires pull requests and successful status checks before merging.git add NOTES.md