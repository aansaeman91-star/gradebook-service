
# Lab 5 Notes

## Task 1 — Initial Coverage

- Total coverage: 52%
- File with the lowest coverage: gradebook.py (38%)
- Tests passed: 23
- Tools installed: Hypothesis and Coverage
- Coverage configuration: `.coveragerc` created and `.gitignore` updated

@'

## Task 5 — Coverage Is Not Quality

- Final total coverage: 56%
- `gradebook.py` coverage: 44%
- Tests passed: 30

Coverage tells me which lines of code were executed by tests, but it cannot tell me whether the tests correctly check the expected results. A test without an assertion can execute code without detecting an incorrect calculation.

Function needing a test: `main()` (if it is not already tested).
'@ | Add-Content NOTES.md -Encoding utf8