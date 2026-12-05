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