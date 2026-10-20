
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

## Task 6 — Boundary Testing

- Added parametrized tests for assessment weight, total, and mark score boundaries.
- Verified that invalid scores are rejected without storing marks or calling save.
- Temporarily changed `score > total` to `score >= total`.
- Failing test: `test_add_mark_score_boundaries_accepted[20]`.
- Restored the original `>` condition after confirming the boundary test caught the bug.

@'

## Task 7 — Hypothesis property test

Failing example: `scores=[1, 20]`; expected `pct <= 10`, but actual result is `10.5`.

Defect: Multiple marks for the same assessment are all counted, so the percentage can exceed that assessment's weight.
The `pct()` function does not prevent duplicate marks from increasing the weighted result beyond the allowed weight.
'@ | Add-Content NOTES.md